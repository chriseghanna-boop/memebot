"""python sound.py OUTDIR : makes the voice (stand-in), word timings, howl, whine, drone and hits -> OUTDIR/words.json, OUTDIR/mix.wav
To use a real recording, save each line as OUTDIR/voice1.wav ... voice6.wav (44.1 kHz mono) and it is used instead."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
HERE, OUT, SR, END = Path(__file__).parent, Path(sys.argv[1]), 44100, 15
rng = np.random.default_rng(7); mix = np.zeros(SR * END); wet = np.zeros(SR * END)
band = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
def put(x, at, vol, rev=0.0):
    i = int(at * SR); x = x[:len(mix) - i]; mix[i:i + len(x)] += x * vol; wet[i:i + len(x)] += x * vol * rev
T = lambda d: np.arange(int(SR * d)) / SR
def tone(freq, amps):                         # harmonics on a moving pitch
    ph = 2 * np.pi * np.cumsum(freq) / SR; return sum(a * np.sin(ph * (k + 1)) for k, a in enumerate(amps))
words = []
for n, l in enumerate(json.loads((HERE / "lines.json").read_text())):
    f = OUT / f"voice{n + 1}.wav"
    if not f.exists():
        raw = OUT / f"tts{n + 1}.wav"
        subprocess.run(["pico2wave", "-l", "en-GB", "-w", raw, l["text"].replace("...", ",")], check=True)
        trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        f = OUT / f"guide{n + 1}.wav"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", raw, "-af", f"asetrate=16000*0.80,aresample={SR},atempo=1.08,{trim},{trim}", "-ac", "1", f], check=True)
    v, _ = sf.read(f); v = v / np.abs(v).max(); put(v, l["at"], .62, .22)
    ws = l["text"].split(); size = np.array([len(w) + 2 + 2 * w.endswith((",", ".")) for w in ws]); edge = np.r_[0, np.cumsum(size) / size.sum()] * len(v) / SR + l["at"]
    words += [{"w": w, "s": round(edge[i], 3), "e": round(edge[i + 1], 3), "line": n} for i, w in enumerate(ws)]
(OUT / "words.json").write_text(json.dumps(words))
def howl(d, f0):
    t = T(d); p = t / d; f = f0 * np.interp(p, [0, .12, .3, .75, 1], [.62, .95, 1.12, 1.05, .7]) * (1 + .012 * np.sin(2 * np.pi * 5.5 * t))
    return (tone(f, [1, .55, .22, .1, .05]) + band(rng.normal(size=len(t)), 500, 1800) * .12) * np.interp(p, [0, .1, .7, 1], [0, 1, .8, 0]) / 1.8
put(howl(3.0, 430), .3, .24, 1.1); put(howl(1.5, 350), 2.2, .05, 1.2); put(howl(.75, 430), 3.9, .16, 1.0)
def whine(d, f0):
    t = T(d); p = t / d; f = f0 * (1 + .22 * np.sin(np.pi * p)) * (1 + .02 * np.sin(2 * np.pi * 11 * t)); return tone(f, [1, .3, .1]) * np.sin(np.pi * p) ** .7
for a, d, f in [(5.0, .5, 900), (5.75, .4, 980), (6.45, .55, 1020), (7.12, .4, 1100), (9.2, .5, 1050)]: put(whine(d, f), a, .085, .6)
t = T(END); hush = np.interp(t, [0, 1, 7.42, 7.5, 7.93, 7.96, 14.4, 15], [0, 1, 1.5, 0, 0, 1.5, 1.2, 0])
mix += (tone(np.full(len(t), 48.), [1, .5, .3, .2]) + tone(np.full(len(t), 50.9), [.8, .4, .25, .15])) * .055 * hush * (1 + .3 * np.sin(2 * np.pi * .23 * t))
mix += band(rng.normal(size=len(t)), 4200, 5200) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 17 * t))) * (np.sin(2 * np.pi * .8 * t) > -.2) * .03 * hush
r = T(1.7); put(tone(np.interp(r, [0, 1.7], [180, 620]), [1, .7, .5]) * (r / 1.7) ** 2.5 + band(rng.normal(size=len(r)), 300, 3000) * (r / 1.7) ** 3, 5.75, .07, .5)
def hit(d=2.2):
    x = T(d); boom = np.sin(2 * np.pi * np.cumsum(34 + 60 * np.exp(-x * 9)) / SR) * np.exp(-x * 2.3)
    return boom + sum(np.sin(2 * np.pi * f * x) for f in (311, 330, 466, 659, 698)) * .09 * np.exp(-x * 2.6) + rng.normal(size=len(x)) * .25 * np.exp(-x * 28)
put(hit(), 7.95, .5, .5); put(hit(), 12.62, .5, .5)
i = T(2.2); ir = rng.normal(size=len(i)) * np.exp(-i * 3); ir /= np.sqrt((ir ** 2).sum())
mix += band(fftconvolve(wet, ir)[:len(mix)], 150, 5000) * .4; mix = np.tanh(mix * 1.25); sf.write(OUT / "mix.wav", mix / np.abs(mix).max() * .93, SR)
