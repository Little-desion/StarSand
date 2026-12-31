"""Far Shore / 远岸. Instrumental cue for the first 15 bars. 120 bpm, 4/4."""
from pathlib import Path
import numpy as np, scipy.signal as sp, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from functools import lru_cache
from math import pi
sfreq=48000
rng=np.random.default_rng(11501)
count=sfreq*74
times=lambda dur:np.arange(round(dur*sfreq))/sfreq
T=times(74.)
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
    v,fs=sf.read(str(Path('../cache/instruments')/(name+'.wav')),always_2d=True)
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
        if i in [0,1,3,8] and j%2:continue
        w=[1,.51,.66,.91,.65,.56,.9,.52][j]*lv
        step=[0,1,2,1,0,2,1,2][j]
        play(orch,'vc',notes[0]-12+([0,7,12,7,0,0,12,7][j]),sec,.38,.256*w,.18)
        if i!=3 or j>=4:play(orch,'st',arp[step],sec,.39,.231*w,-.2)
        if i in (2,5,6):hat(sec+.125,.006*w)
        if j%4==2 and i in (2,4,5,6,7):hat(sec,.011*lv,True)
    for j in range(16):
        sec=at+j*.125
        g=arp[[0,1,2,3,1,2,4,3,0,1,2,3,4,3,2,1][j]]
        if i not in (5,6) and j%2==1:continue
        keys(sec,g+12,.048*lv*(1.2 if j%3==0 else .86),.53*(-1)**j,.107,.89)
    for j in range(4):
        sec=at+j*.5
        if j in [1,3] or 2.3<sec<3.:continue
        kick(sec,(.36 if i in (2,5,6,7) else .21)*(.93+.07*lv))
        if j==2 and i in (2,4,5,6,7):clap(sec,.103)
    if i in (0,2,4,5,6,7):lowhit(at,lv*.53)
    if i in [0,4,6,7,8]:
        play(orch,'tb',notes[0]-12,at,1.46,.31*lv,-.13,.29)
        play(drum,'susp_hit_softmall_f',-1,at-.042,3.,.187,.29,.27)
    if i in [7]:
        play(drum,'crash_hit_ff_loose',-1,at-.064,4.,.226,-.45,.34)
        play(drum,'gong_hit_f',-4,at-.056,4.2,.17,.07,.31)
# A rising five-note cell returns an octave higher at the separation.
melody=[(0,69,1.),(1,72,.5),(1.5,76,.5),(2,74,1.5),(3.5,69,.5),(4,72,1.45),(5.5,69,.5),(6,67,1.),(7,64,1.),
        (8,65,1.),(9,67,.53),(9.5,69,.47),(10,70,.76),(10.75,74,.75),(11.5,77,.5),(12,76,.7),(12.75,79,.75),
        (13.5,81,.5),(14,81,1.36),(15.35,84,.65),(16,86,1.78)]
for a,k,d in melody:
    lv=np.interp(a,[0,3,6,9,12,14,18],[.235,.24,.175,.251,.268,.291,.216])
    bow(a,k,d,lv)
    if a>=8 or a<3.4:
        play(orch,'horn',k-24,a,d+.126,.62*lv,.24,.28)
        keys(a,k,.055,.05,.32,.46)
for a in [1.75,3.75,5.25,7.75,9.75,10.75,11.5,11.75,12.75,13.25,13.5,13.75,15.5]:
    play(drum,'tenor_ff_2',rng.integers(-3,6),a-.018,.72,.236,rng.uniform(-.52,.52),.24)
