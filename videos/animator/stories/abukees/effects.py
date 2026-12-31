"""Sound for this story. Runs inside sound.py. Quiet and slow: long silences, one plucked string, the bag on stone."""
crickets = 0
# --- voice: lower, warmer, with a whisper made from the same words underneath ---
def whisper(x, n=1024, h=256):
    w = np.hanning(n); x = np.r_[x, np.zeros(n)]; out = np.zeros(len(x) + n); r = np.random.default_rng(3)
    for i in range(0, len(x) - n, h):
        m = np.abs(np.fft.rfft(x[i:i + n] * w)); m = np.convolve(m, np.ones(9) / 9, "same")          # smear the pitch away, keep the vowels
        out[i:i + n] += np.fft.irfft(m * np.exp(2j * np.pi * r.random(len(m)))) * w
    return band(out, 700, 7500)
dry = vox.copy(); wh = whisper(dry)[:N]; wh *= .5 * np.abs(dry).max() / (np.abs(wh).max() + 1e-9)
low = sosfilt(butter(2, 5200, fs=SR, output="sos"), dry) + .45 * band(dry, 90, 260)
vox[:] = low * .85 + wh * .55
a, b = int(S("why", -.1) * SR), int(E("why", .2) * SR); vox[a:b] = low[a:b] * .4 + wh[a:b] * 1.35                                                # last line: almost only the whisper
wet += wh * .25
# --- instruments ---
def pluck(f, d=2.6):                                # string like an oud
    n = int(SR / f); buf = np.random.default_rng(int(f)).normal(size=n); buf = np.convolve(np.r_[buf, buf], np.ones(6) / 6, "same")[:n]; o = np.zeros(int(SR * d))
    for i in range(0, len(o), n): k = min(n, len(o) - i); o[i:i + k] = buf[:k]; buf = .497 * (buf + np.roll(buf, 1))
    return o / np.abs(o).max()
def scrape(d):
    x = T(d); return (band(noise(x), 180, 900) + .35 * band(noise(x), 1800, 4200)) * (np.sin(np.pi * x / d) ** .7) * (.65 + .35 * np.sin(2 * np.pi * 9 * x + 2 * np.sin(2 * np.pi * 3 * x)))
def foot():
    x = T(.4); return np.sin(2 * np.pi * np.cumsum(48 + 60 * np.exp(-x * 40)) / SR) * np.exp(-x * 15) + band(noise(x), 300, 1600) * np.exp(-x * 50) * .5
def creak(d):
    x = T(d); return band(np.sign(np.sin(2 * np.pi * np.cumsum(np.interp(x, [0, d * .5, d], [38, 90, 55])) / SR)) * (1 + .4 * noise(x)), 500, 2400) * np.sin(np.pi * x / d)
def beat():
    x = T(.5); th = lambda a: np.where(x > a, np.sin(2 * np.pi * 52 * (x - a)) * np.exp(-np.clip(x - a, 0, 9) * 15), 0); return th(0) + .7 * th(.2)
def breath(d):
    x = T(d); return band(noise(x), 400, 1900) * np.sin(np.pi * x / d) ** 2
def boom():
    x = T(3); return np.sin(2 * np.pi * np.cumsum(30 + 45 * np.exp(-x * 7)) / SR) * np.exp(-x * 1.6)
def steps(a, b, gap, v):
    while a < b: put(scrape(gap * .75), a + .15, v * .8, .5); put(foot(), a, v * 1.8, .5); a += gap
D = 146.8; HIJ = [1, 16 / 15, 5 / 4, 4 / 3, 3 / 2, 8 / 5, 16 / 9, 2]        # D hijaz scale
def tune(at, notes, gap=.75, v=.1):
    for i, k in enumerate(notes): put(pluck(D * HIJ[k]), at + i * gap, v, .9)
put(boom(), 0, .6, .5); put(hit(1.6), 0, .14, .8); steps(.12, S("close", -.2), .95, .26); put(boom(), S("close", -.22), .3, .5); put(creak(1.7), S("awake", -.5), .07, .8); put(boom(), S("awake", 1.3), .4, .5); put(breath(1.2), E("awake", .1), .1, .8)
tune(S("call", -.3), [0, 2, 1, 0], .6); put(boom(), S("name", -.03), .65, .6); put(pluck(D / 2, 4), S("name"), .32, 1.); tune(E("name", .3), [4, 3, 2, 1, 0], .3, .08)
tune(S("parents"), [4, 5, 4, 2, 3, 2, 1], .72, .07); put(clink(.3), E("sleep", -.5), .08, .3); steps(E("sleep", -.35), S("walks", -.3), .6, .13)
steps(S("walks", -.2), S("open", -.35), 1.2, .24)
for i in range(4): put(foot(), S("walks", .7 + i * .62), .1, .9)
tune(S("open", .1), [0, 1, 0], 1.2, .09); put(scrape(1.3), E("open", -1.5), .3, .6); put(riser(1.3), E("open", -1.5), .03, .8); put(breath(1.5), E("open", -.6), .12, 1.)
for i in range(3): put(beat(), S("full", .2 + i * 1.1), .4, .2)
for d in (.8, 1.15, 1.4): put(scrape(.3), S("moves", d), .24, .3)
put(boom(), E("moves", -.4), .55, .5); put(breath(.8), E("moves", .1), .2, .8)
tune(S("boy"), [4, 2, 3, 4, 5, 4, 2, 1], .55, .07); put(scrape(1.4), S("boy", 2.4), .12, .9)
for i in range(4): put(bell(196, 3.5), S("window", -.2 + i * .85), .07, 1.6)          # midnight, far away
for d in (.05, .22, .38, .53): put(breath(.14), S("turn", d + .3), .13, .2)
put(boom(), S("bed", -.35), .8, .6); put(hit(2.), S("bed", -.33), .22, .8); put(pluck(D / 2, 4), S("bed", -.3), .3, 1.)
for i in range(4): put(beat(), S("bed", .3 + i * .72), .5, .2)
put(riser(1.1), E("bed", -.6), .06, .5); cut = E("bed", .5)
tune(S("morning", -.1), [7, 5, 4], .9, .07)
for i in range(6): x = T(.13); put(np.sin(2 * np.pi * np.cumsum(3100 + 700 * np.sin(2 * np.pi * 16 * x)) / SR) * np.sin(np.pi * x / .13), S("morning", .2 + .23 * (i % 3) + (i // 3) * 1.4), .02, .8)
steps(S("time", -.2), S("why", -.5), 1.05, .13); put(clink(.25), S("why", -.45), .07, .2); put(boom(), S("why", .75), .5, .6); put(breath(1.1), E("why", .05), .24, .6)
# LEVELS
level(S("awake", -.6), S("awake", .1), .3); level(cut, S("morning", -.3), 0.); level(S("morning", -.3), S("time", -.3), .25); level(S("why", -.45), S("why", .7), .15); level(E("turn", .1), S("bed", -.35), 0.)
