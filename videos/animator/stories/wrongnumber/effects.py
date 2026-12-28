"""The Wrong Number. Runs inside sound.py. Light tune, soft block steps in time with hops.js, a pop for every message. The tune stops for the sad part and comes back warmer."""
exec((STORY.parent / "abukees" / "effects.py").read_text().split("def steps(")[0].replace('"why"', '"cheat"'))
vox[:] = dry; wet *= .15
HOPS = json.loads((STORY.parent.parent / "hops.js").read_text()[len("const HOPS="):].rstrip(";\n"))
def pop(f):
    x = T(.13); return np.sin(2 * np.pi * np.cumsum(np.interp(x, [0, .05, .13], [f, f * 1.7, f * 1.6])) / SR) * np.exp(-x * 26) * np.minimum(x * 300, 1)
def step(soft):
    x = T(.12); return band(noise(x), 180, 1100 if soft else 2200) * np.exp(-x * 42) * np.minimum(x * 400, 1)
def boing():
    x = T(.4); return np.sin(2 * np.pi * np.cumsum(160 + 320 * x / .4 + 30 * np.sin(2 * np.pi * 14 * x)) / SR) * np.exp(-x * 7)
def key(f, d=1.1):
    x = T(d); return (np.sin(2 * np.pi * f * x) + .35 * np.sin(4 * np.pi * f * x) * np.exp(-x * 6) + .12 * np.sin(8 * np.pi * f * x) * np.exp(-x * 14)) * np.exp(-x * 4) * np.minimum(x * 200, 1)
def kick():
    x = T(.22); return np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-x * 34)) / SR) * np.exp(-x * 14)
def pad(d, fs):
    x = T(d); return sum(np.sin(2 * np.pi * f * x + i) for i, f in enumerate(fs)) / len(fs) * np.minimum(x * .9, 1) * np.minimum((d - x) * 1.2, 1)
for h in HOPS:
    a = h["t"] - .9
    if .02 < a < END - .15:
        put(step(h["kind"] in ("island", "one", "wool")), a, .16, .05)
        if h["kind"] == "slime": put(boing(), a, .07, .1)
        if h["run"] > .2: put(step(True), a + .2, .11, .05)
C = 261.63; CH = [(0, 4, 7, 11), (9, 12, 16, 19), (5, 9, 12, 16), (7, 11, 14, 17)]; B = .36
def tune(a, b, v, beat=True):
    k, n = a, 0
    while k < b - .1:
        c = CH[(n // 8) % 4]
        put(key(C * 2 ** (c[(0, 2, 1, 3, 2, 1, 3, 2)[n % 8]] / 12)), k, v, .3)
        if n % 8 == 0: put(key(C / 2 * 2 ** (c[0] % 12 / 12), 2.2), k, v * 1.3, .1)
        if beat and n % 4 == 0: put(kick(), k, v * 3, 0)
        if beat and n % 4 == 2: x = T(.08); put(band(noise(x), 2500, 8000) * np.exp(-x * 50), k, v * .8, .1)
        k += B / 2 * (1 if n % 2 else 1); n += 1
tune(0, S("what", .9), .055); x = T(.5); put(band(noise(x), 300, 4000) * np.sin(np.pi * x / .5) ** 2, S("what", .7), .08, .2)
put(boom(), S("what", 1.2), .5, .5); put(pad(S("dinner", -.2) - S("what", 1.2), [110, 164.8, 220, 261.6]), S("what", 1.2), .07, .5)
for i in range(4): put(beat(), S("dots", -.1 + i * .6), .4, .1)
for i, (n, d) in enumerate(((12, .7), (7, 2.), (4, 3.1), (9, 4.3), (7, 5.4))): put(key(C * 2 ** (n / 12), 2.4), S("sorry", d), .08, 1.)
tune(S("dinner", -.3), S("cheat", -.12), .06)
put(pop(500), S("cheat", .55), .2, .1); put(key(C * 2, 1.5), E("cheat", .1), .08, .5)
def msg(l, d, me): put(pop(620 if me else 440), l + d, .16, .05)
for l, d, me in ((S("thought"), .4, 0), (S("night"), .8, 1), (S("night"), .72 * (E("night") - S("night")), 0), (S("who"), .65, 1), (S("sorry"), .75, 0), (S("sorry"), .36 * (E("sorry") - S("sorry")), 0), (S("sorry"), .66 * (E("sorry") - S("sorry")), 0), (S("dinner"), .5, 1), (E("dinner"), .05, 0)): msg(l, d, me)
# LEVELS
