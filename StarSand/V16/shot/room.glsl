const vec3 INK=vec3(.009,.017,.031);
const vec3 CYAN=vec3(.29,.718,1.18);
const vec3 HONEY=vec3(1.27,.459,.097);
const vec3 ICE=vec3(.68,.822,1.);
const vec3 PALE=vec3(1.12,.949,.773);
const vec3 CU=vec3(.955,.413,.183);
float ring(float a,float w){return ga(a/w);}
float luma(vec3 v){return dot(v,vec3(.212,.715,.073));}
float arc0(float angle,float amount){return pow(max(.0,cos(angle)),amount);}
vec3 reflected(vec3 q,vec3 p,float rough){
 float a=atan(q.x,q.z);
 float v=q.y;
 float facet=sin(5.*a+.177*p.y-.08*p.x);
 float flare=ga((v-.75)*4.24);
 vec3 c=vec3(.005,.009,.018)+vec3(.015,.031,.067)*S(-.24,.51,v);
 float blue=arc0(a-.65,3.);
 float warm=arc0(a+1.4,3.);
 float ceiling=sin(v*16.+.47*sin(5.*a+.22)+.117*p.y);
 c+=vec3(.018,.084,.163)*ga(1.44*(v-.18))*(.17+blue);
 c+=ICE*(.24*flare+.131*ga((v+.43)*11.));
 c+=vec3(.86,.75,.675)*.18*ga(v*5.)*(.03+warm);
 c+=CYAN*.496*arc0(a+2.362,16.);
 c+=ICE*(.22+.46*blue)*ring(facet,.081+rough)*S(-.52,-.196,v)*(1.-S(.456,.84,v));
 c+=3.96*ICE*ring(v-.516+.057*cos(a*2.2)+.024*p.x,.018+.135*rough)*(.095+.905*arc0(a+1.35,2.));
 c+=2.16*vec3(.941,.962,1.)*ring(v-.874-.02*sin(9.*a),.014+.083*rough);
 c+=2.486*CYAN*ring(facet-.279,.045+rough)*(.16+.97*blue)*S(-.72,-.27,v);
 c+=vec3(2.73,1.83,.96)*arc0(a-.91+.04*p.y,39.)*(.315+.685*ring(ceiling,.21+rough));
 c+=PALE*ring(v+.414-.142*sin(1.93*a),.017+.11*rough)*(.18+warm);
 c+=HONEY*(.88*ring(v+.09+.24*sin(a+.81),.018+.14*rough)+.13*ring(v+.59,.31));
 c+=HONEY*(1.8*arc0(a-2.63+.07*p.x,78.)+.56*arc0(a+.221,.1)*ga((v+.87)*19.));
 c+=ICE*2.2*ring(sin(a*2.0+.13*p.x-.06*p.z),.089+rough)*S(-.459,.28,v);
 return c*mix(1.,.74,rough);
}
vec3 airlight(vec3 c,vec3 ro,vec3 rd,float depth){
 float r=length(ro.xz-vec2(0.,14.));
 float sun=pow(max(.0,dot(rd,normalize(vec3(-.431,.351,.884)))),7.);
 vec3 fog=INK+CYAN*(.058+.387*sun);
 fog+=vec3(.26,.054,.012)*exp(-max(.0,ro.y+rd.y*depth)*.5);
 float haze=1.-exp(-.0058*pow(max(.0,depth-.3),1.43));
 float rays=.3+.7*sq(sin(rd.x*16.+rd.y*3.714-.22*ro.x+.23));
 return mix(c,fog,haze)+CYAN*.082*sun*rays*S(.2,6.,depth);
}
vec3 rainbow(float x){
    return vec3(.151)+vec3(.627,.627,.677)*pow(.5+.5*cos(vec3(.0,1.94,4.417)+x),vec3(2.3));
}
