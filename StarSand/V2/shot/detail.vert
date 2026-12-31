in vec3 location,norm;
in vec4 position,gritSeed;
flat out vec4 mineral;
out float crest;
in vec2 coord;
uniform bool shell;
out vec2 coord0;
out vec3 normal,local,I;
out float depth;
void main(){
 vec3 world;
 local=location;coord0=coord;
 mineral=gritSeed;crest=0.;
 if(!shell){
    vec2 p=position.xy;
    float r=position.z;
    float u=gritSeed.x*6.2831853;
    vec3 scale=vec3(.78+.47*gritSeed.y,.62+.41*gritSeed.w,1.16);
    vec3 x=location*scale;
    normal=norm/scale;
    x.xy=R(u*3.7)*x.xy;normal.xy=R(u*3.7)*normal.xy;
    x.xz=R(u)*x.xz;normal.xz=R(u)*normal.xz;
    float dist=length(p)*(.88+.35*gritSeed.y+.22*(N2(p*1700.)-.5));
    float rise=ease(12.23,13.62)*(1.-S(.0026,.0081,dist));
    float h=sandLevel(p)+.000263*noiseH(p);
    crest=x.y+position.w;
    world=vec3(p.x,h+(position.w-(1.-rise)*1.9)*r,p.y)+x*r;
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
