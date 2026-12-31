#version 410 core
in vec2 local;
flat in vec3 color;
flat in float extent;
out vec4 frag;
void main(){
 vec2 v=vec2(max(0.,abs(local.x)-extent),local.y);
 float d=dot(v,v);
 float c=exp(-d*4.8)+.12*exp(-d*.78);
 frag=vec4(color*c*(.86+.54*local.x/(extent+2.3)),0.);
}
