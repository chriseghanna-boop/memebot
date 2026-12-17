"""Offline tests with simulated market data.  Run:  python test_bot.py"""
import base64
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import httpx

import bot
import settings
from safety import evaluate_report
from scanner import WSOL, Market, parse_pair
from strategy import entry_check, exit_decision
from trader import PaperTrader


def S(**over):
    s = SimpleNamespace(**{k: getattr(settings, k) for k in dir(settings) if k.isupper()})
    # Fixed test profile (classic momentum), so changing the live strategy in settings.py doesn't break tests.
    s.__dict__.update(ENTRY_STYLE="momentum", MIN_LIQUIDITY_USD=20_000, MIN_MARKET_CAP_USD=50_000,
                      MAX_MARKET_CAP_USD=5_000_000, MIN_AGE_MINUTES=30, MAX_AGE_HOURS=72, MIN_VOLUME_1H_USD=30_000,
                      MIN_BUYS_5M=20, MIN_BUY_SELL_RATIO_5M=1.2, MIN_PRICE_CHANGE_1H=10, MAX_PRICE_CHANGE_1H=300,
                      MAX_PRICE_CHANGE_5M=25, TAKE_PROFIT_PCT=100, TAKE_PROFIT_SELL_FRACTION=0.5, STOP_LOSS_PCT=25,
                      TRAILING_ACTIVATE_PCT=30, TRAILING_STOP_PCT=20, MAX_HOLD_MINUTES=240, COOLDOWN_HOURS=1,
                      TRADING_HOURS_UTC=None, REGIME_FILE="")  # real-money copy sets these; tests start neutral
    s.__dict__.update(over)
    return s


def market(mint="MINT1", price=0.000001, **kw):
    base = dict(mint=mint, symbol=mint[:6], pair_address="P", dex="raydium", price_sol=price, price_usd=price * 150,
                liquidity_usd=40_000, market_cap_usd=300_000, age_minutes=120, volume_1h_usd=80_000,
                buys_5m=60, sells_5m=30, change_5m=5, change_1h=40, url="https://dexscreener.com/x")
    base.update(kw)
    return Market(**base)


class FakeScanner:
    def __init__(self):
        self.markets = {}

    def discover_mints(self):
        return list(self.markets)

    def get_markets(self, mints, pairs=None):
        return {m: self.markets[m] for m in mints if m in self.markets}


class FakeSafety:
    def __init__(self, bad=()):
        self.bad = set(bad)

    def check(self, mint):
        return (mint not in self.bad), "test"


class TestStrategy(unittest.TestCase):
    def test_good_coin_passes(self):
        self.assertTrue(entry_check(market(), S())[0])

    def test_filters_reject(self):
        s = S(MIN_LIQUIDITY_USD=15_000, MAX_MARKET_CAP_USD=3_000_000, MIN_AGE_MINUTES=15, MIN_BUYS_5M=25,
              MIN_BUY_SELL_RATIO_5M=1.2, MIN_PRICE_CHANGE_1H=5, MAX_PRICE_CHANGE_1H=300, MAX_PRICE_CHANGE_5M=40)
        for kw in [dict(liquidity_usd=1000), dict(age_minutes=3), dict(buys_5m=5), dict(sells_5m=80),
                   dict(change_1h=-10), dict(change_1h=900), dict(change_5m=80), dict(market_cap_usd=10_000_000)]:
            self.assertFalse(entry_check(market(**kw), s)[0], kw)

    def pos(self, **kw):
        p = dict(entry_price=1.0, peak_price=1.0, opened_at=0, tp_done=False)
        p.update(kw)
        return p

    def test_exits(self):
        s = S(STOP_LOSS_PCT=25, TAKE_PROFIT_PCT=100, TAKE_PROFIT_SELL_FRACTION=0.5,
              TRAILING_ACTIVATE_PCT=30, TRAILING_STOP_PCT=20, MAX_HOLD_MINUTES=90)
        self.assertEqual(exit_decision(self.pos(), 1.1, 60, s), (0, None))
        self.assertEqual(exit_decision(self.pos(), 0.7, 60, s)[0], 1.0)                 # stop loss
        self.assertEqual(exit_decision(self.pos(), 2.1, 60, s)[0], 0.5)                 # take profit half
        self.assertEqual(exit_decision(self.pos(tp_done=True), 2.1, 60, s), (0, None))  # TP only once
        p = self.pos(peak_price=1.5)
        self.assertEqual(exit_decision(p, 1.15, 60, s)[0], 1.0)                         # trailing stop
        self.assertEqual(exit_decision(self.pos(), 1.0, 91 * 60, s)[0], 1.0)           # max hold


