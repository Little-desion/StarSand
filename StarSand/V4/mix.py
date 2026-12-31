"""A short release of the original V3 score, with synchronised water foley."""
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy import signal
from scipy.ndimage import maximum_filter1d,uniform_filter1d
rng=np.random.default_rng(3103)
R=48000
frames=R*18
def stem(name):
    a,sr=sf.read("../V3/render/"+name+".wav",frames=frames)
    assert sr==R
    return a
music=stem('Score')
old=stem('Foley')
water=np.zeros_like(music)
t=np.arange(frames)/R
def S(a,b,x):
    x=np.clip((x-a)/(b-a),0,1)
    return x*x*(3.-2.*x)
def pour(z,pos,pan,level):
    i=int(pos*R)
    water[i:i+len(z)]+=z[:,None]*level*np.sqrt(np.array([1.-pan,1.+pan]))
def pop(position,freq,level,pan=0,rate=38,duration=.38):
    a=np.arange(int(R*duration))/R
    factor=.245 if rate>40 else .47
    ph=2*np.pi*freq*(a+factor*(a-.037*(1.-np.exp(-a/.037))))
    tone=(np.sin(ph)+.191*np.sin(2.026*ph)+.046*np.sin(3.14*ph))*np.exp(-a*rate)
    y=tone*S(0.,.0014,a)*(1.-S(.76*duration,duration,a))
    pour(y,position,pan,level)
def filtered(n,lo,hi):
    y=signal.sosfilt(signal.butter(3,(lo,hi),fs=R,output='sos',btype='bandpass'),rng.normal(size=n))
    return y/(1.e-6+y.std())
def hiss(at,span,lo,hi,level,pan,slope):
    x=np.arange(int(span*R))/R
    gain=np.sin(np.pi*x/span)**slope
    pour(filtered(len(x),lo,hi)*gain,at,pan,level)
pop(5.385,392,.178,.16,17,.66)
pop(5.417,919,.066,-.05,22)
pop(5.541,578,.067,.19,30)
pop(5.733,853,.034,-.13,22)
for side in [-1,1]:
    hiss(5.25,.67,440,3820,.013,side*.57,1.66)
    hiss(8.42+side*.16,3.47,970,9417,.018,side*.78,2.22)
    hiss(9.14+side*.12,1.75,153,2397,.021,side*.69,2.55)
    hiss(13.49,4.57-.08,172,2869,.0085,side*.69,1.17)
for i in range(199):
    a=rng.triangular(8.56,9.95,11.91)
    pop(a,rng.uniform(1150,5643),rng.uniform(.004,.029),rng.uniform(-.9,.9),rng.uniform(110,460),.085)
# Leaving the rim. The low splash and the residual sizzle both stem from the single landing.
pop(15.792,1867,.018,-.07,83)
for side in [-1,1]:
    hiss(16.131,.108,1324,7200,.020,.35*side,1.11)
    hiss(16.191,.491,2670,10982,.008,.53*side,1.33)
pop(16.143,384,.21,.0,23)
pop(16.176,796,.122,-.14,29)
pop(16.228,1321,.049,.24,41)
pop(16.311,1021,.036,-.23,32)
pop(16.37,1879,.018,-.33,73)
pop(16.534,2610,.011,.23,81)
for i in range(2):
    a=np.arange(int(.94*R))/R
    ir=filtered(len(a),300,7100)*S(0,.062,a)*np.exp(-a*7.6)
    ir/=np.linalg.norm(ir)
    ir[int(.087*R)]-=.24
    ir[int(.151*R)]+=.39
    water[:,i]+=.33*signal.fftconvolve(water[:,1-i],ir)[:frames]
music*=((1.-.145*S(13.16,15.27,t))*(1.-.59*S(15.619,16.12,t)+.28*S(16.39,16.96,t))*(1.-S(16.72,17.986,t))*(1.-.23*S(5.04,5.39,t)+.23*S(5.54,6.31,t)))[:,None]
fx=(old*(1.-.67*S(17.33,17.59,t))[:,None]+water)*(1.-S(17.42,17.974,t))[:,None]
meter=pyln.Meter(R)
gain=10**((-14.-meter.integrated_loudness(music+fx))/20)
peak=np.max(abs(music+fx),axis=1)*gain
lim=uniform_filter1d(np.minimum(1.,.802/(maximum_filter1d(peak,2352)+1.e-7)),882)
music*=(lim*gain)[:,None]
fx*=(lim*gain)[:,None]
for name,bus in [('Score',music),('Foley',fx),('Soundtrack',music+fx)]:
    sf.write("render/"+name+".wav",bus,R,subtype='PCM_24')
    print(name,round(meter.integrated_loudness(bus),2),'LUFS',np.max(abs(bus)).round(3),'peak')
