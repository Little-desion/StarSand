// Solar surface projection, granulation, prominences and expanding remnant.
uniform vec2 focus;
uniform sampler2D corona;
float heatmap(sampler2D im,vec2 p) {
 vec2 u=vec2(.5)+p*.4042;
 if(abs(p.x)>1.21 || abs(p.y)>1.128)return 0.;
 return textureLod(im,u,.1).r;
}
vec3 star(vec2 p,float age){
 float dt=t-3.;
 float shrinking=ease(2.32,3.025);
 float pulse=ease(.1,2.32);
 float r=.336-.048*pulse-.185*shrinking;
 float theta=atan(p.y,p.x);
 vec2 radial=vec2(cos(theta),sin(theta));
 float l=length(p)/r;
 vec2 q=p/r;
 float z=sqrt(max(0.,1.-dot(q,q)));
 vec3 normal=vec3(q,z);
 float a=.092*t+.086*shrinking;
 vec3 u=normal;u.xz=R(a)*u.xz;
 float f=fb(vec3(q*10.,t*.48));
 vec2 col=R(.23-.023*t)*u.xy;
 vec2 wiggle=.014*V(vec3(col*6.,t*.51)).xy+.006*V(24.*normal+t*.43).xy;
 vec2 g=col+wiggle;
 float map=heatmap(src,g);
 float electric=heatmap(corona,R(-.26)*g);
 float looping=heatmap(corona,(q+wiggle*.35)*.995);
 float turbul=fb(normal*18.+vec3(.18*t,0,0));
 float rads=fb(vec3(radial*(49.+l*.14),3.*l-1.3*t));
 float flares=fb(vec3(radial*5.3,l*2.-.54*t));
 vec3 c=vec3(0.);
 float outer=max(0.,l-.998);
 float thickness=.032+.097*sq(flares)+.076*sq(rads);
 c+=vec3(1.,.222,.027)*exp(-outer*5.4)*(.068+.41*sq(rads)*flares);
 c+=vec3(1.,.22,.018)*(2.*pow(looping,2.)*S(.97,1.09,l))*(1.-S(1.09,1.128,l));
 c+=hot(.87*(.12+1.02*rads*rads)*exp(-outer/thickness))*S(.81,.998,l);
 c+=vec3(1.6,.41,.084)*.28*ga(outer*57.);
 // plasma loops inflated above the surface
 for(int j=0;j<4;j++){
  float phase=float(j);
  vec2 vec=R(phase*2.15-.53-t*.041)*q;
  vec2 d=(vec-vec2(1.,.0))*vec2(1.,1.13);
  float arc=length(d*vec2(1.42,.88));
  float wobble=fb(vec3(d*11.,t*.178+phase*12.));
  float w=.064+.065*sin(phase*5.41+t*1.87)+.164*(wobble-.28);
  float f=ga((arc-w)*79.)+.54*ga((arc-.89*w)*82.);
  c+=vec3(1.,.235,.029)*f*1.92*S(.76,1.052,vec.x)*S(.44,.69,wobble);
 }
 float v=.6*map+.43*electric+.24*(f-.49)+.092*(turbul-.51);
 float power=.019+pow(max(0.,v),3.61)*2.44;
 vec3 surface=hot(power)*(.35+.68*pow(z,.44));
 surface+=vec3(.103,.018,.003)*(.35+.92*z);
 surface+=vec3(1.,.42,.068)*ga((l-.991)*109.)*(.41+1.24*f);
 surface+=vec3(1.82,.81,.41)*pow(max(0.,electric),6.)*2.46;
 float fissure=abs(fb(normal*5.+.18*fb(normal*16.+t*.14))-.466);
 surface+=vec3(1.74,.72,.24)*ga(fissure*32.)*shrinking*2.1;
 c=mix(c,surface,1.-S(.977+.022*f,1.009+.016*f,l));
 c+=vec3(1.1,.316,.077)*.026*exp(-l*.84);
 c*=.71+.063*t+2.*shrinking;
 c+=vec3(1.28,.76,.43)*(.092+.19*sq(rads))*shrinking*ga((l-.91)*5.3);
 c+=vec3(.23,.48,1.)*.086*ga((l-1.28)*67.)*shrinking;
 return c;
}
vec3 ejecta(vec2 p,float age,out float cover){
 float l=length(p);
 float a=atan(p.y,p.x);
 vec2 polar=vec2(cos(a),sin(a));
 float radius=.082+.464*pow(max(.001,age),.74);
 float q=l/radius;
 float crown=fb(vec3(polar*48.,.58*q-age));
 float radial=fb(vec3(polar*8.,q*.53-age*.37));
 float broad=fb(vec3(polar*4.32,q*.94-age*.45));
 float v=fb(vec3(p*6.1/radius,age*.34));
 vec3 smoke=vec3(0.);
 float tr=1.;
 float jitter=h(gl_FragCoord.xy+fract(81.12*t)*76.);
 for(int i=0;i<52;i++){
    float z=(float(i)-26.+jitter)*.052;
    vec3 point=vec3(p/radius,z);
    float d=length(point);
    vec3 u=point/(d+.0001);
    vec3 shell=u*2.91+point*1.72;
    vec3 warp=V(shell*1.21+age*.21);
    float band=fb(u*3.74+.9*warp);
    float edge=.61+.62*band;
    float zone=abs(d-edge);
    if(zone>.56)continue;
    vec3 pos=shell+warp*.9+.53*V(shell*3.4)-u*.31*age;
    float t1=fb(pos*1.51);
    float t2=fb(pos*3.99+1.8*t1);
    float thread=ga((t2-.491)*45.);
    float lane=(.49+1.67*sq(t1))*(.26+1.84*sq(t2));
    float amp=exp(-11.*zone)*lane;
    float power=(.39+thread*1.7)*amp*(.047+1.94*S(.25,.7,band));
    vec3 amber=hot(power*2.9);
    vec3 indigo=vec3(.194,.501,1.63)*power;
    vec3 col=mix(indigo,amber,S(.31,.56,u.y*.13+u.x*.27+band+.06*t2));
    smoke+=tr*col*.26;
    tr*=exp(-amp*.39);
 }
 float halo=.69+.94*sq(broad);
 float beam=pow(crown,7.)*12.8+pow(radial,4.)*.65;
 vec3 c=smoke;
 float feather=exp(-abs(q-.71-.35*broad)*6.);
 float spike=(.019+beam)*exp(-q*1.87)*(.42+1.63*radial);
 c+=vec3(1.4,.383,.076)*spike*(1.1+5.6*exp(-age*3.));
 c+=vec3(.24,.56,.95)*.058*feather*halo;
 float shock=l/(.11+.82*pow(max(age,.001),.837));
 float d=(shock-1.+.012*(v-.5));
 c+=vec3(.32,.68,1.74)*(.79*ga(d*152.)+.29*ga(d*36.)+.073*ga(d*12.))*halo*exp(-age*.85);
 float arc=q-1.-.03*radial;
 c+=vec3(1.26,.58,.22)*(ga(arc*107.)*.57+ga(arc*32.)*.22)*(.26+radial)*exp(-age*.73);
 c*=.164+.33*exp(-age*.69);
 float det=exp(-age*1.58);
 c+=vec3(1.1,.53,.185)*(.0029+.013*det+beam*.0085)*exp(-l*5.)/(.000067+l*l);
 c+=vec3(1.,.768,.55)*exp(-l*(63.-38.*det))*4.;
 c+=flare(p,vec3(2.76,1.97,1.21),1.52+2.06*det);
 c+=vec3(2.31,1.79,.97)*exp(-abs(p.y)*(188.+2.*age))*exp(-l*3.2)*det;
 cover=tr;
 return c;
}
void main(){
 vec2 p=fixuv(uv)-focus;
 float age=t-3.;
 float l=length(p);
 vec2 space=p*1.004+vec2(.025*t,.003);
 vec3 gas=vec3(space*2.7,1.51);gas+=V(gas*1.66)*.53;
 float milky=fb(gas*1.36+V(gas*3.));
 vec3 bg=vec3(.00088,.00173,.0066)+skyStars(space*.77+vec2(.356,.296))*.38;
 bg+=mix(vec3(.036,.072,.203),vec3(.34,.101,.062),S(-.32,.53,p.x))*pow(max(0.,(milky-.19)*1.62),4.)*ga((p.y-p.x*.59+.14)*3.6);
 vec3 c=bg;
 float tr;
 if(t<3.035)c+=star(p,age)*(1.-ease(2.976,3.035));
 if(t>2.976){
   vec3 flarelight=ejecta(p,max(.0002,age),tr);
   c+=(flarelight+bg*(tr-1.))*ease(2.976,3.032);
 }
 float flash=ga((t-3.053)*11.74);
 c+=vec3(3.8,3.37,2.71)*flash*exp(-l*3.6);
 c+=vec3(.52,.69,1.)*ga((t-2.976)*12.)*.36/(.08+abs(p.y*22.))*exp(-l*3.);
 frag=vec4(max(c,vec3(.0)),1.);
}
