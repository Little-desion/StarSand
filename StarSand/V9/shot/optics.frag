void main(){
 vec4 c=textureLod(src,uv,0.);
 float focus=mix(4.,1.36,ease(49.64,51.04))+1.24*ease(52.31,53.47)+4.6*ease(53.38,54.2)+19.*ease(54.13,56.23);
 float blur=min(.027,abs(focus/max(.001,c.a)-1.)*.012)*ease(49.3,50.31);
 blur*=1.-.761*ease(52.,54.14);
 float l=clamp(log2(blur*res.y*.213),0.,5.);
 vec3 v=textureLod(src,uv,l).rgb;
 float phase=h(gl_FragCoord.xy)*6.28;
 for(int i=0;i<18;i++){
     float a=phase+float(i)*2.399;
     vec2 u=uv+vec2(.5625,1.)*vec2(sin(a),cos(a))*sqrt((float(i)+.5)/18.)*blur;
     v+=textureLod(src,u,l).rgb;
 }
 frag=vec4(v/19.,1.);
}
