#version 410 core
in vec3 start3;in vec3 end3;in vec3 parm;
out vec2 local;
flat out vec3 meta;
flat out vec3 first;
flat out vec3 last;
uniform float focal;
void main(){
 vec2 q=vec2((gl_VertexID<<1)&2,gl_VertexID&2)*.5;
 vec2 a=start3.xy*focal/start3.z,b=end3.xy*focal/end3.z;
 vec2 d=normalize(b-a);vec2 perp=vec2(-d.y,d.x);
 float r=parm.x*focal/mix(start3.z,end3.z,q.x);
 vec2 pos=mix(a,b,q.x)+perp*(q.y*2.-1.)*r;
 gl_Position=vec4(pos*vec2(1.125,2.),0.,1.);
 meta=parm;first=start3;last=end3;local=vec2(q.x,q.y*2.-1.);
}
