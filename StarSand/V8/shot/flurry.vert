#version 410 core
uniform float t;
in vec4 p,drift;
out vec2 v;
flat out vec4 meta;
const vec2 corn[6]=vec2[6](vec2(-1.,-1.),vec2(1.,-1.),vec2(-1.,1.),vec2(-1.,1.),vec2(1.,-1.),vec2(1.,1.));
vec3 move(float epoch){
 float u=epoch-drift.w;
 vec3 q=p.xyz;
 q.z-=u*(1.13+.35*drift.y);
 q.x+=u*(.34+.23*drift.z)+.048*sin(3.21*epoch+drift.z*13.+q.y*2.);
 q.y+=u*(.24+.13*drift.x)-.69+.074*sin(4.21*epoch+drift.x*22.+q.x);
 return q;
}
void main(){
 vec3 pos=move(t),old=move(t-.0143);
 vec2 a=pos.xy/max(.03,pos.z);
 vec2 l=a-old.xy/max(.03,old.z);
 float speed=length(l)+.000001;
 vec2 U=l/speed;
 float fade=(1.-smoothstep(.18,2.4,pos.z))*smoothstep(.078,.296,pos.z)*smoothstep(38.45,40.07,t)*(1.-smoothstep(41.06,41.87,t));
 float r=max(.00074,p.w/max(.16,pos.z))+.0024*(1.-smoothstep(.21,.78,pos.z));
 float h=speed*.56;
 vec2 dv=vec2(r+h,r)*corn[gl_VertexID];
 v=dv/r;
 vec2 xy=a+mat2(U,vec2(-U.y,U.x))*dv;
 meta=vec4(h/r,fade,drift.z,drift.x);
 gl_Position=vec4(xy*vec2(1.125,2.),.0,1.);
}
