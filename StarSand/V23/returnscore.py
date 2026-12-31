"""第六乐章 · 回头. New music performed on the film's existing sample rig.
The pickup is taken from bar 71. Score time zero here is 02:20:00."""
from pathlib import Path
src=Path('farshore.py').read_text()
exec(src.split('# Two-second pre-roll')[0])
rng=np.random.default_rng(2317)
changes=[
 (31,[43,50,58,62,69],.817),(24,[48,55,64,67,74],1.022),
 (26,[50,57,62,65,69],1.16),(22,[46,53,62,65,69],1.043),
 (29,[41,48,60,65,69],.943),(24,[48,55,62,64,67],.731),
 (26,[50,57,62,65,76],.364),(22,[46,53,62,65,69],.669),
 (29,[41,48,57,60,67],.913),(24,[48,55,60,64,67],1.021),
 (31,[43,50,58,65,70],1.123),(26,[50,57,62,65,69],1.024),
 (22,[46,53,60,65,69],1.16),(24,[48,55,62,64,67],1.142),
 (33,[45,52,57,60,67],.689),(22,[46,53,60,65,69],.832),
 (31,[43,50,58,62,69],.964),(24,[48,55,62,67,72],1.042),
 (21,[45,52,57,61,64],1.039),(26,[50,57,62,66,69],.981)]
for i,(k,H,v) in enumerate(changes):
    a=2.*i
    if i!=6:drive(a,k,.276*v)
    for j,m in enumerate(H):
        pad(a,2.081 if i!=19 else .901,m,.0293*v,1666+1729*v,(-1)**j*.078)
    if i not in (6,):
        for side,j in zip([-.48,.391],H[:2]):
            play(orch,'horn',j,a,2.221 if i!=19 else 1.025,.228*v,side,.34)
        if i!=7:play(orch,'tb',H[0]-12,a,1.86 if i!=19 else 1.096,.241*v,-.136,.44)
    if i in (1,2,3,4,7,8,9,10,11,12,13,15,16,17,18,19):
        lowhit(a,v*(.91 if i in (1,3,4,9,11,13,17) else (.514 if i in (7,15) else 1.27)),rng.uniform(-.69,.48))
        kick(a,.279*v)
        if i in (1,3,4,8,9,10,11,12,13,16,17,18):
            kick(a+1.,.22*v)
            if i in (3,4,10,11,12,13,16,17,18):clap(a+1.5,.19*v)
    if i in (0,6,19):continue
    for j in range(8):
        b=a+.25*j
        lv=v*[1.,.61,.78,.982,.87,.569,.951,.61][j]
        if i<5 or i in (8,9,10,11,12,13,16,17,18):
            play(orch,'vc',H[0]-12+[0,7,12,0,7,0,12,7][j],b,.339,.306*lv,.229,.264)
        if i in (1,2,3,4,10,11,12,13,17,18):
            play(orch,'st',H[[2,3,1,4,2,3,4,1][j]],b,.306,.211*lv,-.286,.225)
            hat(b+.125,.037*lv,j==7)
        if i in (5,7,8,9) and j%2:continue
        keys(b,H[[2,0,4,3,2,1,3,4][j]]+12,.083*lv,(-1)**j*.46,.173,.514)
        if i in (1,2,3,11,12,13,14,15,16,17,18):keys(b+.125,H[[0,3,1,4,2,3,0,2][j]]+12,.044*v,(-1)**(j+1)*.49,.16,.412)
# The first four pitches of the opening cue are heard again at the turn.
# The strings climb; the horns reach the same note an octave below them.
song=[(1.96,88,1.481),(3.396,84,.64),(4.,86,1.077),(5.142,89,1.43),
      (6.524,86,.514),(7.,81,.528),(7.5,77,.589),(8.,79,1.45),
      (9.49,77,.488),(9.961,76,1.719),(12.,69,.994),
      (13.,72,.51),(13.5,76,.5),(14.,74,1.52),(15.512,69,.523),
      (16.,72,1.476),(17.482,77,.535),(18.,79,1.335),(19.317,84,.699),
      (20.,82,1.448),(21.425,79,.592),(22.,81,1.331),(23.298,84,.725),
      (24.,86,1.45),(25.45,89,.591),(26.,88,1.863),
      (28.,84,1.513),(29.49,81,.512),(30.,77,1.48),(31.46,74,.55),
      (32.,79,1.319),(33.282,81,.736),(34.,84,1.041),(35.,86,.994),
      (36.,88,1.171),(37.11,85,.918),(38.,86,.91)]
for a,k,d in song:
    level=np.interp(a,[2,5,9,10,12,14,16,20,24,26,28,32,36,38],[.241,.29,.206,.159,.104,.143,.217,.267,.289,.294,.153,.18,.24,.29])
    bow(a,k,d,level)
    if a<8 or 15.95<a<28 or a>=31.98:
        play(orch,'horn',k-24,a-.014,d+.139,.234,.10,.371)
    if 19.<a<=26.1 or a>=33.9:play(orch,'vln',k-12,a+.06,d+.19,.151,-.393,.335)
