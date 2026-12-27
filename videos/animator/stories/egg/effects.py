"""The Last Egg: bouncy tune that stops dead for the blob. Runs inside sound.py."""
crickets = 0
B = 60 / 132
def mar(f, d=.45):
    x = T(d); return (np.sin(2*np.pi*f*x) + .35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*22) + .12*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*45)) * np.exp(-x*8) * np.minimum(x*600, 1)
def bass(f, d=.3):
    x = T(d); return np.tanh(2*(np.sin(2*np.pi*f*x) + .4*np.sin(4*np.pi*f*x))) * np.exp(-x*5) * np.minimum(x*300, 1) * np.minimum((d-x)*60, 1)
def brass(f, d):
    x = T(d); a = np.minimum(x*25, 1)*np.minimum((d-x)*12, 1); return sum(np.sin(2*np.pi*f*k*x*(1+q))/k*np.minimum(1, x*(30/k)) for k in range(1, 9) for q in (0, .004)) * a * .5
def kickd():
    x = T(.25); return np.sin(2*np.pi*np.cumsum(48+130*np.exp(-x*38))/SR)*np.exp(-x*13)
def clap():
    x = T(.18); return band(noise(x), 900, 4500)*(np.exp(-x*28)+.6*np.exp(-np.abs(x-.012)*300))
def hat():
    x = T(.05); return band(noise(x), 7000, 14000)*np.exp(-x*85)
def whoosh(d=.4):
    x = T(d); return band(noise(x), 400, 4200)*np.sin(np.pi*x/d)**2
def boom(d=1.6):
    x = T(d); return np.sin(2*np.pi*np.cumsum(36+90*np.exp(-x*14))/SR)*np.exp(-x*3)
def crack():
    x = T(.09); return band(noise(x), 1200, 7000)*np.exp(-x*70)+np.sin(2*np.pi*900*x)*np.exp(-x*120)*.4
def roar(d, f0, lo=180, hi=1500):
    x = T(d); p = x/d; f = f0*np.interp(p, [0, .15, .6, 1], [.7, 1.25, 1, .6])*(1+.05*np.interp(x, np.arange(0, d+.05, .03), rng.normal(size=len(np.arange(0, d+.05, .03)))))
    return np.tanh(2.5*(band(tone(f, [1/(k+1)**.5 for k in range(16)]), lo, hi)*(1+.6*np.sin(2*np.pi*27*x)) + band(noise(x), lo, hi*1.6)*.7))*np.interp(p, [0, .08, .65, 1], [0, 1, .8, 0])
def pop():
    x = T(.14); return np.sin(2*np.pi*np.cumsum(350+900*(x/.14))/SR)*np.exp(-x*18)
def burp(d=.42):
    x = T(d); p = x/d; ph = np.cumsum(np.interp(p, [0, .3, 1], [95, 120, 62])*(1+.12*np.sin(2*np.pi*19*x)))/SR; b = (np.mod(ph, 1)-.5)*2; return np.tanh(3*(band(b, 250, 700)+.6*band(b, 900, 1500)))*np.interp(p, [0, .06, .7, 1], [0, 1, .8, 0])
