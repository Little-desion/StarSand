#version 410 core
in vec2 local;flat in vec3 meta,first,last;
out vec4 frag;
uniform float t;
void main(){
 float u=local.x;float x=local.y;
 float z=1./mix(1./first.z,1./last.z,u);
 float fz=smoothstep(.28,1.1,z)*(1.-smoothstep(7.,18.,z));
 float a=pow(1.-x*x,.5);
 float caustic=exp(-pow(13.*abs(x-.44),2.))+.62*pow(1.-a,2.);
 vec3 c=vec3(.014,.082,.15)*a+vec3(.15,.72,1.38)*caustic+.032*vec3(.7,1.2,1.4)/(1.24+x);
 float l=length(last-first);
 c+=vec3(.02,.19,.45)*exp(-abs(fract((first.z+t*.8)*.21+.5*u)-.5)*24.);
 c*=.28+.72*smoothstep(.06,.25,min(u,1.-u));
 c=mix(vec3(.002,.008,.021),c*.54,fz*meta.y*meta.y);
 gl_FragDepth=smoothstep(0.,29.,z-meta.x*a);
 frag=vec4(c,z);
}
