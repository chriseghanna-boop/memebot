import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100;D=18;N=SR*D;r=np.random.default_rng(5);t=np.arange(N)/SR
band=lambda x,a,b:sosfilt(butter(2,[a,b],"band",fs=SR,output="sos"),x)
L=np.zeros((2,N+SR*6))
def put(x,at,v,pan=0):
    i=int(at*SR);
    for c in(0,1):L[c,i:i+len(x)]+=x[:L.shape[1]-i]*v*(1+(pan if c else -pan))**.5
# fire: low breath plus random crackles
b=band(r.standard_normal(N),60,420);put(b*(1+.35*np.interp(t,np.arange(0,D+1,.25),r.uniform(-1,1,D*4+4)))/b.std(),0,.022)
for _ in range(210):
    n=int(SR*r.uniform(.004,.03));c=band(r.standard_normal(n+200),r.uniform(700,2500),r.uniform(4000,9000))*np.exp(-np.arange(n+200)/n*4);put(c/abs(c).max(),r.uniform(0,D-.1),.09*r.random()**2.6+.006,r.uniform(-.1,.5))
# lake and crickets
for p in(-.7,.7):
    w=band(r.standard_normal(N),250,1100);put(w/w.std()*(.5+.5*np.sin(2*np.pi*.21*t+p*3))**2,0,.007,p)
for f,p,q in((4150,-.7,.0),(4480,.8,.4)):
    e=(np.sin(2*np.pi*17*t+q)>.1)*(np.sin(2*np.pi*.85*t+q*5)>.1);e=np.convolve(e,np.ones(200)/200,"same");put(np.sin(2*np.pi*f*t)*e,0,.0045,p)
# music: soft plucked strings over a warm low chord (own tune, D dorian)
hz=lambda m:440*2**((m-69)/12)
def pluck(f,d=3.2,s=.5):
    n=int(SR/f);b=np.convolve(r.uniform(-1,1,n),np.ones(9)/9,"same");o=np.zeros(int(SR*d));
    for i in range(0,len(o),n):
        k=min(n,len(o)-i);o[i:i+k]=b[:k];b=.9965*(s*b+(1-s)*np.roll(b,1))
    return o/abs(o).max()*np.minimum(1,np.arange(len(o))/90)*np.linspace(1,0,len(o))**1.3
def pad(ms,d):
    x=np.arange(int(SR*d))/SR;e=np.sin(np.pi*np.clip(x/d,0,1))**.7;return sum(np.sin(2*np.pi*hz(m)*q*x+3*r.random())*a for m in ms for q,a in((1,1),(1.003,.7),(2,.16)))*e/len(ms)
for i,ms in enumerate(([38,45,57,65],[36,43,55,64],[34,46,53,62],[38,45,57,62])):put(pad(ms,5.6),i*4.3-.0,.055)
T=[(0.6,62),(1.2,69),(1.8,74),(2.4,77),(3.0,76),(3.6,74),(4.9,60),(5.5,67),(6.1,72),(6.7,76),(7.3,74),(7.9,72),(9.2,58),(9.8,65),(10.4,70),(11.0,74),(11.6,72),(12.2,69),(13.4,62),(14.0,69),(14.6,74),(15.4,77),(16.2,81)]
for a,m in T:put(pluck(hz(m)),a+r.uniform(-.015,.015),.16 if m<66 else .13,(m-70)/30)
rv=r.standard_normal((2,int(SR*2.6)))*np.exp(-np.arange(int(SR*2.6))/SR*2.3)
from scipy.signal import fftconvolve
o=np.stack([L[c]+.022*fftconvolve(L[c],rv[c])[:L.shape[1]] for c in(0,1)])[:,:N]
o*=np.minimum(1,t/1)*np.minimum(1,(D-t)/1.6);o=np.tanh(o/abs(o).max()*1.4)*.72
wavfile.write(__import__("sys").argv[1],SR,(o.T*32767).astype(np.int16))
