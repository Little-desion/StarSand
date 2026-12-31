// Refractive macro pass, then a continuous entrance through the meniscus.
vec3 quality(vec2 u,vec2 ab,float l){
 return vec3(textureLod(aux,u+ab,l).r,textureLod(aux,u,l).g,textureLod(aux,u-ab,l).b);
}
vec3 drops(vec3 c, vec2 p){
 for(int j=0;j<4;j++){
  float layer=float(j);
  float m=t-3.48-layer*.067;
  float a=m*(1.-.094*layer);
  float lift=a*(1.73-1.06*a);
  float k=14.+9.*layer;
  vec2 q=(p-vec2(.09+.19*a,lift-.29))*vec2(k,k*.71)/(1.+1.5*a);
  q.x-=sign(q.x)*min(abs(q.x),a*.86);
  vec2 id=floor(q);
  vec4 d=textureLod(field,(id+layer*63.+.5)/1024.,0.);
  float mask=S(.0,.17,m)*(1.-S(1.34,2.2,m))*S(.21,.78,d.r);
  mask*=1.-S(.08,.52,abs(id.y/k));
  vec2 rel=(fract(q)-.5-(d.xy-.5)*.44);
  float r=(.019+.117*pow(d.w,3.))*(1.21+.26*a);
  rel.y*=1.3;
  vec2 pn=rel/r;
  float l=length(pn);
  if(l<1.25){
   vec2 fetch=uv-pn*.036;
   vec3 reflected=textureLod(src,fetch,1.84).rgb;
   vec3 f=reflected*.69+vec3(.012,.064,.125);
   f+=vec3(.77,1.53,2.)*(.67*ga((l-.78)*6.)+.57*ga((l-.33)*3.7))*(.2+pn.y*pn.y);
   f+=vec3(2.1,1.46,.93)*ga(length(pn-vec2(.4,.44))*4.);
   c=mix(c,f,mask*(1.-S(.81,1.193,l)));
  }
 }
 return c;
}
void main(){
 vec3 c=texture(src,uv).rgb;
 vec2 p=fixuv(uv);
 if(t>3.48 && t<5.94)c=drops(c,p);
 if(t<5.38){frag=vec4(c,1);return;}
 float k=ease(5.36,6.75);
 float entrance=ease(6.26,8.47);
 float v=clamp((t-6.1)/2.29,0.,1.);
 vec2 center=mix(vec2(1.18,.11),vec2(.069,.028),k)+vec2(-.384*sin(2.6*entrance),.082*(1.-entrance)*sin(1.8*PI*k))+.16*vec2(sin(entrance*7.),.19)*entrance;
 float rad=.089+.112*k+.24*entrance+.91*pow(entrance,3.);
 float osc=sin((t-5.8)*10.6)*.057*(1.-entrance);
 vec2 u=(p-center)*vec2(1.+osc,.949-osc)/rad;
 float r=length(u);
 float cc=1.-ease(7.49,8.47);
 vec3 no=vec3(u,sqrt(max(0.,1.-r*r)));
 no.xy+=.014*V(no*4.2+t*.75).xy*cc;
 float th=S(.0,.08,1.-r);
 if(r<1.){
  float facing=no.z;
  float fres=pow(1.-facing,2.);
  vec2 q=p-no.xy*rad*(.32-.106*r*r)*cc;
  vec2 ray=mix(p,(p-center)/max(.42,rad*1.4)*(.46+.29*r*r)+.075*no.xy,cc);
  vec2 ndc=fixp(ray);
  vec3 internal=quality(ndc,u*.008*r*cc,cc*(1.-k)*3.);
  vec3 ext=textureLod(src,fixp(center-.54*(p-center)+.032*no.xy),1.+fres*2.).rgb;
  vec3 f=mix(ext,internal,ease(5.84,6.89)*(1.-.78*fres*cc));
  vec3 vdir=normalize(vec3(p,1.55));
  vec3 ref=reflect(-vdir,no);
  vec3 sun=normalize(vec3(-.75,.72,.84));
  float spec=max(0.,dot(sun,ref));
  vec3 env=vec3(.057,.33,.68)*exp(-abs(ref.y-.27)*4.);
  env+=vec3(.74,.91,1.08)*(.67*ga((ref.y-.44)*13.)+.25*ga((ref.y-.49)*8.))*S(-.5,.11,-ref.x)*S(-.24,.43,ref.z);
  env+=vec3(1.57,.95,.59)*pow(spec,18.)+vec3(4.9,3.1,2.7)*pow(spec,87.);
  env+=vec3(.24,.64,1.41)*pow(abs(dot(ref,normalize(vec3(.61,-.8,.07)))),7.);
  env+=vec3(.65,.9,1.11)*pow(max(0.,dot(no,normalize(vec3(-.52,.83,.23)))),28.);
  float arc=ga((r-.88)*22.)*S(.08,.64,-u.y);
  f+=cc*(env*(.62+fres)+vec3(.45,1.2,1.74)*(.41*arc+1.9*ga((r-.975)*69.)));
  f+=vec3(1.,.66,.33)*ga((r-.87)*18.)*S(.2,1.,u.x)*cc;
  c=mix(c,f,S(0.,.009,1.-r));
 }
 c+=vec3(.48,.85,1.)*ga((r-1.)*63.)*.77*cc;
 c+=cc*flare(p-(center+rad*vec2(-.284,.33)),vec3(1.09,.87,.52),.28+.86*rad);
 frag=vec4(c,1);
}
