"""The Sword With No Blade. Runs inside sound.py. A silly town dance, Old Bram's tune (soft by the fire, huge when the sky opens), fight drums, and all the hits. Every sound is made here. MUSIC=0 leaves the tunes out."""
exec((STORY.parent / "watch" / "effects.py").read_text().split("KN = [")[0])
exec("def knock(at" + (STORY.parent / "watch" / "effects.py").read_text().split("def knock(at")[1].split("# ---------- music ----------")[0])
# when things happen (the same sums as in shots.js)
F0, F1 = E("stood", .05), S("b3", -.12); X = lambda q, d=0: F0 + q*(F1-F0)/15.1 + d
S0, Q0, Q9 = E("b3", .28), E("sharp", .12), S("won", -.1); Q1 = S0+3.15; Y = lambda q, d=0: Q0 + q*(Q9-Q0)/8 + d
BLOCK, OPEN, SHOVE, SWEEP, SMASH, FIST = X(.95, .62), X(3., .42), X(4., .22), X(5., .80), X(9.75, .26), X(11., .62)
SNAP, LAKE, CUT, SKY = Wd("charge", 5, -.02), Wd("lake", 5, -.1), Q0+.75, Y(3.1, .70)
D3, F3, A3 = 146.8, 174.6, 220.
DUCK = .60; vox[:] = 0                                      # voices: every line equally loud, music further down while someone talks
for l, v in zip(LINES, V):
    q = np.sqrt((v[np.abs(v) > .03]**2).mean()); put(np.tanh(v*.30/q), S(l["id"]), .66, 0, vox)
un = lambda x: x/(np.abs(x).max()+1e-9)
# ---------- instruments ----------
def brass(m, d, a=.05):                                   # a horn player
    x = T(d); f = hz(m); o = 0
    for q in (-.003, 0, .004): b = tone(f*(1+q)*(1+.004*np.sin(2*np.pi*5*x)*np.minimum(x*2, 1)), [1/(k+1)**.9 for k in range(12)]); o = o + b
    lo = sosfilt(butter(2, min(f*3.2, 9000), fs=SR, output="sos"), o); return un(.55*o*np.exp(-x*2.5) + lo)*env(x, d, a, min(.25, d*.4))
def strings(ms, d, a=.25, r=.4):                          # a small string section
    x = T(d); o = 0
    for i, m in enumerate(ms):
        for q in (-.005, .002, .006): o = o + tone(hz(m)*(1+q)*(1+.004*np.sin(2*np.pi*(5+.2*i)*x+i)), [1/(k+1) for k in range(16)])
    return un(sosfilt(butter(1, 3200, fs=SR, output="sos"), o))*env(x, d, a, r)
def pizz(m, d=.5): x = T(d); return un(lyre(hz(m), max(d, .8), .9)[:len(x)])*np.exp(-x*7)
def pipe(m, d):                                           # a tin whistle
    x = T(d); f = hz(m)*(1+.006*np.sin(2*np.pi*5.5*x)*np.minimum(x*4, 1)); return un(tone(f, [1, .28, .1])+.05*band(noise(x), 2000, 6000))*env(x, d, .02, min(.08, d*.4))
def big(v=1, f=52):                                       # a war drum
    x = T(1.1); return (np.tanh(2*np.sin(2*np.pi*np.cumsum(f+70*np.exp(-x*32))/SR)*np.exp(-x*5.5)) + band(noise(x), 200, 2400)*np.exp(-x*38)*.6)*v
def ting(f=2093, d=2.4): x = T(d); return un(sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*k)*g for r, k, g in ((1, 2, 1), (2.70, 3.4, .55), (4.25, 5.5, .35), (1.5, 2.8, .3), (6.8, 9, .2))))
def shing(d=.9): x = T(d); s = noise(x); return un(sum(band(s, f, f*1.5)*np.exp(-((x-d*q)/(d*.22))**2) for f, q in ((2200, .15), (3600, .35), (6000, .6), (9500, .8))) + .5*sum(np.sin(2*np.pi*f*x)*np.exp(-x*5) for f in (3140, 4720, 6980)))
def clang(d=1.6, f=420): x = T(d); return un(sum(np.sin(2*np.pi*f*r*x+r)*np.exp(-x*k) for r, k in ((1, 4), (2.32, 5), (3.71, 6.5), (5.2, 8), (7.9, 11), (10.4, 15))) + 1.2*band(noise(x), 1500, 9000)*np.exp(-x*45))
def rumble(d, pts, lo=26, hi=140): x = T(d); return un(band(noise(x), lo, hi))*np.interp(x, [p[0] for p in pts], [p[1] for p in pts])
def air(d, f0, f1, p=2.):                                 # something huge moving through the air
    x = T(d); s = noise(x); fs_ = np.geomspace(f0, f1, 5); o = sum(band(s, f, f*1.8)*np.exp(-((x/d-(i+.5)/5)/.22)**2) for i, f in enumerate(fs_)); return un(o)*(x/d)**p*np.minimum((d-x)/.03, 1)
