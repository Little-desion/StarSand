"""A short release of the original V3 score, with dry impacts carried into the surf."""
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
for args in [(3.644,1.74,.078,51,-.57),(4.089,1.32,.079,147,.87),(4.623,.763,.056,459,-.92),(5.087,1.56,.068,84,.72),(5.364,.681,.045,725,.89),(5.579,.82,.045,377,-.73),(5.811,.992,.057,134,.82)]:
    whoosh(*args)
for side in [-1,1]:
    hiss(3.24+.076*side,2.26,2351,11903,.014,side*.8,1.91)
    hiss(4.28+.13*side,1.27,172,1281,.019,side*.67,1.34)
    hiss(5.97+.051*side,2.68,1056,9112,.021,side*.9,3.32)
    hiss(6.23+.033*side,1.29,120,966,.023,side*.47,2.74)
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
# Distant sharp fragments passing before the main impact.
for i in range(394):
    at=rng.triangular(3.26,4.812,5.98)
    contact(at,rng.uniform(.004,.051),rng.uniform(.317,1.159),rng.uniform(-.96,.96),.75)
# Derive audible impact timings and pans from the same layer and bounce equations as the shader.
def rand(x):
    x=x.astype('f4')
    a=x*.1031%1.;b=x*.1027%1.;c=x*.0973%1.
    d=a*(b+31.32)+b*(c+31.32)+c*(a+31.32)
    return ((a+d)*(c+d)+(b+d)*(c+d))%1.
pts=np.load("assets/strand.npy")
x,y,z=pts[:,:3].T
mask=(np.arange(len(x))<504*513)&(x>-26.)&(x<38.)&(z>-103.)&(z< -53.05)&(np.random.default_rng(11536).random(len(x))<.121)
x,y,z,r,sx,sy,sz,sw=pts[mask].T
n=rand(sx*41.+sz*1.34)
k=rand(sz*73.+sw*15.)
b=rand(17.01+201.*sw+sx)
hit=6.796+.017*(x+2.)+.006*(z+74.)+.094*np.sin(z*.31+.25*x)+.82*(n-.43)+.88*k**5
dur=.307+.285*sy
dx=(5.98+7.5*b)*dur*.707
# Use the photographed camera path for the lateral position and depth of contacts.
from shot.lens import spline
eye_x,eye_y,eye_z,_,pitch,yaw,roll,focal=spline(hit).T
j=rand(sz*107.+17.)
ox=x-dx-eye_x
oz=z+(.707*dur)*(1.41+5.94*j)-eye_z
pz=ox*np.sin(yaw)*np.cos(pitch)+oz*np.cos(yaw)*np.cos(pitch)-(y-eye_y)*np.sin(pitch)
pan=(np.cos(yaw)*ox-np.sin(yaw)*oz)/np.maximum(2.,pz)*focal*1.125
sel=np.where((pz>2.)&(np.abs(pan)<1.22)&(pz<35.))[0]
print(len(x),'in flight,',len(sel),'landings with foley')
for i in sel:
    vol=min(.136,(.033+.081*sz[i]**2)*(.37+.63*r[i]/.221)*(19./(10.+pz[i]))**.85)
    p=np.clip(pan[i],-.9,.9)
    contact(hit[i],vol,sw[i],p,1.)
    contact(hit[i]+dur[i],vol*.44,sw[i],min(.98,p+.12),.75)
    if r[i]>.206:contact(hit[i]+dur[i]*1.513,vol*.19,sw[i],min(.98,p+.16),.52)
# Low rush clears before the nearest grains roll to a stop.
a=np.arange(int(1.73*R))/R
low=(np.sin(2*np.pi*(41.36*a+5.4*(1.-np.exp(-a*8.1))))+.31*filtered(len(a),32,147))
pour(low*S(0.,.059,a)*np.exp(-a*3.92),5.959,0,.212)
old*=(1.-.61*S(4.84,5.76,t)+.61*S(7.47,8.94,t))[:,None]
music*=(1.-.297*S(5.984,6.69,t)+.297*S(7.22,8.62,t))[:,None]
for side in [-1,1]:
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
# Short passes follow approaching filaments before the fine grit reaches the lens.
whoosh(3.903,.603,.047,317,.89)
whoosh(4.494,.614,.041,194,-.9)
whoosh(4.836,.46,.028,737,.98)
# The nearer wall of particles reaches the ear after the main blast.
# Successive, much shorter air passes replace the long streak in the previous mix.
for args in [(4.066,1.01,.078,71,.42),(4.23,.446,.048,224,-.96),
             (4.58,.83,.057,193,.93),(4.833,.426,.055,468,-.84),
             (5.086,.588,.043,336,.74),(5.457,.671,.05,124,.74)]:
    whoosh(*args)
for pan in (-.78,.78):
    hiss(3.756+.057*pan,1.53,385,3904,.024,pan,2.77)
    hiss(4.23+.093*pan,1.79,1464,8488,.016,pan,1.76)
    hiss(5.38+.081*pan,1.744,2473,9900,.013,pan,1.84)
# Dust hits. A pocket of bass and softer high end inside the front.
for _ in range(2230):
    pos=rng.triangular(4.28,5.37,6.93)
    contact(pos,.006+.035*rng.random()**4,rng.uniform(.21,.81),rng.uniform(-.98,.98),.53)
a=np.arange(int(.992*R))/R
rumble=np.sin(2*np.pi*(46.1*a+6.1*(1.-np.exp(-a*7.4))))+.38*filtered(len(a),39,119)
pour(rumble*S(.0,.053,a)*np.exp(-a*3.78),4.145,-.015,.126)
shut=S(4.29,4.99,t)*(1.-S(5.35,6.07,t))
old*=(1.-.33*shut)[:,None]
music*=(1.-.13*shut)[:,None]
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



