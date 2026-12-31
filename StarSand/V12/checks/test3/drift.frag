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
 float vis=ease(14.82,15.92);
 float r=length(local);
 float weak=1.-ease(16.3,19.3);
 vec3 emit=vec3(1.61,.79,.22)*vis*weak*ease(17.37,18.51);
 float localphase=ease(14.86,15.86)*(1.-ease(17.18,18.56));
  float rim=ga((r-.893)*11.);
 vec3 pick=m.rgb;
 float key=.06+.94*sat(dot(normalize(local+.0001),vec2(.886,.465)));
 m.rgb=mix(m.rgb,pick*(.12+.34*key)+vec3(.83,.446,.161)*key*rim*.7,localphase);
 base+=vec3(.416,.203,.095)*exp(-abs(p.y-.31*p.x)*7.)*(.75+.25*p.x)*localphase;
 base+=emit*(.29*exp(-r*.54)+.48*exp(-.66*r*r));
 base=combine(base,m,vis);
 frag=vec4(base,1.);
}



