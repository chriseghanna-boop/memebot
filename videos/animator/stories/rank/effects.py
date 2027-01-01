"""The Boy Who Hid His Rank. Runs inside sound.py. Every sound and tune is made here (the tune is my own). MUSIC=0 leaves the tunes out."""
import ast, os, re
from scipy.signal import lfilter
def tools(f):                                             # only the instruments (functions), not the tunes and hits of that film
    t = ast.parse(f.read_text()); keep = [n for n in t.body if isinstance(n, ast.FunctionDef) and n.name not in ("put", "band", "roar", "song", "group", "theme") or isinstance(n, ast.Assign) and (isinstance(n.value, (ast.Lambda, ast.Dict)) or isinstance(n.targets[0], ast.Name) and n.targets[0].id in ("JIG", "JB", "CH_", "MIN")) and getattr(n.targets[0], "id", "") not in ("R", "S", "E")]
    exec(compile(ast.Module(keep, []), f.parent.name, "exec"), globals())
for n in ("egg", "thirteen", "watch", "bigsword", "giant"): tools(STORY.parent/n/"effects.py")
DUCK = .70; vox[:] = 0                                    # every line equally loud, music further down while someone talks
for l, v in zip(LINES, V): q = np.sqrt((v[np.abs(v) > .03]**2).mean()); put(np.tanh(v*.30/q), S(l["id"]), .66, 0, vox)
AT = {n: (E(k[:-1]) if k.endswith("e") else S(k))+float(o) for p in "1234" for n, k, o in re.findall(r"shot\('(\w+)','(\w+)',(-?[\d.]+)", (STORY/f"shots{p}.js").read_text())}   # when each picture starts
AT |= {"hitC": S("a1", -.1), "hitB": S("a1", .66), "hitA": S("a1", 1.40), "boom1": S("c3", -.12), "after1": E("c3", -.38), "boom2": S("c4", -.12), "after2": E("c4", -.42)}
_o = sorted(AT.values())+[END]; R = lambda n, d=0: AT[n]+d; Z = lambda n: next(x for x in _o if x > AT[n]+1e-6)
pop = lambda at, v, a=300, b=1100: put(np.sin(2*np.pi*np.cumsum(np.linspace(a, b, int(.1*SR)))/SR)*np.sin(np.pi*np.arange(int(.1*SR))/(.1*SR)), at, v, .3)
def slide(at, d, f0, f1, v): x = T(d); f = np.linspace(f0, f1, len(x))*(1+.015*np.sin(2*np.pi*6*x)); put(tone(f, [1, .3, .12])*np.sin(np.pi*np.minimum(x/d, 1))**.6, at, v, .4)
# ---------- the tune: 16 beats, sad or happy ----------
SAD_ = [(62, 1), (69, 1), (67, .5), (65, .5), (64, 1), (65, 1), (62, 1), (64, 2), (62, 1), (70, 1), (69, .5), (67, .5), (65, 1), (67, 1), (64, 1), (62, 2)]
HAP_ = [(m+{65: 1, 70: 1}.get(m, 0), n) for m, n in SAD_]
CSAD = ((38, 50, 53, 57), (36, 48, 52, 55), (34, 46, 53, 58), (33, 49, 52, 57), (34, 46, 50, 58), (41, 48, 53, 57), (33, 49, 55, 61), (38, 50, 53, 57))
CHAP = ((38, 50, 54, 57), (33, 49, 52, 57), (35, 47, 54, 59), (33, 49, 52, 57), (43, 50, 55, 59), (38, 50, 54, 57), (33, 49, 55, 61), (38, 50, 54, 57))
def box1(m, v, at, d=2.): x = T(d); f = hz(m); put(sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*z)*g for r, z, g in ((1, 3, 1), (2.01, 5, .4), (5.4, 12, .2))), at, .07*v, .6)
def play(a, b, q, how, v, hap=0, up=0, mel=1, ch=1, dr=0, frm=0):
    if os.environ.get("MUSIC") == "0": return
    p = 0.
    while a+(p-frm)*q < b-.05:
        for m, n in (HAP_ if hap else SAD_):
            t0 = a+(p-frm)*q; d = min(n*q, b-t0); p += n
            if t0 < a-.01 or t0 > b-.05 or not mel: continue
            m += up
            if how == "pizz": put(pizz(m), t0, .30*v, .3); put(pizz(m+12), t0, .10*v, .3)
            if how == "lyre": put(lyre(hz(m), 2.0, .6), t0, .24*v, .5)
            if how == "box": box1(m+12, v, t0); put(lyre(hz(m), 2., .8), t0, .10*v, .5)
            if how == "str": put(strings([m, m+12], d+.3, .10, .3), t0, .15*v, .6)
            if how == "brass": put(brass(m, d+.08, .03), t0, .20*v, .5); put(brass(m-12, d+.08, .03), t0, .16*v, .5); put(strings([m+12], d+.15, .05, .2), t0, .10*v, .6)
            if how == "choir": put(choir((m, m+12), d+.35, .12, .3), t0, .28*v, .8)
            if how == "pipe": put(pipe(m+12, d*.95), t0, .08*v, .5); put(pizz(m), t0, .16*v, .4)
    for j in range(200):
        t0 = a+(2*j-frm)*q
        if t0 > b-.05 or not ch: break
        if t0 < a-.01: continue
        c = (CHAP if hap else CSAD)[j % 8]; d = min(2*q, b-t0)
        if how in ("pizz", "pipe"): put(pizz(c[0]+12), t0, .34*v, .2); [put(pizz(z+12), t0+k*q, .11*v, .3) for k in (.5, 1.5) for z in c[1:] if t0+k*q < b]; put(pizz(c[1]), min(t0+q, b), .20*v, .2)
        elif how in ("lyre", "box"): [put(lyre(hz(z+12), 2.4, .9), t0+q*.5*i, .085*v, .5) for i, z in enumerate((c[0], c[1], c[2], c[3])) if t0+q*.5*i < b]
        else: put(strings([z+12 for z in c[1:]]+[c[0]+12], d+.25, .1, .3), t0, .17*v, .6); how != "str" and (put(brass(c[0]+12, d+.1), t0, .18*v, .4), put(choir([z+12 for z in c[1:]], d+.2, .1, .25), t0, .16*v, .7))
        if dr: [put(drum(.9, 84) if k == 0 else drum(.5, 130) if k == 1 else tek(), t0+k*q, (.34, .22, .12)[int(k*2) % 3]*dr, .25) for k in (0, .5, 1, 1.5) if t0+k*q < b]
