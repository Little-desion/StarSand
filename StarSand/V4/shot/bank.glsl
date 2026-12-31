uniform float focus,fl;
uniform mat3 view;
uniform vec3 eye;
uniform sampler2D skyMap;
const vec3 sun=vec3(.157,.092,.9833);
vec3 cameraRay(vec2 p){
 return normalize(transpose(view)*vec3(fixuv(p),fl));
}
vec2 project(vec3 p){
 vec3 a=view*(p-eye);
 return vec2(.5)+a.xy*fl*vec2(.5625,1.)/a.z;
}
vec3 skylight(vec3 d) {
 float y=max(.0,d.y);
 float h=atan(d.x,d.z)-.158;
 vec2 texuv=vec2(.60474+.16*h,.5117+.255*(asin(min(y,.9999))-.092));
 vec3 map=textureLod(skyMap,texuv,1.).rgb;
 vec3 sky=min(map*vec3(.114,.081,.082),vec3(3.8,2.38,1.16))+.018;
 float dist=length(d-sun);
 sky+=vec3(1.28,.54,.22)*(.041/(.005+dist*dist*3.8)+33.*(1.-S(.0214,.0227,dist)));
 sky+=vec3(.043,.167,.293)*S(.104,.45,y);
 float mist=exp(-y*36.);
 sky=mix(sky,vec3(.87,.526,.263),mist*.42);
 return sky;
}
vec3 horizon(vec3 d){
 float x=atan(d.x,d.z);
 vec3 c=skylight(d);
 for(int i=0;i<3;i++){
   float j=float(i);
   float n=fb2(vec2(x*8.,6.39*j));
   float h1=.011+.092*(n-.39)+.014*sin(12.*x-j*.83)+.023*ga((x+.172-j*.1)*6.);
   h1+=.012*(fb2(vec2(x*75.,12.41*j))-.5);
   h1*=1.-S(-.19-.113*j,.18-.15*j,x);
   h1+=S(.287+.14*j,.67+.18*j,x)*(.039+.11*n);
   vec3 haze=mix(vec3(.28,.154,.118),vec3(.031,.034,.049),j*.44);
   c=mix(c,haze*(.74+.56*n)+vec3(.27,.119,.036)*exp(-abs(x-.16)*7.),1.-S(h1-.002,h1+.002,d.y));
 }
 return c;
}
