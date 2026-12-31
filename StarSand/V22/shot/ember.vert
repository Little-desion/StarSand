#version 410 core
in vec4 home,vary;
out vec2 coord;
flat out vec3 ink;
flat out float k;
uniform vec3 eye,birth;
uniform mat3 view;
uniform float H,t,fl,focus;
#define S smoothstep
#define CASE FAMILY
const float PI=3.14159265;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float sq(float a){return a*a;}
float wave(float u){return .046+.151*(1.-exp(-max(0.,u-127.056)*1.324))-.019*S(129.2,134.87,u)+.075*S(137.57,141.04,u)+.048*sq(max(.0,u-140.21));}
vec3 emit(float u){
#if CASE==0
    // Light travels from a fan or the lip of a cabinet to its own sample cell.
    float l=(u-(110.04+4.47*vary.x+1.19*home.y/3.+.218*abs(home.x)))/(.99+2.49*vary.y);
    float a=atan(home.y,home.x);
    float q=clamp(l,.0,1.);
    float curve=q*q*(3.-2.*q);
    float out0=home.z*2.-1.;
    float angle=a+1.771*curve+.351*home.w+.47*(u-116.);
    float r=sqrt(max(.0001,1.-out0*out0));
    float phi=angle+.047*sin(4.*angle+3.*out0);
    float dist=r*(1.001+.013*vary.z+.112*sq(vary.z));
    vec3 endp=vec3(cos(phi)*dist,out0*(1.+.347*(1.-S(116.,119.9,u))),sin(phi)*dist);
    endp.y+=sign(out0)*(.073+.22*exp(-sq((u-117.22)*.86)));
    vec3 start=vec3(home.x,-1.096+.066*home.z,home.y);
    vec3 v=mix(start,endp,curve);
    v.y+=(.097+1.46*vary.w)*sin(q*PI);
    v.xz+=vec2(cos(a),sin(a))*(.062+.51*home.w)*sin(PI*q);
    return v;
#elif CASE==1
    float r=fract(home.w-(u-120.)*(.093+.182*vary.x));
    vec3 n=home.xyz;
    n.xz=rot(.28*r+.084*u)*n.xz;
    float radius=.039+1.46*pow(r,1.543);
    float pinch=.22+.78*S(.03,.33,radius);
    return radius*n*vec3(1.,mix(.18,1.,S(120.,124.,u)),1.);
#elif CASE==3
    float a=u-138.62-home.w*2.76;
    float radius=.061+.078*(a+.31)+.054*sq(max(.0,a));
    float trail=.29-.139*cos(vary.y*14.);
    float arc=radius*10.6+1.82*home.z+vary.x*.33+.41*a;
    float arm=.062*(.78+home.z*.64)*(.36+.74*radius);
    vec2 off=vec2(sin(arc),cos(arc))*arm;
    off+=vec2(.049*home.y,.047*home.x)*(.33+1.79*vary.w);
    float bank=radius-.48;
    return vec3(-radius,-.062+.119*bank+off.x,-.089+.359*bank+off.y);
#else
    float a=fract(home.w+(u-132.)*(.13+.217*vary.z));
    return home.xyz*(.008+.741*a*a);
#endif
}
void main(){
    gl_Position=vec4(4.,0.,0.,1.);ink=vec3(0.);
    vec3 ro=(eye-birth)/17.5;
    vec3 p=emit(t);
    vec3 q=view*(p-ro);
    if(q.z<.027||abs(q.x)*fl>.95*q.z||abs(q.y)*fl>.6*q.z)return;
    float d=length(p);
    float s=length(cross(ro,normalize(p-ro)));
    float gain=.0;
    vec3 tint;
    float rad=.0014;
#if CASE==0
    float l=(t-(110.04+4.47*vary.x+1.19*home.y/3.+.218*abs(home.x)))/(.99+2.49*vary.y);
    float pip=exp(-sq((l-.14)*5.));
    gain=S(110.07,111.314,t)*S(-.16,.061,l)*(1.-S(1.012+home.z*.23,1.86+home.z*.53,l));
    gain*=1.-S(118.11,122.47,t);
    if(dot(p,p-ro)>0.)gain*=mix(1.,S(.91,1.1,s),S(114.81,117.71,t));
    gain*=.2+sq(vary.w)*(.63+2.07*pip);
    rad=(.0007+.0023*sq(vary.w));
    tint=mix(vec3(.113,.873,1.671),vec3(2.1,.732,.114),S(.42,.484,vary.z));
#elif CASE==1
    float hit=wave(t);
    float r=fract(home.w-(t-120.)*(.093+.182*vary.x));
    float cut=mix(.092,hit,S(126.6,127.4,t));
    gain=S(120.28,122.98,t)*S(.079,.18,r)*(1.-S(.7,.965,r));
    gain*=S(cut-.007,cut+.007,d);
    if(dot(p,p-ro)>0.)gain*=S(cut-.033,cut+.04,s);
    gain*=.167+1.27*pow(vary.w,4.8);
    gain*=.63+.61*exp(-sq((d-hit)*79.));
    tint=mix(vec3(.58,.153,.014),vec3(1.39,.777,.291),vary.y);
    rad=.000115+.000593*sq(vary.w);
#elif CASE==3
    float a=t-138.62-home.w*2.76;
    gain=S(.0,1.37,a)*S(138.73,141.04,t)*(1.-S(.58,.97,d));
    gain*=.037+1.74*pow(vary.z,6.5);
    tint=mix(vec3(.74,.078,.008),vec3(2.87,1.471,.412),vary.y);
    rad=.000063+.000327*sq(vary.w);
#else
    float r=fract(home.w+(t-132.)*(.13+.217*vary.z));
    gain=2.13*S(133.54,135.29,t)*S(.062,.24,r)*(1.-S(.45,.79,r));
    gain*=pow(vary.w,4.)*(1.-S(138.61,142.74,t))+.002;
    tint=mix(vec3(.113,.66,2.),vec3(.613,1.57,2.68),vary.w);
    rad=.000114+.000382*sq(vary.y);
#endif
    if(gain<.002)return;
    vec3 v=view*(emit(t-.0111)-ro);
    vec2 delta=fl*(q.xy/q.z-v.xy/v.z);
    float sp=length(delta);
    vec2 dir=sp>.00001?delta/sp:vec2(1.,0.);
    float r0=rad*fl/q.z;
    float w=max(.683/H,r0)+.00037*max(0.,.314/q.z-1.);
    float span=w+min(.045,sp*.47);
    vec2 c=vec2(2.*float(gl_VertexID&1)-1.,2.*float(gl_VertexID>>1)-1.);
    vec2 uv=q.xy*fl/q.z+dir*c.x*span+vec2(-dir.y,dir.x)*c.y*w;
    ink=tint*gain*min(1.41,1.63*r0*r0/(w*span));coord=c;k=w/span;
    gl_Position=vec4(uv*vec2(1.125,2.),0.,1.);
}