lowhit(3.,1.37,-2)
for a in [4.5,10.5,13.5]:lowhit(a,.42,2)
play(drum,'crash_hit_ff_loose',-4,2.994,4.,.287,-.45,.34)
play(drum,'gong_hit_f',-5,2.98,4.2,.197,.07,.31)
play(orch,'tb',34,2.992,1.31,.49,-.15)
play(orch,'horn',53,3.03,1.31,.44,.1)
for a in [6.16,12.5,16.]:play(drum,'BellTree_Stroke2_v1_Sum',-4,a,1.74,.047,-.12,.4)
keys(16.02,74,.177,-.23,.85,.32)
keys(16.7,86,.133,.19,.58,.2)
# A held breath over the sand. Six further bars widen the same motif.
extension=[
 (31,[43,50,58,65,69],[62,67,70,74,81],.63),
 (24,[48,55,64,67,74],[60,67,72,76,79],.78),
 (29,[48,53,57,67,72],[60,65,69,72,79],1.03),
 (33,[45,52,60,64,67],[60,64,69,72,76],.92),
 (34,[46,53,58,65,74],[62,65,70,74,81],1.09),
 (26,[50,57,62,65,76],[62,69,74,77,81],1.02)]
for i,(root,ch,arp,level) in enumerate(extension):
    at=18+2*i
    drive(at,root,.309*level)
    for key in ch:pad(at,2.1,key,.025*level,2400+i*130)
    for j,key in enumerate(ch[:2]):
        play(orch,'horn',key,at,2.22,level*(.26 if i>=2 else .167),.33-.63*j,.35)
    if i in (2,3,4,5):
        play(orch,'tb',ch[0]-12,at,1.76,.329*level,-.12,.314)
        lowhit(at,[0,0,1.07,.68,.81,1.18][i])
        kick(at,.364)
    if i>=1 and i!=5:
        for j in range(8):
            sec=at+.25*j;vel=level*[1,.55,.63,.83,1.,.52,.71,.64][j]
            play(orch,'vc',ch[0]-12+[0,0,7,12,0,12,7,0][j],sec,.354,.247*vel,.17)
            play(orch,'st',arp[[0,1,2,3,2,1,3,4][j]],sec,.343,.221*vel,-.22)
        kick(at+1.,.28)
        play(drum,'tenor_fff_1',-4,at+1.498,.71,.27,.27,.29)
    for j in range(12 if i!=5 else 4):
        index=[0,1,2,4,3,2,0,1,2,4,3,2][j]
        keys(at+j/6.,arp[index]+12,.038+.024*(i==0),.55*(-1)**j,.126,.64)
for a,k,d in [(17.94,82,.79),(18.73,81,.8),(19.5,79,1.),(20.49,76,.54),(21.,79,.52),(21.49,81,.48),(22.,84,1.5),(23.49,81,.5),(24.,79,.76),(24.75,81,1.25),(26.,82,.94),(27.,84,.98),(28.,86,1.92)]:
    lv=np.interp(a,[18,19.4,21.9,22.1,25,28,30],[.112,.14,.259,.294,.24,.315,.19])
    bow(a,k,d,lv)
    play(orch,'horn',k-24,a+.023,d+.182,lv*.75,.17,.34)
    if a>=22.:play(orch,'vln',k-12,a+.009,d+.2,.73*lv,-.21,.4)
for a,vol in [(18.52,.073),(21.18,.078),(23.4,.041),(26.4,.054)]:
    play(drum,'BellTree_Stroke2_v1_Sum',-5,a,1.53,vol,.31,.41)
for a,amp in [(19.5,.16),(20.25,.19),(20.75,.211),(21.25,.23),(21.5,.26),(21.75,.29),(23.5,.34),(24.75,.2),(25.75,.21),(26.75,.23),(27.25,.18),(27.5,.28),(27.75,.29)]:
    play(drum,'tenor_ff_2',rng.integers(-3,5),a-.017,.85,amp,rng.uniform(-.44,.45),.23)
for at in [22.,28.]:
    play(drum,'crash_hit_ff_loose',-4,at-.036,3.9,.209,-.22,.34)
    play(drum,'susp_hit_softmall_f',-3,at-.026,3.,.192,.25,.28)
