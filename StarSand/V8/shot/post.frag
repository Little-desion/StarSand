vec3 tonemap(vec3 c) {
 // roll highlights off into warm white, holding texture well past one.
 vec3 x=max(c-vec3(.00085,.00083,.00071),0.);
 vec3 ac=x*(1.92*x+.14)/(x*(1.96*x+.55)+.194);
 vec3 g=pow(max(ac,0.),vec3(.463));
 return g;
}
void main() {
 vec2 p=fixuv(uv);
 vec2 d=p*dot(p,p)*.00051;
 vec3 c=vec3(textureLod(src,uv+d,0.).r,textureLod(src,uv,0.).g,textureLod(src,uv-d,0.).b);
 vec3 bloom=textureLod(soft,uv,1.1).rgb*.36+textureLod(soft,uv,2.7).rgb*.29+textureLod(soft,uv,4.12).rgb*.28+textureLod(soft,uv,5.6).rgb*.3+textureLod(soft,uv,6.55).rgb*.14;
 c+=mix(.16,.064,ease(5.1,8.))*bloom;
 c*=1.-.406*dot(p,p);
 c=tonemap(c);
 c=c*vec3(1.,.992,.985)+vec3(.01,.014,.022)*(1.-c);
 float v=h(gl_FragCoord.xy+fract(t*33.72)*123.74)-.5;
 c+=v*(.014+.012*c.g);
 frag=vec4(sat(c),1.);
}
