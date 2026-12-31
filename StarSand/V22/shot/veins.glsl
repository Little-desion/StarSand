// Reconstruct luminous folds near the apparent surface of the hot wall.
vec3 filigree(vec3 ro,vec3 rd,float mid,float b,float radius,float dome,float wind,float hold,float release){
    float inv=1./radius;
    vec3 pole=normalize(ro+rd*mid);
    float e=ga(length(pole-vec3(.979,.062,.209))*3.24);
    float mouth=dome*e;
    float r=b*inv/(1.+mouth);
    if(r>1.228)return vec3(0.);
    float z=sqrt(max(.0,1.-r*r));
    vec3 point=(ro+rd*(mid-radius*z))*inv;
    vec3 n=normalize(point);
    vec4 a=turb(n*.656+vec3(.0,.0,.044)*wind);
    vec4 v=turb(n*1.71+.112*a.xyz+vec3(.019,.046,.005)*wind);
    vec4 f=turb(n*4.28+.133*v.xyz+.154*a.xyz+.023*wind);
    vec4 g=turb(n*8.11+.139*f.xyz+.11*v.xyz-.029*wind);
    vec4 k=turb(n*18.673+.179*v.xyz+.187*g.xyz+.16*a.xyz+.043*wind);
    float thin0=gas(n*39.7+.311*f.xyz+.221*k.xyz+.168*v.xyz).a;
    float flux=.53*a.w+.596*v.z+.51*f.z+.24*g.a+.219*k.z+.117*thin0;
    float r0=r-1.-(.47+.533*hold)*(.081*a.z+.102*v.w+.044*f.z+.019*g.z+.018*k.x);
    float crust=exp(-abs(r0)*12.);
    float arc=ga((flux-.26)*9.62);
    float crack=ga((flux+.19+.103*v.z)*16.64);
    float pinch=ga((flux+.13*thin0+.322*k.x)*18.);
    float gap=ga(r0*91.);
    float gate=(1.-S(.021,.133,r0))*(.052+crust*.451+.251*pow(sat(r),3.7));
    float apert=exp(1.41*v.z+1.06*f.w+.721*g.x+.585*k.z+.214*thin0-.571);
    float light=(.046+1.09*arc+.46*crack+.093*thin0+.22*pinch);
    vec3 color=mix(vec3(.017,.101,.661),vec3(.151,.957,1.88),sat(arc+.72*pinch+.361*crack+.39*v.z));
    color+=milk*sat(.89*arc+.49*crack+.12*thin0-.21)*.29;
    color=mix(color,vec3(1.57,.329,.067),release*e*.851);
    return color*min(4.7,apert)*light*(gate+.44*gap)*(.562+.45*hold)*(1.-S(137.22,141.51,t));
}
// A pocket of warmer matter with a cooler trailing eddy. Its position
// comes from the same functions as the advected particle swarms.
vec3 trail(vec3 ro,vec3 rd,vec3 behind,float sec){
    if(t<119.)return behind;
    float head=parcel(t);
    float push=ease(126.898,127.61);
    float free=ease(133.6,139.41);
    float angle=axisOf(head,t);
    float t0=t-127.;
    float scale=.011+.011*(1.-ease(120.,125.35))+.012*free;
    vec3 p=ro+rd*(sec-.009);
    vec2 q=R(-angle)*p.xz;
    float along=(q.x-head)/scale;
    float dir=mix(1.,-1.,push);
    float u=along*dir;
    float wide=(q.y+.00083*sin(1.71*u-.41*t0)*u)/scale;
    if(abs(along)>19.||abs(wide)>6.)return behind;
    float length0=4.27+9.1*free;
    float wake=exp(-max(0.,u)*2.42/length0)*S(-1.16,.12,u);
    float size=.41+.26*ga(u*1.63)+.091*max(.0,u);
    float cy=wide+.23*sin(1.91*u+.91*t0)+.047*u;
    vec3 bod=vec3(along,cy,t0*.51);
    vec4 a=turb(bod*.136);
    vec4 b=turb(bod*.362+.131*a.xyz);
    vec4 m=turb(bod*.91+.19*b.xyz+.113*a.xyz);
    vec4 k=turb(bod*2.51+.141*m.xyz+.244*b.xyz);
    float wick=ga((.74*a.z+.71*b.w+.47*m.z+.232*k.x)*7.62);
    float density=exp(.637*a.z+.773*b.w+.944*m.a+.687*k.x-.58);
    float tail=cy+.361*a.w+.242*b.x+.084*m.z;
    float mainTrail=wake*ga(tail/size);
    float aft=ga((tail-.58-.143*u)/(.26+.23*free))*ga((u-1.26)/2.19);
    float seed=length(vec2(u*.77,tail));
    float body=ga((seed+.09*b.z+.069*m.w)*1.63);
    float second=ga(2.67*length(vec2(.784*(u-1.081),tail-.784-.134*b.w)));
    float mask=exp(-abs(u)*1.41/length0)*ga(cy/2.13)*S(-2.15,.0,u+.46);
    float flame=(mainTrail*.921+.759*aft+.611*body+.537*second);
    vec3 coals=carbon(min(4.3,flame*density*(1.18+1.71*wick)));
    coals+=vec3(2.39,.816,.087)*(.284*body+.254*second+.216*mainTrail)*(.71+1.591*wick+.314*k.w);
    coals+=milk*body*sat(.78+.61*b.z)*.58;
    float heat=ease(119.15,121.67)*(1.-.57*ga((t-127.02)*3.4));
    float tint=clamp(.677*mask*pow(density,.61)+.683*mainTrail,.0,.88);
    float tailOff=(1.-S(12.,18.,abs(along)))*(1.-S(4.4,5.84,abs(wide)));
    vec3 atten=exp(-vec3(.78,1.4,1.68)*heat*tint*tailOff);
    return behind*atten+coals*heat*tailOff;
}