for a,k in [(10.,76),(11.475,72),(12.,69),(13.,72),(13.5,76),(14.,74),(15.5,69),(16.,72),(27.977,84),(29.49,81),(30.,77),(31.45,74),(38.,74)]:
    keys(a,k,.142,-.211,.578,.637)
# The front opens. Accent the crossing itself instead of jumping to the bar.
for j in range(9):
    play(drum,'tenor_ff_2',-6+.67*j,3.739+.158*j,.291,.123+.026*j,.43*(-1)**j,.237)
for at,v in [(5.157,1.51),(19.986,.68),(23.986,.719),(37.993,.795)]:
    lowhit(at,v,-.71)
    kick(at,.21)
    play(drum,'susp_hit_softmall_f',-1,at-.042,2.92,.224*v,.29,.32)
    play(drum,'gong_hit_f',-4,at,3.12,.191*v,-.202,.36)
play(drum,'crash_hit_ff_loose',-1,5.103,3.86,.192,-.413,.28)
for j in range(12):
    a=36.+j/6.
    play(drum,'tenor_ff_2',-5+.274*j,a,.291,.11+j*.012,.27*(-1)**j,.238)
    keys(a, [69,73,76,81,85,88][j%6],.087,(-1)**j*.64,.155,.23)
# Near hemispheric noise follows the wake, then clears for the return.
for a,d,l,p,lo,hi in [
(2.03,3.87,.139,-.81,62,671),(3.106,1.54,.096,.72,211,3651),(4.16,3.221,.103,-.69,112,2273),
(4.797,1.533,.119,.57,94,3486),(5.464,1.91,.341,.48,43,1004),(6.087,1.387,.141,-.81,362,5589),
(6.54,3.19,.194,.67,97,2329),(7.786,4.17,.141,-.813,52,541),(8.31,2.31,.104,.92,376,4619),
(10.47,4.13,.11,.6,71,1187),(11.56,1.83,.073,-.97,187,2193),
(13.72,4.782,.107,.867,59,544),(15.19,1.887,.096,-.78,395,5127),
(16.72,5.27,.122,-.934,85,1760),(19.944,7.33,.132,.714,37,642),(24.73,6.12,.114,-.36,126,1419),
(27.55,2.77,.092,.62,261,3356),(29.44,2.68,.079,-.77,641,7660),(30.27,5.328,.093,.704,80,1463),
(35.876,5.917,.111,.749,54,581),(37.46,2.73,.127,-.826,127,1895),(38.235,1.226,.159,-.583,386,4260)]:
    passby(a,d,l,p,lo,hi)
for p in [-.695,.695]:
    for a,d,x,l,lo,hi in [(.546,11.2,1.59,.068,44,337),(12.,15.98,2.21,.034,45,617),(26.,12.923,2.82,.047,74,1440)]:
        u=times(d)
        y=.94*noise(u,lo,hi)+.32*noise(u,hi,hi*3.8)+.111*noise(u,2289,5442)
        add(fx,a,y*envelope(u,x,1.56)*(.87+.29*np.sin(u*1.67+p)),l,p,.068)
    for i in range(34):
        passby(rng.uniform(1.33,10.475),rng.uniform(.243,1.317),rng.uniform(.004,.028),p*1.24,rng.uniform(285,887),rng.uniform(3764,6632))
    for i in range(51):
        a=rng.uniform(4.962,9.771)
        u=times(rng.uniform(.028,.187))
        t1=u/u[-1]
        add(fx,a,(.74*noise(u,611,7124)+np.sin(2*pi*(783*u+3907*u**2))*.16)*np.sin(pi*t1)**2.3,rng.uniform(.003,.018),p*1.26*(2*t1-1.),.087)
u=times(3.247)
add(fx,5.156,(np.sin(2*pi*(36.6*u+5.04*(1.-np.exp(-u*16.))))+.21*noise(u,90,1388))*np.exp(-1.64*u)*envelope(u,.011,.283),.572,.016,.373)
# Irregular taps among the circuit traces. The stereo field contracts on the last pulse.
for j in range(56):
    b=27.19+j*.253-.00089*j*j
    if b>38.8:break
    s=(-1)**j
    pitch0=hz([62,67,69,72,74,77,76,79][j%8])
    a=(.019+.021*S((b-31.)/3.7))*(1.33 if j%4==0 else .88)
    strike(b,pitch0,a,s*.745*(1-S((b-36.)/2.791)))
    passby(b+.127,.316,a*.274,s*.746,441,6571)
for j in range(7):
    n=36.88+.326*j
    for side in [-1.,1.]:passby(n,.844,.038,side*(.9-.126*j),189+14*j,3642+167*j)
