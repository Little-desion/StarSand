#version 410 core
uniform mat3 view;
uniform vec3 eye;
uniform float t,fl;
in vec4 p;
out vec2 v;
flat out float glow;
const vec2 corn[6]=vec2[6](vec2(-1.,-1.),vec2(1.,-1.),vec2(-1.,1.),vec2(-1.,1.),vec2(1.,-1.),vec2(1.,1.));
void main(){
 float q=fract(t*(.519+.132*p.z)+p.x);
 float phase=p.y*6.28;
 vec2 dir=vec2(cos(phase),sin(phase));
 float r=.218+p.z*p.z*1.21+q*(1.33+3.6*p.w);
 vec2 xz=vec2(.479,1.271)+dir*r;
 float velocity=3.753*p.w+.84;
 float y=(velocity-9.*q)*q;
 if(p.x>.96)y=q*(2.6+p.w);
 if(y<.0)y=-6.;
 vec3 pos=view*(vec3(xz.x,y,xz.y)-eye);
 vec3 prev=pos-view*vec3(dir.x*3.,velocity-18.*q,dir.y*3.)*.013;
 vec2 a=pos.xy*fl/max(.01,pos.z);
 vec2 b=prev.xy*fl/max(.01,prev.z);
 vec2 d=normalize(a-b+vec2(.00001));
 float size=max(.00071,(.0006+.0052*p.z*p.z)/max(.04,pos.z));
 vec2 uv=corn[gl_VertexID];
 v=uv;
 vec2 ov=mat2(d,vec2(-d.y,d.x))*(uv*vec2(size+mix(.344,.094,smoothstep(69.91,70.36,t))*length(a-b),size));
 glow=.701*smoothstep(68.38,69.44,t)*(1.-smoothstep(70.82,72.32,t))*(1.-smoothstep(.496,.96,q))*smoothstep(-.001,.042,y);
 glow*=1.-smoothstep(69.89,70.34,t)*(.19+.54*p.w)*(.52+.48*p.y);gl_Position=vec4((a+ov)*vec2(1.125,2.)*pos.z,.9996*pos.z-.13,pos.z);
}


