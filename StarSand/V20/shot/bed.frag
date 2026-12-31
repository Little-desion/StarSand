#version 410 core
in vec3 normal,world,local;
in vec3 roche; flat in vec2 iceShape; uniform float thaw;
uniform float closeup;
uniform vec2 port;
uniform sampler2D inside;
flat in vec4 mat;
in vec2 st;
in float depth;
flat in vec2 kinetic;
in vec3 sm;
uniform bool solar,shell; uniform bool identify; uniform float trace;
uniform sampler3D dust;
uniform sampler2D shadow;
uniform vec3 eye;
uniform float t,focus,travel,timeOfFlight;
out vec4 frag;
float N(vec3 u){return textureLod(dust,u/128.,0.).r;}
vec3 V(vec3 u){return textureLod(dust,u/128.,0.).xyz-.5;}
float fb(vec3 u){return .48*N(u)+.29*N(2.21*u+8.)+.163*N(4.2*u)+.067*N(8.91*u);}
#define S smoothstep
#define sat(x) clamp(x,0.,1.)
#define ga(x) exp(-((x)*(x)))
float direct(vec3 p){
 if(max(abs(p.x),abs(p.y))>1.)return .68;
 float a=0.;
 for(int k=0;k<9;k++){
    float c=float(k)*2.399963;
    vec2 q=p.xy*.5+.5+.00077*vec2(cos(c),sin(c))*sqrt(float(k)/9.);
    a+=S(-.000092,.00018,textureLod(shadow,q,0.).r-.5*p.z-.5+.000077);
 }
 return mix(a/9.,.68,S(.82,1.,max(abs(p.x),abs(p.y))));
}
//EMBER
void main(){
 if(identify){frag=vec4(trace,trace,trace,1.);return;}
 if(solar){frag=vec4(1.);return;}
 vec3 L=normalize(vec3(.398,.376,1.));
 vec3 I=normalize(world-eye);
 vec3 n0=normalize(normal);
 vec3 c;
 float vis=direct(sm);
 vec3 sky=vec3(.093,.131,.196);
 vec3 warm=vec3(1.88,.972,.385);
 if(shell){
   float u=st.x,v=st.y;
   vec3 g=vec3(u*78.,v*41.,1.);
   vec3 k=V(g);
   vec3 n=normalize(n0+.079*k+.082*V(g*4.)+.048*V(g*10.));
   if(dot(n,I)>0.)n=-n;
   float m=fb(g*.13);
   float wav=u+.004*sin(v*18.)+.0037*sin(v*35.)+.0011*sin(106.*v)+.0015*k.x;
   float grey=fb(vec3(wav*75.,v*5.,81.))+.097*k.y;
   float line=.77+.13*sin(911.*wav+.9*k.y)+.11*sin(291.*wav+.2*v);
   float freckles=S(.58,.8,fb(g*2.)+.16*k.z);
   float pigment=fb(vec3(wav*17.,v*4.4+1.4*sin(21.*wav)+.041*k.x,34.));
   pigment+=.19*sin(v*13.+.73*sin(21.*u))-.124*S(.81,.94,u);
   float rib=.5+.5*cos((v-.424)*35.+.23*sin(9.*v)+.22*sin(24.*u+v*4.));
   vec3 dye=mix(vec3(.965,.769,.542),vec3(.31,.061,.017),S(.346,.666,pigment));
   dye=mix(dye,vec3(.848,.77,.642),S(.81,.991,u)*(.61+.39*grey));
   dye*=line*(.41+.73*grey+.51*m)*(.62+.38*rib)*(1.-.62*freckles);
   float diff=max(.0,dot(n,L));
   float spec=max(.0,dot(reflect(I,n),L));
   float rim=pow(1.-sat(dot(n,-I)),3.);
   float ao=.51+.49*S(-.21,1.72,world.y);
   c=dye*(sky*(1.+n.y*.41)+warm*(.11+diff*vis))*(.79+.17*k.y+.18*rib)*ao;
   c+=warm*(.09+.45*vis)*(.12*pow(spec,22.)+1.4*pow(spec,225.)+13.*pow(spec,1056.));
   c+=vec3(1.5,.71,.32)*(.13+.69*rim)*S(.886,1.,u)*(.48+.52*rib)*(.52+.62*grey);
   c+=sky*.56*rim*ao;
   c+=vec3(.16,.083,.036)*ga((v-.42)*7.)*S(.84,.98,u);
   c*=1.-.52*S(.67,.796,fb(g*.57)+.14*k.y);
 }else{
   vec3 k=local+mat.xyz*91.;
   vec3 pit=V(k*16.);
   vec3 rough=V(k*4.5);
   float s=mat.w;
   float basalt=1.-S(.075,.12,s);
   float rust=S(.14,.2,s)*(1.-S(.215,.29,s));
   float grey=S(.23,.28,s)*(1.-S(.376,.48,s));
   float amber=S(.48,.52,s)*(1.-S(.57,.62,s));
   float chalk=S(.78,.95,s);
   float tr=sat(1.-.74*chalk-.96*basalt-.5*rust-.26*grey-.51*mat.z);
   float tint=fb(k*2.35);
   float grain=fb(k*6.31+.27*pit);
   vec3 facet=normalize(cross(dFdx(world),dFdy(world)));
   facet*=sign(dot(facet,n0));
   vec3 n=normalize(mix(n0,facet,.123+.12*tr)+(.112-.068*tr)*(pit+rough*.75+.36*V(k*56.)));
   float cosi=sat(dot(n,-I));
   float diffuse=sat(dot(n,L));
   float spec=sat(dot(reflect(I,n),L));
   float fres=pow(1.-cosi,4.);
   vec3 refr=refract(I,n,.654);
   vec3 j=k+.43*refr+rough*.161;
   float mixin=fb(3.7*j);
   float crack=abs(N(3.72*j+.09*pit)-.48);
   float grainDetail=S(31.,48.,53.-focus);
   float fault=S(.27,.78,mixin+.24*mat.z-.19*mat.x);
   float veining=ga(crack*56.)*mix(1.,.016+.63*fault*fault,grainDetail);
   vec3 albedo=mix(vec3(.95,.806,.618),vec3(.83,.31,.063),rust);
   albedo=mix(albedo,vec3(.995,.527,.122),amber);
   albedo=mix(albedo,vec3(.314,.325,.348)*(.53+.71*mat.y),grey);
   albedo=mix(albedo,vec3(.052,.035,.026)*(.24+1.28*mat.z),basalt);
   float oc=clamp(.662+.34*n0.y+.09*local.y,.21,1.);
   vec3 refl=reflect(I,n);
   vec3 env=sky*(.71+.62*n.y)+vec3(.221,.121,.056)*(.55-.4*n.y);
   vec3 lit=albedo*(env*oc+warm*(.025+.855*diffuse)*(.067+vis));
   lit*=.61+.88*tint;
   // Weathering, fracture veils and a refracted, mottled interior under the thin film.
   float scatter=ga((mixin-.45)*17.)*.24+veining*.45+.31+1.17*grain;
   float path=(.25+1.51*sqrt(cosi))*(.58+1.16*mixin);
   vec3 trans=exp(-path*(vec3(.35,.55,.85)+vec3(.1,.31,1.3)*amber));
   vec3 body=trans*warm*(.069+.97*vis)*(.42+.56*dot(refr,L))*scatter*albedo;
   body+=albedo*env*(.23+1.44*tint)*oc+sky*.26*veining;
   c=mix(lit,body,tr);
   c*=.64+.46*grain+.37*mixin+.048*pit.y;
   c*=1.-.54*S(.72,.84,grain);
   c*=.64+.52*mat.y;
   float wet=.52+.48*tr;
   float micro=N(k*37.5+pit);
   float flake=fb(k*10.+wet*rough);
   c*=mix(1.,(.74+.32*flake+.192*micro)*(.75+.51*S(.18,.84,grain))*(1.-.27*S(.72,.856,flake)),grainDetail);
   c+=sky*(.068+fres*1.39)*(.3+.68*S(-.06,.51,refl.y))*oc;
   c+=vec3(1.28,.68,.246)*(.21+.79*vis)*(.14*pow(spec,11.)+.59*pow(spec,66.)+6.*pow(spec,426.))*wet;
   c+=vec3(.35,.145,.029)*tr*vis*pow(1.-cosi,1.97);
   c+=vec3(.49,.41,.27)*tr*oc*(.8*veining+(.44-.34*grainDetail)*ga(26.*(mixin-.51)));
   c+=vec3(.114,.081,.059)*albedo*oc*tr;
   // Thin film that drains and darkens the pocket beneath the shell.
   float drop=0.;
   vec2 delta=world.xz-vec2(-.49,.47);
   float wetspot=1.-S(.35,1.31,length(delta)/(.7+1.62*drop)+.21*grain);
   float shadowpath=length(delta+vec2(.12,.36)*(1.-drop));
   float pen=ga(shadowpath*1.74)*S(14.,15.96,t)*(1.-S(16.126,16.46,t));
   c*=1.-.46*wetspot*drop-.27*pen;
   c+=vec3(1.13,.62,.19)*ga((shadowpath-.411)*8.)*S(14.9,15.86,t)*(1.-S(16.113,16.288,t))*vis*(.19+.58*tr);
   float damp=wetspot*drop;
   vec3 wetN=normalize(mix(n0,n,.66)+.11*rough);
   vec3 wetD=reflect(I,wetN);
   float gleam=sat(dot(wetD,L));
   c+=damp*vec3(.68,.329,.093)*(.11*pow(gleam,8.)+1.01*pow(gleam,109.)+18.*pow(gleam,1200.));
   c+=damp*vec3(.51,.68,.81)*(.062+.291*fres)*S(-.13,.48,wetD.y)*oc;
   c+=wetspot*vec3(.61,.33,.14)*ga((t-16.19)*4.3)*(.4+.6*tint)*vis;
 }
 if(kinetic.y>.00001){
    float ember=kinetic.x;
    float flip=sat(dot(n0,-I));
    float rim=pow(1.-flip,1.68);
    float f=N(local*3.+mat.xyz*37.);
    float speck=fb(local*6.+mat.xyz*6.);
    float facing=sat(dot(n0,normalize(vec3(-.5,.22,1.))));
    float intensity=ember*(.119+.314*f+1.27*rim+.69*facing+.136*speck);
    vec3 lit=vec3(1.64,.467,.072)*intensity+vec3(.39,.664,1.03)*intensity*intensity*.27;
    c=c*(.72+.28*exp(-ember))+lit;
    c+=vec3(1.2,.561,.105)*(.06+.816*rim)*S(0.,3.,kinetic.y)*(.12+.63*mat.z)*(.56+.83*speck);
 }
 if(depth<2.2){
    vec3 u=local*4.3+mat.xyz*54.;
    float w=1.-S(.27,2.2,depth);
    float r=fb(u+V(u*.74)*.72);
    vec3 j=u*vec3(2.,3.,2.)+vec3(r)*.7;
    float streak=fb(j*4.+V(j*3.));
    float dotty=fb(j*16.+.22*V(j*14.));
    float grain=fb(j*60.);
    float edge=abs(fb(u*1.4+.51*V(u*.68))-.532);
    float vein=.91*ga(edge*161.)+.3*ga(edge*47.);
    float pits=S(.60,.76,dotty+.22*(streak-.47));
    float glints=pow(max(.0,dotty+.188*grain),7.)*(.12+.88*streak);
    vec3 crystal=c*max(.22,(r*1.54+.13)*(streak*1.85+.17)*(.37+1.3*dotty)*(.42+1.13*grain))*(1.-pits*.77);
    vec3 body=vec3(.31,.218,.152)*exp(-edge*9.)*max(0.,streak*2.-.56);
    body+=vec3(.83,.86,1.24)*vein*(.06+.94*glints);
    body+=vec3(2.6,1.64,.716)*glints*(.22+2.*pits);
    c=mix(c,crystal+body*w,w);
 }


 if(travel>.01){
    float ti=travel;
    float flash=(1.-S(16.32,18.64,ti));
    float drop=S(51.,55.,ti);
    float cold=S(54.,58.,ti)*(1.-S(62.1,64.12,ti));
    float night=S(20.4,21.47,ti)*(1.-S(28.5,29.6,ti));
    float dawn=S(31.,34.,ti)*(1.-S(39.78,41.12,ti));
    float rim=pow(1.-sat(dot(n0,-I)),2.23);
    vec3 light=normalize(vec3(-.43-.51*sin(ti),.31+.36*cos(ti),.86));
    float match=pow(sat(dot(n0,light)),1.52);
    float fire=S(24.,29.,ti)*(1.-S(30.91,33.56,ti))+S(63.31,70.8,ti);
    vec3 a=(local+mat.xyz*54.1)*5.4;
    float r=fb(a+.46*V(a*3.2));
    float mineral=fb(a*vec3(6.3,10.,5.8)+1.42*V(a*4.18));
    float lit=sat(dot(n0,normalize(vec3(.18,-1.,.4))));
    float bottom=pow(sat(.5-.52*local.y),2.67);
    float tiny=fb(a*16.5);
    float line=ga(76.*(r-.56));
    float shine=pow(sat(dot(normalize(n0+.23*V(a*14.)),normalize(light-I))),76.);
    vec3 salt=(.62+1.09*tiny)*(.49+.99*mineral)*(.32+r)*c;
    salt+=vec3(.51,.456,.38)*line*(.28+.72*mineral)*(.13+.24*tiny);
    c=mix(c,salt,.93);
    c*=1.-.71*night-.73*cold-.35*fire-.14*dawn;
    c*=1.-.18*S(49.98,52.3,ti);
    vec3 ray=mix(vec3(1.72,.786,.206),vec3(.65,.77,1.24),dawn+cold);
    c+=ray*(.11+.42*mineral+.37*tiny)*(rim*(.068+.58*match)+1.21*match+.92*shine);
    c+=vec3(1.23,.74,.24)*flash*(.74+.84*r+.44*tiny);
    c+=vec3(.43,.627,1.)*(cold+.71*night)*(.057*sat(n0.y)+.26*sat(-n0.x))*rim;
    vec3 emb=vec3(2.14,.529,.06);
    c+=fire*(.11+mineral)*emb*(.024+.52*bottom+.31*lit+.23*rim);
    c*=1.-.57*S(65.,68.3,ti)*(1.-lit);
    float inner=.64*S(69.67,71.57,ti)+S(26.58,29.91,ti)*(1.-S(30.45,32.2,ti));
    c=mix(c,vec3(.77,.88,1.21)*dot(c,vec3(.39,.53,.08)),.74*dawn);
    c+=emb*inner*(line*.62+1.7*(1.-S(.41,.73,r+.11*n0.y))+.26*rim);
    float inc=S(15.1,15.92,ti)*(1.-S(17.53,18.51,ti));
    c+=inc*(.21+.71*mineral)*(.38+1.27*tiny)*vec3(4.6,2.66,1.59)*rim*sat(dot(n0,vec3(.78,.64,.0)));
    c*=1.+inc*(.64*mineral+.63*tiny-.641);
 }


 c*=.68+.32*smoothstep(-.84,.6,n0.y)+.11*vis;c=mix(c,vec3(.59,.376,.197),.42*smoothstep(1.2,5.,depth/focus));
 if(timeOfFlight>.0 && timeOfFlight<6.24){
    float heating=1.-S(4.18,5.92,timeOfFlight+.18*mat.z-.31*mat.y);
    float edge=pow(1.-sat(dot(n0,-I)),1.87);
    float lum=(.095+1.24*edge+.81*sat(dot(n0,L))+.38*N(local*5.3+mat.xyz*16.))*(.086+.56*mat.x+2.8*pow(mat.w,10.));
    float cold=S(.49,.91,mat.z)*(1.-S(4.65,5.5,timeOfFlight));
    vec3 colour=mix(vec3(1.39,.462,.103),vec3(.29,.56,1.15),cold);
    lum*=heating;
    c*=.94+.06*S(5.2,6.24,timeOfFlight)-.68*heating;
    c+=colour*lum+vec3(.84,.77,.58)*lum*lum*.35;
 }
 if(closeup>.01)c=surface(c,roche,n0,I);
 if(iceShape.x>.0001){
    // Soft, broken clumps in skylight, no emissive or additive highlights.
    vec3 ns=normalize(n0+.278*V(local*7.+mat.xyz*11.)+.11*V(local*28.+mat.xyz*7.));
    ns=dot(ns,I)>0.?-ns:ns;
    float flakes=fb(local*4.52+mat.xyz*73.);
    float top=sat(.46+.52*ns.y+.18*(flakes-.5));
    float through=sat(dot(ns,L)*.6+.27);
    float lee=.27+.63*S(.025,.97,mat.y+.26*mat.z-.12+.23*(flakes-.5));
    float sugar=S(39.05,41.26,thaw+.27*(mat.x-.64));
    vec3 diffuse=mix(vec3(.207,.233,.263),vec3(.632,.66,.69),top);
    vec3 skylit=diffuse*(.61+.51*lee)*(.71+.47*flakes);
    vec3 sidelit=vec3(.59,.461,.318)*(.22+.66*sugar)*through*lee;
    vec3 matte=mix(skylit+sidelit,skylit*vec3(1.14,.896,.714)+sidelit,sugar);
    vec3 haze=mix(vec3(.32,.344,.385),vec3(.56,.426,.285),sugar);
    matte=mix(matte,haze,.38*S(.84,2.9,depth/max(focus,.1)));
    float frost=.20*S(.09,.98,iceShape.x);
    c=mix(c,matte,max(frost,iceShape.y*.90));
 }
 frag=vec4(c,depth);
}







