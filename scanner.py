"""Finds coins and their live prices using the free DexScreener API."""
import json
import logging
import time
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass

log = logging.getLogger("bot")

WSOL = "So11111111111111111111111111111111111111112"
DEX = "https://api.dexscreener.com"


@dataclass
class Market:
    mint: str
    symbol: str
    pair_address: str
    dex: str
    price_sol: float        # price of 1 token in SOL
    price_usd: float
    liquidity_usd: float
    market_cap_usd: float
    age_minutes: float
    volume_1h_usd: float
    buys_5m: int
    sells_5m: int
    change_5m: float        # percent
    change_1h: float        # percent
    url: str
    volume_5m_usd: float = 0.0


def _f(x, default=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def parse_pair(p, now_ms=None):
    """Turn one DexScreener pair into a Market. Only SOL-quoted pairs are used."""
    if p.get("chainId") != "solana":
        return None
    if (p.get("quoteToken") or {}).get("address") != WSOL:
        return None
    price_sol = _f(p.get("priceNative"))
    if price_sol <= 0:
        return None
    now_ms = now_ms or time.time() * 1000
    created = p.get("pairCreatedAt") or now_ms
    txns5 = (p.get("txns") or {}).get("m5") or {}
    change = p.get("priceChange") or {}
    base = p.get("baseToken") or {}
    return Market(
        mint=base.get("address", ""),
        symbol=base.get("symbol", "?"),
        pair_address=p.get("pairAddress", ""),
        dex=p.get("dexId", ""),
        price_sol=price_sol,
        price_usd=_f(p.get("priceUsd")),
        liquidity_usd=_f((p.get("liquidity") or {}).get("usd")),
        market_cap_usd=_f(p.get("marketCap") or p.get("fdv")),
        age_minutes=max(0.0, (now_ms - created) / 60_000),
        volume_1h_usd=_f((p.get("volume") or {}).get("h1")),
        buys_5m=int(_f(txns5.get("buys"))),
        sells_5m=int(_f(txns5.get("sells"))),
        change_5m=_f(change.get("m5")),
        change_1h=_f(change.get("h1")),
        url=p.get("url", ""),
        volume_5m_usd=_f((p.get("volume") or {}).get("m5")),
    )


class Scanner:
    def __init__(self, client, watch_minutes=60, max_watch=300):
        self.client = client
        self.watch_seconds = watch_minutes * 60
        self.max_watch = max_watch
        self.seen = {}  # mint -> first time seen; rechecked each scan so coins that grow later get caught
        self._new_cache, self._new_at = [], 0.0

    def new_pool_mints(self, max_age_minutes=60):
        """Brand-new Solana pools (for the "fresh" style). DexScreener's lists rarely show coins in their
        first minutes, so we also use GeckoTerminal's new-pools list: from the local recorder's file when
        newpools.py is running, otherwise straight from GeckoTerminal at most once a minute."""
        now = time.time()
        if now - self._new_at < 60:
            return self._new_cache
        self._new_at = now
        rows = []
        f = Path(__file__).parent / "data" / "history_new" / "pools.json"
        try:
            if f.exists() and now - f.stat().st_mtime < 600:
                rows = [(p["mint"], p.get("created")) for p in json.loads(f.read_text()).values()]
            else:
                r = self.client.get("https://api.geckoterminal.com/api/v2/networks/solana/new_pools",
                                    params={"include": "base_token"}, timeout=15)
                r.raise_for_status()
                for p in r.json().get("data", []):
                    base = p["relationships"]["base_token"]["data"]["id"].split("_", 1)[-1]
                    rows.append((base, p["attributes"].get("pool_created_at")))
        except Exception as e:
            log.warning("new-pools feed failed: %s", e)
            return self._new_cache
        out = []
        for mint, created in rows:
            try:
                age = (now - datetime.fromisoformat(created.replace("Z", "+00:00")).timestamp()) / 60
            except Exception:
                continue
            if age <= max_age_minutes and mint not in out:
                out.append(mint)
        self._new_cache = out
        return out

    def _get(self, path):
        r = self.client.get(DEX + path, timeout=15)
        r.raise_for_status()
        return r.json()

    def discover_mints(self):
        """Newest token profiles + boosted (promoted/trending) tokens on Solana."""
        mints = []
        for path in ("/token-profiles/latest/v1", "/token-boosts/latest/v1", "/token-boosts/top/v1"):
            try:
                data = self._get(path)
            except Exception as e:
                log.warning("DexScreener %s failed: %s", path, e)
                continue
            if isinstance(data, dict):
                data = [data]
            for item in data:
                mint = item.get("tokenAddress")
                if item.get("chainId") == "solana" and mint and mint not in mints:
                    mints.append(mint)
        for mint in self.new_pool_mints():
            if mint not in mints:
                mints.append(mint)
        now = time.time()
        for mint in mints:
            self.seen.setdefault(mint, now)
        self.seen = {m: t for m, t in self.seen.items() if now - t < self.watch_seconds}
        newest = sorted(self.seen, key=self.seen.get, reverse=True)[:self.max_watch]
        return newest

    def get_markets(self, mints, pairs=None):
        """Returns {mint: Market} using each token's most liquid SOL pair, or the pair given in
        pairs={mint: pair_address} (held coins must keep the pair we bought on: other pools of the same
        coin can show wildly different, fake prices)."""
        pinned = pairs or {}
        out = {}
        mints = list(dict.fromkeys(mints))
        for i in range(0, len(mints), 30):
            chunk = mints[i:i + 30]
            wanted = set(chunk)
            try:
                pairs = self._get("/tokens/v1/solana/" + ",".join(chunk))
            except Exception as e:
                log.warning("DexScreener price lookup failed: %s", e)
                continue
            for p in pairs or []:
                m = parse_pair(p)
                if m is None or m.mint not in wanted:
                    continue
                want = pinned.get(m.mint)
                if want:
                    if m.pair_address == want:
                        out[m.mint] = m
                    continue
                if m.mint not in out or m.liquidity_usd > out[m.mint].liquidity_usd:
                    out[m.mint] = m
        return out
