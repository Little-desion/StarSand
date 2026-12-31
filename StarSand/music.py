"""Far Shore / 远岸. Instrumental cue for the first 9 bars. 120 bpm, 4/4."""
from pathlib import Path
import numpy as np, scipy.signal as sp, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from functools import lru_cache
from math import pi
sfreq=48000
rng=np.random.default_rng(11501)
count=sfreq*18
times=lambda dur:np.arange(round(dur*sfreq))/sfreq
T=times(18.)
hz=lambda key:440*2**((key-69.)/12.)
S=lambda t:np.clip(t,0.,1.)**2*(3-2*np.clip(t,0.,1.))
def envelope(t,a=.001,r=.015):
    return S(t/a)*S((t[-1]-t)/r)
def filter(x,c,kind='lowpass',order=2):
    return sp.sosfilt(sp.butter(order,c,btype=kind,fs=sfreq,output='sos'),x,axis=0)
def norm(v):
    return v/(np.abs(v).max()+1e-9)
def normalize(v):
    return v/(1e-7+np.sqrt((v*v).mean()))
def noise(t,low,hi):
    return normalize(filter(rng.normal(size=t.shape),[low,hi],'bandpass'))
def zero():
    return np.zeros((count,2),float)
band=zero();orch=zero();drum=zero();bright=zero();wet=zero();fx=zero();bass=zero()
def add(bus,sec,wav,gain,pan=0,send=0):
    a=int(round(sec*sfreq))
    mono=wav.ndim==1
    n=len(wav)
    if a>=count or a+n<1:return
    l=max(0,a);r=min(a+n,count)
    out=wav[l-a:r-a]
    p=np.asarray(pan)
    if p.ndim:
        p=p[l-a:r-a]
    g=np.stack([np.sqrt(1.-p),np.sqrt(1.+p)],axis=-1)
    out=(out[:,None] if mono else out)*gain*g
    bus[l:r]+=out
    if send:wet[l:r]+=out*send
@lru_cache(None)
def sample(name):
    v,fs=sf.read(str(Path('cache/instruments')/(name+'.wav')),always_2d=True)
    if v.shape[1]>2:v=v[:,:2]
    if v.shape[1]==1:v=v[:,0]
    return v,fs
pitch={'vln':('VlnEns_susVib_{}_v2','G2 D3 A3 C4 E4 G4 B4',[55,62,69,72,76,79,83]),
       'st':('VlnEns_Spic_{}_v2_rr1','G2 D3 A3 C4 E4',[55,62,69,72,76]),
       'vc':('spic_{}_v2_RR1','C1 G1 D2 F2 A2',[36,43,50,53,57]),
       'horn':('MOHorn_sus_{}_v2_1','G1 D2 F2 A2 C3',[43,50,53,57,60]),
       'tb':('tenortbn_sus_{}_v2_1','A#0 F1 D2',[34,41,50])}
def interp(name,shift,seconds):
    v,fs=sample(name)
    step=fs/sfreq*2**(shift/12)
    u=np.arange(min(round(seconds*sfreq),int((len(v)-2)/step)))*step
    a=np.floor(u).astype(int);d=u-a
    if v.ndim>1:d=d[:,None]
    return v[a]*(1.-d)+v[a+1]*d
def play(bus,instr,key,sec,dur,gain,pan=0,send=.24):
    if instr in pitch:
        fmt,notes,actual=pitch[instr]
        i=np.argmin(np.abs(np.array(actual)-key))
        v=interp(fmt.format(notes.split()[i]),key-actual[i]+rng.uniform(-.025,.025),dur)
        d={'vln':.067,'horn':.034,'st':.027,'vc':.029,'tb':.025}[instr]
        sec+=rng.uniform(-.007,.007)-d
        ref=v[:int(.68*sfreq)]
        v*=.214/(.00001+np.sqrt(np.mean(ref**2)))
    else:
        v=norm(interp(instr,key,dur))
    t=np.arange(len(v))/sfreq
    env=envelope(t,.002,min(.17,dur*.37))
    v=v*(env[:,None] if v.ndim==2 else env)
    add(bus,sec,v,gain,pan,send)
def pad(sec,dur,key,gain,cut,pan=0):
    t=times(dur+.3)
    f=hz(key)
    for side in [-1,1]:
        v=np.zeros_like(t)
        for delta in [-.0068,-.0037,0,.0032,.0071]:
            phase=t*f*(1.+delta+rng.uniform(-.0016,.0016))+rng.random()
            v+=2*(np.mod(phase,1)-.5)
        v=filter(v,cut)*envelope(t,.13,.39)
        add(band,sec-.055,v,gain,.6*side+pan,.25)
