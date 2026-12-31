"""NICHE FINDER - finds small, new YouTube Shorts channels that already get big views, and ranks niches by them.

  python niche_finder.py               full run (every niche in niches.json)
  python niche_finder.py --niches 3    quick, cheap run: only the first 3 niches
  python niche_finder.py --max-videos 50 --min-views 50000    looser limits

Results: data/report.html (open it in a browser) and data/channels.csv. Separate from the trading bots.
"""
import argparse
import csv
import html
import json
import os
import re
import statistics
import sys
import threading
import time
import unicodedata
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import httpx

HERE = Path(__file__).parent
DATA = HERE / "data"
API = "https://www.googleapis.com/youtube/v3"
SHORT_MAX_S = 180          # YouTube counts vertical videos up to 3 minutes as Shorts
SETTLE_DAYS = 3            # ignore newer videos when judging a channel: their views are still coming in
KEEP_HISTORY_DAYS = 30     # YouTube's API rules limit how long its data may be stored
PAID_VIEWS = 20_000_000    # Shorts views in 90 days a new channel needs to get paid, from 1 Feb 2027 (10M before that)
ENGLISH_COUNTRIES = {"US", "GB", "CA", "AU", "NZ", "IE"}
RISK_FACTOR = {"low": 1.0, "medium": 0.7, "high": 0.35}


class ApiError(Exception):
    pass


class YouTube:
    def __init__(self, client, key=""):
        self.c, self.key, self.searches, self.other = client, key, 0, 0
        self.lock = threading.Lock()

    def get(self, path, **params):
        # The key goes in a header, never in the web address, so it can't leak into logs or error messages.
        headers = {"X-Goog-Api-Key": self.key} if self.key else {}
        for attempt in range(3):
            with self.lock:
                if path == "search":
                    self.searches += 1
                else:
                    self.other += 1
            try:
                r = self.c.get(f"{API}/{path}", params=params, headers=headers, timeout=30)
            except httpx.TransportError as e:
                if attempt == 2:
                    raise ApiError(f"could not reach YouTube: {e}")
                time.sleep(2 ** attempt)
                continue
            if r.status_code >= 500 and attempt < 2:
                time.sleep(2 ** attempt)
                continue
            if r.status_code != 200:
                raise ApiError(self.explain(r))
            return r.json()

    @staticmethod
    def explain(r):
        try:
            err = r.json()["error"]
            msg = err.get("message", "")
            why = (err.get("errors") or [{}])[0].get("reason", "")
        except Exception:
            msg, why = r.text[:200], ""
        if "quota" in (msg + why).lower() or r.status_code == 429:
            return "today's free YouTube quota is used up. It resets at midnight Pacific time."
        return f"YouTube refused the request ({r.status_code} {why}): {re.sub('<[^>]+>', '', msg)}"

    def search(self, q, order, after, before, region):
        d = self.get("search", part="snippet", type="video", q=q, order=order, videoDuration="short", maxResults=50,
                     regionCode=region, relevanceLanguage="en", publishedAfter=iso(after), publishedBefore=iso(before))
        return [i["snippet"]["channelId"] for i in d.get("items", [])]

    def channels(self, ids):
        ids, out = list(ids), {}
        for n in range(0, len(ids), 50):
            d = self.get("channels", part="snippet,statistics,contentDetails", id=",".join(ids[n:n + 50]), maxResults=50)
            out.update({c["id"]: c for c in d.get("items", [])})
        return out

    def uploads(self, channel):
        """The channel's newest uploads (at most 50)."""
        playlist = channel["contentDetails"]["relatedPlaylists"].get("uploads")
        if not playlist:
            return []
        d = self.get("playlistItems", part="contentDetails", playlistId=playlist, maxResults=50)
        ids = [i["contentDetails"]["videoId"] for i in d.get("items", [])]
        if not ids:
            return []
        return self.get("videos", part="snippet,statistics,contentDetails", id=",".join(ids)).get("items", [])


