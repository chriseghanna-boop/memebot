"""The Giant Who Always Misses. Runs inside sound.py. Every sound is made here. Zeno's tune is my own, built on the beat of a birthday song;
the giant's roar is that birthday song (an old tune anyone may use), slow and deep. MUSIC=0 leaves the tunes out."""
exec((STORY.parent / "bigsword" / "effects.py").read_text().split("# when things happen")[0])
DUCK = .60; vox[:] = 0                                      # voices: every line equally loud, music further down while someone talks
for l, v in zip(LINES, V):
    q = np.sqrt((v[np.abs(v) > .03]**2).mean()); put(np.tanh(v*.30/q), S(l["id"]), .66, 0, vox)
un = lambda x: x/(np.abs(x).max()+1e-9)
exec("def brass" + (STORY.parent / "bigsword" / "effects.py").read_text().split("def brass")[1].split("# ---------- tunes ----------")[0])
# ---------- the two songs: (note, beats) ----------
HB = [(69, .75), (69, .25), (71, 1), (69, 1), (74, 1), (73, 2), (69, .75), (69, .25), (71, 1), (69, 1), (76, 1), (74, 2), (69, .75), (69, .25), (81, 1), (78, 1), (74, 1), (73, 1), (71, 1), (79, .75), (79, .25), (78, 1), (74, 1), (76, 1), (74, 2)]
ZT = [(69, .75), (69, .25), (78, 2), (76, 1), (74, 2), (69, .75), (69, .25), (79, 2), (78, 1), (76, 2), (69, .75), (69, .25), (81, 1), (78, 1), (74, 1), (74, 1), (71, 1), (79, .75), (79, .25), (78, 1), (74, 1), (76, 1), (74, 2)]
BARS = ((38, 45, 54, 57), (38, 45, 54, 57), (45, 52, 55, 61), (45, 52, 57, 61), (38, 45, 54, 57), (43, 50, 55, 59), (45, 50, 54, 57), (38, 45, 54, 57))
def song(N, a, q, v, how="lute", up=0, b=1e9, ch=1, dr=0, frm=0, to=24):   # play a song from beat frm to beat to (24 beats, then round again), q = seconds a beat, stop at b
    k = 0
    while True:
        p = 24*k
        for m, n in N:
            t0 = a+(p-frm)*q
            if p >= to or t0 > b-.05: break
            if p >= frm:
                d = min(n*q, b-t0)
                if how == "lute": put(lyre(hz(m-12+up), 2.0, .55), t0, .24*v, .4); n >= 2 and put(lyre(hz(m-12+up), 1.2, .5), t0+q, .09*v, .4)
                if how == "pipe": put(pipe(m+up, d*.95), t0, .085*v, .5); put(lyre(hz(m-12+up), 1.6, .5), t0, .14*v, .4)
                if how == "box": x = T(2.); f = hz(m+up); put(sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*z)*g for r, z, g in ((1, 3, 1), (2.01, 5, .4), (5.4, 12, .2))), t0, .07*v, .6)
                if how == "brass": put(brass(m+up-12, d+.1), t0, .20*v, .5); put(brass(m+up-24, d+.1), t0, .16*v, .5); put(strings([m+up], d+.15, .05, .2), t0, .10*v, .6)
                if how == "strings": put(strings([m+up-12, m+up], d+.3, .12, .3), t0, .13*v, .6)
                if how == "choir": put(choir((m+up-12, m+up), d+.35, .12, .3), t0, .28*v, .8)
            p += n
        if p >= to or a+(p-frm)*q > b-.05: break
        k += 1
    if not ch: return
    j = int(np.ceil((frm-1)/3)); j = max(j, 0)
    while 1+3*j < to and a+(1+3*j-frm)*q < b-.1:
        c = BARS[j % 8]; t0 = a+(1+3*j-frm)*q; d = min(3*q, b-t0)
        if how in ("lute", "pipe"):
            put(lyre(hz(c[0]), 2.2, 1.2), t0, .30*v, .3); [put(lyre(hz(z), 1.0, .7), t0+(1+i)*q+.012*n, .075*v, .35) for i in range(2) for n, z in enumerate(c[1:]) if t0+(1+i)*q < b]
        elif how == "box": [put(lyre(hz(z+12), 2.6, .9), t0+q*i*.5, .075*v, .5) for i, z in enumerate((c[0], c[1], c[2], c[3], c[2], c[1])) if t0+q*i*.5 < b]
        else: put(strings([z+12 for z in c[1:]]+[c[0], c[0]+12], d+.25, .1, .3), t0, .17*v, .6); how == "brass" and (put(brass(c[0], d+.1), t0, .20*v, .4), put(choir([z+12 for z in c], d+.2, .1, .25), t0, .15*v, .7))
        if dr: [(put(drum(.9, 84) if i == 0 else tek(), t0+i*q, (.36 if i == 0 else .10)*v*dr, .25), i == 2 and put(tek(), t0+(i+.5)*q, .07*v*dr, .25)) for i in range(3) if t0+i*q < b]
        j += 1
