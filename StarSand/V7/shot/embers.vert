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
// Depth of a ballistic fragment relative to the camera. It is born inside
// the turbulent shell. Particles at different depths cross eye level in waves.
float zdist(float tm){
    float u=max(0.,tm-lane.w);
    float encounter=4.11+2.59*hub.y+.40*(seed.y-.5);
    return 1.-u/max(.5,encounter-lane.w);
}
vec2 fly(float tm){
    float age=max(.0,tm-lane.w);
    float rz=max(.028,zdist(tm));
    float r=lane.x*(.29+.73*hub.z+.28*age);
    float phi=lane.y+.053*age*(lane.z-.54);
    vec2 jet=vec2(cos(phi),.94*sin(phi));
    vec2 plume=jet*r;
    vec2 yaw=vec2(.031*age,-.011*age)*(1.-rz);
    vec2 gust=vec2(.399+.15*lane.z,-.086-.24*seed.y)*S(4.47,6.19,tm);
    return sourceXY(tm)+(plume+yaw+gust)/rz;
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
    float heat=S(3.182,3.841,t)*S(.01,.396,u)*(1.-S(4.745+.67*seed.z,5.78+seed.y*.515,t));
    float bright=pow(hub.w,3.);
    float z=zdist(t);
    heat*=S(.035,.104,z);
    float parallax=(.43+.49*hub.z+.41*bright);
    float stretch=(.011+.035*seed.x)*(.71+.96*bright)*(1.-.943*S(4.0,5.206,t));
    endp=fly(t);
    start=fly(t-stretch);
    float e=1./max(.041,z);
    float radius=(.000168+.00054*bright+.00035*seed.w)*e*parallax;
    width=max(radius+(.003+.004*seed.x)*(1.-S(.04,.16,z)),px*.69);
    luminance=(.14+1.62*bright*bright)*heat*min(1.,radius/width)*(.49+1.35*lane.z);
    float intensity=1.-.537*S(3.51,4.698,t);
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


