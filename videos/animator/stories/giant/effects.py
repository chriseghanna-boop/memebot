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
exec("def war" + (STORY.parent / "bigsword" / "effects.py").read_text().split("def war")[1].split("if MUSIC:")[0])
def low(x, f=420): return sosfilt(butter(3, f, fs=SR, output="sos"), x)
def heart(at, v): [put(low(big(1., 44), 160), at+z, v*g, .1) for z, g in ((0, 1), (.19, .7))]
def rock(at, v, f=900): x = T(.09); put(un(band(noise(x), f*.6, f*1.8))*np.exp(-x*70)+.6*np.sin(2*np.pi*f*x)*np.exp(-x*60), at, v, .3)
def scrape(d, v0=1., v1=1., lo=50, hi=700): x = T(d); return un(band(noise(x)*(1+.8*np.sin(2*np.pi*(9+3*np.sin(2*np.pi*.7*x))*x)), lo, hi))*np.linspace(v0, v1, len(x))*env(x, d, .06, .12)
def pour(d, v0, v1, lo=300, hi=6000): x = T(d); return un(band(noise(x), lo, hi))*np.linspace(v0, v1, len(x))*env(x, d, .08, .25)*(1+.25*np.sin(2*np.pi*5.3*x))
def twang(at, v, f=62): x = T(1.4); y = f*(1+.25*np.exp(-x*14)); put(un(tone(y, [1/(k+1)**.7 for k in range(14)]))*np.exp(-x*4.5), at, v, .4); put(un(band(noise(T(.2)), 400, 6000))*np.exp(-T(.2)*30), at, v*.8, .3)
def shine(a, d, v, up=0):                                 # light pouring in: little bells that climb
    k, i = a, 0
    while k < a+d: put(ting(hz((74, 78, 81, 86, 90, 93, 98)[i % 7]+up), 1.3), k, v*(.35+.65*(k-a)/d), .8); k += .11; i += 1
