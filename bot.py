"""
Solana meme coin bot.

  python bot.py            run the bot (paper or live, see settings.py)
  python bot.py --check    live mode: test your wallet/RPC setup without trading
  python bot.py --reset    wipe paper-trading history and start fresh
"""
import csv
import json
import logging
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import settings as S
from strategy import entry_check, exit_decision

HERE = Path(__file__).parent
DATA = HERE / "data"
# Research only: MEMEBOT_VARIANT=<name> runs an extra PAPER bot with its own folder data/variants/<name>
# and the setting changes in data/variants/<name>/overrides.json, so several strategies can be tested at once.
VARIANT = os.environ.get("MEMEBOT_VARIANT")
if VARIANT:
    DATA = DATA / "variants" / VARIANT
    for _k, _v in json.loads((DATA / "overrides.json").read_text()).items():
        setattr(S, _k, _v)
    S.MODE = "paper"  # variants never trade real money
STATE_FILE = DATA / "state.json"
TRADES_FILE = DATA / "trades.csv"
TRADE_FIELDS = ["time", "mode", "position_id", "action", "symbol", "mint", "sol", "tokens", "price_sol", "pnl_sol", "reason", "tx"]

log = logging.getLogger("bot")


_SELL_CHECK_CACHE = {}


def sell_check(client, mint, sol, min_return=0.75):
    """Before buying, ask Jupiter for a real round trip (SOL -> coin -> SOL). Skips coins with no
    working sell route or a pool too thin to get most of the money back. Cached 2 min per coin."""
    import httpx
    key = (mint, round(sol, 4))
    hit = _SELL_CHECK_CACHE.get(key)
    if hit and time.time() - hit[0] < 120:
        return hit[1]
    client = client or httpx.Client(timeout=15)
    base = "https://lite-api.jup.ag/swap/v1/quote"
    WS = "So11111111111111111111111111111111111111112"
    try:
        q1 = client.get(base, timeout=15, params={"inputMint": WS, "outputMint": mint,
                                                  "amount": str(int(sol * 1e9)), "slippageBps": 1500}).json()
        if "outAmount" not in q1:
            res = (False, f"no buy route ({q1.get('error') or q1.get('errorCode')})")
        else:
            q2 = client.get(base, timeout=15, params={"inputMint": mint, "outputMint": WS,
                                                      "amount": q1["outAmount"], "slippageBps": 1500}).json()
            if "outAmount" not in q2:
                res = (False, f"no sell route ({q2.get('error') or q2.get('errorCode')})")
            else:
                back = int(q2["outAmount"]) / 1e9 / sol
                res = (back >= min_return, f"round trip returns {back:.0%}")
    except Exception as e:
        res = (False, f"sell check error: {e}")
    _SELL_CHECK_CACHE[key] = (time.time(), res)
    return res


def today():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def new_state(s):
    return {"paper_balance": s.PAPER_START_SOL, "positions": {}, "cooldowns": {},
            "day": today(), "day_pnl": 0.0, "next_id": 1}


def load_state(s):
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return new_state(s)


def save_state(state):
    DATA.mkdir(exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2))
    tmp.replace(STATE_FILE)


