"""Retime the project Foley sessions against the current picture. Keep the existing music stem untouched."""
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
bed*=(1.-.93*S(46.84,48.3,t)*(1.-S(66.21,68.39,t)))[:,None]
# Flight just into and out of the threshold.
for hit in [(11.817,2.54,.022,114,-.48),(13.211,1.717,.082,77,.86),(14.288,1.133,.028,521,-.57),(15.742,2.143,.052,164,-.82),(17.42,2.99,.043,271,.63),(20.66,1.78,.042,72,-.6),(24.17,2.39,.041,96,.77),(27.96,1.12,.068,57,.48),(30.37,2.21,.046,116,.61),(37.96,.843,.051,73,-.29),(38.92,1.19,.063,137,.34),(40.65,1.78,.052,122,.47),(42.18,1.76,.034,294,-.71),(50.78,1.91,.025,133,-.48),(58.87,1.61,.017,93,.72),(61.22,2.75,.019,124,.36),(70.77,1.62,.078,142,-.37),(72.6,2.55,.051,101,.81)]:
    whoosh(*hit)
for side in [-1,1]:
    hiss(12.73+side*.052,1.45,1431,8806,.011,side*.83,1.23)
    hiss(36.78+.11*side,4.52,1137,10764,.013,.76*side,1.91)
    hiss(38.12+.043*side,.83,442,4953,.012,.69*side,2.13)
    hiss(44.65+.11*side,2.48,915,11492,.011,.81*side,2.03)
    hiss(47.92+.15*side,2.87,2651,11351,.0062,.69*side,2.55)
    hiss(70.24+.043*side,2.47,1671,11692,.012,.72*side,1.32)
for t0,vol,pan in [(9.073,.19,-.081),(9.164,.082,.133),(44.84,.144,.03),(45.198,.081,.078),(46.031,.111,.143),(46.297,.047,.156),(47.064,.056,.13),(47.364,.037,.21),(50.664,.06,.237)]:
    contact(t0,vol,.34,pan,.81)
    pop(t0+.0013,746,vol*.4,pan,154,.063)
    for h in range(int(vol*276)):
        contact(t0+rng.exponential(.061),rng.uniform(.034,.19)*vol,rng.random(),pan+rng.uniform(-.3,.3),.92)
for tm in [13.773,14.659,16.17,16.31,17.19,17.76,18.83,19.2,21.31]:
    contact(tm,rng.uniform(.033,.081),rng.random(),rng.uniform(-.89,.89),.79)
for i in range(829):
    tm=rng.triangular(37.15,39.04,40.91)
    contact(tm,.006+.073*rng.random()**7,rng.random()*.52,rng.uniform(-.89,.89),.84)
# Replace the lone bead hitting the glass rail with a continuous granular cascade.
for side in [-1.,1.]:
    hiss(49.40+side*.039,3.2,2410,11600,.0086,.36*side,1.66)
    hiss(51.74+side*.012,4.5,1344,9671,.0052,.49*side,1.36)
    hiss(65.44+side*.041,4.47,59,821,.0121,.71*side,1.44)
    hiss(71.52+side*.057,2.29,390,3511,.012,.6*side,2.56)
for i in range(2270):
    tm=rng.triangular(49.5,51.33,56.83)
    k=np.clip((tm-50.06)*.13,0,1)
    pan=.281-.77*k+rng.uniform(-.16,.16)
    contact(tm,rng.uniform(.004,.023)*(.91-.86*k),rng.random()*.66,pan,.71)
whoosh(28.41,1.39,.037,522,.62)
whoosh(30.73,3.88,.037,69,.11)
whoosh(54.34,2.331,.031,267,-.76)
# The lamp comes on to the left, with its spring seating twice.
for at,vol in [(57.615,.057),(57.663,.021)]:
    contact(at,vol,.28,-.21,.71)
    pop(at+.0008,736,vol*.44,-.21,131,.096)
    pop(at+.0008,3026,vol*.19,-.17,48,.16)
for side in [-1.,1.]:
    hiss(57.66+.19*side,3.26,3876,9981,.0036,.44*side,1.74)
    hiss(60.61+.37*side,2.96,476,1721,.0059,.71*side,1.32)
    hiss(64.77+.054*side,4.51,1683,8882,.0067,.77*side,1.26)
for i in range(717):
    tt=rng.triangular(64.81,68.13,70.1)
    contact(tt,rng.uniform(.001,.036)*rng.random()**1.63,rng.random()*.57,rng.uniform(-.79,.79),.84)
whoosh(65.948,2.948,.043,102,.36)
whoosh(68.71,1.291,.049,219,-.41)
for i in range(2):
    a=np.arange(int(1.06*R))/R
    ir=filtered(len(a),187,7274)*S(0,.046,a)*np.exp(-a*6.37);ir/=np.linalg.norm(ir)
    water[:,i]+=.34*signal.fftconvolve(water[:,1-i],ir)[:frames]
mix=music+bed+water
peak=np.max(abs(mix),axis=1)
lim=uniform_filter1d(np.minimum(1.,.822/(maximum_filter1d(peak,2560)+1.e-7)),861)
mix*=lim[:,None];fx=mix-music
meter=pyln.Meter(R)
for nm,y in [('Foley',fx),('FinalMix',mix)]:
    print(nm,meter.integrated_loudness(y),np.max(abs(y)))
    sf.write('render/'+nm+'.wav',y,R,subtype='PCM_24')

