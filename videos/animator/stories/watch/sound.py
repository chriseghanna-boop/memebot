# python sound.py OUT.wav : sound for the first shot. Three knocks at 2.3, 3.35 and 4.4 seconds. All made with maths.
import sys,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;D=8;N=SR*D;r=np.random.default_rng(9);t=np.arange(N)/SR;L=np.zeros((2,N+SR*6))
def band(x,a,b):return sosfilt(butter(2,[a,b],"band",fs=SR,output="sos"),x)
def put(x,at,v,pan=0):
    i=int(at*SR)
    for c in(0,1):L[c,i:i+len(x)]+=x[:L.shape[1]-i]*v*(1+(pan if c else -pan))**.5
hz=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(SR*d))/SR
for p in(-.8,.8):                                               # wind
    w=band(r.standard_normal(N),180,700);put(w/w.std()*(.55+.45*np.sin(2*np.pi*.17*t+p*2)),0,.016,p)
for _ in range(90):                                             # torches
    n=int(SR*r.uniform(.004,.025));c=band(r.standard_normal(n+200),900,6500)*np.exp(-np.arange(n+200)/n*4);put(c/abs(c).max(),r.uniform(0,D-.1),.05*r.random()**2.4+.004,r.uniform(-.6,.6))
for i,a in enumerate((2.3,3.35,4.4)):                           # a giant fist on the gate
    x=T(1.8);b=np.sin(2*np.pi*np.cumsum(41+75*np.exp(-x*26))/SR)*np.exp(-x*3.6);k=band(r.standard_normal(len(x)),120,900)*np.exp(-x*20);wd=sum(np.sin(2*np.pi*f*x+f)*np.exp(-x*q) for f,q in((96,9),(143,12),(231,17),(318,24)))
    ch=sum(np.sin(2*np.pi*f*x)*np.exp(-x*7) for f in(1130,1710,2390,3170))*(r.random(len(x))>.4)
    put(np.tanh(1.7*(b+.9*k+.3*wd)),a,.5+.07*i);put(ch,a+.03,.006);g=band(r.standard_normal(len(x)),1500,6000)*np.exp(-x*3)*(r.random(len(x))>.985);put(g,a+.15,.16)
x=T(3.4);cr=band(np.sign(np.sin(2*np.pi*np.cumsum(38+16*np.sin(2*np.pi*.35*x)+6*np.sin(2*np.pi*2.3*x))/SR)),250,1500)*np.sin(np.pi*x/3.4)**2;put(cr,4.5,.035,.2);put(cr[::-1],.2,.014,.2)   # armour creaking as it leans
x=T(8);u=np.clip(x/8,0,1);dr=sum(np.sin(2*np.pi*hz(m)*q*x+m)*a for m,a in((26,1),(33,.6),(38,.5),(39,.0)) for q in(1,1.004))*(.25+.75*u**1.4);put(dr,0,.05)                              # low drone
x=T(3.6);e=np.clip(x/1.1,0,1)*np.clip((3.6-x)/1.4,0,1);hn=sum(np.sin(2*np.pi*hz(m)*k*x+k)/k**1.5 for m in(38,45,50.95) for k in range(1,9))*e;put(band(hn,60,900),4.4,.055)                  # far horn
for a,m in((.5,74),(1.3,77),(1.7,73),(5.5,74),(6.3,77),(6.7,73)):x=T(2.4);put(sum(np.sin(2*np.pi*hz(m)*k*x)*np.exp(-x*(2+k))*v for k,v in((1,1),(2.01,.4),(3.02,.2))),a,.035,.3)                # small bell tune
n=int(SR*2.8);rv=r.standard_normal((2,n))*np.exp(-np.arange(n)/SR*2);o=np.stack([L[c]+.018*fftconvolve(L[c],rv[c])[:L.shape[1]] for c in(0,1)])[:,:N]
o*=np.minimum(1,t/.05)*np.minimum(1,(D-t)/.5);o=np.tanh(o/abs(o).max()*1.9)*.7;wavfile.write(sys.argv[1],SR,(o.T*32767).astype(np.int16))