def roar(a, q, v, N=HB, n=6, up=-24, rough=1.):            # the giant's voice: the birthday song, but he has a mouth made of rock
    d = sum(z[1] for z in N[:n])*q+.5; x = T(d); f = np.zeros(len(x)); g = np.zeros(len(x)); p = 0
    for i, (m, w) in enumerate(N[:n]):
        i0, i1 = int(p*q*SR), int((p+w)*q*SR) if i < n-1 else len(x); f[i0:i1] = hz(m+up); y = np.arange(i1-i0)/SR; g[i0:i1] = np.minimum(1, y/.05)*(1-.45*np.exp(-((y-(i1-i0)/SR)/.07)**2)) if i < n-1 else np.minimum(1, y/.05); p += w
    w_ = int(.055*SR); f = np.convolve(np.pad(f, w_, mode="edge"), np.ones(w_)/w_, "same")[w_:-w_]*(1+.012*np.sin(2*np.pi*4.6*x)); s = 0
    for r in (1, .5): s = s+tone(f*r*(1+.004*np.sin(2*np.pi*3*x*r)), [1/(k+1)**.55 for k in range(34)])*(1 if r == 1 else .7)
    s = s*(1+rough*.40*np.sin(2*np.pi*31*x)*np.sin(2*np.pi*2.3*x)); o = .9*un(band(s, 330, 760))+.8*un(band(s, 800, 1500))+.35*un(band(s, 2100, 3200))+.8*un(band(s, 50, 220)); o = np.tanh((1.2+1.6*rough)*un(o))+rough*.22*un(band(noise(x), 300, 3500))*np.abs(un(s)); o = un(o)*g*env(x, d, .10, .45); put(o, a, v, .5); return d
def cluck(at, v, n=1, f=720):
    for i in range(n): x = T(.13); put(un(band(tone(f*(1.0+.5*np.sin(np.pi*x/.13))*(1+.1*i), [1/(k+1)**.5 for k in range(12)]), 700, 3600))*np.sin(np.pi*x/.13)**.6, at+.17*i, v, .15)
def sparkle(at, v, up=0, n=6, q=.07): [put(ting(hz(86+up+z), 1.6), at+q*i, v*(1-.08*i), .7) for i, z in enumerate((0, 4, 7, 12, 16, 19)[:n])]
def screams(a, d, v):
    for i in range(int(d*7)): f = rng.uniform(420, 900); L_ = rng.uniform(.3, .7); x = T(L_); put(un(band(tone(f*(1+.35*np.sin(np.pi*x/L_)), [1/(k+1)**.6 for k in range(9)]), 800, 2900))*np.sin(np.pi*x/L_), a+rng.uniform(0, d), v*rng.uniform(.3, 1), .5)
