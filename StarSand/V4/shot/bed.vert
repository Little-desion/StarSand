#version 410 core
in vec3 location,norm;
in vec2 coord;
in vec4 hub,seed;
flat out vec4 mat;
out vec2 st;
out vec3 normal,world,local;
out float depth;
out vec3 sm;
uniform mat3 view;
uniform vec3 eye;
uniform float t,focus,fl;
uniform bool solar,shell;
const vec3 dir=vec3(.398,.376,1.);
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
vec3 lightSpace(vec3 a){
 vec3 L=normalize(dir);
 vec3 right=normalize(cross(vec3(0.,1.,0.),L));
 vec3 up=cross(L,right);
 return vec3(dot(right,a),dot(up,a),-dot(L,a))*vec3(.0321,.0478,.008);
}
void main(){
 mat=seed;local=location;st=coord;
 if(shell){ world=location; normal=norm; }
 else{
    float u=seed.x*6.2831853;
    float v=seed.y*6.2831853;
    vec3 scale=vec3(.88+.41*seed.z,.56+.49*seed.x,1.097);
    vec3 x=location*scale;
    normal=norm/scale;
    x.xy=R(v*1.73)*x.xy;normal.xy=R(v*1.73)*normal.xy;
    x.xz=R(u)*x.xz;normal.xz=R(u)*normal.xz;
    world=hub.xyz+x*hub.w;
 }
 sm=lightSpace(world);
 vec3 v=view*(world-eye);
 depth=v.z;
 gl_Position=solar?vec4(sm,1.):vec4(v.xy*vec2(1.125,2.)*fl,v.z*.99998-.21,v.z);
}