# ---------------- small helpers ----------------
def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_time(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def seconds(duration):
    m = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", duration or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def average_views(channel):
    """Lifetime views per video, straight from the channel's public counters."""
    st = channel["statistics"]
    return int(st.get("viewCount", 0)) / max(int(st.get("videoCount", 0)), 1)


def is_small(channel, max_videos):
    return 1 <= int(channel["statistics"].get("videoCount", 0)) < max_videos


def latin_share(texts):
    letters = [ch for t in texts for ch in t if ch.isalpha()]
    return sum("LATIN" in unicodedata.name(ch, "") for ch in letters) / len(letters) if letters else 1.0


def is_english(channel, videos):
    """YouTube's region setting doesn't filter by language, so judge from the videos' own language tags first,
    then the writing in the titles, then the channel's country. Unknown counts as English."""
    tags = Counter((v["snippet"].get("defaultAudioLanguage") or "").split("-")[0] for v in videos)
    tags.pop("", None); tags.pop("zxx", None)                    # zxx = no speech
    if tags:
        return tags["en"] * 2 >= sum(tags.values())
    if latin_share(v["snippet"]["title"] for v in videos) < 0.8:
        return False
    return channel["snippet"].get("country", "US") in ENGLISH_COUNTRIES


# ---------------- judging channels and niches (no network) ----------------
def study(channel, videos, now):
    """Numbers for one channel from its Shorts, or None if it has no Shorts old enough to judge."""
    shorts = [v for v in videos if 0 < seconds(v["contentDetails"].get("duration")) <= SHORT_MAX_S
              and parse_time(v["snippet"]["publishedAt"]) <= now - timedelta(days=SETTLE_DAYS)
              and "viewCount" in v["statistics"]]
    if not shorts:
        return None
    views = [int(v["statistics"]["viewCount"]) for v in shorts]
    top = sorted(shorts, key=lambda v: -int(v["statistics"]["viewCount"]))[:3]
    first = min(parse_time(v["snippet"]["publishedAt"]) for v in videos)
    st = channel["statistics"]
    return {"id": channel["id"], "title": channel["snippet"]["title"],
            "country": channel["snippet"].get("country", "?"),
            "subs": None if st.get("hiddenSubscriberCount") else int(st.get("subscriberCount", 0)),
            "videos": int(st.get("videoCount", 0)), "judged": len(views),
            "median": statistics.median(views), "average": statistics.mean(views),
            "hit_share": sum(v >= 100_000 for v in views) / len(views),
            "days_active": max((now - first).days, 1),
            "top": [{"id": v["id"], "title": v["snippet"]["title"], "views": int(v["statistics"]["viewCount"]),
                     "thumb": v["snippet"].get("thumbnails", {}).get("medium", {}).get("url", "")} for v in top]}


def qualifies(c, min_views, min_judged=3):
    """Average must reach the bar, and it can't rest on one lucky video: the middle video needs 20% of the bar too."""
    return c["judged"] >= min_judged and c["average"] >= min_views and c["median"] >= min_views * 0.2


def score(n):
    """0-100. Demand x odds x pay x policy risk x ease. A sorting aid, not a forecast."""
    if not n["channels"]:
        return 0.0
    demand = min(n["typical_views"] / 500_000, 1) ** 0.5
    proof = min(len(n["channels"]) / 5, 1)                       # 5+ separate channels = not a fluke
    odds = min((n["odds"] or 0) / 0.10, 1)                       # share of ordinary new channels reaching the bar
    pay = min(sum(n["rpm"]) / 2 / 0.25, 1) ** 0.5
    ease = 1 - (n["effort"] - 1) * 0.1
    return round(100 * (0.35 * demand + 0.30 * proof + 0.15 * odds + 0.20 * pay) * ease * RISK_FACTOR[n["risk"]], 1)


def analyse(yt, name, cfg, args, now, seen):
    """seen: channel ids already credited to an earlier niche, so one channel never counts twice."""
    winners, ordinary = [], []
    for q in cfg["searches"]:
        winners += yt.search(q, "viewCount", now - timedelta(days=args.days), now, args.region)
    # Fair comparison: the most RECENT uploads, whatever their views, to see how ordinary small channels do.
    ordinary += yt.search(cfg["searches"][0], "date", now - timedelta(days=args.days),
                          now - timedelta(days=SETTLE_DAYS), args.region)
    info = yt.channels(dict.fromkeys(winners + ordinary))

    base = [average_views(info[i]) for i in dict.fromkeys(ordinary) if i in info and is_small(info[i], args.max_videos)
            and (args.any_language or (info[i]["snippet"].get("country", "US") in ENGLISH_COUNTRIES
                                       and latin_share([info[i]["snippet"]["title"]]) >= 0.8))]
    found, look = [], []
    for i in dict.fromkeys(winners + ordinary):
        c = info.get(i)
        # Lifetime average includes the newest videos, so allow some slack before looking closer.
        if not c or i in seen or not is_small(c, args.max_videos) or average_views(c) < args.min_views * 0.5:
            continue
        look.append(c)
    with ThreadPoolExecutor(8) as pool:
        uploads = list(pool.map(yt.uploads, look))
    for c, videos in zip(look, uploads):
        s = study(c, videos, now)
        if s and qualifies(s, args.min_views) and (args.any_language or is_english(c, videos)):
            seen.add(c["id"]); found.append(s)
    found.sort(key=lambda c: -c["median"])
    n = {"name": name, "channels": found, "rpm": cfg["shorts_rpm"], "effort": cfg["effort"], "risk": cfg["policy_risk"],
         "typical_views": statistics.median(c["median"] for c in found) if found else 0,
         "ordinary_n": len(base), "ordinary_views": statistics.median(base) if base else None,
         "odds": sum(v >= args.min_views for v in base) / len(base) if base else None}
    n["score"] = score(n)
    return n


# ---------------- output ----------------
def short_num(x):
    if x is None:
        return "?"
    for size, unit in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if x >= size:
            return f"{x / size:.1f}".rstrip("0").rstrip(".") + unit
    return f"{x:.0f}"


def needed(n):
    """How many Shorts at this niche's breakout level it takes to reach YouTube's 90-day bar."""
    return f"{-(-PAID_VIEWS // max(int(n['typical_views']), 1)):,}" if n["channels"] else "-"


def compare(niches, args, now):
    """Adds the change since the last run with the same settings, then saves this run."""
    f = DATA / "history.json"
    runs = json.loads(f.read_text()) if f.exists() else []
    runs = [r for r in runs if parse_time(r["time"]) > now - timedelta(days=KEEP_HISTORY_DAYS)]
    setup = [args.days, args.max_videos, args.min_views, args.region, args.any_language]
    for n in niches:
        old = next((r["found"][n["name"]] for r in reversed(runs) if r["setup"] == setup and n["name"] in r["found"]), None)
        n["change"] = None if old is None else len(n["channels"]) - old
    runs.append({"time": iso(now), "setup": setup, "found": {n["name"]: len(n["channels"]) for n in niches}})
    f.write_text(json.dumps(runs, indent=1))


def write_csv(niches):
    with (DATA / "channels.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["niche", "channel", "country", "link", "subscribers", "videos", "median_views", "average_views",
                    "share_over_100k", "days_active"])
        for n in niches:
            for c in n["channels"]:
                title = "'" + c["title"] if c["title"][:1] in "=+-@" else c["title"]   # don't let Excel run it
                w.writerow([n["name"], title, c["country"], f"https://www.youtube.com/channel/{c['id']}/shorts",
                            "" if c["subs"] is None else c["subs"], c["videos"], round(c["median"]), round(c["average"]),
                            f"{c['hit_share']:.2f}", c["days_active"]])