def run(a, d, v, r=16): [step(a+rng.uniform(0, d), v*rng.uniform(.4, 1), rng.uniform(130, 220)) for _ in range(int(d*r))]
def fall(at, d, v): x = T(d); put(un(band(tone(np.linspace(1250, 240, len(x)), [1, .3]), 200, 3000))*(x/d)**1.6, at-d, v*.5, .3); put(air(d, 1400, 160, 2.), at-d, v, .3)
# when things happen (the same sums as in shots.js)
SLAM = Wd("hook", 14, .10); N0 = Wd("nine", 0, -.05); ND = (E("nine")-N0-.25)/8; CRK = Wd("rule", 16, .02); LIFT = Wd("gran", 8, -.1); PUSH = Wd("gran", 10, -.12)+.50; POP = Wd("fish", 10, .02); ARM = Wd("zeno", 15, .03)
if MUSIC:
    [put(big(1. if i % 2 == 0 else .6), .30+.42*i, .40, .3) for i in range(int((SLAM-.9)/.42))]; put(strings((38, 45, 50), SLAM-.7, .8, .15), .3, .16, .5); put(choir((50, 57, 62), SLAM-1.2, 1.0, .1), .8, .13, .7)
    a = S("nine", -.10); song(ZT, a, .29, .95, "lute", b=Wd("rule", 6, -.05), dr=1., frm=1, to=48)
    a = Wd("rule", 6, -.05); put(choir((50, 57, 62, 66), CRK-a, .5, .1), a, .22, .8); put(strings((38, 45, 57, 62), CRK-a, .8, .1), a, .15, .6); song(ZT, a+.1, .42, .55, "box", b=CRK-.05, ch=0, frm=7)
    a = S("gran", -.15); put(strings((38, 45, 50, 57), LIFT-a+.1, .4, .1), a, .20, .5); [put(big(.8), a+.42*i, .34, .3) for i in range(int((LIFT-a)/.42)+1)]; song(ZT, LIFT, .26, .95, "brass", frm=13, to=18, b=Wd("gran", 13, -.1))
    a = Wd("gran", 13, -.1); song(ZT, a, .34, .8, "strings", frm=19, to=24); put(choir((50, 57, 62, 66), 2.0, .4, .8), a, .16, .8)
    a = S("fish", -.1); [put(pizz(m, .7), a+.21*i, .24, .4) for i, m in enumerate((62, 66, 69, 66, 64, 67, 71, 67, 62, 66, 69, 74, 73, 74, 76, 77)) if a+.21*i < POP-.12]
    a = S("unc", -.05); [put(strings([m, m+3], .55 if i < 3 else .9, .06, .15), a+.30*i, .12, .4) for i, m in enumerate((74, 73, 72, 69))]
    a = S("zeno", -.12); song(ZT, a, .30, .85, "lute", b=ARM-.05, dr=.8, frm=1)
    for i, m in enumerate((58, 57, 56, 55)): put(brass(m, .20 if i < 3 else .7, .03)*(1 if i < 3 else 1+.35*np.sin(2*np.pi*6*T(.7))), ARM+.28+.20*i, .09, .4)
    a = S("lucky", -.1); song(ZT, a, .42, .8, "box", frm=19, to=24); put(strings((38, 50, 57, 62), 2.6, .5, .9), a, .10, .6)
