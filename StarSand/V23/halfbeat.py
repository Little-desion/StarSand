"""远岸 • 半秒. Original fifth movement on the film's orchestral rig, 120 BPM, 2 s pickup."""
from pathlib import Path
src=Path('farshore.py').read_text()
exec(src.split('# Two-second pre-roll')[0].replace('sfreq*40','sfreq*36').replace('times(40.)','times(36.)'))
rng=np.random.default_rng(212021)
chords=[
(26,[50,57,62,65,69],.45),(26,[50,57,65,69,76],.65),
(22,[46,53,62,65,69],.81),(24,[48,55,60,64,67],.84),
(29,[41,48,57,65,72],.96),(28,[40,47,55,62,67],.934),
(26,[50,57,62,65,69],1.04),(22,[46,53,58,65,69],1.01),
(21,[45,52,60,64,70],1.12),(21,[45,52,61,64,70],.69),
(26,[50,57,62,65,69],1.06),(26,[50,57,62,65,69],.45),
(22,[46,53,58,62,69],.6),(24,[48,55,60,64,69],.879),
(26,[50,57,62,65,69],.934),(29,[41,48,57,60,67],1.071),
(31,[43,50,58,62,69],1.124),(24,[48,55,64,67,74],1.03)]
for i,(k,H,v) in enumerate(chords):
    a=2.*i
    if i!=9: drive(a,k,.271*v)
    for n in H:pad(a,2.087 if i!=9 else .53,n,.032*v,2000+i*79)
    if i in [3,4,5,6,7,8,10,13,14,15,16,17]:
        for side,j in zip([-.43,.43],H[:2]):play(orch,'horn',j,a,2.138,.239*v,side,.29)
        play(orch,'tb',H[0]-12,a,1.76,.221*v,-.11,.46)
    if i in (2,4,5,6,7,8,10,13,14,15,16,17):
        lowhit(a,(1.26 if i in (4,6,14,16) else .89)*v,rng.uniform(-.45,.32))
        kick(a,.241*v)
        if i not in (2,10,13):
            kick(a+1.,.22*v)
            if i>5:clap(a+1.5,.193*v)
    if i in (0,9,11):continue
    for j in range(8):
        b=a+.25*j
        lv=v*[1.,.566,.62,.98,.793,.598,.91,.65][j]
        if i not in (10,12):
            play(orch,'vc',H[0]-12+[0,7,12,0,7,0,12,7][j],b,.338,.307*lv,.231,.254)
            if i>1:play(orch,'st',H[[1,2,3,1,4,3,1,2][j]],b,.32,.197*lv,-.286,.229)
        if i in (5,6,7,8,14,15,16):hat(b+.125,.051*lv,j==7)
        if i in [8,10,12]:continue
        keys(b,H[[2,0,4,3,2,1,3,4][j]]+12,.096*lv,(-1)**j*.54,.19,.531)
        if i in (7,15,16):keys(b+.125,H[[0,3,1,4,2,3,0,2][j]]+12,.043*v,(-1)**(j+1)*.43,.14,.489)
# Reprise in a rising line. Silence immediately before the core rebounds.
for t0,k,d in [(2.496,81,.46),(3.,77,.51),(3.492,76,.518),(4.,74,1.66),(5.49,77,.52),(6.,79,1.12),(7.05,84,.51),(7.53,79,.47),(8.,81,1.56),(9.487,84,.53),(10.,83,1.62),(11.5,79,.51),(12.,81,1.4),(13.412,84,.614),(14.,86,1.32),(15.234,89,.846),(16.,88,2.35),(19.04,86,2.63),(22.164,77,1.254),(23.461,76,.524),(24.,74,1.342),(25.337,69,.312),(25.667,74,.366),(26.,79,1.64),(27.492,76,.516),(28.,77,.963),(28.94,81,.626),(29.497,84,.514),(30.,86,1.5),(31.481,81,.522),(32.,82,1.2),(33.17,86,.885),(34.,88,1.662)]:
    v=np.interp(t0,[2,6,12,16,19,22,26,30,34],[.12,.19,.229,.261,.299,.092,.196,.241,.276])
    bow(t0,k,d,v)
    if 7.94<t0<21 or t0>=27.99:play(orch,'horn',k-24,t0,d+.132,.207,.124,.347)
