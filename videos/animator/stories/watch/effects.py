"""The Last Watch. Runs inside sound.py. A lute tune (warm by the fire, broken at the end), low horns, drums, fire, wind, and three knocks. MUSIC=0 leaves the tunes out."""
exec((STORY.parent / "thirteen" / "effects.py").read_text().split('run_ = S("run"')[0])
MUSIC = os.environ.get("MUSIC", "1") != "0"; wet[:] *= .55                 # stone yard: a little echo on the voices
_f, _w = fx.copy(), wet.copy()
def group(g):                                             # everything added since the last call gets this volume
    global _f, _w
    fx[:] = _f + (fx - _f)*g; wet[:] = _w + (wet - _w)*g; x = fx - _f
    if os.environ.get("SHOW"): print(f"group {g}: ", [round(float(20*np.log10(np.sqrt((x[int(a*SR):int((a+5)*SR)]**2).mean())+1e-6))) for a in np.arange(0, END, 5)])
    _f, _w = fx.copy(), wet.copy()
hz = lambda m: 440 * 2**((m-69)/12)
env = lambda x, d, a, r: np.clip(x/a, 0, 1)*np.clip((d-x)/r, 0, 1)
KN = [E("knock", q) for q in (.3, .95, 1.6)]; fire_out = Wd("out", 4); grin = Wd("turn", 14); rise0, rise1 = Wd("scarf", 2, -.1), Wd("scarf", 8, .1); hand0, hand1 = Wd("eleven", 10, -.1), Wd("eleven", 14, .1)
def knock(at, v):                                         # a giant fist on an oak gate
    x = T(1.8); b = np.sin(2*np.pi*np.cumsum(41+75*np.exp(-x*26))/SR)*np.exp(-x*3.6); k = band(noise(x), 120, 900)*np.exp(-x*20); wd = sum(np.sin(2*np.pi*f*x+f)*np.exp(-x*q) for f, q in ((96, 9), (143, 12), (231, 17), (318, 24)))
    put(np.tanh(1.7*(b+.9*k+.3*wd)), at, v, .5); ch = sum(np.sin(2*np.pi*f*x)*np.exp(-x*7) for f in (1130, 1710, 2390, 3170))*(rng.random(len(x)) > .4); put(ch, at+.03, .012*v, .4); put(band(noise(x), 1500, 6000)*np.exp(-x*3)*(rng.random(len(x)) > .985), at+.15, .3*v, .3)
def choir(ms, d, a=.8, r=.8):                             # far voices singing "ah"
    x = T(d); o = 0
    for i, m in enumerate(ms):
        for q in (-.004, .0, .005): f = hz(m)*(1+q)*(1+.005*np.sin(2*np.pi*(4.7+.3*i)*x+i+q*900)); b = tone(f, [1/(k+1) for k in range(14)]); o = o + band(b, 500, 900) + .6*band(b, 1000, 1400) + .25*b
    return o/len(ms)/3*env(x, d, a, r)
def creak(d, f0=38):
    x = T(d); return band(np.sign(np.sin(2*np.pi*np.cumsum(f0+16*np.sin(2*np.pi*.35*x)+6*np.sin(2*np.pi*2.3*x))/SR)), 250, 1500)*np.sin(np.pi*x/d)**2
def cluster(d, ms, r=.4):                                 # scraping strings
    x = T(d); return sum(band(tone(hz(m)*(1+.006*np.sin(2*np.pi*(5.5+.2*i)*x)), [1/(k+1)**.7 for k in range(12)])+.4*noise(x), 500, 5000) for i, m in enumerate(ms))/len(ms)*env(x, d, .02, r)
def crackle(a, b, v):                                     # burning wood
    x = T(b-a); put(band(noise(x), 90, 420)*(.6+.4*np.sin(2*np.pi*.7*x))*env(x, b-a, .3, .15), a, .10*v, .2)
    for _ in range(int((b-a)*14)): n = int(SR*rng.uniform(.004, .025)); c = band(noise(np.zeros(n+200)), 900, 6500)*np.exp(-np.arange(n+200)/n*4); put(c/np.abs(c).max(), rng.uniform(a, b-.1), v*(.22*rng.random()**2.4+.015), .2)
