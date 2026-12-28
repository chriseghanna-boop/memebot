"""The First Call. Runs inside sound.py. Our own creepy bed, a sneaky tune for the silly doors, ringtone, clock, goose, heartbeat. MUSIC=0 leaves the tunes out."""
import os
exec((STORY.parent / "egg" / "effects.py").read_text().split("CH = [")[0])
MUSIC = os.environ.get("MUSIC", "1") != "0"; wet[:] *= .25
WS = {}
for w in words: WS.setdefault(LINES[w["line"]]["id"], []).append(w["s"])
Wd = lambda k, n=0, d=0: WS[k][n] + d
# the brother is on the phone: thin and a bit crushed, but every word clear
for k in ("b1", "b2"):
    i, j = int(S(k, -.02) * SR), int(E(k, .1) * SR); seg = vox[i:j].copy(); q = band(band(seg, 330, 3600), 280, 4200); q = np.tanh(q * 3.2); vox[i:j] = q / np.abs(q).max() * np.abs(seg).max() * .95 + band(noise(seg), 1500, 5000) * .004
def ding(f, d=.55):
    x = T(d); return (np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*f*2*x)*np.exp(-x*8) + .25*np.sin(2*np.pi*f*4.02*x)*np.exp(-x*20)) * np.exp(-x*7) * np.minimum(x*500, 1)
def ringer(a, b, v, lo=False, up=0):                    # our own ringtone: a bright little figure, once every 1.1 s
    k = np.ceil(a / 1.1 - 1e-6) * 1.1 if not lo else a
    k = a
    while k < b - .1:
        for n, f in enumerate((988, 1319, 1175, 1568, 1319, 988)):
            if k + n * .115 < b: y = ding(f * 2 ** (up / 12)); put(band(y, 200, 900) if lo else y, k + n * .115, v, .25 if not lo else 1.)
        x = T(.6); put(band(np.sign(np.sin(2*np.pi*155*x)) * (np.sin(2*np.pi*22*x) > -.2), 90, 420) * np.minimum(x*40, 1) * np.minimum((.6-x)*30, 1), k, v * .55, .1); k += 1.1
def tickk(v=1): x = T(.05); return (band(noise(x), 1800, 6000) * np.exp(-x*130) + .4*np.sin(2*np.pi*1450*x)*np.exp(-x*110)) * v
def beat(a, v): 
    for d, g in ((0, 1), (.2, .7)): x = T(.22); put(np.sin(2*np.pi*np.cumsum(42+55*np.exp(-x*30))/SR)*np.exp(-x*15), a+d, v*g)
def drone(a, b, fs, v):
    x = T(b - a); put(sum((np.sin(2*np.pi*f*x + 1.5*np.sin(2*np.pi*.13*x*(i+1))) + .35*np.sin(2*np.pi*f*2.003*x)) for i, f in enumerate(fs)) / len(fs) * np.minimum(x/.5, 1) * np.minimum((b-a-x)/.3, 1), a, v, .4)
def box1(f, d=2.): x = T(d); return (np.sin(2*np.pi*f*x) + .4*np.sin(2*np.pi*f*3.01*x)*np.exp(-x*9)) * np.exp(-x*3) * np.minimum(x*400, 1)
def pizz(f, d=.32): x = T(d); return (np.sin(2*np.pi*f*x) + .5*np.sin(4*np.pi*f*x)*np.exp(-x*10) + .2*np.sin(6*np.pi*f*x)*np.exp(-x*20)) * np.exp(-x*13) * np.minimum(x*500, 1)
def honk():
    x = T(.3); f = np.interp(x, [0, .06, .22, .3], [330, 470, 430, 300]); return np.tanh(3*band(tone(f, [1/(k+1)**.35 for k in range(14)]), 500, 2600)) * np.interp(x, [0, .02, .24, .3], [0, 1, .8, 0])