group(.60)
# ---------- sounds ----------
sea(0, S("beach"), .045); [put(gull(1900+300*i), q, .03, .5) for i, q in enumerate((6.4, 9.2, 13.4, 27.9))]
put(whoosh(.9), .02, .40, .4); put(rumble(3.2, ((0, .4), (.7, 1), (2.6, .6), (3.2, 0))), 0, .60, .3); put(air(1.2, 300, 3000, .8), .05, .30, .4)
roar(.62, .40, .85); [put(splash(1.3), .1+.5*i, .10, .5) for i in range(4)]; screams(.7, 2.4, .11); run(.5, 3.0, .10, 26)
a = Wd("hook", 8, -.12); crackle(a, Wd("hook", 11, -.1), .5); put(ting(1568, 1.4), a+.05, .06, .6)
fall(SLAM, .95, .75); boom2(SLAM, 1.15); crash(SLAM+.03, .8, 0, 3); [crash(SLAM+.30+.2*i, .16, 0, 1) for i in range(4)]
cluck(SLAM+.42, .30, 1, 640); [step(SLAM+.62+.10*i, .10, 330) for i in range(6)]; cluck(SLAM+.75, .16, 2, 560)
for i in range(9): k = N0+ND*i; put(air(.30, 900, 200, 1.6), k-.30, .22, .3); put(big(1.1, 50+3*i), k, .75, .35); crash(k, .22, 0, 1)
[step(S("rule")+.185*i, .10, 210) for i in range(14)]
k = Wd("rule", 6, .10); put(ting(880, 2.6), k, .05, .8); sparkle(Wd("rule", 13, -.1), .045); x = T(CRK-k); put(un(band(noise(x), 3000, 9000))*(x/x[-1])**2, k, .035, .6)
put(tock(), CRK, .5, .3); crash(CRK, .55, 0, 1.4); put(un(band(noise(T(.5)), 500, 6000))*np.exp(-T(.5)*9), CRK, .40, .3)
a = S("gran", -.12); put(creak(1.2, 34), a, .20, .3); put(creak(1.1, 41), a+1.1, .18, .3); put(rumble(LIFT-a, ((0, .5), (LIFT-a, .5))), a, .30, .2)
put(shing(.7), LIFT, .20, .5); put(ting(1760, 1.6), LIFT+.12, .09, .6)
put(whoosh(.35), PUSH-.3, .3, .2); boom2(PUSH, 1.0); put(air(.9, 1500, 120, .3), PUSH+.03, .45, .4); put(growl(.9, 60, (520, 900)), PUSH+.1, .28, .6); put(splash(1.4), PUSH+.5, .20, .5)
a = Wd("gran", 13, -.2); [put(ting(hz(z), 1.8), a+.13*i, .035, .8) for i, z in enumerate((86, 90, 93, 88, 95, 91, 98, 93, 102, 98, 95))]; put(bell(196, 3), a+.1, .10, .7)
for i in range(6): put(dripp(90+30*i) if "dripp" in globals() else tek(), S("fish", .1)+.28*i, .10, .3)
put(creak(.7, 120), POP-.72, .14, .2); x = T(.10); put(np.sin(2*np.pi*np.cumsum(np.linspace(300, 1100, len(x)))/SR)*np.sin(np.pi*x/.1), POP-.02, .75, .3); put(ting(2093, 1.0), POP+.02, .07, .5); put(tock(), POP+.75, .2, .3)
put(cry(.7), S("unc", .75), .14, .3); put(cry(.5), S("unc", 1.25), .08, .3)
k = Wd("zeno", 5, -.1); put(creak(.9, 95), k, .16, .2); [put(cloth, k+.2*i, .10, .2) for i, cloth in enumerate([un(band(noise(T(.2)), 300, 2200))*np.sin(np.pi*T(.2)/.2)]*3)]
put(creak(.8, 70), ARM-.8, .12, .2); put(tock(), ARM, .7, .3); crash(ARM, .45, 1, 0); put(whoosh(.45), ARM+.05, .30, .3); put(giggle(.8, 640), ARM+.25, .20, .3); [laugh(ARM+.3+rng.uniform(0, .3), rng.uniform(260, 460), 5, .05) for i in range(5)]
[put(un(band(noise(T(.14)), 1200, 5000))*np.sin(np.pi*T(.14)/.14), S("lucky", -.05)+.35*i, .07, .2) for i in range(4)]
group(.62)
if os.environ.get("SHOW"):                                # how far each line stands above the sounds, in the speech range (dB)
    a, b = band(vox, 300, 4000), band(fx + .4*wet, 300, 4000)*.4; print({l["id"]: round(float(10*np.log10((a[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()/(b[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()))) for l in LINES})
# LEVELS
level(-1, END+1, 0)
