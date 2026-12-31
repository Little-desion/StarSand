#version 410 core
uniform mat3 view;
uniform vec3 eye;
uniform float fl,t;
uniform int passId,unit;
uniform vec3 shift;
in vec3 loc,axis,hub,extent;
in vec4 feature;
in float phase;
out vec3 P,N0,local;
out float z;
flat out vec4 flag;
flat out vec4 dim;
out float born;
#define S smoothstep
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
vec3 overhead(vec3 p){
 vec3 q=p-shift;
 return vec3((q.x-.631*q.y)/30.,(q.z-.436*q.y)/30.,-q.y/16.);
}
void main(){
 flag=feature;dim=vec4(extent,phase);
 local=loc;
 vec3 p=loc*extent;
 int k=int(feature.x);
 N0=axis;
 if(unit==3||unit==4)N0.x*=sign(extent.x);
 if(unit==0){
    vec3 delta=extent*min(vec3(1.),abs(loc));
    float bevel=min(.034,min(extent.x,min(extent.y,extent.z))*.167);
    p=sign(loc)*(extent-bevel*(vec3(1.)-step(vec3(.98),abs(loc))));
 }
 float a=feature.z;
 p.xz=R(a)*p.xz;
 N0.xz=R(a)*N0.xz;
 p+=hub;
 if(t<96.16&&(k>=10||hub.z>48.49)){gl_Position=vec4(4.,0.,0.,1.);return;}
 if(k>=10||hub.z>48.49)p.y=(p.y+.16)*S(96.19,99.36,t)-.16;
 float qz=p.z;
 float birth0=.0;
 if(k<10&&hub.z<48.5){
    float position=hub.z;
    float kd=feature.w;
    float base=94.49+.0061*max(.0,position)+.073*min(7.4,abs(hub.x))+.047*feature.y;
    float delay=S(3.,34.,position);
    float pace=base+kd*(.28+.43*delay)+delay*2.471;
    float h=pow(S(pace-.346,pace+.384,t),1.46);
    float enabled=S(94.268,94.971,t);
    h*=enabled;
    if(h<.0008){
       gl_Position=vec4(4.,0.,0.,1.);
       return;
    }
    float upper=S(8.,31.,position);
    p.y=(p.y+.042)*h-.042;
    birth0=h;
 }else{
    birth0=1.;
 }
 born=birth0;
 P=p;
 if(passId==2){
    gl_Position=vec4(overhead(p),1.);z=1.;
 }else{
    if(passId==1)p.y=-p.y;
    vec3 q=view*(p-eye);
    z=q.z;
    gl_Position=vec4(q.xy*vec2(1.125,2.)*fl,z-.032,z);
 }
}
