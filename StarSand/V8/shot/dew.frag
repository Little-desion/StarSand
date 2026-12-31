//BANK
// Millimetres. The lip of the scallop and the sand are in the same space.
const vec3 rim=vec3(-.65,3.47,.6);
vec3 heart,dims,anchor;
float stringR,detach,bead,hit,flow,delay,rest,stretch;
float join(float x,float y,float k){
 float h=sat(.5+.5*(y-x)/k);
 return mix(y,x,h)-k*h*(1.-h);
}
float globule(vec3 p) {
 vec3 s=(p-heart)/dims;
 s.xz*=1.+stretch*(.051+.236*clamp(s.y,-.77,1.6));
 s.y/=1.+.079*stretch;
 float a=length(s);
 float d=(a-1.)*min(dims.x,min(dims.z,dims.y));
 if(t>16.151)d+=rest*(.071*(sin(6.*p.x)*cos(4.*p.z))+.023*sin(12.*p.x+18.*p.z));
 if(t<15.98){
   vec3 arm=heart-anchor;
   float u=sat(dot(p-anchor,arm)/(.0005+dot(arm,arm)));
   float neck=(.166+.043*ga(u*5.1)+.14*u)*stringR;
   float attach=length(p-anchor-u*arm)-neck;
   float soft=join(d,attach,(.392+.103*stringR)*(1.-detach)+.0005);
   d=mix(soft,d,detach);
 }
 if(t>16.115){
    vec2 v=p.xz-heart.xz;
    float r=length(v);
    float fan=atan(v.y,v.x);
    float wav=.36*sin(11.*fan+.71)+.41*sin(7.*fan)+.16*sin(17.*fan+t*7.);
    float ring=.61+1.04*flow;
    vec2 slip=vec2(r-ring-.095*wav,p.y-.12-(.19+.34*wav)*hit);
    float crown=length(slip*vec2(.89,.81))-.154*hit;
    d=mix(d,join(d,crown,.083),S(16.115,16.234,t)*(1.-S(16.386,16.66,t)));
 }
 return d;
}
vec3 interfaceN(vec3 p){
 vec2 e=vec2(.0021,0.);
 return normalize(vec3(globule(p+e.xyy)-globule(p-e.xyy),globule(p+e.yxy)-globule(p-e.yxy),globule(p+e.yyx)-globule(p-e.yyx)));
}
// Background rays exit the back of the drop into the inverted sunset.
vec3 beyond(vec3 d,vec3 pos,float gloss){
 vec2 q=project(pos+d*min(7.3,max(1.7,(pos.y-.13)/max(.05,-d.y))));
 q=clamp(q,vec2(.012),vec2(.988));
 vec3 grains=textureLod(src,q,.96+gloss*2.1).rgb;
 vec3 sky=horizon(d);
 float blur=length(normalize(sun)-d);
 sky+=vec3(1.,.45,.091)*1.88*ga(blur*21.);
 float curtain=.69*S(.19,.65,d.y)*S(.0,.64,-d.x);
 sky=mix(sky,vec3(.12,.044,.015),curtain);
 vec3 c=mix(grains*.83,sky,S(-.055,.0,d.y));
 return c;
}
void main(){
 vec4 env=textureLod(src,uv,0.);
 if(t<11.68 || t>17.52){frag=env;return;}
 vec3 rd=cameraRay(uv);
 float cs=(view*rd).z;
 bead=S(11.68,12.71,t);
 float slide=1.-S(11.87,14.46,t);
 float hang=S(14.21,15.69,t);
 float pull=S(15.25,15.74,t);
 float free=sat((t-15.639)/.491);
 stretch=(.39+.61*hang)*bead*(1.-S(15.722,15.943,t));
 float fall=free*free;

 detach=S(15.734,15.823,t);
 stringR=(1.-.931*S(15.32,15.817,t))*(1.-detach)*bead;
 rest=S(16.14,16.41,t);
 hit=ga((t-16.325)*6.7);
 flow=1.-sq(1.-S(16.13,16.716,t));
 delay=S(16.30,17.15,t);
 anchor=rim+slide*vec3(-2.04,3.9,3.97);
 float sway=.039*sin(10.6*t+.71)*hang;
 heart=anchor+vec3(.145+sway,.179,-.187)*(1.-hang);
 heart+=vec3(.114*hang,-.14-.86*hang-.162*pull-1.399*fall,-.104*hang);
 heart.xz+=vec2(.053,-.036)*free;
 float r=.028+bead*(.312+.215*(1.-slide)+.179*hang);
 float wob=.093*ga((t-15.85)*4.1)*sin(25.1*(t-15.68));
 float vertical=1.+.151*hang-.151*detach+wob;
 dims=r*vec3(1./sqrt(vertical),vertical,1./sqrt(vertical));
 // Bounce and spread under surface tension, drain through the gaps in the bed.
 float flatten=S(16.125,16.295,t);
 float press=ga((t-16.288)*11.5);
 heart.y-=flatten*( .824+.048*press)+delay*.41;
 dims.y=mix(dims.y,.231-.084*press-.121*delay,flatten);
 dims.xz+=vec2(.769,.72)*flow;
 float around=dot(heart-eye,rd);
 float outside=length(eye+rd*around-heart);
 float bound=t<15.91?1.51:2.66;
 if(outside>bound){frag=env;return;}
 float ray=around-bound;
 float stop=min(around+bound,env.a/cs);
 bool found=false;
 for(int i=0;i<56;i++){
    if(ray>stop)break;
    float d=globule(eye+ray*rd);
    if(d<.00135){found=true;break;}
    ray+=max(.001,d*.761);
 }
 vec3 n;
 if(found)n=interfaceN(eye+ray*rd);
 else ray=stop;
 // Minute pinched-off beads separate from the crown and fall ballistically.
 if(t>16.23 && t<16.927){
   for(int i=0;i<6;i++){
      float id=float(i);
      float a=id*2.4+.27;
      float u=(t-16.23-.017*id)/(.409+.19*hash(17.3*id+1.6));
      vec3 h=vec3(cos(a),0.,sin(a));
      vec3 p=vec3(-.49,.192,.46)+h*(.89+u*(.84+.795*hash(id*7.62+.1)));
      p.y+=4.*u*(1.-u)*(.24+.620*hash(id*1.37+.32));
      float size=(.032+.051*hash(id+.93))*S(-.03,.01,u)*(1.-S(.96,1.16,u));
      vec3 oc=eye-p;
      float s=-dot(oc,rd);
      float q=size*size-dot(oc+s*rd,oc+s*rd);
      if(q>.000001 && s-sqrt(q)<ray){ray=s-sqrt(q); n=normalize(eye+ray*rd-p);found=true;}
   }
 }
 if(!found){frag=env;return;}
 vec3 pos=eye+ray*rd;
 vec3 enter=refract(rd,n,.75019);
 vec3 dir=reflect(rd,n);
 vec3 outdir=normalize(2.*dot(rd,enter)*enter-rd);
 vec3 behind=beyond(outdir,pos+enter*.286,.18+.39*stretch);
 vec3 reflected=beyond(dir,pos,1.);
 float inc=sat(-dot(rd,n));
 float fres=.021+.967*pow(1.-inc,4.61);
 float curv=ga((inc-.50)*9.);
 float sky=dot(dir,normalize(sun));
 float wick=ga((1.-sky)*84.);
 float glint=ga((1.-dot(dir,normalize(vec3(.414,.594,-.22))))*97.);
 vec3 gold=vec3(1.45,.79,.32);
 vec3 c=mix(behind*vec3(.913,.958,.985)*(.12+.78*inc),reflected,fres);
 c+=gold*(.016+curv*(.024+.096*S(-.612,.61,n.x))+.77*wick+1.8*glint);
 c+=vec3(.71,.83,1.)*.109*ga((dot(n,normalize(vec3(1.,.71,-.5)))+.69)*8.);
 float low=(1.-S(.29,.53,pos.y))*rest;
 c=mix(c,env.rgb,.31*low+.52*delay);
 frag=vec4(c,ray*cs);
}
