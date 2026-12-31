"""The Memory Shop. Runs inside sound.py. A music box, a warm swell for the memory, coins, one bell when the shop is his. Voice clean-up as in Two Mums."""
exec((STORY.parent / "abukees" / "effects.py").read_text().split("def steps(")[0].replace('"why"', '"bit"'))
vox[:] = dry + .22 * band(dry, 90, 260)
def box(n, d=2.4):                                     # one music-box note, n semitones above C5
    x = T(d); f = 523.25 * 2 ** (n / 12); return (np.sin(2 * np.pi * f * x) + .45 * np.sin(2 * np.pi * f * 3.01 * x) * np.exp(-x * 9) + .2 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 20)) * np.exp(-x * 2.8) * np.minimum(x * 500, 1)
def pad(d, ns, a=1.):
    x = T(d); return sum(np.sin(2 * np.pi * 130.81 * 2 ** (n / 12) * x + i) + .35 * np.sin(4 * np.pi * 130.81 * 2 ** (n / 12) * x + .4 * np.sin(2 * np.pi * .3 * x)) for i, n in enumerate(ns)) / len(ns) * np.minimum(x / a, 1) * np.minimum((d - x) / 1., 1)
def whoosh(d, lo=300, hi=2800):
    x = T(d); return band(noise(x), lo, hi) * np.sin(np.pi * x / d) ** 2
def shimmer(d):
    x = T(d); return sum(np.sin(2 * np.pi * f * x + 2 * np.sin(2 * np.pi * (.3 + .1 * i) * x)) * (.6 + .4 * np.sin(2 * np.pi * (.7 + .23 * i) * x)) for i, f in enumerate((1046, 1318, 1568, 2093))) / 4 * np.minimum(x * 1.5, 1) * np.minimum((d - x) * 3, 1)
MEL = [(12, 0), (7, .5), (4, 1.), (7, 1.5), (9, 2.), (7, 3.), (5, 4.), (9, 4.5), (12, 5.), (9, 5.5), (7, 6.), (4, 7.)]
def tune(at, beatlen, v, stop=99, up=0):
    for n, b in MEL:
        if at + b * beatlen < stop: put(box(n + up), at + b * beatlen, v, .9)
tune(.0, .42, .085, S("need", -.1)); put(pad(S("need") + .3, (0, 7, 16)), 0, .07, .5); put(shimmer(S("price")), 0, .03, .5); tune(3.5, .42, .055, S("need", -.2))
w = E("price") - 1.85
for i in range(10): put(clink(.25), S("price", .55 + i * .07), .05, .3)
for i in range(22): put(clink(.25), w + .75 + i * .032, .045, .3)
put(pad(S("ask", -.2) - S("need", -.2), (-3, 4, 12)), S("need", -.2), .07, .5)
for i in range(3): put(whoosh(.5), S("need", -.2) + i * .33 * (E("need") - S("need")), .1, .4); put(box((16, 12, 7)[i]), S("need", -.05) + i * .33 * (E("need") - S("need")), .08, .8)
tune(S("sad", -.1), .55, .05, S("ask"), -5)
for i in range(3): put(clink(.3), S("sad", .4 + i * .9), .05, .4)
put(pad(S("mem", -.6) - S("ask", -.1), (-5, 2, 11)), S("ask", -.1), .07, .5); put(whoosh(1.3, 200, 1500), S("shelf", .2), .13, .5); put(shimmer(S("mem") - S("shelf")), S("shelf"), .05, .6)
put(pluck(400, .3), S("open", .1), .1, .6); put(riser(1.1), S("mem", -1.65), .045, .6)
put(boom(), S("mem", -.6), .5, .7); put(pad(S("shoes", -.5) - S("mem", -.65), (0, 7, 12, 16), .5), S("mem", -.65), .15, .8); put(pad(S("him", -.3) - S("mem", -.65), (12, 19, 24), .4), S("mem", -.65), .05, .8)
tune(S("mem", -.6), .5, .12, S("shoes", -.6)); put(whoosh(1.), E("him", -.9), .12, .7)
put(boom(), S("shoes", -.45), .55, .5); put(pad(S("shop", -.2) - S("shoes", -.4), (-3, 0, 4)), S("shoes", -.4), .06, .5); put(boom(), S("shoes", 1.62), .5, .5)
put(pad(S("bit", -.1) - S("shop", -.3), (-7, 5, 9, 12)), S("shop", -.3), .13, .7); tune(S("shop", -.2), .52, .09, S("bit", -.5))
for i in range(5): put(box((5, 9, 12, 17, 21)[i]), S("shop", .5 + i * .3), .05, 1.)
put(box(7, 3), S("bit", -.2), .09, 1.); put(box(4, 3), E("bit", -.3), .09, 1.); put(shimmer(END - E("bit")), E("bit"), .05, .5); put(boom(), E("bit", .1), .35, .4); put(whoosh(1.1), END - 1.1, .06, .3)
# LEVELS
level(S("mem", -.75), S("mem", -.6), .1); level(S("shoes", -.6), S("shoes", -.45), .1)
