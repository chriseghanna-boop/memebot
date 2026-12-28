"""The Staff Chat. Runs inside sound.py. Message pops, light background tune, soft steps in time with the course."""
crickets = 0; dry = vox.copy(); wet *= .05
HOPS = json.loads((STORY.parent.parent / "hops.js").read_text()[len("const HOPS="):].rstrip(";\n")); OFF = 20.2
def pop(f):
    x = T(.12); return np.sin(2 * np.pi * np.cumsum(np.interp(x, [0, .05, .12], [f, f * 1.7, f * 1.6])) / SR) * np.exp(-x * 28) * np.minimum(x * 300, 1)
def key(f, d=.9):
    x = T(d); return (np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x) * np.exp(-x * 6)) * np.exp(-x * 5) * np.minimum(x * 200, 1)
for h in HOPS:
    a = h["t"] - OFF
    if .02 < a < END - .15: x = T(.12); put(band(noise(x), 180, 1300) * np.exp(-x * 42), a, .1, .02)
def tune(a, b, notes, v, gap=.2):                      # sneaky plucked tune
    k, n = a, 0
    while k < b - .1:
        f = notes[n % len(notes)]
        if f is not None: put(key(196 * 2 ** (f / 12)), k, v, .15)
        k += gap; n += 1
SN = [0, None, 7, None, 3, None, 7, 6, 5, None, 8, None, 3, None, 2, None]
tune(0, E("a9", .15), SN, .075)
x = T(.45); put(band(noise(x), 300, 4000) * np.sin(np.pi * x / .45) ** 2, E("a9", 0), .1, .2)
for i in range(4): put(key(98, .5), E("a9", .35) + i * .33, .16, .1)
tune(S("b3", -.1), END - .5, SN, .075)
for k in ("a1", "a3", "a5", "a6", "a8", "b1", "b2", "b4"): put(pop(440), S(k, -.05), .2, .03)
for k, d in (("a2", 0), ("a2", 1.25), ("a4", 0), ("a7", 0), ("a9", 0), ("b3", 0), ("b5", 0), ("b5", .62)): put(pop(620), S(k, d - .05), .2, .03)
for i, f in enumerate((0, 4, 7, 12)): put(key(392 * 2 ** (f / 12), 1.2), E("b5", .05 + i * .08), .09, .4)
# LEVELS
level(E("a9", .3), S("b3", -.1), .2)
