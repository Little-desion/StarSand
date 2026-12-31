// The same lithographic coordinates are used in reflection, the descending shot, and at ground level.
float lane(float d,float w,float width0){
  float x=abs(fract(d+.5)-.5);
  float aa=max(.000032,.61*width0);
  float v=1.-smoothstep(w-aa,w+aa,x);
  return mix(v,2.*w,S(.26,.97,width0));
}
float grooves(vec2 d,float w,vec2 aa){
  vec2 k=abs(fract(d+.5)-.5);
  vec2 v=(1.-smoothstep(w-.65*aa,w+.65*aa,k))*(1.-S(.26,1.14,aa));
  return max(v.x,v.y);
}
vec3 maskwork(vec2 p,vec3 base,vec3 sheen,float shift){
    vec2 size=vec2(73.2,95.1);
    vec2 local=p/size+vec2(.5,.5);
    vec2 fp=max(fwidth(local),vec2(.00000001));
    vec2 pitch=local*vec2(6.,8.);
    vec2 cell=fract(pitch);
    vec2 Q=abs(fract(local)-.5);
    vec2 g=fp*vec2(6.,8.);
    float a=length(g);
    float h0=h(floor(local));
    float seed=h(floor(pitch)*.687+.14);
    float has=1.-S(.39,1.2,a);
    float seam=grooves(local,.009,fp);
    float rim=grooves(local+.017,.0031,fp)+grooves(local-.017,.0031,fp);
    float detail=lane(cell.x*14.,.123,g.x*14.)*lane(cell.y*4.,.056,g.y*4.);
    vec2 z=cell;
    float repeat0=lane(z.y*7.,.12,g.y*7.);
    float density=lane(z.x*11.,.319,g.x*11.);
    float run=lane(cell.y*2.,.036,g.y*2.);
    float edge=grooves(pitch,.024,g);
    float via=grooves(pitch-.111,.022,g)*grooves(pitch*vec2(6.,8.),.219,g*vec2(6.,8.));
    float pad=lane(local.x*34.,.276,34.*fp.x)*lane(local.y+.042,.015,fp.y);
    pad+=lane(local.y*43.,.31,43.*fp.y)*lane(local.x-.04,.016,fp.x);
    float cluster=S(.331,.619,seed);
    float pattern=has*(density*(.103+.07*cluster)+.191*repeat0+.371*run+.446*detail+.416*via);
    float cover=S(.056,.105,max(Q.x,Q.y));
    float irid=pow(.5+.5*cos(2.33*shift+3.*h0),4.);
    vec3 chromium=vec3(.085,.184,.279)+.071*sheen;
    vec3 polish=base*(.74+.39*h0);
    polish*=1.+has*(seed-.45)*.397;
    polish*=.89+.196*pattern;
    polish+=vec3(.017,.153,.214)*has*edge*(.416+1.24*irid);
    polish+=mix(vec3(.041,.037,.031),vec3(.141,.092,.054),h0)*pattern;
    polish+=vec3(.394,.241,.139)*pad*has;
    polish*=1.-.46*seam;
    polish+=chromium*(.68*rim+.214*seam);
    float path=ga(p.x*.97);
    float pair=ga((abs(p.x)-.246)*14.);
    float wires=lane(abs(p.x-.583)*6.944,.171,6.944*fp.x*size.x);
    float bus=ga((abs(p.x)-2.7)*.29)*(.41*path+.28*pair+.27*wires)*(1.-S(.012,.068,fp.x));
    return polish+bus*vec3(.278,.181,.076);
}
