uniform float orbit;
uniform vec3 hero;
uniform float burn;
vec3 remoteSky(float lod){return photograph(aux,uv,lod);}
float cover(float z){return 1.-S(150.,199.,z);}
vec3 combine(vec3 base,vec4 m,float alpha){
 return mix(base,m.rgb,alpha*cover(m.a));
}
