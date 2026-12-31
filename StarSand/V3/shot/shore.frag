// Sunrise over a rippled beach. The camera works in metres down to submillimetres.
uniform mat3 view;
uniform sampler2D future;
uniform vec3 sun;
uniform sampler2D diffuseMap,normalMap,fineMap,fineNm,skyMap;
uniform float fl,focus;
const vec2 zero=vec2(.0);
//BANK
float surfEdge(float z){
 return shore(z)-.37-.25*sin(t*1.64+z*.91)-.16*sin(z*3.+t*.71)-.05*sin(z*7.34+t*.56);
}
float sea(vec2 p){
 float d=p.x-surfEdge(p.y);
 float l=p.x+t*.83+.26*sin(p.y*1.32)+.18*sin(t+p.y*.62);
 float top=.011+(.039*sin(l*3.26)+.009*sin(l*9.7+p.y*1.27))+.044*pow(.5+.5*sin(l*4.81+.9),6.);
 return (.098*(shore(p.y)-surfEdge(p.y))+.002)*(1.-S(.03,1.83,d))+S(-.15,2.2,d)*top;
}
float elevation(vec2 x){
 float d=x.x-surfEdge(x.y);
 if(d<-.12)return beach(x);
 return mix(beach(x),sea(x),S(-.12,.11,d));
}
vec3 sky(vec3 rd){
 float bearing=atan(rd.x,rd.z)-atan(sun.x,sun.z);
 float alt=asin(clamp(rd.y,-1.,1.));
 vec2 u=vec2(.60474+.1692*bearing,.5117+(alt-.055)*.236);
 u.y=max(.501,u.y);
 vec3 env=textureLod(skyMap,u,.11).rgb;
 vec3 horizon=vec3(.91,.47,.23);
 vec3 graded=env*vec3(.086,.059,.059);
 graded+=vec3(.014,.047,.092)*S(.026,.31,alt);
 float shade=length(rd-sun);
 graded+=vec3(1.,.51,.24)*(.068/(.014+shade*shade*4.35)+14.*ga(shade*52.));
 graded+=vec3(8.,6.,3.2)*(1.-S(.017,.0198,shade));
 float fog=exp(-max(.0,alt)*24.);
 graded+=horizon*fog*.08;
 return graded;
}
float ridge(vec2 p){
 float f=N2(p*3.48);
 float a=.51*N2(p)+.27*f+.14*N2(7.*p)+.08*N2(16.*p);
 return a;
}
vec3 ocean(vec3 eye,vec3 rd,vec3 hit,float depth,vec3 beachCol,float beachZ){
 vec2 p=hit.xz;
 float front=surfEdge(p.y);
 vec2 flow=p+vec2(t*.52,.12*t);
 float bank=front-p.x;
 float f=S(1.,11.,-bank);
 float fade=1.-S(3.,34.,depth);
 vec2 wind=R(.41)*flow;
 float coarse=fb2(wind*vec2(11.,5.));
 float fine=fb2(wind*vec2(28.,18.)+coarse*1.7);
 float white=fb2(wind*vec2(63.,58.)+fine*2.3);
 float shoreDist=-bank+(coarse-.5)*.31+.09*(fine-.44)+.057*(white-.5);
 float wave=flow.x+.23*sin(p.y*1.43+t*.24)+.36*sin(p.y*.67+1.)+coarse*.26;
 float top=pow(.5+.5*sin(wave*4.17+t*1.82),5.);
 float runup=ga((shoreDist-.078)*6.2);
 float breaking=runup+top*S(.27,1.86,shoreDist)*(1.-f*.64);
 vec3 n=normalize(vec3(.116*cos(wave*3.6+t*1.05),1.,.07*sin(wave*4.4+p.y*3.3)));
 vec3 bumps=vec3((N2(wind*vec2(18.,57.))-.5),.0,(fine-.5)*2.4);
 n=normalize(n+bumps*(.028+.6*S(0.,3.3,shoreDist))*fade);
 vec3 r=reflect(rd,n);
 float h=length(r-sun);
 float crest=pow(1.-sat(-dot(rd,n)),4.);
 vec3 reflection=min(sky(r),vec3(3.,2.6,1.9))*.69;
 vec3 c=mix(vec3(.005,.052,.065),vec3(.021,.137,.157),S(.18,.75,coarse)*S(.2,1.81,shoreDist));
 c=mix(c,reflection,.047+.49*crest);
 c+=vec3(1.43,.84,.28)*exp(-h*17.)*(.13+.9*fine);
 float foam=.68*coarse+.49*fine+.82*white;
 vec3 froth=mix(vec3(.104,.145,.174),vec3(1.28,1.16,.94),S(.68,1.39,foam));
 float cov=S(.84,1.47,breaking*.77+foam*.63)*S(-.009,.024,shoreDist);
 c=mix(c,froth,cov);
 c+=vec3(.83,.74,.61)*ga(shoreDist*64.)*(.21+.96*white);
 c=mix(c,vec3(.14,.17,.21)+vec3(.62,.37,.094)*exp(-abs(rd.x-sun.x)*11.),S(42.,322.,depth));
 return mix(beachCol,c,S(-.018,.016,shoreDist));
}
vec3 ground(vec3 eye,vec3 rd,vec3 hit,float depth){
 vec2 p=hit.xz;
 float x=shore(p.y)-p.x;
 float wet=1.-S(.31,1.26,x+.075*sin(p.y*3.1));
 float r=clamp(.0014*depth,.000021,.11);
 vec2 k=vec2(r,0.);
 float D=beach(p);
 vec3 n=normalize(vec3(beach(p-k.xy)-beach(p+k.xy),2.*r,beach(p-k.yx)-beach(p+k.yx)));
 vec2 u=R(.31)*p;
 float lod=clamp(log2(depth*1801./(res.y*fl*max(.11,-rd.y))),0.,10.);
 vec3 map=textureLod(diffuseMap,u*.62,lod).rgb;
 vec3 nm=textureLod(normalMap,u*.62,lod).xyz*2.-1.;
 vec3 micro=textureLod(fineMap,u*3.1,lod+.64).rgb;
 vec3 nm2=textureLod(fineNm,u*3.1,lod+1.65).xyz*2.-1.;
 vec3 mac=n;
 n=normalize(n+.59*vec3(nm.x,0.,nm.y)+.53*vec3(nm2.x,0.,nm2.y));
 float l=dot(n,sun);
 float light=dot(mac,sun);
 float rough=fb2(p*28.5);
 float scatter=.48+.65*rough;
 vec3 albedo=vec3(1.16,.724,.357)*(.47+1.15*map.r+.16*map.g)*(.327+micro.r*1.46);
 albedo*=mix(vec3(.93,1.,1.08),vec3(.27,.26,.29),wet);
 float shadow=1.;
 float microVis=1.-S(.062,.95,depth);
 vec4 speck=textureLod(grit,p/.0571,clamp(log2(depth*23000./(res.y*fl)),0.,7.));
 vec3 kaolinite=mix(vec3(.39,.16,.054),vec3(1.37,1.2,.86),S(.11,.78,speck.b));
 float coal=1.-S(.048,.128,speck.g);
 kaolinite=mix(kaolinite,vec3(.126,.086,.076),coal);
 kaolinite*=.072+.96*S(.008,.182,speck.a);
 kaolinite*=.72+.49*speck.g+.35*(N2(p*35570.)-.5);
 albedo=mix(albedo,kaolinite*(.45+1.32*speck.r),microVis*.89);
 albedo*=1.-.90*exp(-dot(p-vec2(.054,.038),p-vec2(.054,.038))*935.);
 float D0=max(.0016,r);
 for(int i=0;i<6;i++){
   vec2 q=p+sun.xz*D0;
   float h=(sandLevel(q)-D)/D0;
   shadow=min(shadow,1.-S(.05,.204,h));
   D0*=2.64;
 }
 vec3 ambient=vec3(.097,.103,.119)*(.7+.31*n.y);
 vec3 c=albedo*(ambient+vec3(2.66,1.58,.941)*(.035+max(.0,l))*(.12+.88*shadow));
 c+=vec3(1.,.69,.41)*(.13+.28*rough)*pow(1.-max(0.,dot(n,-rd)),4.)*shadow;
 vec3 reflectV=reflect(rd,n);
 float sh=length(reflectV-sun);
 c+=vec3(1.36,.84,.38)*.18*exp(-sh*8.)*shadow;
 float shimmer=ga(length(reflectV-sun)*25.);
 c+=vec3(1.7,1.25,.63)*shimmer*shadow*scatter;
 vec3 water=normalize(mix(vec3(0,1,0),n,.29));
 vec3 shine=sky(reflect(rd,water));
 c+=shine*wet*(.051+.37*pow(1.-sat(-rd.y),4.));
 c*=.71+.48*S(.18,.81,rough);
 c+=vec3(.11,.079,.033)*microVis*speck.r*speck.a;
 float among=(1.-S(.0026,.0074,length(p)))*ease(13.24,15.79);
 c*=1.-.76*among;
 c*=1.-.956*ease(17.98,20.96);
 return c;
}
void main(){
 vec2 p=fixuv(uv);
 vec3 rd=normalize(transpose(view)*vec3(p,fl));
 vec3 eye=relativeCamera();
 vec3 c=sky(rd);
 float z=focus*140.+200.;
 float depth=.00003;
 bool contact=false;
 if(rd.y<.164){
  for(int i=0;i<85;i++){
   vec3 hit=eye+depth*rd;
   float h=hit.y-elevation(hit.xz);
   if(h<max(depth*.00014,.000001)){contact=true;break;}
   depth+=h/((depth<.49?.76:.56)+abs(rd.y));
   if(depth>255.)break;
  }
  if(contact){
   vec3 hit=eye+depth*rd;
   vec2 q=hit.xz;
   z=depth*dot(rd,transpose(view)*vec3(0,0,1));
   float d=q.x-surfEdge(q.y);
   if(d<.3)c=ground(eye,rd,hit,depth);
   if(d>-.21)c=ocean(eye,rd,hit,depth,c,z);
   float mist=1.-exp(-max(.0,depth-4.5)*.012);
   c=mix(c,vec3(.252,.216,.19)+vec3(.68,.31,.09)*exp(-length(rd-sun)*5.),.77*mist);
  }else if(rd.y<.0){
    z=225.;
    c=vec3(.133,.161,.186)+vec3(.53,.31,.103)*exp(-abs(rd.x-sun.x)*8.3);
  }
 }
 float solar=length(rd-sun);
 c+=vec3(1.,.449,.141)*(.094*exp(-solar*2.9)+.044*exp(-solar*9.));
 if(t>=19.){
     vec3 far=textureLod(future,uv,0.).rgb;
     float w=fb(vec3(3.*p,t*.071));
     float sweeper=.48*p.y-.049*p.x+.35*(w-.53);
     float sky=ease(19.42,21.36);
     float night=S(19.43,21.34,t+sweeper);
     float hit=1.-S(.027,.209,z);
     float depthFactor=S(19.91,21.8,t+sweeper);
     float u=mix(night,depthFactor,hit);
     c=mix(c,far,u);
 }
 frag=vec4(c,z); gl_FragDepth=z/(z+focus);
}
