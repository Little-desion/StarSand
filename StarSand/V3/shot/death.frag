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
 float r=.336-.048*pulse-.032*shrinking;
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
 float rads=fb(vec3(radial*(49.+l*6.9),8.*l-1.3*t));
 float flares=fb(vec3(radial*5.3,l*2.-.54*t));
 vec3 c=vec3(0.);
 float outer=max(0.,l-.998);
 float thickness=.031+.084*sq(flares)+.028*sq(rads);
 c+=vec3(1.,.222,.027)*exp(-outer*5.4)*(.052+.26*sq(rads)*flares);
 c+=vec3(1.,.22,.018)*(2.*pow(looping,2.)*S(.97,1.09,l))*(1.-S(1.09,1.128,l));
 c+=hot(.61*(.12+1.02*rads*rads)*exp(-outer/thickness))*S(.81,.998,l);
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
 surface+=vec3(1.74,.72,.24)*ga(fissure*29.)*shrinking*.12;
 c=mix(c,surface,1.-S(.977+.022*f,1.009+.016*f,l));
 c+=vec3(1.1,.316,.077)*.026*exp(-l*.84);
 c*=.71+.063*t+-.26*shrinking;
 c+=vec3(1.28,.76,.43)*(.092+.19*sq(rads))*shrinking*ga((l-.91)*5.3);
 float delay=fb(normal*3.41+vec3(.3,.49,.64));
 float first=S(2.67+.281*delay,2.972+.21*delay,t);
 c+=vec3(.57,.71,1.)*first*(.17+pow(1.28*delay,3.2))*(.18+v*1.4)*3.4*(1.-S(.985,1.11,l));
 c+=vec3(1.32,.35,.074)*S(.61,.88,delay)*exp(-max(0.,l-1.)*5.8)*.062;
 return c;
}
uniform sampler3D gasData;
uniform sampler2D infrared;
vec3 ejecta(vec2 p,float age,out float cover){
 float l=length(p);
 float quake=ease(2.94,3.46);
 float radius=.226+.316*pow(max(0.,age),.842);
 vec2 g=p/radius;
 float radial=length(g);
 vec3 outlight=vec3(0.);
 float tr=1.;
 if(radial<1.56){
    float jitter=.17+.66*h(gl_FragCoord.xy+fract(t*56.78)*317.);
    float depth=sqrt(max(0.,2.28-radial*radial));
    float stepz=depth*.021739;
    vec2 proj=R(-.054*age)*g;
    for(int i=0;i<92;i++){
      float z=(float(i)+jitter-46.)*stepz;
      vec3 x=vec3(proj,z);
      x.xz=R(.125*age)*x.xz;
      float r=length(x);
      vec3 dir=x/(r+.001);
      vec3 q=x+(.026+.023*age)*V(3.8*x-.103*age)+.008*V(27.*x+.12*age);
      q+=dir*.126*(1.-quake)*(r-.43);
      vec4 f=textureLod(gasData,.5+q/3.04,0.);
      if(f.r+f.g<.008) continue;
      float flame=N(71.*q-.7*age*dir);
      float silk=N(142.*q+flame);
      float hotgas=pow(2.25*f.r,1.76)*(.34+1.52*flame+.81*silk);
      float scatter=f.g*(.5+.83*flame);
      float opaque=(f.r*.86+f.a*1.73+scatter*.39)*stepz;
      vec3 amber=vec3(1.34,.226,.035)*(.53+.85*flame);
      vec3 blue=vec3(.052,.227,.858);
      vec3 col=mix(amber,blue,f.b*f.b*.96);
      vec3 lights=col*(hotgas*5.17+.14*scatter);
      lights+=vec3(.86,.61,.39)*hotgas*hotgas*.72;
      lights+=vec3(.8,.27,.048)*scatter*.89*pow(max(.0,1.-r),1.44);
      lights+=vec3(.38,.55,.74)*scatter*.23*S(.8,1.3,r);
      float clumps=.62*N(dir*5.41+q*1.17)+.38*N(dir*13.9+1.54*q);
      float bulk=.051+1.42*S(.296,.712,clumps);
      float radialValley=.181+.819*S(.22,.87,radial+.5*(clumps-.5));
      outlight+=tr*lights*stepz*bulk*radialValley;
      tr*=exp(-opaque*5.11);
    }
    // Optical line emission from the knots in the stretched shell. Only the
    // long-wavelength colour excess contributes to the simulated radiance.
    vec2 a=R(.34-age*.03)*g;
    float fold=fb(vec3(4.*a,age*.091));
    vec2 coord=vec2(.444,.537)+vec2(.333,.296)*(a+.057*V(vec3(a*5.2,.04*age)).xy);
    vec3 ref=textureLod(infrared,coord,clamp(log2(1.12*540./(res.y*radius)),0.,3.5)).rgb;
    float lines=max(.0,ref.r-ref.g*.88-ref.b*.17-.009);
    float edge=exp(-abs(radial-.927)*3.2)*S(.47,.83,radial)*(1.-S(1.19,1.47,radial));
    outlight+=edge*pow(lines,1.22)*(3.88+19.6*fold)*mix(vec3(1.6,.42,.10),vec3(.23,.75,1.27),S(.19,.74,-a.x));
 }
 float fade=exp(-age*1.91);
 float thick=ease(3.29,4.94);
 vec3 c=(.226+fade*1.40)*outlight;
 vec3 diffuse=mix(vec3(.44,.67,1.),vec3(1.07,.60,.308),thick);
 vec3 d=normalize(vec3(g,.03));
 float n=fb(vec3(d.xy*8.,radial*.64-age*.32));
 float stem=fb(vec3(d.xy*17.,radial*1.62-age*.67)+.28*n);
 float tail=clamp(1.26*n+.62*stem-.15,.0,1.);
 float dustlight=tr*(.19+.81*tail);
 float falloff=(.015*fade+.0017+.0027*ease(4.7,5.96))/(.000072+l*l);
 c+=diffuse*falloff*(.24+1.18*dustlight)*exp(-l*(2.54+age*.59));
 c+=diffuse*ga(radial*1.81)*fade*1.76*(.51+.35*tail);
 c+=vec3(.8,.54,.38)*ga(l*14.)*(.32+1.08*ease(4.23,5.87));
 c+=diffuse*(.076*exp(-89.*abs(p.y)-l*3.2)+.038*ga(l*6.));
 cover=tr;
 return c;
}
void main(){
 vec2 p=fixuv(uv)-focus;
 float age=t-3.;
 float l=length(p);
 vec2 space=p*1.004+vec2(.009*t,.003);
 vec3 gas=vec3(space*2.7,1.51);gas+=V(gas*1.66)*.53;
 float milky=fb(gas*1.36+V(gas*3.));
 vec3 bg=vec3(.00088,.00173,.0066)+skyStars(space*.77+vec2(.356,.296))*.248;
 bg+=mix(vec3(.036,.072,.203),vec3(.34,.101,.062),S(-.32,.53,p.x))*pow(max(0.,(milky-.19)*1.62),4.)*ga((p.y-p.x*.59+.14)*3.6);
 vec3 c=bg;
 float tr;
 if(t<3.069)c+=star(p,age)*(1.-ease(2.963,3.069));
 if(t>2.976){
   vec3 flarelight=ejecta(p,max(.0002,age),tr);
   c+=(flarelight+bg*(tr-1.))*ease(2.976,3.032);
 }
 float flash=ga((t-3.077)*8.26);
 c+=vec3(3.51,3.72,4.)*flash*exp(-l*4.82);
 c+=vec3(.51,.63,1.)*ga((t-3.02)*5.9)*.091*exp(-abs(p.y)*51.-l*3.);
 frag=vec4(max(c,vec3(.0)),1.);
}
