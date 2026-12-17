# eBay deal finder

Finds Buy It Now items on eBay UK that cost up to £15 (including postage) and are
listed for less than half the usual asking price, then estimates your profit if
you resold them. It also searches common misspellings, which tend to sell cheap.

It uses eBay's official API, so it's within eBay's rules.

## Setup (once)

1. Sign up at https://developer.ebay.com and create a **Production** keyset.
   Copy the **App ID (Client ID)** and **Cert ID (Client Secret)**.
2. Install Python 3 from https://python.org if you don't have it.
3. In this folder, copy `.env.example` to `.env` and paste in your two keys.

## Run it

    python deal_finder.py

Results print on screen and save to `deals.csv`, which opens in Excel or
Google Sheets.

Options:

    python deal_finder.py --budget 20 --min-profit 8

- `--budget` is the most you'd pay, including postage (default £15)
- `--min-profit` is the smallest estimated profit worth showing (default £10)
- `--postage` is what it costs you to post the item on (default £3.50)
- `--fee` is the selling fee as a fraction (default 0, because eBay UK and
  Vinted charge private sellers no selling fee)

To change what it looks for, edit `watchlist.txt`.

## How it estimates prices

eBay's free API doesn't show sold prices, so the bot uses the typical
(median) **asking** price for the same search and eBay category. Things
usually sell for less than they're listed for, so it assumes you'd get 75% of
that price.

Treat every result as a lead, not a guarantee. Before buying, check the
photos and condition, make sure it's genuine, and look at **Sold items** on
eBay for the real resale price.
