#version 410 core
in vec2 coord;
flat in vec3 ink;
flat in float k;
out vec4 frag;
void main(){
    vec2 p=vec2(max(.0,abs(coord.x)-1.+k)/max(k,.0001),coord.y);
    float w=exp(-dot(p,p)*3.72)*(.92-.542*coord.x*coord.x);
    frag=vec4(ink*w,0.);
}
