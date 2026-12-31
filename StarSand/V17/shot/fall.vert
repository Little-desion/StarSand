#version 410 core
uniform float t,fl,H;
uniform mat3 view;
uniform vec3 eye;
in vec4 p;
out vec2 u;
flat out vec4 material;
const vec2 corn[6]=vec2[6](vec2(-1.,-1.),vec2(1.,-1.),vec2(-1.,1.),vec2(-1.,1.),vec2(1.,-1.),vec2(1.,1.));
void main(){
 float age=fract(t*(.386+.048*p.y)+p.x);
 float a=p.z*6.2832;
 float outwards=max(0.,age-.328);
 float r=(.046+.032*age)*sqrt(p.y);
 float y=5.13-40.91*age*age;
 float size=.0012+.0036*p.w;
 float vis=1.-smoothstep(.79,1.,age);
 if(age>.328){
   float w=1.-exp(-outwards*2.1);
   r+=w*(1.54+2.5*p.w);
   a+=.037*sin(a*5.+r*4.11+p.z*2.31+p.x*6.28);
   y=max(-1.31,.689-.669*r+.039*sin(2.12*r*cos(a)-2.5*r*sin(a))*sqrt(r))+.17*abs(sin(outwards*43.*p.w))*exp(-outwards*13.);
   vis*=.84;
 }
 vec3 q=vec3(cos(a)*r,y,sin(a)*r);
 vec3 l=view*(q+vec3(8.7,0.,27.306)-eye);
 float z=max(.01,l.z);
 u=corn[gl_VertexID];
 float px=fl*size/z;
 float blur=abs(1.-length(eye-vec3(8.7,.691,27.306))/z)*.0057*(1.-smoothstep(52.62,54.22,t));
 float rad=max(.61/H,px+min(.032,blur));
 vec2 uv=l.xy*fl/z+vec2(rad,rad*(age<=.328?1.53:1.))*u;
 gl_Position=vec4(uv*vec2(1.125,2.),.0,1.);
 float fade=smoothstep(49.42,49.97,t)*(1.-smoothstep(57.7,58.69,t));
 float look=age>.328?1.-smoothstep(.03,.32,q.z-.4*q.x):1.; if(l.z<.05)look=0.;
 material=vec4(vis*pow(min(1.,px/rad),1.57)*fade*look,p.z,p.x,p.y);
}


