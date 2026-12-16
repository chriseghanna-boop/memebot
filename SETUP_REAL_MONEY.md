# Real-money setup (about £20)

Do these steps on the laptop, in order. It takes about 30–60 minutes the first time.
**Never paste your private key or `.env` file into any chat, including Claude.**

## What's different from the paper bot
- **Trade size:** 0.03 SOL per buy (about £1.30), at most 10 coins at once.
- **Daily stop:** it stops buying for the day after losing 0.12 SOL (about £5).
- **Trading hours:** it only buys between **9pm and 6am UK time** tonight, so every coin is sold by about 6:30am, before you leave. For a server later, change TRADING_HOURS_UTC to [21, 18] (9pm to 6pm). Coins it already holds are still sold as normal outside those hours.
- **Pause switch:** if its own trades lost money over the last 24 hours, it stops buying until those trades are older than 24 hours.
- **Rent back:** after selling a coin, it closes the empty coin account and gets back about 0.002 SOL each time.
- **Same buy and sell rules as the paper bot:** new coins under 15 minutes old, sell at 6x, stop-loss at −25%, sell anyway after 30 minutes.

## Step 1: Install Python (one time)
1. Go to **python.org/downloads** and install Python 3.
2. On the first install screen, tick **"Add python.exe to PATH"**.

## Step 2: Unzip the bot
Unzip `memebot_real.zip` into a folder, for example `Documents\memebot_real`.

## Step 3: Test it in paper mode first (10 minutes)
1. Double-click **`start-windows.bat`**. The first run installs what it needs (about a minute).
2. A window shows the bot scanning coins with fake money. That means it works on the laptop.
3. Close the window.
4. Delete the `data` folder it created, so paper trades don't count towards the pause switch.

## Step 4: Make the Bot wallet
1. In Phantom, tap your account name → **Add / Connect Wallet** → **Create new account**.
2. Name the new account **"Bot"**.
3. Send it **about 0.45 SOL** (about £20) from your main account.

## Step 5: Get a free Helius RPC link
1. Sign up at **helius.dev**.
2. On the dashboard, copy the **Mainnet RPC URL**.

## Step 6: Create the `.env` file
1. In the bot folder, copy `.env.example` and rename the copy to exactly **`.env`**.
   - In File Explorer, turn on **View → File name extensions**, so the file doesn't end up as `.env.txt`.
2. Open `.env` with Notepad and fill in two lines:
   - `RPC_URL=` followed by your Helius link.
   - `PRIVATE_KEY=` followed by the Bot account's key. In Phantom: **Settings → Manage Accounts → Bot → Show Private Key**.
3. Save the file and close Notepad.

## Step 7: Check the setup without trading
1. Open the bot folder.
2. Click the address bar, type `cmd`, and press Enter.
3. Run `.venv\Scripts\python bot.py --check`.

It should show the Bot wallet's address and balance. If it shows an error, send me the error message (never the key).

## Step 8: Switch on real money
1. Open `settings.py` with Notepad and change `MODE = "paper"` to `MODE = "live"`. Save the file.
2. Double-click **`start-windows.bat`**.
3. Type `LIVE` when it asks.

## Keep it running
- **Keep the window open.** Closing it stops the bot. Minimising it is fine, so your brother can use the laptop at the same time. The bot uses very little power.
- **Stop the laptop going to sleep while plugged in:** Settings → System → Power → Screen and sleep → **"When plugged in, put my device to sleep after" → Never**.
- **To watch the trades:** open the Bot wallet in Phantom, or paste its public address into Axiom's wallet tracker.
- **To stop the bot:** close the window or press Ctrl+C. Any coins it still holds stay in the Bot wallet, and you can sell them in Phantom.