CH = [(261.6, 329.6, 392.0), (196*2, 246.9*2, 293.7), (220*2, 261.6, 329.6), (174.6*2, 220*2, 261.6)]; RT = [65.4, 98, 110, 87.3]; MEL = [784, 0, 659, 784, 880, 0, 784, 659, 587, 0, 659, 587, 494, 0, 587, 0, 523, 0, 659, 523, 880, 0, 784, 659, 698, 0, 659, 587, 698, 784, 880, 988]
def tune(t0, t1, v=1, drums=True):
    i = 0
    while t0 + i*B/2 < t1 - .05:
        a, bar = t0 + i*B/2, (i//8) % 4
        put(mar(CH[bar][i % 3]), a, .075*v, .25); m = MEL[i % 32]
        if m: put(mar(m, .6), a, .12*v, .35)
        if drums:
            if i % 2 == 0: put(kickd(), a, .34*v)
            else: put(hat(), a, .1*v)
            if i % 4 == 2: put(clap(), a, .15*v, .2)
        if i % 8 in (0, 3, 6): put(bass(RT[bar]), a, .16*v)
        i += 1
stop = S("igot", -.2); tune(0, stop)
put(whoosh(.9), .1, .22, .3); put(roar(.8, 150, 300, 2200), .15, .1, .8)
for k in range(4): put(crack(), S("life", .05+k*.42), .4, .3)
h = S("dragon", .62); put(riser(.6), h-.6, .1, .3); put(crack(), h, .8, .4); put(boom(), h, .6, .3); put(whoosh(.5), h, .5, .4); [put(brass(f, .7), h, .05, .5) for f in (262, 330, 392, 523)]
f0 = S("dragon", 1.45); x = T(.9); put(band(noise(x), 150, 2600)*np.sin(np.pi*np.minimum(x/.9, 1))**.6, f0, .42, .4); put(roar(.8, 130, 300, 2200), f0-.1, .16, .6)
h = S("rex", .83); put(whoosh(.35), h-.33, .4, .2); put(boom(), h, .95, .4); put(clap(), h, .3, .4); put(roar(1.25, 72), h+.5, .42, .7)
a, D = stop, S("blob", -.12) - stop; n = 0
while a < stop + D - .03: q = (a-stop)/D; put(band(noise(T(.07)), 250, 5000)*np.exp(-T(.07)*45), a, .1+.25*q, .15); a += .052
for q in (.02, .3, .62, .8, .9): put(crack(), stop+q*D, .5, .3)
put(riser(D), stop, .1, .3)
b = S("blob", -.12); put(pop(), b, .5, .3); x = T(.2); put(band(noise(x), 200, 1200)*np.exp(-x*24)+np.sin(2*np.pi*np.cumsum(260*np.exp(-x*9))/SR)*np.exp(-x*16), b+.38, .6, .15)
w = E("blob", .97); put(burp(), w, .5, .25); [put(pop(), w+.25+k*.11, .09, .3) for k in range(4)]
for k, (f, d) in enumerate(((233, .26), (220, .26), (208, .26), (196, .8))): put(brass(f*(1+.012*np.sin(2*np.pi*6*T(d))*(k == 3)).mean() if k < 3 else f, d), S("burp", .55)+k*.27, .11, .3)
# ---------- the rest ----------
def giggle(d, f):
    x = T(d); return band(tone(f*(1+.18*np.abs(np.sin(2*np.pi*3.6*x))), [1/(k+1)**.7 for k in range(10)]), 500, 2600)*np.maximum(0, np.sin(2*np.pi*3.6*x))**1.5*np.minimum((d-x)*4, 1)
def stompd(): x = boom(1.2); c = clap(); x[:len(c)] += .3*c; return x
def pad(fs, d, v=1):
    x = T(d); return sum(np.sin(2*np.pi*f*q*x)+.4*np.sin(4*np.pi*f*q*x) for f in fs for q in (1, 1.004, .996))*np.minimum(x*2.5, 1)*np.minimum((d-x)*2.5, 1)*v/len(fs)
tune(S("laugh", -.1), S("fear", -.12), .9)
for k, f in enumerate((300, 370, 440, 260)): put(giggle(1.4, f), S("laugh", .1+k*.07), .11, .3)
put(whoosh(1.2), S("fly"), .45, .4); [put(whoosh(.3), S("fly", k*.31), .22) for k in range(7)]
h = E("smash", -.42); put(whoosh(.4), h-.38, .35); put(boom(), h, .95, .4); put(clink(), h, .4, .4); put(clink()[::-1]*.5+clink(), h+.08, .3, .4); put(roar(.7, 80), h+.35, .3, .6)
for k in range(12): put(mar((1318, 1568, 1760, 1568)[k % 4], .3), S("fear", k*.14), .05, .5)
f = E("fear", .03); put(tone(np.linspace(900, 240, int(SR*.3)), [1, .3]), f-.1, .1, .3); put(np.sin(2*np.pi*np.cumsum(170*np.exp(-T(.25)*8))/SR)*np.exp(-T(.25)*14), f+.15, .6, .2)
tune(S("love", -.15), S("shake", .55), .85); put(bell(1318, 1.5), S("love"), .05, .8)
a = S("shake", .6); put(tone(np.linspace(500, 60, int(SR*.5)), [1, .5, .3]), a-.05, .12, .3)
while a < S("giant", -.2): put(stompd(), a, .6, .5); a += .62
a, dark = S("giant", -.05), S("walk", -.2)
while a < dark: put(stompd(), a, .55, .5); a += .72
put(roar(2.0, 48, 90, 900), S("giant", .9), .4, 1.)
i, a = 0, S("giant", -.1)
while a < dark: put(bass((55, 55, 65.4, 55, 58.3, 55, 51.9, 55)[i % 8], .2), a, .2); put(hat(), a, .08); a += B/2; i += 1
put(pad((110, 130.8, 155.6), dark-S("giant")+.3), S("giant", -.1), .07, .6)
put(roar(.6, 170, 300, 2300), S("ran", .5), .18, .5); put(roar(.7, 85), S("ran", 1.7), .22, .5); [put(cry(.55), S("cry", .1+k*.6), .1, .4) for k in range(3)]
put(pad((110, 130.8, 164.8), S("said")-dark), dark, .06, .8)
for k in range(9): put(pop(), S("walk", .7+k*.2857), .09, .3)
put(roar(2.2, 55, 90, 1000), S("mouth", 1.1), .32, 1.); put(riser(2.3), S("mouth", .6), .06, .5)
put(bell(1046, 1.4), S("mum", -.05), .08, 1.)
r = S("find", .15); put(whoosh(.6), r-.35, .3, .4); put(boom(), r, .25, .4); [put(bell(f, 2), r+k*.07, .07, .9) for k, f in enumerate((523, 659, 784, 1046, 1318))]
put(pad((261.6, 329.6, 392), S("guard")-r), r, .07, .6); tune(r+.3, S("burps", .1), .95)
put(giggle(.9, 520), S("find", 1.6), .07, .4); put(clink(.5), S("nobody", .3), .06, .3)
e = E("burps", .1); put(tone(np.linspace(90, 210, int(SR*.42)), [1, .5, .3]), e, .14, .2)
x = T(1.35); p = x/1.35; ph = np.cumsum(np.interp(p, [0, .25, 1], [70, 88, 38])*(1+.14*np.sin(2*np.pi*15*x)))/SR; big = np.tanh(3.5*(band((np.mod(ph, 1)-.5)*2, 120, 600)+.6*band((np.mod(ph, 1)-.5)*2, 700, 1300)))*np.interp(p, [0, .04, .75, 1], [0, 1, .8, 0])
put(big, E("burps", .55), .7, .5); put(boom(), E("burps", .55), .5, .4); put(whoosh(1.2), E("burps", .8), .6, .4); [put(tone(np.linspace(700, 1500, int(SR*.5))*(1-.02*k), [1, .4, .2])*np.linspace(1, 0, int(SR*.5)), E("burps", 1.25+k*.08), .04, .6) for k in range(3)]
put(burp(), E("fam", .2), .5, .25); [put(pop(), E("fam", .4+k*.1), .09, .3) for k in range(3)]; [put(mar(f, .5), E("fam", .75+k*.13), .12, .3) for k, f in enumerate((784, 1046))]
# LEVELS
level(-1, END+1, 0)
