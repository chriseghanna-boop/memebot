"""Offline tests for dipbot.py (no internet): python test_dip.py"""
import json, math, tempfile, time
from pathlib import Path
import dip_settings as S
import dipbot as D

class FakeData:
    def __init__(self, closes, px=1.0):
        self.closes = closes; self.px = px    # px = SOL per token (1 token = 1 raw unit here)
    def hourly_closes(self, coin): return self.closes.get(coin["mint"], [1.0] * 500)
    def quote(self, inp, out, amt):
        if inp == D.WSOL: return int(amt / self.px), 0.1
        return int(amt * self.px), 0.1

def dip_series():
    c = [100.0] * 450
    for i in range(40):                                             # choppy slide: ~25-30% below average, RSI low
        c.append(c[-1] * (0.98 if i % 3 else 1.008))
    while True:                                                     # bounce until RSI crosses back up through 30
        c.append(c[-1] * 1.01)
        r = D.rsi_series(c)
        if r[-2] < S.RSI_LEVEL <= r[-1]: return c

def ok(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: raise SystemExit(1)

def test_signal():
    buy, info = D.signal(dip_series()); ok(buy, f"deep dip + RSI turn gives a buy ({info})")
    buy, info = D.signal(dip_series()[:-1]); ok(not buy, "no buy while still falling (RSI not turned)")
    buy, _ = D.signal([100.0] * 300); ok(not buy, "no buy with too little history")
    flat = [100 + math.sin(i / 5) for i in range(500)]
    buy, _ = D.signal(flat); ok(not buy, "no buy when not far below the average")

def make_bot(closes, px=1.0):
    tmp = Path(tempfile.mkdtemp()) / "state.json"
    bot = D.DipBot(FakeData(closes, px), None, state_file=tmp)
    bot.trades_file = tmp.with_name("trades.csv")
    return bot

def test_paper_cycle():
    coins = json.loads((D.HERE / S.COINS_FILE).read_text()); first = next(iter(coins.values()))["mint"]
    bot = make_bot({first: dip_series()}, px=1e-6)
    found = bot.hourly_scan()
    ok(len(found) == 1 and len(bot.st["positions"]) == 1, "one signal -> one paper buy")
    sym = next(iter(bot.st["positions"])); size = bot.st["positions"][sym]["sol"]
    ok(abs(size - ((S.PAPER_START_SOL - S.MIN_SOL_RESERVE) / S.SLOTS + S.PAPER_FEE_SOL)) < 1e-6, f"slot size = free SOL / slots ({size:.4f})")
    bot.d.px = 1e-6 * 0.85; bot.check_exits(hourly=False)
    ok(not bot.st["positions"] and "stop loss" in bot.trades_file.read_text(), "-15% price -> stop loss sold")
    bot.st["positions"].clear(); bot.d.px = 1e-6; bot.hourly_scan()
    bot.d.px = 1e-6 * 1.2; bot.check_exits(hourly=False)
    ok(len(bot.st["positions"]) == 1, "+20% between hourly checks -> NOT sold yet (take profit only on hourly close)")
    bot.check_exits(hourly=True)
    ok(not bot.st["positions"] and "take profit" in bot.trades_file.read_text(), "+20% at hourly check -> take profit")
    bot.d.px = 1e-6; bot.hourly_scan(); s2 = next(iter(bot.st["positions"]))
    bot.st["positions"][s2]["t"] -= 73 * 3600; bot.check_exits(hourly=True)
    ok(not bot.st["positions"] and "max hold" in bot.trades_file.read_text(), "after 72h -> max hold exit")

def test_limits():
    coins = json.loads((D.HERE / S.COINS_FILE).read_text()); mints = [v["mint"] for v in coins.values()]
    bot = make_bot({m: dip_series() for m in mints[:8]}, px=1e-6)
    bot.hourly_scan(); ok(len(bot.st["positions"]) == S.SLOTS, f"8 signals -> only {S.SLOTS} slots used")
    bot2 = make_bot({mints[0]: dip_series()}, px=1e-6); bot2.new_day(); bot2.st["day_pnl"] = -1.0
    bot2.hourly_scan(); ok(not bot2.st["positions"], "daily loss limit blocks new buys")
    class Honeypot(FakeData):
        def quote(self, inp, out, amt): return (int(amt / self.px), 0.1) if inp == D.WSOL else (int(amt * self.px * 0.5), 0.1)
    bot3 = make_bot({}, px=1e-6); bot3.d = Honeypot({mints[0]: dip_series()}, 1e-6)
    bot3.hourly_scan(); ok(not bot3.st["positions"], "round-trip check refuses a coin you can't sell back")

if __name__ == "__main__":
    test_signal(); test_paper_cycle(); test_limits(); print("all dip bot tests passed")