# ---------- music ----------
D3, F3, G3, A3, B3, C4, D4 = 146.8, 174.6, 196., 220., 233.1, 261.6, 293.7
TUNE = (D4, 0, A3, D4, F3*2, 0, C4*1.26, D4, C4, 0, A3, 0, F3, 0, A3, C4, B3, 0, F3, B3, D4, 0, C4, B3, A3, 0, 0, C4, A3, 0, 0, 0); BASS = (D3/2, D3/2, F3/2, C4/4*1.0, B3/4*1.0, B3/4*1.0, A3/2, A3/2)
def lute(a, b, v, q=.29, drums=False, slow=1):            # the watchmen's tune
    i = 0
    while a + i*q < b - .1:
        k = a + i*q; f = TUNE[i % 32]
        if f: put(lyre(f, 2.4, .6), k, .20*v, .5); put(lyre(f*2, 1.6, .3), k + .012, .05*v, .5)
        if i % 4 == 0: put(lyre(BASS[(i//4) % 8], 2.4, 1.), k, .24*v, .4); [put(lyre(BASS[(i//4) % 8]*r, 1.8, .8), k + .03*n, .07*v, .4) for n, r in enumerate((3, 4, 4.76))]
        if drums and i % 4 in (0, 3): put(drum(.6, 92), k, .22*v, .2)
        if drums and i % 4 == 2: put(tek(), k, .06*v, .2)
        i += 1
def box_(ms, a, q, v, wob=0):                             # a small music box
    for i, m in enumerate(ms):
        if m: x = T(1.8); f = hz(m)*(1+wob*np.sin(i*2.1)); put(sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*k)*g for r, k, g in ((1, 3, 1), (2.01, 5, .4), (5.4, 12, .2))), a+i*q, v, .6)
if MUSIC:
    drone(0, S("twelve", -.4), (36.7, 73.4, 110), .30); put(choir((50, 57, 62), 4.4, 1.2, 1.2), 0, .11, .6); put(choir((50, 56, 62), 2.4), KN[2]+.1, .10, .6); box_((74, 0, 69, 0, 77, 0, 74, 0, 72, 0, 69), .35, .33, .045)
    for k in np.arange(S("rule", -.1), S("pls", -.4), .62): put(drum(.9, 70), k, .24, .4); put(drum(.5, 70), k+.46, .13, .3)
    put(horn(55, 1.6), S("pls", -.25), .16, .7); put(choir((62, 65, 68), 1.9, .5, .6), S("pls", -.15), .05, .7)
    lute(S("twelve", -.3), Wd("twelve", 13, -.2), .68); put(pad((D3/2, A3/2, F3/2), 3.4, .6), Wd("twelve", 13, -.2), .3, .5); put(choir((50, 57, 65), 3.0, .6, .9), Wd("twelve", 13, -.15), .13, .7); lute(S("tom", -.15), S("safe", -.15), .62, .34)
    lute(S("safe", -.12), S("w1", -.25), .62, .235, True)
    put(pad((D3, A3, F3*2), 5.2, 1.0), S("w1", -.2), .16, .5); drone(S("w2", .8), S("seven", 0), (36.7, 77.8), .30); put(horn(36.7, 1.8), E("w2", .02), .40, .7)
    box_((74, 77, 81, 0, 74, 77, 80, 0, 74, 77, 80, 0, 73), S("seven", -.5), .33, .06, .012); drone(S("seven", 0), S("scarf", -.3), (36.7, 73.4, 116.5), .22)
    drone(S("scarf", -.35), S("gate", -.2), (36.7, 73.4, 77.8), .34); put(horn(36.7, 3.4), rise0+.2, .50, .7); put(horn(55, 2.6), rise0+1.0, .30, .7); put(choir((50, 56, 62, 65), 3.6, 1.4, .7), rise0, .12, .7); put(cluster(1.0, (74, 75, 80), .7), Wd("scarf", 10, -.12), .05, .7)
    drone(S("gate", -.3), S("eleven", -.1), (36.7, 55, 103.8), .32); put(cluster(1.5, (68, 69, 75), 1.0), Wd("gate", 13, -.1), .055, .7); put(horn(41.2, 1.7), Wd("gate", 13, -.1), .55, .7)
    put(choir((50, 57, 62, 65), 3.4, .5, .6), Wd("eleven", 2, -.1), .15, .7); k, n = S("eleven", 0), 0
    while k < hand1 - .1: put(drum(1, 74), k, .18+.016*n, .3); put(tek(), k+.16, .05); k += .33; n += 1
    drone(S("eleven", -.1), S("t2", -.2), (36.7, 73.4, 110), .34); put(horn(36.7, 2.4), hand0, .45, .7); put(choir((53, 57, 62, 69), 2.4, .3, .8), Wd("eleven", 14, -.05), .18, .7)
    drone(S("t2", -.3), fire_out, (34.6, 69.3, 73.4), .34); box_((74, 0, 73, 0, 74, 0, 68), E("t2", .1), .36, .035, .02)
    drone(S("turn", -.1), grin - .1, (32.7, 34.6, 49), .42)
    for i, n in enumerate((3, 5, 7)): put(cluster(.62, (62+i*3, 63+i*3, 69+i*3), .5), Wd("turn", n, -.08), .055+.02*i, .7); put(boom(1.2), Wd("turn", n, -.08), .32, .5)
    put(choir((50, 51, 56, 57), 2.6, 1.2, .2), Wd("turn", 8, -.1), .18, .7)
    put(cluster(1.5, (74, 75, 80, 81, 86), 1.0), grin+.1, .15, .7); put(horn(34.6, 2.2), grin+.1, .7, .7); put(boom(2.), grin+.12, .8, .5); [put(boom(1.), E("turn", q), .55, .5) for q in (.32, .78)]; [put(cluster(.4, (80+i, 81+i, 86), .3), E("turn", q), .10, .7) for i, q in enumerate((.32, .78))]
    box_((74, 0, 77, 0, 81, 0, 80, 0, 74, 0, 73), S("w3", -.3), .40, .05, .03); drone(S("w3", -.4), END, (32.7, 34.6, 51.9), .34); put(choir((56, 57, 62), 2.4, 1.6, .3), Wd("w3", 6), .17, .7); put(horn(36.7, 1.5), E("w3", -.05), .6, .5)
group(.66)
# ---------- sounds ----------
sea(0, S("twelve", -.3), .10, wind=1); sea(S("scarf", -.35), S("out"), .09, wind=1); sea(fire_out, END, .11, wind=1)
crackle(0, S("pls", -.25), .55); crackle(S("twelve", -.3), Wd("twelve", 13, -.2), .5); crackle(S("tom", -.1), S("w1", -.1), .7); crackle(S("w1", -.1), S("scarf", -.35), .6); crackle(S("gate", -.2), E("gate"), .8); crackle(S("eleven", 2), S("t2", -.3), .4); crackle(S("out", -.1), fire_out, .7)
put(boom(2.2), .02, .8, .5); put(creak(3.2), .3, .07, .5); put(creak(2.0, 30), S("knock", -.1), .06, .6)
for i, k in enumerate(KN): knock(k, .95+.08*i)
put(clink(.5), Wd("rule", 6, .3), .05, .4); put(tock(), Wd("rule", 9, .1), .4, .4); put(creak(1.4, 44), Wd("rule", 9, -.1), .06, .4)
for i in range(10):                                       # the knights go, one by one
    k = Wd("twelve", 6, -.05) + (E("twelve", .1) - Wd("twelve", 6, -.05))*i/9.4
    if k < Wd("twelve", 13, -.2): put(whoosh(.3), k-.1, .16, .4); put(bell(392*2**(-i/12), 1.2), k, .08, .6)
put(creak(2.6, 26), Wd("twelve", 13, -.3), .16, .7); put(boom(1.8), Wd("twelve", 13, -.1), .45, .6); [put(tock(), Wd("twelve", 13, .1)+.36*i, .22, .5) for i in range(5)]
[put(dripp(260+120*rng.random()), S("safe", 0)+3.2+.17*i, .06, .3) for i in range(12)]           # soup bubbling
[put(tock(), S("wren", -.1)+.39*i, .13, .3) for i in range(7)]
[put(tock(), q, .30, .5) for q in (S("seven", -.55), Wd("seven", 2, -.12), Wd("seven", 5, -.1))]
x = T(rise1-rise0+.3); put(band(noise(x), 30, 160)*np.sin(np.pi*x/x[-1])**.7, rise0, .55, .5); put(creak(rise1-rise0, 24), rise0, .22, .6); put(boom(2.), rise1, .7, .6); put(whoosh(.5), Wd("scarf", 10, -.3), .12, .4)
for i in range(3): beat(E("scarf", .08+.42*i), .5)
put(creak(1.6, 30), S("t1", -.1), .10, .6)
for i in range(4): x = T(.34); put(band(noise(x), 1400, 4600)*np.abs(np.sin(2*np.pi*31*x))**.6*np.sin(np.pi*x/.34), Wd("gate", 6, -.1)+.42*i, .09, .5)   # nails on wood
put(boom(1.6), Wd("gate", 13, -.1), .6, .5); put(whoosh(1.4), hand0+.1, .35, .5); giant(hand1, .8); put(creak(1.4, 28), hand0, .18, .5)
put(creak(1.8, 26), S("t2", -.2), .10, .6)
x = T(.9); put(band(noise(x), 2500, 7000)*(rng.random(len(x)) > .9)*env(x, .9, .2, .3), E("t2", .45), .13, .4); [put(dripp(180+60*i), E("t2", .5)+.13*i, .08, .3) for i in range(5)]           # the bread goes bad
x = T(.7); put(band(noise(x), 300, 3500)*np.exp(-x*6), fire_out, .5, .6); put(whoosh(.5), fire_out-.05, .5, .5); put(boom(1.8), fire_out+.02, .8, .6); put(tock(), fire_out+.45, .25, .6)
k = E("out", .25)
while k < Wd("turn", 3, -.3): beat(k, .55); k += .78
[put(tock(), S("turn", .1)+.3*i, .16, .5) for i in range(3)]
for i in range(4): put(creak(.16, 90+18*i), grin+.12+.11*i, .5, .3)            # the smiles stretch
for q in (0, .35, .75): put(creak(.3, 80+30*q), Wd("w3", 8, q), .4, .4)
put(boom(1.4), Wd("w3", 8, .75), .5, .5)
for i, q in enumerate((.14, .52, .90)): knock(E("w3", q), .8+.1*i)             # and it starts again
group(.55)
if os.environ.get("SHOW"):                                # how far each line stands above the sounds, in the speech range (dB)
    a, b = band(vox, 300, 4000), band(fx + .4*wet, 300, 4000)*.6; print({l["id"]: round(float(10*np.log10((a[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()/(b[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()))) for l in LINES})
# LEVELS
level(-1, END+1, 0)
