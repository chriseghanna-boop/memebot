"""I'm Fine. Runs inside sound.py. Sounds from The Last Egg, plus a soft tune of our own. MUSIC=0 leaves the tune out, so a song can be added in the YouTube or TikTok app."""
import os
exec((STORY.parent / "egg" / "effects.py").read_text().split("CH = [")[0])
MUSIC = os.environ.get("MUSIC", "1") != "0"
def shrink(d=.42):
    x = T(d); return (np.sin(2*np.pi*np.cumsum(880*np.exp(-x*4.2))/SR)+.3*np.sin(4*np.pi*np.cumsum(880*np.exp(-x*4.2))/SR))*np.exp(-x*4)*np.minimum(x*200, 1)
def growS(d=.5):
    x = T(d); return (np.sin(2*np.pi*np.cumsum(220*np.exp(x*3))/SR)+.3*np.sin(4*np.pi*np.cumsum(220*np.exp(x*3))/SR))*np.interp(x/d, [0, .1, .8, 1], [0, 1, .8, 0])
def bark():
    x = T(.16); return np.tanh(3*band(tone(np.interp(x, [0, .04, .16], [330, 520, 260]), [1/(k+1)**.6 for k in range(12)]), 350, 2400))*np.exp(-x*16)*np.minimum(x*200, 1)
def keys(f, d=1.6):
    x = T(d); return (np.sin(2*np.pi*f*x*(1+.0006*np.sin(2*np.pi*4*x)))+.35*np.sin(4*np.pi*f*x)*np.exp(-x*3)+.12*np.sin(12*np.pi*f*x)*np.exp(-x*9))*np.exp(-x*2.1)*np.minimum(x*150, 1)
def song(a, b, v, drums):
    q, i = 60/84/2, 0; ch = [(196, 246.9, 293.7, 370), (164.8, 246.9, 329.6, 392), (130.8, 261.6, 329.6, 493.9), (146.8, 261.6, 293.7, 440)]; me = [587, 0, 494, 0, 740, 587, 0, 0, 659, 0, 494, 0, 392, 0, 494, 0, 659, 0, 587, 494, 0, 392, 0, 0, 440, 0, 587, 0, 523, 0, 440, 0]
    while a+i*q < b-.1:
        k, c = a+i*q, ch[(i//8) % 4]
        if i % 8 in (0, 5): [put(keys(f, 2.2), k+j*.012, .05*v, .3) for j, f in enumerate(c)]
        if i % 8 in (0, 3, 6): put(bass(c[0]/2, .45), k, .1*v)
        if me[i % 32]: put(keys(me[i % 32], 1.2), k, .055*v, .4)
        if drums:
            if i % 8 in (0, 5): put(kickd(), k, .26*v)
            if i % 4 == 2: put(clap(), k, .07*v, .2)
            put(hat(), k, .035*v)
        i += 1
if MUSIC: song(0, S("worry", -.2), 1.1, True); song(S("worry", .2), S("please", -.1), .75, False); song(S("grew", .3), END, 1., True)
def sh(a, v=.2): put(shrink(), a, v, .25); put(pop(), a+.3, v*.5, .2)
def gr(a, v=.12): put(growS(), a-.08, v, .3); put(boom(.9), a+.1, v*2.4, .3)
for d in (1.05, 1.75, 2.35): sh(S("hook", d), .17)
gr(S("grow", 1.05)); gr(S("grow", 1.5))
for k in range(4): put(boom(1.1), S("nan", .25+k*.8), .42, .5)
h = E("hair", -1.0); gr(h, .14); gr(h+.4, .16)
c = S("dog")+(E("dog")-S("dog"))*.53
for d in (.25, .5, 1.1): put(bark(), c+d, .2, .3)
for k in range(12): put(pop(), c+k*.15, .05, .1)
m = S("bully")+(E("bully")-S("bully"))*.56; sh(m-.95); sh(m-.55); put(tone(np.linspace(500, 1500, int(SR*.35)), [1, .4, .2])*np.interp(T(.35), [0, .05, .3, .35], [0, 1, 1, 0]), m+1.15, .06, .4)
for k in range(8): put(pop(), m+.55+k*.06, .035, .1)
sh(E("fine1", .02), .2); a = S("small", -.12); D = (S("fine2", -.1)-a)/3
for i in range(3): sh(a+i*D+.3, .15)
sh(E("fine2", -.02), .2); put(bell(784, 2.2), S("friday", -.1), .05, .9)
for k, d in enumerate((.35, 1.3, 2.05)): gr(S("grew", d), .09); [put(bell(f, 1.6), S("grew", d+.05*j), .035, .9) for j, f in enumerate((523, 659, 784))]
put(bell(1046, 1.8), S("grew", 3.0), .05, 1.); put(bell(622, 2.), E("you", .05), .05, .9); sh(E("end", .08), .24)
# LEVELS
level(-1, END+1, 0)
