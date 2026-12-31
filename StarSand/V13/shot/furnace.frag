//BANK
uniform sampler2D satMap,relief;
const vec3 center=vec3(23.42,6.184,31.604);
const vec3 gold=vec3(1.063,.524,.181);
const vec3 azure=vec3(.23,.486,1.);
mat3 body;
uniform vec3 moonPose;
uniform float phaseAngle;
vec3 lunar(vec2 p,float scale){
 float r=length(p);
 float w=clamp(1.14/(scale*res.y),.00051,.047);
 vec3 sky=vec3(.0014,.0022,.0067);
 sky+=skyStars(p*.39)*.083+azure*(.002+.017*sq(fb(vec3(p*.98,1.4))));
 if(r>1.02)return sky;
 vec3 n=vec3(p,sqrt(max(0.,1.-r*r)));
 n.xy=R(-.246+.21*ease(61.48,65.66))*n.xy;
 n.xz=R(-.107-.092*ease(61.42,66.4))*n.xz;
 n.yz=R(.076+.31*ease(62.6,66.8))*n.yz;
 vec2 u=vec2(.5+atan(n.x,n.z)/TAU,.5+asin(clamp(n.y,-1.,1.))/PI);
 float lod=max(.0,log2(669./(res.y*scale)));
 vec3 base=textureLod(satMap,u,lod-.63).rgb;
 vec2 d=vec2(.000175,.0)*exp2(lod*.64);
 float a=textureLod(relief,u-d,lod*.64).r-textureLod(relief,u+d,lod*.64).r;
 float b=textureLod(relief,u-2.*d.yx,lod*.64).r-textureLod(relief,u+2.*d.yx,lod*.64).r;
 float height=textureLod(relief,u,lod*.7).r;
 vec3 tangent=normalize(vec3(n.z,.0,-n.x));
 vec3 bitan=cross(n,tangent);
 vec3 normal=normalize(n+.599*(a*tangent+b*bitan)/exp2(lod*.36));
 vec3 light=normalize(vec3(-cos(phaseAngle),sin(phaseAngle),-.49+.49*ease(60.,65.71)));
 float phase=dot(n,light);
 float diffuse=max(.0,dot(normal,light))*S(-.149,.075,phase);
 vec3 albedo=pow(base,vec3(3.626))*1.971;
 vec3 moon=albedo*(vec3(.052,.061,.091)*(.74+.22*n.z)+vec3(1.937,1.927,1.79)*pow(diffuse,.769)*(.93+.046*height));
 float edgephase=pow(max(.0,phase),3.)*exp(-abs(1.-r)*192.);
 sky+=.003*vec3(.086,.167,.464);
 moon*=mix(vec3(.83,.921,1.14),vec3(.891,.863,.831),ease(62.45,64.91));
 moon+=edgephase*vec3(.326,.321,.286);
 return mix(sky,moon,1.-S(1.-w,1.+.19*w,r));
}

