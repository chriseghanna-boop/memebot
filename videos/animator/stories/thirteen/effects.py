"""Thirteen. Runs inside sound.py. A plucked lyre tune (warm, then sad), deep drones, sea, gulls, giant footsteps, drips. MUSIC=0 leaves the tunes out."""
import os
from scipy.signal import lfilter
exec((STORY.parent / "egg" / "effects.py").read_text().split("CH = [")[0])
MUSIC = os.environ.get("MUSIC", "1") != "0"; wet[:] *= .3
WS = {}
for w in words: WS.setdefault(LINES[w["line"]]["id"], []).append(w["s"])
Wd = lambda k, n=0, d=0: WS[k][n] + d
# ---------- instruments ----------
_pl = {}
def lyre(f, d=2.2, soft=.5):                              # a plucked string: a burst of noise going round and round
    if (f, d, soft) not in _pl:
        n = int(SR / f - .5); x = np.zeros(int(SR * d)); q = np.random.default_rng(int(f)).uniform(-1, 1, n); q = np.convolve(np.r_[q, q], np.ones(3 + int(soft * 8)) / (3 + int(soft * 8)), "same")[:n]; x[:n] = q - q.mean()
        a = np.zeros(n + 2); a[0] = 1; a[n] = a[n + 1] = -.5 * (.9965 if f < 300 else .994); y = lfilter([1], a, x); _pl[(f, d, soft)] = y / np.abs(y).max() * np.minimum((d - T(d)) * 6, 1)
    return _pl[(f, d, soft)]
def drum(v=1, lo=88): x = T(.5); return (np.sin(2*np.pi*np.cumsum(lo + 40*np.exp(-x*40))/SR) * np.exp(-x*9) + band(noise(x), 300, 1800) * np.exp(-x*60) * .25) * v      # frame drum, middle
def tek(v=1): x = T(.09); return band(noise(x), 1800, 6500) * np.exp(-x*60) * v                                                                                             # frame drum, edge
def pad(fs, d, a=1.2):
    x = T(d); return sum(np.sin(2*np.pi*f*q*x + .6*np.sin(2*np.pi*.17*x + i)) + .3*np.sin(4*np.pi*f*q*x) for i, f in enumerate(fs) for q in (1, 1.0035)) * np.minimum(x/a, 1) * np.minimum((d-x)/a, 1) / len(fs) / 2
def drone(a, b, fs, v):
    x = T(b - a); put(sum((np.sin(2*np.pi*f*x + 1.5*np.sin(2*np.pi*.13*x*(i+1))) + .35*np.sin(2*np.pi*f*2.003*x)) for i, f in enumerate(fs)) / len(fs) * np.minimum(x/.5, 1) * np.minimum((b-a-x)/.35, 1), a, v, .4)
def horn(f, d):                                           # a huge low horn, for giants
    x = T(d); b = sum(np.sin(2*np.pi*f*k*x*(1+q) + k)/k**.8 for k in range(1, 12) for q in (0, .006, -.005)); return band(b, 40, 260 + f*2) * np.interp(x, [0, .12, d*.6, d], [0, 1, .7, 0]) * .5
def beat(a, v):
    for d, g in ((0, 1), (.2, .7)): x = T(.22); put(np.sin(2*np.pi*np.cumsum(42+55*np.exp(-x*30))/SR)*np.exp(-x*15), a+d, v*g)
def giant(a, v):                                          # one enormous footstep: thud, crumbling, things rattling
    put(boom(2.0), a, .95*v, .5); x = T(1.1); put(band(noise(x), 60, 420) * np.exp(-x*5), a, .5*v, .6); put(band(noise(x), 1500, 5000) * np.exp(-x*7) * (rng.random(len(x)) > .985), a + .06, .5*v, .4)
def gull(f=1500):
    x = T(.42); p = x/.42; return band(tone(np.interp(p, [0, .15, .5, 1], [.75, 1.15, 1.0, .72])*f, [1, .7, .5, .35, .2]), 900, 6000) * np.interp(p, [0, .1, .6, 1], [0, 1, .6, 0])
def bleat(d=.85, f=430):
    x = T(d); p = x/d; b = tone(f*np.interp(p, [0, .1, 1], [.85, 1.05, .88])*(1+.05*np.sin(2*np.pi*10*x)), [1/(k+1)**.4 for k in range(14)]); return np.tanh(2*(band(b, 600, 1500)+.7*band(b, 2000, 3400))) * (.55+.45*np.sin(2*np.pi*10*x)) * np.interp(p, [0, .05, .75, 1], [0, 1, .8, 0])
