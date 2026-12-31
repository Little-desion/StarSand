#version 410 core
in vec3 pos,norm;
in vec2 param;
uniform vec3 eye;
uniform mat3 view;
uniform float fl;
uniform vec2 frame;
out vec3 delta,normal;
out vec2 coords;
out float z;
void main(){
 delta=pos-eye;
 normal=norm;coords=param;
 vec3 p=view*delta;
 z=p.z;
 gl_Position=vec4((p.xy*fl+frame*p.z)*vec2(1.125,2.),.999*p.z-.12,p.z);
}
