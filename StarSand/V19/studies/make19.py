from pathlib import Path
def edit(f,*pairs):
    p=Path(f)
    data=(Path('../V18')/f).read_text()
    for a,b in pairs:
        assert a in data,a
        data=data.replace(a,b)
    p.write_text(data)
edit('camera.py',('global beachFrame','global beachFrame,ice_path'),('data=carry(t,data)','data=carry(t,data);ice_path=data'),("exec(Path('icewind.py').read_text())","exec(Path('icewind.py').read_text());exec(Path('crystals.py').read_text())"),('sm+=draw((f+(.41 if f>1950 else (.354 if f<1274 else .58))*((sub+.5)/count-.5))/fps)','shutter=(.41 if f>1950 else (.354 if f<1274 else .58))\n                ice_window=smooth(35.7,38.4,f/30.)*(1.-smooth(39.95,41.94,f/30.))\n                shutter*=1.-.74*ice_window\n                sm+=draw((f+shutter*((sub+.5)/count-.5))/fps)'))
edit('storm.py',('return T\n','return T\n'),('ctx.disable(gl.BLEND)\n    return T','ctx.disable(gl.BLEND)\n    return cut_ice(t,T)'))
f=Path('icewind.py');s=(Path('../V18')/f.name).read_text()
s=s[:s.index('for high,idx in')];s=s[:s.index('def crystal(')]+s[s.index('cloud17='):]
f.write_text(s)
edit('shot/bed.vert',('mix(.088+.284*seed.w,1.,smoothstep(.098,.9,melted))','mix(.001,1.,smoothstep(.115,.91,melted))'))
edit('shot/bed.frag',('float frost=S(.05,.97,iceShape.x);','float frost=.20*S(.09,.98,iceShape.x);'))
edit('shot/snow.vert',('.0021*abs(1./focus-1./z)+.54/H','.00055*abs(1./focus-1./z)+.37/H'),('float stretch=.275*span;', 'float stretch=.132*span;'),('1.68*density*pow(cov,.609)','1.23*density*pow(cov,.837)'),('st=corner*1.53;','st=corner*1.53;'))
edit('shot/post.frag',('c+=(mix(.16','scatter*=1.-ease(52.7,54.4)*(1.-ease(58.7,60.4));\n c+=(mix(.16'),('c=tonemap(c);','''c=tonemap(c);
 float carving=ease(52.75,56.27)*(1.-ease(57.76,60.31));
 c=mix(c,clamp((c-.474)*1.176+.461,0.,1.),carving);'''))
edit('shot/spray.frag',('float alpha=1.-exp(-ds*density);','float alpha=1.-exp(-ds*density*(1.-.53*enter));'),('frag=vec4(base*trans+air,1.);','''vec3 color=base*trans+air;
    float coast=ease(39.4,40.97);
    float pass=ease(34.74,38.64)*(1.-ease(39.75,41.82));
    float edge=screen.y+.13-.32*screen.x+.042*sin(7.5*screen.x-2.46*t);
    float suncone=ga(1.9*(screen.x-.387))*ga(1.96*(screen.y-.28));
    float c=dot(color,vec3(.28,.59,.13));
    float mask=clamp(.023+.54*suncone+.051*edge+.39*sunward+.44*(c-.39),0.,1.);
    float toneRange=pow(max(.0,c/.49),1.51);
    vec3 twilight=mix(vec3(.033,.135,.345),vec3(.153,.214,.318),coast);
    vec3 hue=mix(twilight,mix(vec3(1.96,1.19,.758),vec3(2.39,1.236,.414),coast),mask);
    vec3 shaped=color*hue*(.197+.735*toneRange)+vec3(.006,.022,.047)*(1.-mask);
    vec3 light=mix(vec3(1.41,1.17,.91),vec3(1.62,.799,.313),coast);
    shaped+=light*pow(suncone,2.8)*(.2+.82*min(1.,c));
    frag=vec4(mix(color,shaped,pass),1.);'''))

