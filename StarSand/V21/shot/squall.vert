#version 410 core
uniform float t,H,fl;
uniform mat3 view,view1;
uniform vec3 eye,eye1;
uniform sampler2D hill,beach;
uniform bool first;
in vec4 base,flow,spin;
flat out vec4 shape,properties,face;
out vec2 uv;
float s(float x){return clamp(x,0.,1.);}
float g(float x){return exp(-x*x);}
float hash(vec3 v){return fract(sin(dot(v,vec3(.19,.757,.387)))*316.72);}
vec3 drift(float tt){
    float a=tt-flow.w;
    vec3 p=base.xyz;
    float x=first?.148:.915;
    float z=first?4.1:.66;
    float phi=z*(p.z+.42*p.x+.66*p.y)+spin.w*1.62;
    float jet=smoothstep(-.6,.65,a);
    p+=flow.xyz*a*(.84+.236*jet);
    p.x+=x*(sin(a*4.2+phi)-sin(phi));
    p.z+=x*.82*(sin(a*3.87+phi*.76)-sin(phi*.76));
    p.y+=x*.735*(cos(phi+4.4*a)-cos(phi));
    if(!first){
        float ground=-.18*p.x-.95;
        p.y-=1.4*a*a;
        // Flight turns into a short skimming motion near the surface.
        p.y+=max(.0,ground-p.y)*1.064;
    }
    return p;
}
void main(){
    gl_Position=vec4(5.,3.,.0,1.);
    float a=t-flow.w;
    if(abs(a)>.958)return;
    vec3 p=drift(t);
    vec3 v=view*(p-eye);
    float z=v.z;
    float r=first?1.:5.64;
    if(z<.16*r || z>4.85*r||abs(v.x)>1.11*z||abs(v.y)>.702*z)return;
    vec2 q=fl*v.xy/z;
    vec2 ss=q*vec2(.5625,1.)+.5;
    float over=textureLod(hill,ss,0.).a;
    float terrain=textureLod(beach,ss,0.).a;
    float gate;
    float frac;
    if(first){
       gate=smoothstep(.019,.12,over-length(v))*smoothstep(36.12,37.87,t)*(1.-smoothstep(38.54,39.65,t));
       frac=.0;
    }else{
       gate=smoothstep(38.11,39.58,t)*(1.-smoothstep(40.22,41.73,t));
       gate*=smoothstep(-.21,.57,terrain-z);
       float age=t+.77*(spin.w-.53)+.52*(spin.z-.5)+.038*(p.x-2.)-.039*(p.y-3.);
       frac=smoothstep(39.47,40.74,age);
       gate*=mix(1.,.34+.66*smoothstep(-1.41,.57,.18*p.x+p.y),frac);
    }
    float fade=1.-smoothstep(.205,.928,abs(a));
    gate*=fade*smoothstep(.134,.645,z/r)*(1.-smoothstep(2.35,4.73,z/r));
    if(gate<.006)return;
    vec3 next=view1*(drift(t+.006)-eye1);
    vec2 vel=fl*next.xy/max(.11,next.z)-q;
    float span=length(vel);
    vec2 dir=vel/max(.000001,span);
    float grain=base.w*fl/z;
    float blur=.355/H+.00102*abs(1./(z/r)-.85);
    float k=spin.z*64.+(t-flow.w)*(2.92+3.64*spin.w);
    float thick=grain*(.43+.55*abs(sin(k)));
    float l=grain+blur;
    float h=thick+blur;
    float roll=first?.746:1.04;
    float stretch=min(.062,span*roll*(.44+.76*spin.y))*(1.-.38*frac);
    float total=l+stretch;
    float duty=pow(min(1.,grain*thick/(total*h)),.735);
    vec2 corner=vec2(2*(gl_VertexID&1)-1,2*(gl_VertexID>>1)-1);
    vec2 shift=dir*corner.x*total+vec2(-dir.y,dir.x)*corner.y*h;
    // The leading and trailing edges are turbulent, with a short clear slot
    // between them so that a turning ice plate can be read in the backlight.
    float pulse=first?g((t-38.04-.094*q.x)/.494):g((t-39.985-.187*q.x-.121*q.y)/.528);
    vec3 s0=p*(first?2.23:.465);
    float f0=sin(.759*s0.x+3.13*s0.y+.687*s0.z+1.29*t+.84*cos(s0.y+1.4*s0.x-t));
    float f1=cos(1.73*s0.x+5.3*s0.y+.42*s0.z+t*2.29);
    float stream=smoothstep(-.87,1.01,.71*f0+.447*f1+.21*sin(5.1*s0.z-.56*t));
    float en=(first?.37:.29)+(.477+.66*stream)*pulse+.13*stream;
    en+=.38*frac*smoothstep(40.29,40.89,t);
    float alpha=min(.98,duty*gate*(.67+.594*spin.x)*en);
    shape=vec4(stretch/total,alpha,thick/h,k);
    float val=.46+.22*cos(2.8*k)+.19*sin(k)+.22*spin.w;
    properties=vec4(val,frac,spin.w,spin.z);
    face=vec4(spin.x,spin.y,ss);
    uv=corner*1.145;
    gl_Position=vec4((q+1.145*shift)*vec2(1.125,2.),0.,1.);
}
