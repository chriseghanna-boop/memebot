# YouTube niche finder

Finds small, new YouTube Shorts channels that already get big views, and ranks niches by them. It is separate from the trading bots.

## Set up (one time)

1. Go to https://console.cloud.google.com and create a project.
2. Search for **YouTube Data API v3** and press **Enable**.
3. Open **APIs & Services > Credentials > Create credentials > API key**. Restrict the key to YouTube Data API v3.
4. In this folder, make a file named `.env` containing `YOUTUBE_API_KEY=your-key`. Don't paste the key into a chat.
5. Run `pip install httpx`.

## Run

```
python niche_finder.py --niches 3    # quick first try
python niche_finder.py               # everything, about 63 searches
```

Then open `data/report.html`. `data/channels.csv` has the same channels for Excel. The free limit is about 100 searches a day, so one full run a day. Run it weekly to see which niches are growing.

`--only history,scary` runs just the niches you name. `--any-language` keeps non-English channels, which are removed by default because views from many other countries pay much less. `--days`, `--max-videos`, `--min-views` and `--region` change the limits. Edit `niches.json` to add your own niches and search words.

## How it works

For each niche it searches for the most-viewed short videos of the last 30 days, then keeps channels with fewer than 30 videos that average at least 100,000 views. The middle video must also reach 20,000, so one lucky hit doesn't count.

It also takes a sample of recent uploads whatever their views. That shows how an ordinary small channel does, which scrolling the feed never shows you.

## What it can't know

- **Earnings.** YouTube publishes none. The dollar ranges, policy risk and effort in `niches.json` are estimates, and the score uses them.
- **Faceless or not.** The API doesn't say. The report shows each channel's top videos so you can judge.
- **Views that count for pay.** Only public views are visible; qualified views are lower.

Tests, no key needed: `python test_niche_finder.py`
