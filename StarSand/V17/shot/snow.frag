#version 410 core
in vec2 st;
flat in vec4 data,tone;
out vec4 frag;
void main(){
   vec2 v=st+.073*sin(st.yx*vec2(7.,3.)+31.*data.z)*data.y;
   float r=length(v);
   if(r>1.8)discard;
   float aa=.937-.897*data.y;
   float tr=data.x*(1.-smoothstep(.94-aa,.94+aa,r))*pow(data.y,1.61);
   float z=sqrt(max(0.,1.-r*r));
   float dir=dot(normalize(vec3(v,z)),normalize(vec3(tone.w*.48+tone.z*.84,tone.w*.84-tone.z*.48,.41)));
   float n=.26+.59*data.z+.65*max(0.,dir);
   float spark=pow(max(0.,dir),9.);
   n*=.68+.5*data.w+.14*sin(17.*v.y+51.*v.x*data.w);
   vec3 color=mix(vec3(.58,.763,1.09),vec3(1.62,1.32,.959),data.w)*n;
   vec3 ochre=mix(vec3(.019,.013,.01),vec3(.428,.204,.084),data.w*data.w);
   color=mix(color,ochre*n,tone.x)+vec3(1.77,1.27,.74)*spark;
   color+=vec3(.49,.61,.77)*pow(max(0.,1.-z),4.)*.1;
   color=mix(color,vec3(.016,.021,.032)*n,(.21+.69*tone.x)*smoothstep(.78,1.,tone.y));
   frag=vec4(color*tr,tr);
}

