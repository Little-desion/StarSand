#version 410 core
in vec3 center;
in vec3 attrs;
flat out vec3 meta,cen;
out vec2 local;
uniform float focal;
void main(){
 vec2 q=vec2((gl_VertexID<<1)&2,gl_VertexID&2)-1.;
 vec2 p=(center.xy+q*attrs.x)*focal/center.z;
 meta=attrs;cen=center;local=q;
 gl_Position=vec4(p*vec2(1.125,2.),0.,1.);
}
