"""Two mums. Runs inside sound.py. A ticking hall clock, and as little else as possible. Voice and instruments come from Abu Kees."""
exec((STORY.parent / "abukees" / "effects.py").read_text().split("def steps(")[0].replace('"why"', '"work"'))
D = 146.8; HIJ = [1, 16 / 15, 5 / 4, 4 / 3, 3 / 2, 8 / 5, 16 / 9, 2]
def tune(at, notes, gap=.75, v=.1):
    for i, k in enumerate(notes): put(pluck(D * HIJ[k]), at + i * gap, v, .9)
def tick(f):
    x = T(.06); return (np.sin(2 * np.pi * f * x) + band(noise(x), 1500, 5000)) * np.exp(-x * 90)
def buzz(d):
    x = T(d); return (np.sign(np.sin(2 * np.pi * 155 * x)) * .5 + np.sin(2 * np.pi * 78 * x)) * np.minimum(x * 40, 1) * np.minimum((d - x) * 40, 1)
def click():
    x = T(.09); return band(noise(x), 700, 6000) * np.exp(-x * 70)
def drone(d, f):
    x = T(d); return (np.sin(2 * np.pi * f * x) + .6 * np.sin(2 * np.pi * f * 1.06 * x) + .3 * np.sin(2 * np.pi * f * 2.01 * x)) * np.minimum(x * .8, 1) * np.minimum((d - x) * 2, 1)
out = S("dark", 1.0)
k = .1
while k < out: put(tick(1900 if int(k * 2) % 2 else 1500), k, .1, .3); k += .5
put(boom(), 0, .75, .5); put(pluck(D / 2, 4), 0, .3, 1.); put(drone(S("legend"), 55), 0, .05, .3)
put(boom(), S("fake", .75), .6, .5); put(breath(.9), E("fake", -.3), .12, .8)
for i in range(3): put(beat(), S("pick", -.1 + i * .6), .5, .2)
tune(S("legend", -.1), [4, 5, 4, 2, 1, 0], .5, .11); put(foot(), S("legend", .5), .4, .5); put(foot(), S("legend", 1.2), .4, .5); put(riser(1.), E("legend", -1.1), .06, .7)
for i, a in enumerate((0, .3, .62)): put(pluck(D * [1, 16 / 15, 5 / 4][i], 2), S("face") + a * (E("face") - S("face")), .18, .8)
put(riser(.8), E("face", -.6), .06, .6); put(boom(), S("feet", .9), .55, .5); put(drone(S("dark") - S("ask"), 58), S("ask"), .06, .3)
put(boom(), S("both", -.05), .45, .5); put(breath(1.), E("both", 0), .14, .8)
for i in range(4): put(click(), S("dark", .05 + i * .2 + .03 * (i % 2)), .2, .3)
put(click(), out, .5, .4); put(boom(), out, .6, .5)
put(click(), S("torch", -.25), .4, .3); put(creak(1.), S("torch", .7), .06, .5); put(riser(1.1), S("hoof", -.75), .06, .5)
put(boom(), S("hoof", .35), .95, .6); put(hit(1.8), S("hoof", .35), .24, .7); put(foot(), S("hoof", .37), .6, .4); put(foot(), S("hoof", .6), .6, .4)
for i in range(5): put(foot(), S("run", -.3 + i * .22), .4, .3)
for i in range(3): put(beat(), S("run", 1.0 + i * .72), .55, .2)
put(boom(), E("down", -.05), 1., .6); put(hit(2.), E("down", -.05), .28, .8); put(foot(), E("down", .3), .7, .4); put(foot(), E("down", .55), .7, .4)
put(buzz(.4), S("phone", -.4), .16, .1); put(buzz(.4), S("phone", .15), .13, .1); put(buzz(.3), S("work", -.25), .13, .1)
put(drone(END - S("phone"), 52), S("phone"), .08, .4); put(riser(1.4), E("work", -.8), .08, .5)
# LEVELS
level(out, S("torch", -.25), .1); level(S("hoof", -.3), S("hoof", .35), .3); level(E("down", -.3), E("down", -.05), .1); level(E("run", -.05), S("down"), .3)
if any(OUT.glob("voice_*.wav")):                       # a real voice needs far less treatment than the stand-in
    body = dry + .25 * band(dry, 90, 260); vox[:] = body + wh * .12; a = int(S("work", -.1) * SR); vox[a:] = body[a:] * .8 + wh[a:] * .6
