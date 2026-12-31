#version 410 core
uniform float t,H,fl;
uniform mat3 view,view1;
uniform vec3 eye,eye1;
uniform sampler2D hill;
in vec4 a,b;
out vec2 st;
flat out vec4 shape,shade;
flat out vec4 properties;
float sat(float x){return clamp(x,0.,1.);}
float g(float x){return exp(-x*x);}
vec3 point(float u){
    float w=a.x+u*(.76+.52*b.x+.084*sin(a.z*8.91+b.y*2.));
    float l=a.z-u*(.055+.225*b.z);
    float free=smoothstep(-.6,.9,l);
    float turbulence=.103*sin(3.1*l+3.7*w-u*1.2)+.053*sin(l*7.8-w*6.69+u*1.852);
    float high=smoothstep(.04,.86,b.w);
    float altitude=-abs(l)*.344+.076*l+mix(.136,.074,free)+.071*cos(2.3*l)+.126*free;
    altitude+=min(.22,.158*w)-.105*w*w+turbulence+(.18+.398*high+.186*free)*a.y;
    altitude-=u*(.065+.083*high);
    return vec3(.763*w+.646*l,8.73+altitude,-.646*w+.763*l);
}
void main(){
    gl_Position=vec4(4.,4.,0.,1.);
    float u=t-38.61;
    vec3 pos=point(u);
    vec3 v=view*(pos-eye);
    float z=v.z;
    if(z<.107 || z>5.8 || abs(v.x)>1.024*z || abs(v.y)>.63*z) return;
    vec2 p=fl*v.xy/z;
    vec2 ss=p*vec2(.5625,1.)+.5;
    float across=dot(pos.xz,vec2(.763,-.646)),along=dot(pos.xz,vec2(.646,.763));
    float cover=smoothstep(-.62,-.035,across)*(1.-smoothstep(.85,2.5,across));
    float hillZ=textureLod(hill,ss,0.).a;
    float visible=smoothstep(.003,.069,hillZ-length(v));
    float shear=sin(1.26*u-across*2.3+along*4.2-6.63*pos.y);
    float bank=clamp(.62+.25*shear+.17*cos(9.3*across-7.1*pos.y-u*3.8),.11,1.);
    float wake=smoothstep(34.,37.5,t);
    float rise=smoothstep(35.38,38.86,t);
    float ribbon=.5+.5*sin(along*4.6-7.39*pos.y+2.63*(across-u));
    float density=mix(cover,.65+.35*cover,rise)*(.67+.57*ribbon);
    density+=.317*smoothstep(34.2,36.85,t)*(1.-smoothstep(36.98,37.98,t))*bank;
    density*=wake*(.41+.55*rise)*visible*smoothstep(.13,.42,z)*(1.-smoothstep(2.85,5.79,z));
    density*=1.-smoothstep(39.51,41.89,t+.45*(b.x-.57));
    if(density<.003)return;
    vec3 next=view1*(point(u+.008)-eye1);
    vec2 dp=fl*next.xy/max(.02,next.z)-p;
    float span=length(dp);
    vec2 dir=dp/max(1.e-7,span);
    float focus=mix(1.68,.782,smoothstep(35.,38.79,t));
    focus+=1.64*smoothstep(39.16,41.84,t);
    float blur= .00055*abs(1./focus-1./z)+.37/H;
    float rad=a.w*fl/z*(.296+.631*smoothstep(35.47,39.1,t)+.318*smoothstep(38.86,40.17,t));
    float angle=b.w*28.8+u*(.713+b.y*3.16);
    float full=rad*(.93+.118*sin(angle));
    float edge=rad*(.51+.49*abs(cos(angle+b.z)))+blur;
    float gust=smoothstep(36.19,38.34,t)*(1.-smoothstep(39.98,41.11,t));
    float stretch=(.215+.414*gust)*span;
    float size=full+stretch+blur;
    float cov=min(1.,full*rad/(edge*size));
    vec2 corner=vec2(2*(gl_VertexID&1)-1,2*(gl_VertexID>>1)-1);
    vec2 q=(dir*size*corner.x+vec2(-dir.y,dir.x)*edge*corner.y)*1.53;
    float light=sat(.54+.32*sin(angle)+.18*b.w+.197*shear+.17*cos(2.*angle));
    float sand=smoothstep(39.59,40.92,t+1.14*(b.y-.5)+.66*(b.x-.5)+.29*shear);
    float opacity=min(.98,(1.18+.41*gust)*density*pow(cov,.738)*(.235+.85*bank)*(.79+.21*b.z));
    st=corner*1.53;
    shape=vec4(full/(full+blur),opacity,stretch/size,b.x);
    shade=vec4(light,sand,b.w,b.z);
    properties=vec4(cos(angle),sin(angle),z,bank);
    gl_Position=vec4((p+q)*vec2(1.125,2.),0.,1.);
}
