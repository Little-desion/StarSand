#version 410 core
in vec3 local,I,normal;
in float depth;
in vec2 coord0;
flat in vec4 mineral;
in float crest;
uniform float t,focus;
uniform bool shell;
uniform sampler3D dust;
out vec4 frag;
float N(vec3 u){return textureLod(dust,u/128.,0.).r;}
vec3 V(vec3 u){return textureLod(dust,u/128.,0.).xyz-.5;}
float fb(vec3 u){return .48*N(u)+.29*N(2.21*u+8.)+.163*N(4.2*u)+.067*N(8.91*u);}
float g(float a){return exp(-a*a);}
#define S smoothstep
void main(){
 vec3 L=normalize(vec3(.38,.26,1.));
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
  // The same frosted quartz, feldspar and basalt mixture throughout the frame.
  vec3 a=local+mineral.xyz*83.;
  vec3 n=normalize(n0+.18*V(a*9.2)+.24*V(a*22.1)+.165*V(a*86.2));
  float facing=clamp(dot(n0,-dir),0.,1.);
  float back=dot(L,n0);
  float key=max(0.,dot(L,n));
  float spec=max(0.,dot(reflect(dir,n),L));
  float q=fb(a*3.4);
  float v=fb(a*11.1+.37*q);
  float chips=fb(a*32.7);
  float frost=clamp(.8*(v-.32)+.69*(q-.42)+.39*chips,.0,1.);
  float hue=clamp(mineral.z+.42*(frost-.53),0.,1.);
  vec3 body=mix(vec3(.39,.176,.071),vec3(.984,.821,.638),S(.08,.89,hue));
  float coal=(1.-S(.059,.134,mineral.z));
  body=mix(body,vec3(.094,.058,.039),coal);
  float occlusion=S(-.14,1.33,crest);
  vec3 ambient=vec3(.19,.209,.24)*(.56+.63*frost);
  c=body*(ambient+vec3(2.08,1.15,.62)*(.058+.23*S(-.85,.86,back)+.91*key));
  float stone=.16+.47*mineral.y+.37*hue;
  vec3 emit=vec3(.97,.475,.237)*stone;
  float light=.43+.84*S(-.75,.531,back)+.32*key;
  c+=emit*(1.-coal)*(.43+.31*q)*light*(.581+.68*frost);
  c+=vec3(.83,.56,.27)*pow(1.-facing,2.45)*S(-.77,.64,back);
  c*=.28+.57*q+.78*chips;
  c*=.29+.84*occlusion;
  c+=vec3(1.51,.93,.52)*(.58*pow(spec,26.)+5.14*pow(spec,148.))*(.19+occlusion);
 }
 gl_FragDepth=depth/(depth+focus);
 frag=vec4(c,depth);
}
