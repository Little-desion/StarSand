#version 410 core
in vec2 pos;
flat in vec3 light;
flat in vec3 shape;
layout(location=0) out vec4 frag;
void main(){
 float rad=shape.x,len=max(.00004,shape.y);
 float q=clamp(-pos.x/len,0.,1.);
 vec2 d=vec2(pos.x+len*q,pos.y)/rad;
 float r2=dot(d,d);
 float signal=exp(-2.619*q*q)*exp(-r2*(1.2+q));
 float fog=exp(-r2*.173-4.71*q*q);
 float hot=exp(-dot(pos,pos)/(rad*rad)*2.4);
 frag=vec4(light*(signal+.241*hot+shape.z*.103*fog),.0);
}
