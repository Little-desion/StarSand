#version 410 core
in vec2 uv;
layout(location=0) out vec4 frag;
uniform sampler2D src,aux,field,stars,tex,soft,depthmap;
uniform sampler3D dust;
uniform float t;
uniform vec2 res;
#define PI 3.14159265359
#define TAU 6.28318530718
#define S smoothstep
#define sat(x) clamp(x,0.,1.)
#define sq(x) ((x)*(x))
#define ga(x) exp(-sq(x))
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
float h(vec2 p){
 vec3 v=fract(p.xyx*vec3(.1031,.1030,.0973));
 v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float hash(float n){vec3 p=fract(n*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
vec2 fixuv(vec2 x){return (x-.5)*vec2(1.7777778,1);}
vec2 fixp(vec2 x){return x*vec2(.5625,1)+.5;}
float N(vec3 x){return textureLod(dust,x/128.,0.).r;}
float N2(vec2 x){return textureLod(field,x/1024.,0.).r;}
vec3 V(vec3 x){return textureLod(dust,x/128.,0.).rgb-.5;}
const mat3 turn=mat3(0,.8,.6,-.8,.36,-.48,-.6,-.48,.64);
float fb(vec3 x){
 float y=.5*N(x);x=turn*x*2.06+5.2;y+=.25*N(x);x=turn*x*2.02+5.6;y+=.125*N(x);x=turn*x*2.08;y+=.065*N(x);x=turn*x*2.12;return y+.04*N(x);}
float fb2(vec2 x){
 float y=.5*N2(x);x=R(.9)*x*2.06+5.2;y+=.25*N2(x);x=R(.9)*x*2.02+5.6;y+=.125*N2(x);x=R(.9)*x*2.08;y+=.065*N2(x);x=R(.9)*x*2.12;return y+.04*N2(x);}
vec3 skyStars(vec2 p){return textureLod(stars,p*vec2(.35,.62),0.).rgb;}
vec3 flare(vec2 p,vec3 col,float size){
 p/=size;float d=length(p);
 return col*(.007/(.0005+d*d*220.)+.55*ga(p.y*460.)*exp(-abs(p.x)*7.)+.026*ga(p.y*90.)*exp(-abs(p.x)*3.)+.43*exp(-d*24.));}
vec3 hot(float x){
 return x*mix(mix(vec3(.97,.063,.023),vec3(1.55,.42,.047),S(.07,.76,x)),mix(vec3(1.72,.68,.13),vec3(1.78,1.32,.75),S(2.,5.0,x)),S(.65,1.6,x));}
float ease(float a,float b){return S(a,b,t);}
vec3 disk(vec2 p);

