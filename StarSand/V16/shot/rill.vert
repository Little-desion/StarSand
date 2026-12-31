#version 410 core
uniform float t,fl;
uniform mat3 view;
uniform vec3 eye;
in vec3 pos,norm;
in vec4 p,m;
out vec3 n,world,local;
out float depth;
flat out vec4 params;
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float heap(float a,float r){return .682-.666*sqrt(.0001+r*r)+.039*sin(r*(2.12*cos(a)-2.5*sin(a)))*sqrt(r);}
void main(){
    float q=fract(p.x+(t-50.)*(.257+.051*p.y));
    float a=p.z*6.283185;
    float age=q/.452;
    float radius=(.020+.033*q)*sqrt(p.y);
    float hit=heap(a,radius);
    float after=max(0.,age-1.);
    float y=5.141-(5.141-hit)*age*age;
    float size=.00233+.00373*p.w*p.w;
    float rot=age*(.91+5.61*m.z)+m.x*27.47;
    float proj=1.;
    if(m.w<.5){
        radius=.012+.926*p.x;
        y=heap(a,radius)-.0021;
        rot=m.x*27.;
        size*=1.48;
        proj=1.-smoothstep(52.16,53.253,t);
    }else if(after>0.){
        float push=1.-exp(-after*(1.587+1.761*m.y));
        radius+=push*(.531+p.w*1.29);
        a+=.121*sin(2.2*a+.66*push+1.7*p.w)*push;
        float hop=abs(sin(after*(24.+38.*m.z)))*exp(-after*16.)*(.018+.068*p.x);
        y=heap(a,radius)+hop+.0021;
        proj=1.-smoothstep(.414,.86,after);
        proj*=1.-smoothstep(.037,.167,radius*(sin(a)-.36*cos(a)));
        proj*=1.-smoothstep(53.18,54.27,t);
    }else{
        radius+=.003*age*sin(61.*p.z+age*6.+t*2.19);
        radius+=.004*age*age*(.37+p.y);
        if(m.w>1.5)radius+=.051*pow(age,3.)*m.x;
    }
    if(m.w>1.5)size*=1.18;
    vec3 u=vec3(radius*cos(a),y,radius*sin(a));
    u.x+=.0048*sin(y*3.11+t*4.14)*smoothstep(.71,1.1,y);
    vec3 k=vec3(1.1,.818+.37*m.x,.871+.38*m.z);
    local=pos;
    vec3 w=pos*k;
    n=norm/k;
    w.xy=R(rot)*w.xy;n.xy=R(rot)*n.xy;
    w.yz=R(rot*.715)*w.yz;n.yz=R(rot*.715)*n.yz;
    float dist=length(eye-vec3(8.7,1.,27.306));
    world=u+size*w*proj*(1.-smoothstep(58.47,58.78,t))*(1.+smoothstep(3.,17.,dist)*.61);
    vec3 pc=view*(world+vec3(8.7,0.,27.306)-eye);
    params=vec4(m.xyz,p.w);
    depth=pc.z;
    gl_Position=vec4(pc.xy*fl*vec2(1.125,2.),pc.z*.9999-.033,pc.z);
}
