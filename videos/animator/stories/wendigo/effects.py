"""Sound effects for this story. Runs inside sound.py, which provides put(), S(), E(), hit() and the rest."""
def wind(d, depth=1.):
    x = T(d); n = noise(x); slow = .5 + .5 * np.sin(2 * np.pi * .19 * x + 1) * np.sin(2 * np.pi * .07 * x + .4)
    return band(n, 250, 700) * (.5 + slow) + band(n, 700, 1500) * slow ** 2 * depth
def beat():
    x = T(.5); th = lambda a: np.where(x > a, np.sin(2 * np.pi * (62 - 30 * np.clip(x - a, 0, .3)) * (x - a)) * np.exp(-np.clip(x - a, 0, 9) * 16), 0); return th(0) + .7 * th(.19)
def crack(d=.5):
    x = T(d); return sum(np.where(x > a, noise(x) * np.exp(-np.clip(x - a, 0, 9) * 90), 0) for a in (0, .05, .09, .17, .3)) * .5 + clink(d) * .4
def crackle(d):
    x = T(d); return band((rng.random(len(x)) > .9996) * noise(x) * 30, 600, 6000) + band(noise(x), 80, 400) * .25
def step():
    x = T(.22); return band(noise(x), 900, 3800) * np.sin(np.pi * x / .22) ** .5 * (1 + np.sign(np.sin(2 * np.pi * 45 * x))) * .5
def growl(d, f=48.):
    x = T(d); return band(tone(np.full(len(x), f) * (1 + .12 * np.sin(2 * np.pi * 2.3 * x)), [1 / (k + 1) ** .5 for k in range(24)]) * (1 + .8 * np.sin(2 * np.pi * 23 * x)), 60, 800) * np.sin(np.pi * x / d) ** .6
def moan(d, f0):
    x = T(d); p = x / d; return (tone(f0 * np.interp(p, [0, .25, .7, 1], [.7, 1.1, 1, .6]) * (1 + .015 * np.sin(2 * np.pi * 4.5 * x)), [1, .7, .45, .3, .15]) + band(noise(x), 300, 1400) * .4) * np.sin(np.pi * p) ** .7 / 2
def drum():
    x = T(1.); return np.sin(2 * np.pi * np.cumsum(55 + 50 * np.exp(-x * 25)) / SR) * np.exp(-x * 5)
put(growl(1.8), .1, .16, .4); put(hit(), S("name", -.03), .6, .5); put(crack(), S("name"), .2, .8)
for i in range(9): put(step(), S("start", -.2) + i * .52, .14, .2)
for i, f in enumerate([440, 523, 659, 587, 523, 440, 392]): put(bell(f, 2), S("start", -.1) + i * .62, .04, 1.2)
put(crackle(S("d30") - S("d10")), S("d10", -.2), .35, .1); put(drum(), S("d10", -.05), .4, .5); put(drum(), S("d20", -.05), .45, .5); put(drum(), S("d30", -.05), .55, .6)
for a in (1.2, 1.9, 2.5, 3.0): put(beat(), S("d30", a), .5, .2)
put(riser(1.6), S("d30", 1.2), .06, .5); q = E("act", -.7); put(hit(1.8), q, .45, .8)
while_t = S("ice", -.1)
while while_t < S("ice", 1.9): put(beat(), while_t, .6, .2); while_t += .87
for a in (1.3, 1.7, 2.0): put(crack(.35), S("ice", a), .12, .6)
put(crack(.9), E("ice", .04), .5, 1); put(hit(1.8), E("ice", .05), .4, .5)
put(riser(1.6), S("taller", .1), .07, .5)
for a in (.4, .75, 1.05, 1.3, 1.5): put(crack(.3), S("taller", a), .22, .5)
put(growl(2.2, 42.), S("taller", 1.5), .2, .5)
for a in (S("eat", 1.35), E("eat", -.55)): put(hit(1.6), a, .5, .5); put(drum(), a, .5, .4)
put(growl(1.8, 38.), S("curse", 1.8), .16, .4)
put(moan(3.2, 190), S("never", 1.2), .2, 1.4); put(moan(2.4, 142), S("never", 1.6), .1, 1.4)
for i in range(3): put(step(), S("voice", .3) + i * .52, .11, .3)
for i, f in enumerate([659, 784, 659, 523]): put(bell(f, 2.2), S("voice", -.1) + i * .75, .05, 1.6)     # the sweet, wrong lullaby
subprocess.run(["pico2wave", "-l", "en-US", "-w", OUT / "call.wav", "Hello? Come here."], check=True)     # a loved one, far off in the trees
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", OUT / "call.wav", "-ar", str(SR), "-ac", "1", OUT / "call44.wav"], check=True)
c, _ = sf.read(OUT / "call44.wav"); put(band(c / np.abs(c).max(), 400, 2600), S("trick", -.15) + 1.0, .10, 2.2); put(band(c / np.abs(c).max(), 400, 2600), E("voice", .02), .16, 2.0)
put(crackle(S("camp") - S("fire")), S("fire", -.3), .7, .2); put(moan(1.4, 230), S("fire", .5), .1, .9)
for i in range(6): x = T(.25); put(np.sin(2 * np.pi * np.cumsum(1500 - 2200 * x) / SR) * np.exp(-x * 22), S("melt", .2) + i * .4, .09, 1)
put(crackle(S("look") - S("camp") + 1.5), S("camp", -.2), .25, .1); put(growl(2.6, 44.), S("camp", .6), .1, .4)
for a in (.5, 1.2, 1.8): put(beat(), S("look", a), .55, .2)
put(growl(1.7), S("smile", -.1), .15, .4); q2 = E("soon", -1.0); put(riser(1.0), q2 - .9, .055, .5); put(hit(), q2, .6, .5); put(crack(.9), q2 + .2, .35, 1)
gust = wind(END); gust /= np.abs(gust).max()
# LEVELS
w = np.ones(N)
for a, b, v in [(0, S("start", -.3), .8), (S("start", -.3), S("winter", -.3), .35), (S("winter", -.3), S("d10", -.3), 1.3), (S("d10", -.3), S("act", -.35), .3), (S("ice", -.3), S("taller", -.3), .12), (S("fire", -.3), S("camp", -.3), .25)]: w[int(a * SR):int(b * SR)] = v
w = np.convolve(w, np.ones(4001) / 4001, "same"); fx += gust * w * .22
level(q, S("ice", -.3), .05); crickets = 0
