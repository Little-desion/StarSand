uniform mat3 view;
uniform float focus,fl;
uniform vec3 eye,birth;
uniform sampler3D curlmap;
vec3 rayAt(vec2 p){return normalize(transpose(view)*vec3(fixuv(p),fl));}
vec4 gas(vec3 x){return textureLod(curlmap,x,0.);}
vec4 turb(vec3 x){return gas(x)*2.-1.;}
const vec3 solder=vec3(1.84,.582,.103);
const vec3 arctic=vec3(.066,.574,1.52);
const vec3 milk=vec3(1.514,1.253,.786);
const vec3 edgeIce=vec3(.19,1.09,1.67);
vec3 carbon(float h){
 vec3 a=mix(vec3(.092,.005,.004),vec3(1.04,.084,.007),S(.03,.61,h));
 a=mix(a,vec3(1.37,.341,.024),S(.33,1.032,h));
 a=mix(a,vec3(1.527,.979,.298),S(.79,1.619,h));
 a=mix(a,vec3(1.5,1.389,1.148),S(1.42,2.545,h));
 return a*h;
}
float thin(float x,float b,float aa){
 float k=max(b,aa);
 return ga((fract(x+.5)-.5)/k)*b/k;
}
vec2 sphereHit(vec3 ro,vec3 rd,float r){
 float b=dot(ro,rd);
 float h=r*r-dot(cross(ro,rd),cross(ro,rd));
 return vec2(-b-sqrt(abs(h)),-b+sqrt(abs(h)))*sign(h)-vec2(10.)*step(h,0.);
}
vec3 outer(vec3 ro,vec3 rd){
 vec3 v=rd+.042*ro;
 float m=gas(v*.57).z;
 float f=fb(v*4.81+2.14*turb(v*.24).xyz);
 float w=pow(sat(f+.17*m),4.);
 vec3 glow=(.16+m)*mix(vec3(.011,.025,.074),vec3(.048,.011,.063),m);
 vec3 b=glow*(w+.04)+vec3(.00082,.002,.005);
 vec2 a=vec2(atan(rd.x,rd.z),asin(rd.y));
 vec3 sky=textureLod(stars,a*vec2(.47,.644),.05).rgb;
 b+=sky*(.29+.81*w);
 return b;
}

