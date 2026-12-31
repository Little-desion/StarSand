#version 410 core
uniform float t,fl;
uniform mat3 view;
uniform vec3 eye;
in vec4 site,seed;
in vec3 loc,normal;
out vec3 world,n,v;
flat out vec4 mark;
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 float u=(site.z-t);
 float height=4.32*u-1.263*u*u;
 vec3 center=vec3(site.x+u*(1.609+.844*seed.y)-.468*u*u,height,site.y-.37*u+.573*u*seed.y);
 if(u>1.42 || u<-.172)center.y=-1.31;
 vec3 scale=vec3(.615+seed.w*.812,1.24,.747);
 v=loc*scale;
 n=normal/scale;
 vec3 p=v;
 float a=seed.z*6.28+u*(4.72*seed.w+.81);
 float b=seed.y*6.28-u*(2.111+seed.w);
 p.xy=R(a)*p.xy;n.xy=R(a)*n.xy;
 p.yz=R(b)*p.yz;n.yz=R(b)*n.yz;
 p.xz=R(b*1.641)*p.xz;n.xz=R(b*1.641)*n.xz;
 world=center+p*site.w*min(1.,max(.0,(1.42-u)*7.5));
 mark=seed;
 vec3 pos=view*(world-eye);
 gl_Position=vec4(pos.xy*vec2(1.125,2.)*fl,.9996*pos.z-.13,pos.z);
}

