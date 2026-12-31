vec3 tonemap(vec3 col) {
 vec3 x=max(col,0.);
 vec3 ac=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);
 return pow(clamp(ac,0.,1.),vec3(.455));
}
void main(){
 vec2 p=fixuv(uv);
 vec2 d=p*dot(p,p)*.00135;
 float lod=t>4.09&&t<7.21?max(0.,textureLod(src,uv,0.).a):0.;
 vec3 c=vec3(textureLod(src,uv+d,lod).r,textureLod(src,uv,lod).g,textureLod(src,uv-d,lod).b);
 vec3 bloom=textureLod(soft,uv,1.).rgb*.3+textureLod(soft,uv,2.1).rgb*.25+textureLod(soft,uv,3.3).rgb*.23+textureLod(soft,uv,4.45).rgb*.24+textureLod(soft,uv,5.4).rgb*.19;
 c=c+.185*bloom;
 c*=1.-.42*dot(p,p);
 c=tonemap(c);
 c+=vec3(.012,.018,.027)*(1.-c);
 c+=.013*(h(gl_FragCoord.xy+fract(t*51.8)*211.)-.5);
 frag=vec4(sat(c),1.);
}
