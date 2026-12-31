#version 410 core
in vec3 location,norm;
in vec2 coord;
in vec4 hub,seed,orientation;
vec3 rotateQ(vec3 a){vec4 q=normalize(orientation);return a+2.*cross(q.xyz,cross(q.xyz,a)+q.w*a);}
flat out vec4 mat;
out vec2 st;
out vec3 normal,world,local;
out float depth;
out vec3 sm;
uniform mat3 view;
uniform vec3 eye;
uniform float t,focus,fl;
uniform bool solar,shell,flying,chip,lee;
flat out vec2 kinetic;
//TRAJECTORY
const vec3 dir=vec3(.398,.376,1.);
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
vec3 lightSpace(vec3 a){
 vec3 L=normalize(dir);
 vec3 right=normalize(cross(vec3(0.,1.,0.),L));
 vec3 up=cross(L,right);
 a.z+=68.*(1.-smoothstep(8.6,11.36,t));
 return vec3(dot(right,a),dot(up,a),-dot(L,a))*vec3(.057,.083,.013);
}
void main(){
 kinetic=vec2(0.);mat=seed;local=location;st=coord;
 if(shell){ world=location; normal=norm; }
 else{
    float u=seed.x*6.2831853;
    float v=seed.y*6.2831853;
    vec3 scale=vec3(.88+.41*seed.z,.765+.27*seed.x,1.097);
    vec3 x=location*scale;
    normal=norm/scale;
    x.xy=R(v*1.73)*x.xy;normal.xy=R(v*1.73)*normal.xy;
    x.xz=R(u)*x.xz;normal.xz=R(u)*normal.xz;
    vec3 p=hub.xyz;
    x=rotateQ(x);normal=rotateQ(normal);
    world=p+x*hub.w;
 }
 sm=lightSpace(world);
 vec3 v=view*(world-eye);
 depth=v.z;
 gl_Position=solar?vec4(sm,1.):vec4(v.xy*vec2(1.125,2.)*fl,v.z*.99998-.21,v.z);
}

