// A chipped rock-crystal grain over shallow water. Camera looks along positive Z.
vec3 env(vec3 d,float sunx){
 vec3 sun=normalize(vec3(sunx,.126,.87));
 float a=max(0.,dot(d,sun));float k=length(sun-d);
 vec3 north=vec3(.017,.075,.23),warm=vec3(1.4,.42,.08);
 vec3 sky=mix(vec3(.0035,.015,.051),north,.9*exp(-abs(d.y)*4.));
 sky+=warm*(.6*exp(-k*5.9)+.036*exp(-sq(d.y*7.)));
 sky+=vec3(2.4,1.15,.38)*(3.*ga(k*16.)+.026/(k*k*5.+.082));
 sky+=vec3(.13,.31,.57)*ga((d.y-.37)*12.)*S(-.65,.35,-d.x);
 sky+=vec3(.48,.87,1.35)*S(.77,1.,abs(d.x))*ga((d.y-.35)*15.);
 sky=mix(sky*.09,sky,S(-.055,.047,d.y));
 return sky;
}
vec3 ocean(vec3 d,float sunx){
 vec3 sky=env(d,sunx);
 vec2 u=vec2(d.x,d.y)*vec2(5.,13.);
 u.x+=t*.43;
 float lump=fb2(u+fb2(u*3.))-.43;
 float sea=1.-S(-.03,.052,d.y-.18*lump);
 vec3 surf=mix(vec3(.005,.016,.046),vec3(.008,.085,.18),S(.28,.68,lump+.45));
 surf+=vec3(.26,.48,.73)*S(.07,.46,lump);
 surf+=vec3(1.,.44,.14)*(.32+1.8*lump)*ga((d.x-sunx)*4.);
 return mix(sky,surf,sea);
}
vec3 glitter(vec2 u,float sunx,float height){
 vec3 sum=vec3(0.);
 for(int i=0;i<6;i++){
  float a=float(i);float s=6.+3.05*a;
  vec2 q=u*s+vec2(.82,-.57)*t*(.5+.25*a)+a*8.28;
  vec2 id=floor(q);vec4 seed=textureLod(field,(id+.5)/1024.,0.);
  vec2 p=fract(q)-.5-(seed.xy-.5)*.52;
  p.y+=.115*sin(13.*seed.x+2.1*t);
  float d=length(p);
  float rad=(.093+.15*seed.z)*(.87+.15*sin(2.4*t+seed.y*5.));
  float mask=1.-S(rad*.65,rad,d);
  mask*=.63+.32*S(rad*.34,rad*.8,d);
  vec3 col=mix(vec3(.2,.64,1.),vec3(1.,.55,.19),sat(.86*exp(-abs(u.x-sunx)*3.)+.24*seed.z));
  sum+=col*(seed.w*seed.w)*mask*(.7+2.*seed.x)*ga((u.y-.025)*5.8)*S(.26,.8,seed.y);
 }
 return sum;
}
vec3 wetRock(vec3 ro, vec3 rd,float ground,float sunx,out float dist){
 float dst=(-ground-ro.y)/min(-.0001,rd.y);
 vec3 p=ro+rd*dst;
 vec2 q=p.xz;
 vec2 uv2=R(.3*t)*(q*.94+vec2(.8*t,3.));
 float focus=1./(.12+abs(q.y)*2.);
 float l=clamp(log2(1.+abs(q.y)*1.9),0.,5.);
 float g1=fb2(uv2*1.76);
 vec4 grain=textureLod(field,uv2*.052,l+.89)-.5;
 vec2 n=(textureLod(field,uv2*.012,l+.4).xy-.5)*.32+(textureLod(field,uv2*.004,0.).xy-.5)*.43;
 n+=grain.xy*.196;
 vec3 normal=normalize(vec3(n.x,1,n.y));
 vec3 reflected=reflect(rd,normal);
 float wet=S(.29,.6,g1);
 vec3 surf=vec3(.012,.016,.027)*(.24+grain.r+.86*wet)+.19*env(reflected,sunx)*(.38+.4*wet)*(.68+n.y*.2);
 float shadow=exp(-dot(q,q)*2.3)*exp(-max(0.,ground-.74)*1.73);
 vec3 light=normalize(vec3(sunx,.16,.86));
 float a=length(light-reflected);
 surf+=vec3(1.,.74,.36)*3.6*exp(-a*13.)*(.18+.82*wet);
 surf+=vec3(.36,.81,1.18)*1.6*exp(-length(reflected-normalize(vec3(-.68,.27,.84)))*15.);
 float hit=t-3.5;float d=length(q);
 float rip=(S(0.,.17,hit)-S(.35,.96,hit))*ga((d-hit*4.)*13.);
 surf+=vec3(.02,.041,.063)*rip*(1.+grain.x)*g1;
 surf*=1.-.94*shadow;
 surf+=vec3(1.,.31,.04)*.126*ga(length(q+vec2(.24,0))*.91)*ga(ground-.74);
 dist=dst;
 return surf;
}
vec3 crystalNormal;
float edge,side;
void face(vec3 no,float lim,vec3 o,vec3 d,inout vec2 bounds){
 float denom=dot(no,d);
 float r=(lim-dot(no,o))/(denom+(denom>=0.?.000001:-.000001));
 if(denom<0.){
   if(r>bounds.x){
    edge=min(1.,abs((r-bounds.x)*denom));
    side=bounds.x;
    bounds.x=r;crystalNormal=no;
   }else if(r>side){side=r;edge=min(edge,abs((bounds.x-r)*denom));}
 }else bounds.y=min(bounds.y,r);
}
vec2 convex(vec3 o,vec3 d){
 vec2 b=vec2(-1e3,1e3);edge=1.;side=-1e3;
 face(vec3(0,0,-1),.663,o,d,b);
 face(vec3(0,0,1),.652,o,d,b);
 for(int i=0;i<9;i++){
  float a=float(i)*TAU/9.+.32;
  vec2 n=vec2(cos(a),sin(a));
  float w=hash(float(i)+.34);
  float l=.742+.374*w;
  face(normalize(vec3(n,.24*w-.1)),l,o,d,b);
  face(normalize(vec3(n,-.65-.085*sin(a*9.3))),l*.86+.038,o,d,b);
  face(normalize(vec3(n.y,-n.x,.88)),.79+.18*hash(a*39.),o,d,b);
 }
 face(normalize(vec3(.68,.44,-1.)),.774,o,d,b);
 face(normalize(vec3(-.14,-.89,-1.)),.852,o,d,b);
 face(normalize(vec3(-.64,.26,-1.)),.817,o,d,b);
 face(normalize(vec3(.33,.86,.41)),.723,o,d,b);
 return b;
}
vec3 backlight(vec3 r,float sx,vec3 point) {
 vec3 c=env(r,sx);
 float f=fb2(r.xz*8.4+point.xy*3.4);
 c+=vec3(.42,.68,.84)*(.09+.41*ga(r.y*5.))*S(.4,.7,f);
 c+=vec3(.18,.49,.69)*ga((r.y+.5)*6.9)*(.4+f);
 return c;
}
void main(){
 vec2 p=fixuv(uv);
 if(t<1.82){frag=texture(src,uv);return;}
 float reveal=ease(1.82,3.42);
 float bounce=clamp((t-3.5)/.94,0.,1.);
 float follow=ease(3.34,5.93);
 float diving=ease(5.32,8.09);
 float sunx=.5+.15*sin(t*2.)-1.12*follow+.28*diving;
 float g=.738+3.6*max(0.,3.5-t)*max(.48,4.41-t)+bounce*(1.-bounce)*4.2+.13*ga((t-4.59)*11.);
 float dist=.975+3.22*reveal+.53*follow-3.41*diving;
 float tilt=.16*reveal+.054*ease(3.38,3.5)-.083*follow+.29*diving;
 float bank=.109*sin((t-2.1)*3.35)*reveal+.18*sin(4.35*follow);
 vec2 move=vec2(-.065*sin(reveal*4.3)+.159*sin(5.71*follow),-.057-.09*ga((t-3.49)*6.)+.11*sin(bounce*PI)-.093*follow)*reveal*(1.-diving);
 move+=vec2(-.016,.108)*diving;
 vec2 sp=R(bank)*(p-move);
 vec3 ro=vec3(0.,0.,-dist);
 vec3 rd=normalize(vec3(sp,1.14));
 rd.yz=R(tilt)*rd.yz;ro.yz=R(tilt)*ro.yz;
 vec3 bg=ocean(rd,sunx);
 float rockDist;
 vec3 rock=wetRock(ro,rd,g,sunx,rockDist);
 float rockMask=(1.-S(4.,8.9,rockDist-dist))*S(.014,.16,-rd.y);
 vec3 c=mix(bg*.8,rock*.62,rockMask);
 c+=glitter(rd.xy,sunx,rd.y)*(1.-rockMask*.94)*.62;
 float yaw=.31*reveal-.35*sin(follow*5.1)+2.88*pow(bounce,.86)+1.31*follow;
 float pitch=.27*reveal+.065*sin(t*7.)+.45*follow-1.42*diving;
 float roll=-.25*reveal+.42*sin(4.27*follow)-.95*follow-.28*diving;
 mat3 Q=mat3(1.);
 for(int i=0;i<3;i++){Q[i].xz=R(yaw)*Q[i].xz;Q[i].yz=R(pitch-tilt)*Q[i].yz;Q[i].xy=R(roll)*Q[i].xy;}
 vec3 o=Q*ro;vec3 d=Q*rd;
 vec2 bounds=convex(o,d);
 if(bounds.x<bounds.y && bounds.x>0. && (bounds.x<rockDist || rockMask<.2)){
  vec3 pos=o+bounds.x*d;
  vec3 no=crystalNormal;
  float e=edge;
  vec3 refr=refract(d,no,.65);
  vec3 rel=pos+refr*.001;
  vec2 back=convex(rel+refr*3.,-refr);
  vec3 nb=crystalNormal;
  vec3 outPos=pos+refr*(3.-back.x);
  vec3 ray=reflect(refr,nb);
  vec3 w=transpose(Q)*no;
  float span=bounds.y-bounds.x;
  float fac=N(pos*43.)+.38*N(pos*125.);
  vec3 scuff=V(pos*27.)*.013+V(pos*86.)*.007;
  
  float fracture=fb(pos*4.6+vec3(.0,.0,fac*.13));
  float veins=exp(-abs(fracture-.439)*210.)+exp(-abs(fracture-.6)*480.);
  float chip=fb(pos*16.+vec3(.5,.22,.36));
  float frost=sat(1.3*S(.54,.78,chip)+.63*veins+.36*ga(e*43.));
  vec3 wn=normalize(w+scuff+frost*.16*V(pos*9.));
  vec3 ref=reflect(rd,wn);
  vec3 sunDir=normalize(vec3(sunx,.14,.8));
  float normalDot=abs(dot(no,d));
  float f=.07+.93*pow(1.-sat(normalDot),4.);
  float a=length(ref-sunDir);
  vec3 ar=transpose(Q)*ray;
  float internal=fb(outPos*3.24+V(pos*6.1)*.21);
  vec3 refracted=backlight(ar,sunx,pos)*.91;
  refracted+=.51*backlight(transpose(Q)*refr,sunx,pos);
  float inS=S(.31,.68,internal);
  refracted+=mix(vec3(.014,.061,.134),vec3(.29,.63,.89),inS)*(.09+.15*fac);
  refracted*=mix(vec3(.65,.82,.96),vec3(.99,.87,.64),sat(ref.x)*.6);
  vec3 surface=backlight(ref,sunx,pos);
  float coeff=(.24+.74*f);
  vec3 prismatic=vec3(1.)+vec3(.16,.04,-.22)*sin(dot(nb,ar)*6.9+.21*span);
  c=mix(refracted*prismatic,surface,coeff);
  float shadow= S(-.048,.32,ar.y+.15*(fracture-.5));
  c*=.13+.98*shadow;
  vec3 causticDir=normalize(ar.xyz-.25*transpose(Q)*nb+vec3(.05,.03,.12));
  float gl=pow(abs(dot(causticDir,normalize(vec3(.2,.7,.1)))),6.);
  c+=vec3(1.7,.75,.18)*gl*(.05+.9*inS);
  c*=.56+.44*fracture;
  c+=vec3(.42,.74,1.04)*frost*(.057+fac*fac*.15);
  c*=.58+.27*inS+.18*fac;
  c+=vec3(.96,.5,.11)*pow(max(0.,dot(ref,sunDir)),55.)*1.16;
  c+=vec3(1.,.82,.42)*.004/(.0007+a*a);
  float line=ga(e*343.)+.19*ga(e*80.);
  c+=line*mix(vec3(.06,.22,.55),vec3(2.5,1.63,.72),S(-.72,.93,dot(w,sunDir)+.7*fracture))*(.38+.79*fac);
  vec2 contact=pos.xy;
  vec2 U=mix(uv,fixp((contact+vec2(.082,.01))*1.06),ease(1.84,2.74));
  float fiery=1.-ease(3.32,4.3);
  float front=1.-S(.001,.01,length(no-vec3(0,0,-1)));
  float tint=ease(2.27,3.34);
  vec3 F=texture(src,abs(1.-abs(1.-(U+scuff.xy*.41*tint)))).rgb;
  c=mix(c,F*(1.+.28*tint)+c*tint*.28,front*fiery);
  c+=texture(src,fixp(.57*ar.xy)).rgb*(.61+.44*f)*fiery*(1.-front);
  c+=vec3(.82,.97,1.19)*(.23+frost)*ga((contact.x-.64*contact.y+(t-2.52)*2.42)*12.)*tint*fiery;
  float glint=ga((contact.x-.5*contact.y-1.+(t-5.)*.89)*12.)*ease(5.,5.7);
  c+=vec3(.78,.92,1.)*glint*(.24+.9*frost+1.38*line);
 }
 vec2 sun=normalize(vec3(sunx,.126,.87)).xy;
 c+=reveal*flare((rd.xy-sun)*1.7,vec3(1.,.78,.45),1.3);
 c+=flare(p-vec2(.49,.34),vec3(1.,.79,.45),1.5)*ga((t-2.23)*10.);
 frag=vec4(max(c,vec3(0)),1.);
}
