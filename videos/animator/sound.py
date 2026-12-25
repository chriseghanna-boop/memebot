"""python sound.py OUTDIR : voice (stand-in), timing for every line, and all sound effects -> OUTDIR/timing.json, OUTDIR/mix.wav
To use a real recording, save each line of lines.json as OUTDIR/voice_ID.wav (e.g. voice_howl.wav, 44.1 kHz mono).
Pictures, captions and effects follow the length of whatever voice is used."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
HERE, OUT, SR = Path(__file__).parent, Path(sys.argv[1]), 44100
LINES = json.loads((HERE / "lines.json").read_text())
def voice(l):
    f = OUT / f"voice_{l['id']}.wav"
    if not f.exists():
        raw, f = OUT / f"tts_{l['id']}.wav", OUT / f"guide_{l['id']}.wav"
        subprocess.run(["pico2wave", "-l", "en-GB", "-w", raw, l["text"].replace("...", ",")], check=True)
        trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", raw, "-af", f"asetrate=16000*0.80,aresample={SR},atempo=1.08,{trim},{trim}", "-ac", "1", f], check=True)
    v, sr = sf.read(f); assert sr == SR and v.ndim == 1, f"{f} must be 44.1 kHz mono"
    return v / np.abs(v).max()
with ThreadPoolExecutor(4) as ex: V = list(ex.map(voice, LINES))
t0, words, L = 0.0, [], {}
for n, (l, v) in enumerate(zip(LINES, V)):
    s = t0 + l["gap"]; t0 = e = s + len(v) / SR; L[l["id"]] = (s, e)
    if l.get("card"): continue                                   # the title card shows this line instead of a caption
    ws = l["text"].split(); size = np.array([len(w) + 2 + 2 * w.endswith((",", ".")) for w in ws]); edge = np.r_[0, np.cumsum(size) / size.sum()] * (e - s) + s
    words += [{"w": w, "s": round(edge[i], 3), "e": round(edge[i + 1], 3), "line": n} for i, w in enumerate(ws)]
END = round(t0 + 1.3, 2)
(OUT / "timing.json").write_text(json.dumps({"end": END, "words": words, "lines": [{"id": k, "s": round(s, 3), "e": round(e, 3)} for k, (s, e) in L.items()]}))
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
# opening
o = lambda x: np.interp(x, [.7, 4.1, 5.95, 7.95, 9.43], [S("howl"), S("stop"), S("whine"), S("behind"), E("behind")])
put(howl(3.0, 430), .15, .24, 1.1); put(howl(1.5, 350), 2.2, .05, 1.2); put(howl(.75, 430), S("stop", -.2), .16, 1)
for a, d, f in [(5.0, .5, 900), (5.75, .4, 980), (6.45, .55, 1020), (7.05, .35, 1100), (9.2, .5, 1050)]: put(whine(d, f), o(a), .085, .6)
hush = S("behind") - .5; put(riser(1.7), hush - 1.7, .07, .5); put(hit(), S("behind"), .5, .5); put(hit(), S("name"), .5, .5)
# cradle: a slow music box (our own tune) and creaking rope
for i, f in enumerate([659, 784, 740, 659, 587, 659, 494, 0, 587, 659, 622]):
    if f: put(bell(f), S("died", -.2) + i * .48, .075, 1)
for i in range(4):
    x = T(.5); put(band(noise(x) * (np.sin(2 * np.pi * np.cumsum(28 + 30 * x) / SR) > .6), 300, 1100) * np.sin(np.pi * x / .5), S("died") + i * 1.4, .2, .5)
put(hit(1.6), S("angry", 1.0), .28, .6)
# flowers, then flies
for i, f in enumerate([1319, 1568, 1976, 1568, 2349, 1976]): put(bell(f, 1.2), S("smell", .1) + i * .55, .035, 1)
x = T(max(E("rotten", .4) - S("rotten", .3), .5)); put(tone(np.full(len(x), 196.) * (1 + .05 * np.sin(2 * np.pi * 2.3 * x)) * (1 + .03 * np.sin(2 * np.pi * 7 * x)), [1 / (k + 1) for k in range(9)]) * np.sin(np.pi * x / x[-1]), S("rotten", .3), .055)
x = T(1.8); put(tone(np.interp(x, [0, 1.8], [330, 145]), [1, .5, .3]) * np.sin(np.pi * x / 1.8), S("rotten", .2), .08, .7)
# baby in the dark
at = S("baby", -.1)
while at < S("help", -.3): put(cry(.8), at, .16, 1.6); at += 1.05
put(hit(1.3), S("help", -.05), .16, .8); put(riser(1.0), S("dont", -1.35), .06, .5); put(hit(), S("dont", -.03), .62, .5)
x = T(.9); put((tone(np.interp(x, [0, .9], [1500, 700]), [1, .8, .6, .5]) + band(noise(x), 900, 5000) * 1.4) * np.exp(-x * 4), S("dont", -.03), .12, .8)
# birds by day
for i in range(9):
    x = T(.16); put(tone(2600 + 900 * np.sin(2 * np.pi * (9 + i % 3 * 3) * x) + rng.integers(0, 700), [1, .2]) * np.sin(np.pi * x / .16), S("day", -.2) + i * .33 + rng.random() * .12, .04, .5)
put(hit(1.2), E("day", -.4), .12, .6)
q = E("up", -1.0); put(riser(1.0), q - .9, .055, .5); put(hit(), q + .12, .42, .6)
# road
for i, f in enumerate([494, 587, 740, 659, 587, 494, 554, 494]): put(bell(f, 2), S("woman", .1) + i * .62, .05, 1.2)
put(hit(), S("until", .52), .6, .5)
# nail
for d in (.1, 1.5): put(bell(2637, 1.4), S("iron", d), .05, 1)
put(clink(), S("neck", .72), .42, .8); put(hit(1.6), S("neck", .73), .4, .5)
x = T(3); put(sum(np.sin(2 * np.pi * f * x) for f in (262, 330, 392, 523)) * np.sin(np.pi * x / 3) * .3, S("neck", 1.0), .12, .6)
# home: warm chords, one wrong note, a low growl
for i, ch in enumerate([(262, 330, 392), (220, 262, 330), (247, 311, 392)]):
    x = T(2.3); put(sum(np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x) for f in ch) * np.sin(np.pi * x / 2.3), S("human", -.2) + i * 1.75, .03, .5)
x = T(1.3); put(band(tone(np.full(len(x), 62.) * (1 + .1 * np.sin(2 * np.pi * 3 * x)), [1 / (k + 1) ** .5 for k in range(20)]) * (1 + .7 * np.sin(2 * np.pi * 27 * x)), 90, 700) * np.sin(np.pi * x / 1.3), E("wife", -1.2), .07, .2)
# nail out
x = T(1.2); put(band(noise(x), 1800, 5200) * (x / 1.2) ** 2, E("pull", -1.5), .06, .5); put(clink(1.2), E("pull", .1), .35, 1); put(hit(), E("pull", .48), .55, .6)
# stranger and ending
for i, f in enumerate([494, 587, 740, 659, 587, 494, 466]): put(bell(f, 2), S("stranger", .1) + i * .62, .045, 1.2)
put(howl(1.1, 400), S("q1", .1), .06, 1.4)
for a, d, f in [(-.1, .45, 950), (.75, .5, 1050), (1.45, .45, 1120)]: put(whine(d, f), S("q2", a), .1, .6)
put(hit(1.8), S("q2", .4), .34, .6)
# ---------- background, ducking, space ----------
t = np.arange(N) / SR; bed = np.ones(N)
def level(a, b, v):                              # smooth volume change of the night background between two times
    global bed; bed *= 1 + (v - 1) * np.clip((t - a) / .06, 0, 1) * np.clip((b - t) / .06, 0, 1)
level(hush, S("behind") - .02, 0); level(S("dont", -.32), S("dont", -.04), 0); level(S("day", -.3), S("up", -.15), .15); level(S("human", -.3), S("pull", -.3), .25); level(E("pull", .15), E("pull", .45), 0)
bed *= np.interp(t, [0, .6, END - .3, END], [.3, 1, 1, .4])
fx += (tone(np.full(N, 48.), [1, .5, .3, .2]) + tone(np.full(N, 50.9), [.8, .4, .25, .15])) * .055 * bed * (1 + .3 * np.sin(2 * np.pi * .23 * t))
fx += band(noise(t), 4200, 5200) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 17 * t))) * (np.sin(2 * np.pi * .8 * t) > -.2) * .03 * bed
i = T(2.2); ir = noise(i) * np.exp(-i * 3); ir /= np.sqrt((ir ** 2).sum()); room = band(fftconvolve(wet, ir)[:N], 150, 5000) * .4
talk = np.minimum(sosfilt(butter(1, 5, fs=SR, output="sos"), np.abs(vox)) * 9, 1)   # turn effects down while someone speaks
mix = np.tanh(((fx + room) * (1 - .45 * talk) + vox) * 1.25); sf.write(OUT / "mix.wav", mix / np.abs(mix).max() * .93, SR)
print(f"{END} seconds"); print({k: round(s, 1) for k, (s, e) in L.items()})
