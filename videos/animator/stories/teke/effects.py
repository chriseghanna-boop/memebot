"""Sound effects for this story. Runs inside sound.py, which provides put(), S(), E(), hit() and the rest."""
def tap(f=1.):                                   # one "te-ke": two hard nails on concrete
    x = T(.3); k = lambda a, g: np.where(x >= a, (np.sin(2 * np.pi * g * f * (x - a)) + .6 * np.sin(2 * np.pi * g * 2.7 * f * (x - a)) + noise(x) * .5) * np.exp(-np.clip(x - a, 0, 9) * 75), 0)
    return k(0, 1150) + .85 * k(.11, 820)
def taps(a, b, gap, v0, v1, rev=.7):
    n = 0; at = a
    while at < b: put(tap(1 + .04 * (n % 2)), at, np.interp(at, [a, b], [v0, v1]), rev); at += gap(np.interp(at, [a, b], [0, 1])) if callable(gap) else gap; n += 1
def whoosh(d=.6):
    x = T(d); return band(noise(x), 300, 2600) * np.sin(np.pi * x / d) ** 2
def horn(d):
    x = T(d); return sum(np.sign(np.sin(2 * np.pi * f * x)) for f in (311, 370, 466)) / 3 * np.minimum(x * 12, 1) * np.minimum((d - x) * 8, 1)
def beat():
    x = T(.5); th = lambda a: np.where(x > a, np.sin(2 * np.pi * 56 * (x - a)) * np.exp(-np.clip(x - a, 0, 9) * 16), 0); return th(0) + .7 * th(.19)
put(tap(), .02, .5, 1.); jump = E("fast", -.45)
for i in range(4): put(tap(), S("hear", .75) + i * .42, .3 + i * .09, 1.)
for i in range(3): x = T(.12); put(band(noise(x), 2000, 7000) * np.exp(-x * 40), S("hear", .9) + i * .85, .3, .6)     # lamps going out
taps(E("run"), jump - .3, lambda p: .3 - .12 * p, .35, .6); put(riser(1.1), jump - 1.35, .06, .5); put(hit(), jump, .62, .5)
x = T(.8); put((tone(np.interp(x, [0, .8], [1700, 750]), [1, .8, .6]) + band(noise(x), 900, 5000)) * np.exp(-x * 4), jump, .1, .8)
for i, f in enumerate([587, 622, 880, 784, 622, 587]): put(bell(f, 2), S("call", -.1) + i * .4, .05, 1.2)
put(hit(), S("name", -.03), .55, .5); put(tap(), S("name", .02), .5, .8); put(tap(), S("name", .4), .5, .8)
for i, f in enumerate([880, 784, 622, 587, 440]): put(bell(f, 2.2), S("fell") + i * .62, .045, 1.4)
c = S("train", .75); x = T(c - S("fell", 1.6)); put(band(noise(x), 60, 500) * (x / x[-1]) ** 3, c - x[-1], .5, .2); put(horn(1.15), c - 1.1, .13, .7); put(hit(2.6), c, .6, .8)
for a in (.2, .75): put(tap(.8), S("moving", a), .6, .9)
put(hit(1.4), E("moving", -.3), .35, .6)
taps(S("hands", -.2), S("teke", -.15), .16, .25, .45, .4)
d = (E("teke") - S("teke", -.12)) / 3
for i in range(3): put(tap(.85), S("teke", -.12) + i * d + .03, .75, .9); put(hit(.8), S("teke", -.12) + i * d + .03, .2, .3)
for i, f in enumerate([784, 988, 1175, 988, 784, 880]): put(bell(f, 1.8), S("window") + i * .55, .045, 1.2)   # sweet, then not
put(whoosh(.9), S("jump", .35), .3, .4); put(hit(), E("jump", .1), .62, .5); put(tap(.7), E("jump", .12), .7, .8)
taps(S("foot", .5), E("foot", .1), .11, .2, .5, .3); x = T(E("foot") - S("foot")); put(band(noise(x), 100, 300) * np.maximum(np.sin(2 * np.pi * 5.4 * x), 0) ** 6, S("foot"), .5, .2)
x = T(S("ask", -.25) - S("drive", -.2)); put(tone(np.interp(x, [0, x[-1]], [70, 118]) * (1 + .01 * np.sin(2 * np.pi * 9 * x)), [1, .8, .6, .5, .3, .2]) * np.minimum(x * 6, 1) * np.minimum((x[-1] - x) * 9, 1), S("drive", -.2), .07, .1)
taps(S("drive", .9), S("ask", -.28), .085, .2, .55, .3); put(hit(1.2), E("drive", -.2), .35, .5)
for i in range(4): put(beat(), S("ask", .1) + i * .72, .5, .2)
put(hit(1.5), S("legs", -.14), .4, .6); put(beat(), E("legs", .25), .6, .2)
x = T(2.2); put(sum(np.sin(2 * np.pi * f * x) for f in (294, 370, 440)) * np.sin(np.pi * x / 2.2), S("answer", 1.75), .035, .6)
g1 = E("wrong", -.75); put(riser(1.2), g1 - 1.2, .06, .5); put(hit(), g1 + .05, .6, .5); put(tap(.7), g1 + .05, .6, .7)
for i, f in enumerate([587, 622, 880, 784, 622, 587, 554]): put(bell(f, 2), S("story", -.1) + i * .58, .04, 1.2)
put(hit(1.1), S("month", .3), .22, .7)
for i in range(3): put(tap(), S("listen", .55) + i * .36, .4 + .12 * i, 1.)
put(hit(1.2), E("listen", .17), .62, .5); put(tap(), E("listen", .85), .6, .8)
# LEVELS
level(c + .25, S("moving", .15), .1); level(S("window", -.2), S("jump", .3), .5); level(E("legs", .05), S("answer", -.1), .2); level(E("wrong", .25), S("story", -.3), .0); level(S("listen", -.1), S("listen", .5), .1); crickets = 0