play(drum,'gong_hit_f',-6,27.936,4.2,.281,.19,.24)
keys(28.004,74,.161,-.14,.834,.33)
keys(29.,81,.104,.21,.59,.18)
# Leaping the ridge, two competing divisi lines reach the crest out of phase.
summit=[
 (34,[46,53,58,62,69],[58,62,65,69,74],.83),
 (24,[48,55,60,67,74],[60,64,67,72,74],.913),
 (29,[41,48,57,65,72],[60,65,69,72,77],1.04),
 (28,[40,47,55,62,67],[59,62,67,71,76],.84),
 (26,[50,57,62,65,76],[62,65,69,74,76],1.04),
 (31,[43,50,58,62,69],[58,62,67,70,74],.73),
 (34,[46,53,57,62,65],[58,62,65,69,74],.798),
 (24,[48,55,64,67,74],[60,64,67,72,76],.931),
 (26,[50,57,62,65,76],[62,69,74,77,81],.986)]
for i,(root,ch,arp,level) in enumerate(summit):
    at=30.+2.*i
    drive(at,root,.302*level)
    for k in ch:pad(at,2.24,k,.031*level,2700+140*i)
    for j,k in enumerate(ch[:2]):
        play(orch,'horn',k,at,2.23,level*.271,.26-.56*j,.32)
    if i!=5:
        play(orch,'tb',ch[0]-12,at,1.81,.249*level,-.114,.324)
        lowhit(at,[.87,.884,1.064,.5,1.14,.47,.79,.77,1.18][i])
        kick(at,.29)
    if i not in [5,8]:
        for j in range(8):
            k=arp[[0,1,3,2,1,3,2,4][j]]
            u=at+j*.25
            st=level*[1.,.76,.6,.98,.84,.68,.88,.71][j]
            play(orch,'vc',ch[0]-12+[0,0,7,12,0,12,7,0][j],u,.341,.244*st,.23)
            play(orch,'st',k,u,.322,.239*st,-.316)
            if j in (3,6):play(drum,'tenor_ff_2',-1,u-.023,.792,.264*st,.31-.36*(j==6),.27)
        kick(at+1.,.277)
    for j in range(12 if i<8 else 5):
        k=arp[[0,1,3,4,3,1,4,2,1,2,3,4][j]]+12
        keys(at+j/6.,k,.031+(.032 if i in [1,5,7] else .0),.58*(-1)**j,.129,.52)
for a,k,d in [(30,81,1.36),(31.34,77,.33),(31.66,79,.33),(32.,79,.72),(32.75,81,.74),(33.5,84,.5),(34.,89,1.43),(35.42,88,.57),(36.,86,1.12),(37.12,83,.57),(37.65,84,.35),(38.,86,1.92),(39.96,81,.83),(40.8,79,1.13),(42.,77,.76),(42.75,81,.74),(43.49,82,.51),(44.,84,1.32),(45.33,81,.33),(45.66,79,.34),(46.,74,1.91)]:
    lv=np.interp(a,[30,32,34,38,39.9,42.,46.],[.21,.236,.302,.285,.147,.228,.309])
    bow(a,k,d,lv*.94)
    play(orch,'horn',k-24,a+.023,d+.26,lv*.851,.13,.35)
    play(orch,'vln',k-12,a+.008,d+.218,.76*lv,-.31,.36)
for at in [34.,38.,46.]:
    play(drum,'crash_hit_ff_loose',-4,at-.044,3.1,.224,-.29,.355)
    play(drum,'susp_hit_softmall_f',-3,at-.026,3.,.159,.26,.28)
    play(drum,'BellTree_Stroke2_v1_Sum',-5,at-.113,1.88,.089,.31,.41)
for at in [31.48,32.96,33.24,33.499,33.75,37.5,37.75,39.5,40.25,40.63,40.92,41.13,43.,43.49,44.75,45.49,45.74]:
    play(drum,'tenor_fff_1',rng.integers(-7,1),at-.018,.754,.289,rng.uniform(-.44,.44),.24)
play(drum,'gong_hit_f',-6,45.952,3.2,.255,.16,.29)
keys(46.01,74,.169,-.16,.844,.4)
keys(46.74,81,.107,.29,.51,.21)

