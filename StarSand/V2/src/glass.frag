// One wetting front in world space. The camera passes through this same surface.
uniform float shore,fl,focus;
uniform vec3 eye;
uniform vec2 frame;
uniform vec3 hero;
uniform mat3 view;
const vec2 shoreN=vec2(.918,.397);
float front(vec2 p){
 vec2 u=vec2(dot(p,vec2(-shoreN.y,shoreN.x)),dot(p,shoreN));
 return u.y-shore+.76*sin(u.x*.44-t*.82)+.21*sin(u.x*1.49+t)+.36*(N2(vec2(.31*u.x,t*1.22))-.5);
}
float surface(vec2 p){
 float r=front(p)+.14*sin(2.2*p.x+t*12.+2.8*p.y);
 vec2 pp=p+shoreN*t*9.8;
 float waves=.43*sin(.78*p.y-1.2*t+.15*p.x)+.136*sin(.76*pp.y+.13*pp.x)+.15*sin(pp.x*1.123+.19*pp.y);
 waves+=.09*(N2(pp*1.7)-.5)+.035*(N2(pp*4.1)-.5);
 return -1.09+S(-1.2,4.5,r)*(4.51+waves)+.51*ga((r-2.1)*.51);
}
vec3 normalAt(vec2 p){
 vec2 e=vec2(.056,0.);
 return normalize(vec3(surface(p-e.xy)-surface(p+e.xy),.112,surface(p-e.yx)-surface(p+e.yx)));
}
vec3 sky(vec3 dir){
 vec3 sun=normalize(vec3(.60,.42,.67));
 float c=max(0.,dot(dir,sun));
 float w=exp(-abs(dir.y)*4.7);
 vec3 s=mix(vec3(.007,.028,.069),vec3(.38,.62,.76),w);
 s+=vec3(1.,.54,.21)*(2.15*pow(c,22.)+21.*pow(c,361.));
 s+=vec3(.68,.83,1.)*ga((dir.y-.32)*15.)*(.15+.3*S(-.26,.6,dir.z));
 s+=vec3(.44,.68,.91)*ga((dir.y-.71)*6.)*.39;
 return s;
}
vec3 chromatic(vec2 q,vec2 ab,float lod){
 return vec3(textureLod(src,q+ab,lod).r,textureLod(src,q,lod).g,textureLod(src,q-ab,lod).b);
}
vec3 bubbles(vec3 c,vec2 u,float dist,float alpha) {
 for(int j=0;j<4;j++){
  float a=float(j);
  float scale=8.+a*a*2.6;
  vec2 v=u*scale+vec2(t*(-.82+.44*a),-t*(1.+a))+11.3*a;
  vec2 id=floor(v);
  vec4 seed=textureLod(field,(id+.5)/1024.,0.);
  vec2 p=fract(v)-.5+(seed.xy-.5)*.62;
  float r=.024+.093*pow(seed.w,3.);
  float d=length(p)/r;
  if(d<1.32){
   float k=alpha*(1.-S(.84,1.18,d))*S(.48,.82,seed.z);
   vec3 glint=vec3(.71,.88,1.29)*(.48*ga((d-.84)*5.)+1.72*ga(length(p/r-vec2(.34,.43))*3.8));
   c=mix(c,c*(.34+.26*d)+glint,k);
  }
 }
 return c;
}
vec3 surf(vec2 p,vec4 source,out float softness){
 vec3 w=transpose(view)*vec3((p-frame)/fl,1.);
 vec3 dir=normalize(w);
 float z0=source.a;
 float limit=min(58.,z0+.04);
 float top=surface(eye.xz);
 float cameraGap=eye.y-top;
 float under=1.-S(.04,1.85,cameraGap);
 float lift=ease(4.41,5.82);
 vec3 c=source.rgb;
 softness=0.;
 float z=-1.;
 if(cameraGap>0.){
  float u=0.;
  float prev=0.;
  float distanceFront=-front(eye.xz)/max(.056,dot(w.xz,shoreN));
  float lo=clamp(distanceFront-3.4,0.,limit);
  for(int i=1;i<=18;i++){
    u=mix(lo,limit,float(i)/18.);
    vec3 r=eye+u*w;
    if(r.y<surface(r.xz)&&front(r.xz)>-.85){z=u;break;}
    prev=u;
  }
  if(z>0.)for(int i=0;i<6;i++){
    float a=(prev+z)*.5;
    vec3 v=eye+w*a;
    if(v.y<surface(v.xz))z=a;else prev=a;
  }
 }
 if(z>0.){
  vec3 pos=eye+z*w;
  vec3 n=normalAt(pos.xz);
  float thick=max(.01,z0-z);
  float cosi=max(.0,dot(-dir,n));
  float fres=.032+.96*pow(1.-cosi,4.3);
  vec3 ref=reflect(dir,n);
  vec3 incoming=refract(dir,n,.75);
  vec2 uvbend=(view*(incoming-dir)).xy*vec2(.5625,1.)*min(.83,thick/max(.03,z0))*.73;
  vec2 q=uv+uvbend;
  float defocus=clamp(.55+log2(1.+abs(z-focus)*.19),0.,4.);
  vec3 sand=chromatic(q,uvbend*.039,defocus);
  float darken=exp(-.121*thick);
  float caustic=fb2(2.3*pos.xz+t*.41);
  vec3 clear=mix(vec3(.008,.059,.091),sand*vec3(.62,.92,1.02),darken);
  vec3 reflected=sky(ref);
  vec3 liquid=mix(clear,reflected,fres);
  softness=(.31+S(1.4,11.,abs(z-focus))*2.77)*lift*(1.-under)*S(.1,.6,thick);
  liquid+=vec3(.14,.46,.62)*(.056+.15*caustic)*S(.14,2.,thick);
  float ridge=front(pos.xz);
  float air=S(.55,.76,caustic)*.53*ga((ridge-2.9)/2.3);
  liquid+=vec3(.65,.78,.86)*air;
  liquid=bubbles(liquid,p*max(.6,z*.073)+vec2(0,-.48*t),z,ga((ridge-2.2)*.46));
  c=mix(c,liquid,lift*S(0.,.43,thick));
 }
 if(under>0.){
   vec2 drift=vec2(.37*t,-1.03*t);
   vec2 wobble=.031*V(vec3(3.4*p+drift,.36*t)).xy+.008*V(vec3(16.*p+drift,.45*t)).xy;
   vec3 sand=chromatic(uv+wobble,wobble*.16,0.);
   float rays=fb2(vec2(p.x*15.+p.y*7.,p.y*.69+t*1.9));
   vec3 water=sand*vec3(.63,.84,.91)+vec3(.002,.017,.032);
   water+=vec3(.021,.124,.177)*sq(rays)*S(-.35,.44,p.y);
   water=bubbles(water,p*focus*.18+vec2(.08*t,-1.27*t),1.,(1.-ease(7.22,7.62)));
   c=mix(c,water,under);
 }
 return c;
}
void main(){
 vec2 p=fixuv(uv);
 vec4 source=textureLod(src,uv,0.);
 vec3 c=source.rgb;
 float softness; c=surf(p,source,softness);
 float shift=ease(7.05,8.24);
 if(shift>.0){
   vec2 q=p-frame;
   float d=length(q);
   float a=atan(q.y,q.x);
   vec2 dp=vec2(cos(a),sin(a));
   float inclusions=fb(vec3(dp*3.8+q*2.,d*3.4-t*.74));
   float metric=d*(.36+.63*inclusions+.23*fb(vec3(q*5.4,2.7*t)));
   float radius=pow(shift,1.16)*1.63;
   float entrance=1.-S(radius*.26-.18,radius+.21,metric);entrance=mix(entrance,1.,ease(7.72,7.99));
   vec2 center=mix(frame,hero.xy,shift);
   vec2 lensSpace=R((1.-shift)*.105)*(p-center)*(.61+.39*shift)+hero.xy;
   vec3 inside=textureLod(aux,fixp(lensSpace),max(0.,(1.-shift)*4.65)).rgb;
   float halo=ga((metric-radius)*6.42)*sin(PI*shift);
   float beam=fb(vec3(dp*18.,d-t*.88));
   c=mix(c,inside,entrance*ease(7.05,7.685));
   c+=vec3(1.1,.511,.13)*halo*(.07+sq(beam)*.54);
 }
 frag=vec4(c,softness);
}
