#version 410 core
in vec3 local,I,normal;
in float depth;
in vec2 coord0;
flat in vec4 mineral;
in float crest,loft;
in vec3 shadowpos;
uniform sampler2D occ;
uniform bool solar;
uniform vec2 size;
uniform sampler2D future;
uniform float t,focus;
uniform bool shell;
uniform sampler3D dust;
out vec4 frag;
float N(vec3 u){return textureLod(dust,u/128.,0.).r;}
vec3 V(vec3 u){return textureLod(dust,u/128.,0.).xyz-.5;}
float fb(vec3 u){return .48*N(u)+.29*N(2.21*u+8.)+.163*N(4.2*u)+.067*N(8.91*u);}
float g(float a){return exp(-a*a);}
#define S smoothstep
#define satSand(x) clamp(x,0.,1.)
#define easeSand(x,y) S(x,y,t)
void main(){
 if(solar){gl_FragDepth=gl_FragCoord.z;frag=vec4(1.);return;}
 vec3 L=normalize(vec3(.49,.36,1.));
 vec3 dir=normalize(I);
 vec3 n0=normalize(normal),c;
 if(shell){
  float u=coord0.x,v=coord0.y;
  vec3 grain=V(vec3(u*63.,v*52.,v*.11));
  vec3 n=normalize(n0+grain*.28);
  float ring=.74+.19*sin(u*48.+v*.53+sin(7.3*v)*.42)+.13*sin(196.*u)*grain.x;
  float ridges=.62+.36*cos(47.25*v+.09*sin(20.*u+v));
  vec3 dye=mix(vec3(.72,.29,.092),vec3(.97,.90,.79),S(.02,1.,.47+sin(11.*v)*.31+.33*ring+sin(7.*u)*.36));
  dye+=.18*S(.82,.97,u);
  float diffuse=max(.0,dot(n,L));
  float spec=max(.0,dot(L,reflect(dir,n)));
  c=dye*(.53+.47*ridges)*(.21+.79*ring)*(.91+.39*grain.y+.36*(fb(vec3(u*119.,v*18.,1.716))-.5));
  c*=vec3(.12,.14,.17)+vec3(1.1,.69,.37)*(.23+.73*diffuse);
  c+=vec3(1.,.76,.49)*(.28*pow(spec,24.)+.81*pow(spec,121.));
  c*=.56+.44*S(.11,.72,u);
 }else{
  // Mineral inclusions seen through a shallow refracting front surface.
  float amber=S(.025,.20,mineral.z)*(1.-S(.22,.43,mineral.z));
  float basalt=1.-S(.011,.081,mineral.z);
  float feldspar=S(.625,.803,mineral.z);
  float grey=S(.28,.431,mineral.z)*(1.-S(.5,.72,mineral.z));
  float clear=clamp(1.-.8*feldspar-.98*basalt-.39*amber-.28*mineral.y,.0,1.);
  vec3 a=local+mineral.xyz*71.;
  vec3 pit=V(a*12.7);
  vec3 coarse=V(a*4.46);
  float mottled=fb(a*2.82);
  float frost=S(.31,.64,mottled+.089*pit.z);
  // Fracture planes under a weathered, etched layer.
  vec3 face=normalize(cross(dFdx(I),dFdy(I)));
  face=face*sign(dot(face,n0));
  vec3 nn=normalize(mix(n0,face,.185+.13*clear));
  vec3 n=normalize(nn+(.27-.195*clear)*(pit*.71+coarse*.57+V(a*46.)*.58));
  float cosine=clamp(dot(n,-dir),0.,1.);
  float key=max(.0,dot(L,n));
  float spec=max(.0,dot(reflect(dir,n),L));
  float hdot=clamp(dot(n,normalize(L-dir)),0.,1.);
  vec3 refr=refract(dir,n,.652);
  float chord=.26+1.21*sqrt(max(.0,cosine));
  vec3 samplePt=a+refr*(.29+.21*coarse.x);
  float inclusions=fb(4.42*samplePt+.19*coarse);
  float crack=abs(N(4.14*samplePt+pit*.26)-.45);
  float stripe=g(crack*39.);
  float dusts=fb(16.*samplePt+coarse);
  float seam=g((inclusions-.487)*56.)*(.38+.68*frost);
  float dotting=S(.744,.93,dusts);
  vec3 base=mix(vec3(.83,.732,.591),vec3(.963,.63,.282),amber);
  base=mix(base,vec3(.495,.481,.463)*(.38+.89*mineral.y),grey);
  base=mix(base,vec3(.923,.801,.659),feldspar);
  base=mix(base,vec3(.099,.092,.064)*(.47+mineral.x),basalt);
  vec2 uvShadow=.5+.5*shadowpos.xy;
  float minor=.5+.5*shadowpos.z;
  float shadow=0.;
  for(int j=0;j<12;j++){
    float th=float(j)*2.39996;
    vec2 of=vec2(cos(th),sin(th))*sqrt((.35+float(j))/12.)*.00236;
    float v=textureLod(occ,uvShadow+of,0.).r;
    shadow+=S(-.00028,.00039,v-minor+.00036);
  }
  shadow/=12.;
  shadow=mix(shadow,1.,max(loft,easeSand(17.33,20.32)));
  float skyLight=S(-.31,.918,crest);
  vec3 sky=vec3(.188,.191,.204)*(.64+.38*n.y);
  vec3 bounce=vec3(.266,.165,.088)*(.57-.35*n.y);
  vec3 diffuse=base*(sky+bounce)*(.61+.48*mottled);
  vec3 direct=vec3(2.29,1.42,.816)*(.088+.93*key+.13*max(.0,dot(n0,L)));
  float ambient=.29+.71*skyLight;
  c=diffuse*ambient+base*direct*(.105+.82*shadow);
  // Grain body attenuates refracted rays, backlight catches chips and the rims.
  vec3 absorption=vec3(.47,.63,.827)+amber*vec3(.0,.51,1.71);
  vec3 trans=exp(-chord*absorption*(.4+inclusions*1.6));
  float light=sqrt(clamp(.26+.68*dot(L,refr)+.24*coarse.x,0.,1.));
  float interior=.35+1.24*pow(satSand(1.73*inclusions-.29),1.57)+.37*seam+.19*stripe;
  vec3 body=vec3(1.54,1.12,.73)*trans*interior*(.236+.84*shadow)*light;
  body+=sky*vec3(1.21,1.03,.83)*(.17+.96*frost)*ambient;
  body+=vec3(.83,.52,.31)*(.21*stripe+.07*seam)*(.36+.93*shadow);
  c=mix(c,body,.82*clear);
  c*=.51+.43*mottled+.57*dusts;
  c*=1.-.86*dotting;
  c*=1.-.21*grey*clear;
  float fresnel=.041+.94*pow(1.-cosine,4.3);
  vec3 ref=reflect(dir,n);
  c+=fresnel*vec3(.72,.763,.866)*(.24+.61*max(.0,ref.y))*(.33+.56*shadow)*(.47+.84*clear);
  c+=vec3(1.21,.647,.33)*pow(1.-cosine,2.84)*S(-.22,.93,dot(n,L))*(.38+.71*shadow);
  c+=vec3(1.61,1.15,.82)*(.037+.91*shadow)*(.19*pow(spec,10.)+(.37+1.2*clear)*pow(spec,64.)+12.*pow(spec,487.));
  c+=vec3(1.21,.96,.72)*pow(hdot,91.)*(.06+.72*shadow)*clear;
  c*=.82+.27*N(a*139.);
  c*=vec3(1.06,.964,.965);
  float tint=mix(1.,.56+.67*mineral.y,clear);
  c*=tint;
  c+=vec3(.844,.662,.475)*.27*clear*g((inclusions-.56)*6.)*(.41+.59*shadow);
  c+=vec3(.73,.49,.28)*clear*satSand(dot(-dir,L)*(-1.4))*g((mottled-.38)*37.)*(.17+cosine*.19);
  float lightFall=easeSand(17.82,20.87);
  c=mix(c,c*vec3(.027,.022,.029)+vec3(.004,.005,.01)+vec3(1.17,.524,.169)*(.14*pow(1.-cosine,2.8)*(.31+.66*key)+key*.26)*loft,lightFall);

 }
 if(t>19.08){
   vec2 u=gl_FragCoord.xy/size;
   vec3 dst=textureLod(future,u,0.).rgb;
   float travel=S(20.24+loft*1.03,21.72+loft*1.55,t+.42*mineral.y);
   float fade=1.-S(20.,22.84,t);
   vec3 tint=vec3(.117,.072,.032)*(1.-fade);
   c+=min(dst,vec3(1.))*.048*(.48+loft)*S(19.08,20.29,t);
   c=mix(c,dst,travel);
 }
 gl_FragDepth=depth/(depth+focus);
 frag=vec4(c,depth);
}
