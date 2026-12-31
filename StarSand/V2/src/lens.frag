uniform vec3 hero;
void main(){
 vec2 p=fixuv(uv);
 vec4 base=texture(src,uv);
 float z=base.a;
 float blur=sat((1.-ease(12.36,14.25))*(.019*abs(z-2.5)/max(z,.38)));
 if(z>24.)blur=.00048;
 blur=min(.047,blur);
 vec3 col=base.rgb;
 float sum=1.;
 if(blur>.00059){
  for(int i=0;i<23;i++){
   float a=2.4*float(i);
   float r=sqrt((float(i)+.5)/23.);
   vec2 delta=vec2(.5625*cos(a),sin(a))*r;
   vec4 tap=textureLod(src,uv+delta*blur,max(0.,log2(blur*res.y)-2.35));
   float weight=1.-.86*S(.8,2.3,tap.a-z);
   col+=tap.rgb*weight;
   sum+=weight;
  }
 }
 col/=sum;
 vec2 q=p-hero.xy;
 float v=ease(7.1,7.55);
 col+=v*vec3(1.,.34,.047)*(.24*exp(-length(q)/(.84*hero.z))+.046*exp(-length(q)*6.));
 col+=v*flare(q,vec3(.76,.59,.28),.37+3.3*hero.z);
 frag=vec4(col,1.);
}
