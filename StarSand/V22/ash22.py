from pathlib import Path
def old(name):return Path('../V21/'+name).read_text()
d=old('splinters.py').replace('0,156000','0,114400').replace('1,88200','1,72122').replace('2,62300','2,17390').replace('3,101800','3,49434')
d=d.replace("src=fs('ember.vert')","src=fs('strand.vert').replace('//LAW',fs('clock.glsl'))")
d=d.replace("122.8","119.8").replace("120.0","119.0")
d=d.replace("120.28","119.48").replace("133.54","119.77").replace("138.73","127.13")
Path('splinters.py').write_text(d)
p=Path('pulse.py');p.write_text(p.read_text().replace("if False:exec(Path('splinters.py').read_text())","exec(Path('splinters.py').read_text())"))
a=old('shot/ember.vert')
q=a[:a.index("float wave")]+"""//LAW
vec3 emit(float u){
#if CASE==0
    float l=(u-(110.16+3.487*vary.x+.83*home.y/3.+.136*abs(home.x)))/(.97+2.43*vary.y);
    float curve=S(.0,1.,l);
    float a=atan(home.y,home.x);
    float z=home.z*2.-1.;
    float angle=a+.14*curve+.201*(home.w-.5)+.067*(u-113.);
    float r=sqrt(max(.0001,1.-z*z));
    float dist=r*(1.001+.012*vary.z+.068*sq(vary.z));
    vec3 start=vec3(home.x,-1.089+.064*home.z,home.y);
    vec3 endp=vec3(cos(angle)*dist,z,sin(angle)*dist);
    vec3 v=mix(start,endp,curve);
    v.y+=(.14+.534*vary.w)*sin(curve*PI);
    return v;
#elif CASE==1
    float r=fract(home.w-(u-120.)*(.076+.096*vary.x)-.148*S(123.,127.,u));
    vec3 n=home.xyz;
    float radius=.018+1.31*pow(r,1.291);
    n.xz=rot(.138*r+.031*u)*n.xz;
    return radius*n*vec3(1.,.51,1.);
#elif CASE==2
    float h=parcel(u);
    float a=axisOf(h,u);
    float outflow=S(134.6,140.,u);
    float q=home.w*home.w;
    float spread=.007+.009*(1.-S(120.,125.,u))+.012*outflow;
    float phase=1.-2.*S(126.972,127.632,u);
    float trail=q*(.072+.241*outflow);
    float radius=h+trail*phase;
    float ripple=6.47*home.w+u*(.49+vary.x*.1)+4.*home.y;
    vec3 v=home.xyz*((.39+1.03*vary.z+.56*home.w)*spread);
    v.y+=.011+.215*spread*sin(ripple);
    v.x+=radius;
    v.z+=spread*(.73*home.w*sin(7.33*q+.74*u)+.214*cos(ripple));
    // Knots of hot ejecta pull apart as the wind catches them.
    float age=max(.0,u-136.41-vary.y*4.45);
    float m=pow(vary.w,3.1)*age;
    v.x+=m*(.027+.031*vary.z);
    v.z+=m*home.z*(.014+.031*q);
    v.y+=m*home.y*.037;
    v.xz=rot(a)*v.xz;
    return v;
#else
    vec3 n=home.xyz;
    float phase=fract(.093*(u-127.11)+home.w);
    float arc=shock(u)*(.85+.31*phase+.056*sin(13.2*n.y+.843*u+17.31*n.z));
    return n*arc;
#endif
}
"""+a[a.index("void main()"):a.index("#if CASE==0",a.index("void main()"))]+"""
#if CASE==0
    float l=(t-(110.16+3.487*vary.x+.83*home.y/3.+.136*abs(home.x)))/(.97+2.43*vary.y);
    float pulse=exp(-sq((l-.14)*5.));
    gain=S(110.11,111.314,t)*S(-.16,.061,l)*(1.-S(1.012+home.z*.23,1.66+home.z*.391,l));
    gain*=1.-S(116.14,119.44,t);
    if(dot(p,p-ro)>0.)gain*=mix(1.,S(.91,1.1,s),S(113.33,116.45,t));
    gain*=.14+sq(vary.w)*(.45+1.55*pulse);
    rad=(.0007+.0026*sq(vary.w));
    tint=mix(vec3(.113,.873,1.671),vec3(2.1,.732,.114),S(.42,.484,vary.z));
#elif CASE==1
    float hit=mix(heart(t),shock(t),S(126.98,127.24,t));
    float r=fract(home.w-(t-120.)*(.076+.096*vary.x)-.148*S(123.,127.,t));
    gain=S(119.49,122.77,t)*S(.04,.13,r)*(1.-S(.63,.837,r));
    gain*=S(hit-.008,hit+.016,d);
    if(dot(p,p-ro)>0.)gain*=S(hit-.027,hit+.016,s);
    gain*=.117+1.51*pow(vary.w,4.87);
    gain*=.79+.52*exp(-sq((d-hit)*59.));
    tint=mix(vec3(1.,.144,.022),vec3(1.72,.863,.363),vary.y);
    rad=.000176+.000744*sq(vary.w);
#elif CASE==2
    float knot=pow(vary.w,3.1);
    float warm=S(119.78,122.3,t);
    gain=warm*(.059+1.48*knot)*(.32+.64*S(134.,139.41,t));
    gain*=.51+.46*sq(sin(t*(1.09+vary.z*.32)+11.4*home.x));
    gain*=1.-.94*S(.76,1.,home.w);
    gain*=1.-.73*exp(-sq((t-127.08)*2.7));
    rad=.000094+.000462*pow(vary.z,3.1)+.00018*knot;
    tint=mix(vec3(1.31,.207,.025),vec3(2.73,1.624,.729),vary.x);
#else
    float phase=fract(.093*(t-127.11)+home.w);
    gain=.731*S(127.13,129.07,t)*S(.04,.38,phase)*(1.-S(.5,.94,phase));
    gain*=pow(vary.w,4.)*(1.-S(136.87,141.01,t))+.002;
    tint=mix(vec3(.113,.66,2.),vec3(.613,1.57,2.68),vary.w);
    rad=.000164+.000511*sq(vary.y);
#endif
"""+a[a.index("    if(gain<.002)"):]
Path('shot/strand.vert').write_text(q)
v=Path('shot/veins.glsl')
if not Path('shot/veins.glsl.v0').exists():Path('shot/veins.glsl.v0').write_text(v.read_text())
s=Path('shot/veins.glsl.v0').read_text().replace("(.562+.45*hold)","(.562+.45*hold)*(1.-S(137.22,141.51,t))").replace(".013+.013*(1.-ease(120.,125.35))+.019*free",".011+.011*(1.-ease(120.,125.35))+.012*free")
s=s.replace("float u=along*dir;","float u=along*dir;").replace(".002*sin(3.*u-.64*t0)*u",".00083*sin(1.71*u-.41*t0)*u")
s=s.replace("3.27+6.82*free","4.27+9.1*free").replace(".48+.43*ga(u*1.63)+.076*max(.0,u)",".41+.26*ga(u*1.63)+.091*max(.0,u)")
s=s.replace("mainTrail*1.61+.69*aft+1.47*body+.81*second","mainTrail*.921+.759*aft+.611*body+.537*second")
s=s.replace("(1.54+2.07*wick)","(1.18+1.71*wick)").replace("(.531*body+.411*second+.29*mainTrail)","(.284*body+.254*second+.216*mainTrail)").replace("*1.134;","*.58;")
s=s.replace("return behind*(1.-heat*.92*min(1.,1.74*mask+.5*mainTrail))+coals*heat;","""float tint=clamp(.677*mask*pow(density,.61)+.683*mainTrail,.0,.88);
    float tailOff=(1.-S(12.,18.,abs(along)))*(1.-S(4.4,5.84,abs(wide)));
    vec3 atten=exp(-vec3(.78,1.4,1.68)*heat*tint*tailOff);
    return behind*atten+coals*heat*tailOff;""")
v.write_text(s)
a=Path('shot/answer.frag');s=a.read_text().replace("*(1.-S(1.21,1.4,hit));","*(1.-S(1.21,1.4,hit))*(1.-ease(137.16,140.88));")
s=s.replace("1.013+.431*hold","1.013+.431*hold-.639*ease(137.56,141.4)")
a.write_text(s)

