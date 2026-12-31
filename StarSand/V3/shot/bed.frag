uniform float focus;
// Precalculate height over the area resolved into individual grains.
uniform mat3 view;
//BANK
void main(){
 vec2 p=(uv-.5)*.018;
 float raw=sandLevel(p)+.000263*noiseH(p);
 frag=vec4((raw-sandLevel(vec2(0.)))*1000.,N2(p*1700.),0.,1.);
}
