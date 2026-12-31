uniform float focus,iris,flight;
float radius(float z) {
 float a=mix(.009,.054,S(.32,1.41,focus));
 float k=ease(5.13,5.39)*(1.-ease(7.93,8.94));
 a+=.005*k*(1.-S(.32,.62,z/focus));
 float physical=iris*abs(1.-focus/max(.001,z));
 float limit=mix(.048,.036,S(5.22,7.,flight));
 return min(limit,physical);
}
void main(){
 vec4 sample0=textureLod(src,uv,0.);
 float z=sample0.a;
 float u=radius(z);
 float lod=clamp(log2(u*res.y*.17),0.,4.);
 vec3 c=textureLod(src,uv,lod).rgb;
 float total=1.;
 float angle=6.283*h(gl_FragCoord.xy*.662+fract(t*27.64));
 vec2 off=vec2(.5625,1.);
 if(u>.00062){
    for(int i=0;i<37;i++){
      float n=float(i);
      float a=2.399962*n+angle;
      float r=sqrt((n+.42)/37.);
      vec2 q=uv+u*r*off*vec2(cos(a),sin(a));
      vec4 s=textureLod(src,q,lod);
      float w=1.-.49*S(.79,.99,r);
      if(z>focus)w*=.03+.97*S(.72,1.06,s.a/focus);
      c+=s.rgb*w;total+=w;
    }
 }
 c/=total;
 vec3 spill=vec3(0.);
 float tc=0.;
 for(int i=0;i<21;i++){
   float r=(float(i)+.5)/21.;
   float a=2.4*float(i)+angle;
   float step0=mix(.048,.036,S(5.22,7.,flight))*r;
   vec4 sample1=textureLod(src,uv+step0*off*vec2(cos(a),sin(a)),clamp(log2(res.y*.184*step0),.0,4.));
   float old=textureLod(src,uv+step0*off*vec2(cos(a),sin(a)),0.).a;
   float coc=old<focus?radius(old):0.;
   float wt=(1.-S(.56,.89,old/z))*S(.81,1.21,coc/step0);
   spill+=sample1.rgb*wt;tc+=wt;
 }
 c=mix(c,spill/max(.0001,tc),min(.94,tc*.100));
 float window=S(5.0,5.41,flight)*(1.-S(6.54,7.465,flight));
 float support=mix(1., max(.01,1.-u*23.4),window);
 frag=vec4(c,support);
}




