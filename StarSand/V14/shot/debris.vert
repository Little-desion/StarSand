#version 410 core
uniform float t;
in vec3 location,normal;
in vec4 pos,extra;
out vec3 v,nr,point,eye;
out float amount,radius;
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 float spin=extra.z*t;
 float seed=extra.y;
 vec3 scale=vec3(1.18,extra.x,.91);
 v=location*scale;
 vec3 p=v;nr=normal/scale;
 p.xz=R(spin+seed)*p.xz;nr.xz=R(spin+seed)*nr.xz;
 p.yz=R(seed*.48-spin*.56)*p.yz;nr.yz=R(seed*.48-spin*.56)*nr.yz;
 p.xy=R(seed+.57*spin)*p.xy;nr.xy=R(seed+.57*spin)*nr.xy;
 point=pos.xyz+p*pos.w;
 eye=pos.xyz;
 amount=extra.w;radius=pos.w;
 v+=seed;
 gl_Position=vec4(point.xy*vec2(1.125,2.),point.z*.99998-.000009,point.z);
}