def crash(at, v, wood=1, stone=0):
    x = T(1.6); put(np.tanh(2.2*np.sin(2*np.pi*np.cumsum(38+80*np.exp(-x*18))/SR)*np.exp(-x*3.6)), at, .85*v, .3); put(un(band(noise(x), 90, 1600))*np.exp(-x*6), at, .75*v, .4)
    for i in range(int(12*wood+10*stone)): q = rng.uniform(.03, .12); y = T(q+.05); f = rng.uniform(180, 900) if i < 12*wood else rng.uniform(70, 260); put(un(band(noise(y), f, f*2.6))*np.exp(-y/q*5), at+rng.exponential(.28), v*rng.uniform(.10, .38), .3)
def boom2(at, v):                                         # the biggest hits: crack, then the floor drops
    x = T(3.2); put(np.tanh(2.6*np.sin(2*np.pi*np.cumsum(28+74*np.exp(-x*8))/SR)*np.exp(-x*1.5)), at, 1.0*v, .2); y = noise(x); put(un(band(y, 50, 900))*np.exp(-x*2.4), at, .85*v, .5); put(un(band(y, 1200, 9000))*np.exp(-x*6), at, .5*v, .4)
def thunder(at, v): x = T(2.6); put(un(band(noise(x), 1200, 8000))*np.exp(-x*24), at, .45*v, .5); put(un(band(noise(x), 35, 420))*np.exp(-x*1.5)*(.6+.4*np.sin(2*np.pi*3.1*x+at)), at+.03, .8*v, .5)
def growl(d, f0, v1=(420, 900)):                          # a stone giant's voice
    x = T(d); f = f0*(1+.05*np.sin(2*np.pi*5*x))*np.linspace(1.12, .82, len(x)); s = tone(f, [1/(k+1)**.6 for k in range(30)])*(1+.45*np.sin(2*np.pi*27*x)); return un(np.tanh(2.4*un(sum(band(s, q*.8, q*1.25) for q in v1)+.2*band(noise(x), 120, 900)*np.abs(s)/6)))*env(x, d, .04, d*.35)
def ha(at, n, f, v, q=.21): [put(growl(.17, f*(1-.03*i), (650, 1100)), at+q*i, v*(1-.06*i), .5) for i in range(n)]
def snore(at, d, v): x = T(d); put(un(band(np.sign(np.sin(2*np.pi*np.cumsum(70+8*np.sin(2*np.pi*22*x))/SR))*.6+noise(x)*.5, 180, 900))*np.sin(np.pi*x/d)**2, at, v, .2)
def laugh(at, f, n, v):                                   # someone in the crowd laughing
    for i in range(n): d = .11; x = T(d); b = tone(f*(1.15-.05*i)*(1-.15*x/d), [1/(k+1)**.6 for k in range(14)]); put(un(band(b, 700, 1300)+.6*band(b, 1700, 2600)+.12*band(noise(x), 1000, 4000))*np.sin(np.pi*x/d), at+.155*i, v*(1-.07*i), .3)
def cheer(a, d, v):
    x = T(d); o = 0
    for i in range(26): f = rng.uniform(170, 480); w = 1+.12*np.sin(2*np.pi*rng.uniform(.6, 1.8)*x+i); b = tone(f*w, [1/(k+1)**.7 for k in range(9)]); o = o + band(b, 600, 1200)*(.6+.4*np.sin(2*np.pi*rng.uniform(1, 3)*x+i)); 
    put(un(o + 1.2*band(noise(x), 700, 2600)*o.std())*env(x, d, .12, d*.45), a, v, .5); [put(tek(), a+rng.uniform(.05, d*.85), v*rng.uniform(.15, .5), .4) for _ in range(int(d*34))]