class Bot:
    def __init__(self, settings, scanner, safety, trader, state, mode, recorder=None):
        self.s = settings
        self.recorder = recorder  # optional: saves market snapshots for backtesting
        self.scanner = scanner
        self.safety = safety
        self.trader = trader
        self.state = state
        self.mode = mode

    # ---------- bookkeeping ----------
    def record(self, pos, action, sol, tokens, price, pnl, reason, tx=""):
        DATA.mkdir(exist_ok=True)
        new = not TRADES_FILE.exists()
        with open(TRADES_FILE, "a", newline="") as f:
            w = csv.DictWriter(f, fieldnames=TRADE_FIELDS)
            if new:
                w.writeheader()
            w.writerow({"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "mode": self.mode,
                        "position_id": pos["id"], "action": action, "symbol": pos["symbol"], "mint": pos["mint"],
                        "sol": round(sol, 6), "tokens": tokens, "price_sol": price,
                        "pnl_sol": "" if pnl is None else round(pnl, 6), "reason": reason, "tx": tx})

    def roll_day(self):
        if self.state["day"] != today():
            log.info("New day — daily P&L reset (yesterday: %+.4f SOL)", self.state["day_pnl"])
            self.state["day"] = today()
            self.state["day_pnl"] = 0.0

    # ---------- selling ----------
    def manage_positions(self, now):
        positions = self.state["positions"]
        if not positions:
            return
        markets = self.scanner.get_markets(list(positions), {k: p["pair"] for k, p in positions.items() if p.get("pair")})
        for mint, pos in list(positions.items()):
            m = markets.get(mint)
            last = pos.get("last_price")
            if m is not None and last and m.price_sol > last * 10:
                # a 10x jump within seconds is bad data (a broken/drained pool), not a real move: treat as missing
                log.warning("ignoring suspicious price for %s (%.3gx in one tick)", pos["symbol"], m.price_sol / last)
                m = None
            if m is None:
                pos["missing"] = pos.get("missing", 0) + 1
                if pos["missing"] < self.s.MAX_MISSING_TICKS:
                    continue
                # Usually means the coin died. Paper mode counts it as worthless; live mode sells what it can.
                fraction, reason, price = 1.0, "price data disappeared", 0.0
            else:
                pos["missing"] = 0
                price = m.price_sol
                pos["last_price"] = price
                pos["liq_usd"], pos["sol_usd"] = m.liquidity_usd, (m.price_usd / m.price_sol if m.price_sol else 0)
                fraction, reason = exit_decision(pos, price, now, self.s)
                pulled = getattr(self.s, "LIQ_PULLED_USD", 0)
                if pulled and m.liquidity_usd < pulled:
                    fraction, reason = 1.0, f"liquidity pulled (${m.liquidity_usd:,.0f} left)"
                if not fraction:
                    continue
                if self.mode == "paper" and reason.startswith("take profit"):
                    # a take-profit order fills at its level: a price that leapt far past it between two checks
                    # could not really have been sold at the top (live mode gets the real fill from Jupiter)
                    price = min(price, pos["entry_price"] * (1 + self.s.TAKE_PROFIT_PCT / 100))
            self.sell(pos, fraction, price, reason, now)

    def sell(self, pos, fraction, price, reason, now=None):
        try:
            fill = self.trader.sell(pos, fraction, price)
        except Exception as e:
            log.error("SELL FAILED %s: %s (will retry)", pos["symbol"], e)
            return
        pos["tokens"] = max(0.0, pos["tokens"] - fill.tokens)
        pos["realized"] += fill.sol
        closing = fraction >= 0.999 or pos["tokens"] <= 0
        if not closing:
            pos["tp_done"] = True
            self.record(pos, "SELL_PART", fill.sol, fill.tokens, price, None, reason, fill.sig)
            log.info("SELL %d%% %s +%.4f SOL — %s", fraction * 100, pos["symbol"], fill.sol, reason)
            return
        pnl = pos["realized"] - pos["cost"]
        self.state["day_pnl"] += pnl
        self.state["cooldowns"][pos["mint"]] = now or time.time()
        del self.state["positions"][pos["mint"]]
        self.record(pos, "SELL", fill.sol, fill.tokens, price, pnl, reason, fill.sig)
        log.info("SELL ALL %s +%.4f SOL | trade P&L %+.4f SOL (%+.0f%%) — %s",
                 pos["symbol"], fill.sol, pnl, pnl / pos["cost"] * 100, reason)

    # ---------- buying ----------
    def can_buy(self):
        if len(self.state["positions"]) >= self.s.MAX_OPEN_POSITIONS:
            return False
        if self.state["day_pnl"] <= -self.s.DAILY_LOSS_LIMIT_SOL:
            return False
        if getattr(self.s, "REGIME_FILE", "") and not self.regime_ok():
            return False
        hours = getattr(self.s, "TRADING_HOURS_UTC", None)  # e.g. [6, 15]: only buy from 06:00 to 14:59 UTC
        h = datetime.now(timezone.utc).hour
        if hours and not ((hours[0] <= h < hours[1]) if hours[0] < hours[1] else (h >= hours[0] or h < hours[1])):  # [21, 18] wraps past midnight
            return False  # open positions are still managed and sold as normal
        return True

    def regime_ok(self):
        """Optional pause switch: only buy while a paper run of the same rules (REGIME_FILE, a trades.csv)
        made money over the last REGIME_HOURS. Off unless REGIME_FILE is set. Past check: it avoided most
        of the losing weeks while keeping nearly all the profit in good ones."""
        now = time.time()
        cache = getattr(self, "_regime", None)
        if cache and now - cache[0] < 300:
            return cache[1]
        hours = getattr(self.s, "REGIME_HOURS", 24)
        pnls = []
        try:
            path = Path(self.s.REGIME_FILE)
            if not path.is_absolute():
                path = Path(__file__).parent / path
            with open(path) as f:
                for r in csv.DictReader(f):
                    if r.get("action") != "SELL" or not r.get("pnl_sol"):
                        continue
                    t = datetime.fromisoformat(r["time"]).timestamp()
                    if now - hours * 3600 <= t < now - 1800:
                        pnls.append(float(r["pnl_sol"]))
        except Exception as e:
            log.warning("pause switch: can't read %s (%s); buying as normal", self.s.REGIME_FILE, e)
            self._regime = (now, True)
            return True
        ok = len(pnls) < 3 or sum(pnls) > 0  # too little data: don't block
        if cache is None or cache[1] != ok:
            log.info("pause switch: last %dh of reference trades %+.3f SOL over %d -> %s",
                     hours, sum(pnls), len(pnls), "buying" if ok else "PAUSED")
        self._regime = (now, ok)
        return ok

    def find_entries(self, now):
        cooldown = self.s.COOLDOWN_HOURS * 3600
        self.state["cooldowns"] = {k: t for k, t in self.state["cooldowns"].items() if now - t < cooldown}
        mints = self.scanner.discover_mints()
        markets = self.scanner.get_markets(mints) if mints else {}
        if self.recorder:
            self.recorder(now, markets)
        copy_h = getattr(self.s, "COPYCAT_HOURS", 0)
        if copy_h:  # remember every coin's name: scammers relaunch the same name over and over
            seen = self.__dict__.setdefault("_names", {})
            for m in markets.values():
                seen.setdefault((m.symbol or "").strip().lower(), {}).setdefault(m.mint, now)
            for name in list(seen):
                seen[name] = {k: t for k, t in seen[name].items() if now - t < copy_h * 3600}
                if not seen[name]:
                    del seen[name]
        if not self.can_buy():
            return
        passed = []
        for m in markets.values():
            if m.mint in self.state["positions"] or m.mint in self.state["cooldowns"]:
                continue
            ok, reason = entry_check(m, self.s)
            if ok and copy_h and len(self._names.get((m.symbol or "").strip().lower(), {})) > 1 \
                    and m.dex not in getattr(self.s, "COPYCAT_EXEMPT_DEXES", []):
                ok, reason = False, "copycat name"
            if ok:
                passed.append(m)
            else:
                log.debug("skip %s: %s", m.symbol, reason)
        log.info("Scanned %d coins, %d passed filters", len(markets), len(passed))
        passed.sort(key=lambda m: m.volume_1h_usd, reverse=True)
        for m in passed:
            if not self.can_buy():
                break
            # SKIP_RUGCHECK is for research variants only (measures whether the rug check helps)
            safe, why = (True, "rug check skipped") if getattr(self.s, "SKIP_RUGCHECK", False) else self.safety.check(m.mint)
            if not safe:
                log.info("  rug check failed %s: %s", m.symbol, why)
                continue
            if getattr(self.s, "SELL_CHECK", False):
                ok, why = sell_check(self.scanner_client(), m.mint, self.s.TRADE_SIZE_SOL,
                                     getattr(self.s, "SELL_CHECK_MIN_RETURN", 0.75))
                if not ok:
                    log.info("  sell check failed %s: %s", m.symbol, why)
                    self.state["cooldowns"][m.mint] = now
                    continue
            self.buy(m, now)

    def scanner_client(self):
        sc = self.scanner
        return getattr(sc, "client", None) or getattr(getattr(sc, "sc", None), "client", None)

    def buy(self, m, now):
        size = self.s.TRADE_SIZE_SOL
        try:
            if self.trader.available_sol() < size:
                log.warning("Not enough SOL to buy (need %.3f)", size)
                return
            fill = self.trader.buy(m, size)
        except Exception as e:
            log.error("BUY FAILED %s: %s", m.symbol, e)
            self.state["cooldowns"][m.mint] = now  # don't hammer the same coin
            return
        pos = {"id": self.state["next_id"], "mint": m.mint, "symbol": m.symbol, "tokens": fill.tokens,
               "cost": fill.sol, "entry_price": fill.sol / fill.tokens, "peak_price": m.price_sol,
               "last_price": m.price_sol, "pair": m.pair_address, "opened_at": now, "tp_done": False, "realized": 0.0, "missing": 0}
        self.state["next_id"] += 1
        self.state["positions"][m.mint] = pos
        self.record(pos, "BUY", fill.sol, fill.tokens, m.price_sol, None,
                    f"liq ${m.liquidity_usd:,.0f} mcap ${m.market_cap_usd:,.0f} 1h {m.change_1h:+.0f}%", fill.sig)
        log.info("BUY %s for %.4f SOL | mcap $%s | %s", m.symbol, fill.sol, f"{m.market_cap_usd:,.0f}", m.url)

    def tick(self, now=None):
        now = now or time.time()
        self.roll_day()
        self.manage_positions(now)
        self.find_entries(now)
        save_state(self.state)

    def status_line(self):
        n = len(self.state["positions"])
        bal = f" | paper balance {self.state['paper_balance']:.4f} SOL" if self.mode == "paper" else ""
        stop = " | DAILY LOSS LIMIT HIT — not buying" if self.state["day_pnl"] <= -self.s.DAILY_LOSS_LIMIT_SOL else ""
        return f"[{self.mode}] open {n}/{self.s.MAX_OPEN_POSITIONS} | today {self.state['day_pnl']:+.4f} SOL{bal}{stop}"


