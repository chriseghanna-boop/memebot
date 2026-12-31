# Sound for the test hit: python sound.py OUT.wav   (all made from scratch: no recordings, no voices)
import numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;D=15.8;N=int(SR*D);r=np.random.default_rng(7);t=np.arange(N)/SR
def flt(x,a,b=None,kind="band"):return sosfilt(butter(2,[a,b] if kind=="band" else a,kind,fs=SR,output="sos"),x)
nz=lambda d:r.standard_normal(int(SR*d));T=lambda d:np.arange(int(SR*d))/SR;un=lambda x:x/(abs(x).max()+1e-9)
L=np.zeros((2,N+SR*8));DRY=np.zeros_like(L)
def put(x,at,v,pan=0,bus=None):
    i=int(at*SR);B=L if bus is None else bus
    for c in(0,1):B[c,i:i+len(x)]+=x[:B.shape[1]-i]*v*(1+(pan if c else -pan))**.5
env=lambda x,p:np.interp(x,[q[0] for q in p],[q[1] for q in p])
HIT=8.72;OP=8.92;LAND=OP+1.85
# fire all the way through, silent while time stands still
g=env(t,[(0,1),(7.2,1),(7.35,.12),(8.5,.12),(8.7,0),(10.6,0),(11.6,1),(D,1)])
b=flt(nz(D),60,420)[:N];put(b/b.std()*g,0,.02,.1,DRY)
for _ in range(230):
    a=r.uniform(0,D-.1);n=int(SR*r.uniform(.004,.03))+200;c=flt(r.standard_normal(n),r.uniform(700,2500),r.uniform(4000,9000))*np.exp(-np.arange(n)/n*4);put(un(c),a,(.09*r.random()**2.6+.006)*np.interp(a,t,g),r.uniform(-.1,.5),DRY)
# giant gets up: deep rumble, water pouring, stone grinding
x=T(4.4);e=env(x,[(0,.7),(.5,1),(2.2,.8),(4.4,0)]);put(un(flt(nz(4.4),25,95))*e,0,.62)
w=flt(nz(2.6),500,3800);put(un(w)*env(T(2.6),[(0,.5),(.5,1),(2.6,0)]),0,.15)
for a in np.arange(.1,2.2,.21):n=.16;put(un(flt(nz(n),110,520))*np.exp(-T(n)*16),a+r.uniform(-.05,.05),.22,r.uniform(-.5,.5))
def horn(ms,d,v,at):
    x=T(d);o=sum(sum(np.sin(2*np.pi*440*2**((m-69)/12)*k*x*(1+.002*j))/k**1.25 for k in range(1,9))*1 for m in ms for j in(-1,1));put(un(o)*env(x,[(0,0),(.12,1),(d*.6,.75),(d,0)]),at,v)
horn([26,33,38],2.3,.26,.1);horn([25,32,37],1.9,.28,2.35)
# the giant speaks: three growls you feel more than hear
def growl(d,f0,vw):
    x=T(d);f=f0*(1+.05*np.sin(2*np.pi*5*x))*np.linspace(1.1,.85,len(x));ph=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(k*ph)/k**.6 for k in range(1,34))*(1+.45*np.sin(2*np.pi*27*x));o=sum(flt(s,a*.8,a*1.25)*q for a,q in vw)+.25*flt(nz(d)[:len(x)],120,900)*abs(s)/9
    return un(np.tanh(un(o)*2.4))*env(x,[(0,0),(.04,1),(d*.7,.8),(d,0)])
for a,d,f,vw in((2.68,.42,52,((420,1),(800,.6),(2200,.25))),(3.08,.42,50,((700,1),(1150,.6),(2400,.2))),(3.48,.62,46,((360,1),(900,.6),(2100,.2)))):put(growl(d,f,vw),a,.62)
# Bram: quiet snore, then a tiny plucked note on each word
def snore(at,d,v):x=T(d);f=np.cumsum(70+8*np.sin(2*np.pi*22*x))/SR;put(un(flt(np.sign(np.sin(2*np.pi*f))*.6+nz(d)[:len(x)]*.5,180,900))*np.sin(np.pi*x/d)**2,at,v)
snore(4.12,.55,.075)
hz=lambda m:440*2**((m-69)/12)
def pluck(f,d=2.6,s=.5):
    n=int(SR/f);b=np.convolve(r.uniform(-1,1,n),np.ones(9)/9,"same");o=np.zeros(int(SR*d))
    for i in range(0,len(o),n):k=min(n,len(o)-i);o[i:i+k]=b[:k];b=.9965*(s*b+(1-s)*np.roll(b,1))
    return un(o)*np.minimum(1,np.arange(len(o))/90)*np.linspace(1,0,len(o))**1.3