def chord(at, d, ms, v, a=.05): [put(brass(m, d, a), at, .16*v, .5) for m in ms[:3]]; put(strings([m+12 for m in ms], d, a, .3), at, .22*v, .5); put(choir([m+12 for m in ms[1:]], d, a, .3), at, .20*v, .7); put(big(1), at, .5*v, .4)
def war_(a, b, v, q=.17, m=50):                           # fast fight drums and low strings
    i = 0
    while a+i*q < b-.02: put(drum(.9 if i % 4 == 0 else .5, (78, 130, 110, 130)[i % 4]), a+i*q, v*(.42 if i % 4 == 0 else .22), .25); put(pizz(m-12+(0, 0, 3, 0, 5, 0, 3, 1)[i % 8]), a+i*q, .26*v, .2); i += 1
def dark(a, b, v, ms=(50, 53, 56)): put(choir(ms, b-a, .5, .5), a, .22*v, .8); put(strings([m-12 for m in ms], b-a, .4, .4), a, .18*v, .6); put(rumble(b-a, ((0, 0), (.6, 1), (b-a, .4))), a, .30*v, .3)
stonehit = lambda at, v, m: (put(big(.9, 60), at, .5*v, .4), put(ting(hz(m+24), 1.6), at, .14*v, .7), [put(lyre(hz(m+z), 1.5, .5), at+.04*i, .20*v, .5) for i, z in enumerate((0, 4, 7, 12))], put(whoosh(.3), at-.16, .25*v, .2))
def crowdlaugh(a, d, v, n=12): [laugh(a+rng.uniform(0, d), float(rng.choice((210, 265, 320, 350, 390, 410, 290, 240))), int(rng.integers(4, 7)), v*.17) for _ in range(n)]
def explode(at, v): boom2(at, v); thunder(at+.02, .7*v); crash(at+.05, .8*v, 1.4, 2.0); put(pour(1.5, 1, .05, 200, 5000), at+.15, .35*v, .4)
def bellbig(at, v): x = T(2.6); put(sum(np.sin(2*np.pi*f*x)*np.exp(-x*k)*g for f, k, g in ((220, 1.1, .6), (440, 1.4, 1), (523, 1.8, .7), (660, 2.2, .5), (880, 2.6, .55), (1188, 4, .3), (1760, 6, .2))), at, v, .6)
yip = lambda at, v, f=620: put(un(band(tone(np.interp(T(.13), [0, .03, .13], [f, f*1.6, f*.9]), [1/(k+1)**.6 for k in range(10)]), 500, 2600))*np.sin(np.pi*T(.13)/.13)**.5, at, v, .3)
beastroar = lambda at, d, v, f=70: (put(growl(d, f, (520, 1000)), at, .55*v, .7), put(growl(d, f*1.5, (700, 1500)), at+.03, .25*v, .7), put(air(d, 400, 1400, .6), at, .30*v, .5), put(rumble(d, ((0, .4), (.3, 1), (d, .1))), at, .5*v, .4))
# ---------- 1. the secret ----------
h = R("hitC")+.24; play(0, R("vanish"), .30, "pipe", .95, 1, 0, 1, 1, .5)
stonehit(h, 1.0, 62); stonehit(R("hitB")+.18, 1.0, 64); stonehit(R("hitA")+.18, 1.1, 66); stonehit(R("hitS")+.26, 1.5, 69); yip(h+.28, .14); yip(R("hitB")+.45, .12, 420); put(growl(.7, 90, (600, 1300)), R("hitS")+.62, .34, .5); put(pour(.9, .7, .1, 300, 4000), R("hitS")+.75, .30, .4)
slide(R("notsss")+.40, .55, 900, 260, .09); run(R("notsss")+.45, .8, .20, 26); dark(R("vanish"), R("myturn")-.05, .9); put(air(1.4, 200, 1800, 1.5), R("vanish")+.3, .30, .5); put(ting(1568, 1.6), E("a3", -.5), .10, .8); put(un(riser(.7)), E("a3", -.6), .10, .4)
play(R("ryan"), R("myturn")-.1, .62, "box", 1.0); [step(R("ryan")+.1+.33*i, .18, 120) for i in range(3)]; put(creak(.9, 30), E("a4", -.75), .22, .5); put(low(big(1., 50), 300), E("a4", -.02), .45, .6)
[step(R("myturn")+.15+.30*i, .20, 140) for i in range(5)]; [heart(R("myturn")+.1+.62*i, .42) for i in range(7)]; put(strings((50, 57, 62), R("sss")-R("myturn"), .5, .1), R("myturn"), .12, .5)
f = R("finger"); H = E("a6", -.1); put(rock(H, .05, 1800) or ting(2637, 1.2), H, .16, .8); put(un(riser(max(R("sss")-H+.55, .5))), H, .20, .4)
H = S("a7"); put(big(1), H, .9, .5); [put(choir((62, 65, 69, 74), .9, .05, .2), H, .40, .8), put(brass(50, .8), H, .26, .5), put(brass(57, .8), H, .22, .5), put(shing(.9), H, .16, .6)]; put(rumble(1.5, ((0, .3), (1.3, 1), (1.5, 0))), H, .6, .3); [put(ting(880, .5), H+.35+.13*i, .05, .4) for i in range(8)]
H = S("a8", .30); put(whoosh(.2), H-.05, .5, .1); pop(H+.02, .3, 900, 260); step(H+.28, .3, 110); play(E("a8", -.55), R("rankE")+.4, .42, "pizz", .5, 0, 0, 1, 0)
H = E("a9", -.25); [put(tock(), R("rankE")+.1+.16*i, .12, .3) for i in range(5)]; [put(brass(m, d, .03), H+a, .17, .4) for m, a, d in ((58, 0, .18), (57, .20, .18), (56, .40, .18), (55, .60, .65))]
crowdlaugh(R("laugh"), 1.0, 1., 14); H = R("dog"); [yip(H+.18+.19*i, .18, 700) for i in range(6)]; ha(H+.15, 5, 260, .10, .19); play(R("laugh"), R("note1"), .24, "pizz", .8, 1, 0, 1, 1, .2)
scr = lambda at, n=4: [put(un(band(noise(T(.10)), 2200, 7000))*np.sin(np.pi*T(.10)/.10), at+.14*i, .07, .2) for i in range(n)]
scr(R("note1")+.3); put(pizz(50), R("note1")+.25, .3, .3); put(pizz(49), R("note1")+.75, .3, .3)
# ---------- 2. acting weak ----------
play(R("beasts"), R("night")-.1, .27, "pipe", .8, 1, 0, 1, 1, .35); [yip(R("beasts")+.3+.27*i, .12, x) for i, x in enumerate((700, 430, 880, 560))]; H = R("tdrag"); [put(whoosh(.35), H+.1+.42*i, .35, .3) for i in range(4)]; put(growl(.9, 82, (560, 1200)), H+.55, .42, .6); put(pour(.8, .8, .1, 300, 4200), H+.75, .30, .4)
slide(R("biscuit")+.1, .35, 800, 380, .07); [snore(R("biscuit")+.75+.85*i, .7, .10) for i in range(2)]
play(R("night"), R("iwas")-.05, .58, "box", 1.0); put(strings((50, 53, 57), R("iwas")-R("night"), 1., .6), R("night"), .09, .6); put(low(un(noise(T(R("iwas")-R("night")))), 300), R("night"), .05, .3)
play(R("iwas"), R("hand"), .25, "pizz", .95, 0, 0, 1, 1, .2); H = S("b6", .38); put(pour(1.1, 1, .2, 300, 3000), H, .40, .3); put(splash(.7), H+.05, .28, .3); crowdlaugh(H+.35, .5, .8, 6); [put(dripp(600+90*i), R("cold")+.3+.4*i, .08, .4) for i in range(4)]; put(ting(1760, 1.), E("b7", -.1), .06, .6)
H = S("b8", .42); put(whoosh(.25), H-.2, .4, .2); put(clang(.9, 190), H, .55, .5); boom2(H, .55); put(crack(), H+.02, .4, .3); slide(R("hand")+.05, .9, 420, 1250, .09); [pop(R("hand")+.15+.25*i, .12, 200, 420) for i in range(4)]; laugh(R("hand")+.1, 480, 3, .0)
[put(tock(), R("ow")+.1+.25*i, .10, .3) for i in range(3)]; scr(R("note2")+.15, 5); [put(pizz(m), R("note2")+a, .32, .3) for m, a in ((50, .1), (53, .35), (56, .6))]
H = E("b10", -.52); [put(creak(.5, 40), R("snap")+.1, .25, .3)]; put(crack(), H, .8, .5); put(twang(H, .5) or whoosh(.3), H, .4, .3); crash(H, .45, 1.2, 0); screams(H+.1, .9, .10)
H = S("b11", .12); put(big(1), H, .7, .4); put(ting(2093, 1.6), H, .12, .7); put(creak(.9, 30), H+.05, .28, .4); put(choir((62, 66, 69), 1.9, .2, .5), H, .22, .8); put(strings((50, 57, 62), 2., .2, .5), H, .14, .6)
play(R("fast"), R("candle")-.1, .21, "pipe", 1.0, 1, 0, 1, 1, .5); [step(R("fast")+.11*i, .16, 200) for i in range(11)]
# ---------- 3. the candle ----------
play(R("candle"), R("boom1")+1.0, .55, "box", 1.05, 1); flm = lambda a, b, v: put(un(band(noise(T(b-a)), 250, 1400))*(.7+.3*np.sin(2*np.pi*7*T(b-a))), a, v, .2); flm(R("candle"), R("midoor"), .045)
for n, k in (("after1", "c3"), ("after2", "c4")):
    H = R(n)-.12; put(un(riser(.6)), H-.6, .16, .2); explode(H, .95); [rock(H+.5+rng.uniform(0, .7), .2, rng.uniform(500, 1400)) for _ in range(8)]; [put(pizz(m), H+.75+a, .28, .4) for m, a in ((57, 0), (56, .18))]