def setup_logging():
    DATA.mkdir(exist_ok=True)
    fmt = logging.Formatter("%(asctime)s %(message)s", "%H:%M:%S")
    log.setLevel(logging.DEBUG if os.getenv("DEBUG") else logging.INFO)
    for h in (logging.StreamHandler(sys.stdout), logging.FileHandler(DATA / "bot.log")):
        h.setFormatter(fmt)
        log.addHandler(h)


def make_live_trader(client):
    from dotenv import load_dotenv
    from trader import LiveTrader
    load_dotenv(HERE / ".env")
    rpc, key = os.getenv("RPC_URL", ""), os.getenv("PRIVATE_KEY", "")
    if not rpc or not key or "PASTE" in key:
        sys.exit("Live mode needs RPC_URL and PRIVATE_KEY in your .env file. See README.md.")
    return LiveTrader(client, S, rpc, key, os.getenv("JUPITER_API_KEY", ""))


def check_setup(client):
    from scanner import WSOL
    t = make_live_trader(client)
    print("Wallet:", t.pubkey)
    print("SOL balance:", round(t.sol_balance(), 4))
    usdc = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"
    q = client.get(f"{S.JUPITER_BASE_URL}/quote", headers=t.headers, timeout=15,
                   params={"inputMint": WSOL, "outputMint": usdc, "amount": "10000000", "slippageBps": 50})
    q.raise_for_status()
    print("Jupiter OK — 0.01 SOL ≈", int(q.json()["outAmount"]) / 1e6, "USDC")
    print("Setup looks good. No trade was made.")


