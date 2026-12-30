"""python elevenlabs.py STORY OUTDIR [FOLDER] : read the story with an ElevenLabs voice -> OUTDIR/voice_ID.wav + words_ID.json. Then run sound.py as usual.
The key is added by the network proxy, never written here. FOLDER reuses readings already made there (only missing speakers are read), so it costs no credits.
"model": "eleven_flash_v2_5" on every line of a speaker = half the credits, but tones are ignored.
In lines.json: "tone" = how to say it, e.g. "[whispers]"; "read" = spoken text when it differs from the caption (same number of words)."""
import base64, json, os, subprocess, sys, urllib.error, urllib.request
from pathlib import Path
import numpy as np, soundfile as sf
HERE, OUT = Path(__file__).parent, Path(sys.argv[2]); LINES = json.loads((HERE / "stories" / sys.argv[1] / "lines.json").read_text()); GEORGE = os.environ.get("VOICE", "JBFqnCBsd6RMkjVDRZzb")   # VOICE=<id> picks another speaker
GROUPS = {}
for l in LINES: GROUPS.setdefault(l.get("voice", GEORGE), []).append(l)       # "voice" on a line = another speaker, read in a separate go
def read(num, who, LINES):
    tag = f"_{num}" if num else ""; text, spans = "", []
    for l in LINES:
        text += (l["tone"] + " " if "tone" in l and "model" not in l else ""); i = len(text); text += l.get("read", l["text"]); spans.append((l, i, len(text))); text += "\n\n"
    if len(sys.argv) > 3 and (Path(sys.argv[3]) / f"al{tag}.json").exists(): src = Path(sys.argv[3]); al = json.loads((src / f"al{tag}.json").read_text())[0]
    else:
        body = {"text": text, "model_id": LINES[0].get("model", "eleven_v3"), "voice_settings": {"stability": .35 if "model" in LINES[0] else .5, "similarity_boost": .8}}
        try: r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{who}/with-timestamps?output_format=mp3_44100_128", json.dumps(body).encode(), {"Content-Type": "application/json"}), timeout=120))
        except urllib.error.HTTPError as e: sys.exit(f"ElevenLabs said no ({e.code}): {e.read()[:400].decode()}")
        src, al = OUT, r["alignment"]; (OUT / f"full{tag}.mp3").write_bytes(base64.b64decode(r["audio_base64"])); (OUT / f"al{tag}.json").write_text(json.dumps([al]))
    assert "".join(al["characters"]).lower() == text.lower(), "the reading does not match lines.json"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src / f"full{tag}.mp3", "-ac", "1", "-ar", "44100", OUT / f"full{tag}.wav"], check=True)
    x, sr = sf.read(OUT / f"full{tag}.wav"); b, e = al["character_start_times_seconds"], al["character_end_times_seconds"]
    n = int(.01 * sr); loud = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, "same")) > .012
    for k, (l, i, j) in enumerate(spans):
        lo = (e[spans[k - 1][2] - 1] + b[i]) / 2 if k else 0; hi = (e[j - 1] + b[spans[k + 1][1]]) / 2 if k + 1 < len(spans) else len(x) / sr
        on = np.flatnonzero(loud[int(lo * sr):int(hi * sr)]); s = max(0, lo + on[0] / sr - .03); t = min(len(x) / sr, lo + on[-1] / sr + .08)
        v = x[int(s * sr):int(t * sr)].copy(); f = int(.02 * sr); v[:f] *= np.linspace(0, 1, f); v[-f:] *= np.linspace(1, 0, f); sf.write(OUT / f"voice_{l['id']}.wav", v, sr)
        w = [p for p in range(i, j) if p == i or text[p - 1] == " "]; assert len(w) == len(l["text"].split()), l["id"]
        edge = [0] + [b[p] - s for p in w[1:]] + [len(v) / sr]; (OUT / f"words_{l['id']}.json").write_text(json.dumps([round(float(q), 3) for q in edge]))
        print(l["id"], round(len(v) / sr, 2), "sec")
for n, (who, ls) in enumerate(GROUPS.items()): read(n, who, ls)
