"""eBay UK deal finder.

Searches eBay UK (official Browse API) for Buy It Now items under your budget
that look underpriced compared with what similar items are listed for, and
estimates the profit if you resold them.

Usage:
    python deal_finder.py            # search everything in watchlist.txt
    python deal_finder.py --budget 15 --min-profit 10

Keys come from a .env file next to this script (see .env.example).
Only uses the Python standard library.
"""

import argparse
import base64
import csv
import json
import os
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN_URL = "https://api.ebay.com/identity/v1/oauth2/token"
SEARCH_URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"
SCOPE = "https://api.ebay.com/oauth/api_scope"

# Listings with these words are usually not the real item, or are broken.
JUNK_WORDS = [
    "box only", "empty box", "spares", "repair", "faulty", "broken", "for parts",
    "replica", "fake", "inspired", "laces", "insoles", "sticker", "keyring",
    "keychain", "patch", "badge", "poster", "photo", "picture", "manual only",
    "case only", "cover only", "read description", "damaged", "custom",
]

# Asking prices run higher than what things actually sell for, so the
# estimated resale price is the typical asking price times this.
SOLD_VS_ASKING = 0.75


def load_env():
    path = os.path.join(HERE, ".env")
    if not os.path.exists(path):
        return
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def load_watchlist(path):
    """Each line: correct search | misspelling, misspelling ..."""
    entries = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            main, _, extra = line.partition("|")
            main = main.strip()
            variants = [v.strip() for v in extra.split(",") if v.strip()]
            entries.append((main, variants))
    return entries


def http_json(url, headers, data=None):
    req = urllib.request.Request(url, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:500]
        raise RuntimeError(f"eBay returned {e.code}: {body}") from None


def get_token(app_id, cert_id):
    creds = base64.b64encode(f"{app_id}:{cert_id}".encode()).decode()
    data = urllib.parse.urlencode(
        {"grant_type": "client_credentials", "scope": SCOPE}
    ).encode()
    resp = http_json(
        TOKEN_URL,
        {
            "Content-Type": "application/x-www-form-urlencoded",
            "Authorization": f"Basic {creds}",
        },
        data,
    )
    return resp["access_token"]


def search(token, query, max_price=None, limit=200):
    filters = [
        "buyingOptions:{FIXED_PRICE}",
        "itemLocationCountry:GB",
        "deliveryCountry:GB",
        "priceCurrency:GBP",
    ]
    if max_price is not None:
        filters.append(f"price:[..{max_price}]")
    params = {"q": query, "limit": str(limit), "filter": ",".join(filters)}
    url = SEARCH_URL + "?" + urllib.parse.urlencode(params)
    resp = http_json(
        url,
        {
            "Authorization": f"Bearer {token}",
            "X-EBAY-C-MARKETPLACE-ID": "EBAY_GB",
        },
    )
    return resp.get("itemSummaries", [])


def total_cost(item):
    price = float(item.get("price", {}).get("value", 0))
    ship = 0.0
    options = item.get("shippingOptions") or []
    if options:
        ship = float(options[0].get("shippingCost", {}).get("value", 0) or 0)
    return round(price + ship, 2)


def category_of(item):
    cats = item.get("categories") or []
    return cats[0].get("categoryId") if cats else None


def is_junk(title):
    t = title.lower()
    return any(w in t for w in JUNK_WORDS)


def market_prices(items):
    """Typical asking price per eBay category, plus an overall typical price."""
    by_cat = {}
    all_prices = []
    for it in items:
        if is_junk(it.get("title", "")):
            continue
        cost = total_cost(it)
        if cost <= 0:
            continue
        all_prices.append(cost)
        by_cat.setdefault(category_of(it), []).append(cost)
    medians = {c: statistics.median(p) for c, p in by_cat.items() if len(p) >= 5}
    overall = statistics.median(all_prices) if len(all_prices) >= 5 else None
    return medians, overall


def score(item, medians, overall, budget, min_profit, postage, fee_rate):
    """Return a deal dict if the item looks like a good flip, else None."""
    title = item.get("title", "")
    if is_junk(title):
        return None
    cost = total_cost(item)
    if cost <= 0 or cost > budget:
        return None
    typical = medians.get(category_of(item), overall)
    if not typical:
        return None
    if cost > typical * 0.5:  # must be at most half the usual asking price
        return None
    resale = typical * SOLD_VS_ASKING
    profit = resale * (1 - fee_rate) - postage - cost
    if profit < min_profit:
        return None
    return {
        "title": title,
        "cost": cost,
        "typical_asking": round(typical, 2),
        "est_resale": round(resale, 2),
        "est_profit": round(profit, 2),
        "condition": item.get("condition", ""),
        "url": item.get("itemWebUrl", ""),
    }


def main():
    ap = argparse.ArgumentParser(description="Find underpriced items on eBay UK.")
    ap.add_argument("--budget", type=float, default=15, help="max you'd pay incl. postage (default 15)")
    ap.add_argument("--min-profit", type=float, default=10, help="min estimated profit in £ (default 10)")
    ap.add_argument("--postage", type=float, default=3.5, help="your cost to post it on (default 3.50)")
    ap.add_argument("--fee", type=float, default=0.0,
                    help="selling fee as a fraction, e.g. 0.13 (default 0: eBay UK and Vinted charge private sellers no selling fee)")
    ap.add_argument("--watchlist", default=os.path.join(HERE, "watchlist.txt"))
    ap.add_argument("--out", default=os.path.join(HERE, "deals.csv"))
    args = ap.parse_args()

    load_env()
    app_id = os.environ.get("EBAY_APP_ID")
    cert_id = os.environ.get("EBAY_CERT_ID")
    if not app_id or not cert_id:
        sys.exit("Missing keys: put EBAY_APP_ID and EBAY_CERT_ID in a .env file (see .env.example).")

    token = get_token(app_id, cert_id)
    deals, seen = [], set()

    for main_query, variants in load_watchlist(args.watchlist):
        print(f"Checking: {main_query} ...", flush=True)
        try:
            medians, overall = market_prices(search(token, main_query))
            for q in [main_query] + variants:
                for item in search(token, q, max_price=args.budget):
                    if item.get("itemId") in seen:
                        continue
                    d = score(item, medians, overall, args.budget,
                              args.min_profit, args.postage, args.fee)
                    if d:
                        seen.add(item["itemId"])
                        d["search"] = q
                        deals.append(d)
        except RuntimeError as e:
            print(f"  skipped ({e})")

    deals.sort(key=lambda d: d["est_profit"], reverse=True)

    if not deals:
        print("\nNo deals found this time. Try again later or add more searches to watchlist.txt.")
        return

    print(f"\nFound {len(deals)} possible deals (best first):\n")
    for d in deals:
        print(f"£{d['cost']:>6.2f}  ->  resell ~£{d['est_resale']:.0f}  "
              f"(profit ~£{d['est_profit']:.0f})  {d['title'][:70]}")
        print(f"          {d['url']}")

    fields = ["est_profit", "cost", "est_resale", "typical_asking",
              "title", "condition", "search", "url"]
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for d in deals:
            w.writerow({k: d[k] for k in fields})
    print(f"\nSaved to {args.out}  ({datetime.now():%d %b %Y %H:%M})")
    print("Always check photos, condition and that it's genuine before buying.")


if __name__ == "__main__":
    main()