# The third set of bars opens space around the three glass strikes.
watch=[
 (26,[50,57,62,65,69],[62,65,69,74,81],.56),
 (34,[46,53,58,65,69],[58,62,65,70,74],.69),
 (31,[43,50,58,62,69],[62,67,70,74,81],.73),
 (24,[48,55,60,64,67],[60,62,67,72,76],.97),
 (29,[41,48,53,57,65],[65,69,72,77,81],.89),
 (33,[45,52,60,64,72],[60,64,69,72,76],.79),
 (34,[46,53,58,62,69],[58,65,69,74,77],.93),
 (31,[43,50,55,62,67],[62,67,70,74,79],.84),
 (26,[50,57,62,65,76],[62,65,69,74,76],1.056),
 (28,[40,47,55,62,67],[59,62,67,71,76],.84),
 (29,[41,48,57,65,72],[60,65,69,72,77],1.07),
 (24,[48,55,60,67,74],[60,64,67,72,74],.989),
 (26,[50,57,62,65,76],[62,69,74,77,81],1.04)]
for i,(root,ch,arp,lvl) in enumerate(watch):
    at=48+2.*i
    drive(at,root,.292*lvl)
    for k in ch:pad(at,2.174,k,.031*lvl,2060+138*i)
    for j,k in enumerate(ch[:2]):play(orch,'horn',k,at,2.234,.232*lvl,.332-.66*j,.359)
    if i>1:
        play(orch,'tb',ch[0]-12,at,1.94,.254*lvl,-.172,.356)
        lowhit(at,lvl*[0,0,.59,1.19,.68,.62,.98,.684,1.122,.81,1.191,.91,1.04][i])
        kick(at,.283)
    if i in [1,2,3,4,5,6,7,8,9,10,11]:
        for j in range(8):
            sec=at+.25*j;vel=lvl*[1.,.51,.62,.94,.886,.584,.71,.734][j]
            play(orch,'vc',ch[0]-12+[0,0,7,12,0,12,7,0][j],sec,.362,.254*vel,.253)
            play(orch,'st',arp[[0,1,2,4,3,1,2,4][j]],sec,.334,.228*vel,-.29)
        if i>5:kick(at+1.,.266)
    for j in range(8 if i<3 else (12 if i!=12 else 3)):
        index=[0,2,4,3,1,2,1,3,2,0,4,1][j]
        keys(at+j/(4 if i<3 else 6),arp[index]+12,.041+.048*(i<=2),.48*(-1)**j,.138,.47)
for a,k,d in [(48,81,1.41),(49.48,77,.53),(50.,74,1.26),(51.32,77,.677),(52.,79,1.),(53.,81,.5),(53.5,82,.52),(54.,84,1.41),(55.41,79,.62),(56.,81,1.39),(57.4,84,.63),(58.,88,1.06),(59.,84,.547),(59.56,81,.46),(60.,82,1.01),(61.,86,.79),(61.81,84,.67),(62.48,82,.511),(63.,81,.55),(63.54,77,.52),(64.,74,1.27),(65.25,77,.73),(66.,79,.768),(66.75,81,.536),(67.25,83,.73),(68.,84,1.1),(69.061,81,.94),(70.,79,1.),(71.,81,1.),(72.,86,1.87)]:
    lv=np.interp(a,[48.,49.,53.8,56.,58.,60.,63.92,65.,68.,72.],[.138,.092,.247,.204,.219,.24,.17,.19,.259,.271])
    bow(a,k,d,lv)
    if a>49:play(orch,'horn',k-24,a+.031,d+.211,lv*.723,.14,.35)
    if a>=53:play(orch,'vln',k-12,a+.016,d+.224,lv*.78,-.29,.348)
for at in [54.,60.,64.26,68.,72.]:
    play(drum,'susp_hit_softmall_f',-3,at-.026,3.,.154,.26,.33)
    play(drum,'BellTree_Stroke2_v1_Sum',-5,at-.114,1.88,.079,.31,.41)
for at in [54.,64.23,68.,72.]:
    play(drum,'crash_hit_ff_loose',-5,at-.026,3.1,.203,-.29,.36)