class TestParsing(unittest.TestCase):
    def test_parse_pair(self):
        p = {"chainId": "solana", "dexId": "raydium", "pairAddress": "PA", "url": "u",
             "baseToken": {"address": "TOK", "symbol": "DOG"}, "quoteToken": {"address": WSOL},
             "priceNative": "0.0000021", "priceUsd": "0.0003", "liquidity": {"usd": 50000},
             "marketCap": 250000, "volume": {"h1": 90000}, "txns": {"m5": {"buys": 40, "sells": 20}},
             "priceChange": {"m5": 3, "h1": 25}, "pairCreatedAt": 1_000_000 - 60 * 60_000}
        m = parse_pair(p, now_ms=1_000_000)
        self.assertEqual((m.mint, m.symbol, m.buys_5m), ("TOK", "DOG", 40))
        self.assertAlmostEqual(m.age_minutes, 60)
        self.assertAlmostEqual(m.price_sol, 0.0000021)
        p["quoteToken"]["address"] = "USDC"
        self.assertIsNone(parse_pair(p))

    def test_new_strategy_styles(self):
        s = S(ENTRY_STYLE="vol_spike", VOL_SPIKE_X=3, MIN_PRICE_CHANGE_5M=2, MIN_AGE_MINUTES=10, MAX_AGE_HOURS=6)
        spike = market(volume_5m_usd=30_000, volume_1h_usd=80_000, change_5m=8)  # 4.5x the hourly pace
        calm = market(volume_5m_usd=5_000, volume_1h_usd=80_000, change_5m=8)
        self.assertTrue(entry_check(spike, s)[0])
        self.assertFalse(entry_check(calm, s)[0])
        strict = S(BLOCKED_RISKS=["Mutable"])
        self.assertFalse(evaluate_report({"risks": [{"name": "Mutable metadata", "level": "warn"}]}, strict)[0])
        self.assertTrue(evaluate_report({"risks": [{"name": "Mutable metadata", "level": "warn"}]}, S())[0])

    def test_close_empty_accounts(self):
        from solders.keypair import Keypair
        from trader import LiveTrader
        kp = Keypair()  # throwaway test key, never funded
        t = LiveTrader(None, S(), "http://x", str(kp))
        tok22 = "TokenzQdBNbLqP5VEhdkAS6EH5mXDjxJkVcDvZ6eBgr"
        acc = lambda pk, amt: {"pubkey": pk, "account": {"owner": tok22, "data": {"parsed": {"info": {
            "tokenAmount": {"amount": str(amt), "decimals": 6}}}}}}
        empty, full = str(Keypair().pubkey()), str(Keypair().pubkey())
        sent = []
        def rpc(method, params):
            if method == "getTokenAccountsByOwner":
                return {"value": [acc(empty, 0), acc(full, 5)]}
            if method == "getLatestBlockhash":
                return {"value": {"blockhash": "11111111111111111111111111111111"}}
            sent.append(params[0]); return "SIG"
        t._rpc = rpc
        ixs = t.close_empty_instructions("MINT")
        self.assertEqual(len(ixs), 1)  # only the empty account is closed
        self.assertEqual(str(ixs[0].program_id), tok22)
        self.assertEqual(bytes(ixs[0].data), bytes([9]))
        self.assertEqual(str(ixs[0].accounts[0].pubkey), empty)
        self.assertEqual(t.close_empty_accounts("MINT"), "SIG")
        self.assertEqual(len(sent), 1)

    def test_trading_hours(self):
        from datetime import datetime as _d, timezone as _tz
        h = _d.now(_tz.utc).hour
        wrap_in, wrap_out = [(h + 1) % 24, (h + 1) % 24 or 24], [(h + 1) % 24, h]  # wraps past midnight
        cases = [([h, h + 1], True), ([(h + 1) % 24, (h + 2) % 24 or 24], False), (None, True), (wrap_out, False)]
        if h != 23:
            cases.append(([(h + 2) % 24, (h + 1) % 24], True))  # e.g. [21, 18]: everything except 18-21
        for hours, ok in cases:
            s = S(TRADING_HOURS_UTC=hours); state = bot.new_state(s)
            b = bot.Bot(s, FakeScanner(), FakeSafety(), PaperTrader(s, state), state, "paper")
            self.assertEqual(b.can_buy(), ok, hours)

    def test_pause_switch(self):
        import time as _t
        from datetime import datetime as _d, timezone as _tz
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "trades.csv"
            def write(pnls, hours_ago=2):
                ts = _d.fromtimestamp(_t.time() - hours_ago * 3600, _tz.utc).isoformat()
                f.write_text("time,action,pnl_sol\n" + "".join(f"{ts},SELL,{p}\n" for p in pnls))
            s = S(REGIME_FILE=str(f), REGIME_HOURS=24)
            state = bot.new_state(s)
            b = bot.Bot(s, FakeScanner(), FakeSafety(), PaperTrader(s, state), state, "paper")
            write([-0.02, -0.01, -0.03]); self.assertFalse(b.can_buy())   # losing day: paused
            b._regime = None; write([0.05, -0.01, -0.01]); self.assertTrue(b.can_buy())
            b._regime = None; write([-0.05]); self.assertTrue(b.can_buy())  # too few trades: don't block
            b._regime = None; write([-0.02] * 5, hours_ago=30); self.assertTrue(b.can_buy())  # old trades ignored
            s2 = S(); state2 = bot.new_state(s2)  # switch off by default
            self.assertTrue(bot.Bot(s2, FakeScanner(), FakeSafety(), PaperTrader(s2, state2), state2, "paper").can_buy())

    def test_allowed_dangers(self):
        rep = {"risks": [{"name": "Large Amount of LP Unlocked", "level": "danger"}]}
        self.assertFalse(evaluate_report(rep, S(ALLOWED_DANGERS=[]))[0])  # none allowed: every danger flag blocks
        self.assertTrue(evaluate_report(rep, S(ALLOWED_DANGERS=["LP Unlocked"]))[0])
        rep["risks"].append({"name": "Single holder ownership", "level": "danger"})
        self.assertFalse(evaluate_report(rep, S(ALLOWED_DANGERS=["LP Unlocked"]))[0])  # other dangers still block

    def test_scanner_pair_choice(self):
        # Real Scanner.get_markets with a fake network: most liquid pool by default, the pinned pool when given.
        from scanner import Scanner

        def pair(addr, liq, price):
            return {"chainId": "solana", "dexId": "raydium", "pairAddress": addr, "url": "u",
                    "baseToken": {"address": "TOK", "symbol": "DOG"}, "quoteToken": {"address": WSOL},
                    "priceNative": str(price), "priceUsd": "1", "liquidity": {"usd": liq}, "marketCap": 1,
                    "volume": {"h1": 1}, "txns": {"m5": {"buys": 1, "sells": 1}}, "priceChange": {"m5": 0, "h1": 0},
                    "pairCreatedAt": 0}

        class Resp:
            def raise_for_status(self):
                pass

            def json(self):
                return [pair("BIG", 90_000, 5.0), pair("MINE", 10_000, 1.0)]

        class Client:
            def get(self, *a, **k):
                return Resp()

        sc = Scanner(Client())
        self.assertEqual(sc.get_markets(["TOK"])["TOK"].pair_address, "BIG")
        self.assertEqual(sc.get_markets(["TOK"], {"TOK": "MINE"})["TOK"].price_sol, 1.0)
        self.assertNotIn("TOK", sc.get_markets(["TOK"], {"TOK": "GONE"}))

    def test_rugcheck(self):
        s = S()
        self.assertTrue(evaluate_report({"risks": [], "score_normalised": 5}, s)[0])
        self.assertFalse(evaluate_report({"risks": [{"name": "Copycat token", "level": "danger"}]}, s)[0])
        self.assertFalse(evaluate_report({"risks": [{"name": "Freeze Authority still enabled", "level": "warn"}]}, s)[0])
        self.assertFalse(evaluate_report({"risks": [], "score_normalised": 90}, s)[0])


