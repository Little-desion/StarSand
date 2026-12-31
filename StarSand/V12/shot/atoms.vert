#version 410 core
in vec4 ca,cb;
uniform float t,dist,H;
uniform vec2 off;
out vec2 q;
flat out vec4 at;
flat out vec4 opt;
#define S smoothstep
mat2 rot(float a){float u=sin(a),v=cos(a);return mat2(v,u,-u,v);}
vec3 pos(vec3 p,float stream){
 float a=t-14.5;
 p.xy=rot(.084*p.z-.148*a-.065*a*a*stream)*p.xy;
 p.xy-=vec2(.21*sin(a*.79),.167*cos(.82*a));
 p.z-=dist;
 p.xy+=vec2(.012*a*a,.071*a)*stream;
 return p;
}
void main(){
 bool micro=ca.w==0.;
 bool edge=ca.w<0.;
 float seed=cb.w;
 float dissolve=S(15.63+1.15*seed,17.46+seed*1.05,t);
 vec3 a=pos(ca.xyz,float(micro)),b=pos(cb.xyz,float(micro));
 float z=a.z;
 float f=S(.48,2.24,z)*(1.-S(9.,17.,z))*S(13.02,14.71,t);
 if(edge) f*=S(.74,2.89,b.z)*(1.-dissolve);
 else if(!micro)f*=1.-S(16.45+seed,18.7+seed,t);
 else f*=1.-S(20.05,23.65,t);
 if(f<.001||a.z<.19||b.z<.19){gl_Position=vec4(3.,3.,1.,1.);return;}
 if(!micro)f=0.;
 float drift=dissolve*(1.-float(micro))*(1.-float(edge));
 a.xy+=drift*vec2(.37*seed-.052,.21-.54*seed);
 vec2 u=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
 vec2 center=a.xy*1.37/a.z+off;
 float radius=1.37*(micro?(.0014+.015*pow(seed,8.)):abs(ca.w)*(1.-drift*.87))/z;
 float spread=abs(1./z-.209)*.037+.49/H;
 float width=radius+spread;
 float k=radius/width;
 vec2 loc=center;
 if(edge){
    vec2 d=(b.xy/b.z-a.xy/a.z)*1.37;
    loc+=d*(.5+.5*u.x)+normalize(vec2(-d.y,d.x))*u.y*width*2.;
    q=u*2.;
 }else{
    loc+=u*width*2.46;
    q=u*2.46;
 }
 at=vec4(ca.w,seed,f,k);
 opt=vec4(z,center,drift);
 gl_Position=vec4(loc*vec2(1.125,2.),.2,1.);
}

