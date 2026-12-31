uniform float focus;
void main(){
 vec4 center=textureLod(src,uv,0.);
 float z=center.a;
 float prog=ease(10.73,16.91);
 float b=clamp(abs(1.-focus/z),0.,3.);
 float radius=b*(.001+.011*ease(10.23,13.56)+.028*ease(13.35,17.38))*ease(9.41,12.1);
 radius=min(.056,radius);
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
 frag=vec4(c,1.);
}
