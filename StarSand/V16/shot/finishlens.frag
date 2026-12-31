uniform float focus,blurAmount;
void main(){
 vec4 c=textureLod(src,uv,0.);
 float aperture=blurAmount;
 float b=aperture*min(2.,abs(1.-focus/max(.00001,c.a)));
 float lod=clamp(log2(max(.95,b*res.y*.185)),0.,4.85);
 vec2 aspect=vec2(.5625,1.);
 vec3 a=vec3(0.);
 float weight=0.;
 float off=6.2831853*h(gl_FragCoord.xy+.21);
 if(b>.00066){
   for(int i=0;i<30;i++){
     float n=float(i);
     float angle=n*2.399963+off;
     vec2 pt=uv+sqrt((n+.19)/30.)*aspect*vec2(cos(angle),sin(angle))*b;
     vec4 near=textureLod(src,pt,lod);
     float wt=.87+.13*near.g;
     wt*=1.-.72*S(1.,1.68,c.a/focus)*(1.-S(.25,1.39,near.a/focus));
     a+=min(near.rgb,vec3(24.))*wt;
     weight+=wt;
   }
   c.rgb=a/max(.001,weight);
 }
 frag=c;
}
