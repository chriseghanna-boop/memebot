"""
=====================================================================
  BOT SETTINGS — this is the only file you normally need to edit.
=====================================================================
Percentages are written as plain numbers: 25 means 25%.
After changing anything, stop the bot (Ctrl+C) and start it again.
"""

# ---------------------------------------------------------------
# MODE
# ---------------------------------------------------------------
# "paper" = fake money, real market data. Nothing is ever sent to your wallet.
# "live"  = real trades with the wallet in your .env file.
# Dec 14 03:xx UTC: switched to the "fresh" combo that passed the unbiased new-coin test (old settings: data/settings_before_fresh.py)
MODE = "paper"   # change to "live" yourself when you are ready to use real money

# Starting fake balance for paper mode (in SOL).
PAPER_START_SOL = 1.0

# ---------------------------------------------------------------
# MONEY LIMITS
# ---------------------------------------------------------------
TRADE_SIZE_SOL = 0.01          # Dec 17 restart: 0.01 SOL per buy (small pot, ~0.059 SOL left)
MAX_OPEN_POSITIONS = 2          # small pot: at most 2 coins at once
DAILY_LOSS_LIMIT_SOL = 0.03    # stop buying for the day after losing 0.03 SOL
MIN_SOL_RESERVE = 0.015        # live mode: always leave this much SOL for fees and token-account rent
COOLDOWN_HOURS = 24             # don't re-buy a coin within this many hours of selling it

# ---------------------------------------------------------------
# WHAT TO BUY (entry filters) — a coin must pass ALL of these
# ---------------------------------------------------------------
MIN_LIQUIDITY_USD = 5_000     # enough liquidity that we can actually sell
MIN_MARKET_CAP_USD = 10_000
MAX_MARKET_CAP_USD = 1_000_000
MIN_AGE_MINUTES = 0           # skip the first minutes (most rugs happen here)
MAX_AGE_HOURS = 72
MIN_VOLUME_1H_USD = 20_000     # people are actually trading it
MIN_BUYS_5M = 0               # 0 = off (not used by the tested strategy)
MIN_BUY_SELL_RATIO_5M = 0    # 0 = off
MIN_PRICE_CHANGE_1H = -20        # trending up over the last hour...
MAX_PRICE_CHANGE_1H = 1000      # ...but not already pumped to the moon
MAX_PRICE_CHANGE_5M = 100      # skip coins up more than +100% in 5 min (sim: better than 40 in 4/4 periods)

# "momentum" = buy coins that are pumping now; "dip" = buy coins that are up over the hour but just dipped
ENTRY_STYLE = "fresh"
DIP_5M_PCT = 10                # dip style: buy after at least this much drop in the last 5 minutes
FRESH_MAX_AGE_MINUTES = 15     # "fresh" style: only buy coins younger than 15 minutes

# Safety check (rugcheck.xyz). Coins with "danger" risks are always skipped.
REQUIRE_RUGCHECK = True        # if rugcheck is down, skip buying (safer)
MAX_RUGCHECK_SCORE = 60        # rugcheck's normalised risk score: higher = riskier
BLOCKED_RISKS = ["Mint Authority", "Freeze Authority"]  # skip if any risk name contains these
# Dec 15 09:30: ignore rugcheck's "Large Amount of LP Unlocked" danger flag. It blocked most of the winners
# (live league: 57 trades +1.19 SOL vs +0.35 with it; sim without rug check profitable every 3h block).
# Every other danger flag (single holder, top-10 holders, creator rug history, ...) still blocks.
ALLOWED_DANGERS = []           # Dec 17: LP Unlocked is blocked again - those pools got drained (real loss)

# ---------------------------------------------------------------
# WHEN TO SELL (exit rules)
# ---------------------------------------------------------------
TAKE_PROFIT_PCT = 500          # sell at +500% (6x): beat 3x/4x live (35 trades) and in sim 4/4 periods, Dec 15
TAKE_PROFIT_SELL_FRACTION = 1.0  # ...all of it
STOP_LOSS_PCT = 25             # sell everything at -25%
TRAILING_ACTIVATE_PCT = 10_000     # trailing stop effectively OFF (tests found it hurt)
TRAILING_STOP_PCT = 30         # (only used if the trailing stop is turned on)
MAX_HOLD_MINUTES = 30          # sell anything held longer than this
MAX_MISSING_TICKS = 30         # sell if price data disappears this many checks in a row

# ---------------------------------------------------------------
# EXECUTION
# ---------------------------------------------------------------
SCAN_INTERVAL_SECONDS = 10     # how often the bot looks for new coins
POSITION_CHECK_SECONDS = 3     # how often it checks prices of coins it holds (for fast stop losses)
SLIPPAGE_BPS = 1500            # live: max slippage, 1500 = 15% (meme coins move fast)
MAX_PRIORITY_FEE_LAMPORTS = 300_000  # live: max priority fee per trade (0.0003 SOL)

# Paper mode pretends trades cost this much, so results are realistic.
PAPER_SLIPPAGE_PCT = 3
PAPER_FEE_SOL = 0.0005

# Jupiter swap API. If you get a Jupiter API key (portal.jup.ag), put it in .env
# and change this to "https://api.jup.ag/swap/v1".
JUPITER_BASE_URL = "https://lite-api.jup.ag/swap/v1"


# ---------------------------------------------------------------
# REAL-MONEY SAFETY (added Dec 16)
# ---------------------------------------------------------------
# Only buy from 9pm to 6pm UK winter time (= UTC): skips 6pm-9pm, the weakest time so far. Wraps past midnight. Coins already
# bought are still watched and sold as normal outside these hours. Set to None to trade all day.
TRADING_HOURS_UTC = [21, 18]   # 9pm-6pm UK time (UTC in winter); 6pm-9pm skipped
# Pause switch: stop buying while this bot's own trades over the last 24 hours lost money.
# Old trades drop out of the window over time, so it starts buying again by itself.
REGIME_FILE = None             # off: the last 24h hold the rug losses, so it would block every buy
REGIME_HOURS = 24

# ---------------------------------------------------------------
# ANTI-RUG CHECKS (added Dec 17 after the real-money loss)
# ---------------------------------------------------------------
SELL_CHECK = True              # before buying, ask Jupiter for a buy+sell quote; skip unless >=75% comes back
SELL_CHECK_MIN_RETURN = 0.75
COPYCAT_HOURS = 6              # skip a name if another coin with the same name appeared in the last 6 hours
COPYCAT_EXEMPT_DEXES = ["pumpswap"]  # Dec 17, user's call: graduated pump.fun coins (burned liquidity) skip the copycat check
LIQ_PULLED_USD = 1000          # sell straight away if the pool's liquidity falls below $1000
RUGCHECK_ZERO_LIQ_GLITCH = True  # ignore rugcheck's broken "Low Liquidity: $0.00" reading (sell check must still pass)