put(growl(.35, 150, (500, 900)), R("after2")+.35, .10, .3); play(R("tiny"), R("keeps")+1.3, .52, "box", 1.15, 1); H = S("c5", 1.15); sparkle(H, .05, 0, 6, .09); put(strings((62, 66, 69), 2., .6, .8), H, .12, .6)
put(creak(.6, 50), R("midoor"), .20, .4); H = E("c6", -.45); put(un(band(noise(T(.3)), 800, 4000))*np.sin(np.pi*T(.3)/.3), H, .10, .3); put(pizz(74), H, .2, .4); sparkle(R("keeps")+.5, .05, 0, 5, .08)
# ---------- 4. the trophy ----------
H = E("d1", -.75); play(R("trophy"), R("circled")-.1, .26, "brass", .62, 1, 0, 1, 1, .6); crowdlaugh(R("trophy"), 2.0, .9, 18); cheer(R("trophy"), 1.6, .16); sparkle(H, .06); H = E("d2", -.9); put(ting(2637, 1.8), H, .13, .8); sparkle(H, .05, 0, 4, .05); [put(whoosh(.15), R("trophy")+.3+.5*i, .1, .2) for i in range(4)]
scr(R("circled")+.2, 6); put(low(big(1., 46), 260), R("circled")+.75, .5, .6); put(strings((49, 50), 1.3, .2, .1), R("circled"), .13, .6)
# ---------- 5. the monster ----------
H = S("e1", .45); thunder(H, 1.0); boom2(H+.1, .9); put(air(1.6, 1200, 120, .5), H, .5, .5); [put(whoosh(.5), H+.3*i, .2, .4) for i in range(4)]
dark(H, R("dragfly"), 1.5, (50, 51, 56)); H = R("eyes"); [put(big(.8, 60), H+.25+.16*i, .45, .4) for i in range(3)]; [put(shing(.4), H+.25+.16*i, .07, .5) for i in range(3)]; beastroar(H+.75, 1.1, .7, 46)
H = E("e3", -.42); war_(R("dragfly"), H, .9); [put(whoosh(.35), R("dragfly")+.1+.35*i, .4, .3) for i in range(3)]; put(growl(.7, 85, (560, 1300)), R("dragfly")+.4, .4, .5); put(pour(.8, .9, .2, 300, 4200), R("dragfly")+.85, .35, .4); boom2(H, 1.1); put(clang(1., 160), H, .30, .5); slide(H+.1, .7, 1400, 500, .12); put(ting(3136, 1.), H+.75, .14, .8)
war_(R("run"), R("stay")-.2, .8); screams(R("run"), 1.6, .20); run(R("run"), 1.3, .24, 26); [rock(R("run")+rng.uniform(0, 2.2), .25, rng.uniform(300, 900)) for _ in range(9)]; put(low(big(1., 44), 200), R("tstuck")+.1, .7, .5)
[heart(R("stay")+.15+.72*i, .62) for i in range(7)]; play(R("stay"), E("e6", -.55), .66, "lyre", .8); put(strings((38+12, 57, 62), R("down")-R("stay"), 1.2, .1), R("stay"), .13, .6); put(air(2.4, 200, 700, .5), R("save"), .16, .7); H = E("e6", -.55); put(big(1), H, .55, .5); put(shing(.5), H, .08, .5)
H = Z("down")-.30; war_(R("down"), H-.25, 1.0, .14); beastroar(R("down"), .8, .8, 50); put(air(H-R("down")-.2, 200, 1600, 2.2), R("down")+.2, .8, .4); put(un(riser(H-R("down"))), R("down"), .22, .3)
HOLD = R("stopped"); boom2(HOLD, 1.35); thunder(HOLD+.02, .9); put(clang(1.8, 130), HOLD, .30, .7); [rock(HOLD+.15+i*.05, .24*(1-i/18), rng.uniform(400, 1400)) for i in range(18)]
put(rumble(Z("yousaid")-HOLD, ((0, .9), (1, .35), (Z("yousaid")-HOLD, .3))), HOLD+.2, .35, .3); put(creak(1.0, 22), R("holding")+.2, .26, .6); put(choir((57, 62, 69), R("yousaid")-R("holding"), .5, .3), R("holding"), .16, .8); [put(tock(), R("weakest")+.15+.3*i, .0, .3) for i in range(2)]
H = R("yousaid"); play(H, R("putdown"), .50, "str", 1.0, 1); put(big(1), E("e10", -.45), .8, .5); sparkle(E("e10", -.4), .05)
# ---------- 6. he stops pretending ----------
play(R("putdown"), R("oneeye")+.5, .56, "lyre", 1.05, 1); [snore(R("putdown")+.3+1.0*i, .8, .08) for i in range(3)]; beastroar(R("putdown")+.1, .9, .16, 48)
H = S("f3", .55); pop(H, .30, 300, 1300); put(shing(1.0), H, .22, .6); put(big(1), H, .9, .5); put(choir((62, 69, 74), 1.3, .05, .4), H, .30, .8); sparkle(H+.05, .07, 5)
B = R("big"); put(un(riser(B-R("shade")-.1)), R("shade"), .22, .4); put(rumble(B-R("shade"), ((0, 0), (B-R("shade"), 1))), R("shade"), .7, .3); put(air(B-R("shade"), 150, 1400, 2.), R("shade"), .5, .4); [step(R("shade")+.3+.05*i, .1, 200) for i in range(8)]
boom2(B, 1.2); chord(B, .95, (50, 57, 62, 66), 1.5); W = Z("big")-1.05; beastroar(W, 1.3, 1.35, 62); chord(B+.95, .9, (48, 55, 60, 64), 1.3)
C = R("climb"); [(stonehit(C+d, 1.5+.3*i, 62+3*i), put(brass(50+3*i, .36), C+d, .34, .4), put(drum(1, 80), C+d, .5, .3)) for i, d in enumerate((0, .42, .80, 1.16))]; put(choir((62, 66, 69, 74), .5, .03, .05), C+1.16, .45, .6); put(un(riser(.5)), C+1.15, .25, .3); explode(C+1.62, 1.2); [put(ting(hz(86+int(z)), .6), C+1.7+.05*i, .08, .6) for i, z in enumerate((12, 7, 16, 4, 12, 0, 7))]
K = R("clash")+.62; war_(C+1.75, R("leap")-.02, 1.1, .145); put(air(.6, 200, 1700, 2.2), K-.6, .7, .3); boom2(K, 1.35); thunder(K, .8); put(clang(1.4, 150), K, .32, .6); beastroar(K+.1, .8, 1.0, 66)
play(R("armrun"), R("leap"), .145, "brass", 1.0, 0); [step(R("armrun")+.083*i, .34, 130 if i % 2 else 170) for i in range(12)]
L0 = R("leap"); put(whoosh(.5), L0, .5, .3); put(choir((62, 69, 74, 78), R("hit")-L0+.15, .15, .03), L0, .34, .8); [put(tek(), L0, .0)]; heart(L0+.2, .6); P = R("hit")+.12; put(air(P-L0-.15, 250, 3600, .9), L0+.1, .7, .2)
fx[int((P-.05)*SR):int(P*SR)] *= .05; put(big(1.), P, 1.0, .2); put(clang(.5, 240), P, .30, .3); put(ting(2093, .5), P, .12, .3)
Q = R("hit")+.40; boom2(Q, 1.6); thunder(Q+.02, 1.4); explode(Q+.03, 1.2); put(air(2.2, 2600, 90, .3), Q, .9, .5); put(pour(2.6, 1, .05, 200, 6500), Q+.1, .50, .5); put(growl(1.2, 58, (500, 950))*np.linspace(1, .1, len(growl(1.2, 58, (500, 950)))), Q+.1, .40, .8)
chord(R("wave")+.15, 1.0, (50, 57, 62, 66), 1.35); chord(R("wave")+1.15, 1.1, (43, 55, 59, 62), 1.1); step(R("wave")+.60, .4, 90); play(R("gone"), R("cheer")-.2, .50, "lyre", 1.05, 1, 12); put(strings((62, 66, 69), R("cheer")-R("gone"), .8, .6), R("gone"), .12, .6); pop(R("gone")+1.10, .22, 260, 620); snore(R("gone")+1.15, .6, .06); flm(R("stillburn"), R("cheer"), .05); sparkle(R("stillburn")+.9, .06)
# ---------- 7. the bell ----------
play(R("cheer"), R("bell"), .215, "brass", 1.05, 1, 0, 1, 1, .9); cheer(R("cheer"), 1.5, .42); [put(pizz(74+z), R("cheer")+.2*i, .12, .3) for i, z in enumerate((0, 4, 7, 12, 7, 4))]
[bellbig(R("bell")+.22+.60*i, .17) for i in range(3)]; put(un(band(noise(T(.4)), 900, 4200))*(T(.4)/.4)**2, R("frozen")+.35, .18, .3); put(low(un(noise(T(1.7))), 300), R("frozen"), .06, .4); put(strings((49, 50, 56), 1.6, .8, .1), R("frozen")+.3, .12, .6)
H = R("newdoor"); put(scrape(.85, .6, 1, 40, 420), H, .6, .5); put(rumble(.9, ((0, .5), (.8, 1), (.9, .4))), H, .6, .3); put(big(1, 46), H+.66, .9, .5); put(creak(.9, 26), H+.75, .40, .6); dark(H+.5, R("stands"), 1.35, (50, 53, 59)); [heart(R("comewith")+.2+.7*i, .4) for i in range(3)]
H = R("stands"); run(H, .5, .35, 18); step(H+.55, .5, 90); put(drum(1, 80), H+.58, .6, .4); play(H+.6, R("miaE"), .46, "str", 1.0, 1); play(R("miaE"), R("allE"), .46, "str", 1.25, 1, 0, 1, 1, .4, 9); H = R("allE"); play(H, R("pull"), .30, "brass", .95, 1, 0, 1, 1, .9); [(pop(H+a+.1, .22, 350, 1000), put(drum(.9, 100), H+a+.1, .35, .3), put(ting(hz(86+z), .7), H+a+.1, .05, .5)) for a, z in zip((0, .22, .45, .62, .8, 1.0, 1.15), (0, 2, 4, 5, 7, 9, 12))]
# ---------- 8. the door ----------
H = R("pull"); D = R("left"); fx[int((H-.05)*SR):int(H*SR)] *= .3; boom2(H, .8); put(air(D-H, 180, 1300, .8), H, .80, .5); put(rumble(D-H, ((0, .5), (D-H-.3, 1), (D-H, .2))), H, .7, .3); dark(H, D, 1.3, (50, 53, 56)); war_(H, D-.35, .7, .16); put(scrape(1.2, 1, .5, 200, 2000), H+.2, .16, .3); put(un(riser(D-H-.1)), H, .16, .4)
H = R("grab"); put(un(band(noise(T(.09)), 500, 3000))*np.exp(-T(.09)*40), H+.05, .5, .3); put(big(.7), H+.05, .5, .3); H += .95; slide(H, .3, 700, 260, .10); put(whoosh(.3), H, .5, .3); fx[int((D-.18)*SR):int(D*SR)] *= .3; boom2(D-.16, .9); put(low(big(1.4, 40), 200), D-.1, .7, .8)
play(D+.1, R("dark"), .50, "lyre", .9); N2 = R("dark"); put(low(un(noise(T(END-N2))), 260), N2, .06, .4); put(rumble(END-N2, ((0, .3), (END-N2, .5))), N2, .22, .3); [put(dripp(500+70*i), N2+.6+1.1*i, .07, .9) for i in range(3)]; [step(N2+1.0+.5*i, .14, 120) for i in range(3)]
play(R("itwas")+.1, R("part2"), .62, "box", 1.0); put(strings((50, 53, 57), R("part2")-R("itwas"), 1., .6), R("itwas"), .11, .7); put(low(big(1., 50), 300), E("h3", -.3), .5, .7)
H = E("h5", -.75); put(strings((49, 50, 56), H-R("part2")+.1, 1.5, .05), R("part2"), .15, .7); put(un(riser(1.4)), H-1.4, .18, .4); fx[int((H-.10)*SR):int(H*SR)] *= .1; boom2(H, 1.3); beastroar(H+.1, 1.8, .55, 38); dark(H, END, 1.6, (50, 51, 56)); J = H+.75; boom2(J+.08, 1.0); put(clang(1.6, 120), J+.08, .35, .7); put(brass(38, 1.6), J+.08, .30, .6); put(brass(50, 1.6), J+.08, .30, .6)
if os.environ.get("SHOW"):                                # how far each line stands above the sounds, in the speech range (dB); loudness of every 2 seconds
    a, b = band(vox, 300, 4000), band(fx + .4*wet, 300, 4000)*(1-DUCK); print({l["id"]: round(float(10*np.log10((a[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()/(b[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()))) for l in LINES})
    print([round(float(10*np.log10((band(fx, 150, 8000)[i*SR*2:(i+1)*SR*2]**2).mean()+1e-9))) for i in range(int(END//2))])
_d = sosfilt(butter(2, 150, fs=SR, output="sos"), fx); fx -= .7*_d   # phones cannot play the deepest part
fx = np.tanh(fx*.9)/.9
# LEVELS
level(-1, END+1, 0)
crickets = 0
