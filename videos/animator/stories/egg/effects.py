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
stop = S("igot", -.2); i = 0
while i*B/2 < stop - .05:
    a, bar = i*B/2, (i//8) % 4
    put(mar(CH[bar][i % 3]), a, .075, .25); m = MEL[i % 32]
    if m: put(mar(m, .6), a, .12, .35)
    if i % 2 == 0: put(kickd(), a, .34)
    else: put(hat(), a, .1)
    if i % 4 == 2: put(clap(), a, .15, .2)
    if i % 8 in (0, 3, 6): put(bass(RT[bar]), a, .16)
    i += 1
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
# LEVELS
level(-1, END+1, 0)
