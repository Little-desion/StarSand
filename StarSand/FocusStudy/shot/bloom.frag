void main(){
 vec3 v=textureLod(src,uv,1.).rgb;
 frag=vec4(clamp(v-.22,0.,7.),1.);
}
