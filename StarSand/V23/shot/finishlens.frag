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
 // Symmetric depth taps cancel smooth slopes. Occlusion is local to creases.
 float f=(ease(74.94,76.3)*(1.-ease(91.76,93.11))+.96*ease(94.73,95.79));
 if(f>.001){
   float centre=c.a;
   float ambient=0.;
   float theta=2.39*h(gl_FragCoord.xy*.16);
   for(int j=0;j<13;j++){
      float u=(float(j)+.3)/13.;
      float dist=.0021+.028*u*u;
      vec2 d=dist*aspect*vec2(cos(theta),sin(theta));
      float layer=max(.0,log2(dist*res.y*.17));
      float l=textureLod(src,uv+d,layer).a;
      float r=textureLod(src,uv-d,layer).a;
      vec2 w=vec2(centre-l,centre-r)/(max(.0001,centre)*dist);
      vec2 a=w/sqrt(1.+w*w);
      ambient+=max(.0,a.x+a.y-.061)*(1.-S(3.5,15.,max(abs(w.x),abs(w.y))));
      theta+=2.4;
   }
   c.rgb*=exp(-ambient*.078*f*(1.-S(.003,.011,b)));
 }
 frag=c;
}
