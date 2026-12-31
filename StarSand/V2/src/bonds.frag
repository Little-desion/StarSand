#version 410 core
in vec2 local;flat in vec3 meta,first,last;
out vec4 frag;
uniform float t;
void main(){
 float u=local.x;float x=local.y;
 float z=1./mix(1./first.z,1./last.z,u);
 float fz=smoothstep(.23,1.3,z)*(1.-smoothstep(3.4,12.,z));
 float a=pow(max(0.,1.-x*x),.5);
 float gleam=exp(-pow(abs(7.*(x+.23)),2.));
 float wave=exp(-abs(fract((first.z+t*1.1)*.21+.5*u+meta.z)-.5)*23.);
 vec3 c=mix(vec3(.021,.081,.16),vec3(.31,.72,.86),.19*gleam+.35*wave);
 c*=a*(.12+1.19*meta.z*meta.z)*(.67+.28*sin(u*38.+t*6.));
 c+=vec3(.4,.31,.21)*wave*gleam*.25;
 c=mix(vec3(.0016,.009,.023),c,fz*meta.y*meta.y);
 gl_FragDepth=smoothstep(0.,29.,z-meta.x*a);
 frag=vec4(c,z);
}
