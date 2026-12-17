"""The trading rules. Pure logic, no network: easy to test and tweak."""


def entry_check(m, s):
    """Should we buy this coin? Returns (ok, reason)."""
    checks = [
        (m.liquidity_usd >= s.MIN_LIQUIDITY_USD, f"liquidity ${m.liquidity_usd:,.0f}"),
        (s.MIN_MARKET_CAP_USD <= m.market_cap_usd <= s.MAX_MARKET_CAP_USD, f"mcap ${m.market_cap_usd:,.0f}"),
        (m.age_minutes >= s.MIN_AGE_MINUTES, f"too new ({m.age_minutes:.0f}m)"),
        (m.age_minutes <= s.MAX_AGE_HOURS * 60, f"too old ({m.age_minutes / 60:.0f}h)"),
        (m.volume_1h_usd >= s.MIN_VOLUME_1H_USD, f"1h volume ${m.volume_1h_usd:,.0f}"),
        (m.buys_5m >= s.MIN_BUYS_5M, f"only {m.buys_5m} buys in 5m"),
        (m.buys_5m >= s.MIN_BUY_SELL_RATIO_5M * max(m.sells_5m, 1), f"buys/sells {m.buys_5m}/{m.sells_5m}"),
        (s.MIN_PRICE_CHANGE_1H <= m.change_1h <= s.MAX_PRICE_CHANGE_1H, f"1h change {m.change_1h:+.0f}%"),
        (m.change_5m <= s.MAX_PRICE_CHANGE_5M, f"5m spike {m.change_5m:+.0f}%"),
    ]
    style = getattr(s, "ENTRY_STYLE", "momentum")
    if style == "random_fresh":
        # Luck baseline: buys a random share of young, tradable coins with no other filters.
        # A real strategy has to beat this to show it isn't just riding the market.
        import zlib
        pick = zlib.crc32(m.mint.encode()) % 1000 < getattr(s, "RANDOM_PER_MILLE", 300)
        checks = [(m.liquidity_usd >= s.MIN_LIQUIDITY_USD, f"liquidity ${m.liquidity_usd:,.0f}"),
                  (m.age_minutes <= s.FRESH_MAX_AGE_MINUTES, f"not fresh ({m.age_minutes:.0f}m)"),
                  (pick, "not picked by the random baseline")]
    elif style == "fresh":
        # "fresh" style: buy coins in their first minutes after graduating to a real DEX pool,
        # ignoring the 1-hour trend (they don't have one yet)
        checks = [c for c in checks if not c[1].startswith(("1h change", "too new"))]
        checks.append((m.age_minutes <= s.FRESH_MAX_AGE_MINUTES, f"not fresh ({m.age_minutes:.0f}m)"))
    if style == "vol_spike":
        # Volume-spike breakout (classic day-trading setup): trading in the last 5 minutes is running at
        # several times the coin's hourly pace, price is rising, and buyers outnumber sellers.
        rel = m.volume_5m_usd * 12 / max(m.volume_1h_usd, 1)
        checks = [c for c in checks if not c[1].startswith("1h change")]
        checks += [(rel >= getattr(s, "VOL_SPIKE_X", 3), f"no volume spike ({rel:.1f}x)"),
                   (m.change_5m >= getattr(s, "MIN_PRICE_CHANGE_5M", 2), f"not rising (5m {m.change_5m:+.0f}%)")]
    # "dip" style: instead of chasing, wait for a pullback on a coin that's up over the hour
    if style == "dip":
        checks.append((m.change_5m <= -s.DIP_5M_PCT, f"no dip (5m {m.change_5m:+.0f}%)"))
    dexes = getattr(s, "ALLOWED_DEXES", None)  # e.g. ["pumpswap"]: pump.fun graduates, whose pool money is burned (can't be pulled)
    if dexes:
        checks.append((m.dex in dexes, f"dex {m.dex}"))
    for ok, reason in checks:
        if not ok:
            return False, reason
    return True, "passed all filters"


def exit_decision(pos, price_sol, now, s):
    """Should we sell? Returns (fraction_to_sell, reason) or (0, None).

    pos needs: entry_price, peak_price, opened_at (unix seconds), tp_done.
    Updates pos["peak_price"].
    """
    pos["peak_price"] = max(pos["peak_price"], price_sol)
    change = (price_sol / pos["entry_price"] - 1) * 100
    peak_gain = (pos["peak_price"] / pos["entry_price"] - 1) * 100
    held_min = (now - pos["opened_at"]) / 60

    if change <= -s.STOP_LOSS_PCT:
        return 1.0, f"stop loss ({change:+.0f}%)"
    if peak_gain >= s.TRAILING_ACTIVATE_PCT:
        drop = (1 - price_sol / pos["peak_price"]) * 100
        if drop >= s.TRAILING_STOP_PCT:
            return 1.0, f"trailing stop ({drop:.0f}% off peak, now {change:+.0f}%)"
    if not pos["tp_done"] and change >= s.TAKE_PROFIT_PCT:
        return s.TAKE_PROFIT_SELL_FRACTION, f"take profit ({change:+.0f}%)"
    if held_min >= s.MAX_HOLD_MINUTES:
        return 1.0, f"max hold time ({held_min:.0f}m, {change:+.0f}%)"
    return 0, None