class TestBotSimulation(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        bot.DATA, bot.STATE_FILE, bot.TRADES_FILE = d, d / "state.json", d / "trades.csv"

    def tearDown(self):
        self.tmp.cleanup()

    def make(self, **over):
        defaults = dict(STOP_LOSS_PCT=25, TAKE_PROFIT_PCT=100, TRAILING_ACTIVATE_PCT=30, TRAILING_STOP_PCT=20,
                        MAX_HOLD_MINUTES=90, MAX_OPEN_POSITIONS=3, DAILY_LOSS_LIMIT_SOL=0.15, COOLDOWN_HOURS=6,
                        SELL_CHECK=False, COPYCAT_HOURS=0, LIQ_PULLED_USD=0, REGIME_FILE=None)
        defaults.update(over)
        s = S(**defaults)
        state = bot.new_state(s)
        sc = FakeScanner()
        b = bot.Bot(s, sc, FakeSafety(bad={"RUG"}), PaperTrader(s, state), state, "paper")
        return b, sc, state

    def test_copycat_and_liquidity_pulled(self):
        b, sc, state = self.make(COPYCAT_HOURS=6, LIQ_PULLED_USD=1000)
        sc.markets = {"A1": market("A1", 1e-6, symbol="TOYS"), "B1": market("B1", 1e-6, symbol="toys"),
                      "C1": market("C1", 1e-6, symbol="OTHER")}
        b.tick(now=1000)
        self.assertEqual(set(state["positions"]), {"C1"})   # two coins named TOYS: both skipped
        sc.markets["C1"] = market("C1", 1e-6, symbol="OTHER", liquidity_usd=5)
        b.tick(now=1010)
        self.assertEqual(state["positions"], {})            # liquidity pulled: sold at once

    def test_copycat_exempt_dex(self):
        b, sc, state = self.make(COPYCAT_HOURS=6, COPYCAT_EXEMPT_DEXES=["pumpswap"])
        a, c = market("A1", 1e-6, symbol="TOYS"), market("B1", 1e-6, symbol="toys")
        a.dex, c.dex = "pumpswap", "meteora"
        sc.markets = {"A1": a, "B1": c}
        b.tick(now=1000)
        self.assertEqual(set(state["positions"]), {"A1"})   # copycat name, but the pumpswap one is allowed

    def test_full_cycle(self):
        b, sc, state = self.make()
        sc.markets = {"WIN": market("WIN", 1e-6), "LOSE": market("LOSE", 1e-6),
                      "RUG": market("RUG", 1e-6), "JUNK": market("JUNK", 1e-6, liquidity_usd=100)}
        b.tick(now=1000)
        self.assertEqual(set(state["positions"]), {"WIN", "LOSE"})   # RUG failed safety, JUNK failed filters
        sc.markets = {"WIN": market("WIN", 2.2e-6), "LOSE": market("LOSE", 0.7e-6)}
        b.tick(now=1060)
        self.assertNotIn("LOSE", state["positions"])                 # stopped out
        self.assertTrue(state["positions"]["WIN"]["tp_done"])        # sold half at 2x+
        sc.markets = {"WIN": market("WIN", 1.6e-6)}                   # >20% off peak -> trailing stop
        b.tick(now=1120)
        self.assertEqual(state["positions"], {})
        rows = bot.TRADES_FILE.read_text().splitlines()
        self.assertEqual(len(rows), 1 + 2 + 1 + 1 + 1)                # header, 2 buys, stop, partial, final
        self.assertIn("WIN", state["cooldowns"])
        sc.markets = {"WIN": market("WIN", 1.6e-6)}
        b.tick(now=1200)
        self.assertEqual(state["positions"], {})                      # cooldown blocks re-buy
        self.assertTrue(json.loads(bot.STATE_FILE.read_text())["day_pnl"] != 0)

    def test_limits(self):
        b, sc, state = self.make(MAX_OPEN_POSITIONS=2)
        sc.markets = {f"T{i}": market(f"T{i}", 1e-6) for i in range(5)}
        b.tick(now=1000)
        self.assertEqual(len(state["positions"]), 2)
        b, sc, state = self.make()
        state["day_pnl"] = -1
        sc.markets = {"A": market("A")}
        b.tick(now=1000)
        self.assertEqual(state["positions"], {})                      # daily loss limit blocks buys

    def test_vanished_coin_written_off(self):
        b, sc, state = self.make(MAX_MISSING_TICKS=3)
        sc.markets = {"A": market("A")}
        b.tick(now=1000)
        sc.markets = {}
        for i in range(3):
            b.tick(now=1010 + i)
        self.assertEqual(state["positions"], {})

    def test_glitch_price_ignored(self):
        # Another pool of the same coin showing a fake price must not trigger a "+1,000,000%" sale.
        b, sc, state = self.make()
        sc.markets = {"A": market("A")}
        b.tick(now=1000)
        sc.markets = {"A": market("A", price=0.000001 * 10_000)}
        b.tick(now=1010)
        self.assertIn("A", state["positions"])
        sc.markets = {"A": market("A", price=0.000001 * 10_000, pair_address="OTHER")}
        b.tick(now=1020)  # different pool than the one bought on: treated as missing data, not sold
        self.assertIn("A", state["positions"])


class TestLiveSigning(unittest.TestCase):
    """Checks the live trader signs Jupiter's transaction with your key, using a fake network."""

    def test_buy_flow(self):
        from solders.hash import Hash
        from solders.keypair import Keypair
        from solders.message import MessageV0
        from solders.system_program import TransferParams, transfer
        from solders.transaction import VersionedTransaction
        from trader import LiveTrader

        kp = Keypair()
        msg = MessageV0.try_compile(kp.pubkey(), [transfer(TransferParams(
            from_pubkey=kp.pubkey(), to_pubkey=Keypair().pubkey(), lamports=1))], [], Hash.default())
        from solders.signature import Signature
        # Jupiter sends the transaction unsigned (blank signature); the bot must sign it.
        jup_tx = base64.b64encode(bytes(VersionedTransaction.populate(msg, [Signature.default()]))).decode()
        sent = {}
        bal = {"sol": 1_000_000_000, "tok": 0}

        def handler(req):
            if req.url.path.endswith("/order"):
                return httpx.Response(200, json={"transaction": jup_tx, "requestId": "R1"})
            if req.url.path.endswith("/execute"):
                b = json.loads(req.content)
                tx = VersionedTransaction.from_bytes(base64.b64decode(b["signedTransaction"]))
                sent["ok"] = tx.verify_with_results() == [True] and b["requestId"] == "R1"
                bal["sol"] -= 50_000_000 + 5000
                bal["tok"] += 2_000_000_000
                return httpx.Response(200, json={"status": "Success", "signature": "SIG"})
            body = json.loads(req.content)
            m = body["method"]
            if m == "getBalance":
                return httpx.Response(200, json={"result": {"value": bal["sol"]}})
            if m == "getTokenAccountsByOwner":
                return httpx.Response(200, json={"result": {"value": [{"account": {"data": {"parsed": {"info": {
                    "tokenAmount": {"amount": str(bal["tok"]), "decimals": 6}}}}}}]}})
            if m == "sendTransaction":
                tx = VersionedTransaction.from_bytes(base64.b64decode(body["params"][0]))
                sent["ok"] = tx.verify_with_results() == [True]
                bal["sol"] -= 50_000_000 + 5000
                bal["tok"] += 2_000_000_000
                return httpx.Response(200, json={"result": "SIG"})
            if m == "getSignatureStatuses":
                return httpx.Response(200, json={"result": {"value": [{"err": None, "confirmationStatus": "confirmed"}]}})
            return httpx.Response(400)

        t = LiveTrader(httpx.Client(transport=httpx.MockTransport(handler)), S(), "http://rpc", str(kp))
        fill = t.buy(market("TOK"), 0.05)
        self.assertTrue(sent["ok"], "transaction should carry a valid signature from the bot wallet")
        self.assertAlmostEqual(fill.tokens, 2000)
        self.assertAlmostEqual(fill.sol, 0.050005)



class TestRealMoneySafety(unittest.TestCase):
    def test_rugcheck_zero_liquidity_glitch(self):
        from safety import evaluate_report
        base = dict(BLOCKED_RISKS=["Mint Authority"], MAX_RUGCHECK_SCORE=60, ALLOWED_DANGERS=[])
        zero = {"risks": [{"name": "Low Liquidity", "level": "danger", "value": "$0.00"}], "score_normalised": 5}
        real = {"risks": [{"name": "Low Liquidity", "level": "danger", "value": "$312.40"}], "score_normalised": 5}
        self.assertFalse(evaluate_report(zero, S(**base, RUGCHECK_ZERO_LIQ_GLITCH=False))[0])                                # off: blocked
        self.assertTrue(evaluate_report(zero, S(**base, RUGCHECK_ZERO_LIQ_GLITCH=True))[0])   # on: $0.00 ignored
        self.assertFalse(evaluate_report(real, S(**base, RUGCHECK_ZERO_LIQ_GLITCH=True))[0])  # real low liq still blocked

    def test_honest_paper_pulled_pool_pays_nothing(self):
        from trader import PaperTrader
        s = S(PAPER_AMM=True)
        st = {"paper_balance": 1.0}
        t = PaperTrader(s, st)
        m = market(price=0.000001, liquidity_usd=20_000)
        f = t.buy(m, 0.05)
        pos = {"tokens": f.tokens, "liq_usd": 2.0, "sol_usd": 150}   # liquidity pulled to $2
        self.assertLess(t.sell(pos, 1.0, 0.000001).sol, 0.01)  # only the pool's $1 of SOL
        pos = {"tokens": f.tokens, "liq_usd": 20_000, "sol_usd": 150}  # healthy pool: close to full value
        self.assertGreater(t.sell(pos, 1.0, 0.000001).sol, 0.04)

if __name__ == "__main__":
    unittest.main(verbosity=2)