# when things happen (the same sums as in shots.js)
SLAM = Wd("hook", 14, .10); N0 = Wd("nine", 0, -.05); ND = (E("nine")-N0-.25)/8; CRK = Wd("rule", 16, .02); LIFT = Wd("gran", 8, -.1); PUSH = Wd("gran", 10, -.12)+.50; POP = Wd("fish", 10, .02); ARM = Wd("zeno", 15, .03)
_js = (STORY / "shots.js").read_text(); _bp = json.loads(_js.split("const BP=")[1].split(";")[0].replace("'", '"')); A_ = {}; _x, _s1 = E("bow", .30), S("hate", -.12); _sum = sum(d for _, d in _bp)
for n_, d_ in _bp: A_[n_] = _x; _x += d_*(_s1-E("bow", .30))/_sum      # the fight has no words: its shots share the time between two lines
A_ |= dict(foot=S("beach", -.30), ceil=E("wish", .58), eyewin=E("wish", 1.50), happy=S("happy", -.32), king=S("bow", -.40), tok=E("hate", .30), still=E("hate", 1.75), sky=E("fire2", .62), over=E("fire2", 2.05), dark=E("fire2", 3.10), lift=E("fire2", 4.85), dead=S("dead", -.15), strong=S("strong", -.14), crack=Wd("strong", 3, -.06), raise_=Wd("no", 4, -.12), laugh=E("fine", .02), turn=E("nobody", .18), fly=E("off", .28), flipA=E("off", 1.34), flipB=E("off", 2.52), flipC=E("off", 3.68), toys=S("never", -.14), last=Wd("never", 4, -.10), save=S("hand", -.14), open=Wd("hand", 10, -.16), bring=S("carry", -.22), carry=Wd("carry", 9, -.10), weak=S("weak", -.16), cup=E("weak", .50), same=E("weak", 3.20), wrestle=E("weak", 5.30), hum=E("weak", 8.35))
R = lambda n, d=0: A_[n]+d
CAKE = E("wish", .10); FLICK = E("happy", .18); ROAR = R("rise", 1.35); SNAP = R("snap", .95); RAM = R("ram", .80); TAP = R("tap", .32); LANDS = R("land", .28); TWANG = R("aim", .78); HIT = R("bolt", .52); PALM = R("topple", .95); HOLD = R("catch", 1.02); BURY = R("bury", .22); TOK = R("tok", .16); SHOT = Wd("fire2", 0, .16); THUDS = [R("dark", z) for z in (.18, .62, 1.04, 1.40)]; FALL = R("lift", 1.95); CRACK = R("crack", .42); WISH = E("come", .12); SINK = Wd("weak", 5, .28); WIN = R("wrestle", 1.75)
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
    # --- the beach, the room, the king
    a = R("foot"); song(ZT, a, .40, .72, "pipe", b=S("wish", -.35), frm=1); [put(lyre(hz(z), 2.6, .8), a+.10*i, .12, .6) for i, z in enumerate((50, 57, 62, 66, 69, 74))]
    a = S("wish", -.25); song(ZT, a, .44, .62, "box", b=CAKE-.10, frm=1); put(strings((50, 57, 62, 66), CAKE-a-.2, 1., .5), a, .07, .7)
    a = R("eyewin", -.05); put(strings((49, 50, 56), R("happy")-a+.1, .1, .2)*(1+.5*np.sin(2*np.pi*11*T(R("happy")-a+.1))), a, .15, .6); put(choir((61, 62, 68), R("happy")-a+.1, .1, .3), a, .16, .8)
    a = S("happy", -.1); [put(pizz(m, .5), a+.23*i, .22, .4) for i, m in enumerate((62, 0, 66, 69, 0, 66, 62)) if m and a+.23*i < FLICK-.05]
    a = R("king", -.05); put(brass(57, .20), a, .20, .5); put(brass(62, .20), a+.2, .20, .5); put(brass(66, .20), a+.4, .20, .5); [put(brass(m, .8), a+.6, .15, .5) for m in (57, 62, 69)]; [put(big(.8 if i % 4 else 1.), a+.21*i, .22 if i % 2 else .34, .3) for i in range(int((R("drain")-a)/.21))]; [put(brass(m, d, .03), a+t0, .15, .5) for m, t0, d in ((50, 1.6, .5), (57, 1.6, .5), (52, 2.2, .5), (59, 2.2, .5), (54, 2.7, .7), (62, 2.7, .7))]
    # --- the fight
    a = R("drain"); put(strings((26, 33, 38, 39), ROAR-a+.1, 1.6, .1)*(1+.5*np.sin(2*np.pi*9*T(ROAR-a+.1))), a, .22, .5); put(choir((50, 51, 57), ROAR-a+.1, 2.2, .1), a, .20, .8); [put(big(1.1, 46), R("rise")+z, .5, .4) for z in (.0, .45, .9)]
    a = ROAR+.2; war(a, SNAP-.12, .85, q=.155, roots=(38, 41, 36, 38)); war(SNAP+.10, RAM-.10, .95, q=.155, roots=(38, 36, 41, 43)); war(RAM+.12, R("leap", -.02), 1.05, q=.150, roots=(38, 41, 43, 45), grow=.25)
    a = R("dash"); song(ZT, a, .20, 1.0, "brass", ch=0, frm=1, to=6, b=R("leap", .05)); a = R("leap"); put(choir((62, 66, 69, 74), TAP-a-.05, .35, .06), a, .34, .8); put(strings((50, 57, 62, 66, 69), TAP-a-.05, .3, .06), a, .20, .6); shine(a+.2, TAP-a-.4, .04)
    a = TAP+.12; song(ZT, a, .235, 1.05, "brass", frm=13, to=20, b=R("land", .1)); war(LANDS+1.05, TWANG-.55, .8, q=.15, roots=(38, 39))
    put(strings((62, 63, 68, 74), .55, .5, .02)*(1+.6*np.sin(2*np.pi*14*T(.55))), TWANG-.55, .18, .5)
    a = HIT+.35; put(brass(38, 1.8), a, .22, .6); put(brass(45, 1.8), a, .16, .6); put(choir((50, 53, 57, 62), HOLD-a-.05, .6, .2), a, .32, .8); put(strings((38, 50, 53, 57), HOLD-a-.05, .5, .1), a, .22, .6); [put(big(1.), a+.31*i, .45, .4) for i in range(int((HOLD-.15-a)/.31))]
    a = HOLD+.25; song([(z-(1 if z in (78, 66, 71, 83) else 0), w) for z, w in ZT], a, .40, .75, "strings", frm=1, to=7, b=BURY-.08, ch=0); put(choir((50, 57, 62, 65), BURY-a-.05, .9, .06), a, .24, .8); put(strings((38, 45, 50, 53), BURY-a-.05, .9, .06), a, .15, .6)
    a = R("dig", -.1); [put(strings((m, m-12), d, .15, .4), a+t0, .15, .7) for m, t0, d in ((69, 0, .9), (65, .8, .9), (64, 1.6, .7), (62, 2.2, 1.0), (61, 3.1, .9))]; put(strings((38, 45, 50), R("hate" if "hate" in A_ else "tok")-a-.3, 1., .3), a, .11, .6)
    # --- arrows, his hand, and silence
    a = R("still"); put(choir((57, 62, 66), 1.9, .9, .5), a, .13, .9); put(lyre(hz(74), 2.4, .6), a+.4, .08, .8); put(lyre(hz(69), 2.4, .6), a+1.0, .07, .8)
    a = S("fire1", -.1); [put(big(.9), a+.24*i, .30, .3) for i in range(int((SHOT-a)/.24))]; put(strings((38, 44, 50), SHOT-a, 1.4, .05)*(1+.4*np.sin(2*np.pi*10*T(SHOT-a))), a, .15, .5)
    a = R("sky"); put(strings((62, 63, 69, 75), R("dark")-a, 1.4, .06), a, .15, .6); put(choir((50, 51, 57), R("dark")-a, 1.2, .06), a, .28, .8)
    a = R("lift", .1); put(strings((62, 65, 69), 2.0, .6, .8), a, .13, .8); put(choir((50, 53, 57), 2.1, .5, .8), a, .20, .9)
    a = R("dead"); [put(brass(m, d, .03), a+t0, .15, .6) for m, t0, d in ((62, 0, .16), (62, .18, .16), (62, .36, .16), (69, .54, .5), (66, 1.05, .2), (69, 1.3, .7))]; put(strings((50, 53, 56), S("strong")-a-1.2, .4, 1.), a+1.2, .10, .7)
    a = Wd("strong", 3, -.05); put(strings((50, 57, 62, 66, 69), CRACK-a, .5, .04), a, .22, .7); put(choir((62, 66, 69, 74), CRACK-a+.9, .5, .8), a, .30, .9); song(ZT, CRACK, .42, .8, "strings", ch=0, frm=1, to=5)
    a = S("sorry", -.1); song([(z-(1 if z in (78, 66, 71) else 0), w) for z, w in ZT], a, .50, .6, "strings", ch=0, frm=1, to=5); put(strings((38, 45, 53), 2.0, .4, .6), a, .10, .6)
    a = S("no"); put(strings((50, 53, 57, 62), R("raise_")-a+.3, .5, .3)*(1+.35*np.sin(2*np.pi*8*T(R("raise_")-a+.3))), a, .16, .5); [put(big(.8), a+.27*i, .28, .3) for i in range(int((R("raise_")-a)/.27))]
    a = R("raise_", .50); put(choir((50, 57, 62), 1.2, 1.0, .1), a, .24, .8); song(ZT, a+.35, .33, 1.0, "brass", frm=12, to=20, b=S("fine", -.1)); put(strings((38, 45, 50, 57, 62, 66), 1.0, .05, .8), S("fine", -.25), .15, .6)
    a = S("fine", .1); [put(pizz(m, .5), a+.24*i, .18, .4) for i, m in enumerate((62, 66, 69, 66, 64, 67, 69)) if a+.24*i < E("fine")]; song(ZT, R("laugh"), .26, .9, "lute", b=S("who", -.02), frm=1)
    a = S("nobody", -.1); song(ZT, a, .52, .55, "box", ch=0, frm=1, b=Wd("nobody", 6)); a = Wd("nobody", 5); put(strings((50, 57, 62, 66), R("turn", .9)-a, .8, .5), a, .13, .8)
    a = R("turn", .3); song(ZT, a, .55, .62, "strings", ch=0, frm=19, to=24); put(strings((38, 45, 50, 57), S("loved")-a, .8, .3), a, .11, .7); put(lyre(hz(74), 3, .6), S("loved", .55), .13, .9)
    a = S("head", -.12); [put(brass(m, .15, .02), a+.17*i, .13, .4) for i, m in enumerate((50, 50, 57, 50, 50, 57, 53, 50))]; [put(big(.7), a+.17*i, .26, .3) for i in range(8)]; put(strings((26, 38), 1.1, .3, .05), S("off", -.1), .17, .5)
    # --- what the rocks were
    a = R("flipA", .46); [put(strings((x_, x_+7, x_+12, x_+16), 1.25, .04, .7), R(n, .46), .13, .8) or put(choir((x_+12, x_+16, x_+19), 1.3, .06, .8), R(n, .46), .17, .9) for n, x_ in (("flipA", 50), ("flipB", 55), ("flipC", 57))]
    a = R("toys", -.05); song(ZT, a, .46, .95, "strings", frm=1, to=9, b=R("save", .1)); song(ZT, a, .46, .6, "box", ch=0, frm=1, to=9, b=R("save", .1)); put(choir((62, 66, 69), R("save")-a, .8, .6), a, .16, .9)
    a = R("save"); put(strings((38, 45, 50, 53, 57), R("open")-a+.2, .5, .4), a, .15, .7); put(choir((50, 53, 57, 62), R("open")-a+.2, .5, .5), a, .20, .9); a = R("open", .35); song(HB, a, .60, .60, "box", frm=0, to=6); put(strings((50, 57, 62, 66), 3.6, 1.2, 1.), a+.2, .08, .8)
    # --- home: the whole tune, as big as it goes
    HOME = Wd("carry", 12, -.06); a = R("bring", -.1); q = (HOME-a)/6; song(ZT, a, q, .72, "strings", frm=1, to=7); put(lyre(hz(50), 3, 1.), a, .2, .5)
    a = HOME; q = .40; e = R("weak", .55); song(ZT, a, q, 1.15, "brass", frm=1, to=13, b=e, dr=.7); song(ZT, a, q, .8, "choir", ch=0, frm=1, to=13, b=e); [put(big(1.15, 46), a+q*3*i, .42, .5) for i in range(int((e-a)/(q*3))+1)]; shine(a+.4, e-a-.8, .025); put(strings((38, 45, 50, 57), SINK-e+.3, .1, .25)*(1+.5*np.sin(2*np.pi*8*T(SINK-e+.3))), e-.1, .16, .6)
    a = R("cup", .30); [put(lyre(hz(z), 3.4, .6), a+.13*i, .10, .9) for i, z in enumerate((50, 57, 62, 66, 69, 74, 78, 81, 86))]; put(choir((62, 66, 69), 2.6, 1.2, .8), a, .20, .9); song(ZT, a+.9, .46, .55, "box", ch=0, frm=1, b=R("same"))
    a = R("same"); song(ZT, a, .42, 1.0, "strings", frm=13, to=18); song(ZT, a, .42, .7, "choir", ch=0, frm=13, to=18); a = R("wrestle"); song(ZT, a, .34, .85, "lute", frm=18, to=24, b=WIN+.1); put(strings((50, 57, 62, 66), 1.4, .2, .9), WIN+.2, .09, .7)
    a = R("hum"); put(strings((38, 45, 50, 57), END-a-.2, 1.2, 1.4), a, .07, .8); song(HB, a+.30, .62, .42, "lute", ch=0, frm=0, to=7)
