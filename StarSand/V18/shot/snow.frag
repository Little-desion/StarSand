#version 410 core
in vec2 st;
flat in vec4 shape,shade,properties;
out vec4 frag;
void main(){
    vec2 v=st;
    float detail=shape.x*(1.-.87*shape.z);
    vec2 f=mat2(properties.x,-properties.y,properties.y,properties.x)*st;
    float r=length(v);
    float rim=.186*sin(8.8*f.x+shade.z*14.+sin(f.y*5.))+.083*sin(f.y*15.+2.*f.x+9.*shade.w);
    float edge=mix(.802,.172,detail);
    float alpha=shape.y*(1.-smoothstep(.84-edge,.84+edge,r+detail*rim));
    if(alpha<.0015)discard;
    float l=clamp(shade.x+(.199*f.y-.115*f.x)*detail+.064*rim,0.,1.);
    vec3 snow=mix(vec3(.121,.151,.189),vec3(.874,.846,.793),.036+.94*l*l);
    snow*=.81+.33*shade.z;
    snow=mix(snow,vec3(.382,.389,.398),smoothstep(.46,4.4,properties.z)*.71);
    vec3 sand=mix(vec3(.049,.033,.02),vec3(.41,.219,.117),shade.w*shade.w)*(.73+.62*l);
    vec3 surface=mix(snow,sand,shade.y);
    frag=vec4(surface*alpha,alpha);
}
