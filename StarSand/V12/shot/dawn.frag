//PLATE
uniform float glide;
uniform vec2 sunXY;
vec3 ore(vec3 p){
 vec3 q=(vec3(.14,-.21,.03)+p*.62);
 float y=fb(q);
 vec3 n=V(q*.57)+V(q*1.42)*.184;
 float layer=fb(vec3(q.x+q.y*.48,q.y*3.91,.83*q.z)+.8*n);
 float sharp=abs(.52-layer);
 float lens=ga(sharp*36.)*.9+.34*ga(sharp*14.);
 float luster=fb(5.2*q+1.61*n);
 vec3 c=mix(vec3(.047,.026,.023),vec3(.39,.178,.075),S(.35,.67,y));
 c+=mix(vec3(.35,.134,.041),vec3(.40,.79,1.29),S(.342,.712,y))*lens*(.17+2.1*luster*luster);
 c*=.54+1.32*luster*luster;
 return c;
}
void main(){
 vec2 p=fixuv(uv);float ti=t-13.15;
 float broad=ease(13.05,15.54);
 float outp=ease(16.8,19.44);
 float sailing=ease(18.64,20.58);
 float rush=glide;
 vec2 middle=sunXY;
 vec2 q=p-middle;
 float rad=length(q);
 vec3 dir=normalize(vec3(q,1.41));
 float bend=.19*ti;
 vec3 origin=vec3(.32*sin(bend),.14*sin(ti),rush);
 vec3 tint=vec3(.0);
 float mist=0.;
 float fade=1.-ease(13.91,16.48);
 vec3 base=mix(vec3(.086,.038,.019),vec3(.0032,.007,.022),broad);
 vec3 l=vec3(.0);
 base=base*exp(-mist)+l*fade*.68;
 float fog=fb(vec3(p*3.2+1.,rush*.25)+.7*V(vec3(p*3.,8.)));
 vec3 band=mix(vec3(1.52,.64,.143),vec3(.21,.51,1.23),broad);
 base+=band*max(.0,fog-.36)*(.042+.32*ga((rad-.4)*3.))*mix(1.,.54,outp);
 vec3 glow=vec3(1.48,.596,.166)*(.07+.81*(1.-broad));
 base+=ease(16.44,18.04)*glow*(.025/(rad*rad+.014)+1.18*exp(-rad*9.))*(.59+1.41*fog);
 base+=vec3(.11,.076,.044)*exp(-abs(q.y+.25*q.x)*16.)*ease(17.17,18.12);
 if(outp>.0){
    float y=q.y*cos(.57)-q.x*.38+.11*(fog-.55);
    float d=length(vec2(q.x,.97*y));
    float cloud=fb(vec3(q.x*6.,14.*y,.34*rush)+V(vec3(4.*q,.15*rush)));
    base+=outp*vec3(2.6,1.22,.41)*(.28*ga(8.*y)+.34*ga(19.*y))*pow(.17+cloud,3.)*exp(-1.23*d);
    base+=vec3(1.64,.871,.32)*outp*(.016/(rad*rad+.0029)+1.4*exp(-rad*5.7));
 }
 vec3 c=base;
 if(sailing>.0){
    vec3 real=photograph(aux,uv,(1.-sailing)*3.);
    c=mix(base,real,S(.0,1.,sailing+(fog-.5)*1.33*sailing*(1.-sailing)));
 }
 c+=vec3(.381,.171,.057)*exp(-abs(p.y-.31*p.x)*7.)*(.75+.25*p.x)*ease(14.85,16.2)*(1.-ease(17.2,18.45));
 frag=vec4(c,1.);
}




