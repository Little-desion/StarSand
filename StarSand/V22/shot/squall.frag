#version 410 core
in vec2 uv;
flat in vec4 shape,properties,face;
out vec4 frag;
void main(){
    float slit=shape.x;
    vec2 x=vec2(max(.0,abs(uv.x)-slit)/max(.001,1.-slit),uv.y);
    float w=.27-.196*shape.z;
    x.y+=uv.x*.092*sin(shape.w+face.y*8.)*uv.x;
    float d=length(x);
    float rim=(.076*sin((x.y+face.x)*8.+shape.w)+.087*cos((x.x+face.y)*9.))*(1.-slit);
    float a=(1.-smoothstep(.85-w,.85+w,d+rim+.107*uv.x*uv.x))*(1.-.916*slit*pow(abs(uv.x),1.65));
    a*=shape.y;
    if(a<.003)discard;
    float light=properties.x+shape.z*(.266*x.y+.12*cos(shape.w+5.*x.y)-.146*x.x);
    float f=smoothstep(.21,.872,light);
    float gold=smoothstep(.36,.95,face.z+.3*face.w);
    vec3 day=mix(vec3(.49,.88,1.44),vec3(1.19,1.131,.938),gold);
    vec3 ice=mix(vec3(.011,.034,.084),day,f*f);
    ice+=vec3(2.41,2.45,2.39)*smoothstep(.856,1.19,light);
    float sun=smoothstep(.026,.86,properties.w);
    vec3 tint=mix(vec3(.049,.031,.023),vec3(.73,.359,.105),pow(properties.z,2.8));
    tint=mix(tint,vec3(.175,.21,.261),smoothstep(.548,.693,face.y));
    vec3 dust=tint*(.28+.74*f+1.47*f*f*sun);
    dust+=pow(f,6.)*sun*vec3(.586,.321,.116);
    frag=vec4(mix(ice,dust,properties.y)*a,a);
}
