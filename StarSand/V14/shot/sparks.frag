#version 410 core
in vec2 v;
flat in float glow;
out vec4 frag;
void main(){frag=vec4(6.2,2.69,.551,glow*exp(-dot(v,v)*3.1));}
