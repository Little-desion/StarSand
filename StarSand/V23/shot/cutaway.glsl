// The rays that sample a row of racks can later sample the skin, a section
// through the fuel, and the remnant without leaving that origin.
vec3 skin(vec3 ro,vec3 rd,float b,vec3 background){
    float build=ease(112.3,114.94);
    if(b>1.71||build<.001)return background;
    float z=sqrt(max(0.,1.-b*b));
    vec3 p=ro+rd*(-dot(ro,rd)-z);
    vec3 s=normalize(p);
    vec3 q=s;
    q.xy=R(.106*(t-114.)+.131*q.z)*q.xy;
    q.xz=R(-.041*(t-113.))*q.xz;
    vec4 a=turb(q*.741+vec3(.011,.007,.029)*t);
    vec4 m=turb(q*1.923+vec3(.024*t,.0,.061*t)+.089*a.xyz);
    vec4 n=turb(q*5.31+.074*m.xyz+.149*a.xyz);
    vec4 k=turb(q*13.82+.142*m.xyz+.093*n.xyz+.037*a.xyz);
    vec4 f=turb(q*32.87+.226*k.xyz+.121*n.xyz);
    float g=gas(q*66.3+.118*k.xyz+.369*f.xyz).a;
    float limb=1.-z;
    float da=.015*a.w+.008*m.y+.006*n.x+.003*k.w+.002*f.x;
    float rr=b-da-1.;
    float alpha=1.-S(-.004,.008,rr);
    float cell=ga(7.*(.77*m.w+.46*n.z+.216*k.x+.146*f.a));
    float core=exp(.67*a.z+.871*m.x+.922*n.w+.977*k.z+.53*f.x+.837*(g-.5)-.397);
    float lace=abs(sin(4.26*m.z+3.83*a.w+2.33*n.w+1.08*k.z+.4*f.x));
    float inc=(.34+.93*g)*(.79+.357*lace+.35*f.w);
    float turn0=sat(.691-.35*s.x-.31*s.z);
    float temp=core*(.417+.543*cell+.621*lace)*inc;
    vec3 hot=carbon(min(4.9,.695*temp))*(.47+.586*turn0);
    hot+=solder*(.022+.133*cell+.13*limb*limb);
    float halo=exp(-abs(rr)*6.57);
    float spray=exp(-abs(rr)*(15.-7.*m.z));
    float arc=ga((a.w+.7*m.w+.32*n.x+.24*k.w+rr*3.1)*6.);
    vec3 corona=solder*(halo*.046+spray*(.17+.59*arc+.09*f.z)*core);
    corona+=milk*exp(-abs(rr)*191.)*(.471+.25*f.x+.35*core);
    float phi=atan(s.x,s.y)/TAU;
    float aa=min(.21,.029+2.4/res.y/max(.016,z));
    float bar=thin(s.z*15.,.039,aa);
    float mer=thin(48.*phi,.025,aa*.57);
    float ruler=.91*bar+.62*mer+1.12*bar*mer;
    float lat=sin(74.*s.z);
    float rise=2.48*ease(111.96,115.53)-1.21;
    float ring=rise-s.z+.107*a.w+.071*m.z;
    float wake=S(-.18,.247,ring);
    float sampleEdge=ga(18.*ring);
    float flame=S(113.71,117.31,t-.81*s.z+.32*a.w+.11*m.w);
    vec3 ghost=arctic*((.028+1.04*ruler)*(.62+core*.221)+.75*sq(limb));
    ghost+=solder*(.13+.41*cell+.12*lat)*min(2.5,core)+milk*sampleEdge;
    vec3 matter=mix(ghost,hot,flame);
    matter+=arctic*ruler*(.36+.96*sampleEdge)*(1.-ease(114.89,118.59));
    float veil=build*wake;
    vec3 result=mix(background,matter,alpha*veil);
    result+=corona*veil*(.156+.65*flame);
    return result;
}
// A meridional section. Turbulent material is evaluated at the depth of
// each ray, with the same inflow clock in all three dimensions.
vec3 fuel(vec3 p,float r,vec3 n,float speed,float ring,float warm){
    float dist=r+speed;
    vec3 map0=n*(.4+.7*r);
    map0.xz=R(.101*r+.028*speed)*map0.xz;
    vec4 a=turb(map0+vec3(.011,.015,.005)*(t-119.));
    vec4 m=turb(map0*2.7+.118*a.xyz);
    vec3 rad=n*(dist+.27);
    vec4 v=turb(rad*1.77+.062*m.xyz+.131*a.xyz);
    vec4 f=turb(rad*5.44+.14*v.xyz+.172*m.xyz);
    vec4 k=turb(rad*17.46+.13*f.xyz+.17*v.xyz);
    float slit=ga((.731*a.w+.6*m.z+.371*v.w+.138*f.x+.082*k.z)*11.3);
    float yarn=pow(sat(.584+.616*a.z+.46*m.w+.36*v.z),2.6);
    float speedline=cos(52.*dist+1.43*a.x+1.672*m.z+1.22*v.w+.71*f.z);
    float accrete=.373+.627*pow(.5+.5*speedline,3.);
    float band=ga((dist+.018*a.x+.012*v.y+.009*f.x-.038*k.x)*3.5);
    float ember=(.081+.234*yarn+.134*slit+.131*accrete)*exp(.694*a.w+.93*m.x+1.12*v.z+.96*f.w+.559*k.a);
    float strand=.26+.297*slit+1.69*yarn;
    float stream=(.1+sat(1.12+.39*ring-r*1.43))*(.423+1.79*accrete);
    float energy=max(.003,min(2.32,.652*ember*strand*stream));
    vec3 base=carbon(energy)*vec3(.904,.61,.49)*(.184+.79*warm)+vec3(.023,.0014,.0008)*warm;
    return base;
}

