//PLATE
//CARRY
float strata(vec3 x){
 vec3 u=x*vec3(.94,1.15,.94);
 float a=abs(.49-fb(u*1.14+V(u*.63)*.66));
 float b=fb(u*4.1+.62*V(2.37*u));
 return a*(.72+.64*b)+.17*b+.07*N(u*16.);
}
vec3 ridge(vec2 p,vec3 back,vec4 chip){
 float join=ease(23.43,26.29);
 float lit=ease(25.51,28.87)*(1.-ease(30.22,33.36));
 float heat=ease(26.71,29.17)*(1.-ease(30.34,32.9));
 float white=ease(30.83,33.79);
 float glue=ease(25.68,27.37);
 float split=ease(36.98,38.73);
 float air=ease(37.12,38.35);
 float fiss=ease(35.29,37.42);
 float wet=ease(35.26,37.53);
 float roll=.11+.61*(1.-join)-.38*ease(26.,28.89)+.59*ease(28.83,33.8)-.49*ease(33.54,38.);
 float zoom=ease(23.35,24.78);
 float close=.23+.69*join+.49*heat+.17*white;
 vec2 a=R(roll)*(p-hero.xy+vec2(.34,1.48)*(1.-zoom))/close;
 float x=a.x;
 float y=a.y+.073+.85*(1.-join)-.105*glue+.066*air;
 float side=sign(x);
 float opening=split*split*(1.31+.48*air);
 vec2 pos=vec2(x-side*opening,y+split*.36);
 pos=R(-side*split*.47)*pos;
 vec3 k=vec3(pos*(5.04-.86*white),3.3+.24*roll-.35*heat);
 float flake=fb(k*1.78+V(k)*.8);
 float lace=fb(k*8.64+V(k*4.6)*.88);
 float fault=fb(k*vec3(.75,2.24,1.3)+V(k*.77));
 float dist=pos.y+.26*pow(abs(pos.x),1.52)-.104*sin(pos.x*5.57+.65*roll)+.19*(fault-.39)+.069*(flake-.51)+.023*(lace-.55);
 float bottom=length(vec2(pos.x*.47,pos.y+.28))-.48;
 dist=max(dist,bottom);
 float water=abs(x-.051*sin(7.*y+.18)+.055*(flake-.45)+.014*(lace-.5))-.014*fiss-.051*air-opening;
 dist=max(dist,-water*fiss-.42*(1.-fiss));
 float rock=(1.-S(-.0036,.0016,dist))*(1.-ease(38.17,38.5));
 float pressure=ga((dist+.003)*103.);
 vec3 base=back;
 vec2 curl=R(.18)*(pos+vec2(.0,.005));
 float stream=curl.y+.097*abs(sin(4.8*curl.x+.16))- .049*sin(curl.x*8.+.78)-.064*(fault-.45)-.083*(flake-.5)-.013*(lace-.5)+.08;
 float thick=.027+.009*sin(12.*curl.x+.37)+.044*(flake-.5)+.017*(lace-.5);
 float crack=abs(stream)-thick*(1.-.29*white)+.018*white*(fault-.5);
 float vein=1.-S(-.009,.008,crack);
 float peel=ease(26.2,27.73)*(1.-ease(37.12,37.86));
 float toprock=rock*S(-.18,-.032,(-dist-.083)+.013*(lace-.5))*glue;
 float occlude=1.-ease(37.22,38.03);
 vec3 color=vec3(0.);
 if(rock>0.0){
    vec3 r=k*1.6+vec3(.14*sin(5.*pos.y),0,0);
    float height=strata(r);
    float dx=height-strata(r+vec3(.061,0.,.0)),dy=height-strata(r+vec3(0.,.061,.0));
    vec3 n=normalize(vec3(dx*6.,.19+dy*6.,.34)+.24*V(k*10.));
    vec3 key=normalize(vec3(-.68,.99,.26));
    float diffuse=.42+.57*dot(key,n);
    float glitter=pow(max(0.,dot(n,normalize(key+vec3(.0,.0,1.)))),15.);
    float grain=fb(39.*k);
    float striations=fb(vec3(k.x*.67,k.y*6.+k.x*.69,k.z)+V(k)*1.62);
    float ice=S(.42,.798,.57*diffuse+.57*(fault-.42)+.18*height+.33*flake-.91*abs(pos.y)+.02)*.71;
    float rr=fb(k*4.+V(k*2.)*1.08);
    float h=max(.01,.097+height+.68*rr+.27*min(.75,diffuse));
    vec3 magma=vec3(.057,.038,.031)*(.33+3.*max(0.,diffuse))*h*h;
    vec3 frost=mix(vec3(.022,.032,.052),mix(vec3(.32,.48,.71),vec3(1.37,1.21,.986),sat(diffuse+.05)),ice);
    frost*=.49+.86*height+.19*striations;
    color=mix(magma,frost,white);
    color*=.72+.62*flake;
    color+=mix(vec3(.45,.21,.083),vec3(.76,.81,.86),white)*glitter*(.31+.73*wet)*(.15+1.14*grain);
    vec3 ore=vec3(.78,.724,.624)*(.42+1.6*height)*(.16+1.21*lace)*(.24+sat(diffuse))+.27*glitter;
    color=mix(color,ore,vein*peel*white*.48);
    float channel=1.-S(.0,.032,crack);
    color*=1.-white*.66*channel*peel;
    color+=vec3(.138,.243,.35)*channel*vein*peel*white*(.12+1.79*lace)*(.08+2.31*rr)*(.24+sat(diffuse));
    color+=vec3(.31,.48,.68)*ga((crack+.002)*136.)*white*peel*(.075+.73*lace);
    color+=vec3(1.4,.43,.12)*exp(-abs(stream+.003)*68.)*peel*white*(1.-ease(33.64,36.28))*(.31+1.3*rr);
    color*=.3+1.25*grain;
    float red=abs(.5-rr+.28*(flake-.5));
    float strength=ga(13.*red)*.44+ga(47.*red)*1.32;
    float swim=fb(k*vec3(3.,9.2,1.)-vec3(t*1.35,.0,0)+V(k*6.));
    color+=hot(lit*(.05+.51*strength)*S(.32,.73,flake+.23*pressure));
    color+=hot(lit*(.47+1.65*swim)*(.58*exp(-abs(stream)*16.)+vein*(.24+1.09*rr))*peel);
    color+=mix(vec3(1.46,.87,.43),vec3(1.31,1.25,1.08),white)*pressure*(.21+1.61*lit+.39*white)*(.29+flake);
    color*=1.-.83*ga((water-.003)*83.)*fiss;
    color+=vec3(.65,.87,1.)*ga((water-.009)*171.)*fiss*(.23+.66*glitter+.54*lace);
    color*=1.-.83*exp(-length(a*vec2(9.,19.)))*join*(1.-glue);
 }
 base=mix(base,color,rock);
 float stone=1.-ease(26.77,27.91)+ease(36.96,37.43);
 if(t<27.91||t>36.96){
    float spread=S(-.03,.045,a.y-.085*(glue-air)+.04*(flake-.5));
    float above=(1.-rock)+rock*mix(1.,spread,(glue-air)*.91);
    base=combine(base,chip,stone*max(above,ease(36.95,37.27)));
 }
 float fuse=length(vec2(x*1.2,y-.042));
 float plume=ga((t-26.47)*2.03)*exp(-fuse*9.);
 base+=hot(plume*(.71+1.88*flake));
 base+=hot(.42*exp(-abs(stream)*14.)*peel*heat*exp(-abs(dist)*2.61));
 base+=vec3(.079,.052,.028)*exp(-max(.0,dist)*17.)*(1.-rock)*join*(1.-air);
 return base;
}
vec3 rain(vec2 p,vec3 c){
 float amt=ease(35.6,36.92)*(1.-ease(40.14,40.7));
 if(amt<.001)return c;
 for(int i=0;i<3;i++){
    float m=float(i);
    vec2 q=R(-.18+.028*m)*p*vec2(73.-11.*m,4.4-.7*m);
    float r=floor(q.x);
    q.y+=(t-35.12)*(4.2-.53*m+1.36*hash(r+m))+hash(r)*32.;
    vec2 p0=floor(q);
    float weight=h(p0);
    vec2 l=fract(q)-.5;
    float spot=ga((l.x+(h(p0+11.)-.5)*.71)*(9.2-m))*ga(l.y*4.91);
    c+=amt*vec3(.46,.63,.9)*spot*step(.78,weight)*(.29-.047*m);
 }
 return c;
}
void main(){
 vec2 p=fixuv(uv);
 vec3 bg=remoteSky(.21+.46*ease(25.,27.55)*(1.-ease(29.3,31.4)));
 vec4 chip=textureLod(src,uv,0.);
 vec3 base;
 if(t<38.51)base=ridge(p,bg,chip);
 else base=combine(bg,chip,1.);
 base=rain(p,base);
 if(t>=39.78){
   float exitK=ease(39.98,40.96);
   vec2 v=p-hero.xy;
   float phase=(t-40.);
   vec3 sampleP=vec3(p*2.13+vec2(.13*phase,phase*.64),1.7-.34*phase);
   float flow=fb(sampleP+.41*V(sampleP*3.26));
   float glaze= .25*flow+.085*fb(3.5*sampleP);
   float dist=.46*v.x-.24*v.y+.17*v.x*v.x+.08*sin(4.14*v.y);
   float edge=exitK*1.56-.645-dist-glaze;
   float cut=mix(S(-.17,.224,edge),1.,ease(40.755,40.96));
   cut=mix(cut,exitK,.79*cover(chip.a));
   vec2 n=V(sampleP*1.4).xy;
   float glisten=ga((edge-.04)*11.)+ga((edge-.037)*83.)*.69;
   float dx=glisten*.036*(1.-.84*cover(chip.a));
   vec3 after=textureLod(tex,uv+dx*n,0.).rgb;
   base=mix(base,after,cut);
   base+=vec3(.94,.76,.57)*glisten*.31*(1.-.65*cover(chip.a))*(1.-ease(40.78,40.95))*(.23+flow*1.44);
 }
 frag=vec4(base,1.);
}



