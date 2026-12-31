uniform sampler2D corona,infrared;
uniform sampler3D gasData;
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
 vec3 pos=vec3(q,z);
 pos.xz=R(.107*t-.136)*pos.xz;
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
 float flare=S(2.56,2.91,t-.36*first);
 float intensity=mask*(.15+2.67*material+bright)+flare*(.89+1.41*storm);
 surface+=vec3(2.84,1.64,.81)*intensity+vec3(1.87,2.3,3.17)*flare*mask;
 c=mix(c,surface,1.-S(.989,1.004,edge));
 return c;
}
vec3 space(vec2 p){
 vec3 f=vec3(p*1.61,.59);
 float d=fb(f+V(f*1.78)+V(f*4.15)*.36);
 float n=fb(f*6.+1.98*V(f*3.4));
 vec3 neb=vec3(.016,.042,.076)*pow(max(.0,1.66*d-.29),3.84)*(.22+.95*n);
 neb+=vec3(.063,.025,.012)*pow(max(.0,1.59*n-.25),3.46)*S(.41,.79,d);
 return neb+vec3(.00036,.00088,.0029)+skyStars(p*.68+vec2(.31,.72))*.183;
}
// Integrate the front side first. The high-energy mix is nearly white,
// the cool, partly opaque knots can pass in front of the burning interior.
vec3 debris(vec2 p,float age,out float transmission) {
 float u=max(.001,age);
 float scale=.206+.331*pow(u,.86)+.031*u*u+.115*ease(2.54,3.04)-.115;
 vec2 q=R(.11-.031*age)*p/scale;
 q.y*=1.07;
 float rad=length(q);
 float front=sqrt(max(.0,2.25-rad*rad));
 float tr=1.;
 vec3 light=vec3(0.);
 float density=ease(2.53,3.32);
 float ignite=ease(2.64,3.07);
 float cool=ease(3.01,5.8);
 if(rad<1.5){
    float rand=.08+.84*h(gl_FragCoord.xy+fract(t*53.28)*427.);
    float dz=front*(2./100.);
    for(int i=0;i<100;i++){
      float z=(float(i)+rand-50.)*dz;
      vec3 x=vec3(q,z);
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
      vec3 color=mix(vec3(1.37,.373,.083),vec3(.49,.69,.94),S(.41,.99,f.b)*(.79-.69*cool));
      vec3 heat=color*(hotgas*4.43+scatter*.52)+vec3(1.18,.91,.53)*hotgas*hotgas*.54;
      float inter=exp(-sq((r-.44)*4.25));
      vec3 centerCol=mix(vec3(1.14,1.04,.91),vec3(1.71,.61,.13),cool);
      heat+=centerCol*(centre*4.3+inter*(.025+1.33*scatter)*(.56+.47*flame))*ignite;
      float opposite=S(.08,.73,dot(dir,normalize(vec3(.38,.39,-.84)))+.83*(den-.517)-.11*r);
      float started=S(2.59,3.1,t-.45*(.56-opposite)+.09*(den-.51));
      light+=tr*dz*heat*rag*started;
      tr*=exp(-dz*mass*(7.4-2.*ignite)*density*started);
    }
    // Long-wave knots from the Cas A texture, wrapped on the distorted volume.
    vec2 m=R(.09-.041*age)*q;
    vec2 coord=vec2(.444,.537)+vec2(.334,.296)*(m+.18*V(vec3(m*2.,age*.05)).xy);
    vec3 ref=textureLod(infrared,coord,clamp(log2(525./(res.y*scale)),0.,3.5)).rgb;
    float fibre=max(.0,ref.r-ref.g*.88-ref.b*.17-.009);
    light+=pow(fibre,1.28)*(5.6+2.9*cool)*vec3(1.4,.54,.18)*ga((rad-.93)*4.)*ignite;
 }
 float l=length(p);
 // Small fingers expand ballistically, each sheared by its launch direction.
 if(rad<1.71){
   vec3 sector=vec3(q/(rad+.01),.27);
   float d=fb(sector*6.2+vec3(0.,0.,age*.105));
   float thick=fb(sector*21.+d*.67+vec3(0.,0.,rad*2.7));
   float edge=.6+.57*d+.23*thick-.39*q.x*q.y;
   float sheet=N(sector*178.+vec3(rad*5.,rad*3.,age*.13)+thick*.88);
   float pulse=ga((rad-edge-.04)*7.1)*pow(1.56*thick,6.)*pow(sheet,4.);
   light+=vec3(2.1,.82,.22)*.31*pulse*ease(2.98,3.54)*(1.-S(1.45,1.68,rad));
 }
 float decay=exp(-u*1.31);
 float beam=fb(vec3(q/(rad+.002)*15.,rad*1.55-age*.43));
 float glow=exp(-rad*5.1)*(1.14+5.*beam*beam);
 float fall=(.0027+.016*decay)/(.00036+l*l);
 vec3 deep=mix(vec3(.77,.84,1.),vec3(1.35,.61,.218),ease(3.,4.97));
 light=light*(.109+1.05*decay)+ignite*deep*tr*(fall+glow*(.44+1.25*decay));
 light+=vec3(1.,.62,.343)*(.92*ga(l*16.)+.024*ga(p.y*145.)*ga(p.x*4.))*ignite;
 transmission=tr;
 return light;
}
void main(){
 vec2 screen=fixuv(uv);
 float age=t-2.94;
 float move=ease(-.39,2.62);
 float r=.323+.446*(1.-move)*(1.-move*.31)-.102*ease(2.22,2.99);
 vec2 pivot=mix(vec2(-.38,-.283),vec2(-.103,.007),move);
 pivot+=vec2(.256,.021)*ease(3.14,6.);
 vec2 p=screen-pivot;
 vec3 bg=space(screen*mix(.812,1.,move)+vec2(.028*t,.004*t));
 vec3 c=bg*mix(S(.92,1.,length(p)/r),1.,ease(2.8,3.23));
 if(t<3.27)c+=giant(p,r)*(1.-S(2.828,3.13,t+.09*p.x/r+.11*p.y/r+.253*(fb(vec3(p*45.,.1*t))-.5)));
 if(t>2.5){
   float tr;
   vec3 shell=debris(p,age,tr);
   c+=shell+bg*(tr-1.);
 }
 float flash=ga((t-3.069)*7.6);
 c+=vec3(.83,1.,1.16)*flash*.49*exp(-length(p)*3.);
 frag=vec4(max(c,vec3(0.)),1.);
}