def giggle(d, f): x = T(d); return band(tone(f*(1+.18*np.abs(np.sin(2*np.pi*3.6*x))), [1/(k+1)**.7 for k in range(10)]), 500, 2600)*np.maximum(0, np.sin(2*np.pi*3.6*x))**1.5*np.minimum((d-x)*4, 1)
def dripp(f): x = T(.12); return np.sin(2*np.pi*np.cumsum(f*(1+.9*x/.12))/SR)*np.exp(-x*42)
def tock(): x = T(.16); return (np.sin(2*np.pi*520*x)*np.exp(-x*55) + .7*np.sin(2*np.pi*1180*x)*np.exp(-x*80)) + band(noise(x), 900, 5000)*np.exp(-x*110)*.7
def splash(d=1.): x = T(d); return band(noise(x), 500, 5500) * np.interp(x/d, [0, .04, .25, 1], [0, 1, .4, 0])
def sea(a, b, v, wind=0):                                 # waves (or wind) between two times
    x = T(b-a); f = np.minimum(x/.12, 1)*np.minimum((b-a-x)/.12, 1); w = band(noise(x), 180, 1500)*(.45+.55*np.maximum(0, np.sin(2*np.pi*.19*(x+a)+1)))
    if wind: w = band(noise(x), 220, 700)*(.6+.4*np.sin(2*np.pi*.31*(x+a)))
    put(w*f, a, v)
run_ = S("run", -.2); me, gp, ft, bed_ = S("me", -.2), S("gp", -.15), S("ft", -.75), S("bed", -.25); c1, c3 = S("c1", -.5), S("c3"); shade = c3 - .95; rev = E("c3", .12)
_f, _w = fx.copy(), wet.copy()
def group(g):                                             # everything added since the last call gets this volume
    global _f, _w
    fx[:] = _f + (fx - _f)*g; wet[:] = _w + (wet - _w)*g; x = fx - _f
    if os.environ.get("SHOW"): print(f"group {g}: ", [round(float(20*np.log10(np.sqrt((x[int(a*SR):int((a+10)*SR)]**2).mean())+1e-6))) for a in np.arange(0, END, 10)])
    _f, _w = fx.copy(), wet.copy()
