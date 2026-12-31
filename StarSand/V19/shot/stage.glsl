uniform sampler2D occ;
uniform vec3 shift;
float visibility(vec3 p){
 vec3 q=p-shift;
 vec3 uv0=vec3((q.x-.631*q.y)/30.,(q.z-.436*q.y)/30.,-q.y/16.)*.5+.5;
 if(any(lessThan(uv0.xy,vec2(.001)))||any(greaterThan(uv0.xy,vec2(.999))))return .836;
 float shadow=.0;
 for(int i=0;i<5;i++){
    float a=2.4*float(i);
    float b=textureLod(occ,uv0.xy+.00046*vec2(cos(a),sin(a)),0.).r;
    shadow+=S(-.000749,.000069,b+.000515-uv0.z);
 }
 return mix(.22+.78*shadow*.2,.836,S(.37,.491,max(abs(uv0.x-.5),abs(uv0.y-.5))));
}
const vec3 SMOKE=vec3(.003,.01,.024);
const vec3 OCEAN=vec3(.161,.659,1.281);
const vec3 SUN=vec3(1.681,.617,.109);
vec3 haze(vec3 c,vec3 p,vec3 rd,float z){
 float q=sat(.938*rd.z+.358*rd.y+.057*rd.x);
 vec3 fog=mix(vec3(.011,.024,.059),SMOKE,S(31.,51.,eye.z));
 fog=mix(fog,vec3(.011,.045,.074),ease(107.,110.));
 float beam=.593+.198*sin(rd.x*11.+rd.y*3.+.07*eye.x)+.183*sin(rd.x*32.-.5*rd.y-.131*eye.x);
 fog+=vec3(.291,.281,.266)*pow(q,19.)*beam*(1.-ease(100.,104.));
 fog+=vec3(.019,.098,.177)*pow(q,29.)*ease(101.,103.);
 float fall=1.-exp(-pow(.0291*max(.0,z-1.),1.46));
 fall*=1.-.932*ease(106.,110.);
 return mix(c,fog,fall);
}
float clock0(){
 return 6.72*(t-102.)+41.272+3.45*ease(103.,104.64)+6.9*ease(104.9,107.21);
}
float signal(float dz){
 float x0=t-96.22;
 return mix(5.86*x0+6.8,clock0(),ease(97.13,102.1))-dz;
}
float blaze(float dz){
 float dist=signal(dz);
 return (ga(dist*.937)+.371*ga((dist-2.1)*.43)+.119*ga((dist-6.)*.33))*ease(95.21,96.56);
}
float activity(vec3 p){
 float ring=length((p.xz-vec2(0.,56.3))*vec2(.934,.662));
 float wave=ring-11.8*(t-105.67);
 return S(104.,105.8,t)*(.06+.94*(1.-S(-5.,1.7,wave)))+ga(wave*.316)*.77;
}

