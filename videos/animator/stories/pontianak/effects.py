"""Sound effects for this story. Runs inside sound.py, which provides put(), S(), E(), howl(), hit() and the rest."""
# opening
o = lambda x: np.interp(x, [.7, 4.1, 5.95, 7.95, 9.43], [S("howl"), S("stop"), S("whine"), S("behind"), E("behind")])
put(howl(3.0, 430), .15, .24, 1.1); put(howl(1.5, 350), 2.2, .05, 1.2); put(howl(.75, 430), S("stop", -.2), .16, 1)
for a, d, f in [(5.0, .5, 900), (5.75, .4, 980), (6.45, .55, 1020), (7.05, .35, 1100), (9.2, .5, 1050)]: put(whine(d, f), o(a), .085, .6)
hush = S("behind") - .5; put(riser(1.7), hush - 1.7, .07, .5); put(hit(), S("behind"), .5, .5); put(hit(), S("name"), .5, .5)
# cradle: a slow music box (our own tune) and creaking rope
for i, f in enumerate([659, 784, 740, 659, 587, 659, 494, 0, 587, 659, 622]):
    if f: put(bell(f), S("died", -.2) + i * .48, .075, 1)
for i in range(4):
    x = T(.5); put(band(noise(x) * (np.sin(2 * np.pi * np.cumsum(28 + 30 * x) / SR) > .6), 300, 1100) * np.sin(np.pi * x / .5), S("died") + i * 1.4, .2, .5)
put(hit(1.6), S("angry", 1.0), .28, .6)
# flowers, then flies
for i, f in enumerate([1319, 1568, 1976, 1568, 2349, 1976]): put(bell(f, 1.2), S("smell", .1) + i * .55, .035, 1)
x = T(max(E("rotten", .4) - S("rotten", .3), .5)); put(tone(np.full(len(x), 196.) * (1 + .05 * np.sin(2 * np.pi * 2.3 * x)) * (1 + .03 * np.sin(2 * np.pi * 7 * x)), [1 / (k + 1) for k in range(9)]) * np.sin(np.pi * x / x[-1]), S("rotten", .3), .055)
x = T(1.8); put(tone(np.interp(x, [0, 1.8], [330, 145]), [1, .5, .3]) * np.sin(np.pi * x / 1.8), S("rotten", .2), .08, .7)
# baby in the dark
at = S("baby", -.1)
while at < S("help", -.3): put(cry(.8), at, .16, 1.6); at += 1.05
put(hit(1.3), S("help", -.05), .16, .8); put(riser(1.0), S("dont", -1.35), .06, .5); put(hit(), S("dont", -.03), .62, .5)
x = T(.9); put((tone(np.interp(x, [0, .9], [1500, 700]), [1, .8, .6, .5]) + band(noise(x), 900, 5000) * 1.4) * np.exp(-x * 4), S("dont", -.03), .12, .8)
# birds by day
for i in range(9):
    x = T(.16); put(tone(2600 + 900 * np.sin(2 * np.pi * (9 + i % 3 * 3) * x) + rng.integers(0, 700), [1, .2]) * np.sin(np.pi * x / .16), S("day", -.2) + i * .33 + rng.random() * .12, .04, .5)
put(hit(1.2), E("day", -.4), .12, .6)
q = E("up", -1.0); put(riser(1.0), q - .9, .055, .5); put(hit(), q + .12, .42, .6)
# road
for i, f in enumerate([494, 587, 740, 659, 587, 494, 554, 494]): put(bell(f, 2), S("woman", .1) + i * .62, .05, 1.2)
put(hit(), S("until", .52), .6, .5)
# nail
for d in (.1, 1.5): put(bell(2637, 1.4), S("iron", d), .05, 1)
put(clink(), S("neck", .72), .42, .8); put(hit(1.6), S("neck", .73), .4, .5)
x = T(3); put(sum(np.sin(2 * np.pi * f * x) for f in (262, 330, 392, 523)) * np.sin(np.pi * x / 3) * .3, S("neck", 1.0), .12, .6)
# home: warm chords, one wrong note, a low growl
for i, ch in enumerate([(262, 330, 392), (220, 262, 330), (247, 311, 392)]):
    x = T(2.3); put(sum(np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x) for f in ch) * np.sin(np.pi * x / 2.3), S("human", -.2) + i * 1.75, .03, .5)
x = T(1.3); put(band(tone(np.full(len(x), 62.) * (1 + .1 * np.sin(2 * np.pi * 3 * x)), [1 / (k + 1) ** .5 for k in range(20)]) * (1 + .7 * np.sin(2 * np.pi * 27 * x)), 90, 700) * np.sin(np.pi * x / 1.3), E("wife", -1.2), .07, .2)
# nail out
x = T(1.2); put(band(noise(x), 1800, 5200) * (x / 1.2) ** 2, E("pull", -1.5), .06, .5); put(clink(1.2), E("pull", .1), .35, 1); put(hit(), E("pull", .48), .55, .6)
# stranger and ending
for i, f in enumerate([494, 587, 740, 659, 587, 494, 466]): put(bell(f, 2), S("stranger", .1) + i * .62, .045, 1.2)
put(howl(1.1, 400), S("q1", .1), .06, 1.4)
for a, d, f in [(-.1, .45, 950), (.75, .5, 1050), (1.45, .45, 1120)]: put(whine(d, f), S("q2", a), .1, .6)
put(hit(1.8), S("q2", .4), .34, .6)
# LEVELS
level(hush, S("behind") - .02, 0); level(S("dont", -.32), S("dont", -.04), 0); level(S("day", -.3), S("up", -.15), .15); level(S("human", -.3), S("pull", -.3), .25); level(E("pull", .15), E("pull", .45), 0)