def grain(a,v,p):
    u=times(.157)
    ring=sum(np.sin(2*pi*f*u)*np.exp(-u*k)*w for k,f,w in [(108.,791.,.693),(81.,1624.,.47),(228.,4379.,.71),(67.,692.,.414)])
    toc=noise(u,947,13587)*np.exp(-312.*u)+ring+np.sin(2*pi*(182*u+.82*(1-np.exp(-141*u))))*np.exp(-69.*u)
    add(fx,a,toc*envelope(u,.00026,.019),v,p,.178)
grain(11.981,.229,.4)
grain(12.069,.036,-.31)
# Clear the hall before the die goes out. Leave the attack intact at 02:59.12.
for offset,gain in [(.375,.317),(.625,.173),(.875,.103)]:
    k=int(offset*sfreq)
    bright[k:]+=bright[:-k,::-1]*gain
music=drum*.837+(orch*.971+band+bright*.797)*(1.-.17*np.exp(-(T%.5)*14.))[:,None]+bass*(1.-.73*np.exp(-(T%.5)*20.))[:,None]+room(wet,2.36)*.862
music=filter(music,29,'highpass')
music*=((1.-.443*S((T-4.587)/.42)*(1.-S((T-5.13)/.093)))*(1.-.924*S((T-38.57)/.499))*(1.-S((T-39.081)/.914)))[:,None]
music*=10**((-14.77-meter.integrated_loudness(music[sfreq*2:]))/20.)
foley=filter(fx,27,'highpass')
foley*=10**((-22.978-meter.integrated_loudness(foley[sfreq*2:]))/20.)
foley*=((1.-.96*S((T-38.683)/.407))*(1.-S((T-39.108)/.873)))[:,None]
fx.fill(0.)
r=sfreq
# The same mineral contacts used on the slope. Most arrive before the
# last grain lands and one rolls along the glass as the image goes out.
grain(39.123,.086,.021)
u=times(.82)
add(fx,39.123,(.31*np.sin(2*pi*587.34*u)+np.sin(2*pi*293.66*u))*np.exp(-u*7.98)*envelope(u,.002,.127),.024,-.01,.0)
def surface(x,y,a):return S((a-x)/(y-x))
def pour(g,a,p,m):add(fx,a,g,m,p)
R=r
old=Path('../V15/mix.py').read_text()
exec(old[old.index('def contact('):old.index('# Retain the original')].replace('signal.','sp.').replace('*=S(', '*=surface(').replace('1.-S(', '1.-surface('))
for i in range(287):
    at=rng.triangular(38.378,38.85,39.099)
    contact(at, rng.uniform(.003,.029), rng.uniform(.09,.82), rng.uniform(-.749,.749),.67)
for a,m,c,p,v in [(39.124,.222,.28,.027,.96),(39.236,.061,.412,-.073,.69),(39.293,.028,.538,-.12,.44),(39.322,.014,.51,-.138,.24),(39.337,.009,.471,-.149,.183)]:
    contact(a,m,c,p,v)
for i in range(21):
    a=rng.uniform(39.145,39.356)
    contact(a,rng.uniform(.002,.012)*(1.-S((a-39.175)/.186)),rng.uniform(.21,.689),-.11,.361)
foley+=fx
A=sf.read('../V22/render/Score.wav')[0]
B=sf.read('../V22/render/Current.wav')[0]
base=sf.read('../V21/render/Gale.wav',start=140*r)[0]
extra=B[140*r:]-base
for bus,hand in [(music,'Score'),(foley,'Gale')]:
    tail=sf.read('../V21/render/'+hand+'Handle.wav',start=32*r)[0]
    assert len(tail)==4*r
    if hand=='Gale':
        tail[:2*r]+=extra*(1.-S((T[:2*r]-1.52)/.396))[:,None]
    cross=S((T[:4*r]-.918)/2.66)[:,None]
    bus[:4*r]=tail*(1.-cross)**.729+bus[:4*r]*cross**.729
pk=maximum_filter1d(np.abs(music+foley).max(axis=1),3211)
gain=uniform_filter1d(np.minimum(1.,.814/(pk+.0000007)),1067)
music*=gain[:,None]
foley*=gain[:,None]
for name,bus,org in [('Score180',music,A),('Current180',foley,B),('ReviewMix',music+foley,A+B)]:
    master=np.concatenate([org[:140*r],bus])
    print(name,'full',meter.integrated_loudness(master),np.max(abs(master)),'ending',meter.integrated_loudness(bus[2*r:]),np.max(abs(bus)),flush=True)
    assert len(master)==180*r and np.isfinite(master).all() and np.max(abs(master))<.998 and master[-16*r:].std()>.019
    sf.write('render/'+name+'.wav',master,r,subtype='PCM_24')

