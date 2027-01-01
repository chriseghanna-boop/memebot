"""python stories/axe/sound_axe.py OUT.wav : music and effects for the movement test (no voice). Borrows the instruments of the sword and giant films."""
import sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
ST = Path(__file__).parent.parent; SR, END = 44100, 16.9
src = (ST.parent / "sound.py").read_text(); rng = np.random.default_rng(7); N = int(SR*END); fx, wet, vox = np.zeros(N), np.zeros(N), np.zeros(N)
exec(src[src.index("def band("):src.index("S = lambda")]); exec(src[src.index("# ---------- sounds"):src.index("EFFECTS =")])
import ast
def tools(f):                                             # only the instruments (functions), not the tunes and hits of that film
    t = ast.parse(f.read_text()); keep = [n for n in t.body if isinstance(n, ast.FunctionDef) and n.name not in ("put", "band", "roar", "song") or isinstance(n, ast.Assign) and (isinstance(n.value, (ast.Lambda, ast.Dict)) or isinstance(n.targets[0], ast.Name) and n.targets[0].id in ("JIG", "JB", "THEME", "CH_", "MIN"))]
    exec(compile(ast.Module(keep, []), f.parent.name, "exec"), globals())
for n in ("egg", "thirteen", "watch", "bigsword", "giant"): tools(ST/n/"effects.py")
pop = lambda at, v, a=300, b=1100: put(np.sin(2*np.pi*np.cumsum(np.linspace(a, b, int(.1*SR)))/SR)*np.sin(np.pi*T(.1)[:int(.1*SR)]/.1), at, v, .3)
def slide(at, d, f0, f1, v): x = T(d); f = np.linspace(f0, f1, len(x))*(1+.015*np.sin(2*np.pi*6*x)); put(tone(f, [1, .3, .12])*np.sin(np.pi*np.minimum(x/d, 1))**.6, at, v, .4)
def chord(at, d, ms, v, a=.05): [put(brass(m, d, a), at, .16*v, .5) for m in ms[:3]]; put(strings([m+12 for m in ms], d, a, .3), at, .22*v, .5); put(choir([m+12 for m in ms[1:]], d, a, .3), at, .20*v, .7); put(big(1), at, .55*v, .4)
def splashy(at, d, v): put(pour(d, 1., .05, 400, 7000), at, v, .4)
# a happy village drum at the start
for i in range(4): put(drum(.8, 90 if i % 2 == 0 else 130), .02+i*.15, .22, .2)
# 1. thunder hammer
put(whoosh(.45), .10, .25, .3); put(shing(.6), .30, .10, .5); put(air(.22, 300, 3200, .8), .42, .50, .3); H = .60
boom2(H, 1.0); thunder(H+.02, .8); put(clang(1.0, 300), H, .22, .5); [put(un(band(noise(T(.05)), 1800, 9000))*np.exp(-T(.05)*60), H+.06+i*.06+rng.uniform(0, .03), .16*(1-i/10), .3) for i in range(9)]
cheer(H+.28, 1.15, .34); chord(H+.50, .55, (50, 57, 62, 66), .55); put(whoosh(.36), 1.42, .55, .2)
# 2. i got this ... clink
run0 = 1.74; pop(run0, .25); [put(brass(m, d, .02), run0+a, .17, .4) for m, a, d in ((62, .16, .12), (62, .30, .10), (69, .42, .42))]; put(ting(2093, .9), 2.04, .08, .6); put(creak(.26, 190), 2.16, .20, .2); put(tock(), 2.36, .30, .3); pop(2.37, .28, 900, 320)
slide(2.40, .44, 1500, 420, .10); put(clang(.9, 760), 2.86, .30, .4); put(clink(.5), 2.86, .22, .4); put(clink(.4), 3.19, .13, .4); [put(brass(m, d, .03), a, .13, .4) for m, a, d in ((58, 3.06, .15), (56, 3.24, .28))]
# 3. everyone laughs
[laugh(3.46+rng.uniform(0, .95), f, int(rng.integers(4, 7)), .17) for f in (210, 320, 265, 390, 450, 240, 350, 410, 290, 225, 330)]; ha(3.50, 4, 120, .42, .17); ha(4.25, 3, 112, .40, .17); [put(drum(.3, 200), a, .18, .2) for a in (4.17, 4.37, 4.56)]; put(whoosh(.2), 4.72, .25, .2)
# 4. quiet, then it glows
heart(4.95, .55); heart(5.45, .55); put(strings((50, 53, 57), 1.0, .3, .3), 4.84, .12, .6); sparkle(5.44, .13, 0, 6, .09); put(choir((62, 69, 74), 1.3, .5, .15), 5.48, .28, .7); put(rumble(1.25, ((0, 0), (1.15, 1), (1.25, .3))), 5.46, .45, .2); put(un(riser(.72)), 5.95, .16, .4); put(big(1), 5.97, .60, .4); put(big(1), 6.30, .60, .4); put(air(.35, 300, 2600, 1.2), 6.34, .35, .3)
# 5. run
q = 1/12.2; war(6.67, 7.74, .95, q*1.0, (50,)); [step(6.67+i*.164, .30, 150 if i % 2 else 180) for i in range(7)]
# 6. hang in the air
put(whoosh(.5), 7.74, .45, .3); put(big(1), 7.74, .7, .5); put(choir((62, 69, 74, 78), 1.05, .15, .1), 7.80, .34, .8); put(strings((62, 69, 74, 78), 1.0, .2, .1), 7.82, .16, .6); heart(8.10, .5); sparkle(7.95, .07, 5, 6, .11); put(shing(.5), 8.35, .12, .5); put(air(.42, 250, 3600, .7), 8.64, .70, .3)
# 7. the hit
fx[int(9.03*SR):int(9.08*SR)] *= .1; boom2(9.08, 1.25); thunder(9.10, 1.0); put(clang(1.2, 240), 9.08, .25, .6); [rock(9.14+i*.035+rng.uniform(0, .02), .22*(1-i/26), rng.uniform(500, 1500)) for i in range(22)]; put(un(band(noise(T(.6)), 700, 8000))*np.exp(-T(.6)*7), 9.08, .35, .5)
# 8. the sea tears open
put(air(1.3, 120, 1500, .6), 9.62, .60, .5); put(rumble(3.9, ((0, .2), (.5, 1), (2.4, .7), (3.9, 0))), 9.55, 1.0, .3); put(pour(3.6, .9, .30, 250, 5200), 9.72, .40, .4)
chord(9.80, .88, (50, 57, 62, 66), 1.25); chord(10.66, .88, (55, 59, 62, 67), 1.25); chord(11.52, .88, (47, 54, 62, 66), 1.25); chord(12.38, .95, (45, 57, 61, 64), 1.25)
for i, (m, d) in enumerate(((74, .43), (78, .43), (79, .65), (78, .22), (74, .43), (78, .43), (76, .86))): a = 9.80+sum(z[1] for z in ((74, .43), (78, .43), (79, .65), (78, .22), (74, .43), (78, .43), (76, .86))[:i]); put(brass(m, d+.06, .03), a, .20, .6); put(brass(m-12, d+.06, .03), a, .16, .5)
[put(drum(.6, 90), 9.80+i*.215, .24*(1 if i % 4 else 1.6), .3) for i in range(16)]
x = T(1.5); f = np.interp(x, [0, .35, .8, 1.5], [190, 420, 330, 210])*(1+.01*np.sin(2*np.pi*5*x)); put(tone(f, [1, .5, .25, .12, .06])*np.sin(np.pi*x/1.5)**.8, 11.15, .20, 1.0); splashy(10.85, .8, .22); splashy(12.75, .9, .30)
# 9. nobody is laughing
fx[int(13.17*SR):int(13.22*SR)] *= .2; x = T(.45); put(un(band(noise(x), 900, 4200))*np.minimum(x/.35, 1)**2*np.minimum((.45-x)/.08, 1), 13.20, .22, .3); [put(un(band(tone(np.linspace(f, f*1.4, int(.3*SR)), [1/(k+1)**.7 for k in range(9)]), 600, 1900))*np.sin(np.pi*np.arange(int(.3*SR))/(.3*SR)), 13.26+.02*i, .09, .4) for i, f in enumerate((230, 310, 380))]
slide(13.54, .26, 900, 300, .10); put(clang(1.3, 210), 13.82, .55, .4); boom2(13.82, .45); put(un(band(tone(np.interp(T(.5), [0, .12, .5], [260, 520, 330]), [1/(k+1)**.6 for k in range(14)]), 500, 2400))*np.sin(np.pi*T(.5)/.5)**.6, 14.02, .30, .4); [(pop(a, .16, 240, 520), step(a+.16, .2, 110)) for a in (14.18, 14.46)]
# 10. hero ... and the rest of the axe
put(whoosh(.35), 14.60, .35, .3); put(ting(2093, 1.4), 15.02, .10, .7); [put(lyre(hz(m), 1.4, .6), 14.98+i*.14, .26, .4) for i, m in enumerate((62, 66, 69, 74, 78, 81))]; put(pour(2.2, .30, .15, 300, 3000), 14.55, .16, .2)
put(creak(.20, 170), 15.60, .18, .2); put(tock(), 15.83, .32, .3); pop(15.84, .26, 900, 320); slide(15.87, .42, 1300, 380, .09); put(clang(.9, 700), 16.31, .34, .4); put(clink(.4), 16.62, .15, .4); [put(pizz(m), a, .32, .3) for m, a in ((69, 16.44), (62, 16.58))]
i = T(2.0); ir = noise(i)*np.exp(-i*3.2); ir /= np.sqrt((ir**2).sum()); room = band(fftconvolve(wet, ir)[:N], 150, 6000)*.38
mix = fx+room; deep = sosfilt(butter(2, 150, fs=SR, output="sos"), mix); mix = mix-.78*deep+.25*band(mix, 900, 7000)   # phones cannot play the deepest part: less of it, so the rest can be louder
mix = np.tanh(mix/np.percentile(np.abs(mix), 99.7)*.80); mix *= np.interp(np.arange(N)/SR, [0, .01, END-.25, END], [0, 1, 1, 0]); sf.write(sys.argv[1], mix*.80, SR)
