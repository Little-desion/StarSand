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
//LAW
vec3 pos(float u){
    float h=parcel(u);
    float a=axisOf(h,u);
    float z=6.283185*home.x;
    vec3 p=vec3(0.);
#if CASE==0
    // First fragments jump from points on the moving surface.
    float b=u-(144.46+.941*home.z);
    float r=.016+.132*pow(home.y,1.8)+max(.0,b)*(.066+.232*sq(vary.y));
    p=vec3(1.087+b*(.018+.281*home.w)+.027*sin(7.*z),r*cos(z)+.039*b,r*sin(z));
#elif CASE==1
    // Small plumes from other latitudes cross the line of sight.
    float j=floor(13.*home.x);
    float b=(u-144.69)-home.w*.611;
    float theta=2.399963*j+.11*sin(j*4.78);
    float radius=(.108+.51*fract(j*1.374))*(.69+.144*b);
    float span=.007+.051*home.z*home.z;
    float arc=(home.y-.45)*span;
    float vel=.082+.203*fract(.3197*j)+.025*home.z;
    float x=1.011+b*vel+arc*.3;
    vec2 yz=rot(theta+arc*4.+.19*sin(7.*x-.62*b))*
       vec2(radius+span*(vary.x-.51)+.012*sin(x*21.7+.25*b+j*2.),.012*cos(x*29.36+.54*b+j));
    p=vec3(x,yz);
#elif CASE==2
    // A sparser field approaching at a variety of depths, with an axial gap
    // for the two mineral-bearing wakes.
    float b=u-145.;
    float radius=(.041+.728*pow(home.z,1.66))*(1.+.042*b);
    float delta=1.13+b*(.037+.276*home.y)+(home.w-.5)*.393;
    p=vec3(delta,radius*cos(z),radius*sin(z));
#elif CASE==3
    // Entrained particles: the silver and amber eddies in the last wave.
    float distance=.337*sq(home.y);
    float age=u-145.12;
    float omega=7.41*distance-.86*age+vary.x*.4;
    float seed=clamp((u-144.)*.152,.0,1.);
    float width=.023-.005*seed;
    float r=width*sqrt(home.w)*(.29+.62*vary.z+2.77*distance);
    float x=h-distance+.008*(home.z-.4)+.0021*age*(home.z-.36);
    float turn=distance/width;
    vec2 w=vec2(.447*cos(.914*turn-.471*(u-142.)),.481*sin(.927*turn-.624*(u-142.)));
    vec2 b=vec2(.009,.0)+w*(.44+.114*turn)*width;
    if(vary.y<.364)b+=width*(vec2(.283,-.801)-vec2(.34*sin(1.6*turn-.242*(u-142.)),.185*sin(.817*turn-.41*(u-142.))));
    b+=r*vec2(sin(z+.47*omega),cos(z+.46*omega));
    p=vec3(x,b);
#else
    float m=home.z*2.-1.;
    float l=sqrt(max(.0,1.-m*m));
    vec3 dir=vec3(cos(z)*l,sin(z)*l,m);
    float b=u-154.;
    float d=(.703+pow(home.y,3.37)*1.84)*(1.953+.092*b);
    p=dir*d*vec3(1.,1.388,.697);
    p.x+=.26*b*home.w;
    p.yz=rot(.081)*p.yz;
#endif
    p.xz=rot(a)*p.xz;
    return p;
}
void main(){
    gl_Position=vec4(4.,.0,.0,1.);ink=vec3(.0);
    vec3 ro=(eye-birth)/17.5;
    vec3 x=pos(t);
    vec3 q=view*(x-ro);
    if(q.z<.023||abs(q.x)*fl>.947*q.z||abs(q.y)*fl>.582*q.z)return;
    float d=length(x);
    float gain=.0;
    float r=.00025;
    float silver=.0;
    float power=pow(vary.w,5.41);
#if CASE==0
    float b=t-(144.46+.941*home.z);
    gain=S(.0,.31,b)*(1.-S(.54,4.71,b))*(.116+1.01*power);
    r=.000171+.000496*sq(vary.x);
    silver=S(.61,.911,vary.y);
#elif CASE==1
    gain=S(144.62,146.89,t)*(1.-S(153.71,159.35,t))*(.058+.42*power);
    r=.000082+.000287*sq(vary.y);
    silver=S(.364,.41,fract(floor(13.*home.x)*.68231));
#elif CASE==2
    gain=S(144.83,147.12,t)*(1.-S(156.,161.73,t))*(.016+1.19*power);
    r=.000083+.00131*pow(vary.z,13.4);
    silver=S(.463,.873,vary.y);
#elif CASE==3
    gain=S(144.04,147.57,t)*(1.-S(158.3,165.81,t))*(.011+.281*power)*(.32+1.11*home.z);
    gain*=.631+.36*sin(12.31*home.y+.941*t+3.67*vary.z);
    r=.000049+.000186*sq(vary.x)+.000154*power;
    silver=1.-S(.34,.41,vary.y);
#else
    gain=S(154.4,159.34,t)*(1.-S(165.86,171.04,t))*(.021+1.917*power);
    r=.000361+.00447*pow(vary.z,5.72);
    silver=S(.372,.619,vary.y);
#endif
    if(gain<.0012)return;
    vec3 tint=mix(mix(vec3(1.37,.241,.024),vec3(2.6,1.386,.41),vary.x),mix(vec3(.092,.611,1.531),vec3(.93,1.64,2.15),vary.x),silver);
    // At close range the angular size and depth blur overtake any motion blur.
    vec3 p=view*(pos(t-.012)-ro);
    vec2 delta=fl*(q.xy/q.z-p.xy/p.z);
    #if CASE==3
    delta*=.187;
    #endif
    float speed=length(delta);
    vec2 dir=speed>.00001?delta/speed:vec2(1.,0.);
    float rr=r*fl/q.z;
    float blur=.00077*min(19.,abs(1.-.047*focus/q.z));
    float w=max(.683/H,rr)+blur;
    float span=w+min(.043,speed*.47);
    vec2 c=vec2(2.*float(gl_VertexID&1)-1.,2.*float(gl_VertexID>>1)-1.);
    vec2 uv=q.xy*fl/q.z+dir*c.x*span+vec2(-dir.y,dir.x)*c.y*w;
    ink=tint*gain*min(1.63,2.17*rr*rr/(w*span))*S(.032,.101,q.z);
    coord=c;k=w/span;
    gl_Position=vec4(uv*vec2(1.125,2.),0.,1.);
}