# ---------- music ----------
D3, E3, F3, G3, A3, B3, C4 = 146.8, 164.8, 174.6, 196., 220., 246.9, 261.6
def groove(a, b, v, q=60/108/2, build=False):             # the warm walking tune
    M = (D3*2, 0, A3, D3*2, F3*2, E3*2, D3*2, 0, C4, 0, A3, C4, D3*2, 0, A3, 0, G3*2, 0, F3*2, E3*2, F3*2, D3*2, E3*2, 0, D3*2, 0, C4, A3, C4, 0, D3*2, 0); BS = (D3/2, D3/2, C4/4, D3/2, G3/2, D3/2, A3/2, D3/2); i = 0
    while a + i*q < b - .08:
        k = a + i*q; g = v*(1 + .5*(k-a)/(b-a)) if build else v
        if M[i % 32]: put(lyre(M[i % 32]), k, .17*g, .5)
        if i % 4 == 0: put(lyre(BS[(i//4) % 8], 2.2, 1.), k, .22*g, .3); put(drum(), k, .30*g, .2)
        if i % 8 in (3, 6): put(drum(.6, 110), k, .30*g, .2)
        if i % 2 == 1 or i % 8 == 6: put(tek(), k, .06*g, .2)
        i += 1
def sad(a, b, v, up=1, q=.42):                            # the same tune, slow and alone
    M = (D3*2, A3, F3*2, 0, E3*2, 0, D3*2, 0, C4, A3, D3*2, 0, 0, 0, A3, 0, F3*2, D3*2, G3*2, 0, F3*2, 0, E3*2, 0, D3*2, C4, A3, 0, 0, 0, 0, 0); CHD = ((D3/2, A3/2, F3), (G3/2, D3, B3*.944), (F3/2, C4/2, A3), (A3/2, E3, C4)); i = 0
    while a + i*q < b - .1:
        k = a + i*q
        if M[i % 32]: put(lyre(M[i % 32]*up, 3., .3), k, .17*v, .9)
        if i % 8 == 0: d = min(8*q + .8, b + .4 - k); put(pad(CHD[(i//8) % 4], d, min(1.2, d/3)), k, .15*v, .5)
        i += 1
if MUSIC:
    drone(0, run_ + 2.6, (73.4, 110, 146.8), .11)
    for i, (f, d) in enumerate(((D3*2, 0), (A3, .55), (F3*2, 1.1), (E3*2, 1.65), (D3*2, 2.75), (C4, 3.3), (A3, 3.85), (D3*2, 4.9), (E3*2, 5.45), (C4, 6.0))): put(lyre(f, 3., .3), .15 + d, .15, .9)
    drone(run_ + 1.6, me - .05, (69.3, 73.4, 103.8), .16)
    groove(me, Wd("gp", 5, -.05), 1.0); groove(Wd("gp", 5, -.05), Wd("gp", 8, -.12), .7); groove(Wd("gp", 8, -.12), E("gp", .1), .55)
    drone(ft, E("ft", 1.7), (49, 51.9, 73.4), .15)
    sad(bed_ + .1, c1 - .1, 1.4)
    groove(c1, shade, .9, 60/116/2, True)
    drone(rev, S("ran", -.1), (36.7, 55, 58.3, 77.8), .17); [put(lyre(f, 3., .2), Wd("wet", n, d), .09, 1.) for f, n, d in ((D3*2, 2, .4), (155.6*2, 6, .2), (D3*2, 11, .1), (207.7*2, 13, 0))]
    drone(E("ran", .1), S("hug", -.2), (55, 58.3, 82.4), .13)
    sad(S("hug", -.1), S("woke", -.35), 1.6)
    drone(S("woke", -.2), S("but", -.2), (73.4, 77.8, 110), .09); [put(lyre(f, 3., .3), S("woke", d), .11, 1.) for f, d in ((A3, .3), (D3*2, 1.5), (C4, 2.7))]
    drone(S("but", -.2), S("his", -.35), (55, 73.4, 77.8, 110), .13)
    sad(S("his", -.3), S("now", -.2), 2.1)
    [put(lyre(f, 3.4, .3), S("now", -.1 + d), .15, .9) for f, d in ((D3*2, 0), (A3, .55), (F3*2, 1.1), (E3*2, 1.65))]; drone(S("now", -.4), S("end", 0), (73.4, 110, 146.8), .11)
    drone(S("end", -.1), END - .12, (49, 51.9, 73.4, 77.8), .15); [put(lyre(f, 3., .2), S("end", d), .11, 1.) for f, d in ((D3*2, .1), (C4, .8), (A3, 1.5), (155.6*2, 2.4))]
group(.30)
# ---------- the sea, gulls, wind ----------
for a, b, v in ((0, Wd("run") - .2, .10), (me, ft, .055), (c1, S("ran", 1.2), .07), (Wd("sea", 2, .1), Wd("sea", 6, -.1), .13), (S("his", -.35), END - .12, .085)): sea(a, b, v)
sea(S("sea", -.2), S("his", -.35), .06, 1); sea(ft, E("ft", 1.7), .03, 1)
for k, f, v in ((.5, 1500, .035), (2.4, 1700, .025), (S("me", 1.3), 1500, .035), (S("me", 2.1), 1650, .025), (S("gp", 1.6), 1550, .025), (c1 + 1.9, 1600, .03), (S("coat", -.4), 1450, .02), (S("now", .2), 1500, .02)): [put(gull(f*(1-.04*n)), k + n*.3, v*(1-.2*n), .7) for n in range(3)]
group(.45)
# ---------- pictures and their sounds ----------
put(whoosh(1.2), .0, .1, .5); h = Wd("run", 4, -.12); put(boom(), h, .5, .5); put(hit(1.6)*.5, h, .2, .6)
[put(tek(), Wd("run") - .1 + i*.3, .1, .6) for i in range(5)]
put(whoosh(.7), Wd("me", 2, -.35), .16, .4)
a = Wd("dad") - .08; [put(tock(), a + .218 + .873*n, .5, .3) for n in range(2)]; put(tock()*.6, a + 1.26, .5, .3); put(drum(.8, 70), a + 1.26, .5, .2); put(tock()*.4, a + 1.4, .4, .3)
a = Wd("mum") - .12; put(splash(.9), a + .36, .42, .3); [put(dripp(500 + 260*rnd), a + .6 + n*.09, .14, .4) for n, rnd in enumerate(rng.random(8))]; put(pop(), Wd("mum", 5, -.05), .25, .2)
put(clink(.5), Wd("unc", 2), .1, .3); put(pop(), Wd("unc", 3, -.05), .2, .2); put(bleat(), Wd("unc", 6, .12), .26, .3); put(bleat(.5, 470), E("unc", .02), .18, .3)
[put(whoosh(.35), Wd("gp", n) - .25, .12, .3) for n in (3, 5, 7)]
for k, f in enumerate((300, 370, 455)): put(giggle(1.7, f), Wd("gp", 10, .0 + k*.09), .12, .3)
STEPS = [S("ft", .1), Wd("ft", 3, .05), Wd("ft", 5, -.02), Wd("ft", 6, -.2), Wd("ft", 7, -.15), E("ft", .25), E("ft", 1.05)]
for n, k in enumerate(STEPS): giant(k, (.28, .34, .42, .5, .6, .9, 1.)[n]); [put(clink(.25), k + .05 + j*.07, .035 + .008*n, .3) for j in range(3)]
put(band(noise(T(1.9)), 60, 300)*np.sin(np.pi*T(1.9)/1.9), E("ft", .1), .35, .5)
k = S("ft", .3)
while k < bed_ - .1: beat(k, .22); k += .8
[put(tek(), Wd("tired", 5, d), .06, .3) for d in (0, .12)]
for w_, n in (("c1", 0), ("c1", 1), ("c1", 2), ("c1", 3), ("c2", 0), ("c2", 1), ("c2", 2)):
    k = Wd(w_, n) - .12; put(whoosh(.42), k - .05, .2, .3); put(bell(98 * 2**(n/12), 1.6), k + .12, .16, .6); put(boom(.9), k + .1, .28, .4)
x = T(.95); put(np.sin(2*np.pi*np.cumsum(np.interp(x, [0, .95], [120, 34]))/SR)*np.sin(np.pi*x/.95)**.5, shade, .55, .3); put(riser(.8)*.6, shade, .05, .6)
put(boom(2.4), rev, 1.1, .6); put(horn(36.7, 2.4), rev + .05, .75, .7); put(horn(55, 2.2), rev + .35, .45, .7); put(band(noise(T(2.0)), 80, 700)*np.exp(-T(2.0)*1.8), rev, .35, .6)
k, n = rev, 0
while k < S("ran", -.1): put(dripp(420 + 900*rng.random()), k, .05 + .09*rng.random(), .7); k += .07 + .16*rng.random()
put(splash(.5), Wd("wet", 4, .1), .10, .5); put(horn(41, 1.6), Wd("wet", 11, -.1), .3, .7)
k = S("ran", -.1)
while k < Wd("ran", 3, -.2): put(drum(.5, 95), k, .27, .2); put(tek(), k, .08); k += .185
k = Wd("ran", 3, -.15); put(boom(.6), k, .7, .3); put(tock(), k, .6, .4); put(tock(), k + .12, .4, .4); put(whoosh(.5), k, .2, .3)
k = E("ran", .3)
while k < S("hug", -.3): beat(k, .42); k += .86
put(boom(2.), S("whose", -.68), .3, .5); put(horn(36.7, 2.2), E("mine", .15), .55, .8); put(boom(2.), E("mine", .15), .7, .5)
put(horn(41.2, 2.4), Wd("sea", 2, .1), .2, .8)
put(clink(.6), Wd("woke", 9, -.05), .07, .7); put(whoosh(.8), Wd("woke", 4, -.3), .08, .5)
k = S("beach", -.15)
while k < Wd("beach", 5, -.15): put(drum(.4, 95), k, .2, .2); put(tek(), k, .04); k += .185
put(horn(36.7, 2.2), Wd("beach", 5, -.1), .3, .8); put(boom(2.), Wd("beach", 5, -.1), .4, .5)
put(riser(1.9)*.4, S("his", -2.25), .05, .7); put(pad((D3, F3, A3), 3.0, .9), S("his", -.3), .12, .8)
x = END - .12 - Wd("end", 9, -.3); y = T(x); put(band(noise(y), 40, 260)*(y/x)**1.5, Wd("end", 9, -.3), .42, .4); put(splash(x)[::-1]*.6, Wd("end", 9, -.3), .13, .4); [put(dripp(400 + 500*r), Wd("end", 9, .1 + n*.13), .12, .6) for n, r in enumerate(rng.random(9))]
put(horn(36.7, 1.9), E("end", -.1), .5, .3)
k = S("end", .2)
while k < Wd("end", 9): beat(k, .3); k += .9
group(.34)
fx[int((END - .12)*SR):] = 0; wet[int((END - .12)*SR):] = 0
# LEVELS
level(-1, END+1, 0)
