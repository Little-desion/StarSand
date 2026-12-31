"""Far Shore, fourth movement. Original score composed directly on the project's 120 BPM sample rig."""
from pathlib import Path
from math import sin
orig=Path('../V9/music.py').read_text()
rig=orig[:orig.index('# Low pedal')].replace('count=sfreq*74','count=sfreq*40').replace('T=times(74.)','T=times(40.)')
exec(rig)
rng=np.random.default_rng(1944301)
exec(orig[orig.index('def passby('):orig.index('# Three breaths')])
exec(orig[orig.index('def room('):orig.index('for offset,gain')])
meter=pyln.Meter(sfreq)
# Two-second pre-roll starts at 72s. Keep room decay for the following chapter.
chords=[
(26,[50,57,62,65,69],.44),
(26,[50,57,65,69,76],.81),(22,[46,53,62,65,72],.88),(24,[48,55,60,64,67],.948),
(33,[45,52,60,65,69],.486),(34,[46,53,62,65,69],.82),(29,[41,48,57,60,67],.97),
(31,[43,50,58,62,69],.96),(24,[48,55,64,69,74],.893),(28,[40,47,55,62,67],.811),
(29,[41,48,57,65,72],.99),(31,[43,50,58,65,70],1.04),(26,[50,57,62,65,69],1.011),
(29,[41,48,57,60,67],1.018),(34,[46,53,58,62,69],1.105),(24,[48,55,64,67,74],1.026),
(33,[45,52,57,60,67],.537),(22,[46,53,58,62,69],.914),(26,[50,57,62,69,76],1.071),
(26,[50,57,62,65,69],.52)]
for bar,(root,harmony,lv) in enumerate(chords):
 a=bar*2.
 drive(a,root,.273*lv)
 for k in harmony:pad(a,2.079,k,.028*lv,1430+int(1410*lv))
 if bar>0:
    for j,k in enumerate(harmony[:2]):
        play(orch,'horn',k,a,2.19,.241*lv,.33-.66*j,.29)
    if bar not in (4,8,9,16,19):
        play(orch,'tb',harmony[0]-12,a,1.76,.239*lv,-.113,.46)
        lowhit(a,lv*(1.29 if bar in (5,11,14,18) else .937),rng.uniform(-.45,.32))
        kick(a,.258)
    if bar in (1,2,3,5,6,7,10,11,12,13,14,15,17):
        for v in [.75,1.25] if bar in (6,13,14,15) else [1.]:kick(a+v,.205*lv)
        for j in range(8):
            s=a+j*.25
            amp=lv*[1.,.591,.713,.991,.714,.607,.847,.531][j]
            play(orch,'vc',harmony[0]-12+[0,7,12,0,7,0,12,7][j],s,.311,.286*amp,.231,.253)
            if bar!=1:play(orch,'st',harmony[[2,3,1,4,1,2,3,4][j]]+7*(j==5)*(bar in (12,14,15)),s,.34,.191*amp,-.268,.21)
            if bar in (2,3,7,10,11,12,13,14,15):hat(s+.124,.062*amp,j==7)
        if bar in (3,5,6,7,10,11,12,13,14,15,17):
            clap(a+1.5,.239*lv)
    if bar!=16:
        ns=8 if bar in (1,2,3,4,8) else 12
        for j in range(ns):
           p=[0,2,3,1,4,2,3,2,0,1,3,2][j]
           amp=.073 if bar not in (4,9,10) else .128
           keys(a+(2./ns)*j,harmony[p]+12,amp*lv,(-1)**j*.51,.147,.527)
