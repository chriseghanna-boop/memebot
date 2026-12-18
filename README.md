# Solana Meme Coin Bot — Beginner Setup

The bot watches DexScreener for trending Solana meme coins. It buys the ones that pass its momentum and safety filters (including a rugcheck.xyz check), then sells automatically on take-profit, stop-loss, trailing stop, or a time limit.

It starts in **PAPER mode**: real market data, fake money. Run it this way for **at least 3–7 days** before switching to live.

---

## Part 1: Install Python (one time)

- **Mac:** download and install Python from https://www.python.org/downloads/
- **Windows:** download and install Python from https://www.python.org/downloads/. **On the first installer screen, tick "Add python.exe to PATH".**

## Part 2: Run in paper mode

1. Unzip `memebot.zip` somewhere easy to find, such as your Desktop.
2. Start the bot:
   - **Mac:** double-click `start-mac.command`. If macOS blocks it, right-click it → Open → Open.
   - **Windows:** double-click `start-windows.bat`. If you see "Windows protected your PC", click More info → Run anyway.
3. The first start installs what the bot needs, which takes about a minute. After that you'll see lines like these:
   ```
   Scanned 41 coins, 2 passed filters
   BUY DOGWIF for 0.0505 SOL | mcap $412,000 | https://dexscreener.com/...
   [paper] open 1/3 | today +0.0000 SOL | paper balance 0.9495 SOL
   ```
4. Leave the window open; the bot runs as long as it is open. Press **Ctrl+C** to stop it. Open positions are saved and picked up again next time you start it.

**Check results** by opening a terminal in the folder and running:
- Mac: `.venv/bin/python report.py`
- Windows: `.venv\Scripts\python report.py`

This shows your win rate, total profit and loss, and which exit rules made or lost money. Every trade is also saved in `data/trades.csv`, which you can open in Excel or Google Sheets.

## Part 3: Tune the strategy

All settings live in **`settings.py`**. Open it in any text editor; each setting is explained there. Stop and restart the bot after changing anything.

Good habit: change **one thing at a time** and run each version for a few days. If you have Claude Code on your computer, open this folder in it and ask, for example: *"look at my report and trades.csv and suggest settings changes"*.

## Part 4: Go live (only when paper results are consistently positive)

1. **Make a bot wallet:** in Phantom, tap your account name → Add / Connect Wallet → Create new account → name it "Bot". Send it only what the bot may trade with, plus about 0.05 SOL for fees.
2. **Get a free Helius key:** sign up at https://helius.dev and copy your **Mainnet RPC URL**.
3. **Create your `.env` file:** copy `.env.example` to a new file named exactly `.env` (on Windows, make sure it isn't `.env.txt`). Then fill in:
   - `RPC_URL`: your Helius URL
   - `PRIVATE_KEY`: in Phantom, Settings → Manage Accounts → **Bot** → Show Private Key

   ⚠️ Use the **Bot** account's key, never your main wallet's. Don't paste it into any chat, website or AI, including Claude. It belongs only in this file, on your computer.
4. **Test your setup without trading:** run `.venv/bin/python bot.py --check` (Mac) or `.venv\Scripts\python bot.py --check` (Windows). It should show your wallet address, its balance, and "Jupiter OK".
5. In `settings.py`, set `MODE = "live"`. Start with `TRADE_SIZE_SOL = 0.02`.
6. Start the bot and type `LIVE` when it asks you to confirm.

Trades show up in Phantom, and on Axiom if you connect the same wallet there. Each trade's Solscan link is printed in the window and saved in `trades.csv`.

`python bot.py --reset` wipes the paper history so you can start fresh after changing settings.

## How it decides

**Buy** when *all* of these are true: liquidity of at least $15k; market cap between $30k and $3M; age between 15 minutes and 48 hours; 1-hour volume of at least $20k; at least 25 buys in the last 5 minutes; more buyers than sellers; up 5–300% in the last hour; no huge 5-minute spike; and the coin passes rugcheck (no danger flags, mint and freeze authority revoked).

**Sell:**
- −25% → sell everything (stop loss)
- +100% → sell half (take profit), and let the rest ride
- Once the coin has been up 30%: sell everything if it drops 20% from its peak (trailing stop)
- After 90 minutes, sell whatever is left

**Limits:** 0.05 SOL per trade, at most 3 coins at once, no more buying for the day after −0.15 SOL.

## Files

| File | What it is |
|---|---|
| `settings.py` | **All your settings** |
| `bot.py` | Main loop |
| `strategy.py` | Buy and sell rules |
| `scanner.py` | DexScreener market data |
| `safety.py` | Rugcheck |
| `trader.py` | Paper trades and live trades (Jupiter) |
| `report.py` | Performance report |
| `test_bot.py` | Offline tests: `python test_bot.py` |
| `data/` | Your trade log, saved state and `bot.log` (created when the bot runs) |

## Dip bot (established coins) - added Dec 18

`dipbot.py` trades only ~40 ESTABLISHED Solana coins (BONK, WIF, JUP, POPCAT, MEW, GOAT, PNUT...; list in `dip_coins.json`).
Rule (settings in `dip_settings.py`): buy when a coin is 15%+ below its 200-hour average AND its hourly RSI crosses back
up through 30; sell at +15% (hourly close), -10% stop loss, or after 72 h. Up to 5 coins at once.
Backtest (41 coins, May-Dec 2026, honest next-candle fills and real costs): ~118 trades, about +3% per trade; with 5 slots
the wallet grew ~24% in 7 months with a worst drop of ~9%; random buys lost ~27%. Past results are no guarantee.

    bash install_dip.sh          # stop the old meme bot, start the dip bot in PAPER mode (real prices, fake money)
    bash install_dip.sh LIVE     # same, but REAL money from the Bot wallet
    .venv/bin/python dipbot.py --scan     # look at every coin right now, no trading
    .venv/bin/python dipbot.py --report   # results
    tail -f dip.log                       # watch it
