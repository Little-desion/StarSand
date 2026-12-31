#version 410 core
in vec4 start,velocity,energy;
flat out vec4 nature;
out vec2 stone;
flat out float distanceZ;
uniform float time,advance,focal,focus;
uniform vec2 sampleOffset,optics;
void main(){
    float age=time-velocity.w;
    vec3 p=start.xyz+vec3(velocity.xy,-velocity.z)*age;
    p.z+=advance;
    p.xy+=p.z*vec2(.061,.018)/focal;
    float r=start.w;
    vec2 q=vec2(2*(gl_VertexID&1)-1,2*(gl_VertexID>>1)-1);
    float a=energy.w*6.283+age*(energy.x*8.8-3.1);
    vec2 xy=q*1.16*vec2(.72+.31*energy.z,1.07-.13*energy.z);
    xy=mat2(cos(a),sin(a),-sin(a),cos(a))*xy;
    vec2 proj=(p.xy+r*xy)*focal+p.z*sampleOffset+optics*(p.z/focus-1.);
    gl_Position=vec4(proj*vec2(1.125,2.),p.z*.99998-.21,p.z);
    stone=q*1.16;
    nature=energy;
    distanceZ=p.z;
    if(p.z<.21 || p.z>530. || max(abs(p.x),abs(p.y))>p.z*.702+1.)gl_Position=vec4(3.,3.,2.,1.);
}