# The quiet high harmonics at contact open into a phrase with a long delayed resolution.
for t0,k,d in [(1.61,81,.47),(2.,77,1.11),(3.14,76,.39),(3.534,74,.479),(4.,77,1.54),(5.492,69,.602),(6.,72,.83),(6.752,76,1.52),(8.509,76,1.04),(9.51,81,.47),(10.,82,1.567),(11.42,81,.659),(12.,84,1.071),(13.,81,.528),(13.489,77,.56),(14.,79,1.32),(15.26,82,.778),(16.,81,1.912),(18.,79,1.014),(18.981,76,.512),(19.485,74,.604),(20.,72,1.034),(21.,76,.59),(21.53,77,.49),(22.,82,1.33),(23.221,81,.789),(24.,86,1.93),(26.,84,.97),(26.976,79,.512),(27.483,81,.548),(28.,82,1.22),(29.071,77,.694),(29.749,74,.302),(30.,76,1.341),(31.17,79,.728),(32.,81,.972),(33.415,84,.53),(34.,86,1.566),(35.497,88,.566),(36.,89,1.531),(37.486,88,.577),(38.,86,1.824)]:
    v=np.interp(t0,[1.61,3.,6.,8.414,10.,13.4,16.6,19.,24.,29.,31.,32.3,34.,36.],[.097,.189,.195,.078,.203,.228,.161,.214,.271,.242,.224,.099,.244,.256])
    bow(t0,k,d,v)
    if 10.<=t0<16. or 23.97<=t0<32. or t0>=34.:
        play(orch,'horn',k-24,t0,d+.123,.214,.111,.36)
for t0 in [2.,4.,6.,10.,11.5,14.02,17.,22.,24.,26.,27.,28.,30.,31.244,33.886,34.491,36.]:
    play(drum,'tenor_ff_2',-1.4,t0,.691,.388,.269,.246)
for a in (4.75,6.25,14.237,14.72,15.244,22.241,23.726,26.476,29.242,31.75,34.259,35.736):
    clap(a,.128)
for a in (22.,24.,28.,34.4,36.):
    play(drum,'BDrumNewhit_v7_rr1_Sum',-7,a,2.17,.78,-.026,.314)
