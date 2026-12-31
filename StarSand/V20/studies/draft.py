from pathlib import Path
def edit(f,*pairs):
    s=(Path('../V19')/f).read_text()
    for key,new in pairs:
        assert key in s,key
        s=s.replace(key,new)
    Path(f).write_text(s)
edit('camera.py',("exec(Path('crystals.py').read_text())","exec(Path('crystals.py').read_text());exec(Path('squall.py').read_text())"))
edit('storm.py',('return cut_ice(t,T)','''gust_cross(T,t,False)
    image=cut_ice(t,T)
    gust_cross(image,t,True)
    return image'''))
edit('shot/snow.vert',('float stretch=.215*span;', '''float gust=smoothstep(36.19,38.34,t)*(1.-smoothstep(39.98,41.11,t));
    float stretch=(.215+.414*gust)*span;'''),('(.296+.527*smoothstep','(.296+.725*smoothstep'),('1.18*density*pow(cov,.77)','(1.18+.41*gust)*density*pow(cov,.738)'),('float sand=smoothstep(39.34,41.33,t+.94*(b.y-.5)+.54*(b.x-.5));','float sand=smoothstep(39.59,40.92,t+1.14*(b.y-.5)+.66*(b.x-.5)+.29*shear);'))
edit('icewind.py',('    return np.vstack([a,b])', '''    # Faster lee-side current, then drag. Near the valley floor the
    # fragments turn across the beach. Retain the two lead trajectories.
    front=1.-smooth(40.17,41.96,t)
    sweep=.57*np.tanh((t-39.87)*2.2)*front
    phase=.79*g17[:,0]+.69*g17[:,2]-4.55*u
    b[:,0]+=sweep*(2.37+1.27*seed[:,3])+.282*np.sin(phase)*front
    b[:,2]-=sweep*(1.4+1.35*seed[:,1])
    b[:,1]+=.347*np.cos(phase)*front-.243*sweep
    b[:,3]*=.88+.146*seed[:,2]
    b[:,3]*=np.clip((b[:,1]+1.26+.18*b[:,0])*1.37,.0,1.)
    return np.vstack([a,b])'''))
thaw0='smoothstep(39.196,41.28,' 
new='smoothstep(39.022,41.38,'
for src in ['shot/ice.vert','shot/bed.vert']:
    edit(src,(thaw0,new),('+.697*(seed.z-.42)+.39*(seed.w-.55)-.027*p.y','+.877*(seed.z-.42)+.53*(seed.w-.55)-.036*p.y+.049*p.x+.091*sin(.742*p.z+.31*p.x)'))
edit('shot/ice.frag',('float cov=life.x','float cov=life.x'))
edit('shot/spray.frag',('vec3 air=vec3(0.);','''vec3 air=vec3(0.);
    float windDepth=.0;float windMist=.0;
    float down=smoothstep(37.84,39.91,t);
    float burst=.92*ga((t-38.12)/.65)+1.23*ga((t-39.96)/.588);
    float charge=burst*ease(35.73,37.47)*(1.-ease(40.44,41.72));'''),('float alpha=1.-exp(-ds*density*(1.-.53*enter));','''float fold=ga((q.y-.12+.359*q.z+.286*q.x+.21*warp.z+.172*warp.x+.119*billow)/(.336+.175*down));
        float sheet=ga((q.y+.14+.11*q.z+.179*q.x+sin(1.3*q.x-2.6*theta)*.27+.169*warp.x)/.368);
        float cloudCover=(.05+.43*billow+.65*bands*bands+.41*fiber)*(.42*sheet+.70*fold);
        windDepth+=ds*cloudCover*charge*(.76+.51*curls);
        windMist+=ds*cloudCover*charge*(.879+.919*warp.y+.142*warp.z);
        float alpha=1.-exp(-ds*density*(1.-.53*enter));'''),('frag=vec4(mix(color,shaped,pass),1.);','''vec3 current=mix(color,shaped,pass);
    float barrier=1.-exp(-windDepth*.813);
    float litWind=clamp(.039+.440*suncone+.209*mask+.285*windMist/(windDepth+.005),.0,1.);
    vec3 mist=mix(vec3(.012,.056,.143),vec3(.377,.729,1.19),litWind*litWind);
    mist=mix(mist,vec3(.256,.115,.042)*(.36+.913*litWind),coast*.95);
    mist+=light*(1.36*strand+.371*suncone)*(.6+.96*litWind);
    current=mix(current,mist,.748*barrier);
    frag=vec4(current,1.);'''))

