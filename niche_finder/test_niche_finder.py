"""Offline tests (no internet, no key): python test_niche_finder.py"""
import json, tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
import httpx
import niche_finder as N

NOW = datetime(2026, 12, 25, tzinfo=timezone.utc)
# id: (video count, views of each video)
CH = {"good": (10, [400_000] * 10), "big": (900, [400_000] * 10), "lucky": (10, [5_000_000] + [500] * 9),
      "dud": (10, [200] * 10), "long": (10, [400_000] * 10), "new": (2, [900_000] * 2), "hindi": (10, [400_000] * 10)}

def fake(req, quota_after=None, calls=[]):
    p, q = req.url.path.rsplit("/", 1)[1], req.url.params
    assert req.headers["x-goog-api-key"] == "K" and "K" not in q.values()
    if p == "search":
        assert q["publishedAfter"] < q["publishedBefore"]
        ids = ["dud"] if q["order"] == "date" else list(CH) + ["good", "deleted"]
        return httpx.Response(200, json={"items": [{"snippet": {"channelId": i}} for i in ids]})
    if p == "channels":
        return httpx.Response(200, json={"items": [
            {"id": i, "snippet": {"title": "<script>x</script>" if i == "good" else i},
             "statistics": {"videoCount": str(CH[i][0]), "viewCount": str(sum(CH[i][1])), "subscriberCount": "5000"},
             "contentDetails": {"relatedPlaylists": {"uploads": "U" + i}}} for i in q["id"].split(",") if i in CH]})
    if p == "playlistItems":
        i = q["playlistId"][1:]
        return httpx.Response(200, json={"items": [{"contentDetails": {"videoId": f"{i}-{k}"}} for k in range(len(CH[i][1]))]})
    out = []
    for vid in q["id"].split(","):
        i, k = vid.split("-")
        out.append({"id": vid, "snippet": {"title": "t", "defaultAudioLanguage": "hi" if i == "hindi" else "en-US", "publishedAt": N.iso(NOW - timedelta(days=5 + int(k)))},
                    "statistics": {"viewCount": str(CH[i][1][int(k)])},
                    "contentDetails": {"duration": "PT12M" if i == "long" else "PT45S"}})
    return httpx.Response(200, json={"items": out})

def yt(handler=fake):
    return N.YouTube(httpx.Client(transport=httpx.MockTransport(handler)), "K")

CFG = {"searches": ["a", "b"], "shorts_rpm": [0.1, 0.4], "effort": 2, "policy_risk": "low"}
args = N.options([])

def test_only_real_breakouts():
    y = yt(); n = N.analyse(y, "x", CFG, args, NOW, set())
    assert [c["id"] for c in n["channels"]] == ["good"]          # not big, lucky, dud, long-form or too new
    assert n["ordinary_views"] == 200 and n["odds"] == 0 and y.searches == 3 and n["score"] > 0
    assert N.needed(n) == "50"                                   # 20M / 400K

def test_channel_counts_once():
    assert N.analyse(yt(), "x", CFG, args, NOW, {"good"})["channels"] == []

def test_language():
    v = lambda tag, title="hello": {"snippet": {"title": title, **({"defaultAudioLanguage": tag} if tag else {})}}
    c = lambda **k: {"snippet": k}
    assert N.is_english(c(country="IN"), [v("en-GB")]) and not N.is_english(c(country="US"), [v("es"), v(None)])
    assert not N.is_english(c(), [v(None, "\u0c05\u0c2e\u0c4d\u0c2e")]) and N.is_english(c(), [v(None)])
    assert not N.is_english(c(country="IN"), [v(None)])
    both = N.analyse(yt(), "x", CFG, N.options(["--any-language"]), NOW, set())
    assert {x["id"] for x in both["channels"]} == {"good", "hindi"}

def test_risk_lowers_score():
    n = N.analyse(yt(), "x", CFG, args, NOW, set())
    assert N.score({**n, "risk": "high"}) < N.score({**n, "risk": "medium"}) < n["score"]

def test_durations():
    assert [N.seconds(d) for d in ("PT45S", "PT3M", "PT1H2M3S", "P1D", "P0D", None)] == [45, 180, 3723, 86400, 0, 0]

def test_errors_are_clear():
    for code, reason, want in ((403, "quotaExceeded", "resets at midnight"), (400, "badRequest", "refused")):
        h = lambda r: httpx.Response(code, json={"error": {"message": "m", "errors": [{"reason": reason}]}})
        try: yt(h).get("search"); assert False
        except N.ApiError as e: assert want in str(e)

def test_output():
    with tempfile.TemporaryDirectory() as d:
        N.DATA = Path(d)
        for want in (None, 0):
            n = N.analyse(yt(), "x", CFG, args, NOW, set())
            N.compare([n], args, NOW); assert n["change"] == want
        empty = {**n, "name": "none", "channels": [], "typical_views": 0, "ordinary_views": None, "odds": None}
        N.write_csv([n, empty]); N.write_html([n, empty], args, NOW)
        page = (Path(d) / "report.html").read_text()
        assert "<script>" not in page and "&lt;script&gt;" in page

def test_niches_file():
    for k, v in json.loads((N.HERE / "niches.json").read_text()).items():
        if k[0] != "_":
            assert v["searches"] and v["policy_risk"] in N.RISK_FACTOR and 1 <= v["effort"] <= 5 and v["shorts_rpm"][0] <= v["shorts_rpm"][1]

if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"): f(); print("ok", name)
