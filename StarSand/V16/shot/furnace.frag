//BANK
//WICK
uniform sampler2D grainMap,nrm;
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
float bath(vec2 p){return pool(p)*ease(65.87,68.12);}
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
    float silver=ease(70.68,74.19);
    float cool=S(.015,.927,silver+.35*(b-.46)+.27*(lava-.48)+.31*sin(q.y*3.77+.37*epoch)*silver*(1.-silver));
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

void main(){
    epoch=t-67.;
    vec2 pix=fixuv(uv);
    vec3 dir=cameraRay(uv);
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


    // A band of dispersed light falls on a bed of dark grains.
    // In the red band the quartz begins to glow along its own cracks.
    if(t<67.61){
       vec2 v=1.177*p+vec2(10.65,.16);
       vec2 uv0=R(-.187)*v;
       float waves=fb2(uv0*3.8);
       float gran=fb2(uv0*30.+.264*waves);
       float crystal=N2(uv0*218.+waves);
       float energy=S(.423,.915,(gran+.187*crystal)*.766);
       vec3 base=vec3(.004,.008,.014)*(.36+waves+2.*gran)+vec3(.103,.127,.151)*energy;
       base+=vec3(.639,.42,.237)*pow(energy,.86)*sq(sat(.53+.24*sin(uv0.y*47.+uv0.x*6.21)))*S(.642,.93,crystal);
       float ink=.38*waves+.68*gran+.084*crystal;
       float level=clamp(log2((length(eye)+1.)*264./res.y),.0,3.51);
       vec3 grain=textureLod(grainMap,v*.296,level).rgb;
       vec3 nr=normalize(textureLod(nrm,v*.296,level).xzy-.5);
       float s=pow(max(.0,dot(normalize(vec3(.539,.81,-.214)),nr)),18.);
       float scatter=dot(grain,vec3(.521,.31,.16));
       base*=.417+.89*scatter;
       base+=vec3(.064,.091,.148)*sq(scatter)*(.298+.87*max(.0,dot(nr,normalize(vec3(-.63,.471,.614)))));
       base+=vec3(.25,.19,.124)*s*scatter;
       ink+=.29*(scatter-.51);
       float u=kilnPhase(v,t,dust)+.17*(ink-.52);
       float over=max(S(.006,.781,u),ease(66.98,67.58));
       vec3 coal=hot((.26+.46*waves+1.92*energy)*ga((u-.232)*3.74)*(.33+1.441*sq(gran)));
       coal+=vec3(.281,.015,.0008)*ga((u+.018)*5.37);
       c=mix(base,c,over)+coal;
    }
    frag=vec4(c,1.);
}
