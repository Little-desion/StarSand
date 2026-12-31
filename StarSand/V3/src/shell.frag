#version 410 core
in vec3 delta,normal;
in vec2 coords;
in float z;
uniform sampler3D dust;
out vec4 frag;
#define S smoothstep
void main(){
 float u=coords.x;
 float v=coords.y;
 vec3 I=normalize(delta),L=normalize(vec3(.692,.44,.483));
 vec3 grain=texture(dust,vec3(u,v,u)*.78).rgb;
 vec3 n=normalize(normal+(grain-.5)*.14);
 float seq=sin(u*48.+v*.53+sin(v*7.3)*.42);
 float ridges=.52+.44*cos(47.25*v+.09*sin(20.*u+v));
 float ring=.74+.19*seq+.12*sin(196.*u)*grain.x;
 vec3 dye=mix(vec3(.52,.15,.058),vec3(.97,.84,.694),S(.02,1.,.45+sin(11.*v)*.31+.33*ring+sin(7.*u)*.36));
 dye+=.28*S(.82,.97,u);
 float diffuse=max(.0,dot(n,L));
 float spec=max(.0,dot(L,reflect(I,n)));
 vec3 c=dye*(.51+.49*ridges)*(.19+.81*ring)*(.88+.21*grain.y);
 c*=vec3(.069,.104,.19)+vec3(1.1,.681,.38)*(.12+.63*diffuse);
 c+=vec3(1.,.76,.49)*(.34*pow(spec,24.)+2.*pow(spec,144.));
 c*=.41+.59*S(.11,.72,u);
 frag=vec4(c,z);
}
