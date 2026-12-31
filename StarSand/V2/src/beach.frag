// Only the very distant surf and a few soft, refracted points in the sky.
uniform vec3 eye;
uniform mat3 view;
uniform float fl,focus;
uniform vec2 frame;
void main(){
 vec2 p=fixuv(uv);
 vec3 ray=normalize(transpose(view)*vec3(p-frame,fl));
 vec3 sun=normalize(vec3(.692,.44,.483));
 float bright=max(.0,dot(sun,ray));
 float sky=ray.y;
 vec3 bg=vec3(.007,.013,.027);
 bg+=vec3(.006,.028,.049)*S(-.22,.21,sky);
 bg+=vec3(.91,.286,.076)*(.36*pow(bright,7.)+.82*pow(bright,36.));
 bg+=vec3(.98,.68,.34)*6.*pow(bright,240.);
 float dist=focus+54.;
 vec2 wave=vec2(atan(ray.x,ray.z)+t*.073,ray.y);
 float horiz=ga((sky+.059)*9.);
 bg+=vec3(.018,.076,.11)*horiz*(.78+.59*fb2(wave*vec2(9,31)));
 for(int j=0;j<3;j++){
  vec2 drift=wave*vec2(16.+9.*float(j),18.+8.*float(j))+float(j)*117.;
  vec2 tile=floor(drift);
  vec3 v=textureLod(field,(tile+.5)/1024.,0.).rgb;
  float l=length(fract(drift)-.5+(v.xy-.5)*.41);
  float occ=ga((sky+.014)*12.)*S(.3,.96,v.z);
  bg+=mix(vec3(.14,.42,.61),vec3(.91,.57,.21),bright)*occ*(1.-S(.11,.32,l))*.21;
 }
 vec2 ground=(eye.xz+ray.xz*(-1.4-eye.y)/min(-.001,ray.y));
 vec3 base=vec3(.021,.011,.006)*(.27+N2(ground*5.));
 if(sky<0. && eye.y>-.92){
   float z=(-1.12-eye.y)/ray.y;
   dist=mix(dist,min(89.,z*.951),1.-S(30.,45.,z));
   bg=mix(bg,base,1.-S(25.,46.,z));
 }
 frag=vec4(bg,dist);
}
