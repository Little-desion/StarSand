uniform sampler2D corona,infrared;
uniform sampler3D gasData;
float starDistance(float tm){ return 5.67-.562*tm-.079*tm*tm+.45*(1.-smoothstep(-1.89,2.76,tm)); }
vec2 axisAt(float tm){return mix(vec2(-.059,-.022),vec2(.108,.04),smoothstep(1.51,5.97,tm));}
// Prominences climb to different heights along a bundle of field lines.
float arch(vec2 q, float ang, float radius,float seed) {
 vec2 a=R(ang)*q-vec2(.957,0.);
 a.y-=.19*a.x;
 a.x*=.97-.30*ease(.0,2.);
 vec2 v=a/radius;
 float d=length(v);
 if(d>1.68 || v.x<-.2) return 0.;
 vec3 st=vec3(v*3.6,seed+1.43*t);
 float noise=fb(st);
 float p=atan(v.y,v.x);
 float hgt=d+.435*(noise-.48)+.079*(fb(st*3.8)-.5);
 float th=hgt+sin(p*3.+seed+t*1.85)*.063;
 float winding=fb(vec3(p*1.36+1.28*t,th*21.,seed));
 float strands=.46*ga((th-.92)*97.)+.175*ga((th-.705)*52.)+.28*ga((th-.836)*64.);
 return S(-.06,.33,v.x)*(strands+1.5*ga((th-.84)*5.)*S(.38,.74,winding))*(.38+1.21*noise)*(.21+S(.28,.69,winding));
}
vec3 giant(vec2 p,float r){
 vec2 q=p/r;
 float l=length(q);
 vec2 xy=q/(l+.00001);
 float outer=max(0.,l-1.);
 float z=sqrt(max(.0,1.-l*l));
 // Sample a spherical photosphere from a finite distance. The spin is independent of the eye.
 float d0=starDistance(t);
 vec3 rd=normalize(vec3(p,1.365));
 float u=d0*rd.z-sqrt(max(0.,1.-d0*d0*dot(rd.xy,rd.xy)));
 vec3 pos=mix(vec3(rd.xy*u,d0-rd.z*u),vec3(q,z),S(.967,1.024,l));
 pos.xz=R(.072*t-.136)*pos.xz;
 pos.yz=R(.125-.04*t)*pos.yz;
 vec2 g=R(-.61-.044*t)*pos.xy;
 vec3 f=vec3(g*6.1,.51*t);
 vec2 flow=V(f).xy*.029+V(f*4.1+t*.34).xz*.008+V(f*15.).xy*.002;
 float map=textureLod(src,.5+.400*(g+flow),.0).r;
 float storm=textureLod(corona,.5+.395*(R(.62)*g+flow),.0).r;
 float fine=fb(vec3(pos*59.+flow.x*4.6+vec3(.16,1.13,.73)*t));
 float blaze=fb(vec3(pos*4.43+.115*t)+1.26*V(8.*pos+.22*t)+.55*fine);
 float material=pow(max(.0,.53*map+.54*storm+.24*(fine-.46)),3.76);
 float area=.6+1.15*(blaze-.435);
 float dark=(1.-.76*S(.57,.77,blaze));
 float freq=fb(vec3(xy*137.,l*53.-t*1.8));
 float arc=arch(q,-.77+.04*t,.172+.028*t,8.36)+.51*arch(q,-.65,.124,7.1)+.26*arch(q,-2.87,.11,2.9)+.18*arch(q,1.29,.198,3.);
 float fl=fb(vec3(xy*12.5,l*4.-1.13*t)+.73*freq);
 float plume=fb(vec3(xy*53.,l*13.-1.97*t)+1.2*fl);
 float prominence=textureLod(corona,.5+.407*R(-.07*t)*(q+flow*.68),.2).r;
 float rim=1.-S(1.11,1.19,l);
 float edge=l+.011*(freq-.46)+.002*N(pos*116.)+.04*(fl-.481);
 vec3 c=vec3(1.,.16,.018)*(.036*exp(-outer*3.)+.13*exp(-outer*13.4));
 c+=vec3(1.,.205,.026)*exp(-outer/(.015+.157*fl*fl))*(.04+1.54*pow(1.37*plume,3.73));
 c+=vec3(1.53,.33,.047)*pow(prominence,2.1)*7.2*rim*S(-1.107,-1.045,(R(-.07*t)*(q+flow*.68)).y);
 c+=vec3(1.27,.23,.026)*(1.76*arc+.24*ga(65.*(edge-.99)));
 float strength=(3.5*material*area+.046)*dark*(.232+.86*z*z);
 float bright=pow(max(.0,map-.11),5.)*(.46+.83*fine);
 vec3 surface=vec3(1.28,.214,.023)*strength+vec3(2.37,1.15,.442)*bright*1.26;
 surface+=vec3(1.34,.29,.026)*ga((edge-.991)*105.)*(.061+1.16*plume);
 surface+=vec3(1.53,.204,.016)*.22*ga((edge-.993)*34.);
 surface*=.96-.52*ease(1.7,2.59);
 // Breakout starts on the upper right. The far side is still dark when it starts.
 float first=.55*length(q-vec2(.52,.37))+1.51*(blaze-.42)+.45*(fine-.52);
 float mask=S(2.21,2.64,t-first*.59);
 float flare=S(2.624,2.968,t-.41*first);
 float intensity=mask*(.15+2.67*material+bright)+flare*(.39+1.28*storm);
 surface+=vec3(2.84,1.64,.81)*intensity+vec3(1.44,1.83,2.67)*flare*mask;
 c=mix(c,surface,1.-S(.989,1.004,edge));
 return c;
}
vec3 space(vec2 p){
 vec3 f=vec3(p*1.61,.59);
 float d=fb(f+V(f*1.78)+V(f*4.15)*.36);
 float n=fb(f*6.+1.98*V(f*3.4));
 vec3 neb=vec3(.013,.035,.072)*pow(max(.0,1.66*d-.29),3.84)*(.22+.95*n);
 neb+=vec3(.063,.025,.012)*pow(max(.0,1.59*n-.25),3.46)*S(.41,.79,d);
 return neb+vec3(.00036,.00088,.0029)+skyStars(p*.68+vec2(.31,.72))*.234;
}
// Integrate the front side first. The high-energy mix is nearly white,
// the cool, partly opaque knots can pass in front of the burning interior.
vec3 debris(vec2 p,float age,out float transmission) {
 float u=max(.0001,age);
 float scale=.959+.68*u+.079*u*u;
 float skyward=ease(3.27,4.93);
 float D=starDistance(t)/scale;
 // Incident ray in expanding ejecta coordinates. Camera crosses the front of
 // the volume. Once inside, only the part ahead of it is integrated.
 vec2 q0=R(.11-.031*age)*p;
 vec3 ray=normalize(vec3(q0*vec2(1.,1.055),1.365));
 vec3 eye=vec3(.093*skyward,-.054*skyward,-D);
 float closest=-dot(eye,ray);
 float r2=max(0.,dot(eye,eye)-closest*closest);
 float rad=sqrt(r2);
 float nearZ=max(.003,closest-sqrt(max(0.,2.25-r2)));
 float farZ=closest+sqrt(max(0.,2.25-r2));
 vec2 q=(ray.xy*max(.1,closest)+eye.xy);
 float tr=1.;
 vec3 light=vec3(0.);
 float density=ease(2.57,3.26);
 float ignite=ease(2.678,3.078);
 float cool=ease(3.01,5.84);
 if(rad<1.5 && farZ>nearZ){
    float rand=.06+.88*h(gl_FragCoord.xy+fract(t*53.28)*427.);
    float dz=(farZ-nearZ)/110.;
    for(int i=0;i<110;i++){
      float zRay=nearZ+(float(i)+rand)*dz;
      vec3 x=eye+ray*zRay;
      x.xz=R(.48+.073*age)*x.xz;x.yz=R(-.74+.03*age)*x.yz;
      float r=length(x);
      vec3 dir=x/(r+.001);
      float grow=1.+.37*ease(2.86,3.35)*dir.x*dir.z;
      vec3 a=x*grow+(.043+.026*cool)*V(3.4*x+vec3(.0,.0,age*.13))+.011*V(20.*x+.13*age);
      vec4 f=textureLod(gasData,.5+a/3.04,0.);
      float den=.63*N(dir*4.+x+age*.067)+.37*N(dir*10.+1.6*x+age*.092);
      float tide=pow(max(.0,1.22*den-.08),2.4);
      float centre=exp(-r*r*6.9)*(.46+1.32*tide);
      if(f.r+f.g<.012 && centre<.01)continue;
      float flame=N(97.*a-.6*age*dir);
      float silk=N(153.*a+flame);
      float chain=.43+1.48*flame+.71*silk;
      float hotgas=pow(2.13*f.r,1.74)*chain;
      float scatter=f.g*(.31+.82*flame);
      float rag=.046+3.8*tide;
      float dark=f.a*f.a*sq(1.7*flame);
      float mass=rag*(.26*f.r+dark*6.1+scatter*.28);
      vec3 color=mix(vec3(1.37,.373,.083),vec3(.279,.661,1.17),S(.41,.99,f.b)*(.968-.59*cool));
      vec3 heat=color*(hotgas*4.43+scatter*.52)+vec3(1.18,.91,.53)*hotgas*hotgas*.54;
      float inter=exp(-sq((r-.44)*4.25));
      vec3 centerCol=mix(vec3(1.14,1.04,.91),vec3(1.71,.61,.13),cool);
      heat+=centerCol*(centre*1.52+inter*(.025+1.33*scatter)*(.56+.47*flame))*ignite;
      float opposite=S(.08,.73,dot(dir,normalize(vec3(.38,.39,-.84)))+.83*(den-.517)-.11*r);
      float started=S(2.59,3.1,t-.45*(.56-opposite)+.09*(den-.51));
      // Preserve bright threads and small cloudy knots as they overtake the near plane.
      float frontFog=1.-S(.035,.43,zRay);
      float ext=1.-.59*frontFog;
      heat*=ext*(1.+.48*skyward*(flame-.34));
      light+=tr*dz*heat*rag*started;
      tr*=exp(-ext*dz*mass*(7.4-2.*ignite)*density*started);
    }
    // Surface filaments, projected onto the outward-moving shock front.
    vec2 m=R(.09-.041*age)*q;
    vec2 coord=vec2(.444,.537)+vec2(.334,.296)*(m+.18*V(vec3(m*2.,age*.05)).xy);
    vec3 ref=textureLod(infrared,coord,clamp(log2(525.*D/(res.y*1.365)),0.,3.5)).rgb;
    float fibre=max(.0,ref.r-ref.g*.88-ref.b*.17-.009);
    light+=pow(fibre,1.28)*(5.6+2.9*cool)*vec3(1.4,.54,.18)*ga((rad-.93)*4.)*ignite;
 }
 float l=length(p);
 if(rad<1.71){
   vec3 sector=vec3(q/(rad+.01),.27);
   float d=fb(sector*6.2+vec3(0.,0.,age*.105));
   float thick=fb(sector*21.+d*.67+vec3(0.,0.,rad*2.7));
   float edge=.6+.57*d+.23*thick-.39*q.x*q.y;
   float sheet=N(sector*178.+vec3(rad*5.,rad*3.,age*.13)+thick*.88);
   float pulse=ga((rad-edge-.04)*7.1)*pow(1.56*thick,6.)*pow(sheet,4.);
   light+=vec3(2.1,.82,.22)*.31*pulse*ease(2.98,3.54)*(1.-S(1.45,1.68,rad));
 }
 float decay=exp(-u*1.87);
 float beam=fb(vec3(q/(rad+.002)*15.,rad*1.55-age*.43));
 float glow=exp(-rad*4.6)*(1.14+5.*beam*beam);
 float fall=(.0027+.016*decay)/(.00077+l*l);
 vec3 deep=mix(vec3(.77,.84,1.),vec3(1.35,.61,.218),ease(3.,4.97));
 light=light*(.085+.97*decay)+ignite*deep*tr*(fall+glow*(.144+.88*decay));
 light+=vec3(1.,.62,.343)*(.77*ga(l*16.)+.024*ga(p.y*145.)*ga(p.x*4.))*ignite;
 transmission=tr;
 return light;
}
void main(){
 vec2 screen=fixuv(uv);
 float age=t-2.94;
 float d=starDistance(t);
 float r=1.365/sqrt(max(.21,d*d-1.));
 vec2 pivot=axisAt(t);
 vec2 p=screen-pivot;
 vec2 rays=R(.005*t)*screen;
 vec3 bg=space(rays/(1.+.0181*t)+vec2(-.001*t,-.001*t));
 // Faint stars and dust in two closer fields give the slow departure of the limb a depth cue.
 vec2 centre=rays-vec2(-.046,-.018);
 vec3 ice=skyStars(centre*.57*max(.23,1.-.093*t-.0098*t*t)+vec2(.74,.175));
 vec3 gold=skyStars(centre*.49*max(.144,1.-.138*t-.0198*t*t)+vec2(.49,.279));
 bg+=(vec3(.109,.164,.243)*ice+vec3(.216,.146,.096)*gold)*(.69+.09*t)*(1.-ease(2.58,3.98));
 vec3 c=bg*mix(S(.92,1.,length(p)/r),1.,ease(2.8,3.23));
 if(t<3.35)c+=giant(p,r)*(1.-S(2.864,3.174,t+.09*p.x/r+.09*p.y/r+.218*(fb(vec3(p*34.,.1*t))-.5)));
 if(t>2.5){
   float tr;
   vec3 shell=debris(p,age,tr);
   c+=shell+bg*(tr-1.);
 }
 float flash=ga((t-3.054)*9.07);
 c+=vec3(.834,1.,1.16)*flash*.257*exp(-length(p)*2.41);
 c*=1.-.39*ga((t-3.059)*4.43)-.133*ga((t-3.63)*2.86);
 frag=vec4(max(c,vec3(0.)),1.);
}