float epoch;
vec2 seat=vec2(.46,1.23);
vec2 river(vec2 p){
    vec2 u=p-seat;
    float r=length(u);
    return R(-(.29*epoch+.101*sin(.81*epoch)+.72)*exp(-.341*r*r))*u;
}
float pool(vec2 p){
    vec2 u=river(p);
    float time=epoch;
    vec2 drift=vec2(time*.537,-.16*time);
    float r=length(p-seat);
    float splash=ga((epoch-3.21)*.67)*.036*sin(21.174*r-11.6*time)*exp(-.79*r);
    vec2 a=u*vec2(.916,1.638);
    float b=N2(1.62*a+drift);float fine=N2(a*4.172+1.984*drift+.54*b);
    float layer=N2(13.996*a-vec2(1.3,.15)*time+.57*fine);
    float height=.069*(b-.5)+.021*(fine-.5)+.0033*(layer-.5)+splash;
    height+=.025*sin(4.23*a.y+2.417*a.x+4.14*b-1.951*time);
    height+=.011*sin(9.643*a.y-6.31*a.x+3.13*fine+.367*time)*(1.-ease(71.68,73.61));
    float channel=a.x-.18*cos(a.y*2.139-time*.657)+a.y*.539;
    float fold=.103*sin(3.873*channel+.792*b+time*1.16)+.016*(b-.5)+.009*sin(14.73*channel+time*3.31)*(.44+.52*b);
    return height*(1.-.53*ease(70.33,73.71))+.5*fold*ease(69.6,72.92);
}
float bath(vec2 p){return pool(p)*ease(65.8,68.1);}
vec3 foundry(vec3 ref,float satin){
    float a=atan(ref.x,ref.z);
    float v=ref.y;
    float az=cos(a-.26);
    vec3 c=vec3(.0015,.003,.009)+vec3(.029,.037,.056)*S(-.14,.28,v);
    c+=vec3(.052,.069,.114)*ga((az-.22)*2.57);
    c+=vec3(1.322,1.635,1.92)*ga((v+.07+.36*sin(a*2.+.84))*16.);
    c+=vec3(.59,.74,1.18)*ga((v-.51+.11*cos(a*2.))*7.3);
    c+=vec3(1.89,1.86,1.66)*ga((v-.86+.06*az)*16.);
    c+=vec3(1.71,1.44,1.1)*ga((ref.x+.47)*16.);
    c+=vec3(.33,.49,.73)*ga((ref.x-.79)*9.);
    c+=vec3(3.31,.761,.091)*ga((v-.095+.187*cos(a+.49))*21.)*(1.-.82*satin);
    c+=vec3(2.71,.484,.049)*ga((az-.715)*17.)*(1.-.714*satin);
    c+=vec3(.838,.143,.011)*(.002+.392*(1.-satin))*S(-.36,.06,v);
    return c*mix(.83,.422,satin);
}
vec3 copper(vec2 pt,vec3 dir){
    vec2 p=pt-seat;
    vec2 q=river(pt);
    float r=length(p);
    float impact=ease(68.21,69.85)*(1.-ease(70.67,72.4));
    float wave=ga((r-abs(1.377*epoch-4.136))*.92);
    vec2 a=q+vec2(.23,-.147)*epoch;
    float b=fb2(a*2.13);
    vec2 curl=vec2(fb2(a*3.71),fb2(a*3.71+53.764));
    float lava=fb2(a*3.982+curl*2.129+.45*b);
    float hotlane=fb2(a*10.71+curl*3.3+.06*b+.538*lava);
    float rock=fb2(a*57.81+.84*curl+.46*hotlane);
    float ash=fb2(a*118.3+.523*rock);
    float line=abs(lava+.119*(hotlane-.54)+.042*(ash-.41)-.479);
    float damage=abs(hotlane+.047*ash-.524);
    float crack=exp(-line*39.)+.69*ga(line*14.);
    float heater=S(.296,.717,b+.41*(lava-.496)+.27*(hotlane-.42));
    float cover=ga(1.61*r)*impact;
    float strength=(.029+1.27*heater*heater+.101*hotlane+.55*crack+.13*exp(-damage*101.))*(.174+1.214*rock+.337*ash);
    float stir=cover*(.65+2.6*rock+.96*wave)+.45*impact*exp(-r)*pow(sat(.64+.44*sin(21.174*r-11.6*epoch)),4.);
    float silver=ease(70.954,74.042);
    float cool=S(.04,.889,silver+.24*(b-.46)+.19*(lava-.48)+.19*sin(q.y*3.77+.37*epoch)*silver*(1.-silver));
    vec2 dt=vec2(.012,0.);
    vec3 n=normalize(vec3(pool(pt-dt)-pool(pt+dt),.024,pool(pt-dt.yx)-pool(pt+dt.yx)));
    vec3 rr=reflect(dir,n);
    vec3 metal=foundry(rr,silver);
    vec3 glow=hot(strength*(.55+.106*b)+stir*.64)+vec3(.032,.004,.001);
    float rim=sat(1.+dot(n,dir));
    glow+=vec3(1.884,.412,.038)*(.31*ga((rr.y-.29)*7.)+.18*rim*rim+.16*wave*impact);
    vec3 hotmetal=metal*vec3(1.49,.44,.113)+vec3(.51,.08,.02);
    vec3 bed=mix(glow,hotmetal,.257*ease(66.91,70.68));
    bed=mix(bed,metal*(.83+.23*rim),cool);
    bed+=vec3(.53,.14,.023)*exp(-abs((b*.187+.33)-(silver+.16*lava))*21.)*ease(70.31,71.69);
    return bed*(1.-.261*ease(71.21,73.1));
}
float rimAt(float x){
    vec3 d=transpose(view)*vec3(x,0.,fl);
    vec3 u=transpose(view)*vec3(.0,1.,.0);
    vec2 p=eye.xz-vec2(.0,1.187);
    vec2 b=d.y*p-eye.y*d.xz;
    vec2 a=u.y*p-eye.y*u.xz;
    float r=4.692;
    float A=dot(a,a)-r*r*u.y*u.y;
    float B=dot(a,b)-r*r*d.y*u.y;
    float C=dot(b,b)-r*r*d.y*d.y;
    return -C/max(.003,(B+sqrt(max(.0,B*B-A*C))));
}
void main(){
    epoch=t-67.;
    vec2 pix=fixuv(uv);
    float align=ease(64.449,66.65);
    float cres=moonPose.y+sqrt(max(.001,sq(moonPose.z)-sq(pix.x-moonPose.x)));
    float rim=rimAt(pix.x);
    float lift=clamp(rim-cres,-.27,.27);
    float gaze=S(64.42,65.16,t)*(1.-ease(66.6,67.54));
    vec2 coord=pix+vec2(0.,lift*(1.-align)*gaze);
    vec3 dir=normalize(transpose(view)*vec3(coord,fl));
 float z0=eye.y/max(.002,-dir.y);
 vec2 p=eye.xz+dir.xz*z0;
 if(t>65.8&&dir.y<-.015 && z0<12.){
    float hh=mix(.085,.154,ease(69.12,72.23));
    float r0=(eye.y-hh)/(-dir.y);
    float r1=(eye.y+hh)/(-dir.y);
    float z=r0;
    float low=z;
    bool hit=false;
    for(int i=0;i<31;i++){
        vec3 q=eye+z*dir;
        float err=q.y-bath(q.xz);
        if(err<.0014){hit=true;break;}
        low=z;
        z+=max(.005,err*.8/(.29-dir.y));
        if(z>r1)break;
    }
    if(hit){
        for(int i=0;i<6;i++){
            float m=.5*(low+z);
            vec3 q=eye+m*dir;
            if(q.y-bath(q.xz)<.0014)z=m;else low=m;
        }
    }
    p=eye.xz+dir.xz*z;
 }
 float rz=length(p-vec2(0.,1.187));
 float alpha=S(4.663,4.721,rz);
 vec3 c=vec3(.0);
 if(alpha<1.)c=copper(p,dir);
 if(alpha>0.){
    vec2 off=eye.xz-vec2(0.,1.187);
    float a=dot(dir.xz,dir.xz);
    float b=dot(dir.xz,off);
    float d=(-b+sqrt(abs(b*b-a*(dot(off,off)-4.71*4.71))))/max(.001,a);
    vec3 q=eye+dir*d;
    float y=q.y;
    vec2 u=vec2(atan(q.x,q.z-1.187)*4.71,y);
    float tiles=smoothstep(.014,.047,abs(fract(u.y*.772)-.5))*smoothstep(.006,.024,abs(fract(.31*u.x+.21*floor(u.y*.772+.5))-.5));
    float n=fb2(u*1.383);
    float m=fb2(u*6.67+.76*n);
    float grunge=fb2(u*28.11+1.15*m);
    float melt=exp(-max(.0,y)*2.3);
    float reflecting=fb2(vec2(u.x*.574,y*.341-.216*epoch));
    float soot=(.36+1.31*n*n)*(.17+m+.44*grunge)*(.52+.533*tiles);
    vec3 kiln=vec3(.032,.013,.011)*soot;
    kiln+=hot((.12+.71*reflecting)*melt*(.35+soot+1.8*reflecting));
    kiln+=vec3(1.71,.292,.027)*ga((y-.14)*9.3)*(1.+3.47*sq(grunge));
    kiln+=vec3(.396,.108,.044)*ga((y-3.53)*2.3)*sq(m);
    kiln+=vec3(.791,.269,.053)*ga((y-3.478)*82.)*(.38+.79*n);
    float streak=ga((fract(.292*u.x)-.5)*22.);
    kiln+=vec3(.987,.247,.043)*streak*(.085+.51*reflecting)*(.31+sq(m));
    c=mix(c,kiln*(1.-.66*ease(71.52,73.685)),alpha);
 }
 vec3 vap=vec3(dir*4.69)+vec3(.19,-.491,.29)*epoch;
 float smoke=fb(vap+.874*V(2.58*vap));
 c+=vec3(.822,.162,.021)*(.013+.265*sq(smoke))*(1.-ease(70.5,73.72))*(.21+.746*S(-.71,-.07,dir.y));

    if(t<67.74){
        vec2 mooncoord=pix-vec2(.0,align*lift);
        vec2 center=(mooncoord-moonPose.xy)/moonPose.z;
        vec3 luna=lunar(center,moonPose.z);
        float lat=(length(center)-1.)*moonPose.z;
        float limb=exp(-abs(lat)*76.);
        luna+=vec3(.77,.37,.167)*exp(-abs(length(center)-1.)*109.)*S(.153,1.,center.y)*ease(63.4,65.691);
        vec3 parcel=vec3(p*.93,.37*epoch);
        float ember=fb(parcel*1.74+V(parcel));
        float detail=fb(5.96*parcel+ember);
        float glow=fb(vec3(pix*4.1,.71*epoch)+.73*V(vec3(pix*4.27,.21*epoch)));
        float heat=ease(64.43,66.174);
        float amount=1.-ease(66.24,67.72);
        float shore=ga((lat+.039)*11.);
        float daylight=exp(-abs(lat)*5.72)*(.64+.55*glow);
        float wave=ga((pix.x+.674-(t-64.7)*.672)*1.36);
        float boil=t+.47*(detail-.55)+.574*(ember-.52)+.24*wave+.264*shore-.62*abs(lat);
        float exposed=mix(S(65.411,67.09,boil),S(65.846,67.48,t+.61*(glow-.52)),S(-.018,.078,lat));
        float advance=max(exposed,ease(67.183,67.718));
        vec3 light=mix(luna,luna*vec3(1.61,.69,.308),heat);
        light+=vec3(1.73,.533,.076)*heat*daylight*(.089+.37*glow+.28*wave);
        light+=vec3(1.23,.301,.049)*heat*shore*(.16+.39*glow);
        c=mix(light,c,advance);
        c+=vec3(2.28,.714,.181)*limb*heat*amount*(.731+.78*wave);
        c+=vec3(1.42,.631,.252)*daylight*ga((t-65.94)*1.243)*amount*wave*(.31+.43*glow);
        c*=1.-.21*ease(65.64,66.91)*amount;
        c=mix(c,c/(1.+.43*dot(pix,pix)),.64*ease(64.85,65.72)*amount);
    }
    frag=vec4(c,1.);
}

