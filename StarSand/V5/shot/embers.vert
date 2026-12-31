#version 410 core
in vec2 quad;
in vec4 hub,seed;
in vec4 lane;
uniform mat3 view;
uniform vec3 eye;
uniform float t,fl;
uniform bool sparks;
uniform vec2 res;
//TRAJECTORY
out vec2 pos;
flat out vec3 light;
flat out vec3 shape;
#define S smoothstep
#define sat(x) clamp(x,0.,1.)
vec2 fly(float tm){
    float age=max(.0,tm-lane.w);
    float r=lane.x*(.69+hub.z*.31+age*(.63+.112*hub.w)+.24*age*age);
    float phi=lane.y+.047*age*(lane.z-.54);
    float plunge=pow(S(4.07,7.25,tm),1.4);
    vec2 jet=vec2(cos(phi),.94*sin(phi));
    vec2 velocity=jet*r*(1.+(.27+.086*age)*abs(jet.x*jet.y));
    vec2 wind=vec2(1.48+.37*lane.z,-.22-.714*seed.y);
    return mix(sourceXY(tm),vec2(.108,.08),S(4.16,6.5,tm))+velocity+wind*plunge;
}
vec2 central(float time,out float e,out float z){
    float spin,flight;
    vec3 center=travel(time,hub,seed,e,flight,spin);
    center=view*(center-eye);z=max(.01,center.z);
    return fl*center.xy/z;
}
void main(){
 float width,luminance,halo;
 float px=1./res.y;
 vec2 endp,start;
 vec3 col;
 if(sparks){
    float t0=lane.w;
    float u=max(0.,t-t0);
    float heat=S(3.238,3.898,t)*S(.01,.396,u)*(1.-S(4.745+.67*seed.z,5.78+seed.y*.515,t));
    float bright=pow(hub.w,3.);
    float speed=lane.x;
    float parallax=(.43+.49*hub.z+.41*bright);
    float stretch=(.011+.078*seed.x)*(.65+1.47*bright)*(1.-.95*S(4.09,5.36,t));
    endp=fly(t);
    start=fly(t-stretch);
    float e=1.+.54*u+.27*u*u;
    float radius=(.000168+.00054*bright+.00035*seed.w)*e*parallax;
    width=max(radius,px*.71);
    luminance=(.14+1.62*bright*bright)*heat*min(1.,radius/width)*(.49+1.35*lane.z);
    float intensity=1.-.61*S(3.4,4.47,t);
    luminance*=intensity*(1.+.37*sin(9.*u+hub.x*19.));
    col=mix(vec3(1.774,.372,.085),vec3(1.49,1.219,.846),seed.z*seed.z);
    col=mix(col,vec3(.424,.795,1.383),S(.627,.98,hub.x)*(1.-S(4.05,5.36,t)));
    halo=1.;
 }else{
    float e,z,e2,z2;
    endp=central(t,e,z);
    start=central(t-(.024+.049*seed.y)*(1.-.84*S(4.99,5.97,t)),e2,z2);
    float r=hub.w*fl/z;
    width=max(px*.62,.317*r);
    float a=S(3.283,3.976,t)*(1.-S(4.68+.33*seed.z,5.437+.154*seed.x,t));
    luminance=(.06+.29*e)*a*min(1.,r/width)*S(4.22,8.31,z);
    col=vec3(1.476,.57,.118)*(.42+seed.w*.85);
    halo=.43;
 }
 float len=length(endp-start);
 vec2 along=(len>.000001?(endp-start)/len:vec2(1.,0.));
 float ext=width*3.8;
 pos=vec2(mix(-len-ext,ext,quad.x),quad.y*ext);
 vec2 pt=endp+along*pos.x+vec2(-along.y,along.x)*pos.y;
 gl_Position=vec4(pt*vec2(1.125,2.),0.,1.);
 light=col*luminance;
 shape=vec3(width,len,halo);
 if(luminance<.0004 || len>.67)gl_Position=vec4(2.,3.,0.,1.);
}