def hitl(a, v=.5): put(boom(), a, v, .5)
funny, dark2 = Wd("dumb", 0, -.15), S("black", -.12)
if MUSIC:
    drone(0, funny, (73.4, 110, 116.5), .10)
    for i in range(60):                                 # slow music box over the opening
        k = .1 + i * .46
        if k > funny - .5: break
        f = (587, 0, 698, 0, 659, 0, 440, 0, 587, 0, 698, 880, 831, 0, 659, 0)[i % 16]
        if f and not S("but", .8) < k < S("bro", -.1): put(box1(f), k, .05, .8)
    SN = (147, 0, 175, 147, 0, 208, 196, 0, 147, 0, 175, 220, 208, 0, 175, 139); q, i = 60/112/2, 0
    while funny + i*q < dark2 - .15:
        k = funny + i*q
        if SN[i % 16]: put(pizz(SN[i % 16]), k, .17, .15); put(pizz(SN[i % 16]*2), k, .06, .2)
        if i % 4 == 0: put(kickd(), k, .22)
        if i % 4 == 2: put(clap(), k, .05, .2)
        put(hat(), k, .025); i += 1
    drone(dark2, S("mid", -.2), (65.4, 98, 103.8), .11)
    for i, f in enumerate((523, 622, 587, 392, 523, 415)): put(box1(f), dark2 + .3 + i * 1.05, .05, .9)
    drone(S("mid", -.2), S("none", .6), (61.7, 65.4, 123.5), .10); drone(S("pick", -.1), S("look", -.1), (55, 58.3, 110, 116.5), .10); drone(S("look", -.1), E("end", .1), (49, 51.9, 98, 103.8), .16)
# pictures and their sounds
ringer(.0, Wd("hook", 3, -.05), .10); ringer(Wd("hook", 8, -.05), S("ten", -.1), .10)
for i in range(8): put(tickk(), S("ten", -.05) + i * .18, .16, .1)
hitl(Wd("but", 6, -.05), .5); x = T(.5); put(band(noise(x), 300, 2500) * np.exp(-x*8), Wd("but", 6, -.05), .05, .5)
hitl(Wd("bro", 4, -.1), .4); put(whoosh(.5), Wd("bro", 4, -.4), .12, .4)
put(whoosh(.4), Wd("my", 6, -.25), .14, .3); x = T(.35); put(band(noise(x), 1500, 6000) * np.interp(x, [0, .3, .35], [.2, 1, 0]), Wd("my", 9, .1), .1, .2); hitl(S("full", -.1), .4); [put(ding(f, .4), S("full", -.05 + n*.09), .05, .3) for n, f in enumerate((880, 1175))]
for k in (Wd("dumb", 11, -.05), Wd("pike", 0, -.1), Wd("sock", 4, -.1)): put(whoosh(.28), k - .12, .16, .1); put(kickd(), k, .3, .2)
h = Wd("pike", 8, -.05); put(honk(), h, .16, .2); put(honk(), h + .3, .12, .2); h = Wd("pike", 10, .05); [put(honk(), h + d, .2, .2) for d in (0, .3, .52, .8)]; [put(kickd(), h + n * .105, .2) for n in range(9)]
h = Wd("sock", 7, -.1); put(whoosh(.9), h, .2, .2); [put(kickd() * .5, h + .2 + n * .055, .18 * (1 - n / 24)) for n in range(20)]
hitl(Wd("black", 6, -.08), .55); hitl(Wd("black", 11, -.1), .3); [put(kickd() * .6, Wd("black", 15, -.05) + n * .42, .2, .3) for n in range(3)]
a = S("mid", -.2)
while a < S("none", .5): put(tickk(), a, .22, .35); a += .4545
[put(bell(f, 2.4), S("none", -.15), .07, .9) for f in (196, 247, 392)]; hitl(Wd("none", 1, -.1), .5)
[put(cry(.5) * .5, S("cry", d), .045, .6) for d in (.1, .75)]; hitl(Wd("cry", 6, -.1), .45); put(clink(.5), Wd("cry", 3), .06, .5)
a = E("cry", .3)
while a < S("ring", -.1): beat(a, .5); a += .62
ringer(E("cry", .55), S("his", -.12), .13, lo=True, up=-3)
[put(kickd() * .6, Wd("ring", 4, .1) + n * .16, .22, .4) for n in range(4)]
ringer(S("his", -.12), S("pick", -.05), .11, up=-3); put(clink(.12), S("pick", .25), .12, .1)
x = T(max(.2, E("b2") - S("b1"))); put(band(noise(x), 900, 3200) * .5 * (.7 + .3 * np.sign(np.sin(2*np.pi*3.1*x))), S("b1", -.1), .012)
ringer(Wd("b1", 4, -.05), Wd("b1", 10, -.1), .045); put(whoosh(.5), Wd("b1", 10, .45), .2, .3); hitl(Wd("b1", 10, .1), .4)
a = S("who", -.1)
while a < S("end", -.2): beat(a, .5); a += .56
put(riser(1.6), S("end", -1.65), .05, .6); hitl(S("end", -.15), .8); ringer(S("look", .1), S("end", -.2), .05, lo=True); ringer(S("end", -.2), Wd("end", 5, -.1), .06); ringer(Wd("end", 5, -.1), END - .3, .11)
h = E("end", .12); put(hit(1.3), h, .35, .6); put(boom(), h, .8, .5)
# LEVELS
level(-1, END+1, .35 if MUSIC else 0)
