#version 410 core
in vec2 q;
flat in vec4 at;
flat in vec4 opt;
uniform float t;
out vec4 frag;
#define S smoothstep
void main(){
 float r=length(q),size=at.x,z=opt.x,f=at.z,m=at.w,seed=at.y;
 float def=1.-m;
 float scatter=exp(-.118*max(0.,z-3.));
 vec3 gold=vec3(1.72,.761,.212);
 vec3 blue=vec3(.29,.682,1.38);
 vec3 hue=mix(blue,gold,S(.091,.142,size)+opt.w*.0);
 if(size==.0){
    float x=.39+2.9*pow(seed,2.);
    float k=exp(-2.46*r*r)*x+exp(-1.3*abs(r-.74)*4.)*.23;
    frag=vec4(mix(blue,gold,step(.28,seed))*k*f*m*m*(2.4+1.33*sin(t*4.+seed*41.)),0.);return;
 }
 if(size<0.){
    float s=abs(q.y);
    float l=sin(1.52*q.x-3.4*t+seed*81.);
    float bend=1.-S(.8,2.,abs(q.x));
    float c=exp(-3.5*s*s)+.15*exp(-.72*s*s);
    frag=vec4(mix(vec3(.46,.73,1.),gold,.4+.32*l)*f*m*scatter*c*(.61+1.2*l*l),.31*m*f*c);return;
 }
 if(r>2.45)discard;
 float feather=.027+def*1.12;
 float alpha=1.-S(m-feather,m+feather,r);
 vec3 n=normalize(vec3(q,sqrt(max(.004,m*m-r*r))));
 vec3 l=normalize(vec3(-opt.y+.018,.115-opt.z,-.66));
 vec3 hf=normalize(vec3(l.xy,1.+l.z));
 float refl=pow(max(0.,dot(n,hf)),29.);
 float rim=pow(1.-n.z,2.1);
 float spec=exp(-33.*abs(r-.71*m-.06*seed))*.25;
 float d=max(0.,dot(n,l));
 vec3 color=hue*(.036+.55*d+.42*rim+3.38*rim*d+spec);
 color+=vec3(1.46,1.61,1.77)*refl*2.8+hue*.15*(1.+sin(seed*81.-t*3.8))*pow(n.z,8.);
 color=mix(color,hue*.53,def);
 float c=(.48*exp(-1.46*r*r)+.04*exp(-.65*r*r))*m*m;
 vec3 rgb=mix(color*scatter,hue*1.36,opt.w)*(alpha*m)+hue*c*scatter;
 frag=vec4(rgb*f,alpha*f*m*.97);
}
