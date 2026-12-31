//BANK
float epoch;
vec3 L=vec3(.11,-.62,.77);
vec2 curl(vec2 x,float u){
 float r=length(x);
 return R(-u*(.04+.61/(1.+r*r)))*x;
}
float power(vec2 u){
 vec2 a=curl(u,.59*epoch);
 vec2 q=vec2(fb2(a*3.73),fb2(a*2.63+19.));
 vec2 w=vec2(fb2(6.39*a+q*3.6),fb2(5.4*a-q*1.7));
 float b=fb2(a*11.+3.81*w+.141*q);
 return .56*b+.21*q.x+.37*w.y;
}
vec3 copper(vec2 pt,vec3 dir){
 vec2 hub=vec2(.486,1.16);
 vec2 p=pt-hub;
 float r=length(p);
 float angle=atan(p.y,p.x);
 float pressure=pow(sat(.5+.44*sin(22.*r-6.*epoch+.3*sin(angle*11.))),2.);
 float aim=power(p*.77+vec2(.17,.26));
 vec2 u=curl(p,.79*epoch);
 float lane=fb2(u*2.88+.66*aim);
 float m=fb2(u*24.+lane*5.+aim*6.);
 float fissure=ga((m+.31*aim-.65)*34.);
 float edge=abs(aim-.491+.16*m);
 float vein=exp(-38.*edge);
 float ring=fb2(vec2(4.*r+.3*aim,5.1-.197*epoch));
 float molten=S(.464,.844,aim+lane*.341+.083*m);
 vec3 n=normalize(vec3(aim-.56,.48+lane*.23,m-.5));
 float glare=pow(max(.0,dot(reflect(dir,n),vec3(.228,.32,.918))),7.);
 float impact=exp(-r*1.16)*ease(68.37,69.69);
 float current=exp(-abs(pt.x+.139+.286*sin(3.1*pt.y)-.19*aim)*6.7);
 float spot=S(.41,.73,ring+.13*m);
 float raw=.17+.21*lane+molten*(.46+2.29*sq(ring)+.38*m)+vein*1.21+.24*fissure;
 raw+=impact*(1.3+3.27*pressure+2.18*spot)+glare*2.8;
 raw*=.052+.561*S(.32,.787,aim+.13*lane);
 vec3 color=hot(.493*raw)+vec3(.016,.009,.017);
 color*=mix(vec3(1.,.641,.412),vec3(1.1,.833,.691),impact);
 float blade=ease(72.713,73.93);
 float silver=blade*smoothstep(.302,.556,aim+.21*m);
 vec3 silverTone=vec3(.034,.061,.104)*(.31+.784*aim)+vec3(1.32,1.69,1.95)*(.437*vein+.081*ring*ring+.767*pow(glare,8.));
 silverTone+=vec3(1.3,1.,.76)*current*(.66+1.749*fissure+.32*pressure);
 silverTone*=vec3(.906,.91,.949)*(.26+.82*lane);
 vec3 refl=reflect(dir,n);
 silverTone+=vec3(1.88,.481,.073)*ga((refl.y-.393)*11.)*sat(1.41*ring);
 silverTone+=vec3(1.231,1.41,1.83)*ga((refl.x+.369)*9.6);
 color=mix(color,silverTone,silver*.986);
 color+=vec3(1.37,.473,.114)*(.04+.38*pressure)*impact*(1.-silver);
 return color;
}
float bath(vec2 p){
 float r=length(p-vec2(.42,1.23));
 return .036*(fb2(p*4.31+.237*epoch)-.47)+.034*sin(19.*r-8.*epoch)*exp(-1.017*r)*ease(68.39,69.21)+.019*sin(p.y*6.37-1.913*epoch);
}
void main(){
 epoch=t-67.;
 vec3 dir=cameraRay(uv);
 float z0=eye.y/max(.002,-dir.y);
 vec2 p=eye.xz+dir.xz*z0;
 for(int i=0;i<3;i++){
    z0=(eye.y-bath(p))/max(.005,-dir.y);
    p=eye.xz+dir.xz*z0;
 }
 float rz=length(p-vec2(0.,1.187));
 float alpha=S(4.674,4.713,rz);
 vec3 c=vec3(.0);
 if(alpha<1.)c=copper(p,dir);
 if(alpha>0.){
    vec2 off=eye.xz-vec2(0.,1.187);
    float a=dot(dir.xz,dir.xz);
    float b=dot(dir.xz,off);
    float d=(-b+sqrt(abs(b*b-a*(dot(off,off)-4.71*4.71))))/max(.001,a);
    vec3 q=eye+dir*d;
    float y=q.y;
    vec2 u=vec2(atan(q.x,q.z-1.187)*4.71,y);
    float tiles=smoothstep(.014,.047,abs(fract(u.y*.772)-.5))*smoothstep(.006,.024,abs(fract(.31*u.x+.21*floor(u.y*.772+.5))-.5));
    float n=fb2(u*1.383);
    float m=fb2(u*6.67+.76*n);
    float grunge=fb2(u*28.11+1.15*m);
    float melt=exp(-max(.0,y)*2.3);
    float reflecting=fb2(vec2(u.x*.574,y*.341-.216*epoch));
    float soot=(.36+1.31*n*n)*(.17+m+.44*grunge)*(.52+.533*tiles);
    vec3 kiln=vec3(.032,.013,.011)*soot;
    kiln+=hot((.12+.71*reflecting)*melt*(.35+soot+1.8*reflecting));
    kiln+=vec3(1.71,.292,.027)*ga((y-.14)*9.3)*(1.+3.47*sq(grunge));
    kiln+=vec3(.396,.108,.044)*ga((y-3.53)*2.3)*sq(m);
    kiln+=vec3(.791,.269,.053)*ga((y-3.478)*82.)*(.38+.79*n);
    float streak=ga((fract(.292*u.x)-.5)*22.);
    kiln+=vec3(.987,.247,.043)*streak*(.085+.51*reflecting)*(.31+sq(m));
    c=mix(c,kiln,alpha);
 }
 vec3 vap=vec3(dir*4.69)+vec3(.19,-.491,.29)*epoch;
 float smoke=fb(vap+.874*V(2.58*vap));
 c+=vec3(.822,.162,.021)*(.013+.245*sq(smoke))*(.21+.746*S(-.71,-.07,dir.y));
 frag=vec4(c,1.);
}


