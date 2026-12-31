#version 410 core
in vec3 world,normal,rel;
in float distanceV;
flat in vec4 palette,basis;
out vec4 frag;
uniform sampler3D dust;
uniform sampler2D src;
uniform vec3 eye,hit;
uniform mat3 view;
uniform vec2 frame;
uniform float fl,t,focus,shore;
#define S smoothstep
#define sat(x) clamp(x,0.,1.)
float g(float a){return exp(-a*a);}
float N(vec3 x){return textureLod(dust,x/128.,0.).x;}
vec3 randv(vec3 x){return textureLod(dust,x/128.,0.).xyz-.5;}
float fb(vec3 x){return N(x)*.52+N(x*2.11+17.)*.26+N(x*4.18+9.)*.14+N(x*8.2)*.08;}
void main(){
 vec3 I=normalize(world-eye);
 vec3 n0=normalize(normal);
 bool hero=palette.w>.5;
 vec3 x=rel+palette.xyz*24.;
 float z=distanceV;
 vec3 warm=vec3(1.18,.652,.271);
 vec3 cool=vec3(.31,.519,.80);
 vec3 sun=normalize(vec3(.692,.44,.483));
 vec3 side=normalize(vec3(-.9,.23,-.42));
 float foot=clamp(.48+.47*(world.y-basis.y)/basis.w,.1,1.);
 float grain=fb(x*5.);
 float dusting=N(x*21.3);
 float inclusions=fb(x*14.+1.6*grain);
 float chips=N(x*93.);
 vec3 n=normalize(n0+randv(x*6.99)*.35+randv(x*17.)*.28+randv(x*61.)*.28);
 float rough=.22+.58*inclusions;
 vec3 albedo=mix(vec3(.17,.072,.029),vec3(.92,.68,.417),S(.06,.71,palette.x));
 albedo=mix(albedo,vec3(.37,.379,.41),S(.73,1.,palette.x));
 albedo*=.43+.88*palette.y;
 if(palette.z<.092)albedo*=vec3(.17,.175,.244);
 if(hero)albedo=vec3(.96,.51,.164);
 float lat=fb(x*1.98+grain);
 float fines=S(.53,.72,inclusions)*S(.38,.55,lat);
 albedo=mix(albedo,vec3(.99,.878,.727),.48*fines);
 albedo*=.57+.46*grain+.38*chips;
 float L=dot(sun,n);
 float nv=max(.0,dot(n0,-I));
 float key=max(0.,L);
 float angled=dot(sun,n0);
 float wrap=S(-.87,1.,angled);
 float trans=.34+.85*palette.y;
 float forward=pow(max(0.,dot(I,sun)),2.);
 float body=smoothstep(.13,.52,foot)*(.11+.19*foot);
 float ao=.22+.78*S(-.12,.99,foot);
 vec3 dif=albedo*(warm*(.41*key+.115*wrap)+cool*(.052+.092*max(0.,dot(n,side)))*(.56+.44*n.y));
 vec3 transport=albedo*albedo*warm*(.09+.59*forward)*trans*(.39+.62*wrap)*body;
 float sky=max(0.,reflect(I,n).y);
 vec3 top=mix(cool,vec3(1.,.89,.73),max(.0,dot(reflect(I,n),sun)));
 float fres=.045+.83*pow(1.-nv,3.);
 vec3 spec=top*fres*(.025+.25*sky*sky)+top*.14*pow(sky,15.);
 float hl=max(0.,dot(reflect(I,n),sun));
 spec+=vec3(1.22,.92,.61)*(.64*pow(hl,37.)+5.4*pow(hl,363.));
 vec3 c=(dif+transport+spec)*ao;
 float ds=length((world-hit).xz-vec2(-.31,-.21));
 float contact=(1.-S(.42,1.58,hit.y))*g(ds*.958);
 if(!hero) {
  c*=1.-.85*contact;
  c+=(mix(vec3(.091,.046,.013),vec3(.286,.209,.158),palette.x)*(.47+1.16*inclusions))*(.42+.5*lat)*ao*foot*(1.-contact*.71);
  c*=.97+.15*S(.22,.76,dusting);
  c*=1.-.61*g(length(world.xz-vec2(4.23,-6.52))*.42);
  c+=vec3(.77,.26,.046)*.165*ao*g(length(world-hit)*.92);
  float a=focus;
  float haze=S(6.,37.,distanceV-a);
  c=mix(c,mix(vec3(.012,.017,.026),vec3(.31,.141,.055),S(-.6,.9,I.x)),haze*.83);
 }else{
  // A weathered translucent grain with density variations through its body.
  vec3 ray=normalize(I-.37*n0);
  float thick=.0,cloud=.0,net=.0;
  vec3 p=x;
  for(int j=0;j<11;j++){
   p+=ray*.071;
   float a=fb(p*4.3);
   thick+=a;
   net+=exp(-abs(a-.39)*164.)*.17;
   cloud+=S(.58,.72,a)*.173;
  }
  float ext=fb(x*4.68+randv(x*8.)*.13);
  float frost=sat((inclusions-.39)*1.49+cloud+.39*net);
  float diffuse=1.14*(.46+.75*ext)*(.33+S(.12,.88,lat));
  float lump=(.057+.54*cloud+.28*net);
  vec3 fill=mix(vec3(1.15,.42,.053),vec3(1.18,.87,.53),frost);
  c+=fill*(.069+.16*frost+.59*wrap+.22*key)*diffuse*(.45+frost*.89)*ao;
  c+=vec3(1.29,.64,.16)*lump*(.35+wrap);
  c+=vec3(1.36,.96,.61)*pow(1.-nv,1.4)*(.048+.67*wrap)*S(.09,.8,foot);
  c*=.49+.40*grain+.26*chips;
  c*=.83+.26*S(.3,.64,inclusions);
  c*=.87+.1*S(4.6,6.7,thick);
  vec3 vp=view*(world-hit);
  float edge=1.-S(.35,.87,length(vp.xy*vec2(.93,1.05)));
  vec2 plot=vp.xy;
  float id=1.-S(2.19,3.64,t);
  if(id>0.){
    float d=max(.35,focus-.36);
    vec2 q=plot*fl/max(.05,z)+frame;
    float m=S(1.86,2.87,t);
    vec2 shift=vec2((grain-.48),inclusions-.45);
    q=mix(q,plot*1.03,m)+shift*m*.094;
    vec2 co=q*vec2(.5625,1.)+.5;
    vec3 fire=texture(src,clamp(co,vec2(.001),vec2(.999))).rgb;
    float inner=mix(1.,sat(.46+edge*.77-.89*frost)*(.14+.93*edge),S(1.94,2.68,t));
    c=mix(c,fire*(1.+m*.37)+c*(.59*m),id*inner);
  }
  float pin=exp(-dot(plot,plot)*18.)*(.52+.67*grain);
  c+=vec3(1.4,.59,.043)*pin*(.078+.57*S(3.52,5.05,t)+.36*S(6.2,7.67,t))*S(1.96,3.11,t);
  c+=vec3(.236,.079,.014)*g(length(plot)*2.1)*(.85+.65*inclusions)*S(2.25,3.6,t);
 }
 frag=vec4(c,z);
}
