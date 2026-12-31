//BANK
uniform sampler2D imprint;
uniform sampler2D dunes,pore,grainMap,nrm,foamMap;
const vec3 key=vec3(.57,.322,.757);
float wave,epoch;
vec3 chop(vec2 p){
 float a=.147,f=.973;
 vec3 value=vec3(.0);
 vec2 d=vec2(.988,.104);
 for(int i=0;i<11;i++){
    float k=float(i);
    float phase=f*dot(d,p)-epoch*sqrt(9.8*f)+1.78*k;
    float x=sin(phase);
    value+=a*vec3(x+.149*x*x,d*(cos(phase)*f*(1.+.298*x)));
    d=R(1.06+.585*sin(k*4.31))*d;
    a*=.49; f*=1.756;
 }
 return value;
}
float wetline(float y){
 return 1.47*sin(y*.268+.72)+.94*sin(y*.57+2.)+.39*sin(y*.821)+.203*sin(1.73*y)+.174*sin(2.6*y+.4)+.087*sin(4.*y);
}
float swirl(vec2 p){
 vec2 q=p*vec2(1.26,1.);
 vec2 g=vec2(fb2(q*.44),fb2(.37*q+71.48));
 vec2 v=vec2(fb2(q+2.3*g),fb2(q+17.4+g*3.57));
 return fb2(q*4.2+g*4.3+v*3.4);
}
vec3 beach(vec2 p,float d,float lod,vec3 dir,float salt){
 vec2 u=p*.24,v=p*1.07;
 vec3 c=textureLod(dunes,u,lod).rgb;
 vec3 small=textureLod(grainMap,v,lod+1.6).rgb;
 vec3 n=textureLod(pore,u,lod-.28).xzy-.5;
 n+=.51*(textureLod(nrm,v,lod+1.5).xzy-.5);
 float fold=fb2(p*.243+2.71);
 float ridge=fb2(p*.82);
 float fine=fb2(p*3.2);
 float edge=fb2(p*8.3);
 float rib=sin(p.x*13.+p.y*4.1+fold*25.+ridge*6.75+.785*fine);
 float up=sin(p.x*26.5+p.y*5.+ridge*4.71+fold*17.3);
 float tidal=(1.-S(.38,3.3,d+1.9*(fold-.55)))*.316+(1.-S(7.48,8.72,p.x-1.57*fold+.36*edge))* .69;
 float comb=S(6.1,10.51,p.x-1.56*fold+.75*fine)*(.53+.41*fold);
 vec3 normal=normalize(vec3(.133,1.,.0)+mix(.68,1.44,comb)*n+comb*vec3(rib*.163+.086*up,0.,.041*rib)+.23*vec3(fine-.45,.0,edge-.48));
 float shadow=sat(dot(key,normal));
 float sheen=max(.0,dot(reflect(dir,normal),key));
 vec3 sand=mix(c,.94*small,.36);
 sand=pow(max(vec3(.001),sand),vec3(1.74))*vec3(1.22,.762,.42);
 sand*=.351+shadow*1.56;
 sand*=.84+.36*(fold-.41)+.272*(ridge-.417)+.11*edge+comb*.081*up;
 sand*=mix(vec3(1.),vec3(.393,.316,.251),tidal);
 sand+=vec3(.039,.043,.061)*(.65+.61*ridge)+vec3(1.48,.877,.45)*tidal*(.12*pow(sheen,4.)+.21*pow(sheen,27.)+.88*pow(sheen,556.));
 sand+=vec3(1.33,.824,.426)*(.41+1.1*tidal)*pow(sheen,76.);
 return sand;
}
vec3 film(vec3 dir){
 // World-space breaker, ripples, sidewash and receding edge.
 float d0=eye.y/max(.025,-dir.y);
 vec2 pos=eye.xz+d0*dir.xz;
 vec3 ripples=chop(pos);
 float edge=wetline(pos.y);
 float coast=pos.x-.66*edge;
 float advance=2.29+1.88*sin(.94*epoch+.45)+.41*sin(1.53*epoch);
 advance+=5.81*ga((t-44.32)*.831);
 float waterline=advance-coast;
 float deep=S(2.,13.,waterline);
 float z=(eye.y-ripples.x*deep-.03*max(coast-3.,.0))/max(.03,-dir.y);
 pos=eye.xz+z*dir.xz;
 float lod=clamp(log2(z/res.y*474.),.0,7.);
 ripples=chop(pos);
 edge=wetline(pos.y);
 coast=pos.x-.66*edge;
 float dunes0=fb2(.251*pos+.21*t);
 float sandGrain=fb2(pos*3.13+vec2(-.34*epoch,.0));
 float wavelet=swirl((pos-vec2(advance,-.22*epoch))*vec2(1.,.98));
 float shoreline=advance-coast+.49*(sandGrain-.45)+.137*(wavelet-.5)+.124*sin(2.61*pos.y+epoch*2.);
 vec3 sand=beach(pos,-shoreline,lod,dir,dunes0);
 if(t>43.145){
    // Signed distance in the sand plane, one continuous mark revealed by the retreating swash.
    vec2 uv0=(pos-vec2(4.886,13.842))/vec2(7.62,1.190625)+.5;
    float foggy=fb2(pos*87.);
    float high=N2(313.*pos);
    vec2 markCoord=uv0+vec2(foggy-.49,high-.5)*vec2(.0012,.0049);
    float px=z/(fl*res.y);
    float sampleL=clamp(log2(px*478.),0.,5.);
    float sdf=textureLod(imprint,markCoord,sampleL).r*.00186;
    float title=S(-px*.79,px*.79,sdf);
    float glimmer=ga((sdf-.005)*136.);
    vec2 shadeDir=vec2(.011,.013)/vec2(7.62,1.190625);
    float drop=textureLod(imprint,markCoord+shadeDir,sampleL).r*.00186;
    float cut=S(-.019,.004,drop)*(1.-title);
    float ring=ga((sdf+.002)*67.);
    vec3 mixin=vec3(1.86,1.51,.963)*(.411+.737*foggy+.127*high);
    float spark=pow(high,26.);
    mixin+=vec3(2.31,1.16,.52)*(spark+.36*glimmer);
    vec3 model=sand*(1.-.849*cut)*(1.-.539*ring);
    mixin*=1.-.49*glimmer*S(.002,.04,drop);
    model=mix(model,mixin,title);
    sand=mix(sand,model,S(44.11,44.47,t)*(1.-S(-.066,.011,shoreline)));
 }
 
 if(shoreline<-.33)return sand;
 vec2 p=pos-vec2(1.24*epoch,-.19*epoch);
 float swell=fb2(vec2(.34*p.x,.152*p.y));
 float breaking=fb2(vec2(.36*p.x,.43*p.y)+.67*swell);
 float wind=fb2(p*vec2(1.91,.67)+.51*breaking+.761);
 vec2 swirlp=vec2(p.x+5.23*breaking+.62*swell,p.y+1.67*wind);
 float tissue=swirl(.78*swirlp);
 float speck=fb2(12.23*p+1.74*wind+1.86*tissue+2.39*wavelet);
 float detail=fb2(24.34*p+4.2*speck+.521*tissue);
 float grit=fb2(69.*p+2.53*detail);
 float period=11.33;
 float crest=pos.x-.43*edge-1.87*epoch+6.8+2.78*(swell-.45)+1.19*(breaking-.5)+.661*(wind-.45)+.35*(wavelet-.5);
 float epoch1=fract((crest+.22)/period);
 float f=epoch1*period;
 float r=min(f,period-f);
 float shelf=exp(-r*1.9);
 float veil=exp(-f*.596)*S(.0,.25,f);
 float bank=1.-S(.0,5.,shoreline);
 float body=sat(.28+1.81*wind-.72*swell);
 float ocean=1.-S(19.33,31.95,shoreline);
 float lacy=abs(tissue-.5);
 float wash=.41*wind+.57*tissue+.28*wavelet+.36*speck+.16*detail+.16*grit-.49;
 float reach=S(.015,.84,shoreline);
 float lace=exp(-lacy*28.)*.21+exp(-abs(speck-.51)*36.)*.131;
 float breaker=S(.597,.756,wash+.62*shelf+.35*veil+.051*body+.05*lace)*ocean*reach;
 float hiss=S(.55,.749,wash+.25*bank+.44*ga(shoreline*4.1)+lace*.43);
 float web=S(.958,1.261,wash+lace*.96+.68*veil+.42*bank);
 float amount=max(breaker,hiss*(1.-S(.28,3.72,shoreline)));
 amount=max(amount,web*ocean);
 float moving=ga((shoreline-.061)*16.3);
 amount=max(amount,moving);
 vec2 chop=.378*ripples.yz+.181*vec2(wind-.53,tissue-.45)+vec2(.69,.05)*shelf*sin(3.*crest);
 chop+=.188*vec2(detail-.5,speck-.53);
 vec3 n=normalize(vec3(-chop.x,1.,-chop.y));
 vec3 ref=reflect(dir,n);
 float highlight=max(0.,dot(ref,key));
 vec3 light=vec3(1.312,.919,.561);
 vec3 water=mix(vec3(.007,.121,.14),vec3(.001,.021,.048),S(4.,25.,shoreline+4.1*swell));
 water*=.49+1.44*breaking*breaking+.616*wind+1.46*max(.0,-chop.x)+1.3*shelf;
 water+=vec3(.093,.16,.24)*(.081+.82*pow(1.-sat(dot(n,-dir)),3.13));
 water+=light*(.067*pow(highlight,4.)+1.58*pow(highlight,73.)+16.71*pow(highlight,472.));
 water+=vec3(.00,.131,.112)*shelf*sat(-sin(crest));
 vec4 bubbles=textureLod(foamMap,(p+vec2(.23*wavelet,.071*speck))*.636,lod+.2);
 float white=S(.41,.89,wash+.092*detail+.12*tissue)+.16*bubbles.a;
 vec3 foam=mix(vec3(.083,.164,.22),vec3(.967,.821,.695),.29+.586*white);
 foam+=light*(.34*pow(max(.0,dot(n,key)),1.78)+.123*shelf+.21*speck+.06*grit);
 foam*=.304+.48*tissue+.46*detail+.41*(breaking-.5)+.157*ripples.y;
 foam+=vec3(.13,.14,.193)*wavelet;
 float halo=S(.2,.65,wash+.33*veil+.22*lace)*ocean;
 water+=vec3(.031,.086,.074)*halo;
 vec3 color=mix(sand*.78+water*.32+vec3(.08,.065,.062),water,S(.0,4.64,shoreline));
 float shade=ga((shoreline+.071)*24.);
 color=mix(color,foam,sat(amount));
 color*=.78+.22*S(0.,.195,shoreline);
 return mix(sand*(1.-.54*shade),color,S(-.034,.012,shoreline));
}
void main(){
 vec3 dir=cameraRay(uv);
 epoch=t-42.;
 vec3 c=film(dir);
 if(t<41.91){
    vec2 p=fixuv(uv);
    vec3 q=vec3((p+vec2(.1,.09))/(1.27+.62*(t-40.)),t*.57)*3.27;
    q.xy+=vec2(-.39,-.16)*epoch;
    float mass=fb(q+.47*V(q*2.7)+.63*V(q*5.3));
    float trail=fb(3.1*q+.62*V(5.*q)+.661*mass);
    float cell=.39*trail+.61*mass;
    vec3 ridge=textureLod(src,uv,0.).rgb;
    float sea=S(40.14,41.53,t+1.73*(cell-.46)+.362*p.y-.28*p.x);
    vec3 mist=vec3(.773,.702,.674)*(.52+.863*cell+.131*trail);
    float cloud=ga((t-40.937)*1.88)*sat(-.16+2.036*cell);
    c=mix(mix(ridge,c,sea),mist,cloud);
 }
 vec2 u=fixuv(uv);
 float light=ease(42.27,46.64);
 c*=mix(vec3(1.),vec3(.869,.792,.661)*(.978+.41*u.x+.236*u.y),light);
 frag=vec4(c,1.);
}


