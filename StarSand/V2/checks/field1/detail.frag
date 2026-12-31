#version 410 core
in vec3 local,I,normal;
in float depth;
in vec2 coord0;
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
  vec3 a=local+vec3(11.,15.,7.);
  vec3 n=normalize(n0+.28*V(a*9.2)+.23*V(a*22.1)+.33*V(a*86.2));
  float facing=clamp(dot(n0,-dir),0.,1.);
  float back=dot(L,n0);
  float key=max(0.,dot(L,n));
  float spec=max(0.,dot(reflect(dir,n),L));
  float q=fb(a*4.4);
  float v=fb(a*13.1+.37*q);
  float chips=fb(a*44.7);
  float frost=clamp(1.62*(v-.32)+.66*(q-.42)+.29*chips,.0,1.);
  vec3 body=mix(vec3(.68,.402,.207),vec3(.94,.841,.712),frost);
  float h=S(-.91,.6,local.y);
  vec3 ambient=vec3(.139,.141,.161)*(.27+.74*frost);
  c=body*(ambient+vec3(1.41,.88,.44)*(.12+.27*S(-.7,.54,back)+.87*key));
  vec3 emit=vec3(.91,.561,.215);
  vec3 w=a;
  float tau=1.;float scatter=0.;
  for(int j=0;j<12;j++){
    w+=normalize(dir-.39*n0)*.086;
    float k=fb(w*5.46+.19*q);
    tau*=1.-.185*S(.324,.661,k);
    scatter+=tau*S(.43,.671,k)*.102;
  }
  float light=.48+.88*S(-.75,.531,back)+.41*key;
  c+=emit*(.53*tau+scatter)*light*(.63+.54*frost);
  c+=vec3(.77,.51,.19)*pow(1.-facing,2.8)*S(-.97,.64,back);
  c*=.18+.47*q+.86*chips;
  c*=.16+.84*h;
  c*=.85+.29*N(a*149.4);
  c+=vec3(1.31,.77,.37)*(.41*pow(spec,15.)+2.*pow(spec,173.));
  float ember=S(14.06,17.75,t);
  vec2 uv=local.xy+vec2(.34,-.052)+.107*V(a*3.4).xy;
  float fleck=length(uv);
  vec3 core=vec3(1.47,.49,.061);
  c+=core*(.094+.23*ember)*g(fleck*2.1)*(1.41-frost);
  c+=core*.29*ember*g(fleck*9.);
 }
 gl_FragDepth=depth/(depth+focus);
 frag=vec4(c,depth);
}
