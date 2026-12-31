"""El Naddaha. Runs inside sound.py. Water, one string, and a woman humming. Voice treatment and instruments come from Abu Kees."""
exec((STORY.parent / "abukees" / "effects.py").read_text().split("def steps(")[0].replace('"why"', '"yours"'))
# her voice: mostly breath, from far away, twice
a, b = int(S("voice", -.05) * SR), int(E("voice", .15) * SR); one = low[a:b] * .55 + wh[a:b] * 1.3; vox[a:b] = one
for d, v in ((.95, .5),): i = a + int(d * SR); k = min(len(one), N - i); vox[i:i + k] += one[:k] * v
wet[a:b] += one * 1.6
D = 146.8; HIJ = [1, 16 / 15, 5 / 4, 4 / 3, 3 / 2, 8 / 5, 16 / 9, 2]
def tune(at, notes, gap=.75, v=.1):
    for i, k in enumerate(notes): put(pluck(D * HIJ[k]), at + i * gap, v, .9)
def hum(notes, gap, v=1):                            # a woman humming "ooh", sliding from note to note
    d = gap * len(notes) + .6; x = T(d); f = np.interp(x, np.concatenate([[i * gap + .12, (i + 1) * gap - .08] for i in range(len(notes))]), np.repeat([2 * D * HIJ[k] for k in notes], 2))
    f = f * (1 + .011 * np.sin(2 * np.pi * 5.2 * x) * np.clip(x * 1.2, 0, 1)); o = tone(f, [1, .34, .1, .05, .03]) + band(noise(x), 500, 1500) * .07
    return o * np.minimum(x * 2.5, 1) * np.minimum((d - x) * 1.6, 1) * v
def lap(d):
    x = T(d); return band(noise(x), 150, 900) * (.35 + .65 * np.abs(np.sin(2 * np.pi * .31 * x)) ** 3) * np.minimum(x * 3, 1) * np.minimum((d - x) * 3, 1)
def drip():
    x = T(.25); return np.sin(2 * np.pi * np.cumsum(900 + 1500 * x / .25) / SR) * np.exp(-x * 26)
def splash():
    x = T(.6); return band(noise(x), 300, 3800) * np.exp(-x * 9) * np.minimum(x * 60, 1)
def knock():
    x = T(.22); return np.sin(2 * np.pi * np.cumsum(75 + 90 * np.exp(-x * 50)) / SR) * np.exp(-x * 22) + band(noise(x), 200, 1200) * np.exp(-x * 60) * .6
def scream(d, f0):
    x = T(d); p = x / d; f = f0 * np.interp(p, [0, .2, .7, 1], [.8, 1.1, 1.05, .75]) * (1 + .02 * np.sin(2 * np.pi * 7 * x)); s = tone(f, [1 / (k + 1) ** .5 for k in range(10)])
    return (band(s, 700, 1300) + .5 * band(s, 1900, 3000)) * np.interp(p, [0, .1, .75, 1], [0, 1, .8, 0])
W1, W2 = S("omar", -.4), S("listen", -.4)
put(lap(W1), 0, .1, .1); put(lap(END - W2), W2, .1, .1)
put(boom(), 0, .6, .5); put(hit(1.6), 0, .1, .8); put(hum([0, 1, 2, 1], .8), .05, .06, 1.4)
put(boom(), S("dont", -.05), .5, .5); put(breath(1.2), E("dont", .05), .14, .9); put(riser(1.0), E("mum", -.9), .04, .7); put(boom(), E("mum", -.35), .4, .5); put(pluck(D / 2, 4), E("mum", -.35), .2, 1.)
tune(S("egypt", -.3), [0, 1, 2, 1], .5); put(boom(), S("name", -.03), .65, .6); put(pluck(D / 2, 4), S("name"), .32, 1.); put(hum([4, 5, 4, 2], .55), S("name", .15), .07, 1.5)
tune(S("nile"), [4, 5, 4, 2, 3, 2, 1, 0], .7, .07); put(creak(1.2), S("nile", .6), .03, .6); put(splash(), S("nile", .3), .06, .5)
put(hum([2, 1, 0], .8), S("need", -.1), .06, 1.6); put(clink(.25), S("ans", .1), .07, .3); put(boom(), S("ans", .1), .5, .6)
n = 0
for i in range(5): put(splash(), S("feet", .1 + i * 1.013), .12 + .05 * i, .4); put(foot(), S("feet", .1 + i * 1.013), .3, .4)
put(hum([0, 1, 0, 1], 1.0), S("feet", .2), .05, 1.6)
tune(S("shoes", -.1), [7, 5, 4, 2, 0], .8, .08); put(boom(), S("shoes", 1.7), .35, .6)
for i in range(4): x = T(.13); put(np.sin(2 * np.pi * np.cumsum(3000 + 600 * np.sin(2 * np.pi * 15 * x)) / SR) * np.sin(np.pi * x / .13), S("shoes", .1 + .25 * (i % 2) + (i // 2) * 1.3), .018, .8)
tune(S("omar"), [4, 2, 3, 1, 2], .8, .055); put(breath(1.6), S("voice", -.4), .1, 1.2)
for i in range(3): put(foot(), S("door", -.2 + i * .5), .25, .3)
put(creak(1.5), E("door", -.55), .09, .7); put(hum([0, 1], .7), E("door", -.6), .05, 1.6)
put(boom(), S("hand", .45), .85, .6); put(hit(2.), S("hand", .45), .2, .8); put(breath(.35), S("hand", .5), .3, .4)
for i in range(5): put(beat(), S("was", .1 + i * .85), .3, .2)
put(creak(.9), S("held", -.55), .06, .5); put(knock(), S("held", -.05), .5, .4)
for i in range(3): put(beat(), S("held", .5 + i * .8), .45, .2)
for i in range(9): put(drip(), S("wet", -.35 + i * .31 + .07 * (i % 2)), .13, .9)
put(boom(), S("wet"), .6, .6)
for i in range(9): put(knock(), S("out", -.35 + i * .39), .42, .5)
for i in range(3): put(scream(1.05, 520 + 30 * i), S("out", -.2 + i * 1.25), .05, 1.6)
cut = E("out", .45); put(breath(.9), cut + .1, .16, .7); put(riser(1.1), cut + .3, .07, .6); put(boom(), cut + 1.0, .9, .6); put(hit(2.), cut + 1.0, .22, .8)
for i in range(4): put(drip(), S("listen", -.1 + i * .9), .08, 1.2)
z = E("yours", .1); put(boom(), z, .9, .5); put(hit(1.5), z, .28, .6); put(riser(.5), z - .5, .06, .4); put(breath(1.), z, .3, .6)
# LEVELS
level(E("dont", .1), S("mum", -.1), .3); level(cut, cut + 1.0, .05); level(S("listen", -.2), z, .25); level(S("held"), S("out", -.3), .4)
