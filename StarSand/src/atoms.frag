#version 410 core
in vec2 local;
flat in vec3 meta,cen;
uniform float t;
uniform sampler3D dust;
out vec4 frag;
#define S smoothstep
#define sq(x) ((x)*(x))
#define ga(x) exp(-sq(x))
void main(){
 vec2 p=local;
 float r2=dot(p,p);
 if(r2>1.)discard;
 float d=sqrt(r2);
 float zz=sqrt(1.-r2);
 vec3 n=vec3(p,zz);
 vec3 view=normalize(vec3(-cen.xy,cen.z));
 vec3 ref=reflect(-view,n);
 float z=cen.z-meta.x*zz;
 float fz=S(.06,.62,z)*(1.-S(4.,18.,z));
 float noise=texture(dust,(n*4.5+t*.7+cen)/128.).r;
 float noise2=texture(dust,(n*14.+cen*.5+t*1.8)/128.).b;
 float hero=meta.z;
 vec3 aqua=mix(vec3(.013,.092,.39),vec3(.04,.51,.98),meta.y);
 vec3 tint=mix(aqua,vec3(1.,.23,.017),hero);
 float f=pow(1.-zz,2.);
 vec3 color=tint*(.03+.055*noise+.29*pow(zz,8.))*(.12+meta.y*.4);
 color+=tint*(f*1.45+pow(f,5.)*.94+ga((d-.87)*15.)*.26)*(1.4-p.x-.5*p.y);
 float r=.68*ga((ref.y-.56)*14.)+.42*ga((ref.y-.34)*12.)+.18*ga(ref.x*19.);
 vec3 light=mix(vec3(.64,.9,1.12),vec3(1.1,.71,.29),hero);
 color+=light*r*max(0.,.72-.94*ref.x)*S(.0,.58,ref.z);
 color+=light*(4.2*pow(max(0.,dot(ref,normalize(vec3(-.76,.62,.7)))),63.)+1.22*pow(max(0.,dot(ref,normalize(vec3(.68,.81,-.53)))),25.));
 float u=length(p-vec2(.07,-.17));
 color+=light*(.48+.5*noise)*ga((u-.54)*10.)*S(.34,.87,-p.y);
 color+=tint*(.3+.8*meta.y)*ga(length(p)*3.24)*(.22+noise2);
 color+=tint*(.12+.68*noise2)*ga((d-.71)*15.)*max(0.,p.x);
 color+=hero*(tint*(.37+1.12*noise*.7+noise2*.81)+vec3(3.,2.4,.67)*(.33+.81*noise)*ga(u*2.8)+vec3(1.,.5,.14)*ga((d-.82)*18.));
 color=mix(vec3(.002,.009,.029)+tint*.022,color*(.67+.33*hero),fz);
 gl_FragDepth=S(0.,29.,z);
 frag=vec4(color,z);
}