CSS = """body{font:16px/1.5 system-ui,sans-serif;max-width:1000px;margin:0 auto;padding:24px 16px;color:#1b1f24;background:#fff}
h1{font-size:28px;margin:0 0 4px}h2{font-size:20px;margin:40px 0 4px}p{margin:6px 0;max-width:75ch}.dim{color:#5b6570}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;margin:16px 0;font-variant-numeric:tabular-nums}
th,td{text-align:right;padding:8px 10px;border-bottom:1px solid #dde1e6;white-space:nowrap}th:first-child,td:first-child{text-align:left}
th{font-size:13px;line-height:1.3;color:#5b6570;white-space:normal;vertical-align:bottom}.ch{border-top:1px solid #dde1e6;padding:14px 0}.v{display:flex;gap:10px;flex-wrap:wrap;margin-top:8px}
.v a{width:200px;font-size:13px;line-height:1.35;overflow-wrap:anywhere}.v img{width:200px;height:112px;object-fit:cover;border-radius:6px;display:block;background:#dde1e6}
a{color:#0b5cad}@media(prefers-color-scheme:dark){body{background:#14171a;color:#e6e9ec}.dim,th{color:#9aa4ae}th,td,.ch{border-color:#30363c}a{color:#7ab8f5}}"""


def write_html(niches, args, now, note=""):
    e = lambda x: html.escape(str(x), quote=True)
    rows, parts = "", ""
    for n in niches:
        lo, hi = n["rpm"]
        change = "" if n["change"] is None else f" ({n['change']:+d})"
        odds = "?" if n["odds"] is None else f"{n['odds']:.0%} of {n['ordinary_n']}"
        rows += (f"<tr><td>{e(n['name'])}</td><td>{n['score']:.0f}</td><td>{len(n['channels'])}{change}</td>"
                 f"<td>{short_num(n['typical_views']) if n['channels'] else '-'}</td><td>{short_num(n['ordinary_views'])}</td>"
                 f"<td>{odds}</td><td>{needed(n)}</td><td>${lo * 1000:,.0f}-{hi * 1000:,.0f}</td><td>{e(n['risk'])}</td><td>{n['effort']}/5</td></tr>")
        if not n["channels"]:
            continue
        parts += f"<h2>{e(n['name'])}</h2>"
        for c in n["channels"]:
            vids = "".join(f"<a href='https://www.youtube.com/shorts/{e(v['id'])}'><img loading='lazy' alt='' src='{e(v['thumb'])}'>"
                           f"{e(v['title'])}<br><span class='dim'>{short_num(v['views'])} views</span></a>" for v in c["top"])
            parts += (f"<div class='ch'><a href='https://www.youtube.com/channel/{e(c['id'])}/shorts'><b>{e(c['title'])}</b></a>"
                      f"<div class='dim'>Country {e(c['country'])}. {c['videos']} videos in {c['days_active']} days, {short_num(c['subs'])} subscribers. "
                      f"Middle video {short_num(c['median'])} views, average {short_num(c['average'])}, "
                      f"{c['hit_share']:.0%} over 100K.</div><div class='v'>{vids}</div></div>")
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>YouTube niche finder</title><style>{CSS}</style></head><body><h1>YouTube niche finder</h1>
<p class="dim">{now:%d %b %Y %H:%M} UTC. Region {e(args.region)}. Videos from the last {args.days} days. Breakout = under {args.max_videos} videos,
averaging at least {short_num(args.min_views)} views.</p>{f'<p><b>{e(note)}</b></p>' if note else ''}
<div class="scroll"><table><tr><th>Niche</th><th>Score</th><th>Breakout channels</th><th>Their typical views</th><th>Ordinary channel's views</th>
<th>Ordinary channels that break out</th><th>Shorts needed to get paid</th><th>Guessed $ per 1M views</th><th>Policy risk</th><th>Effort</th></tr>{rows}</table></div>
<p><b>How to read it.</b> "Ordinary" channels are small channels picked by recent uploads instead of by views. They show what usually happens;
breakout channels show what can happen. A number in brackets is the change since your last run.</p>
<p><b>Shorts needed to get paid.</b> From 1 February 2027 a new channel needs 1,000 subscribers and 20 million qualified Shorts views within
90 days (or 8,000 watch hours of long videos in a year) before ads pay anything. This column is how many Shorts that takes if every one does as well as
a breakout channel's middle video. Qualified views are lower than public views, so treat it as a minimum.</p>
<p><b>What is guessed.</b> YouTube does not publish earnings, so dollars, policy risk and effort are estimates from niches.json. The score uses them.
The tool also can't tell whether a channel is faceless: judge that from the pictures below.
Non-English channels are removed where YouTube's tags show it, but some slip through. A channel can also appear under a niche it only loosely fits.</p>{parts}</body></html>"""
    (DATA / "report.html").write_text(page, encoding="utf-8")