for at in [49.42,50.749,51.491,52.756,53.161,53.49,53.744,55.5,56.74,57.5,59.5,61.5,63.25,63.5,63.75,65.52,66.65,67.,67.26,67.5,67.76,68.766,69.49,70.746,71.29,71.491,71.78]:
    play(drum,'tenor_fff_1',rng.integers(-7,1),at-.019,.74,.296,rng.uniform(-.44,.44),.251)
keys(72.006,74,.134,-.19,.871,.484)
keys(72.773,81,.092,.24,.66,.277)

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
# Three breaths: stellar collapse, surf, flecks moving in the breeze.
passby(.67,2.51,.064,-.4,46,427)
passby(2.62,1.54,.064,.37,73,1351)
t=times(.98)
riser=(noise(t,195,6500)*.56+noise(t,224,3100)*.7)
riser+=.27*np.sin(2*pi*(91*t+87*t*t+160*t**6))
add(fx,2.009,riser*t**2.56*envelope(t,.06,.087),.116,0,.26)
t=times(4.85)
phase=2*pi*(34.1*t+10.6*(1.-np.exp(-t*6.38))+.94*(1-np.exp(-63.*t)))
shock=(np.sin(phase)+.35*np.sin(phase*2.004)+.19*np.sin(3.018*phase))
shock=np.tanh(1.19*shock)*envelope(t,.006,.82)*np.exp(-1.78*t)
add(fx,3.014,shock,.76,.0,.18)
for side in [-1,1]:
    low=noise(t,49,184)+.22*noise(t,230,640)
    crash=noise(t,430,12900)*.47+noise(t,530,5400)*.5
    i0=3.016+side*.012
    add(fx,i0,(low*.274*np.exp(-1.13*t)+crash*.214*np.exp(-1.69*t))*envelope(t,.019,.39),.84,.64*side,.29)
    add(fx,i0+.075,(.65*low+.56*crash)*S(t/.56)*np.exp(-t*.64)*envelope(t,.118,.76),.157,.73*side,.25)
for j in range(4):
    passby(3.63+j*.457,1.76,.062-.007*j,.76*(-1)**j,87,2930)
for side in [-1,1]:
    t=times(9.8)
    foam=noise(t,322,8990)*.48+noise(t,114,1880)*.58
    wash=noise(t,75,415)*.58+noise(t,312,1153)*.29
    sea=.28+.72*(.5+.5*np.cos(t*2.221-.74+.36*side+.4*np.sin(t*1.241)))**1.94
    air=(wash*(.36+.67*sea)+foam*sea)*envelope(t,1.62,3.86)
    add(fx,5.+.034*side,air,.091 if side>0 else .075,.78*side,.151)
passby(6.34,2.76,.061,.6,195,6496)
passby(11.67,3.5,.043,-.47,232,6377)
passby(14.36,4.1,.033,.59,250,8104)
for i in range(562):
    at=rng.triangular(11.56,14.13,17.)
    t=times(.023)
    f=rng.uniform(1900.,7850.)
    grain=(np.sin(2*pi*f*t)+noise(t,900,11300))*.57*np.exp(-t*442.)*envelope(t,.00016,.007)
    add(fx,at,grain,rng.uniform(.008,.049),rng.uniform(-.95,.92),.26)
strike(16.66,hz(86),.101,.08)
# From a soft granular rattle into the high strings. The colour change is continuous.
for j in range(680):
    start=rng.triangular(17.56,18.92,21.28)
    dt=times(.055)
    freq=rng.choice([1211.,1790.,2356.,3070.,4184.])*rng.uniform(.9,1.2)
    grain=noise(dt,1200,9900)*.77+np.sin(2*pi*freq*dt)*.48
    env=np.exp(-dt*rng.uniform(160,394))*envelope(dt,.00021,.017)
    add(fx,start,grain*env,rng.uniform(.014,.071),rng.uniform(-.93,.75),.27)