group(.60*np.interp(np.arange(N)/SR, *zip((0, 1), (S("beach", -.4), 1), (S("beach", .2), 1.3), (R("drain", -.3), 1.3), (R("drain"), 1.05), (S("hate", -.2), 1.05), (S("hate"), 1.3), (S("dead"), 1.2), (S("strong"), 1.5), (E("nobody"), 1.6), (R("turn", .5), 2.3), (S("head", -.3), 2.1), (S("head"), 1.1), (R("fly"), 1.1), (R("flipA"), 1.5), (R("open"), 1.6), (R("open", .5), 2.6), (S("come"), 2.6), (R("bring", -.2), 1.6), (HOME-.1, 1.5), (HOME, 1.35), (R("cup"), 2.0), (R("same"), 2.1), (R("wrestle"), 1.9), (R("hum"), 2.2), (END, 2.4))))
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
# --- beach and room
a = R("foot"); sea(a, S("wish", -.2), .12); [put(gull(1700+250*i), a+z, .06, .6) for i, z in enumerate((.5, 2.2, 4.6, 6.4))]; put(giggle(.7, 700), Wd("beach", 11, -.05), .11, .3)
k = Wd("beach", 17, .12); put(creak(.7, 110), k-.75, .10, .2); put(un(pour(.7, 1, .1)), k+.02, .10, .3); put(tock(), k, .28, .2); put(giggle(.6, 640), Wd("beach", 20), .10, .3)
a = S("wish", -.3); [put(ting(880*2**(z/12), 1.), a+.2+.09*i, .018, .7) for i, z in enumerate((0, 4, 7, 12))]; crackle(a, CAKE, .22); put(rumble(1.3, ((0, 0), (.5, .7), (1.3, .2))), Wd("wish", 8), .30, .3); put(air(.9, 300, 1800, 1.4), CAKE-.95, .10, .3)
boom2(CAKE, .85); crash(CAKE+.03, .35, 1, 1); put(whoosh(.35), CAKE+.02, .3, .3); put(un(band(noise(T(.18)), 200, 3000))*np.exp(-T(.18)*26), R("ceil", -.1), .5, .3); [rock(CAKE+.2+.12*i, .07, 500) for i in range(5)]
k = R("ceil", .50); x = T(.09); put(np.sin(2*np.pi*np.cumsum(np.linspace(520, 230, len(x)))/SR)*np.sin(np.pi*x/.09), k, .4, .3)
a = R("eyewin"); put(scrape(.35, .3, 1, 60, 500), a+.05, .30, .4); put(low(growl(.9, 52), 900), a+.35, .26, .5); put(rumble(1.2, ((0, .2), (.4, 1), (1.2, .3))), a, .35, .3)
put(whoosh(.2), FLICK-.16, .22, .2); put(tock(), FLICK, .5, .3); rock(FLICK+.02, .3, 700); put(growl(.35, 70, (520, 900)), FLICK+.12, .30, .5); put(air(.6, 1200, 200, .8), FLICK+.25, .30, .4); put(giggle(.5, 560), FLICK+.45, .05, .3)
a = R("king"); cheer(a+.5, 1.6, .12); put(shing(.8), Wd("bow", 4, .12), .20, .5); put(creak(1.0, 30), Wd("bow", 7), .26, .4); put(clink(), Wd("bow", 8), .08, .4); put(creak(.9, 40), Wd("bow", 10), .20, .4)
# --- the sea goes out, and he comes up
a = R("drain"); put(pour(1.7, .2, 1.0, 120, 2600), a, .34, .4); put(rumble(2.3, ((0, .2), (1.2, 1), (2.3, .7))), a, .55, .3); [(put(creak(.5, 50+9*i), a+.95+.07*i, .14, .4), crash(a+1.05+.09*i, .16, 1, 0)) for i in range(6)]; [put(ting(660, .7), a+.2+.33*i, .035, .6) for i in range(5)]
a = R("rise"); put(pour(2.6, 1., .35, 90, 5000), a, .55, .5); put(rumble(2.9, ((0, 1), (1.3, .8), (2.9, .4))), a, .85, .3); boom2(a+.12, .8); [put(splash(1.5), a+.2+.28*i, .22, .5) for i in range(7)]
roar(ROAR, .285, 1.0); screams(ROAR+.2, 1.6, .06); run(ROAR+.3, 1.6, .06, 20)
# --- the fight: every hit has weight
put(creak(.9, 28), SNAP-.9, .30, .4); [put(clink(.6), SNAP-.8+.11*i, .06+.012*i, .4) for i in range(7)]; put(clang(2.2, 210), SNAP, .75, .5); put(clang(1.4, 340), SNAP+.05, .4, .5); boom2(SNAP, .95); [put(clink(.7), SNAP+.12+.07*i, .10, .5) for i in range(8)]; [put(splash(1.4), SNAP+z, .34, .5) for z in (.34, .48)]; put(air(.8, 200, 1400, 1.), SNAP+.05, .3, .4)
put(pour(RAM-R("ram"), .3, 1, 300, 5000), R("ram"), .18, .3); put(tones(.7) if "tones" in globals() else brass(45, .6), R("ram", .05), .12, .6); boom2(RAM, 1.1); crash(RAM, .95, 2.2, 0); crash(RAM+.12, .45, 1.5, 0); put(splash(1.8), RAM+.12, .40, .5); put(creak(1.0, 33), RAM+.15, .30, .4); put(growl(.6, 58), RAM+.06, .30, .6)
[step(R("dash")+.085*i, .16, 260) for i in range(int((R("leap")-R("dash"))/.085))]; put(air(1.0, 250, 1600, 1.2), R("leap"), .36, .5); put(whoosh(.5), R("leap", .04), .30, .4)
rock(TAP, .22, 1500); put(ting(2637, .9), TAP, .12, .7); boom2(TAP+.10, 1.35); put(air(1.2, 3000, 120, .25), TAP+.10, .6, .5); put(clang(1.6, 130), TAP+.10, .25, .7); put(growl(1.2, 74, (560, 980)), TAP+.16, .55, .7); put(pour(1.6, 1, .1, 200, 6000), TAP+.30, .50, .5); [put(splash(1.6), TAP+.35+.16*i, .30, .5) for i in range(5)]
put(whoosh(.3), LANDS-.28, .2, .2); boom2(LANDS, .75); crash(LANDS, .5, 0, 2.2); [rock(LANDS+.95+.03*i, .30-.05*i, 1100+200*i) for i in range(4)]
put(creak(.8, 26), TWANG-.78, .45, .4); put(creak(.5, 44), TWANG-.45, .22, .4); twang(TWANG, .95, 58); boom2(TWANG+.01, .6); put(air(.7, 3200, 500, .3), TWANG+.04, .6, .4)
put(air(HIT-R("bolt"), 700, 3800, 1.8), R("bolt"), .7, .3); boom2(HIT, 1.35); crash(HIT, 1.0, 0, 3.4); put(clang(1.2, 170), HIT, .30, .5); roar(HIT+.10, .42, .85, N=[(74, 1), (70, 1), (65, 1.6)], n=3, up=-24, rough=1.3); put(splash(1.8), HIT+.2, .4, .5)
put(rumble(2.2, ((0, .4), (.9, 1), (2.2, .6))), R("topple"), .6, .3); put(air(.95, 500, 90, 2.2), R("topple"), .65, .4); boom2(PALM, 1.25); crash(PALM, 1.0, 1.5, 3.6); put(scrape(1.2, 1, .8, 40, 500), PALM+.2, .5, .4); put(creak(1.0, 24), PALM+.3, .35, .4); screams(R("topple", .3), 1.8, .09)
put(air(1.0, 900, 70, 2.4), HOLD-1.0, .75, .3); [step(HOLD-.85+.09*i, .15, 280) for i in range(8)]; boom2(HOLD, 1.3); crash(HOLD+.02, .7, .5, 2.6); put(growl(.5, 120, (600, 1100)), HOLD+.08, .16, .3)
a = R("bear"); put(scrape(BURY-a-.05, .35, 1., 40, 380), a, .42, .4); [put(creak(.6, 30+4*i), a+.1+.52*i, .22, .4) for i in range(5)]; [step(a+.25+.12*i, .07, 260) for i in range(9)]; [rock(a+rng.uniform(0, 2.3), rng.uniform(.05, .14), rng.uniform(400, 1300)) for _ in range(26)]
boom2(BURY, 1.35); crash(BURY, 1.05, .8, 4.6); crash(BURY+.22, .6, .4, 3.); put(rumble(2.6, ((0, 1), (.6, .7), (2.6, 0))), BURY, .8, .4); put(air(1.8, 900, 90, .3), BURY+.05, .5, .5)
a = R("dig"); [rock(a+.15*i+rng.uniform(0, .1), .06, rng.uniform(300, 900)) for i in range(12)]; [put(scrape(.28, .2, 1, 120, 900), a+z, .16, .3) for z in (.55, .95, 1.35)]; put(cry(.5)*.8, a+1.55, .05, .4)
a = R("climb"); [step(a+.10*i, .12, 220) for i in range(15)]; put(low(growl(1.3, 46), 700), a+.1, .16, .6)
k = E("hate", .02); put(whoosh(.35), k-.12, .25, .3); rock(TOK, .30, 1250); put(air(3.4, 260, 420, .1), TOK+.3, .05, .7); [heart(R("still")+.75*i, .28) for i in range(2)]; put(low(growl(.9, 40), 420), R("still", .55), .12, .8)
# --- nine hundred arrows
[put(creak(.5, 60+8*i), S("fire1", .1)+.16*i, .08, .4) for i in range(8)]; put(shing(.6), S("fire1", .05), .15, .4)
[twang(SHOT+rng.uniform(0, .16), .16, rng.uniform(110, 190)) for _ in range(16)]; put(air(.9, 1200, 4200, .3), SHOT+.05, .45, .4); x = T(R("dark")-SHOT+.1); sw = un(band(noise(x), 2200, 7000))*(1+.5*np.sin(2*np.pi*13*x)*np.sin(2*np.pi*1.7*x)); put(sw*np.interp(x/x[-1], [0, .3, .75, 1], [.2, .5, 1, .5]), SHOT+.1, .16, .4)
for _ in range(34): k = rng.uniform(SHOT+.2, R("dark")); y = T(.4); put(un(tone(np.linspace(rng.uniform(1900, 3200), rng.uniform(900, 1500), len(y)), [1, .3])*np.sin(np.pi*y/.4)**2), k, rng.uniform(.01, .035), .4)
put(air(1.05, 700, 60, 2.6), R("over"), .9, .4); put(low(big(1.2, 40), 200), R("dark", -.02), .9, .4)
for i, k in enumerate(THUDS): x = T(1.2); put(low(np.tanh(2.6*np.sin(2*np.pi*np.cumsum(30+70*np.exp(-x*12))/SR)*np.exp(-x*3.2))+.6*un(noise(x))*np.exp(-x*9), 520), k, 1.0, .3); [put(low(rock_ := un(band(noise(T(.07)), 200, 1600))*np.exp(-T(.07)*60), 1200), k+rng.uniform(-.03, .30), rng.uniform(.10, .26), .2) for _ in range(16)]
put(low(growl(.7, 48), 700), THUDS[2]+.12, .34, .5); [heart(R("dark")+.42*i+.2, .30) for i in range(4)]
a = R("lift"); put(scrape(.8, .3, 1, 40, 420), a, .22, .5); put(low(growl(1.6, 44, (300, 620)), 900)*np.linspace(1, .3, int(SR*1.6)), a+.25, .42, .8); put(air(FALL-a-.3, 300, 70, 2.), a+.3, .50, .5); boom2(FALL, 1.25); [put(splash(2.0), FALL+.06*i, .48, .6) for i in range(4)]; put(rumble(2.6, ((0, 1), (1., .5), (2.6, 0))), FALL, .7, .5)
# --- cheering, and then nothing at all
a = R("dead"); e = Wd("strong", 2, .15); cheer(a+.05, e-a+.5, .34); [laugh(a+rng.uniform(0, 1.8), rng.uniform(200, 420), 5, .05) for _ in range(6)]
fx[int((Wd("strong", 3, -.12))*SR):int((CRACK-.02)*SR)] *= .0; wet[int((Wd("strong", 3, -.12))*SR):int((CRACK-.02)*SR)] *= .0
x = T(CRACK-Wd("strong", 3, -.12)); put(np.sin(2*np.pi*1480*x)*.4*env(x, x[-1], .3, .1)+un(band(noise(x), 60, 300))*(x/x[-1])**2*.6, Wd("strong", 3, -.12), .10, .3); heart(Wd("strong", 3, -.05), .5)
boom2(CRACK, 1.0); crash(CRACK, .5, 0, 2.4); shine(CRACK+.05, 1.3, .035); [rock(CRACK+.1+.13*i, .10, 900) for i in range(7)]
[put(ting(1318, .8), S("sorry", -.02), .03, .5)]; put(clink(.5), S("sorry", -.08), .07, .4); a = S("no", -.1); [step(a+.092*i, .15, 230) for i in range(int((R("raise_")-a)/.092))]; put(un(band(noise(T(1.2)), 300, 2200))*env(T(1.2), 1.2, .3, .5), S("no", .5), .06, .4)
a = R("raise_"); put(scrape(1.25, .3, 1., 34, 420), a+.52, .85, .4); put(rumble(2.6, ((0, 0), (.6, .8), (2.4, 1), (2.6, 0))), a+.5, .6, .3); put(scrape(1.1, .5, 1., 34, 520), a+1.8, .75, .4); [put(creak(.7, 26+3*i), a+.55+.5*i, .26, .4) for i in range(5)]; [rock(a+rng.uniform(.5, 3.1), rng.uniform(.05, .16), rng.uniform(300, 1100)) for _ in range(34)]; [heart(a+.05+.42*i, .2) for i in range(1)]
for i in range(3): rock(Wd("fine", 2, .02)+.22*i, .12, 1400)
put(giggle(.9, 600), R("laugh", .05), .24, .3); put(giggle(.35, 660), S("nobody", -.35), .06, .4); put(creak(.6, 34), Wd("nobody", 3), .10, .3)
a = R("turn"); put(air(2.4, 240, 420, .1), a, .06, .7); put(gull(1500), a+.9, .03, .8); put(ting(2349, 2.), S("loved", 1.15), .07, .9)
# --- get off him
a = S("head", -.1); cheer(a, 1.2, .16); [put(cloth_, a+.3*i, .14, .3) for i, cloth_ in enumerate([un(band(noise(T(.22)), 150, 1800))*np.sin(np.pi*T(.22)/.22)]*4)]; put(whoosh(.22), R("fly", -.24), .3, .3)
boom2(R("fly"), 1.4); crash(R("fly"), .9, .6, 4.); put(rumble(2.2, ((0, 1), (.5, .8), (2.2, 0))), R("fly"), .9, .4); screams(R("fly", .1), .8, .13); put(air(.9, 300, 1600, 1.), R("fly", .05), .4, .4); [put(splash(1.6), R("fly", .85)+.13*i, .30, .5) for i in range(4)]
for i, n in enumerate(("flipA", "flipB", "flipC")): k = R(n, .46); put(scrape(.36, .4, 1, 60, 700), k-.36, .40, .3); put(big(1.1, 58), k, .7, .4); rock(k, .3, 500); [rock(k+.05+.06*j, .12, 700+90*j) for j in range(5)]; sparkle(k+.04, .055, i*2, 6, .06)
sea(R("toys"), WISH+3.5, .03); [sparkle(R("toys", .3+.42*i), .022, (0, 5, 7, 2)[i], 4, .09) for i in range(4)]; put(low(rock_ if False else big(.6, 48), 160), R("last", .1), .18, .5)
a = R("save"); [put(low(un(band(noise(T(.07)), 200, 1600))*np.exp(-T(.07)*60), 1500), a+rng.uniform(0, 2.2), rng.uniform(.08, .22), .4) for _ in range(46)]; put(low(growl(2.0, 44, (300, 620)), 800), a+.2, .18, .8)
a = R("open"); [put(scrape(.42, .5, 1, 50, 420), a+.50+.42*i, .20, .5) for i in range(4)]; [put(creak(.4, 34+3*i), a+.55+.42*i, .10, .5) for i in range(4)]; sparkle(a+1.6, .05, 0, 6, .14); crackle(a+1.2, WISH, .22)
x = T(.5); put(un(band(noise(x), 400, 3200))*np.sin(np.pi*np.minimum(x/.5, 1))**.6, WISH-.12, .20, .3); put(un(band(noise(T(1.2)), 1500, 7000))*np.exp(-T(1.2)*5), WISH+.22, .04, .5); put(air(2.6, 200, 340, .1), WISH+.4, .07, .7); put(low(growl(.3, 40), 200)*0, WISH, .0)
# --- home
a = R("bring"); [(put(low(big(1.2, 40), 260), a+.10+.92*i, .55, .5), put(splash(1.6), a+.16+.92*i, .20, .6)) for i in range(3)]; put(low(growl(1.5, 50, (300, 640)), 900), a+.3, .10, .7); put(giggle(.5, 740), a+1.2, .07, .4)
a = R("carry"); sea(a, SINK, .10); [put(splash(.8), a+.05+.49*i, .10, .3) for i in range(9)]; put(creak(1.0, 24), a, .26, .4); put(gull(1500), a+2.4, .05, .7); put(gull(1750), a+3.1, .04, .7)
a = R("weak"); [heart(a+.4+z, .5) for z in np.cumsum([0, .62, .56, .50, .45]) if a+.4+z < SINK]; put(creak(1.1, 28), a+.5, .30, .4); put(scrape(max(SINK-a-.5, .4), .3, 1, 40, 380), a+.5, .30, .3); put(growl(.4, 130, (640, 1200)), SINK-.35, .07, .3); boom2(SINK+.02, .6); [put(splash(1.8), SINK+.05*i, .40, .4) for i in range(3)]
u0 = SINK+.30; put(low(un(noise(T(1.5))), 240)*env(T(1.5), 1.5, .2, .8), u0, .35, .4); [put(np.sin(2*np.pi*np.cumsum(np.linspace(180+40*i, 520+60*i, int(SR*.10)))/SR)*np.sin(np.pi*T(.10)[:int(SR*.10)]/.10), u0+.12+.13*i, .10, .5) for i in range(6)]
a = R("cup"); put(scrape(1.1, .3, .8, 40, 360), a+.32, .26, .6); put(low(big(1., 40), 180), a+.30, .4, .6); [put(dripp(120+40*i) if "dripp" in globals() else ting(1400+130*i, .3), a+.8+.37*i, .04, .8) for i in range(6)]; sea(a+.3, END-.1, .055)
a = R("same"); put(low(growl(1.0, 54, (320, 680)), 1100), a+.5, .14, .8); a = R("wrestle"); put(creak(.9, 60), a+.3, .10, .3); put(low(big(1., 60), 400), WIN-.08, .5, .4); put(giggle(1.0, 600), WIN+.05, .22, .4); [put(low(growl(.20, 62*(1-.03*i), (380, 800)), 1500), WIN+.35+.24*i, .30, .8) for i in range(4)]; sparkle(WIN, .03)
a = R("hum"); roar(a+.30, .62, .42, N=HB, n=6, up=-24, rough=.08); [put(ting(hz(z), 1.8), a+.4+.5*i, .014, .9) for i, z in enumerate((86, 93, 90, 98, 95, 93, 90, 86))]
group(.62*np.interp(np.arange(N)/SR, *zip((0, 1), (R("drain"), 1), (R("rise"), .80), (BURY, .78), (BURY+2, 1), (R("over"), 1), (THUDS[0], .85), (FALL, .8), (S("dead"), .95), (R("fly", -.1), .95), (R("fly"), .74), (R("flipA"), 1), (END, 1))))
if os.environ.get("SHOW"):                                # how far each line stands above the sounds, in the speech range (dB)
    a, b = band(vox, 300, 4000), band(fx + .4*wet, 300, 4000)*.4; print({l["id"]: round(float(10*np.log10((a[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()/(b[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()))) for l in LINES})
# LEVELS
level(-1, END+1, 0)
