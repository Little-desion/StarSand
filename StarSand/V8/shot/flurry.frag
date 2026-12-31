#version 410 core
in vec2 v;
flat in vec4 meta;
out vec4 frag;
void main(){
 vec2 j=vec2(max(.0,abs(v.x)-meta.x),v.y);
 float m=dot(j,j);
 float alpha=meta.y*exp(-m*2.41)*(.09+.816*meta.w*meta.w)/(1.+.269*meta.x);
 frag=vec4(mix(vec3(.396,.441,.558),vec3(1.86,1.59,1.32),meta.z),alpha);
}
