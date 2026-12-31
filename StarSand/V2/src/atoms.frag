#version 410 core
in vec2 local;
flat in vec3 meta,cen;
uniform vec3 key;
uniform float t;
uniform sampler3D dust;
out vec4 frag;
#define S smoothstep
#define sq(x) ((x)*(x))
#define ga(x) exp(-sq(x))
float N(vec3 p){return textureLod(dust,p/128.,0.).r;}
float fb(vec3 p){return .46*N(p)+.31*N(p*2.035)+.151*N(p*4.16)+.079*N(p*8.23);}
void main(){
 vec2 p=local;
 float r2=dot(p,p);
 if(r2>1.)discard;
 float d=sqrt(r2);
 float zz=sqrt(1.-r2);
 vec3 n=vec3(p,zz);
 vec3 view=normalize(vec3(-cen.xy*.6,cen.z));
 vec3 ref=reflect(-view,n);
 float z=cen.z-meta.x*zz;
 float fz=S(.11,1.17,z)*(1.-S(2.2,12.,z));
 float hero=meta.z;
 vec3 color;
 vec3 point=vec3(n.xy,-n.z);
 vec3 r=point*5.5+cen*.12;
 float f=fb(r+1.71*fb(r*1.33-t*.66));
 float y=fb(3.14*r+1.71*f+t*.43);
 float rim=pow(1.-zz,2.);
 vec3 lit=normalize(vec3(key.xy-cen.xy,cen.z-key.z)+vec3(.001));
 float a=max(.0,dot(lit,n));
 float power=1./(.74+length(key-cen)*.51);
 if(hero<.5){
  vec3 blue=mix(vec3(.035,.11,.21),vec3(.21,.48,.72),meta.y);
  float sp=pow(max(0.,dot(ref,normalize(vec3(-.76,.46,.17)))),24.);
  float tr=pow(max(0.,dot(ref,lit)),62.);
  float edge=ga((d-.916)*23.);
  vec3 m=vec3(1.,.47,.169);
  color=blue*(.061+.23*rim+.24*edge+(.08+.11*y)*zz);
  color+=blue*pow(zz,8.)*(.11+.8*meta.y)*(.41+.7*y);
  color+=blue*ga((d-.79)*11.)*S(.13,.66,-p.y)*.57;
  color+=vec3(.81,.92,1.05)*(sp*1.76+.33*rim*max(0.,-p.x));
  color+=m*power*(.094*a+rim*1.46*a+1.45*edge*pow(a,3.)+2.81*tr);
  color+=m*power*ga(length(p+.52*lit.xy)*3.)*.49;
  color*=.46+.87*f;
  color=mix(vec3(.0023,.006,.016)+blue*.025,color,fz);
 }else{
  // Density and angular filaments share a field with a hot core.
  float ring=ga((d-.59-.31*(f-.5))*24.7);
  float filament=ga((f-.45)*38.)*S(.28,.68,y);
  float heat=pow(max(.05,f),4.)*3.1+ring*.12+filament*.91;
  float glare=.104/(.009+r2)*(.53+f);
  color=vec3(1.06,.31,.052)*(heat+glare)*(.51+.58*zz);
  color+=vec3(1.71,.91,.31)*glare*glare*.56;
  color+=vec3(1.47,.58,.13)*(.67*rim+ga((d-.857)*28.)*(.21+.21*y));
  color+=vec3(.96,.75,.43)*ga((d-.977)*71.)*1.57;
  color+=vec3(.83,.51,.27)*pow(max(0.,dot(ref,normalize(vec3(-.61,.82,.08)))),32.);
  color+=vec3(1.9,1.19,.59)*S(11.58,13.,t);
 }
 gl_FragDepth=S(0.,29.,z);
 frag=vec4(color,z);
}
