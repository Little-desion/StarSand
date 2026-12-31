// The shock front is a turbulent, expanding shell in object space.
vec3 cloud(vec3 ray,vec3 eye,vec2 p,float clock,out float mask){
 float nearD=-dot(ray,eye);
 float b2=dot(eye,eye)-nearD*nearD;
 float dt=.060;
 float k=h(gl_FragCoord.xy+fract(71.121*t)*133.),trans=1.;
 vec3 sum=vec3(0);
 float time=.21*clock;
 for(int i=0;i<54;i++){
  float z=(float(i)+k-27.)*dt;
  vec3 x=eye+(nearD+z)*ray;
  float l=sqrt(max(.00001,b2+z*z));
  vec3 d=x/l;
  vec3 w=(.42*x+1.36*d);
  w.xy=R(.28*l)*w.xy;
  w+=V(w*1.52+time)*.64;
  float ridge=fb(w*1.26+.2);
  float outer=.93+(ridge-.47)*1.14;
  float distanceShell=abs(l-outer);
  float a=exp(-distanceShell*3.3);
  if(a<.014)continue;
  vec3 q=(d*2.42+x*.9)-.55*time*d+V(w*1.6)*.65;
  vec3 f=q+V(q*2.2+time)*.34;
  float vol=fb(f*1.53);
  float filament=abs(fb(f*2.+.48*vol+8.)-.51);
  float dens=pow(max(.001,vol-.245),2.5)*18.*a;
  float ash=exp(-45.*filament)*a;
  float m=.32*dens+.07*ash;
  float heat=.61*dens+pow(ash,2.)*1.1;
  float bright=(.5+ga((l-outer)*27.)*1.1)*S(.28,.71,ridge);
  vec3 fire=hot(heat*bright*1.73);
  vec3 haze=mix(vec3(.024,.085,.31),vec3(.28,.025,.055),S(.37,.65,vol))*dens;
  vec3 emitted=mix(haze*.47,fire+.048*dens*vec3(.65,.07,.01),.08+.92*S(-.75,.28,d.x*.42-d.y*.65+.8*(N(w*1.3)-.45)));
  sum+=trans*(.234*emitted+vec3(.014,.064,.155)*ash*ash*exp(-distanceShell*5.));
  trans*=exp(-m*(1.48-.81*S(.2,.76,vol)));
 }
 mask=trans;
 return sum;
}
vec3 swoop(vec2 p,float scale,float a){
 vec2 q=R(-a)*p;
 float x=q.x/scale;
 float Y=q.y/scale;
 float g=S(-.2,.28,x)*(1.-S(1.0,1.35,x));
 float arc=-.18*x+.36*x*x+.03*sin(x*7.+t*2.);
 float r=Y-arc;
 vec2 u=vec2(x-t*.78,Y-arc);
 vec3 s=vec3(u*vec2(3.,17.),.32*t);
 float drift=fb(s)-.48;
 r+=.22*drift*(.21+.8*x*x);
 float f=fb(s*3.+1.8*drift);
 float arm=(.004+.33*sq(max(0.,x-.41)));
 float j=.0;
 for(int i=0;i<2;i++){
   float v=abs(r-arm*(float(i)*2.-1.));
   j+=exp(-v*37.)*(.34+2.6*f*f)+exp(-v*160.)*2.8*S(.25,.6,f)+exp(-v*13.)*.14;
 }
 return hot(j*g*(.38+.8*f));
}
void main(){
 vec2 p=fixuv(uv);
 float tt=t;
 float bank=.21*sin(t*1.4)-.24+.19*t;
 float zoom=mix(.92,.323,ease(-.4,2.85));
 vec2 cen=mix(vec2(-.47,-.15),vec2(-.054,.01),ease(-.05,2.7));
 vec2 q=R(-bank)*(p-cen);
 vec2 r=q/zoom;
 vec3 eye=vec3(0.,0.,-3.25);
 vec3 dir=normalize(vec3(r/3.08,1));
 eye.xz=R(-.25*t)*eye.xz;dir.xz=R(-.25*t)*dir.xz;
 float trans;
 vec3 plasma=cloud(dir,eye,p,t,trans);
 float lr=length(r);
 float ang=atan(r.y,r.x);
 vec3 noise=vec3(cos(ang),sin(ang),lr*.09-.19*t);
 float rays=fb(noise*vec3(41.,41.,2.));
 float w=fb(4.*vec3(r*.85,t*.085)+.34*fb(vec3(r*9.,1.2)));
 float core=(.007+pow(rays,9.)*.7)/(.00034+lr*lr);
 vec3 center=hot(core*(1.-S(.22,1.52,lr))*(.36+trans*.73));
 vec3 c=plasma*1.16+center+flare(p-cen,vec3(2.,1.08,.58),zoom*1.4);
 float ring=abs(lr-1.17-.009*sin(5.*ang+t));
 c+=vec3(.13,.41,1.)*(.042*exp(-16.*ring)+.081*exp(-285.*ring))*(.15+w);
 c+=skyStars(R(-bank)*p*(.71/zoom)+.35)*(.09+.69*S(.62,1.52,lr))*trans;
 c+=vec3(.04,.135,.45)*(.015+1.8*pow(w,5.))*trans;
 c+=swoop(q,zoom*(.35+1.19*ease(-.15,1.83)),.24+.12*sin(t*1.18))*.57;
 frag=vec4(max(c,vec3(0)),1);
}
