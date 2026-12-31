"""Sound for this story. Runs inside sound.py. Light mystery tune in the day, almost nothing in the dark."""
crickets = 0
def pizz(f, d=.5):
    x = T(d); return (np.sin(2 * np.pi * f * x) + .5 * np.sin(4 * np.pi * f * x) * np.exp(-x * 9) + .25 * np.sin(6 * np.pi * f * x) * np.exp(-x * 16)) * np.exp(-x * 8)
def tune(a, b, notes, gap, v, bass=True):
    i = 0
    while a < b:
        n = notes[i % len(notes)]
        if n: put(pizz(n), a, v, .5)
        if bass and i % 4 == 0: put(pizz(notes[0] / 4, .8), a, v * 1.7, .2)
        a += gap; i += 1
def siren(d):
    x = T(d); return tone(np.interp(x, [0, .9, d - .9, d], [240, 560, 560, 260]) * (1 + .004 * np.sin(2 * np.pi * 6 * x)), [1, .6, .5, .3, .2]) * np.minimum(x * 4, 1) * np.minimum((d - x) * 2, 1)
def step():
    x = T(.12); return band(noise(x), 200, 1800) * np.exp(-x * 45)
def thump():
    x = T(.35); return np.sin(2 * np.pi * np.cumsum(60 + 90 * np.exp(-x * 35)) / SR) * np.exp(-x * 14) + noise(x) * np.exp(-x * 60) * .2
def boom():
    x = T(2.6); return np.sin(2 * np.pi * np.cumsum(32 + 55 * np.exp(-x * 8)) / SR) * np.exp(-x * 1.8)
def click():
    x = T(.08); return noise(x) * np.exp(-x * 120) + np.sin(2 * np.pi * 1700 * x) * np.exp(-x * 90)
def whoosh(d=.5):
    x = T(d); return band(noise(x), 300, 3000) * np.sin(np.pi * x / d) ** 2
def whisper(d, f):
    x = T(d); return band(noise(x), f, f * 2.2) * np.sin(np.pi * x / d) ** 2 * (1 + .7 * np.sin(2 * np.pi * 7 * x))
A = [440, 523, 659, 523, 415, 523, 659, 0]; B = [440, 0, 659, 698, 659, 0, 523, 494]; Q = [523, 659, 784, 659, 880, 784, 659, 587]
put(boom(), 0, .5, .4); put(whoosh(), .0, .25, .3); put(bell(880, 2), .05, .08, 1.)
tune(.3, S("siren", -.4), A, .24, .1); put(siren(3.0), S("siren", -.3), .085, .7); tune(S("siren", 1.6), S("swap", -.2), B, .24, .09)
for i in range(10): put(step(), S("siren", .7 + i * .16), .16, .2)
fl = E("swap", -.95); put(bell(622, 2.5), S("swap", .55), .1, 1.2); put(riser(1.3), fl - 1.0, .05, .5); put(whoosh(.7), fl, .4, .4); put(boom(), fl + .35, .6, .5); put(hit(1.8), fl + .95, .25, .7)
tune(S("leo", -.3), S("late", .9), Q, .2, .1); put(whisper(1.0, 500), S("late", .1), .12, .3); put(bell(622, 2.5), S("late", 1.35), .1, 1.2); put(boom(), S("late", 1.35), .3, .5)
tune(S("fine", -.1), S("fine", 1.4), Q, .2, .08); put(riser(1.8), S("fine", 1.3), .04, .6); put(whisper(1.5, 900), S("fine", 1.5), .12, 1.)
put(bell(1568, 1.4), S("smile", -.3), .07, .5); put(bell(1568, 1.4), S("smile", 0), .07, .5)
for i in range(6): put(step(), S("smile", .3 + i * .39), .22, .3)
tune(S("smile", 2.3), E("smile", .2), [220, 0, 233, 0], .36, .11, False); put(boom(), E("smile", -.2), .4, .5)
a = S("bang", .9)
while a < S("real", -.25): put(thump(), a, .45, .35); a += .175
put(cry(1.0)[::1] * .6, S("bang", 1.0), .05, 1.6); put(whisper(1.6, 700), S("real", -.1), .12, 1.4); put(bell(440, 3), S("real"), .07, 1.3)
put(boom(), S("tell", 1.5), .35, .5); k = E("tell", -1.55); put(whoosh(), k, .35, .3); put(hit(2.), k + .35, .45, .7)
a = k + .4
while a < S("dark", -.45): put(thump(), a, .35, .4); a += .11
tune(S("dark"), E("dark", -.8), [220, 262, 330, 262], .3, .09); put(click(), E("dark", -.75), .4, .6)
for i in range(9): put(step(), S("tunnel", -.1 + i * .3), .24, 1.)
put(tone(np.full(int(SR * (E("tunnel") - S("tunnel"))), 100.), [1, .4, .3]) * .5, S("tunnel"), .025, .1); c = E("tunnel", .05); put(click(), c, .7, 1.2); put(boom(), c, .3, .8)
for d, f in ((.7, 600), (1.35, 800), (1.9, 1000)): put(whisper(1.1, f), S("count", d), .22, 1.4); put(thump(), S("count", d), .25, .6)
put(click(), S("back", .55), .7, 1.); put(bell(880, 2.5), S("back", 1.6), .08, 1.); tune(S("back", 2.2), S("home", -.1), Q, .24, .08); tune(S("home", -.1), S("mum", 1.8), Q, .17, .1)
for i in range(15): put(step(), S("home", -.1 + i * .225), .22, .2)
put(boom(), S("hand", -.2), .55, .6); put(bell(622, 3), S("hand", -.2), .1, 1.4); a = S("hand", .2)
while a < S("up", -.4): put(thump(), a, .3, .3); a += .2
put(riser(1.6), S("up", .3), .05, .6); put(hit(2.2), S("up", 1.8), .45, .7); put(boom(), S("up", 1.8), .5, .5)
tune(S("too", -.2), END - .5, [440, 0, 415, 0, 392, 0, 330, 0], .32, .09, False)
for i in range(6): put(step(), S("too", i * .55), .24, .4)
put(boom(), END - .5, .5, .3)
# LEVELS
level(0, S("dark", -.3), .25); level(c, S("back", .5), 1.4); level(S("back", .6), S("hand", -.2), .25)
