"""The Lamp. Runs inside sound.py. A cold shimmer that is there whenever a lamp is lit, and gone when it breaks. Voice clean-up as in Two Mums."""
exec((STORY.parent / "abukees" / "effects.py").read_text().split("def steps(")[0].replace('"why"', '"last"'))
D = 146.8; HIJ = [1, 16 / 15, 5 / 4, 4 / 3, 3 / 2, 8 / 5, 16 / 9, 2]
def tune(at, notes, gap=.5, v=.1):
    for i, k in enumerate(notes): put(pluck(D * HIJ[k]), at + i * gap, v, .9)
def shimmer(d):                                        # what the lamp sounds like
    x = T(d); return sum(np.sin(2 * np.pi * f * x + 2 * np.sin(2 * np.pi * (.3 + .1 * i) * x)) * (.6 + .4 * np.sin(2 * np.pi * (.7 + .23 * i) * x)) for i, f in enumerate((587, 880, 932, 1174))) / 4 * np.minimum(x * 1.5, 1) * np.minimum((d - x) * 3, 1)
def drone(d, f):
    x = T(d); return (np.sin(2 * np.pi * f * x) + .6 * np.sin(2 * np.pi * f * 1.06 * x) + .3 * np.sin(2 * np.pi * f * 2.01 * x)) * np.minimum(x * .8, 1) * np.minimum((d - x) * 2, 1)
def pad(d, fs):
    x = T(d); return sum(np.sin(2 * np.pi * f * x + i) + .3 * np.sin(4 * np.pi * f * x) for i, f in enumerate(fs)) / len(fs) * np.minimum(x * .9, 1) * np.minimum((d - x) * 1.2, 1)
def whoosh(d):
    x = T(d); return band(noise(x), 300, 2800) * np.sin(np.pi * x / d) ** 2
def tick():
    x = T(.06); return (np.sin(2 * np.pi * 1700 * x) + band(noise(x), 1500, 5000)) * np.exp(-x * 90)
def ping(f):
    x = T(1.2); return (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 2.76 * x)) * np.exp(-x * 5)
H = S("smash", .12)
put(shimmer(H), 0, .05, .5); put(boom(), 0, .7, .5); put(pluck(D / 2, 4), 0, .3, 1.); tune(.1, [4, 5, 4, 2, 1, 0], .4)
put(whoosh(1.2), S("jinn", -.35), .2, .7); put(boom(), S("jinn", .3), .5, .5)
for i in range(3): put(ping(880 * (1, 1.189, 1.335)[i]), S("jinn", 1.1 + i * .4), .09, .6)
k = S("cost", -.1)
while k < S("dad", -.4): put(tick(), k, .16, .3); k += .42
tune(S("dad", -.3), [2, 1, 0], .6, .09); put(boom(), S("thirty", -.28), .8, .6); put(pluck(D / 2, 4), S("thirty", -.28), .3, 1.)
put(drone(S("noor") - S("dinner", -.35), 55), S("dinner", -.35), .06, .4); put(clink(.3), S("dinner", 1.6), .08, .5); put(clink(.3), S("dinner", 2.9), .06, .5)
tune(S("noor", -.2), [7, 5, 4, 5], .45, .08); put(whoosh(1.), S("name", -.3), .14, .8)
for i in range(4): put(ping(D * 4 * HIJ[(0, 2, 4, 7)[i]]), S("name", .1 + i * .16), .07, .8)
for i in range(4): put(bell(196, 3.5), S("white", -.75 + i * .75), .08, 1.6)
put(riser(1.1), S("white", .4), .05, .5); put(boom(), S("white", 1.4), .8, .6); put(hit(1.8), S("white", 1.4), .16, .8)
k = S("ran", -.3)
while k < S("more", -.3): put(foot(), k, .6, .25); put(beat(), k, .3, .1); k += .24
put(drone(H - S("ran", -.3), 58), S("ran", -.3), .1, .3); put(breath(1.4), S("more", .9), .18, .9)
for i in range(4): put(beat(), S("more", -.1 + i * .6), .5, .2)
put(whoosh(.6), H - .55, .3, .4); put(boom(), H, 1., .6); put(hit(2.2), H, .3, .8)
for i in range(16): put(ping(900 + 190 * ((i * 7) % 11)), H + .02 + .07 * i ** 1.15, .1 * .87 ** i, .5)
put(scrape(1.3), H + .05, .2, .8)
put(pad(S("yours", -.4) - S("up", -.5), [D, D * 1.26, D * 1.5, D * 2]), S("up", -.5), .1, .7); tune(S("up", 0), [0, 2, 4, 7], .6, .1)
put(boom(), S("yours", -.45), .8, .5); put(shimmer(END - S("yours", -.4)), S("yours", -.4), .06, .5); put(drone(END - S("yours", -.4), 55), S("yours", -.4), .08, .4)
put(boom(), S("hand", .6), .6, .5); put(whoosh(1.), S("hand", .1), .1, .6); put(breath(1.), S("last", -.6), .15, .9); put(riser(1.1), END - 1.15, .06, .4); put(whoosh(1.), END - 1., .16, .3)
# LEVELS
level(S("thirty", -.6), S("thirty", -.3), .15); level(H - .12, H, .1); level(H + 1.5, S("up", -.55), .25); level(S("yours", -.7), S("yours", -.45), .1)
if any(OUT.glob("voice_*.wav")): vox[:] = dry + .22 * band(dry, 90, 260); a = int(S("last", -.1) * SR); vox[a:] = vox[a:] * .9 + wh[a:] * .5
