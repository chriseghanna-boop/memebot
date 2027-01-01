"""python sound.py STORY OUTDIR : voice (stand-in), timing for every line, and all sound effects -> OUTDIR/timing.json, OUTDIR/mix.wav
To use a real recording, save each line of lines.json as OUTDIR/voice_ID.wav (e.g. voice_howl.wav, 44.1 kHz mono).
Pictures, captions and effects follow the length of whatever voice is used."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
STORY, OUT, SR = Path(__file__).parent / "stories" / sys.argv[1], Path(sys.argv[2]), 44100
LINES = json.loads((STORY / "lines.json").read_text())
VO = {"lang": "en-GB", "rate": .80, "tempo": 1.08, **(json.loads((STORY / "voice.json").read_text()) if (STORY / "voice.json").exists() else {})}
def voice(l):
    f = OUT / f"voice_{l['id']}.wav"
    if not f.exists():
        raw, f = OUT / f"tts_{l['id']}.wav", OUT / f"guide_{l['id']}.wav"
        subprocess.run(["pico2wave", "-l", VO["lang"], "-w", raw, l.get("say", l["text"]).replace("...", ",")], check=True)
        trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", raw, "-af", f"asetrate=16000*{l.get('rate', VO['rate'])},aresample={SR},atempo={VO['tempo']},{trim},{trim}", "-ac", "1", f], check=True)
    v, sr = sf.read(f); assert sr == SR and v.ndim == 1, f"{f} must be 44.1 kHz mono"
    return v / np.abs(v).max()
with ThreadPoolExecutor(4) as ex: V = list(ex.map(voice, LINES))
t0, words, L, W = 0.0, [], {}, {}
for n, (l, v) in enumerate(zip(LINES, V)):
    s = t0 + l["gap"]; t0 = e = s + len(v) / SR; L[l["id"]] = (s, e)
    if l.get("card"): continue                                   # the title card shows this line instead of a caption
    ws = l["text"].split(); size = np.array([len(w) + 2 + 2 * w.endswith((",", ".")) for w in ws]); edge = np.r_[0, np.cumsum(size) / size.sum()] * (e - s) + s
    f = OUT / f"words_{l['id']}.json"                              # exact word times, when the voice came with them
    if f.exists(): edge = np.array(json.loads(f.read_text())) + s
    W[l["id"]] = [round(float(x), 3) for x in edge]                  # when each word starts
    words += [{"w": w, "s": round(edge[i], 3), "e": round(edge[i + 1], 3), "line": n} for i, w in enumerate(ws)]
END = round(t0 + VO.get("tail", 1.3), 2)
(OUT / "timing.json").write_text(json.dumps({"end": END, "words": words, "lines": [{"id": k, "s": round(s, 3), "e": round(e, 3), "w": W.get(k, [])} for k, (s, e) in L.items()]}))
rng = np.random.default_rng(7); N = int(SR * END); fx, wet, vox = np.zeros(N), np.zeros(N), np.zeros(N)
def band(x, lo, hi): return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
def put(x, at, vol, rev=0.0, bus=None):
    i = int(max(at, 0) * SR); x = x[:max(N - i, 0)]; (fx if bus is None else bus)[i:i + len(x)] += x * vol; wet[i:i + len(x)] += x * vol * rev
T = lambda d: np.arange(int(SR * d)) / SR
noise = lambda t: rng.normal(size=len(t))
def tone(freq, amps):
    ph = 2 * np.pi * np.cumsum(freq) / SR; return sum(a * np.sin(ph * (k + 1)) for k, a in enumerate(amps))
S = lambda k, d=0: L[k][0] + d
E = lambda k, d=0: L[k][1] + d
for l, v in zip(LINES, V): put(v, S(l["id"]), .66, .2, vox)
# ---------- sounds ----------
def howl(d, f0):
    t = T(d); p = t / d; f = f0 * np.interp(p, [0, .12, .3, .75, 1], [.62, .95, 1.12, 1.05, .7]) * (1 + .012 * np.sin(2 * np.pi * 5.5 * t))
    return (tone(f, [1, .55, .22, .1, .05]) + band(noise(t), 500, 1800) * .12) * np.interp(p, [0, .1, .7, 1], [0, 1, .8, 0]) / 1.8
def whine(d, f0):
    t = T(d); p = t / d; return tone(f0 * (1 + .22 * np.sin(np.pi * p)) * (1 + .02 * np.sin(2 * np.pi * 11 * t)), [1, .3, .1]) * np.sin(np.pi * p) ** .7
def hit(d=2.2):
    x = T(d); return np.sin(2 * np.pi * np.cumsum(34 + 60 * np.exp(-x * 9)) / SR) * np.exp(-x * 2.3) + sum(np.sin(2 * np.pi * f * x) for f in (311, 330, 466, 659, 698)) * .09 * np.exp(-x * 2.6) + noise(x) * .25 * np.exp(-x * 28)
def riser(d):
    r = T(d); return tone(np.interp(r, [0, d], [180, 620]), [1, .7, .5]) * (r / d) ** 2.5 + band(noise(r), 300, 3000) * (r / d) ** 3
def bell(f, d=1.6):
    x = T(d); return (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 6)) * np.exp(-x * 3.2)
def clink(d=.9):
    x = T(d); return sum(np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, k in ((2310, 9), (3720, 12), (5480, 16), (1170, 14))) * .4 + noise(x) * np.exp(-x * 160)
def cry(d):                                      # one baby wail: a buzzy note through two vowel bands
    t = T(d); p = t / d; f = np.interp(p, [0, .2, .7, 1], [380, 520, 480, 340]) * (1 + .02 * np.sin(2 * np.pi * 7 * t)); b = tone(f, [1 / (k + 1) ** .6 for k in range(12)])
    return (band(b, 800, 1400) + .6 * band(b, 2500, 3600)) * np.interp(p, [0, .12, .75, 1], [0, 1, .8, 0]) * (1 + .3 * np.sin(2 * np.pi * 23 * t))
EFFECTS = (STORY / "effects.py").read_text()
exec(compile(EFFECTS.split("# LEVELS\n")[0], "effects", "exec"))
# ---------- background, ducking, space ----------
t = np.arange(N) / SR; bed = np.ones(N)
def level(a, b, v):                              # smooth volume change of the night background between two times
    global bed; bed *= 1 + (v - 1) * np.clip((t - a) / .06, 0, 1) * np.clip((b - t) / .06, 0, 1)
exec(compile(EFFECTS.split("# LEVELS\n")[1], "levels", "exec"))
bed *= np.interp(t, [0, .6, END - .3, END], [.3, 1, 1, .4])
fx += (tone(np.full(N, 48.), [1, .5, .3, .2]) + tone(np.full(N, 50.9), [.8, .4, .25, .15])) * .055 * bed * (1 + .3 * np.sin(2 * np.pi * .23 * t))
if globals().get("crickets", 1): fx += band(noise(t), 4200, 5200) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 17 * t))) * (np.sin(2 * np.pi * .8 * t) > -.2) * .03 * bed
i = T(2.2); ir = noise(i) * np.exp(-i * 3); ir /= np.sqrt((ir ** 2).sum()); room = band(fftconvolve(wet, ir)[:N], 150, 5000) * .4
talk = np.minimum(sosfilt(butter(1, 5, fs=SR, output="sos"), np.abs(vox)) * 9, 1)   # turn effects down while someone speaks
mix = np.tanh(((fx + room) * (1 - globals().get("DUCK", .45) * talk) + vox) * 1.25); sf.write(OUT / "mix.wav", mix / np.abs(mix).max() * .93, SR)
print(f"{END} seconds"); print({k: round(s, 1) for k, (s, e) in L.items()})
