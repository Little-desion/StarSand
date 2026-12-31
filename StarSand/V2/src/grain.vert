#version 410 core
in vec3 point,vn;
in vec4 hub,shape,shade;
uniform float fl,t;
uniform vec2 frame;
uniform mat3 view;
uniform vec3 eye;
out vec3 world,normal,rel;
out float distanceV;
flat out vec4 palette;
flat out vec4 basis;
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 rotate3(vec3 p){
 p.xz=R(shape.z)*p.xz;
 p.xy=R(shape.w)*p.xy;
 return p;
}
void main(){
 vec3 axis=vec3(shape.xy,1.);
 vec3 delta=rotate3(point*axis)*hub.w;
 world=hub.xyz+delta;
 vec3 v=view*(world-eye);
 normal=rotate3(vn/axis);
 rel=point;
 palette=shade;
 basis=hub;
 distanceV=v.z;
 gl_Position=vec4((fl*v.xy+frame*v.z)*vec2(1.125,2.),.999*v.z-.12,v.z);
}
