#version 410 core
uniform mat3 view;
uniform vec3 eye;uniform vec2 aperture;
uniform float t,focus,fl;
in vec4 profile,hub,seed,orientation;
out vec3 local,P;
flat out vec4 mat;
flat out vec3 life;
flat out float facet;
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
void main(){
 mat=seed;
 vec3 p=hub.xyz;
 float thaw=smoothstep(39.022,41.38,t+.877*(seed.z-.42)+.53*(seed.w-.55)-.036*p.y+.049*p.x+.091*sin(.742*p.z+.31*p.x));
 float gate=smoothstep(37.89,39.12,t-.28*seed.z+.124*(seed.w-.5));
 float tip=1.-smoothstep(.078,.88,thaw);
 float spin=(t-40.)*(.592+seed.y*1.68)+seed.x*16.;
 float tumble=seed.y+.68*seed.x-.046*hub.z;
 float tilt=.26+(1.46*seed.z)*sin(spin*.89+tumble*3.);
 float slant=.843*sin(1.61*spin+.39*seed.x);
 float angle=spin+orientation.w;
 vec3 x=profile.xyz;
 x.z+=.046*length(x.xy)*sin(3.*atan(x.y,x.x+.0001)+seed.x*6.28);
 x.z*=.65+.5*seed.y;
 x.xy=R(angle)*x.xy;
 x.xz=R(tilt)*x.xz;
 x.yz=R(slant)*x.yz;
 float size=(1.45+.89*seed.y+.15*seed.w)*(.73+.85*smoothstep(.63,.98,seed.z)+.79*smoothstep(.963,1.,seed.x));
 float scale=size*tip*gate*hub.w;
 vec3 v=view*(p-eye);
 P=v+(view*x)*scale;
 float projected=scale*fl/v.z;
 P.xy+=aperture*clamp((v.z-focus)*.00165,-.017,.028);
 float through=smoothstep(1.5,6.,v.z)*(1.-smoothstep(23.,34.,v.z));
 life=vec3(gate*through*(1.-smoothstep(.43,.82,thaw)),projected,thaw);
 local=profile.xyz;
 facet=profile.w;
 gl_Position=vec4(P.xy*vec2(1.125,2.)*fl,P.z*.99998-.01,P.z);
 if(projected<.00051||life.x<.002)gl_Position=vec4(-4.,-4.,1.,1.);
}

