uniform float focus;
void main(){
 vec4 center=textureLod(src,uv,0.);
 float z=center.a;
 float prog=ease(17.13,19.99);
 float b=clamp(abs(1.-focus/z),0.,3.);
 float radius=b*(.001+.011*ease(10.23,13.56)+.028*ease(13.35,17.38))*ease(9.41,12.1);
 radius=min(.056,radius);
 radius*=1.-.37*ease(17.85,19.78);
 radius=min(radius,.038-.018*prog);
 radius*=1.-ease(19.89,22.83);
 float limit=max(0.,log2(radius*res.y*.207));
 vec3 c=textureLod(src,uv,limit).rgb;
 float total=1.;
 if(radius>.00064){
   float a0=6.283*h(gl_FragCoord.xy*.662);
   for(int i=0;i<31;i++){
    float u=float(i);
    float a=2.399962*u+a0;
    float r=sqrt((u+.42)/31.);
    vec2 q=uv+radius*r*vec2(.5625*cos(a),sin(a));
    vec4 s=textureLod(src,q,limit);
    float w=1.-.72*S(.74,.93,r);
    if(z>focus)w*=.05+.95*S(.74,1.16,s.a/focus);
    c+=s.rgb*w;total+=w;
   }
 }
 c/=total;
 if(t>13.8){
    float diaph=ease(13.8,16.27);
    vec3 spill=vec3(0.);
    float tc=0.;
    float phi=h(gl_FragCoord.xy)*TAU;
    for(int i=0;i<19;i++){
        float r=(float(i)+.5)/19.;
        float a=2.4*float(i)+phi;
        float step0=(.036-.015*prog)*r*diaph;
        vec4 sample0=textureLod(src,uv+step0*vec2(.5625*cos(a),sin(a)),clamp(log2(res.y*.193*step0),.0,4.2));
        float old=sample0.a;
        float coc=clamp((focus/old-1.)*.041*(1.-.37*prog),.0,.039)*(1.-.84*ease(19.89,22.18));
        float wt=(1.-S(.5,.875,old/z))*S(.74,1.27,coc/max(.00001,step0));
        spill+=sample0.rgb*wt;tc+=wt;
    }
    c=mix(c,spill/max(.0001,tc),min(.86,tc*.095)*diaph*(1.-ease(19.89,22.83)));
 }
 frag=vec4(c,1.);
}
