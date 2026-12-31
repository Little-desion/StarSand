uniform sampler2D grit;
float shore(float z){return 1.64+.37*sin(.93*z)+.39*sin(.46*z)+.86*sin(.125*z);}
float ripples(vec2 x) {
 vec2 p=R(.48)*x;
 float w=p.y*36.4+1.02*sin(p.x*6.17)+2.8*sin(1.33*p.x+1.6*p.y)+.38*sin(p.x*12.55+p.y*4.2);
 float ch=fb2(x*2.12);
 w+=2.38*ch+.4*sin(5.*p.x+8.*p.y)+.72*fb2(12.*p);
 return .00327*(sin(w)+.145*sin(2.*w+.9)+.057*sin(3.*w+1.5))*(.29+1.06*S(.25,.7,ch));
}
float sandLevel(vec2 p){
 float w=shore(p.y)-p.x;
 float a=.098*w;
 float b=.083*sin(p.y*2.14-.58*p.x)*cos(p.x*1.55)-.072*sin(p.x*1.61-p.y*.24);
 float c=.42*sin(.41*p.y+1.37+.15*p.x)-.16*sin(.91*p.y+.89*p.x);
 float level=a+S(.26,2.85,w)*b+S(3.,6.55,w)*c;
 level+=S(3.,10.,w)*(.82+.5*sin(.8*p.x+.23*p.y));
 float small=ripples(p);
 float dist=length(p);
 float mound=.00226*exp(-dist*dist*908.);
 return level+S(.62,1.51,w)*small*(1.-S(4.,13.4,dist)) +mound;
}
float noiseH(vec2 p){
 vec2 q=p*2200.+182.;
 return (.54*N2(q)+.33*N2(q*2.27)+.13*N2(q*5.2)-.482);
}
float beach(vec2 x){
 float a=sandLevel(x);
 if(focus<.92){
   float k=1.-S(.34,.92,focus);
   a+=.00028*noiseH(x)*k;
   float h=textureLod(grit,x/.0571,0.).r;
   a+=.000161*(h-.46)*k;
 }
 return a;
}
float baseHeight(){return beach(vec2(0.))+.000015*ease(11.71,13.81)+.000239*(1.-ease(11.71,13.81));}
vec3 relativeCamera(){return vec3(.0,baseHeight(),.0)-transpose(view)*vec3(.0,.0,focus);}
