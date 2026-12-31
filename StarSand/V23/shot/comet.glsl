// u is the ejection direction, v lies in the plane of the turn, w is up.
vec3 coordinates(vec3 p){p.xz=R(-.206)*p.xz;return p;}
vec3 witness(float u){
 float h=parcel(u),a=axisOf(h,u)-.206;
 return vec3(h*cos(a),.009,h*sin(a));
}
vec3 starfield(vec3 ro,vec3 rd){
 vec3 q=rd;
 q.xy=R(.327)*q.xy;q.yz=R(-.841)*q.yz;
 vec2 st=vec2(atan(q.x,q.y)/TAU,asin(q.z)/PI);
 vec3 milky=textureLod(stars,st*vec2(2.,1.)+.17,min(3.6,max(.0,log2(867./res.y)))).rgb;
 // A distant dust lane. No translation at the scale of the outward flight.
 vec4 v=turb(q*.441+.52);
 vec4 g=turb(q*.821+.121*v.xyz+.13);
 vec4 b=turb(q*2.48+.153*g.xyz);
 float belt=exp(-abs(q.z+.091*v.a+.05*g.x-.317)*8.);
 float chi=pow(sat(.497+.57*g.w+.34*v.x+.27*b.y),2.4);
 vec3 color=mix(vec3(.013,.083,.226),vec3(.413,.093,.022),sat(v.z+.49));
 vec3 space=vec3(.00089,.0024,.0093)+(.13+1.2*belt)*(.015+.579*chi)*color;
 space+=milky*(.17+.83*belt+.63*chi);
 return space;
}
// The low-density end of a stream continues beyond the stellar surface.
// Its fold and its small wake are three-dimensional even at closest approach.
vec4 streamGas(vec3 ro,vec3 rd){
    vec3 center=witness(t);
    float fade=ease(142.16,145.63)*(1.-ease(161.48,165.83));
    if(fade<.00001)return vec4(.0,.0,.0,1.);
    float cool=ease(145.3,153.9);
    float flee=ease(151.83,159.2);
    float dt=t-142.;
    vec3 o=ro-center;
    float size=.023-.005*cool+.004*flee;
    float len=.169+.134*cool+.083*flee;
    vec3 width=vec3(len*.61,.097,.099);
    vec3 a=(o+vec3(len*.414,0.,0.))/width;
    vec3 v=rd/width;
    float scale=length(v);
    vec2 hit=sphereHit(a,v/scale,1.19)/scale;
    if(hit.y<.001)return vec4(.0,.0,.0,1.);
    float start=max(.001,hit.x);
    float ds=(hit.y-start)/46.;
    vec3 c=vec3(0.);
    float tr=1.;
    float shift=.77*dt;
    for(int i=0;i<46;i++){
        float d=start+ds*(float(i)+.5);
        vec3 p=(o+rd*d)/size;
        float x=-p.x;
        if(x<-2.6)continue;
        float slow=max(.0,x);
        float taper=1.-S(4.3,len/size,slow);
        float knot=ga((x-.17)*.666);
        float branch=ga((x-1.16)*1.55);
        float rad=.321+.178*knot+.019*cool+.043*slow;
        vec2 wob=vec2(.447*cos(.914*x-.612*shift),.481*sin(.927*x-.811*shift));
        vec2 uv=p.yz-wob*(.46+.15*slow);
        float u=length(uv);
        if(u>2.88)continue;
        vec3 q=vec3(.163*x-.108*dt,uv*.217);
        vec4 w=turb(q+vec3(.0,.013*dt,.019*dt));
        vec4 m=turb(q*2.32+.118*w.xyz);
        vec4 h0=turb(q*5.41+.185*m.xyz+.137*w.xyz);
        vec4 y=turb(q*14.51+.172*h0.xyz+.142*m.xyz+.022*dt);
        float lace=ga((w.y*.39+m.a*.47+h0.z*.32+.24*y.x)*8.41);
        float noise0=exp(.951*w.z+1.13*m.z+.96*h0.w+.64*y.w-.681);
        vec2 tug=.271*w.xy+.146*m.xy+.073*h0.yz;
        float main0=length((uv+tug)*vec2(1.19,.963));
        vec2 sibling=uv+vec2(-.276,.782)+.143*w.xz+.097*m.wz;
        sibling+=vec2(.359*sin(1.6*x-.242*dt),.183*sin(.817*x-.41*dt));
        float other=length(sibling);
        float mass=ga(main0/rad)*S(-1.83,.0,x)*(.48+.91*knot)*exp(-.26*slow);
        float caustic=ga((main0-rad)*4.)*S(-.91,.21,x)*exp(-.22*slow);
        float double0=ga(other*4.38)*(.29+.94*branch)*ga(.17*(x-2.5));
        float ember=mass+.146*caustic+.68*double0;
        float veil=ds/size*noise0*taper*fade*(1.-S(2.22,2.865,u));
        float hot=mass*(.114+.62*lace)+.3*caustic+.731*double0;
        vec3 fire=carbon(min(3.4,1.51*noise0+lace*.62))*hot;
        fire+=vec3(2.51,.711,.087)*(.16+1.28*lace)*ember;
        fire+=milk*(.54*mass+.61*double0);
        float pressure=1.+2.13*ga((t-145.15)*1.421);
        float edging=ga((main0-rad)*17.)*(.11+1.53*lace)*exp(-.37*slow)*S(-1.18,.23,x);
        fire*=vec3(.662,.421,.104);
        fire+=edging*vec3(2.09,.492,.024);
        fire+=vec3(.37,1.041,1.639)*double0*(.97+.92*lace);
        fire+=milk*(ga(main0*8.)*knot+.231*double0)*2.2;
        fire*=1.-.382*S(147.92,152.44,t);
        c+=tr*fire*veil*pressure*(.736-.16*cool-.211*flee);
        tr*=exp(-veil*ember*(1.71+.89*cool));
    }
    return vec4(c,tr);
}
// At the limb we are tangent to a corrugated sheet of burning gas. The
// plume advances into the sheet from below, lifting and shredding its rim.
vec4 surfaceGas(vec3 ro,vec3 rd){
    float show=ease(142.,143.84)*(1.-ease(146.91,149.77));
    if(show<.0001)return vec4(.0,.0,.0,1.);
    float age=t-144.;
    float shell=1.079+.012*age+.017*sq(max(.0,age-1.1));
    vec3 endp=witness(t);
    vec2 hit=sphereHit(ro,rd,shell+.183);
    float start=max(.0,hit.x);
    float end=min(hit.y,.841);
    if(end<=start)return vec4(.0,.0,.0,1.);
    vec3 c=vec3(0.);float tr=1.;
    float boost=ga((t-145.174)*2.24);
    float ds=(end-start)/54.;
    for(int i=0;i<54;i++){
        float q=(float(i)+.5+.34*(h(gl_FragCoord.xy)-.5));
        float x=start+q*ds;
        vec3 p=ro+x*rd;
        float r=length(p);
        float separation=length(p.yz-endp.yz);
        if(abs(r-shell)>.18)continue;
        vec3 n=p/r;
        vec3 place=(p-.81*n)*1.27+n*.53-vec3(.0,.011*age,.022*age);
        vec4 a=turb(place*2.372);
        vec4 u=turb(place*6.18+.117*a.xyz);
        vec4 f=turb(place*16.73+.171*u.xyz+.109*a.xyz);
        vec4 k=turb(place*36.29+.183*a.xyz+.078*f.xyz+.159*u.xyz);
        float advance=S(143.6,145.98,t);
        float rise=exp(-sq(separation*7.41));
        float scatter=(.024*a.w+.032*u.a+.014*f.y+.007*k.z);
        float d=(r-shell-.116*advance*rise-scatter);
        float inner=ga((d-.037*a.w)*13.)*S(-.159,.0,d);
        float ridge=ga(d*79.);
        float edge=ga((d-.011*f.a-.004*k.z)*174.);
        float porous=ga((a.w+.61*u.y+.412*f.x+.187*k.y)*8.7);
        float density=exp(.88*a.z+.767*u.w+1.07*f.w+.812*k.x-.53);
        float breach=S(.023,.219+advance*.167,separation+scatter);
        float coat=mix(1.,breach,advance)*(.581+.42*boost);
        float radius=ga((separation-.16*advance)*26.)*boost;
        float body=(.89*ridge+.11*inner+.21*edge);
        float wire=body*(.251+1.871*porous)+.63*edge+.13*inner;
        float factor=show*ds*26.*density*S(.004,.1,x)*(1.-S(.65,.84,x));
        vec3 glow=carbon(clamp(.298+.441*u.z+.316*f.y+.48*density,.094,2.6));
        glow*=vec3(.717,.408,.098);
        glow+=solder*(.047+boost*.981+.49*radius);
        glow+=arctic*porous*(.151+.46*boost);
        float channel=ga(length((p.yz-endp.yz)*vec2(.84,1.))*11.);
        float rolling=ga((.78*a.w+.533*u.z+.46*f.a+.213*k.x)*8.37);
        glow*=.306+.96*rolling+.881*edge;
        glow*=1.-.86*channel;
        c+=tr*wire*glow*factor*coat*(.57+1.05*boost);
        tr*=exp(-factor*body*2.73*coat);
    }
    return vec4(c,tr);
}

