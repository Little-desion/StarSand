void main(){
 vec3 ground=textureLod(src,uv,.0).rgb;
 vec4 b=vec4(0.);
 float angle=h(gl_FragCoord.xy)*6.283;
 float r0=.026+.016*ga((t-5.46)*3.);
 float lod=log2(max(1.,res.y*r0*.281));
 float weight=0.;
 for(int i=0;i<28;i++){
   float w=(float(i)+.48)/28.;
   float angle0=angle+2.399963*float(i);
   vec2 duv=vec2(.5625*cos(angle0),sin(angle0))*sqrt(w)*r0;
   float k=1.12-.42*w;
   b+=textureLod(aux,uv+duv,lod)*k;
   weight+=k;
 }
 b/=weight;
 frag=vec4(ground*(1.-b.a)+b.rgb,1.);
}
