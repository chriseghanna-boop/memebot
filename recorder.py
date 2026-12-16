"""Saves a snapshot of every watched coin each scan, so backtest.py can replay the market later."""
import csv
import json
import logging

log = logging.getLogger("bot")

FIELDS = ["t", "mint", "symbol", "dex", "price_sol", "price_usd", "liquidity_usd", "market_cap_usd", "age_minutes",
          "volume_1h_usd", "buys_5m", "sells_5m", "change_5m", "change_1h"]


class Recorder:
    def __init__(self, data_dir, safety=None, rugcheck_min_liquidity=3_000, rugchecks_per_scan=4):
        self.path = data_dir / "snapshots.csv"
        self.rug_path = data_dir / "rugcheck.json"
        self.safety = safety
        self.min_liq = rugcheck_min_liquidity
        self.per_scan = rugchecks_per_scan
        self.rug = json.loads(self.rug_path.read_text()) if self.rug_path.exists() else {}

    def __call__(self, now, markets):
        new = not self.path.exists()
        with open(self.path, "a", newline="") as f:
            w = csv.writer(f)
            if new:
                w.writerow(FIELDS)
            for m in markets.values():
                w.writerow([int(now), m.mint, m.symbol, m.dex, m.price_sol, m.price_usd, round(m.liquidity_usd),
                            round(m.market_cap_usd), round(m.age_minutes, 1), round(m.volume_1h_usd), m.buys_5m,
                            m.sells_5m, m.change_5m, m.change_1h])
        # Also record rug check results (a few per scan, to stay within rugcheck's rate limits)
        if not self.safety:
            return
        todo = [m for m in markets.values() if m.mint not in self.rug and m.liquidity_usd >= self.min_liq]
        changed = False
        for m in sorted(todo, key=lambda m: -m.volume_1h_usd)[:self.per_scan]:
            ok, reason = self.safety.check(m.mint)
            if "unavailable" in reason:
                continue
            self.rug[m.mint] = [ok, reason]
            changed = True
        if changed:
            self.rug_path.write_text(json.dumps(self.rug))
