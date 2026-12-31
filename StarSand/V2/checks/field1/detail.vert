in vec3 location,norm;
in vec2 coord;
uniform bool shell;
out vec2 coord0;
out vec3 normal,local,I;
out float depth;
void main(){
 vec3 world;
 local=location;coord0=coord;
 if(!shell){
    vec3 scale=vec3(1.13,.82,1.);
    vec3 x=location*scale;
    normal=norm/scale;
    x.xy=R(-.21)*x.xy;normal.xy=R(-.21)*normal.xy;
    x.xz=R(.43)*x.xz;normal.xz=R(.43)*normal.xz;
    world=vec3(.0,baseHeight()-.000092,.0)+x*.000479;
 }else{
    vec3 q=location-vec3(4.23,.32,-6.52);
    q.xz=R(3.15)*q.xz;
    normal=norm;normal.xz=R(3.15)*normal.xz;
    q.y+=.25;
    vec2 origin=vec2(.058,.043);
    world=vec3(origin.x,beach(origin),origin.y)+q*.0081;
 }
 I=world-relativeCamera();
 vec3 v=view*I;
 depth=v.z;
 gl_Position=vec4(v.xy*vec2(1.125,2.)*fl,.9999*v.z-.000001,v.z);
}
