#version 410 core
uniform sampler3D vol;
uniform mat3 view;
uniform vec3 eye;
uniform float t,fl;
in vec3 location,norm;
in vec4 hub,seed;
out vec3 n,local,globalPos;
flat out vec4 substance;
flat out float maturity;
out float zf;
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
//WICK
void main(){
    vec2 v=hub.xz;
    float a=6.283*seed.x;
    float b=6.283*seed.y;
    float h=kilnPhase(v,t,vol)+.08*(.4-seed.x);
    float melt=smoothstep(.37,1.14,h);
    float sink=smoothstep(.32,1.03,h+.045*seed.y);
    vec3 scale=vec3(.88+.41*seed.z,.765+.27*seed.x,1.097);
    vec3 p=location*scale;
    n=norm/scale;
    p.xy=R(b*1.73)*p.xy;n.xy=R(b*1.73)*n.xy;
    p.xz=R(a)*p.xz;n.xz=R(a)*n.xz;
    local=location;substance=seed;
    maturity=h;
    vec3 q=hub.xyz;
    q.y+=.012*textureLod(vol,vec3(v*6.1,3.)/128.,.0).x;
    q+=mix(p,normalize(p),.82*melt)*hub.w*vec3(1.,1.-.47*melt,1.);
    q.y-=.036*sink;
    globalPos=q;
    q.y-=3.82;
    vec3 vc=view*(q-eye);
    zf=vc.z;
    gl_Position=vec4(vc.xy*fl*vec2(1.125,2.),vc.z*.99999-.002,vc.z);
    if(h>1.015)gl_Position=vec4(4.,4.,0.,1.);
}
