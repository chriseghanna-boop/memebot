"""The Sea Disappeared. Runs inside sound.py. Water leaving, a low rumble that keeps growing, then quiet. Voice clean-up as in Two Mums."""
exec((STORY.parent / "abukees" / "effects.py").read_text().split("def steps(")[0].replace('"why"', '"next"'))
vox[:] = dry + .22 * band(dry, 90, 260) if any(OUT.glob("voice_*.wav")) else low
def surf(d, v0=.4, v1=1.):                             # waves breathing in and out
    x = T(d); return band(noise(x), 200, 2600) * (.3 + .7 * np.abs(np.sin(2 * np.pi * .13 * x)) ** 2) * np.interp(x, [0, d], [v0, v1]) * np.minimum(x * 3, 1) * np.minimum((d - x) * 3, 1)
def suck(d):                                           # the sea pulling away: hiss that falls in pitch and dies
    x = T(d); n = noise(x); p = x / d; return (band(n, 1500, 6000) * (1 - p) + band(n, 400, 1500) * p) * np.sin(np.pi * p ** .6) ** 1.3
def roar(d, a=0., b=1.):
    x = T(d); n = noise(x); return (band(n, 30, 160) * 2.2 + band(n, 160, 900) * .7) * np.interp(x, [0, d], [a, b]) ** 1.5 * np.minimum((d - x) * 5, 1)
def flap():
    x = T(.11); return band(noise(x), 500, 2600) * np.exp(-x * 45) * np.minimum(x * 200, 1)
def gull():
    x = T(.42); return tone(np.interp(x, [0, .1, .42], [1500, 2100, 1350]), [1, .5, .3]) * np.sin(np.pi * x / .42) ** 2
def bub():
    x = T(.09); return np.sin(2 * np.pi * np.cumsum(500 + 1700 * x / .09) / SR) * np.exp(-x * 30)
def pad(d, fs):                                        # soft held chord
    x = T(d); return sum(np.sin(2 * np.pi * f * x + .5 * np.sin(2 * np.pi * .2 * x + i)) + .3 * np.sin(4 * np.pi * f * x) for i, f in enumerate(fs)) / len(fs) * np.minimum(x * .9, 1) * np.minimum((d - x) * 1.2, 1)
A2, C3, D3, E3, F3, G3, A3, B3, C4, E4 = 110, 130.8, 146.8, 164.8, 174.6, 196, 220, 246.9, 261.6, 329.6
put(suck(2.3), 0, .3, .5); put(boom(), .05, .5, .5); put(gull(), 1.5, .03, 1.); put(surf(S("wrong") - 1, .2, .1), 1, .05, .2)
for i in range(9): put(flap(), S("fish", .1 + i * .21 + .05 * (i % 3)), .2, .1)
for i in range(3): put(gull(), S("fish", 2.2 + i * .6), .025, 1.2)
put(pad(S("wrong") - S("fish"), [A2, E3, C4]), S("fish"), .06, .5)
k, i = S("pick", -.1), 0
while k < S("wrong", -.35): put(clink(.1), k, .06, .1); put(beat(), k, .35, .1); k += .52; i += 1
put(boom(), S("wrong", -.33), .7, .6); put(roar(S("wave", -.4) - S("wrong"), .15, .8), S("wrong"), .17, .2); put(pad(S("wave") - S("wrong"), [A2, A2 * 1.06, E3]), S("wrong"), .08, .5); put(riser(1.6), S("wave", -2.05), .07, .5)
put(boom(), S("wave", -.42), 1., .6); put(hit(2.), S("wave", -.42), .2, .7); put(roar(S("real", -.3) - S("wave", -.45), .9, 1.), S("wave", -.45), .28, .3)
put(surf(S("scream", -.2) - S("real", -.25), .5, .5), S("real", -.25), .06, .2); put(bell(A3, 4), S("real", -.1), .1, 1.2); put(bell(C4, 4), S("real", 1.2), .07, 1.2)
put(pad(S("scream") - S("real"), [A2, C3, E3, A3]), S("real"), .07, .6)
for i in range(46): put(bub(), S("froth", .5) + i * .055 + .03 * (i % 3), .035, .3)
for i, f in enumerate((A3, C4, E4, B3, C4)): put(bell(f, 2.5), S("school", i * .8), .045, 1.)
put(boom(), S("school", 2.2), .35, .5)
k = S("scream", -.2)
while k < S("came", -.4): put(beat(), k, .5, .15); put(foot(), k + .13, .3, .2); put(foot(), k + .39, .3, .2); k += .52
put(pad(S("came") - S("scream"), [D3, F3, A3]), S("scream"), .09, .4); put(riser(1.4), S("came", -1.7), .06, .5)
put(boom(), S("came", .75), 1., .6); put(roar(S("saved", -.35) - S("came", -.2), .3, 1.), S("came", -.2), .32, .4)
put(pad(S("rule") - S("saved", -.5) + .4, [F3, A3, C4, E4]), S("saved", -.5), .11, .8); put(surf(S("rule") - S("saved", -.4), .6, .3), S("saved", -.4), .07, .3)
for i, f in enumerate((A3, C4, E4)): put(bell(f, 3), S("saved", -.2 + i * .5), .05, 1.2)
put(boom(), S("rule", -.2), .4, .5); put(pad(END - S("rule"), [A2, E3, B3]), S("rule"), .08, .5); put(surf(S("next", 1.4) - S("rule"), .3, .5), S("rule"), .06, .2)
put(suck(1.7), END - 1.75, .16, .4); put(riser(1.), END - 1.05, .04, .4)
# LEVELS
level(S("wave", -.75), S("wave", -.43), .15); level(S("saved", -.6), S("saved", -.35), .3)
