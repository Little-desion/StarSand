uniform float focus;
uniform vec2 frame;
uniform float fl;
float coc(float z){
 float d=focus;
 float focusZ=d-mix(.90,.148,ease(3.41,4.92))-.84*ease(6.,7.32);
 focusZ=clamp(focusZ,.56,30.);
 float ap=.073+.264*ease(2.19,4.67)-.305*ease(5.42,7.23);
 ap*=mix(ease(1.72,2.27),ease(2.37,3.14),1.-S(d+.07,d+1.,z))*(1.-.7*ease(7.25,8.03));
 return max(-.069,min(.065,ap*(z-focusZ)/max(z*focusZ,.001)));
}
void main(){
 vec2 p=fixuv(uv);
 vec4 inn=textureLod(src,uv,0.);
 float cc=coc(inn.a);
 float radius=max(.00032,abs(cc));
 float l=clamp(log2(radius*res.y*.23),0.,6.);
 vec3 r=textureLod(src,uv,l).rgb;
 float sw=1.;
 if(radius>.00055){
   float off=h(gl_FragCoord.xy)*6.283;
   for(int j=0;j<34;j++){
    float a=float(j)*2.39996+off;
    float s=sqrt((float(j)+.64)/34.);
    vec2 q=uv+radius*s*vec2(.5625*cos(a),sin(a));
    vec4 tap=textureLod(src,q,l);
    float b=coc(tap.a);
    float w=max(0.,1.-S(.39,.91,s)*.56);
    if(cc>0.)w*=.07+.93*S(.03,.64,b/radius);
    r+=tap.rgb*w;
    sw+=w;
   }
 }
 r/=sw;
 vec2 delta=(p-frame);
 float af=length(delta);
 float f=ease(3.,4.31)*(1.-ease(6.63,7.36));
 float back=ga((t-5.24)/.91);
 r+=vec3(1.,.47,.147)*(.05*exp(-af*19.)+.00095/(af*af+.003))*f;
 r+=flare(delta,vec3(.46,.28,.087),.245)*back;
 frag=vec4(r,inn.a);
}