# Wire array dissolves into staggered attacks on the four metallic pitches.
for j in range(36):
 a=15.2+j*.078547
 k=[50,57,62,65,69,74,76,81,86][(j//4+j%4)%9]
 keys(a,k,.126+(.041 if j%4==0 else .0),-.798+.0456*j,.188,.847)
for j in range(10):
 a=31.92+j*.223
 keys(a,[57,64,67,72][j%4],.204,.66*(-1)**j,.271,.623)
for time0,s,d in [(8.349,86,.83),(9.692,81,.712),(16.,81,1.13),(18.886,88,1.138),(22.,82,.641),(32.,69,.489),(34.467,86,1.3),(36.,89,.964)]:
 keys(time0,s,.221,.161,d,.464)
# Acoustic Foley. Use shaped noise for the melt, contact ring, wire cut, charge and coolers.
for a,d,g,p,l,hz0 in [(1.78,2.26,.166,-.59,145,2434),(3.389,1.917,.183,.58,93,1252),(4.947,.926,.168,-.76,166,1374),(5.526,.816,.099,.73,132,1843),(6.311,1.234,.111,.57,73,947),(7.47,1.74,.085,-.44,72,673),(10.54,2.73,.117,-.67,118,1180),(12.791,2.536,.123,.68,84,938),(14.788,2.42,.083,-.5,495,6411),(16.,1.54,.14,.68,1771,9811),(18.416,2.6,.107,-.68,161,1217),(19.57,2.88,.135,.69,301,4326),(22.546,2.914,.25,.772,46,981),(23.377,1.43,.243,-.58,137,1221),(26.204,2.371,.142,.82,96,886),(29.891,2.15,.174,-.467,56,1457),(31.652,1.371,.22,-.83,57,891),(34.834,2.64,.241,.257,82,1891),(36.556,3.07,.184,.694,54,1426)]:
 passby(a,d,g,p,l,hz0)
for a,f0,p in [(2.,221.,.21),(3.522,659.,-.29),(4.018,521.,-.41),(5.092,875.,-.74),(6.12,422.,.46),(8.411,583.,.0),(15.019,332.,-.65),(20.11,928.,.51),(32.531,961.,.147)]:
 strike(a,f0,.092 if a!=8.411 else .219,p)
for j in range(62):
 a=14.77+.0376*j
 strike(a,271+j*8.738,.018,.574*sin(1.8*j))
for side0 in (-1.,1.):
 u=times(7.01)
 y0=noise(u,49,439)*.071+noise(u,636,2367)*.009
 add(fx,1.04,y0*envelope(u,1.273,1.566),.83,side0*.63,.091)
 u=times(6.28)
 whirr=np.sin(2*pi*(83*u+11.7*u*u+.63*np.sin(u*3.1)))+.381*np.sin(2*pi*(162*u+24.05*u*u))
 add(fx,8.324,whirr*envelope(u,1.24,1.068),.036,.54*side0,.106)
 u=times(9.2)
 cooler=(noise(u,37,231)*.971+noise(u,331,1078)*.359+noise(u,1723,4457)*.144)*(.7+.26*np.sin(u*6.5+side0))
 add(fx,29.1,cooler*envelope(u,2.38,.894),.113,side0*.616,.187)
# First vents are barely audible below the bows. The short attacks align with the spanning buses.
for i,(a,tau) in enumerate([(24.83,.752),(25.29,.563),(26.09,.617),(26.61,.791),(27.37,.942),(28.17,.781),(28.62,.589),(29.13,.51),(29.45,.463),(29.981,.539),(30.38,.637),(30.94,.569),(31.481,.416),(31.714,.591),(32.07,.612)]):
 u=times(tau)
 sig=(np.sin(pi*u/tau)**2)*(.53*noise(u,51,361)+.28*noise(u,442,1807+.16*i**3)+.107*noise(u,1539,7493))
 gain=.039 if i<8 else .063
 add(fx,a-.5*tau,sig,gain,(-1)**i*.668*(2*S(u/tau)-1.),.114)
 strike(a+.013,201.33*2**((i%4)/8.),.013 if i<8 else .027,(-1)**i*.61)

for offset,gain in [(.375,.317),(.625,.173),(.875,.103)]:
 k=int(offset*sfreq)
 bright[k:]+=bright[:-k,::-1]*gain
music=drum*.837+(orch*.971+band+bright*.797)*(1.-.17*np.exp(-(T%.5)*14.))[:,None]+bass*(1.-.73*np.exp(-(T%.5)*20.))[:,None]+room(wet,2.36)*.862
music=filter(music,29,'highpass')
foley=filter(fx,27,'highpass')
music*=10**((-14.82-meter.integrated_loudness(music[sfreq*2:]))/20.)
foley*=10**((-22.91-meter.integrated_loudness(foley[sfreq*2:]))/20.)
# Cross the former proof's outro without windowing the new downbeat.
r=sfreq
A=sf.read('../V9/render/Score.wav')[0]
B=sf.read('../V15/render/Foley.wav')[0]
for dst,orig0 in [(music,A),(foley,B)]:
 dst[:2*r]*=S((T[:2*r]-.552)/1.203)[:,None]
 dst[:2*r]+=orig0[-2*r:]
full=music+foley
pk=maximum_filter1d(np.abs(full).max(axis=1),3211)
gain=uniform_filter1d(np.minimum(1.,.803/(pk+.0000007)),1067)
music*=gain[:,None]
foley*=gain[:,None]
for name,bus,org in [('Score',music,A),('Foley',foley,B),('FinalMix',music+foley,A+B)]:
 sf.write('render/'+name+'Handle.wav',bus,r,subtype='PCM_24')
 master=np.concatenate([org[:-2*r],bus[:38*r]])
 master[-r:]*=(1.-S((np.arange(r)/r-.126)/.87))[:,None]
 assert np.isfinite(master).all() and np.max(abs(master))<.995 and master[-36*r:].std()>.015
 print(name,meter.integrated_loudness(master),np.max(abs(master)),flush=True)
 sf.write('render/'+name+'.wav',master,r,subtype='PCM_24')

