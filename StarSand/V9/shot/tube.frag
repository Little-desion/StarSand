vec3 chamber(vec2 p){
 float u=t-64.27;
 float speed=u*1.47+.261*u*u;
 float k=ease(64.73,68.09);
 vec3 tint=mix(vec3(.873,.501,.226),vec3(1.43,.329,.046),k);
 vec3 sky=textureLod(aux,uv,1.91*(1.-k)).rgb;
 vec2 v=p+vec2(.044*sin(u*1.69),.048*sin(1.38*u+.79))*(1.-k);
 float a=atan(v.y,v.x)+.23*u;
 float rad=length(v);
 float L=1.188/max(.019,rad);
 float z=L+speed;
 float x=fract(z);
 float ring=ga((x-.312)*9.518);
 float rib=ga((x-.354)*43.)+.54*ga((x-.44)*89.);
 float knurl=.557+.413*sin(243.*a+.17*z);
 float marks=S(.80,.913,sin(a*31.))*S(.311,.419,x)*S(.0,.361,.7-x);
 float slit=ga((fract(12.*a/TAU)-.5)*72.);
 float direction=(.069+.636*pow(sat(cos(a+2.61)),5.))+.215*ga((cos(a*.0+a+.621)-.527)*13.);
 float edge=pow(.499+.5*sin(18.8496*x),13.); 
 float v0=fb2(vec2(a*34.,z*7.87));
 vec3 wall=vec3(.004,.007,.011)+vec3(.013,.019,.034)*(.11+knurl+1.15*v0);
 vec3 color=tint*direction*(.031+1.23*ring+rib*2.91+.28*edge+.051*x);
 wall+=color*(.46+.882*v0+.113*knurl);
 wall+=tint*marks*(.37+.17*knurl)+vec3(.091,.101,.175)*slit;
 wall+=tint*(.096+.66*sq(.46+.46*sin(a*4.+.47)))*exp(-8.1*rad);
 float hatch=11.5-speed;
 float rim=1.188/max(.17,hatch);
 float border=rad-rim;
 float edgewidth=.016+.014*rim;
 float flange=ga((border-.011)*26./max(.33,rim))+.55*ga((border-.061)*58.);
 wall+=vec3(.98,.372,.084)*flange*(.371+1.16*direction);
 wall+=vec3(.837,.213,.03)*exp(-abs(border)*15.)*(.39+.743*k);
 float stay=1.-S(-.003,.002,border);
 return mix(wall,sky,stay)+vec3(.898,.271,.056)*(.111+.36*k)*ga(rad*4.4)*(1.-ease(67.41,68.51));
}
void main(){
 vec2 p=fixuv(uv);
 vec3 c=textureLod(aux,uv,.0).rgb;
 if(t<68.73)c=chamber(p);
 if(t<65.373){
    vec2 center=vec2(.011,-.006);
    float rad=length(p-center);
    float a=atan(p.y,p.x);
    float r=.215+.167*ease(61.3,64.74);
    float disc=rad-r;
    vec3 old=textureLod(src,uv,.0).rgb;
    float start=ease(62.93,64.14);
    float metal=ga(disc*86.)+.436*ga((disc-.014)*128.);
    float spark=ga((sin(a+.44)*.5-.38*(t-63.64))*9.);
    float exposure=ga((t-64.255)*3.68);
    float area=ease(63.41,64.703)*S(-.011,.009,disc);
    old+=vec3(.437,.62,.981)*metal*start*(.072+1.64*spark);
    old=mix(old,c,area);
    float travel=length(p+vec2(.17,.034));
    float wipe=S(64.097,64.559,t-.191*travel);
    wipe=max(wipe,ease(64.24,64.71));
    c=mix(old,c,wipe);
    c+=vec3(1.281,.614,.179)*exposure*(.064+1.63*ga(travel*8.)+.87*ga(travel*4.)+.85*metal*start+ga((p.y+.03)*122.)*exp(-abs(p.x+.17)*6.33));
 }
 frag=vec4(c,1.);
}

