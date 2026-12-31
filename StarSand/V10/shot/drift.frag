//PLATE
//CARRY
void main(){
 vec2 p=fixuv(uv);
 vec2 local=(p-hero.xy)/hero.z;
 float inside=1.-ease(20.5,20.62);
 vec3 base;
 if(t<20.62)base=textureLod(tex,uv,0.).rgb;
 else base=remoteSky(.36);
 vec4 m=textureLod(src,uv,0.);
 float vis=ease(15.47,16.38);
 float r=length(local);
 float weak=1.-ease(16.3,19.3);
 vec3 emit=vec3(1.61,.79,.22)*vis*weak;
 base+=emit*(.29*exp(-r*.54)+.48*exp(-.66*r*r));
 base=combine(base,m,vis);
 frag=vec4(base,1.);
}
