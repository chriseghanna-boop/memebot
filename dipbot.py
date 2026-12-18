"""DIP BOT - buys established Solana coins after a deep dip when the hourly RSI turns back up. Rules: dip_settings.py.

  python dipbot.py            run (paper or live, see MODE in dip_settings.py)
  python dipbot.py --scan     one look at every coin now (no trading): distance below average, RSI, signal
  python dipbot.py --report   results so far
  python dipbot.py --check    live mode: show wallet address and balance, no trading

Paper mode never touches the wallet: every buy and sell is priced with a real Jupiter quote for the real size.
"""
import csv
import json
import logging
import os
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import httpx

import dip_settings as S

HERE = Path(__file__).parent
WSOL = "So11111111111111111111111111111111111111112"
LAMPORTS = 1_000_000_000
log = logging.getLogger("dip")


# ---------------- indicators (only use closed candles) ----------------
def rsi_series(closes, n=14):
    out = [None] * len(closes); g = l = 0.0
    for i in range(1, len(closes)):
        d = closes[i] - closes[i - 1]
        if i <= n:
            g += max(d, 0) / n; l += max(-d, 0) / n
        else:
            g = (g * (n - 1) + max(d, 0)) / n; l = (l * (n - 1) + max(-d, 0)) / n
        if i >= n:
            out[i] = 100 - 100 / (1 + g / l) if l > 0 else 100.0
    return out


def ema_last(closes, n=200):
    e = closes[0]; k = 2 / (n + 1)
    for x in closes[1:]:
        e += k * (x - e)
    return e


def signal(closes, s=S):
    """(buy?, info) from closed hourly closes, oldest first."""
    if len(closes) < 400:
        return False, {"why": f"only {len(closes)} hours of history"}
    r = rsi_series(closes); avg = ema_last(closes)
    below = (1 - closes[-1] / avg) * 100
    buy = below >= s.BELOW_AVG_PCT and r[-2] is not None and r[-2] < s.RSI_LEVEL <= r[-1]
    return buy, {"below_pct": below, "rsi": r[-1], "rsi_prev": r[-2]}