def load_key():
    if os.getenv("YOUTUBE_API_KEY"):
        return os.environ["YOUTUBE_API_KEY"].strip()
    f = HERE / ".env"
    for line in f.read_text(encoding="utf-8-sig").splitlines() if f.exists() else []:
        k, _, v = line.partition("=")
        if k.strip() == "YOUTUBE_API_KEY":
            return v.strip().strip("\"'")
    return ""


def options(argv=None):
    p = argparse.ArgumentParser(description="Find YouTube Shorts niches where small new channels get big views.")
    p.add_argument("--days", type=int, default=30, help="look at videos from the last N days (default 30)")
    p.add_argument("--max-videos", type=int, default=30, help="channel must have fewer videos than this (default 30, at most 50)")
    p.add_argument("--min-views", type=int, default=100_000, help="average views a channel needs (default 100000)")
    p.add_argument("--region", default="US", help="country code (default US)")
    p.add_argument("--niches", type=int, help="only the first N niches, to save quota")
    p.add_argument("--only", help="only niches whose name contains one of these words, e.g. --only history,scary")
    p.add_argument("--any-language", action="store_true", help="keep channels that aren't in English")
    a = p.parse_args(argv)
    if a.days <= SETTLE_DAYS or not 2 <= a.max_videos <= 50 or a.min_views < 1 or (a.niches is not None and a.niches < 1):
        p.error(f"--days must be over {SETTLE_DAYS}, --max-videos 2 to 50, --min-views and --niches at least 1")
    return a


