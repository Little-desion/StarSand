"""A short release of the original V3 score, with dry impacts carried into the surf."""
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy import signal
from scipy.ndimage import maximum_filter1d,uniform_filter1d
rng=np.random.default_rng(3103)
R=48000
frames=R*74
music,sr=sf.read('../V9/render/Score.wav')
old,sr=sf.read('../V9/render/Foley.wav')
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
# In the first pass the upper harmonic flares. Later the sound narrows to sand.
def whoosh(at,span,level,rate,pan):
    a=np.arange(int(span*R))/R
    b=(a/span-.5)*2.
    air1=filtered(len(a),rate,rate*9)
    air2=filtered(len(a),rate*.39,rate*2.46)
    w=np.pi*2*(rate*1.44*a+.51*rate*span*np.log(np.cosh(2.5*b))*(-.2))
    near=np.maximum(.0,1.-b*b)**3
    burn=np.tanh(air1*.51+air2*.73)*near
    y=(burn*.91+.133*np.sin(w)*near**2)*level
    k=np.tanh(2.16*b)*pan
    i=int((at-span*.5)*R)
    water[i:i+len(a)]+=y[:,None]*np.column_stack([np.sqrt(1.-k),np.sqrt(1.+k)])
def contact(when,mass,color,pan,impact):
    n0=int(R*.044)
    a=np.arange(n0)/R
    f=(1440.+4795.*color)*(.79+.21*impact)
    s=2*np.pi*f*a
    grain=np.sin(s)+.57*np.sin(1.39*s+.4)+.22*np.sin(1.815*s+.17)
    grain=.36*grain*np.exp(-(246.+143.*color)*a)
    scrape=rng.normal(size=n0)
    scrape=signal.lfilter([.35,.47,.09],[1,-.23],scrape)
    grain+=scrape*np.exp(-a*492.)*.83+np.sin(s*.316)*np.exp(-a*316.)*.68
    grain*=S(0,.000196,a)*(1.-S(.037,.043,a))
    pour(grain,when,pan,mass)
# Retain the original score and the bed of each unchanged scene.
bed=old.copy()
bed*=(1.-.78*S(10.4,12.52,t)+.78*S(17.05,20.61,t))[:,None]
bed*=(1.-.70*S(39.16,41.54,t)+.70*S(46.16,49.96,t))[:,None]
def shift(start,end,now,vol,fade):
    a,b,i=map(lambda v:round(v*R),[start,end,now])
    x=np.arange(b-a)/R
    y=old[a:b]*(vol*S(0,fade,x)*(1-S(end-start-fade,end-start,x)))[:,None]
    bed[i:i+len(x)]+=y
shift(41.3,45.3,47.18,.86,.72)
shift(15.67,16.95,49.46,.72,.185)
# Flight just into and out of the threshold.
for hit in [(11.817,2.54,.022,114,-.48),(13.211,1.717,.082,77,.86),(14.288,1.133,.028,521,-.57),(15.742,2.143,.052,164,-.82),(17.42,2.99,.043,271,.63),(20.66,1.78,.042,72,-.6),(24.81,2.39,.039,96,.77),(26.30,1.12,.086,57,-.31),(30.37,2.21,.046,116,.61),(37.29,.843,.081,73,-.44),(38.08,1.19,.056,137,.53),(40.49,1.78,.075,122,-.53),(42.18,1.76,.034,294,-.71),(50.78,1.91,.041,133,-.48),(58.42,1.41,.035,93,.72),(61.22,2.75,.019,124,.36),(70.77,1.62,.078,142,-.37),(72.6,2.55,.051,101,.81)]:
    whoosh(*hit)
for side in [-1,1]:
    hiss(12.73+side*.052,1.45,1431,8806,.011,side*.83,1.23)
    hiss(35.92+.11*side,4.52,1137,10764,.013,.76*side,1.91)
    hiss(37.28+.043*side,.83,442,4953,.012,.69*side,2.13)
    hiss(44.65+.11*side,2.48,915,11492,.011,.81*side,2.03)
    hiss(48.44+.15*side,2.17,2651,11351,.012,.69*side,2.55)
    hiss(70.24+.043*side,2.47,1671,11692,.012,.72*side,1.32)
for t0,vol,pan in [(9.073,.19,-.081),(9.164,.082,.133),(44.84,.144,.03),(45.198,.081,.078),(46.031,.111,.143),(46.297,.047,.156),(47.064,.056,.13),(47.364,.037,.21),(50.883,.089,-.167)]:
    contact(t0,vol,.34,pan,.81)
    pop(t0+.0013,746,vol*.4,pan,154,.063)
    for h in range(int(vol*276)):
        contact(t0+rng.exponential(.061),rng.uniform(.034,.19)*vol,rng.random(),pan+rng.uniform(-.3,.3),.92)
for tm in [13.773,14.659,16.17,16.31,17.19,17.76,18.83,19.2,21.31]:
    contact(tm,rng.uniform(.033,.081),rng.random(),rng.uniform(-.89,.89),.79)
for i in range(829):
    tm=rng.triangular(36.41,37.31,40.25)
    contact(tm,.006+.073*rng.random()**7,rng.random()*.52,rng.uniform(-.89,.89),.84)
# Dry, tiny, irregular contacts on the camera-facing glass.
for i in range(186):
    tm=rng.uniform(50.62,58.21)
    contact(tm,rng.uniform(.006,.032),rng.random()*.48,.16*np.sin((tm-51.)*.72),.62)
for tm in [51.067,51.29,51.72,52.25,52.5,53.12,54.28,54.91,56.12,56.54,57.16,57.74,58.171]:
    contact(tm,.061,.28,.12,.83)
    pop(tm+.003,3671.,.022,.12,119,.082)
for i in range(2):
    a=np.arange(int(1.06*R))/R
    ir=filtered(len(a),187,7274)*S(0,.046,a)*np.exp(-a*6.37);ir/=np.linalg.norm(ir)
    water[:,i]+=.34*signal.fftconvolve(water[:,1-i],ir)[:frames]
mix=music+bed+water
peak=np.max(abs(mix),axis=1)
lim=uniform_filter1d(np.minimum(1.,.822/(maximum_filter1d(peak,2560)+1.e-7)),861)
mix*=lim[:,None];fx=mix-music
meter=pyln.Meter(R)
for nm,y in [('Foley',fx),('Soundtrack',mix)]:
    print(nm,meter.integrated_loudness(y),np.max(abs(y)))
    sf.write('render/'+nm+'.wav',y,R,subtype='PCM_24')
