float feather(float d,float rad,float aa) {
    return 1.-S(rad-aa,rad+aa,d);
}
float bevelplate(vec2 p,vec2 r,float rad,float aa) {
    vec2 d=abs(p)-r+rad;
    return 1.-S(-aa,aa,length(max(vec2(0),d))+min(max(d.x,d.y),0.)-rad);
}
float honeycomb(vec2 u) {
    vec2 fp=fwidth(u);
    vec2 size=vec2(1.73205,1.);
    vec2 a=mod(u,size)-size*.5;
    vec2 b=mod(u+size*.5,size)-size*.5;
    vec2 d=abs(dot(a,a)<dot(b,b)?a:b);
    float r=max(.866*d.x+.5*d.y,d.y);
    float mask=feather(r,.384,.033+.5*length(fp));
    return mix(mask,.592,S(.21,1.34,length(fp)));
}
vec3 bladePanel(vec2 p,float num,vec3 hue,vec3 casing,float bright,float spark,float live,float seed0){
    vec2 c=p*.5+.5;
    vec2 q=(c-vec2(.035,.055))/vec2(.619,.891);
    float span=step(.0,q.x)*step(q.x,1.)*step(.0,q.y)*step(q.y,1.);
    q*=vec2(6.,3.);
    vec2 fp=fwidth(q);
    vec2 f=fract(q)-.5;
    vec2 id=floor(q);
    float seed=h(id+vec2(179.3*num,seed0*642.56));
    float w=clamp(.43*length(fp),.019,.229);
    float holes=honeycomb(p*vec2(29.,11.));
    vec3 base=(.0021+.61*casing)*(1.-.72*holes);
    float outline=bevelplate(f,vec2(.477,.464),.106,w);
    float inner=bevelplate(f,vec2(.426,.387),.113,w);
    float catch0=bevelplate(f+vec2(.023,.042),vec2(.339,.297),.068,w);
    float dent=bevelplate(f+vec2(.039,.114),vec2(.264,.139),.053,w);
    vec3 steel=vec3(.052,.089,.124);
    vec3 face=vec3(.003,.007,.013);
    face+=steel*(.078+.52*seed)*max(0.,outline-.87*inner);
    face+=casing*catch0*(.463+.613*seed)*(1.-.837*dent);
    face+=ICE*.072*ga((f.y+.33)*18.)*catch0;
    float relay=ga((f.x-.285)*8.5)*ga((f.y-.139)*9.6);
    float emitter=bevelplate(f-vec2(-.26,.16),vec2(.075,.091),.063,w);
    float vent=lane(4.*f.x,.31,fp.x*4.)*catch0;
    face+=vec3(.037,.059,.067)*(.38+.39*seed)*(1.-vent)*inner;
    face*=1.-.84*dent;
    float bar=bevelplate(f-vec2(-.027,.156),vec2(.137,.064),.04,w);
    float toggle=S(.22,.72,sin(seed*39.2+(.66+seed)*6.21*t)*.451+.54);
    vec3 diode=mix(hue,HONEY,S(.855,.898,seed));
    float key=.17+.74*toggle+.49*live;
    float power=(.483+.99*bright+1.791*spark+.437*live);
    float fill=(.196+.8*key)*power*S(.115,.274,seed);
    float active0=(.827+1.12*seed)*(1.-.486*step(.817,seed));
    face+=diode*(.721*bar+2.9*relay+.86*emitter)*fill*active0;
    face+=vec3(.096,.261,.278)*.281*relay;
    face+=diode*ga((f.y-.169)*4.6)*fill*.121;
    float far=S(.45,1.47,length(fp));
    face=mix(face,vec3(.013,.036,.044)+hue*.077*power,far);
    base=mix(base,face,span);
    float port=bevelplate(p-vec2(.747,.0),vec2(.18,.745),.007,w);
    base+=.034*ICE*port*(1.-.92*holes);
    base+=.17*CYAN*ga((p.x-.866)*57.)*(.39+.39*live);
    return base;
}
vec3 turbine(vec2 p,vec3 steel,vec3 hue,float power,float id){
    float d=length(p);
    float a=atan(p.x,p.y);
    float w=max(.012,.61*length(fwidth(p)));
    float vent=feather(d,.918,w);
    float vane=.5+.5*sin((a+d*d*.794)*9.+t*8.+id*301.);
    float disc=feather(d,.71,w)-feather(d,.265,w);
    vec3 c=steel*.36+vec3(.008,.019,.023);
    vec3 black=vec3(.002,.006,.011);
    vec3 rotor=black+disc*(.13+.37*vane)*steel;
    rotor+=ICE*(ga((d-.872)*44.)*.094+ga((d-.239)*58.)*.067)*(.43+.57*max(.0,-sin(a)));
    rotor+=.48*steel*feather(d,.232,w);
    vec2 g=R(.612)*p;
    float guard=lane(d*4.31,.047,w*4.31)*.39+lane(g.x*.786,.029,w)*.67+lane(g.y*.786,.029,w)*.67;
    rotor+=steel*guard;
    float spokes=lane(8.1*d,.058,w*7.7);
    rotor+=vec3(.034,.056,.066)*spokes*disc;
    rotor*=.467+.542*feather(abs(d-.581),.334,.037);
    rotor+=ICE*.094*feather(abs(d-.903),.012,w)+ICE*.466*feather(d,.039,w);
    rotor+=vec3(.016,.057,.096)*feather(d,.206,w);
    c=mix(c,rotor,vent);
    float pin=length(abs(p)-.795);
    c+=ICE*.113*(feather(pin,.084,w)-.792*feather(pin,.039,w));
    c+=hue*power*.476*feather(abs(d-.801),.019,w)*S(-.69,-.54,cos(a));
    return c;
}
float lcd(vec2 p, int n){
    int mask=int[10](63,6,91,79,102,109,125,7,127,111)[n];
    int h=p.y<-.49 ? 3:(p.y>.49?0:6);
    int v=p.x<0.?(p.y>0.?5:4):(p.y>0.?1:2);
    float a=abs(p.y)-.5;
    float bar0=bevelplate(vec2(p.x,abs(a)-.48),vec2(.357,.052),.029,.028);
    float side=bevelplate(vec2(abs(p.x)-.393,a),vec2(.053,.371),.026,.027);
    return float((mask>>h)&1)*bar0+float((mask>>v)&1)*side;
}

