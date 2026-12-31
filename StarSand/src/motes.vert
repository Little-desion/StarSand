#version 410 core
in vec4 seg;
in vec4 paint;
out vec2 local;
flat out vec3 color;
flat out float extent;
void main(){
 vec2 q=vec2((gl_VertexID<<1)&2,gl_VertexID&2)-1.;
 float r=paint.w;
 vec2 ds=seg.zw-seg.xy;
 vec2 tangent=normalize(ds+vec2(.0000003,0.));
 float L=length(ds);
 vec2 perp=vec2(-tangent.y,tangent.x);
 local=vec2(q.x*(.5*L/r+2.3),q.y*2.3);
 extent=.5*L/r;
 vec2 pos=.5*(seg.xy+seg.zw)+r*(local.x*tangent+local.y*perp);
 color=paint.rgb;
 gl_Position=vec4(pos*vec2(1.125,2.),0.,1.);
}