passby(19.02,2.89,.052,-.64,372,10231)
passby(20.87,3.86,.072,.57,72,1880)
rise=times(2.19)
add(fx,19.81,(noise(rise,540,8980)+.73*noise(rise,123,1350))*S(rise/2.2)**3*envelope(rise,.01,.082),.093,.06,.47)
for at,size in [(22.,1.),(27.98,.86)]:
    u=times(2.68)
    ph=2*pi*(36.8*u+5.7*(1.-np.exp(-8.57*u)))
    hit=(np.sin(ph)+.21*np.sin(2*ph)+noise(u,42,131)*.42)*np.exp(-1.93*u)*envelope(u,.006,.44)
    add(fx,at,hit,.43*size,-.025,.12)
for a,v in [(21.4,.046),(22.73,.059),(23.36,.036),(24.76,.079),(25.81,.046),(26.51,.082)]:
    passby(a,1.09,v,.68,63,1738)
    passby(a+.066,.65,v*.29,.76,217,7117)
for side in [-1,1]:
    u=times(5.47)
    roar=(noise(u,48,253)+.41*noise(u,230,1975)+.09*noise(u,2410,9150))*S(u/4.15)*envelope(u,.53,.86)
    add(fx,24.55,roar,.092,.7*side,.12)
# Thermal surf, a rock face, wind in ice crystals, followed by breaking water.
passby(19.536,2.16,.089,.87,137,4866)
passby(20.793,2.76,.063,.74,81,3482)
for sec,span,gain,pan,lo,hi in [(29.873,4.12,.117,-.63,42,538),(31.5,3.03,.126,.61,106,2966),(32.8,3.6,.117,-.78,47,1371),(33.819,1.81,.093,.9,218,8103),(34.18,2.39,.09,.71,85,2131),(37.693,2.97,.102,.69,108,2148),(38.49,2.04,.082,-.81,245,5432),(40.374,1.96,.11,.66,119,3854),(41.644,3.51,.119,.74,61,1920)]:
    passby(sec,span,gain,pan,lo,hi)
for j in range(125):
    a=rng.triangular(29.11,31.034,33.41)
    t0=times(.048)
    y=(noise(t0,1411,8412)+noise(t0,203,1374))*np.exp(-t0*204)*envelope(t0,.0003,.003)
    add(fx,a,y,rng.uniform(.007,.051),rng.uniform(-.97,.97),.213)
for a in [32.59,33.009,33.669,37.485,39.391,40.164,40.666,41.061,41.334]:
    t0=times(.54)
    rattle=np.abs(noise(t0,24,75))
    y=(noise(t0,119,716)+.63*noise(t0,1132,5942))*np.exp(-t0*13.)*rattle*envelope(t0,.002,.06)
    add(fx,a,y,.112,rng.uniform(-.74,.74),.31)
for side in [-1,1]:
    u=times(7.28)
    y=(noise(u,86,1556)+.39*noise(u,2135,11844))*envelope(u,.7,.83)
    add(fx,33.001+.41*side,y,.032,.83*side,.14)
    u=times(6.94)
    surf=(noise(u,52,224)*.81+noise(u,219,1791)+noise(u,1912,11448)*.521)
    y=surf*(.52+.67*np.sin(u*1.146+.33*side)**2)*envelope(u,1.77,.59)
    add(fx,40.848+.14*side,y,.063,.86*side,.093)
passby(44.091,4.498,.076,-.44,132,6599)

# A stream of sand, the glass wall, the brass focus gear and the calcium-white stone impacts.
for side in [-1,1]:
    u=times(7.681)
    sand=(noise(u,1987,8581)+.54*noise(u,4107,13816))*envelope(u,1.14,1.87)
    moving=np.interp(u,[0.,2.57,4.13,6.,7.681],[.004,.041,.057,.021,.004])
    add(fx,48.873,sand*moving,1.,side*.641-.197,.139)
