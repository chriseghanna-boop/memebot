"""Settings for the DIP BOT (dipbot.py): buys ESTABLISHED Solana coins after a deep dip, when the hourly RSI turns back up.

Rule (tested on 41 established coins, May-Dec 2026, honest fills and fees):
  BUY  when the last closed hourly candle is at least 15% BELOW the coin's 200-hour average
       AND the hourly RSI(14) has just crossed back UP through 30.
  SELL at +15% (checked on hourly closes), or -10% stop loss (checked every minute), or after 72 hours.
Past result: ~118 trades, about +3% per trade on average; with 5 positions at a time the wallet grew ~24% in 7 months,
worst drop on the way ~9%. Random buying on the same coins lost ~27%. Past results do not guarantee future ones.
"""

MODE = "paper"            # "paper" = fake money with real Jupiter prices. "live" = real money (use install_dip.sh LIVE)

# ---------- the rule ----------
BELOW_AVG_PCT = 15        # price must be at least this % below its 200-hour average
RSI_LEVEL = 30            # hourly RSI must cross up through this level
TAKE_PROFIT_PCT = 15
STOP_LOSS_PCT = 10
MAX_HOLD_HOURS = 72

# ---------- money ----------
SLOTS = 5                 # at most this many coins held at once; each buy uses (free SOL) / (free slots)
MIN_TRADE_SOL = 0.01      # skip a buy if the slot would be smaller than this
MIN_SOL_RESERVE = 0.02    # always keep this much SOL for fees and token-account rent (returned when sold)
DAILY_LOSS_LIMIT_PCT = 15 # stop new buys for the rest of the UTC day after losing this % of the day's starting money
PAPER_START_SOL = 0.25    # paper mode starting balance (about GBP 10)
PAPER_FEE_SOL = 0.0002    # paper mode: network + priority fee per swap
PAPER_EXTRA_COST_PCT = 0.1  # paper mode: extra cost per swap (Jupiter fee / route differences)

# ---------- safety checks before every buy ----------
MAX_PRICE_IMPACT_PCT = 1.0  # skip if the buy would move the price more than this
MIN_ROUND_TRIP_PCT = 97.0   # skip unless buying then selling straight back would return at least this % (no honeypots)

# ---------- plumbing ----------
COINS_FILE = "dip_coins.json"         # the established coins it is allowed to trade (symbol: mint + price pool)
JUPITER_QUOTE_URL = "https://lite-api.jup.ag/swap/v1/quote"
JUPITER_ULTRA_URL = "https://lite-api.jup.ag/ultra/v1"
GECKO_URL = "https://api.geckoterminal.com/api/v2"
GECKO_PAUSE_S = 4.0                   # gentle: one price-history call every 4 seconds
STOP_CHECK_EVERY_S = 60
