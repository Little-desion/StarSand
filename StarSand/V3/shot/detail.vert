in vec3 location,norm;
in vec4 position,gritSeed;
flat out vec4 mineral;
out float crest;
in vec2 coord;
uniform bool shell,solar;
uniform sampler2D bedding;
out vec2 coord0;
out vec3 normal,local,I;
out vec3 shadowpos;
out float depth,loft;
const vec3 L=vec3(.49,.36,1.);
vec3 lightSpace(vec3 a){
 vec3 dir=normalize(L);
 vec3 right=normalize(cross(vec3(0.,1.,0.),dir));
 vec3 up=cross(dir,right);
 return vec3(dot(right,a),dot(up,a),-dot(dir,a))*vec3(105.,127.,81.);
}
void main(){
 vec3 world;
 local=location;coord0=coord;
 mineral=gritSeed;crest=0.;loft=0.;
 vec3 origin=vec3(0.,sandLevel(vec2(.0)),0.);
 if(!shell){
    vec2 p=position.xy;
    float r=position.z;
    float u=gritSeed.x*6.2831853;
    vec3 scale=vec3(.82+.44*gritSeed.y,.57+.51*gritSeed.w,1.16);
    vec3 x=location*scale;
    normal=norm/scale;
    vec2 ground=textureLod(bedding,.5+p/.018,0.).rg;
    float dist=length(p)*(.88+.35*gritSeed.y+.22*(ground.g-.5));
    float rise=ease(12.23,13.62)*(1.-S(.0026,.0081,dist));
    float hg=.001*ground.r+origin.y;
    float depart=17.27+gritSeed.w*1.84+.46*gritSeed.z+p.x*134.+p.y*31.;
    float age=max(0.,t-depart);
    float riding=S(.39,.56,gritSeed.x)*(1.-S(.0036,.0072,dist));
    float fly=age*age*riding;
    loft=S(0.,.43,fly);
    x.xy=R(u*3.7+age*riding*(gritSeed.y*2.2-.7))*x.xy;normal.xy=R(u*3.7+age*riding*(gritSeed.y*2.2-.7))*normal.xy;
    x.xz=R(u+.64*age*riding)*x.xz;normal.xz=R(u+.64*age*riding)*normal.xz;
    crest=x.y+position.w;
    vec3 drift=vec3(-.00043+.00047*gritSeed.w,.00027+.00069*gritSeed.z,.00036+.00094*gritSeed.y)*fly;
    drift.x+=fly*(.00019*sin(t*1.46+p.y*481.)+.000088*age);
    vec3 base=vec3(p.x,hg+(position.w-(1.-rise)*1.93)*r,p.y)+drift;
    world=base+x*r;
 }else{
    vec3 q=location-vec3(4.23,.32,-6.52);
    q.xz=R(3.15)*q.xz;
    normal=norm;normal.xz=R(3.15)*normal.xz;
    q.y+=.25;
    vec2 centre=vec2(.058,.043);
    world=vec3(centre.x,beach(centre),centre.y)+q*.0081;
 }
 shadowpos=lightSpace(world-origin);
 I=world-relativeCamera();
 vec3 v=view*I;
 depth=v.z;
 gl_Position=solar?vec4(shadowpos,1.):vec4(v.xy*vec2(1.125,2.)*fl,.9999*v.z-.000001,v.z);
}