def main():
    args, now = options(), datetime.now(timezone.utc)
    key = load_key()
    if not key and not os.getenv("CLAUDE_CODE_REMOTE"):   # Claude's cloud sessions add the key on the way out
        sys.exit("No API key. Put YOUTUBE_API_KEY=your-key in niche_finder/.env (see README.md).")
    cfg = {k: v for k, v in json.loads((HERE / "niches.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
    words = [w.strip().lower() for w in (args.only or "").split(",") if w.strip()]
    names = [n for n in cfg if not words or any(w in n.lower() for w in words)][:args.niches]
    if not names:
        sys.exit(f"No niche matches --only {args.only}")
    planned = sum(len(cfg[n]["searches"]) + 1 for n in names)
    print(f"{len(names)} niches, {planned} searches (free limit: about 100 a day)")
    niches, seen, note = [], set(), ""
    with httpx.Client() as client:
        yt = YouTube(client, key)
        for name in names:
            try:
                n = analyse(yt, name, cfg[name], args, now, seen)
            except ApiError as err:
                note = f"Stopped at '{name}' ({len(niches)} of {len(names)} niches done): {err}"
                print(note)
                break
            niches.append(n)
            print(f"  {name}: {len(n['channels'])} breakout channel(s)")
    print(f"used {yt.searches} searches + {yt.other} other calls")
    if not niches:
        sys.exit(1)
    DATA.mkdir(exist_ok=True)
    niches.sort(key=lambda n: -n["score"])
    compare(niches, args, now); write_csv(niches); write_html(niches, args, now, note)
    print("\nScore  Niche")
    for n in niches:
        print(f"{n['score']:5.0f}  {n['name']}: {len(n['channels'])} breakout, typical {short_num(n['typical_views'])} views")
    print(f"\nOpen {DATA / 'report.html'}")
    if note:
        sys.exit(1)


if __name__ == "__main__":
    main()