def step(at, v=.12, f=170): x = T(.12); put(np.sin(2*np.pi*np.cumsum(f*np.exp(-x*12)+40)/SR)*np.exp(-x*40)+.5*band(noise(x), 400, 3000)*np.exp(-x*60), at, v, .2)
# ---------- tunes ----------
JIG = (74, 0, 78, 81, 0, 78, 79, 0, 76, 73, 0, 69, 74, 0, 78, 81, 0, 83, 81, 79, 78, 76, 0, 0, 78, 0, 81, 86, 0, 83, 81, 0, 78, 74, 0, 78, 79, 78, 76, 73, 0, 76, 74, 0, 74, 74, 0, 0); JB = (50, 57, 45, 52, 50, 55, 45, 45, 50, 55, 50, 57, 43, 45, 50, 50)
def jig(a, b, v, q=.128, wh=1):                           # the town dance: 6/8, whistle, lute and drum
    i = 0
    while a+i*q < b-.06:
        k = a+i*q; m = JIG[i % 48]
        if m: put(lyre(hz(m-12), 1.2, .4), k, .19*v, .3); wh and put(pipe(m, q*1.7), k, .085*v, .35)
        if i % 3 == 0: n = JB[(i//3) % 16]; put(lyre(hz(n-12), 1.4, 1.), k, .26*v, .2); [put(lyre(hz(n+r), .7, .7), k+q*1.0+.01*j, .07*v, .3) for j, r in enumerate((0, 4 if n in (50, 55, 45, 43) else 3, 7))]; put(drum(.9, 84), k, .32*v, .2)
        if i % 3 == 2: put(tek(), k, .09*v, .2)
        if i % 6 == 4: put(drum(.5, 120), k, .18*v, .2)
        i += 1
THEME = (62, 66, 69, 0, 71, 69, 66, 0, 64, 66, 67, 66, 64, 0, 57, 0, 62, 66, 69, 0, 74, 73, 69, 0, 71, 69, 64, 66, 62, 0, 0, 0); CH_ = ((38, 45, 54), (43, 50, 59), (40, 47, 55), (45, 52, 61), (38, 45, 54), (47, 54, 62), (43, 50, 59), (38, 45, 54))
MIN = {66: 65, 71: 70, 73: 72, 64: 64, 78: 77, 54: 53, 59: 58, 61: 61, 47: 46, 40: 43}
def theme(a, n, q, v, how="lute", minor=False, first=0, up=0, chords=True):   # Old Bram's tune
    for i in range(first, first+n):
        k = a+(i-first)*q; m = THEME[i % 32]; m = MIN.get(m, m) if minor else m; c = [MIN.get(z, z) if minor else z for z in CH_[(i//4) % 8]]
        ln = next((j for j in range(1, 5) if i+j >= first+n or THEME[(i+j) % 32]), 4)*q
        if m and how == "lute": put(lyre(hz(m+up), 2.6, .7), k, .20*v, .5)
        if m and how == "brass": put(brass(m+up, ln+.12), k, .20*v, .5); put(brass(m+up-12, ln+.12), k, .16*v, .5)
        if m and how == "box": x = T(1.8); f = hz(m+up); put(sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*z)*g for r, z, g in ((1, 3, 1), (2.01, 5, .4), (5.4, 12, .2))), k, .06*v, .6)
        if m and how == "choir": put(choir((m+up, m+up-12), ln+.25, .08, .2), k, .30*v, .7)
        if chords and i % 4 == 0:
            if how in ("lute", "box"): [put(lyre(hz(z), 2.6, 1.), k+.035*j, (.20 if j == 0 else .10)*v, .4) for j, z in enumerate(c)]
            else: put(strings([z+12 for z in c]+[c[0]], 4*q+.2, .06, .25), k, .16*v, .5); put(choir([z+12 for z in c], 4*q+.2, .1, .25), k, .10*v, .6)
def war(a, b, v, q=.17, roots=(38, 38, 41, 36), grow=0.):  # fight music: racing strings, war drums, low horns
    PT = (0, 0, 7, 0, 12, 0, 7, 3); i = 0
    while a+i*q < b-.05:
        k = a+i*q; g = v*(1+grow*(k-a)/(b-a)); r = roots[(i//16) % len(roots)]; m = r+12+PT[i % 8]; x = T(q*1.1); s = un(sosfilt(butter(1, 2600, fs=SR, output="sos"), tone(hz(m)*np.ones(len(x)), [1/(z+1) for z in range(16)])))*np.exp(-x*9)
        put(s, k, .17*g, .3); i % 2 == 0 and put(s, k, .06*g, .3)
        if i % 8 in (0, 3, 6): put(big(1 if i % 8 == 0 else .7), k, .42*g, .3)
        if i % 4 == 2: put(tek(), k, .12*g, .3)
        if i % 16 == 14: put(big(.6, 80), k, .3*g, .3)
        if i % 16 == 0: d = min(16*q, b-k); put(brass(r+12, d+.05, .03), k, .14*g, .5); put(brass(r, d+.05, .03), k, .16*g, .5); put(choir((r+24, r+27, r+31), d+.05, .05, .1), k, .15*g, .6)
        i += 1
if MUSIC:
    h = S("handle", -.42); jig(0, h-.05, .66); put(strings((50, 57, 62, 66, 69), 1.4, .5, .2), h-1.45, .10, .5)
    x = T(.5); put(band(noise(x), 400, 3000)*np.sin(2*np.pi*np.cumsum(np.linspace(26, 3, len(x)))/SR)*np.exp(-x*5), h-.03, .30, .2)      # needle scratch
    for i, m in enumerate((58, 57, 56)): put(brass(m, .30 if i < 2 else 1.0, .03)*(1 if i < 2 else 1+.35*np.sin(2*np.pi*6*T(1.0))), E("handle", .10)+.31*i, .10, .4)       # wah wah waaah
    jig(S("baby", -.12), E("baby", .02), .6, wh=0)
    a = S("bram", -.2); q = .44; n = int((S("weird", -.35)-a)/q); theme(a, n, q, .95); put(strings((38, 50, 57), S("weird", -.1)-S("nights", -.3), 1.5, 1.2), S("nights", -.3), .055, .5)
    a = S("weird", -.1); i = 0                             # sneaky plucks
    while a+i*.21 < Wd("weird", 17, -.35): m = (50, 0, 57, 0, 53, 0, 56, 57, 50, 0, 60, 0, 58, 57, 53, 0)[i % 16]; m and put(pizz(m+12), a+i*.21, .22, .4); i % 4 == 0 and put(pizz((38, 45, 43, 45)[(i//4) % 4], .7), a+i*.21, .26, .3); i += 1
    x = T(1.); put(strings((61, 62, 63), .5, .4, .05), Wd("weird", 17, -.5), .10, .5)
    a = S("lake", -.5); drone(a, S("g1", 0), (36.7, 73.4, 77.8), .34); theme(a, 8, .30, .5, "box", True, chords=False); put(choir((50, 56, 62), LAKE-a+.1, 1.0, .05), a, .12, .7)
    put(horn(36.7, 2.0), LAKE, .75, .7); put(horn(55, 1.4), LAKE+.5, .45, .7); put(choir((50, 53, 57, 62, 65), 2.6, .3, .8), LAKE+.05, .26, .7); put(brass(26, 2.6, .05), LAKE, .22, .5)
    war(E("g1", -.05), SNAP-.34, .55, .155, (38, 41), .6); put(choir((50, 57, 62), 1.6, .2, .3), S("charge", -.1), .12, .6)
    put(brass(37, 1.2, .02), SNAP, .30, .6); put(cluster(.7, (74, 75, 80), .5), SNAP+.02, .10, .7)
    a = S("look", -.35); drone(a, S("stood", -.4), (34.6, 36.7, 73.4), .36); put(cluster(1.8, (73, 74, 80), 1.2), Wd("look", 2, -.05), .07, .8); put(horn(34.6, 1.6), Wd("look", 2, -.05), .45, .7)
    a = S("stood", -.45); put(choir((50, 57, 62), 2.4, 1.2, .2), a, .20, .7); theme(S("stood", .0), 8, .24, .75, "brass", True); put(big(1.), Wd("stood", 3, -.1), .6, .4)
    war(X(0, .15), BLOCK-.30, .75, .155, (38,), .5); war(BLOCK+.62, X(3.0), .62, .155, (38, 41), .2)
    put(choir((50, 57, 62, 65), X(4.)-X(3.)+.1, .3, .05), X(3.), .20, .7); put(brass(50, .9, .3), X(3.), .16, .6)
    war(SHOVE+.05, X(8.6), 1.0, .150, (38, 41, 36, 43), .45); theme(X(6.35), 14, (X(8.6)-X(6.35))/14, 1.0, "brass", True, first=0, up=12, chords=False)
    put(choir((62, 65, 69, 74), X(9.75)-X(8.6)+.2, .5, .05), X(8.6), .26, .8); put(strings((62, 69, 74, 77), X(9.75)-X(8.6)+.2, .4, .05), X(8.6), .13, .6)
    put(choir((50, 57, 62, 66, 69, 74), 1.4, .02, .5), SMASH+.10, .40, .7); [put(brass(m, 1.3, .02), SMASH+.10, .20, .6) for m in (38, 50, 57, 66)]
    put(cluster(.55, (68, 69, 75), .1), FIST-.5, .14, .6)
    a = X(13.4, .8); theme(a, int((S0-a)/.52), .52, .55, "box", True); put(strings((38, 45, 53), S0-a, 1.4, .3), a, .06, .6)
    put(strings((50, 57, 62, 69, 74), Q1-S0-.10, Q1-S0-.4, .03), S0, .22, .6); put(choir((62, 69, 74), Q1-S0-1.0, 1.8, .03), S0+.9, .26, .7); war(S0+1.55, Q1-.12, .5, .155, (38,), 1.)
    put(pizz(50, .8), Q1+2.2, .16, .4) if S("g2") > Q1+2.4 else None
    drone(S("sharp", -.2), Q0+.72, (36.7, 73.4), .22); put(strings((74, 81), Q0+.72-S("sharp", -.1), 2.0, .02), S("sharp", -.1), .05, .7)
    q = (Q9-SKY-.05)/8.0/2; theme(SKY, 16, q, 1.5, "brass", up=12, first=16); theme(SKY, 16, q, 1.1, "choir", up=12, first=16, chords=False); put(ting(1174, 3), SKY, .12, .8); [put(big(1.), SKY+4*q*i, .55, .4) for i in range(4)]; [put(big(.7), SKY+4*q*i+3*q, .4, .4) for i in range(4)]
    jig(Q9, Wd("won", 2, -.05), .9); a = Wd("won", 2, -.05); jig(a, S("empty", -.45), .45, .135, 0)
    a = S("empty", .3); theme(a, int((Wd("scab", 10, -.2)-a)/.56), .56, .62, chords=False)
    k = Wd("scab", 10, -.05); put(ting(880, 3), k, .09, .8); put(pad((D3, F3*1.0595, A3, D3*2), 4.4, .8), k, .22, .6); put(choir((50, 57, 62, 66), 4.0, .8, 1.4), k+.1, .14, .8)
    a = S("now", -1.7); q = .47; n = int((S("last", -.35)-a)/q); theme(a, n, q, 1.0); put(strings((38, 50, 57, 62), S("last")-a, 2, 1.), a, .055, .6)
    [put(lyre(hz(m), 2.6, .8), E("last", .12)+.05*i, .17, .6) for i, m in enumerate((38, 50, 57, 62, 66, 74))]
group(.60)
# ---------- sounds ----------
z_ = S("bram", -.25); sea(0, z_, .035); [put(gull(1900+300*i), q, .03, .5) for i, q in enumerate((.9, 5.2, 12.6))]
crackle(z_, S("weird", -.1), .55); crackle(S("lake", -.45), LAKE, .6); crackle(S("look", -.35), X(1.), .4); crackle(S("empty", -.3), END, .75)
for a, b in ((S("nights", -.1), S("weird", -.1)), (S("lake", -.4), LAKE)): x = T(b-a); put(band(noise(x), 4200, 5200)*(.5+.5*np.sign(np.sin(2*np.pi*17*x)))*(np.sin(2*np.pi*.8*x) > -.2)*env(x, b-a, .2, .1), a, .05)
for i in range(7): put(shing(.35), .10+.40*i, .07, .4)                       # swords going up over the street
put(shing(.7), .02, .16, .4); put(whoosh(.5), S("big", -.1), .2, .3)
k = Wd("big", 3, .0); put(whoosh(.5), k-.35, .35, .3); crash(k+.12, .38); put(clang(1.2, 300), k+.12, .14, .4); put(whoosh(.35), Wd("big", 9, -.1), .2, .3); put(clang(.9, 520), Wd("big", 15, -.05), .10, .4)
for i in range(int((E("king")-S("king", -.1))/.36)): crash(S("king", -.05)+.36*i, .09, 0, .3); put(clink(.3), S("king", .02)+.36*i, .04, .3)
put(creak(1.0, 46), S("ten", .4), .12, .4); [put(ting(1318*2**(i/6), 1.4), Wd("ten", 5, .02)+.07*i, .05, .7) for i in range(6)]
put(tock(), S("handle", -.02), .30, .3); put(clink(.7), Wd("handle", 2, -.05), .10, .4)
for i in range(9): laugh(E("handle", .15)+rng.uniform(0, .25), rng.uniform(170, 420), 5, .07)
for i in range(4): laugh(E("baby", -.1)+rng.uniform(0, .15), rng.uniform(200, 420), 4, .055)
put(ting(2637, 1.2), Wd("baby", 5, .02), .07, .5); put(giggle(.7, 620), E("baby", -.2), .16, .3)
snore(Wd("bram", 8, .1), .8, .10); snore(Wd("bram", 13), .8, .10)
for i in range(3): x = T(.22); put(band(noise(x), 900, 5000)*np.sin(np.pi*x/.22), S("b1", -.05)+.42*i, .05, .2)   # wrapping cloth
# strange things
for i in range(7): put(tock(), Wd("bram", 12, -.05)+.27*i, .16, .4); put(ting(1568, .5), Wd("bram", 12, -.05)+.27*i, .02, .4)      # days and nights go by
for i in range(5): put(tock(), Wd("now", 11, -.05)+.27*i, .16, .4)
a, b = S("weird", -.1), Wd("weird", 5, -.08)
for i in range(11): k = a+(b-a)*(i*.40-.15)/4.5; put(shing(.16), k, .07, .3); put(tock(), k+.55, .20, .3); put(tek(), k+.62, .10, .3)   # the fence falls down behind him
[step(a+.35*i, .10, 190) for i in range(int((b-a)/.35))]
x = T(.4); [put(shing(.18), Wd("weird", 9, -.04)+.035*i, .10, .2) for i in range(5)]; put(un(band(noise(x), 300, 1800))*np.exp(-x*12), Wd("weird", 9, .02), .16, .2)
a, b = Wd("weird", 10, -.08), Wd("weird", 15, -.08); x = T(b-a); put(un(band(noise(x), 800, 9000))*env(x, b-a, .08, .08), a, .17); put(un(band(noise(x), 200, 700))*env(x, b-a, .08, .08), a, .07)
k = Wd("weird", 17, -.05); x = T(.55); put(un(band(noise(x), 500, 2500))*(x/.55)**2*.5, k-.6, .16, .2); x = T(.35); put(un(band(noise(x), 700, 7000))*np.exp(-x*12)+.6*un(band(tone(np.linspace(620, 380, len(x)), [1/(z+1)**.5 for z in range(10)]), 600, 2400))*np.exp(-x*9), k-.02, .42, .3); put(ting(3136, .8), k+.05, .07, .5)
put(creak(1.1, 50), k+.5, .28, .4); put(air(.7, 120, 500), k+.95, .25, .3); crash(k+.55+1.02, .70)
# the lake stands up
put(rumble(LAKE-S("lake", -.3)+.3, ((0, 0), (1.2, .5), (LAKE-S("lake", -.3)+.3, 1))), S("lake", -.3), .55, .3); boom2(LAKE+.05, .85); d = S("g1", -.1)-LAKE; put(rumble(d+.2, ((0, 1), (d*.7, .7), (d+.2, 0)), 26, 120), LAKE, .7, .3)
for i in range(4): put(splash(1.6+.3*i), LAKE+.05+.28*i, .40-.05*i, .4)
thunder(LAKE+.62, .7); thunder(E("lake", .45), .32); put(ting(196, 1.6), E("lake", .95), .10, .8)
put(growl(E("g1")-S("g1")+.5, 44), S("g1", -.05), .09, .6); put(rumble(1.8, ((0, 1), (1.2, .7), (1.8, 0))), S("g1", -.05), .22, .3)
i = 0
while S("charge", -.1)+i*.105 < SNAP-.1: step(S("charge", -.1)+i*.105+rng.uniform(-.02, .02), .15, 150); i % 3 == 0 and put(clink(.25), S("charge", -.1)+i*.105, .03, .3); i += 1
put(air(.75, 90, 900), SNAP-.75, .55, .3); boom2(SNAP, .95); put(clang(2.2, 260), SNAP, .42, .6); [put(clink(.7), SNAP+.12+rng.exponential(.35), .14*rng.random(), .5) for _ in range(22)]; crash(SNAP+.5, .35, 0, 1)
[put(clink(.5), E("charge", .30)+.25*i, .06/(i+1), .4) for i in range(3)]; put(tock(), E("charge", .95), .22, .4)
for i in range(3): beat(E("look", -.15)+.62*i, .6)
# Bram gets up
put(creak(1.2, 32), S("stood", -.45), .22, .4); [put(tek(), S("stood", -.1)+.09*i, .10, .3) for i in range(5)]; put(boom(1.6), Wd("stood", 3, -.1), .55, .5); put(cloth := un(band(noise(T(.5)), 200, 2200))*np.sin(np.pi*T(.5)/.5), Wd("stood", 3, -.12), .16, .3)
put(air(.4, 300, 2500), F0+.05, .25, .3); crackle(F0+.2, SMASH, .9); put(un(band(noise(T(.7)), 150, 1500))*np.exp(-T(.7)*5), F0+.12, .28, .3)
# the fight
put(air(.95, 60, 900), BLOCK-.97, .95, .3); boom2(BLOCK, 1.2); put(clang(2.4, 210), BLOCK, .55, .6); crash(BLOCK+.05, .7, 0, 2); x = T(X(4.)-BLOCK); put(un(band(noise(x), 1800, 8000)*(rng.random(len(x)) > .6))*(.5+.5*np.sin(2*np.pi*9*x))*env(x, len(x)/SR, .3, .1), BLOCK+.05, .08, .3); put(rumble(X(4.)-BLOCK, ((0, 1), (.8, .4), (X(4.)-BLOCK, .5))), BLOCK, .4, .2)
put(ting(1568, 1.5), OPEN, .16, .6); beat(OPEN+.05, .8)
boom2(SHOVE, .95); put(clang(1.6, 330), SHOVE, .40, .6); put(air(.8, 1200, 120, .3), SHOVE+.05, .35, .4); put(growl(1.0, 60, (520, 900)), SHOVE+.2, .34, .6)
put(air(.85, 70, 1400), SWEEP-.85, .95, .3); crash(SWEEP, .85, 0, 2); put(clang(1.4, 180), SWEEP, .30, .5); put(whoosh(.5), SWEEP-.42, .4, .3)
a, b, i = X(6.35), X(8.6), 0
while a+i*.15 < b: step(a+i*.15, .42, 210); put(clang(.4, 520+14*i), a+i*.15, .045, .4); i += 1
put(air(b-a, 200, 2600, 1.), a, .34, .3); put(growl(1.2, 58, (520, 900)), a+.3, .20, .6)
put(whoosh(.8), X(8.6, -.05), .5, .5); [beat(X(8.6)+.42*i, .8) for i in range(2)]; thunder(X(8.6, .12), .45); put(air(SMASH-X(8.6)-.02, 150, 5000, 3.), X(8.6), .70, .3)
boom2(SMASH, 1.45); put(clang(2.6, 160), SMASH, .35, .7); crash(SMASH+.05, 1.0, 0, 4); [crash(SMASH+.35+.22*i, .28, 0, 1) for i in range(4)]; put(growl(1.1, 66, (600, 1000)), SMASH+.12, .45, .6)
put(air(.55, 60, 1200), FIST-.56, 1.0, .2); boom2(FIST, 1.15)
a, b = X(11.85), X(13.4); put(air(b-a, 1800, 300, .1), a, .35, .3)
for i in range(7):
    k = a+(b-a)*((13-6.7*i+27)/36)
    if a-.05 < k < b: crash(k, .85, 1.6, .5)
crash(b+.02, 1.25, 2, 2); [put(tock(), b+.7+.17*i*(1+.2*i), .16/(i+1), .4) for i in range(4)]; x = T(2.2); put(np.sin(2*np.pi*3400*x)*np.exp(-x*1.6), b+.05, .035)      # ears ringing
for i in range(8): step(b+.4+.13*i, .10, 170)
[put(rumble(2., ((0, 0), (1, 1), (2., 0)), 40, 200), S("b3", -.1)+i, .06) for i in range(2)]
# the handle
x = T(.8); put(un(band(noise(x), 500, 5000))*np.sin(np.pi*x/.8)**.6, S0+.95, .22, .4); put(shing(1.), S0+.95, .20, .6); put(ting(1760, 2.4), S0+1.0, .10, .8); put(air(.75, 200, 1800), Q1-.8, .5, .3); put(whoosh(.4), Q1-.12, .6, .2)
sea(Q1+.35, S("g2", -.1), .11, wind=1); x = T(.5)                             # ...nothing
for q in (.85, 1.35): put(band(noise(x), 4200, 5200)*(np.sin(2*np.pi*22*x) > 0)*env(x, .5, .05, .05), Q1+q, .16, .3)
ha(E("g2", .02), 3, 62, .22, .17); ha(S("g2", -.05), 5, 52, .10); ha(Q0+.05, 4, 60, .26, .17)
# the cut: one thin note, and then silence
put(shing(.5), CUT-.03, .32, .7); put(ting(2349, 3.2), CUT, .50, .9); put(ting(4698, 2.4), CUT+.01, .07, .9)
k = Y(1.7, .30); put(ting(1174, 1.4), k, .10, .7); x = T(1.4); put(un(band(noise(x), 300, 2600))*np.interp(x, [0, .3, 1.4], [.2, 1, .2])*(.7+.3*np.sin(2*np.pi*46*x)), k+.05, .22, .5); put(creak(1.0, 60), k+.1, .20, .5)
a = Y(3.1, .30); d = Y(6.25)-a; put(rumble(d+.6, ((0, 0), (.4, .45), (1.4, 1), (d*.8, .9), (d+.6, 0)), 24, 150), a, 1.0, .3); put(un(band(noise(T(d)), 200, 1400))*np.interp(T(d), [0, .5, 1.6, d], [0, .3, 1, .2]), a, .28, .5); boom2(a+1.55, .8); [crash(a+1.2+.3*i, .30, 0, 2) for i in range(5)]; put(air(1.4, 200, 5000, 1.5), a-.2, .35, .6)
k = Y(6.25, .30); [put(dripp(150-30*i), k+.12*i, .55, .4) for i in range(2)]; put(rumble(1.4, ((0, .4), (.7, 1), (1.4, .2))), Y(6.25, .85), .6, .3); put(splash(1.0), Y(6.25, 1.0), .12, .4)
# after
cheer(Q9-.35, Wd("won", 2)-Q9+1.0, .24); [put(bell(q, 1.6), Q9+.22*i, .07, .6) for i, q in enumerate((784, 988, 1174, 988, 784))]
i = 0
while Wd("won", 2)+i*.17 < S("empty", -.45): step(Wd("won", 2)+i*.17, .13, 200); i += 1
put(gull(3000), Wd("empty", 6), .03, .5); put(un(band(noise(T(.4)), 300, 2000))*np.exp(-T(.4)*8), S("scab", .4), .10, .2)
k = Wd("scab", 10, -.05); put(shing(.4), k-.42, .14, .5); put(tock(), k, .60, .4); put(clink(1.), k, .20, .6)
k = E("scab", .3)+.75; put(tock(), k+.35, .35, .3); put(crk := un(band(noise(T(.6)), 300, 5000))*np.exp(-T(.6)*7), k+.36, .24, .3)
snore(S("now", -.5), .7, .05); [step(E("now", .15)+.2*i, .07, 190) for i in range(4)]; put(ting(2637, 1.2), S("last", -.55), .035, .6); snore(E("last", .75), .5, .06)
group(.62)
if os.environ.get("SHOW"):                                # how far each line stands above the sounds, in the speech range (dB)
    a, b = band(vox, 300, 4000), band(fx + .4*wet, 300, 4000)*.6; print({l["id"]: round(float(10*np.log10((a[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()/(b[int(S(l["id"])*SR):int(E(l["id"])*SR)]**2).mean()))) for l in LINES})
# LEVELS
level(-1, END+1, 0)