# ---------------- data ----------------
class Data:
    def __init__(self, client):
        self.c = client; self.last_gecko = 0.0

    def hourly_closes(self, coin):
        wait = S.GECKO_PAUSE_S - (time.time() - self.last_gecko)
        if wait > 0: time.sleep(wait)
        url = (f"{S.GECKO_URL}/networks/solana/pools/{coin['pool']}/ohlcv/hour?aggregate=1&limit=1000&currency=usd"
               f"&token={'base' if coin.get('base', True) else 'quote'}")
        for attempt in range(2):
            self.last_gecko = time.time()
            r = self.c.get(url, headers={"accept": "application/json"}, timeout=30)
            if r.status_code == 429 and attempt == 0:
                time.sleep(61); continue
            r.raise_for_status(); break
        rows = sorted(r.json()["data"]["attributes"]["ohlcv_list"])
        this_hour = int(time.time() // 3600 * 3600)
        return [x[4] for x in rows if x[0] < this_hour and x[4] > 0]   # closed candles only

    def quote(self, inp, out, amount_raw):
        r = self.c.get(S.JUPITER_QUOTE_URL, timeout=15, params={
            "inputMint": inp, "outputMint": out, "amount": str(int(amount_raw)), "slippageBps": 100})
        r.raise_for_status(); q = r.json()
        if "outAmount" not in q:
            raise RuntimeError(f"no quote: {q}")
        return int(q["outAmount"]), float(q.get("priceImpactPct") or 0) * 100


@dataclass
class Mkt:   # what trader.LiveTrader.buy needs
    mint: str


# ---------------- the bot ----------------
class DipBot:
    def __init__(self, data, live=None, state_file=None):
        self.d = data; self.live = live
        self.coins = json.loads((HERE / S.COINS_FILE).read_text())
        self.state_file = state_file or HERE / f"dip_state_{'live' if live else 'paper'}.json"
        self.trades_file = HERE / f"dip_trades_{'live' if live else 'paper'}.csv"
        self.st = json.loads(self.state_file.read_text()) if self.state_file.exists() else {}
        self.st.setdefault("positions", {}); self.st.setdefault("paper_balance", S.PAPER_START_SOL)
        self.st.setdefault("day", ""); self.st.setdefault("day_pnl", 0.0); self.st.setdefault("day_start", 0.0)
        self.last_stop_check = 0.0

    def save(self):
        tmp = self.state_file.with_suffix(".tmp"); tmp.write_text(json.dumps(self.st, indent=1)); tmp.replace(self.state_file)

    # --- money ---
    def free_sol(self):
        if self.live:
            return self.live.sol_balance() - S.MIN_SOL_RESERVE
        return self.st["paper_balance"] - S.MIN_SOL_RESERVE

    def value(self, pos):
        """SOL we would get selling this position now (real Jupiter quote)."""
        if self.live:
            raw, _ = self.live.token_balance(pos["mint"])
        else:
            raw = pos["raw"]
        if raw <= 0:
            return 0.0
        out, _ = self.d.quote(pos["mint"], WSOL, raw)
        v = out / LAMPORTS
        return v if self.live else v * (1 - S.PAPER_EXTRA_COST_PCT / 100) - S.PAPER_FEE_SOL

    def new_day(self):
        day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        if self.st["day"] != day:
            invested = sum(p["sol"] for p in self.st["positions"].values())
            self.st.update(day=day, day_pnl=0.0, day_start=max(self.free_sol() + S.MIN_SOL_RESERVE + invested, 1e-9))

    def loss_limit_hit(self):
        return self.st["day_pnl"] <= -S.DAILY_LOSS_LIMIT_PCT / 100 * self.st["day_start"]

    # --- trading ---
    def buy(self, sym, info):
        coin = self.coins[sym]; free_slots = S.SLOTS - len(self.st["positions"])
        size = self.free_sol() / free_slots if free_slots > 0 else 0
        if size < S.MIN_TRADE_SOL:
            log.info("  skip %s: slot size %.4f SOL below minimum", sym, size); return
        lam = int(size * LAMPORTS)
        raw, impact = self.d.quote(WSOL, coin["mint"], lam)
        back, _ = self.d.quote(coin["mint"], WSOL, raw)
        if impact > S.MAX_PRICE_IMPACT_PCT or back / lam * 100 < S.MIN_ROUND_TRIP_PCT:
            log.info("  skip %s: price impact %.2f%%, round trip %.1f%%", sym, impact, back / lam * 100); return
        if self.live:
            fill = self.live.buy(Mkt(coin["mint"]), size)
            spent, sig = fill.sol, fill.sig
        else:
            raw = int(raw * (1 - S.PAPER_EXTRA_COST_PCT / 100)); spent = size + S.PAPER_FEE_SOL; sig = ""
            self.st["paper_balance"] -= spent
        self.st["positions"][sym] = {"mint": coin["mint"], "t": time.time(), "sol": spent, "raw": raw}
        log.info("BUY %s for %.4f SOL (%.1f%% below its 200h average, RSI %.0f -> %.0f) %s",
                 sym, spent, info["below_pct"], info["rsi_prev"], info["rsi"], sig)
        self.save()

    def sell(self, sym, why, now_value):
        pos = self.st["positions"][sym]
        if self.live:
            fill = self.live.sell(pos, 1.0, 0)
            got, sig = fill.sol, fill.sig
        else:
            got, sig = max(now_value, 0.0), ""
            self.st["paper_balance"] += got
        pnl = got - pos["sol"]; self.st["day_pnl"] += pnl
        hours = (time.time() - pos["t"]) / 3600
        new = not self.trades_file.exists()
        with self.trades_file.open("a", newline="") as f:
            w = csv.writer(f)
            if new: w.writerow(["time", "coin", "sol_in", "sol_out", "pnl", "pct", "hours", "reason", "tx"])
            w.writerow([datetime.now(timezone.utc).isoformat(timespec="seconds"), sym, f"{pos['sol']:.6f}", f"{got:.6f}",
                        f"{pnl:+.6f}", f"{pnl / pos['sol'] * 100:+.2f}", f"{hours:.1f}", why, sig])
        log.info("SELL %s: %+.2f%% (%+.4f SOL) after %.1fh - %s %s", sym, pnl / pos["sol"] * 100, pnl, hours, why, sig)
        del self.st["positions"][sym]; self.save()

    def check_exits(self, hourly):
        """Stop loss any time; take profit and max hold only on the hourly check (as in the backtest)."""
        self.last_stop_check = time.time()
        for sym, pos in list(self.st["positions"].items()):
            try:
                v = self.value(pos); ret = v / pos["sol"] - 1; age = (time.time() - pos["t"]) / 3600
                why = ("stop loss" if ret <= -S.STOP_LOSS_PCT / 100 else
                       "take profit" if hourly and ret >= S.TAKE_PROFIT_PCT / 100 else
                       "max hold" if hourly and age >= S.MAX_HOLD_HOURS else None)
                if why:
                    self.sell(sym, why, v)
            except Exception as e:
                log.warning("exit check %s failed: %s", sym, e)

    def hourly_scan(self, trade=True):
        self.new_day(); self.check_exits(hourly=True)
        found = []
        for sym, coin in self.coins.items():
            if time.time() - self.last_stop_check > S.STOP_CHECK_EVERY_S:
                self.check_exits(hourly=False)
            try:
                closes = self.d.hourly_closes(coin)
                ok, info = signal(closes)
            except Exception as e:
                log.warning("%s: no data (%s)", sym, e); continue
            if not trade:
                print(f"{sym:10s} {info.get('below_pct', 0):6.1f}% below 200h avg   RSI {info.get('rsi') or 0:5.1f}   "
                      f"{'BUY SIGNAL' if ok else info.get('why', '')}")
            if ok:
                found.append((info["below_pct"], sym, info))
        if not trade:
            return found
        for _, sym, info in sorted(found, reverse=True):          # deepest dip first
            if sym in self.st["positions"] or len(self.st["positions"]) >= S.SLOTS:
                continue
            if self.loss_limit_hit():
                log.info("daily loss limit reached - no new buys today"); break
            try:
                self.buy(sym, info)
            except Exception as e:
                log.warning("buy %s failed: %s", sym, e)
        self.save()
        return found

    def run(self):
        log.info("dip bot started (%s): %d coins, %d slots, rule: %d%% below 200h avg + RSI up through %d, TP %d%% SL %d%% hold %dh",
                 "LIVE" if self.live else "paper", len(self.coins), S.SLOTS, S.BELOW_AVG_PCT, S.RSI_LEVEL,
                 S.TAKE_PROFIT_PCT, S.STOP_LOSS_PCT, S.MAX_HOLD_HOURS)
        last_hour = None
        while True:
            try:
                hour = int(time.time() // 3600)
                if hour != last_hour and time.time() % 3600 >= 90:     # 90 s after the hour: the candle has closed
                    last_hour = hour; n = len(self.hourly_scan())
                    log.info("hourly check done: %d signal(s), holding %s, %s %.4f SOL free", n,
                             list(self.st["positions"]) or "nothing", "wallet" if self.live else "paper", self.free_sol())
                elif time.time() - self.last_stop_check >= S.STOP_CHECK_EVERY_S:
                    self.check_exits(hourly=False)
            except Exception as e:
                log.warning("error (will retry): %s", e)
            time.sleep(5)


def report(paper=True):
    f = HERE / f"dip_trades_{'paper' if paper else 'live'}.csv"
    if not f.exists():
        print("no closed trades yet"); return
    rows = list(csv.DictReader(f.open()))
    pnl = [float(r["pnl"]) for r in rows]; pct = [float(r["pct"]) for r in rows]
    print(f"{len(rows)} trades, total {sum(pnl):+.4f} SOL, average {sum(pct) / len(pct):+.2f}% per trade, "
          f"{sum(p > 0 for p in pnl)} winners")
    for r in rows[-15:]:
        print(f"  {r['time'][:16]}  {r['coin']:10s} {float(r['pct']):+7.2f}%  {r['reason']}")


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", datefmt="%m-%d %H:%M:%S",
                        handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler(HERE / "dip.log")])
    logging.getLogger("httpx").setLevel(logging.WARNING)   # don't log every web request
    if "--report" in sys.argv:
        return report(paper=S.MODE != "live")
    client = httpx.Client(headers={"user-agent": "dipbot/1.0"})
    data = Data(client); live = None
    if S.MODE == "live" or "--check" in sys.argv:
        from dotenv import load_dotenv
        from trader import LiveTrader
        load_dotenv(HERE / ".env")
        rpc, key = os.getenv("RPC_URL", ""), os.getenv("PRIVATE_KEY", "")
        if not rpc or not key:
            sys.exit("Live mode needs RPC_URL and PRIVATE_KEY in .env (run install_server.sh first).")
        live = LiveTrader(client, S, rpc, key, os.getenv("JUPITER_API_KEY", ""))
        if "--check" in sys.argv:
            print(f"wallet {live.pubkey}: {live.sol_balance():.4f} SOL"); return
        if os.environ.get("MEMEBOT_CONFIRM") != "LIVE" and input("REAL MONEY. Type LIVE to start: ").strip() != "LIVE":
            sys.exit("not started")
    bot = DipBot(data, live)
    if "--scan" in sys.argv:
        found = bot.hourly_scan(trade=False)
        print(f"\n{len(found)} buy signal(s) right now. Positions: {list(bot.st['positions']) or 'none'}")
        return
    bot.run()


if __name__ == "__main__":
    main()