def keys(sec,key,amp,pan,decay=.155,air=0.):
    t=times(decay*6)
    u=2*pi*hz(key)*t
    y=np.sin(u+.68*np.sin(2*u)*np.exp(-t*29))+.385*np.sin(2.0011*u+.69)*np.exp(-t*4)+.25*np.sin(3.008*u)*np.exp(-t*19)
    y+=air*(np.sin(4.04*u)*.25+.42*np.sin(u*.502))*np.exp(-t*7.)
    v=y*np.exp(-t/decay)*envelope(t,.0033,.023)
    add(bright,sec,v,amp,pan,.37)
def kick(sec,amp):
    t=times(.47)
    u=2*pi*(47*t+2.54*(1-np.exp(-t*48))+.23*(1-np.exp(-t*460)))
    snap=noise(t,2700,15000)*np.exp(-t*390)*.17
    v=np.tanh(1.7*np.sin(u)*np.exp(-t*9.9)+snap)*envelope(t,.0007,.029)
    add(drum,sec,v,amp,0,.019)
def clap(sec,gain):
    t=times(.43)
    u=2*pi*(181*t+.8*(1-np.exp(-t*77)))
    burst=sum(np.exp(-(t-p)*38)*(t>p) for p in [.001,.012,.018])
    add(drum,sec,(.25*noise(t,1100,11600)*burst+.75*np.sin(u)*np.exp(-t*27))*envelope(t),gain,0,.2)
    play(drum,'snare_f',-2,sec,.33,gain*1.28,-.12,.21)
def hat(sec,gain,open_=False):
    t=times(.29 if open_ else .066)
    v=noise(t,7100,16400)*np.exp(-t*(16. if open_ else 75.))*envelope(t,.0015,.011)
    add(drum,sec,v,gain,rng.uniform(-.57,.57),.12)
def drive(sec,key,gain):
    t=times(2.115)
    f=hz(key)
    ph=2*pi*(t*f+.005*np.sin(2*pi*2*t))
    shape=.73+.27*(1.-((t+.024)*4%1))
    sub=.79*np.sin(ph)+.29*np.sin(2*ph)+.12*np.sin(3*ph)
    grit=filter(np.tanh(3.6*(np.sin(2*ph)+np.sin(2.014*ph)*.67)),820)
    add(bass,sec,((.76*sub+.28*grit)*shape)*envelope(t,.027,.139),gain)
def lowhit(sec,level,shift=0):
    play(drum,'BDrumNewhit_v7_rr1_Sum',-2+shift,sec,2.24,.65*level,.012,.21)
    play(drum,'tenor_fff_1',-7+shift,sec-.016,1.12,.52*level,-.26,.26)
    play(drum,'tenor_ff_2',-4+shift,sec+.004,1.24,.49*level,.34,.28)
def bow(sec,key,dur,amp):
    play(orch,'vln',key,sec,dur+.26,amp,-.21,.36)
    play(orch,'vln',key-.062,sec+.033,dur+.27,amp*.73,.32,.33)
    pad(sec,dur,key-.06,.021*amp,3500)
# Low pedal / harmony / broken figure / arrangement dynamics
chords=[
 (26,[50,57,65,69,76],[62,69,72,76,81],1.05),
 (34,[46,53,62,69,72],[62,65,69,72,77],.91),
 (29,[48,57,60,67,72],[60,65,69,72,79],.89),
 (28,[48,55,62,67,72],[60,64,67,74,79],.76),
 (31,[50,58,62,65,69],[62,67,70,74,81],.86),
 (34,[53,58,62,69,74],[62,65,70,74,81],.9),
 (24,[48,55,64,67,74],[60,67,72,76,79],1.02),
 (26,[50,57,65,69,76],[62,69,72,77,81],1.16),
 (34,[46,53,62,65,72],[62,65,70,74,77],1.24)]
