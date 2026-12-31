#version 410 core
in vec3 stone;
in vec4 world;
in vec4 turn;
uniform float t;
out vec3 pos;
out vec3 texPos;
out float strength;
uniform sampler3D dust;
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 vec3 l=stone;
 float seed=turn.w;
 float shape=textureLod(dust,(stone*1.62+seed)/128.,0.).x*.32+textureLod(dust,(stone*5.8-seed)/128.,0.).y*.16;
 l*=.62+shape;
 l.y*=turn.x;l.z*=.72;
 texPos=l*4.4+seed;
 l.yz=R(seed+.64*t)*l.yz;
 l.xz=R(t*turn.y)*l.xz;
 l.xy=R(seed+t*.62)*l.xy;
 vec3 w=world.xyz+l*world.w;
 pos=w;strength=turn.z;
 gl_Position=vec4(w.xy*vec2(1.125,2.),.94*w.z-.01,w.z);
}
