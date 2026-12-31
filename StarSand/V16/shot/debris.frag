#version 410 core
uniform sampler3D dust;
uniform vec2 core;
uniform float t;
in vec3 v,nr,point,eye;
in float amount,radius;
out vec4 frag;
vec3 V(vec3 p){return textureLod(dust,p/128.,0.).rgb-.5;}
void main(){
 gl_FragDepth=point.z/(point.z+.037);
 vec3 dir=normalize(point);
 vec3 l=normalize(vec3(core-point.xy/point.z,.409));
 vec3 stone=V(4.1*v);
 vec3 fine=V(39.*v+.8*stone);
 vec3 n0=normalize(nr);
 vec3 n=normalize(n0+.41*V(14.*v)+.36*fine+.17*V(98.*v));
 float glint=pow(max(0.,dot(reflect(dir,n),l)),21.);
 float rim=pow(max(.0,1.-abs(dot(n0,dir))),2.7);
 float facing=max(0.,dot(l,n));
 float fog=smoothstep(1.6,6.,point.z);
 float small=1.-smoothstep(.00019,.006,radius);
 float surface=.64+.46*stone.r+.69*fine.x;
 vec3 c=vec3(.004,.006,.009)*surface;
 c+=vec3(.024,.030,.045)*surface*max(.0,dot(n,vec3(-.36,.76,-.49)));
 c+=vec3(1.28,.568,.189)*pow(facing,1.8)*surface*(.46+.85*rim);
 c+=vec3(.87,.55,.231)*glint*surface*1.6+vec3(.113,.074,.044)*pow(facing,.38)*rim;
 c+=vec3(.169,.081,.034)*fog*.39;
 c+=vec3(.723,.484,.276)*pow(facing,3.)*(small+.16);
 frag=vec4(c,amount*(1.-.49*fog));
}