for i,(key,notes,arp,lv) in enumerate(chords):
    at=i*2
    drive(at,key,.319*lv)
    for j,ch in enumerate(notes):
        pad(at,2,ch,.028*lv*(1 if j<3 else .76),1840+220*i)
    for j in range(2):play(orch,'horn',notes[j]+.015,at,2.26,lv*(.21 if i not in (3,4) else .128),.32-.64*j,.34)
    for j in range(8):
        sec=at+.25*j
        w=[1,.51,.66,.91,.65,.56,.9,.52][j]*lv
        step=[0,1,2,1,0,2,1,2][j]
        play(orch,'vc',notes[0]-12+([0,7,12,7,0,0,12,7][j]),sec,.38,.256*w,.18)
        if i!=3 or j>=4:play(orch,'st',arp[step],sec,.39,.231*w,-.2)
        hat(sec+.125,.013*w)
        if j%2:hat(sec,.026*lv,True)
    for j in range(16):
        sec=at+j*.125
        g=arp[[0,1,2,3,1,2,4,3,0,1,2,3,4,3,2,1][j]]
        if i in (2,3) and (j%2==1):continue
        keys(sec,g+12,.048*lv*(1.2 if j%3==0 else .86),.53*(-1)**j,.107,.89)
    for j in range(4):
        sec=at+j*.5
        kick(sec,(.47 if i!=3 else .33)*(.93+.07*lv))
        if j%2==1 and i!=3 and sec!=3.5:clap(sec,.205)
    if i!=3:lowhit(at,lv*.72)
    if i in [0,4,6,7,8]:
        play(orch,'tb',notes[0]-12,at,1.46,.31*lv,-.13,.29)
        play(drum,'susp_hit_softmall_f',-1,at-.042,3.,.187,.29,.27)
    if i in [0,7]:
        play(drum,'crash_hit_ff_loose',-1,at-.064,4.,.226,-.45,.34)
        play(drum,'gong_hit_f',-4,at-.056,4.2,.17,.07,.31)
# A rising five-note cell returns an octave higher at the separation.
melody=[(0,69,1.),(1,72,.5),(1.5,76,.5),(2,74,1.5),(3.5,69,.5),(4,72,1.45),(5.5,69,.5),(6,67,1.),(7,64,1.),
        (8,65,1.),(9,67,.53),(9.5,69,.47),(10,70,.76),(10.75,74,.75),(11.5,77,.5),(12,76,.7),(12.75,79,.75),
        (13.5,81,.5),(14,81,1.36),(15.35,84,.65),(16,86,.94),(17,84,.5),(17.5,81,.5)]
for a,k,d in melody:
    lv=np.interp(a,[0,3,6,9,12,14,18],[.235,.24,.175,.251,.268,.313,.327])
    bow(a,k,d,lv)
    if a>=8 or a<3.4:
        play(orch,'horn',k-24,a,d+.126,.62*lv,.24,.28)
        keys(a,k,.055,.05,.32,.46)
for a in [.75,2.75,4.75,7.75,9.75,10.75,11.5,11.75,12.75,13.25,13.5,13.625,13.75,13.875,15.5,15.75,16.75,17.25]:
    play(drum,'tenor_ff_2',rng.integers(-3,6),a-.018,.68,.31,rng.uniform(-.52,.52),.23)
for a in [1.5,4.5,11.5,13.5,17.5]:lowhit(a,.62,3)
play(orch,'tb',41,17.43,.81,.47,-.15)
play(orch,'horn',57,17.46,.88,.58,.1)
for a in [8.,11.51,14.]:play(drum,'BellTree_Stroke2_v1_Sum',-2,a,1.75,.069,-.12,.44)
print('orchestration ready',flush=True)
# Foleys share a reverb bus with the instrumental ensemble.
def passby(t0,dur,level,pan,lo,hi):
    t=times(dur)
    a=t/dur
    env=(np.sin(pi*a)**2.7)
    sig=noise(t,lo,hi)*.73+noise(t,lo*1.12,lo*3.9)*.79
    y=filter(sig,hi*.94)*env
    add(fx,t0-.5*dur,y,level,pan*(2*S(a)-1),.16)
def strike(at,frq,amp,pan=0):
    t=times(.75)
    x=sum(np.sin(2*pi*frq*k*t)*level*np.exp(-decay*t) for k,level,decay in [(1.,1.,11.),(1.765,.62,21.),(2.41,.38,34.),(3.862,.16,39.)])
    add(fx,at,x*envelope(t,.00044,.042),amp,pan,.46)
