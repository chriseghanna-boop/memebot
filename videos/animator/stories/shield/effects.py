"""The Shield That Remembers. Runs inside sound.py. Every sound and tune is made here (the tune is my own). MUSIC=0 leaves the tunes out."""
import ast, os, re
from scipy.signal import lfilter
def tools(f):                                             # only the instruments (functions), not the tunes and hits of that film
    t = ast.parse(f.read_text()); keep = [n for n in t.body if isinstance(n, ast.FunctionDef) and n.name not in ("put", "band", "roar", "song", "group", "theme") or isinstance(n, ast.Assign) and (isinstance(n.value, (ast.Lambda, ast.Dict)) or isinstance(n.targets[0], ast.Name) and n.targets[0].id in ("JIG", "JB", "CH_", "MIN")) and getattr(n.targets[0], "id", "") not in ("R", "S", "E")]
    exec(compile(ast.Module(keep, []), f.parent.name, "exec"), globals())
for n in ("egg", "thirteen", "watch", "bigsword", "giant"): tools(STORY.parent/n/"effects.py")
DUCK = .70; vox[:] = 0                                    # every line equally loud, music further down while someone talks
for l, v in zip(LINES, V): q = np.sqrt((v[np.abs(v) > .03]**2).mean()); put(np.tanh(v*.30/q), S(l["id"]), .66, 0, vox)
Wd = lambda k, n, d=0: W[k][n]+d                          # when a word of a line starts
AT = {n: (Wd(k.split("#")[0], int(k.split("#")[1])) if "#" in k else E(k[:-1]) if k.endswith("e") else S(k))+float(o) for n, k, o in re.findall(r"shot\('(\w+)','([\w#]+)',(-?[\d.]+)", (STORY/"film.js").read_text())}   # when each picture starts
_o = sorted(AT.values())+[END]; R = lambda n, d=0: AT[n]+d; Z = lambda n: next(x for x in _o if x > AT[n]+1e-6)
pop = lambda at, v, a=300, b=1100: put(np.sin(2*np.pi*np.cumsum(np.linspace(a, b, int(.1*SR)))/SR)*np.sin(np.pi*np.arange(int(.1*SR))/(.1*SR)), at, v, .3)
def slide(at, d, f0, f1, v): x = T(d); f = np.linspace(f0, f1, len(x))*(1+.015*np.sin(2*np.pi*6*x)); put(tone(f, [1, .3, .12])*np.sin(np.pi*np.minimum(x/d, 1))**.6, at, v, .4)
# ---------- the tune: 16 beats, sad or proud ----------
SAD_ = [(62, 1), (65, .5), (67, .5), (69, 1.5), (67, .5), (65, 1), (62, 1), (60, 2), (62, 1), (65, .5), (67, .5), (72, 1.5), (70, .5), (69, 1), (67, 1), (69, 2)]
HAP_ = [(62, 1), (66, .5), (67, .5), (69, 1.5), (67, .5), (66, 1), (62, 1), (64, 2), (62, 1), (66, .5), (67, .5), (74, 1.5), (71, .5), (69, 1), (66, 1), (62, 2)]
CSAD = ((38, 50, 53, 57), (41, 48, 53, 57), (34, 46, 53, 58), (36, 48, 52, 55), (38, 50, 53, 57), (36, 48, 52, 55), (34, 46, 53, 58), (33, 49, 52, 57))
CHAP = ((38, 50, 54, 57), (38, 50, 54, 57), (35, 47, 54, 59), (33, 49, 52, 57), (38, 50, 54, 57), (43, 50, 55, 59), (33, 49, 52, 57), (38, 50, 54, 57))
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
def bong(at, v, f=205): x = T(1.9); put(sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*k)*g for r, k, g in ((1, 2.2, 1), (1.51, 2.8, .8), (2.24, 3.4, .7), (2.93, 4.5, .6), (4.1, 6, .45), (5.6, 9, .3))), at, .34*v, .6); put(big(.8, 70), at, .6*v, .4); put(whoosh(.25), at-.16, .4*v, .2)
def moo(at, v, d=1.1, f=150): p = T(d)/d; put(band(tone(f*np.interp(p, [0, .15, .7, 1], [.8, 1.1, 1, .78]), [1/(k+1)**.5 for k in range(14)]), 250, 900)*np.interp(p, [0, .1, .8, 1], [0, 1, .8, 0]), at, .5*v, .4)
knock = lambda at, v, m=62: (put(tock(), at, .45*v, .5), put(drum(.7, 150), at, .5*v, .4), put(lyre(hz(m), 1.4, .5), at, .22*v, .6))
thud = lambda at, v, m=62: (stonehit(at, v, m), put(drum(1, 90), at, .55*v, .3))
surf = lambda a, b, v: put(band(noise(T(b-a)), 250, 2200)*(.55+.45*np.sin(2*np.pi*.27*T(b-a))), a, v, .2)
surf(0, R("s1"), .030); surf(R("s1"), R("s6"), .045); surf(R("s6"), R("g1"), .035); surf(R("g1"), END, .050)
# ---------- 1. everybody hits it ----------
play(0, R("hookD")-.05, .235, "pipe", 1.0, 1, 0, 1, 1, .6)
thud(R("hookA")+.40, 1.3, 62); bong(R("hookB")+.42, 1.25); crowdlaugh(R("hookB")+.6, 1.6, 1.0, 16)
H = R("hookD"); put(un(riser(Z("hookD")-H)), H, .14, .4); [(put(ting(hz(m), 1.5), H+a, .16, .8), put(lyre(hz(m), 1.6, .6), H+a, .22, .6)) for a, m in zip((.35, .50, .63, .74, .84, 1.0, 1.18), (74, 77, 79, 81, 84, 86, 89))]; put(choir((50, 57, 62, 65), 1.0, .5, .3), H+1.2, .34, .8); put(rumble(1.2, ((0, 0), (.9, 1), (1.2, 0))), H+1.0, .5, .3)
play(R("j1"), R("s1")-.15, .27, "pipe", .8, 1, 0, 1, 1, .4)
H = R("j1"); put(un(band(noise(T(.5)), 400, 1500))*np.sin(np.pi*T(.5)/.5), H+.05, .10, .3); thud(Wd("j1", 1, .16), 1.1, 64)
H = Wd("j2", 2, .12); thud(H, 1.3, 60); put(scrape(.5, .5, 1, 60, 900), H+.05, .35, .3); moo(R("cowface")+.25, .42)
H = R("j3"); run(H+.05, Z("j3")-H-.1, .30, 11); slide(H+.1, .9, 420, 900, .06)
H = Wd("j4", 3, .10); bong(H, 1.7, 196); slide(H+.1, .95, 1100, 300, .11); put(splash(.9), H+1.16, .65, .4); put(pour(.9, .8, .05, 300, 4000), H+1.2, .25, .3)
K = (Wd("j5", 3, .05), Wd("j5", 5, .05), Wd("j5", 8, -.12), Wd("j5", 8, .10)); [knock(k, .9, m) for k, m in zip(K, (62, 62, 65, 65))]; crowdlaugh(R("j5")+.2, 1.6, .55, 9)
# ---------- 2. ten years ago ----------
H = R("s1"); thunder(H+.1, .8); put(pour(R("s3")-H, .6, .2, 500, 5000), H, .12, .3); dark(H, R("s1b")+.1, .9); H = R("s1b"); put(air(1.6, 150, 1000, .8), H-.3, .6, .4); put(rumble(1.9, ((0, 0), (.9, 1), (1.9, .3))), H-.3, .8, .3); [put(splash(1.1), H+.1+.25*i, .45, .4) for i in range(3)]; beastroar(H+.9, 1.3, .9, 44); war_(H, S("s2", .1), .7)
H = Wd("s2", 3, .10); put(air(.6, 180, 1600, 2.2), H-.55, .8, .3); fx[int((H-.10)*SR):int(H*SR)] *= .1; boom2(H, 1.6); thunder(H+.02, 1.0); put(clang(1.9, 110), H, .40, .7); explode(H+.02, .7); put(choir((57, 62, 65), 1.1, .03, .5), H+.05, .35, .8)
H = R("s2b"); put(air(1.5, 900, 100, .5), H, .45, .4); put(splash(1.3), H+.3, .45, .5); beastroar(H+.25, .9, .28, 40)
play(R("s3"), R("s6")-.1, .56, "box", 1.15, 0); put(strings((50, 57, 62), R("s6")-R("s3"), 1.2, .8), R("s3"), .13, .7)
knock(Wd("s4", 3, .06), 1.2, 62); knock(Wd("s4", 4, .10), 1.3, 69); put(choir((62, 69), 1., .1, .5), Wd("s4", 4, .13), .20, .9); put(ting(hz(86), 1.8), E("s5", -.35), .13, .8); put(big(1), E("s5", -.35), .5, .5)
play(R("s6"), R("g1")-.1, .40, "lyre", 1.0, 1); crowdlaugh(R("s6")+.2, 1.3, .35, 6); H = E("s6", -.3); put(rumble(1.2, ((0, 0), (1.2, 1))), H, .5, .3)
coin = lambda at, v=1: (put(ting(hz(91), .5), at+.03, .06*v, .4), put(ting(hz(98), .7), at+.10, .07*v, .5))
[coin(x) for x in (R("hookA")+.40, R("hookB")+.42, Wd("j1", 1, .16), Wd("j2", 2, .12), Wd("j4", 3, .10), *K, Wd("s2", 3, .25))]
A, B = R("s6")+.5, Wd("s6", 6, .3); _u = np.linspace(0, 1, 46)**(1/1.6); [put(tek(), A+(B-A)*u, .07+.05*u, .2) for u in _u]; coin(B, 1.5)
[coin(x, 1.3) for x in (Wd("k1", 1, .20), Wd("k2", 2, .74), Wd("k3", 4, .16), Wd("k3", 6, .14), Wd("k3", 8, .16), Wd("e3", 5, .10))]; [coin(R("e4")+(R("e5")-R("e4"))*i/9, .6) for i in range(1, 9)]
# ---------- 3. it comes back ----------
H = R("g1"); boom2(H+.15, 1.1); [put(splash(1.3), H+.15+.14*i, .6, .4) for i in range(4)]; put(air(1.7, 150, 1300, .9), H, .8, .4); put(rumble(2.0, ((0, .4), (1., 1), (2., .5))), H, .8, .3); dark(H+.2, R("g2"), 1.3, (50, 53, 56)); beastroar(H+1.25, 1.0, 1.2, 46); screams(H+.9, 1.0, .16)
G2 = Wd("g2", 4, .28); war_(R("g2"), G2-.05, 1.0, .15); cheer(R("g2"), 1.0, .22); run(R("g2"), 1.3, .26, 16); put(air(.7, 200, 1500, 2.), G2-.5, .8, .3); boom2(G2, 1.4); thud(G2, 1.5, 50); [slide(G2+.05+.07*i, .9, 1000+150*i, 2200+200*i, .05) for i in range(3)]; [put(ting(2637+300*i, .9), G2+1.05+.1*i, .12, .8) for i in range(3)]
H = R("g3"); [heart(H+.15+.42*i, .6) for i in range(4)]; put(strings((49, 50, 56), Z("g3")-H+.4, .6, .1), H, .15, .6); SW = Wd("g3", 2, .58); put(clang(1.1, 420), SW, .34, .6); put(clang(.5, 520), SW+.20, .14, .5)
H = R("foot"); put(air(Z("foot")-H+.5, 160, 900, 1.2), H, .7, .4); put(rumble(Z("foot")-H+.3, ((0, .2), (Z("foot")-H, 1), (Z("foot")-H+.3, .4))), H, .8, .3); put(creak(.8, 22), H+.3, .25, .6)
H = R("g4"); run(H, .5, .34, 18); step(H+.56, .5, 90); put(drum(1, 80), H+.58, .7, .4); put(brass(50, 1.0, .03), H+.6, .26, .5); put(brass(57, 1.0, .03), H+.6, .22, .5); put(rumble(R("stomp")-H, ((0, .4), (R("stomp")-H, .9))), H, .45, .3)
rain_ = lambda a, b, v: put(band(noise(T(b-a)), 1200, 7000), a, v, .1); rain_(R("foot"), R("g7")+.5, .022)
H = Wd("k1", 1, .14); put(air(.55, 160, 1500, 2.2), H-.50, .9, .3); fx[int((H-.10)*SR):int(H*SR)] *= .1; boom2(H, 1.7); thunder(H+.03, .7); put(clang(1.3, 130), H, .34, .6); put(crack(), H+.03, .6, .4); [rock(H+.2+.06*i, .22, rng.uniform(400, 1300)) for i in range(9)]; [put(splash(1.1), H+.05+.05*i, .45, .4) for i in range(2)]
H = R("still"); put(creak(.9, 24), H+.05, .36, .5); put(creak(.7, 30), H+.9, .24, .5); [put(tock(), H+.15+.3*i, .10, .3) for i in range(3)]; put(pizz(50), H+.95, .36, .3); put(pizz(57), H+1.15, .36, .3)
H = Wd("k2", 2, .02); J = H+.66; war_(R("throw")+.2, J-.05, .9, .15); put(pour(1.2, .8, .1, 300, 5000), R("throw")+.1, .30, .4); beastroar(R("throw")+.35, .9, .9, 50); put(whoosh(.5), H-.05, .8, .3); put(air(.6, 200, 2000, 2.2), J-.58, .9, .3); put(creak(.6, 28), H+.05, .3, .4)
fx[int((J-.08)*SR):int(J*SR)] *= .1; boom2(J, 1.7); explode(J+.01, .9); [put(crack(), J+.05*i+.02, .7, .4) for i in range(5)]; put(clang(1.2, 160), J, .32, .6); [rock(J+.3+rng.uniform(0, .8), .26, rng.uniform(300, 1100)) for _ in range(12)]; [put(tock(), J+.4+.11*i, .25, .4) for i in range(6)]; [put(splash(1.0), J+.55+.2*i, .4, .4) for i in range(2)]
H = R("fishy"); put(un(band(noise(T(.12)), 300, 2500))*np.exp(-T(.12)*30), H+.34, .6, .2); pop(H+.35, .22, 700, 260); [put(un(band(noise(T(.05)), 500, 3000))*np.exp(-T(.05)*60), H+.55+.09*i, .25, .2) for i in range(5)]; put(pizz(49), H+.62, .34, .3); put(pizz(50), H+.80, .34, .3)
Q = (Wd("k3", 4, .10), Wd("k3", 6, .08), Wd("k3", 8, .10)); war_(R("hit1")-.2, Q[2]-.05, 1.1, .13)
for i, q in enumerate(Q): put(air(.4, 200, 1900, 2.2), q-.36, .8, .3); fx[int((q-.07)*SR):int(q*SR)] *= .2; boom2(q, 1.35+.25*i); thud(q, 1.5, 50+3*i); put(clang(.9+.4*i, 170-25*i), q, .34, .6); put(crack(), q+.04, .5+.15*i, .4); [rock(q+.1+.06*j, .2, rng.uniform(300, 1100)) for j in range(5)]
beastroar(R("hit3")-.1, .7, .8, 54); explode(Q[2]+.02, .9); thunder(Q[2]+.03, 1.0); [put(splash(1.2), Q[2]+.05+.06*i, .5, .4) for i in range(2)]; screams(Q[2]+.2, .9, .12)
H = R("crack"); put(low(big(1.2, 44), 260), H+.05, .7, .6); [heart(H+.1+.62*i, .7) for i in range(3)]; put(strings((62, 63, 69), R("g5")-H, .5, .1), H, .13, .7); [(put(crack(), q, .55, .5), put(ting(hz(m), .8), q, .09, .7)) for q, m in zip((Wd("k4", 1), Wd("k4", 4), Wd("k4", 5, .15)), (86, 85, 81))]
H = R("g5"); dark(H, R("g6"), 1.1, (50, 53, 56)); put(rumble(R("g7")-H, ((0, .4), (R("g7")-H, 1))), H, .6, .3); [heart(H+.2+.5*i, .6) for i in range(5)]
H = R("g6"); beastroar(H+.1, 1.0, .5, 44); play(H+.15, R("g7")-.05, .36, "lyre", 1.2, 1); put(strings((50, 57, 62, 66), R("g7")-H, .3, .2), H, .16, .7); sparkle(H+.6, .05)
H = R("g7"); fx[int((H-.10)*SR):int(H*SR)] *= .3; knock(Wd("g7", 0, .06), 1.9, 62); H = Wd("g7", 1, .06); knock(H, 2.1, 69); put(choir((50, 57, 62, 69), R("p1")+.5-H, .25, .05), H+.1, .50, .9); put(un(riser(R("p1")+.44-H)), H, .26, .4); put(ting(hz(86), 2.2), H+.05, .16, .9)
# ---------- 4. everything comes out ----------
P = R("p1"); FT = (.46, .92, 1.38, 1.80, 2.20); [(put(whoosh(.35), P+f, .6, .3), thud(P+f+.34, 1.45+.12*i, 62+(0, 3, 5, 7, 12)[i]), boom2(P+f+.34, .7), put(big(.6, 90), P+f+.34, .5, .3)) for i, f in enumerate(FT)]; [put(tek(), P+f+.02*j, .10, .1) for f in FT for j in range(14)]; war_(P+.1, P+2.5, 1.1, .12); beastroar(P+.05, .6, .9, 48); H = P+2.55; play(H, R("p2")-.05, .20, "brass", 1.0, 1, 0, 1, 1, .9); [put(ting(hz(86+(0, 4, 7)[i % 3]), .5), H+.16*i, .07, .5) for i in range(7)]; put(growl(.8, 70, (420, 900)), H+.1, .22, .5)
H = E("p2", .45); [step(R("p2")+.05+.115*i, .55, 75) for i in range(int((H-.45-R("p2"))/.115))]; war_(R("p2"), H-.1, .9, .13); moo(R("p2")+.15, .55, .9, 88); boom2(H, 1.5); thud(H, 1.7, 57); beastroar(H+.1, .8, .8, 62); put(splash(1.3), H+.5, .7, .4); boom2(H+.5, .9)
H = E("q1", .24); A = R("q1"); put(brass(45, H-A-.15, .04), A+.1, .34, .6); put(brass(52, H-A-.15, .04), A+.1, .28, .6); put(whoosh(.5), A, .6, .3); put(air(H-A, 200, 1700, 1.8), A, .9, .4); war_(A+.2, H-.05, 1.0, .12); put(choir((57, 62, 66, 69), H-A, .2, .04), A, .36, .7); fx[int((H-.10)*SR):int(H*SR)] *= .1; boom2(H, 1.8); thud(H, 1.9, 59); explode(H+.02, .9); [put(crack(), H+.04*i, .6, .4) for i in range(3)]; beastroar(H+.12, 1.0, .9, 70); [put(splash(1.4), H+.2+.08*i, .7, .4) for i in range(3)]
H = E("p3", .42); put(choir((50, 57, 62, 66), H-.45-R("p3"), .3, .05), R("p3"), .50, .8); put(rumble(H-R("p3"), ((0, 0), (H-R("p3"), 1))), R("p3"), .5, .3); put(air(.5, 200, 2200, 2.2), H-.45, .9, .3); fx[int((H-.14)*SR):int(H*SR)] *= .05; bong(H, 2.6, 131); bong(H+.01, 1.2, 262); boom2(H, 1.5); slide(H+.15, .8, 700, 1500, .07)
H = R("granok")+.30; put(big(.8, 70), H, .9, .4); put(tock(), H, .7, .5); put(tock(), H+.35, .35, .5); put(tock(), H+.60, .2, .5); play(H+.15, R("p4")-.02, .26, "pizz", 1.1, 1, 0, 1, 1, .3)
H = R("p4"); put(low(big(1.2, 44), 260), H+.05, .9, .6); [heart(H+.2+.55*i, .75) for i in range(4)]; put(choir((50, 57, 62), R("p5")-H+.1, 1.2, .1), H, .36, .9); A = Wd("p4", 3, -.1); [put(lyre(hz(m), 2.2, .5), A+.16*i, .30, .9) for i, m in enumerate((69, 74, 78, 81))]; sparkle(A+.1, .07); put(rumble(R("p5")-H, ((0, .1), (R("p5")-H, 1))), H, .6, .3)
H = R("p5"); Q = E("p5", .28); play(H, Q-.3, .46, "choir", 1.2, 0); play(H, Q-.3, .46, "str", 1.1, 0, 0, 1, 1, .8); put(rumble(Q-H, ((0, .5), (Q-H, 1))), H, .6, .3); put(un(riser(Q-H-.3)), H+.2, .26, .4); put(growl(.7, 70, (420, 900)), R("p5b")+.2, .30, .5); put(air(.35, 200, 3000, 2.), Q-.4, 1.0, .3)
fx[int((Q-.16)*SR):int(Q*SR)] *= .03; boom2(Q, 1.9); thunder(Q+.02, 1.5); put(clang(2.2, 98), Q, .45, .8); explode(Q+.03, 1.3); put(pour(2.6, 1, .05, 200, 6500), Q+.15, .5, .5); beastroar(Q+.25, 1.3, .7, 84); put(air(2.0, 2600, 120, .3), Q+.2, .8, .5)
chord(R("away")+.15, 1.0, (50, 57, 62, 66), 1.4); chord(R("away")+1.15, 1.0, (43, 55, 59, 62), 1.2); put(ting(3136, 1.8), R("away")+2.25, .22, .9); put(ting(2093, 1.8), R("away")+2.25, .14, .9); [put(lyre(hz(m), 2.4, .5), R("away")+2.35+.14*i, .24, .9) for i, m in enumerate((81, 78, 74, 69))]
# ---------- 5. just wood ----------
play(R("e1"), R("e3")-.1, .56, "lyre", 1.0, 1); H = Wd("e1", 7, .05); put(crack(), H, .5, .5); put(tock(), H+.55, .22, .4); put(strings((50, 57, 62), R("e3")-R("e2"), .8, .5), R("e2"), .12, .7)
play(R("e3"), R("e4")-.05, .50, "box", 1.0, 1); knock(Wd("e3", 5, .06), 1.3, 62); put(ting(hz(86), 1.4), Wd("e3", 5, .18), .13, .7); laugh(S("e3", 1.9), 300, 3, .07)
play(R("e4"), R("e5")+.45, .23, "brass", 1.0, 1, 0, 1, 1, .9); cheer(R("e4"), 2.2, .30); moo(R("e4")+1.1, .22, .8)
H = R("e5")+.55; fx[int((H-.05)*SR):int(H*SR)] *= .2; put(rumble(R("e6")-H+.8, ((0, .6), (R("e6")-H, 1), (R("e6")-H+.8, .6))), H, .9, .3); put(big(1.2, 46), H, 1.0, .6); dark(H, E("e6", -.3), 1.3, (50, 51, 56)); [put(creak(.7, 26+4*i), H+.3+.6*i, .28, .6) for i in range(3)]; [put(splash(.8), H+.3+.5*i, .25, .4) for i in range(4)]
H = E("e6", -.35); put(un(riser(1.0)), H-1.0, .18, .4); fx[int((H-.10)*SR):int(H*SR)] *= .1; boom2(H, 1.6); thunder(H+.05, 1.0); beastroar(H+.15, 2.4, 1.1, 32); dark(H, END, 1.8, (50, 51, 56)); J = H+.75; boom2(J, .9); put(brass(38, 1.4, .03), J, .4, .6); put(brass(50, 1.4, .03), J, .3, .6)
for k, v in (("h1", .85), ("j4", .85), ("s2", .85), ("g1", .75), ("k1", .85), ("k2", .72), ("k3", .68), ("g7", .85), ("p1", .72), ("p2", .85), ("p5", .85), ("e6", .9)): i, j = int(S(k)*SR), int(E(k)*SR); n = int(.08*SR); w = np.ones(len(fx)); w[i:j] = v; w[i-n:i] = np.linspace(1, v, n); w[j:j+n] = np.linspace(v, 1, n); fx *= w; wet *= w   # room for the voice where the fight is loudest
if os.environ.get("SHOW"):                                # how far each line stands above the sounds, in the speech range (dB); loudness of every 2 seconds
    a, b = band(vox, 300, 4000), band(fx + .4*wet, 300, 4000)*(1-DUCK); print({l["id"]: round(float(10*np.log10((a[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()/(b[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()))) for l in LINES})
    print([round(float(10*np.log10((band(fx, 150, 8000)[i*SR*2:(i+1)*SR*2]**2).mean()+1e-9))) for i in range(int(END//2))])
_d = sosfilt(butter(2, 150, fs=SR, output="sos"), fx); fx -= .7*_d   # phones cannot play the deepest part
fx = np.tanh(fx*.9)/.9
# LEVELS
level(-1, END+1, 0)
crickets = 0