for a,m in((4.70,62),(4.86,50),(5.16,53),(5.52,55),(5.76,50)):put(pluck(hz(m)),a,.30)
# the fist: rising roar of air
x=T(1.15);s=nz(1.15);o=sum(flt(s,a,a*2)*env(x,[(0,0),(q,0),(min(q+.3,1.1),1),(1.15,1)]) for a,q in((60,0),(200,.2),(600,.45),(1400,.7)));put(un(o)*(x/1.15)**1.6,6.25,.62);horn([24,31,36,37],1.15,.32,6.25)
# time slows: two heartbeats, a held breath
for a in(7.36,7.52,8.12,8.26):x=T(.3);put(np.sin(2*np.pi*(48*x+16*(1-np.exp(-x*30))/30))*np.exp(-x*14),a,.55)
x=T(1.3);put(np.sin(2*np.pi*38*x)*env(x,[(0,0),(.2,1),(1.2,1),(1.3,0)]),7.3,.16)
# flick: one small clean ting
x=T(1.4);put(sum(np.sin(2*np.pi*f*x)*np.exp(-x*q)*v for f,q,v in((2093,4,1),(5650,7,.5),(8900,11,.3),(3140,5,.3))),7.72,.10,.2)
x=T(.95);put(un(flt(nz(.95),900,7000))*(x/.95)**4,7.75,.26)
# hit: crack, then a beat of nothing, then everything
x=T(.17);put(un(nz(.17))*np.exp(-x*42),HIT,.72,0,DRY)
x=T(3.4);put(np.tanh(2.2*np.sin(2*np.pi*(30*x+62*(1-np.exp(-x*7))/7)))*np.exp(-x*1.25),OP,.95,0,DRY)
s=nz(3.6);x=T(3.6);put(un(flt(s,40,900))*np.exp(-x*1.9),OP,.85);put(un(flt(s,900,9000))*np.exp(-x*4.2),OP,.42)
w=flt(nz(2.4),300,2600);x=T(2.4);put(un(w)*env(x,[(0,0),(.25,1),(2.4,0)]),OP+.1,.32,-.4);w=flt(nz(2.4),300,2600);put(un(w)*env(x,[(0,0),(.35,1),(2.4,0)]),OP+.15,.32,.4)
for _ in range(26):n=r.uniform(.05,.18);put(un(flt(nz(n),90,1200))*np.exp(-T(n)*22),OP+r.uniform(.4,2.2),.20*r.random(),r.uniform(-.8,.8))
x=T(1.7);f=np.linspace(92,48,len(x));put(growl(1.7,60,((520,1),(900,.6)))*np.linspace(1,.2,len(x)),OP+.25,.24)
x=T(2.0);put(np.sin(2*np.pi*(34*x+30*(1-np.exp(-x*9))/9))*np.exp(-x*2.2),LAND,.8);put(un(flt(nz(2.6),180,3200))*env(T(2.6),[(0,0),(.12,1),(2.6,0)])**1.3,LAND,.5)
# gold: warm chord, little tune, birds
def pad(ms,d):
    x=T(d);e=np.sin(np.pi*np.clip(x/d,0,1))**.6;return sum(np.sin(2*np.pi*hz(m)*q*x+3*r.random())*a for m in ms for q,a in((1,1),(1.003,.7),(2,.2)))*e/len(ms)
put(pad([38,50,57,62,66],4.6),11.3,.17)
for a,m in((11.75,62),(12.05,66),(12.35,69),(12.65,74),(13.05,78),(13.45,76)):put(pluck(hz(m)),a,.20,(m-70)/30)
for a,f in((12.0,3900),(12.12,4300),(12.9,3700),(13.02,4100),(13.14,3800),(15.1,4000),(15.2,4400)):x=T(.09);put(np.sin(2*np.pi*(f*x+260*np.sin(2*np.pi*14*x)/14))*np.sin(np.pi*x/.09),a,.022,.6)
# fish lands: whistle down, slap, sizzle, "perfect."
x=T(.45);put(np.sin(2*np.pi*np.cumsum(np.linspace(1500,520,len(x)))/SR)*env(x,[(0,0),(.05,1),(.45,.6)]),13.5,.045)
x=T(.2);put(np.sin(2*np.pi*(120*x+40*(1-np.exp(-x*40))/40))*np.exp(-x*26)+.4*un(flt(nz(.2),800,5000))*np.exp(-x*50),13.95,.5)
x=T(1.5);put(un(flt(nz(1.5),3500,12000))*np.exp(-x*2.2),13.98,.055,.2)
put(pluck(hz(74)),14.35,.26);put(pluck(hz(62)),14.36,.24);put(pluck(hz(50),3),14.37,.22);snore(15.1,.6,.07)
# room, level
ir=r.standard_normal((2,int(SR*2.8)))*np.exp(-np.arange(int(SR*2.8))/SR*2.2);o=np.stack([L[c]+DRY[c]+.016*fftconvolve(L[c],ir[c])[:L.shape[1]] for c in(0,1)])[:,:N]
hush=env(t,[(0,.62),(4.0,.62),(4.2,1),(6.2,.8),(7.2,.9),(7.34,.42),(HIT-.05,.42),(HIT,1),(HIT+.05,1),(HIT+.09,.05),(OP-.004,.05),(OP,1),(D-.25,1),(D,0)]);o*=hush;o=np.tanh(o*1.25);o=o/abs(o).max()*.8
wavfile.write(sys.argv[1],SR,(o.T*32767).astype(np.int16))