passby(.25,1.36,.123,.22,43,1300)
passby(1.21,1.52,.085,.87,164,8100)
passby(2.39,1.16,.066,-.7,74,3800)
passby(3.53,1.2,.062,-.26,54,860)
strike(2.12,1760,.12,.63)
for at,amp,pan in [(3.5,1.0,.07),(4.44,.51,.43),(4.69,.21,-.08)]:
    play(fx,'Claves1_Hit_v3_rr1_Sum',5,at,.28,.46*amp,pan,.23)
    strike(at,1810,amp*.24,pan)
    strike(at+.008,2697,amp*.095,-pan)
t=times(3.41)
for side in [-1,1]:
    wash=noise(t,260,11330)*.52+noise(t,110,2200)*.74
    roll=S(t/.36)*np.exp(-t*.61)*S((3.41-t)/.76)
    add(fx,3.52+.06*side,wash*roll,.065,.72*side,.29)
for i in range(187):
    at=3.6+rng.random()**1.6*2.27
    t=times(.056)
    fr=rng.uniform(480,3600)
    wave=np.sin(2*pi*fr*(t+7.*t*t))*np.exp(-t*96)*envelope(t,.001)
    add(fx,at,wave,rng.uniform(.004,.047),rng.uniform(-.87,.87),.24)
passby(6.33,1.43,.054,-.87,337,12022)
for a in [6.4,7.98]:
    t=times(.62);x=np.sin(2*pi*358*(t+.42*t*t-.023*np.exp(-t*48)))*np.exp(-t*17.)
    add(fx,a,x*envelope(t),.12,.23,.41)
for a in [7.69,8.1,8.89,9.54,10.47,11.91,12.54]:
    passby(a,.49,.047,.76*(-1)**int(a*4),135,3586)
strike(10.44,hz(86),.119,.12)
passby(12.5,1.52,.079,-.73,95,6247)
passby(13.92,2.12,.084,.72,58,5527)
for a,p,lv in [(15.4,-.86,.11),(16.75,.92,.142),(17.75,-.84,.091)]:
    passby(a,.81,lv,p,68,1635)
    passby(a-.02,.27,.057,p,370,9705)
for v in [7.97,11.95,14.,17.56]:
    dur=1.75
    t=times(dur);a=t/dur
    scrape=noise(t,670,11488)*a*a*a*envelope(t,.172,.138)
    add(fx,v-dur+.062,scrape,.064,0,.46)
# Stereo early reflections, delay and a diffuse concert tail.
def room(bus,rt):
    out=zero()
    for i in [0,1]:
        t=times(rt)
        ir=noise(t,188,8161)*np.exp(-t*5.7/rt)*S(t/.054)
        ir+=noise(t,312,2230)*np.exp(-t*3.7/rt)*S(t/.125)
        ir/=np.linalg.norm(ir)
        for e,a in [(.023,.27),(.058,.21),(.081,.18)]:
            ir[int((e+rng.random()*.006)*sfreq)]+=a
        out[:,i]=sp.fftconvolve(bus[:,i]*.91+bus[:,1-i]*.23,ir)[:count]
    return out
for offset,gain in [(.375,.32),(.625,.19),(.875,.126)]:
    k=int(offset*sfreq)
    bright[k:]+=bright[:-k,::-1]*gain
side=(1.-.36*np.exp(-(T%.5)*12.))
music=drum*.84+(orch*.92+band+bright*.93)*side[:,None]+bass*(1.-.74*np.exp(-(T%.5)*19.))[:,None]
music+=room(wet,2.37)*.91
foley=fx*.83
music=filter(music,29,'highpass')
foley=filter(foley,41,'highpass')
mix=music+foley
meter=pyln.Meter(sfreq)
target=-13.5
gain=10**((target-meter.integrated_loudness(mix))/20)
# Stereo-linked lookahead limiter preserves both exportable stems.
peak=np.abs(mix).max(axis=1)*gain
loud=maximum_filter1d(peak,3501)
comp=uniform_filter1d(1/np.maximum(1.,loud/.805),1301)
mult=(gain*comp*S(T/.004)*S((18.-T)/.159))[:,None]
music*=mult;foley*=mult
final=music+foley
print('LUFS',round(meter.integrated_loudness(final),2),'peak',abs(final).max(),'drums',round(drum.std(),3),'strings',round(orch.std(),3),'pads',round(band.std(),3),'fx',round(foley.std(),3))
for name,bus in [('Score',music),('Foley',foley),('Soundtrack',final)]:
    sf.write('render/'+name+'.wav',bus,sfreq,subtype='PCM_24')
