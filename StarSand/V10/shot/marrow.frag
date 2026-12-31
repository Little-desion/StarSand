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
 if(fade>0.0){
   float phase=floor(rush*.65);
   for(int i=11;i>=0;i--){
     float m=float(i)+phase;
     float dz=(m+1.12)/.65-rush;
     float r=sat(dz/1.85)*sat((18.-dz)/3.1);
     vec2 xz=dir.xy*dz/dir.z;
     xz=R(m*1.129+.073*bend)*xz+vec2(.095*cos(m*3.+bend),.12*sin(1.23*m-.63*bend));
     float u=max(abs(xz.x)*.83,abs(.33*xz.x+xz.y)*.89);
     float v=abs(.643*xz.x-.57*xz.y);
     float side=max(u,v);
     float fine=fb(vec3(xz*1.33,m*3.72));
     float face=side+(.41+1.35*broad)*fine+.33*sin(.84*m+2.21*xz.y)+.35*xz.x*sin(4.*m);
     float dist=face-(.42+.27*hash(m)+.75*broad+2.45*outp);
     float plane=S(-.11,.065,dist)*r;
     if(plane<.001)continue;
     float noise=N(vec3(xz*.78,m*4.3));
     vec3 rock=ore(vec3(xz*vec2(2.13,1.27),m*4.1+noise*.39));
     float h=ga(11.*dist)*.74+ga(84.*dist)*1.65;
     vec3 faceN=mix(vec3(.28,.69,.99),vec3(1.91,.948,.36),S(.22,.65,noise));
     vec3 color=(rock*(.25+.9*noise)+faceN*h)*(.51+noise*.57)*(.45+.81*fine);
     l=mix(l,color,plane*.65);mist+=plane*.22;
   }
 }
 base=base*exp(-mist)+l*fade*.68;
 float fog=fb(vec3(p*3.2+1.,rush*.25)+.7*V(vec3(p*3.,8.)));
 vec3 band=mix(vec3(1.52,.64,.143),vec3(.21,.51,1.23),broad);
 base+=band*max(.0,fog-.36)*(.042+.32*ga((rad-.4)*3.))*mix(1.,.54,outp);
 vec3 glow=vec3(1.48,.596,.166)*(.07+.81*(1.-broad));
 base+=glow*(.025/(rad*rad+.014)+1.18*exp(-rad*9.))*(.59+1.41*fog);
 base+=vec3(.11,.076,.044)*exp(-abs(q.y+.25*q.x)*16.);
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
 if(t<14.22){
    vec3 lid=textureLod(src,uv,0.).rgb;
    float a=ease(12.58,14.2);
    float travel=ga((ti-.28)*3.2);
    vec3 cloud=vec3(q*(2.3-1.1*a),3.9+.64*ti);
    float fleck=fb(cloud+.34*V(cloud*4.));
    float pore=rad*.81+.19+(.55-fleck)*.57;
    float heat=S(pore-.155,pore+.228,a*1.65);
    vec3 glint=vec3(1.6,.736,.218)*ga((pore-1.39*a)*8.)*travel*(.38+1.78*fleck);
    lid+=glow*travel*(.23+.71*fleck)*exp(-rad*2.2);
    c=mix(lid,c,mix(heat,1.,ease(13.83,14.2)))+glint;
 }
 frag=vec4(c,1.);
}


