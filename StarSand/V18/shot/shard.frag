#version 410 core
uniform sampler3D dust;
uniform vec3 eye;
in vec3 world,n,v;
flat in vec4 mark;
out vec4 frag;
vec3 noisev(vec3 q){return textureLod(dust,q/128.,0.).rgb-.5;}
void main(){
 if(world.y<-.014)discard;
 vec3 q=v+mark.xyz*39.;
 vec3 stone=noisev(q*1.34)+.48*noisev(q*7.);
 vec3 normal=normalize(n+.191*noisev(q*21.)+.163*noisev(q*4.21));
 float sparkle=pow(max(.0,dot(reflect(normalize(world-eye),normal),vec3(.177,-.64,-.747))),26.);
 float f=max(.0,dot(normal,vec3(-.473,.269,-.838)));
 float l=max(.0,dot(normal,vec3(-.214,-.965,.159)));
 vec3 mineral=mix(vec3(.039,.018,.011),vec3(.476,.241,.096),smoothstep(.1,.98,mark.w))*(.59+.441*stone.y+.41*stone.x+.494*mark.x);
 float glow=exp(-world.y*5.41);
 float rim=pow(max(.0,1.-abs(dot(normalize(world-eye),normal))),3.);
 vec3 color=mineral*(.133+.649*f)+vec3(1.42,.521,.076)*(.023+1.79*l*mineral+1.24*sparkle);
 color+=vec3(1.93,.65,.093)*rim*(.097+.58*l+.21*mark.z);
 color+=vec3(.487,.11,.018)*l*(.6+.73*stone.y+.31*stone.x);
 color+=vec3(2.17,1.063,.207)*glow*(.875+.547*stone.y+2.*l);
 float wet=exp(-abs(world.y)*3.);
 float fracture=length(noisev(q*12.)+.417*noisev(q*31.7));
 vec3 detail=vec3(1.74,.42,.043)*exp(-abs(fracture-.56)*53.)*wet;
 color=mix(color,color*(.812+.265*fracture)+detail*.55, smoothstep(.11,.23,wet));
 frag=vec4(color,1.);
}