for n in range(14):
    a=16.+.17*n
    play(orch,'vc',33+12*(n%2),a,.201,.26+n*.011,.16,.218)
    play(drum,'tenor_ff_2',-4+.38*n,a,.289,.124+n*.016,.23*(-1)**n,.282)
lowhit(19.04,1.52,-1.)
kick(19.055,.27)
play(drum,'gong_hit_f',-4,19.08,3.22,.298,.233,.29)
for a,k in ((22.,86),(22.618,81),(23.485,77),(24.02,74),(25.48,81)):
    keys(a,k,.134,-.22,.582,.589)
for a,d,l,p,lo,hi in [
(3.42,4.83,.081,-.81,64,591),(5.15,1.56,.088,.72,217,3750),(7.36,5.94,.108,.64,48,1902),
(10.329,2.121,.074,-.69,167,4088),(13.81,5.18,.169,-.73,52,899),(15.62,1.94,.066,.73,428,5688),
(17.907,3.32,.154,.39,59,733),(18.306,1.35,.144,-.59,196,2658),
(19.319,1.269,.253,.68,34,950),(20.587,4.721,.157,-.51,82,2491),
(22.159,3.443,.134,.55,36,191),(25.44,6.751,.113,.67,46,556),
(27.594,4.29,.116,-.62,82,1170),(29.73,2.341,.084,.89,166,2163),(31.38,4.57,.16,.83,44,603),
(33.5,3.18,.15,-.82,138,1278),(34.,2.783,.071,.93,422,5368)]:
    passby(a,d,l,p,lo,hi)
for j in range(9):
    strike(2.04+j*.37,224+9*j,.016+.002*j,.65*(-1)**j)
u=times(3.24)
add(fx,19.035,(np.sin(2*pi*(33.*u+5.1*(1-np.exp(-u*15.))))+.21*noise(u,90,1324))*np.exp(-2.07*u)*envelope(u,.012,.27),.56,.013,.317)
for p in [-.64,.64]:
    u=times(16.539)
    y=.93*noise(u,34,157)+.41*noise(u,197,1859)+.144*noise(u,1944,5102)
    add(fx,19.086,y*envelope(u,.16,1.52)*(.87+.26*np.sin(u*2.1+p)),.068,p,.061)
    u=times(17.98)
    add(fx,.452,(noise(u,38,171)+.56*noise(u,433,2731))*envelope(u,2.04,2.123),.038,p,.064)
    for i in range(22):
        passby(rng.uniform(27.67,34.5),rng.uniform(.33,1.052),rng.uniform(.009,.043),p*1.3,rng.uniform(285,784),rng.uniform(3618,6167))
exec('for offset,gain in '+src.split('for offset,gain in ')[1].split('# Cross the former')[0])
for bus in (music,foley):bus*=(1.-.848*S((T-18.356)/.338)*(1.-S((T-18.967)/.076)))[:,None]
r=sfreq
A=sf.read('../V20/render/Score.wav')[0]
B=sf.read('render/Ride.wav')[0]
for bus,hand,base in [(music,'Score',A),(foley,'Foley',B)]:
    tail=sf.read('../V16/render/'+hand+'Handle.wav',start=36*r)[0]
    assert np.array_equal(tail[:r],base[108*r:109*r])
    cross=S((T[:4*r]-.911)/2.39)[:,None]
    bus[:4*r]=tail*(1.-cross)**.637+bus[:4*r]*cross**.637
pk=maximum_filter1d(np.abs(music+foley).max(axis=1),3211)
gain=uniform_filter1d(np.minimum(1.,.814/(pk+.0000007)),1067)
music*=gain[:,None]
foley*=gain[:,None]
for name,bus,org in [('Score',music,A),('Gale',foley,B),('ReviewMix',music+foley,A+B)]:
    sf.write('render/'+name+'Handle.wav',bus,r,subtype='PCM_24')
    master=np.concatenate([org[:108*r],bus[:34*r]])
    master[-r:]*=(1.-S((np.arange(r)/r-.254)/.742))[:,None]
    print(name,meter.integrated_loudness(master),np.max(abs(master)),flush=True)
    assert np.isfinite(master).all() and np.max(abs(master))<.995 and master[-32*r:].std()>.015
    sf.write('render/'+name+'.wav',master,r,subtype='PCM_24')