def main():
    import httpx
    from safety import SafetyChecker
    from scanner import Scanner
    from trader import PaperTrader

    args = sys.argv[1:]
    if "--reset" in args:
        for f in (STATE_FILE, TRADES_FILE):
            f.unlink(missing_ok=True)
        print("Paper history wiped.")
        return
    client = httpx.Client(headers={"User-Agent": "memebot/1.0"})
    if "--check" in args:
        check_setup(client)
        return

    setup_logging()
    mode = S.MODE.lower()
    state = load_state(S)
    if mode == "live":
        trader = make_live_trader(client)
        print(f"\n  LIVE MODE — real trades from wallet {trader.pubkey}")
        print(f"  {S.TRADE_SIZE_SOL} SOL per trade, max {S.MAX_OPEN_POSITIONS} open, stop for the day after -{S.DAILY_LOSS_LIMIT_SOL} SOL")
        # On a server (no keyboard) the service file sets MEMEBOT_CONFIRM=LIVE once you've decided to go live.
        if os.environ.get("MEMEBOT_CONFIRM") != "LIVE" and input("  Type LIVE to start: ").strip() != "LIVE":
            sys.exit("Cancelled.")
    elif mode == "paper":
        trader = PaperTrader(S, state)
    else:
        sys.exit('MODE in settings.py must be "paper" or "live"')

    from recorder import Recorder
    safety = SafetyChecker(client, S)
    bot = Bot(S, Scanner(client), safety, trader, state, mode, recorder=None if VARIANT else Recorder(DATA, safety))
    log.info("Bot started in %s mode. Press Ctrl+C to stop.", mode.upper())
    check_every = getattr(S, "POSITION_CHECK_SECONDS", 3)
    last_scan = 0.0
    while True:
        now = time.time()
        try:
            bot.roll_day()
            bot.manage_positions(now)          # fast: only the coins we hold
            if now - last_scan >= S.SCAN_INTERVAL_SECONDS:
                last_scan = now
                bot.find_entries(now)          # slower: look for new coins
                log.info(bot.status_line())
            save_state(bot.state)
        except KeyboardInterrupt:
            raise
        except Exception as e:
            log.exception("Error this round (continuing): %s", e)
        time.sleep(check_every)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped. Open positions are saved and will be managed next time you start.")
