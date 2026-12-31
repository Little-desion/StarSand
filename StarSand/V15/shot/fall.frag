#version 410 core
in vec2 u;
flat in vec4 material;
out vec4 frag;
void main(){
 float a=material.x*(1.-smoothstep(.45,1.,dot(u,u)));
 vec3 c=mix(vec3(.071,.024,.011),vec3(1.56,.826,.246),material.y*material.z+.28*(.47-u.x));
 c+=vec3(1.4,.95,.414)*pow(material.w,7.)*exp(-3.*dot(u,u));
 frag=vec4(c,a);
}
