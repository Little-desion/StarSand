// Looking through layers in a young circumstellar disc.
vec3 disk(vec2 uvv){
 float k=ease(12.,18.26);
 float slope=mix(.88,.075,k);
 vec3 eye=vec3(0.,sin(slope),-cos(slope))*mix(3.6,1.95,k);
 vec3 fwd=normalize(-eye);
 vec3 up=cross(fwd,vec3(1.,0.,0.));
 vec3 ray=normalize(fwd+vec3(uvv.x,0.,0.)+uvv.y*up);
 float p=length(uvv);
 float a=atan(uvv.y,uvv.x);
 float flash=fb(vec3(vec2(cos(a),sin(a))*21.,t*.84));
 vec3 em=vec3(0.);
 float tr=1.;
 float rnd=h(gl_FragCoord.xy+fract(38.921*t)*19.);
 for(int j=0;j<23;j++){
  float ht=(11.5-float(j)-rnd)*.021;
  if(ray.y>-.001)continue;
  float dst=(ht-eye.y)/ray.y;
  if(dst<=0.)continue;
  vec2 plane=(eye+ray*dst).xz;
  float radius=length(plane);
  if(radius>5.2)continue;
  float phi=atan(plane.y,plane.x);
  float logR=log(.14+radius);
  float Y=ht/(.16+.18*radius);
  float offset=.28*(t-12.)*pow(max(.35,radius),-.94);
  float theta=phi-.46*logR-offset;
  vec2 spiral=vec2(cos(theta),sin(theta));
  vec3 v=vec3(spiral*(1.9+.63*radius),3.5*logR+ht*.75);
  vec3 warp=V(v*2.4)*.22;
  vec3 u=vec3(spiral*(1.09+radius),6.7*radius);
  float m=fb(u+warp);
  float ring=N(vec3(radius*23.,1.9,.64));
  float ring2=N(vec3(radius*190.+m*1.8,2.8,.53));
  float jet=pow(sat(.5+.5*cos(3.*theta-2.*logR+2.1*m)),3.);
  float b=.044+.29*ring*ring+.64*m*m+jet*.17;
  float z=Y+(.5-m)*.38;
  float fine=fb(vec3(spiral*(2.9+radius),29.*radius+1.6*m)+vec3(.12*warp.xy,ht*12.));
  float d=ga(z/(.1+.4*b))*b*(.26+1.8*fine*fine)*(.33+ring2);
  d*=S(.12,.29,radius)*(1.-S(2.9,5.1,radius))*min(3.,1./max(.1,-ray.y));
  float thick=.73*d;
  float energy=(.87+sq(m)*1.5)*(1.04+jet*.66)*(1.48+2.3*ring2)*pow(max(.25,radius+.27),-2.16);
  vec3 clr=mix(vec3(1.7,.43,.097),vec3(2.,1.13,.56),S(.25,2.6,energy*.24));
  clr=mix(clr,vec3(.43,.63,1.5),S(1.09,1.95,radius)*S(.13,.82,m));
  clr*=.032+.082*energy*(.06+2.76*sq(fine)*sq(ring2+.3));
  em+=tr*clr*thick;
  tr*=exp(-thick*1.73);
 }
 vec3 hotcore=vec3(1.,.54,.24)*(.011+.074*pow(flash,6.))/(p*p+.00021);
 hotcore*=exp(-p*6.);
 em+=tr*(hotcore+flare(uvv,vec3(2.7,1.73,.92),1.52));
 return em;
}
void main(){
 vec2 p=fixuv(uv);
 float k=ease(10.6,16.9);
 float shift=t-8.;
 vec2 q=R(.39*sin(t*.98)-.47)*(p-vec2(.064*sin(shift*1.8),.094));
 float angle=atan(q.y,q.x);
 float len=length(q);
 vec2 polar=vec2(cos(angle),sin(angle));
 vec3 fil=vec3(polar*2.6,.54*t-1.5*len);
 float ray=fb(fil*2.2+V(fil));
 float mist=fb(vec3(q*3.,t*.32)+.62*V(vec3(q*4.4,0.)));
 vec3 c=vec3(.001,.005,.016);
 c+=vec3(.008,.13,.39)*exp(-len*4.)*(.4+2.*ray*ray);
 c+=vec3(.26,.75,1.7)*(.00136/(len*len+.007));
 c+=vec3(.01,.063,.168)*(.28+2.*mist)*(.5+.9*ray)*ga((q.y-.18)*4.);
 c+=vec3(.13,.63,1.46)*pow(mist,4.6)*(.5+.7*ray);
 c*=vec3(.19,.149,.112);
 c+=vec3(.105,.11,.14)*pow(mist,5.1);
 vec2 u=R(-.57+1.31*ease(12.7,15.58)-.64*ease(15.66,18.41))*(p-vec2(.21*sin((t-13.6)*1.25)+.109*ga((t-14.87)/.83),.078*cos(t*1.62)-.082*ga((t-14.4)/.74)));
 vec3 d=vec3(0.);
 if(t>10.8){
  vec3 v=vec3(u*3.1,1.+.09*t);
  vec3 b=v+.45*V(v*2.)+1.18*V(v);
  float gas=fb(b*1.9);
  float cirrus=fb(b*4.+.12);
  float w=pow(sat(1.58*gas-.29),3.75);
  d+=vec3(.009,.013,.032)*(.18+cirrus);
  d+=skyStars(u*.82+vec2(.2,.4))*.6*smoothstep(.2,.7,cirrus)*.97;
  d+=mix(vec3(.056,.13,.4),vec3(.51,.21,.074),smoothstep(-.27,.28,v.y))*w*cirrus*.65;
  if(t>12.6)d+=disk(u)*ease(12.6,15.6);
  float wave=abs(length(q)-.35-(t-12.4)*.24+.34*(cirrus-.48));
  d+=hot((.4+gas*gas)*ga(4.4*wave)*S(.42,.74,gas))*(1.-ease(12.9,15.4));
 }
 c=mix(c,d,ease(10.8,14.02));
 frag=vec4(c,30.);
}
