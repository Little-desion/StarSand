#version 410 core
uniform sampler3D dust;
uniform vec3 eye;
in vec3 world,n,v;
flat in vec4 mark;
out vec4 frag;
vec3 noisev(vec3 q){return textureLod(dust,q/128.,0.).rgb-.5;}
void main(){
 if(world.y<-.017)discard;
 vec3 q=v+mark.xyz*39.;
 vec3 stone=noisev(q*1.34)+.48*noisev(q*7.);
 vec3 normal=normalize(n+.191*noisev(q*21.)+.163*noisev(q*4.21));
 float sparkle=pow(max(.0,dot(reflect(normalize(world-eye),normal),vec3(.177,-.64,-.747))),26.);
 float f=max(.0,dot(normal,vec3(-.473,.269,-.838)));
 float l=max(.0,dot(normal,vec3(-.214,-.965,.159)));
 vec3 mineral=vec3(.691,.563,.484)*(.49+.441*stone.y+.41*stone.x+.491*mark.w);
 float glow=exp(-world.y*7.32);
 vec3 color=mineral*(.058+.856*f)+vec3(1.42,.521,.076)*(.023+1.371*l*mineral+3.87*sparkle);
 color+=vec3(2.17,1.063,.207)*glow*(.875+.547*stone.y+2.*l);
 frag=vec4(color,1.);
}