for j in range(1103):
    at=rng.triangular(48.7,51.275,54.74)
    x=rng.uniform(-.741,.682)
    u=times(.023)
    tone=(noise(u,1312,11431)+.71*np.sin(2*pi*u*rng.uniform(1879.,6231.)))*np.exp(-u*397.)
    add(fx,at,tone*envelope(u,.000226,.001),rng.uniform(.016,.094),x,.081)
for j in range(8):
    a=50.+j*.5
    strike(a,2291. if j%2 else 1480.,.043 if j%2 else .052,-.27)
for a,k,l,p in [(53.826,880,.123,-.261),(54.16,1318.5,.069,.362),(57.423,1174.66,.087,.241),(60.051,1318.49,.058,.13),(63.91,880.,.074,.0)]:
    strike(a,k,l,p)
for j in range(61):
    a=57.675+.041*j+.00053*j*j
    u=times(.053)
    click=(np.sin(u*2*pi*(634.+rng.uniform(-37.,37.)))+.92*noise(u,1614,4572))*np.exp(-u*128.)
    add(fx,a,click*envelope(u,.0007,.026),.032+.012*(j%6==1),.396-.005*j,.261)
for a,dur,lv,pan,lo,hi in [(49.272,2.37,.059,.64,111,1271),(53.91,1.81,.102,-.76,73,1473),(55.1,2.68,.069,.66,53,811),(58.518,2.72,.082,.71,116,3211),(60.878,2.48,.045,-.56,68,938),(63.986,2.117,.076,.741,278,6742),(64.321,1.937,.097,-.463,42,671),(66.04,3.21,.093,.76,64,1612),(68.184,2.81,.139,-.723,71,1266),(71.12,3.81,.091,.851,84,2793),(73.321,1.27,.098,-.527,246,6837)]:
    passby(a,dur,lv,pan,lo,hi)
for k in range(10):
    a=64.4+(.532*k-.016*k*k)
    strike(a,(326.+31.*k),.092,(-1)**k*.568)
    passby(a,.611,.055,(-1)**k*.79,112,1871)
for side in [-1,1]:
    u=times(6.42)
    roar=(noise(u,41,356)+.447*noise(u,126,1493)+.21*noise(u,2791,11691))*envelope(u,.812,.86)
    add(fx,67.566,roar,.079,.8*side,.189)
for j in range(410):
    a=rng.triangular(68.31,70.86,73.302)
    u=times(.121)
    hit=(noise(u,173,1147)+noise(u,2933,7968))*np.exp(-u*82.)*envelope(u,.00027,.016)
    add(fx,a,hit,rng.uniform(.019,.086),rng.uniform(-.619,.67),.23)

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
side=(1.-.185*np.exp(-(T%.5)*12.))
music=drum*.84+(orch*.92+band+bright*.93)*side[:,None]+bass*(1.-.74*np.exp(-(T%.5)*19.))[:,None]
music+=room(wet,2.37)*.91
foley=fx*.83
music*=((1.-.62*S((T-2.41)/.458)+.62*S((T-2.93)/.114))*(1.-.45*S((T-16.19)/1.87)+.45*S((T-18.02)/3.78)))[:,None]
music=filter(music,29,'highpass')
foley=filter(foley,31,'highpass')
mix=music+foley
meter=pyln.Meter(sfreq)
target=-13.5
gain=10**((target-meter.integrated_loudness(mix))/20)
# Stereo-linked lookahead limiter preserves both exportable stems.
peak=np.abs(mix).max(axis=1)*gain
loud=maximum_filter1d(peak,3501)
comp=uniform_filter1d(1/np.maximum(1.,loud/.805),1301)
mult=(gain*comp*S(T/.004)*S((74.-T)/1.04))[:,None]
music*=mult;foley*=mult
final=music+foley
print('LUFS',round(meter.integrated_loudness(final),2),'peak',abs(final).max(),'drums',round(drum.std(),3),'strings',round(orch.std(),3),'pads',round(band.std(),3),'fx',round(foley.std(),3))
for name,bus in [('Score',music),('Foley',foley),('Soundtrack',final)]:
    sf.write('render/movement/'+name+'.wav',bus,sfreq,subtype='PCM_24')


