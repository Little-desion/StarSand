#version 410 core
in vec4 hub,spec;
uniform float time,H,ordr;
uniform vec3 eye;
uniform vec2 scatter;
out vec2 coord;
flat out vec4 mineral;
flat out vec4 params;
flat out vec2 place;
void main(){
    vec3 p=hub.xyz-eye;
    float z=p.z;
    float dist=smoothstep(.045,.227,z)*(1.-smoothstep(1.25,2.41,z));
    float light=smoothstep(13.54,14.86,time)*(1.-smoothstep(15.86+.182*ordr,17.37+.197*ordr,time));
    if(z<.024||dist*light<.0001){gl_Position=vec4(4.,4.,1.,1.);return;}
    vec2 k=vec2(2*(gl_VertexID&1)-1,2*(gl_VertexID>>1)-1);
    vec2 c=p.xy*1.455/z+scatter;
    float r=1.455*hub.w/z*(.58+.38*spec.y);
    float fp=.47+.43*(1.-smoothstep(13.79,15.01,time))+.22*smoothstep(15.7,17.7,time);
    float blurred=clamp(.00464*abs(1./fp-1./z),0.,.042)+.67/H;
    float width=(r+blurred);
    float m=r/width;
    float ang=spec.z*5.8;
    vec2 area=k*vec2(1.+m*(spec.x-.54)*.73,1.-m*(.23+.39*spec.y));
    vec2 offset=mat2(cos(ang),sin(ang),-sin(ang),cos(ang))*area;
    gl_Position=vec4((c+offset*(1.91*width))*vec2(1.125,2.),.02,1.);
    coord=1.91*k;
    mineral=spec;
    place=c;
    params=vec4(m,light*dist,z,ordr);
}


