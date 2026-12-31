#version 410 core
uniform float t,fl,focus;
uniform sampler2D scene,beach;
uniform sampler3D dust;
uniform vec2 res;
in vec3 local,P;
flat in vec4 mat;
flat in vec3 life;
flat in float facet;
out vec4 frag;
#define S smoothstep
#define sat(x) clamp(x,0.,1.)
vec3 radiance(vec3 v, float gold){
    // The slopes reflect midnight cobalt, the sunward sky a warm opening in cloud.
    float c=dot(v,normalize(vec3(.35,.66,.23)));
    float sk=S(-.37,.36,c+.13*v.x);
    float slit=1.-S(.02,.127,abs(c-.254+.254*v.x));
    float sun=pow(sat(dot(v,normalize(vec3(.34,.135,.93)))),17.);
    vec3 warm=mix(vec3(1.,.809,.579),vec3(1.,.476,.142),gold);
    vec3 zenith=mix(vec3(.337,.692,1.26),vec3(.94,.71,.47),gold);
    return mix(vec3(.006,.058,.145),zenith,sk*sk)+warm*(sun*4.95+slit*1.05);
}
void main(){
    vec2 uv=gl_FragCoord.xy/res;
    vec3 N=normalize(cross(dFdx(P),dFdy(P)));
    vec3 I=normalize(P);
    if(dot(N,I)>0.)N=-N;
    vec3 p=local*vec3(14.,14.,38.)+mat.xyz*48.;
    vec3 veins=textureLod(dust,p/128.,.0).xyz-.5;
    N=normalize(N+.057*veins);
    float i=sat(-dot(N,I));
    float pass=textureLod(beach,uv,0.).a;
    float occluded=S(39.22,40.03,t)*(1.-S(-.11,.095,pass-P.z));
    float cov=life.x*(1.-occluded)*S(.7,3.6,life.y*res.y);
    if(cov<.004)discard;
    vec3 r=reflect(I,N);
    vec3 T=refract(I,N,1./1.31);
    vec2 bend=(T.xy/T.z-I.xy/I.z)*vec2(.5625,1.)*life.y*.78;
    vec3 through=textureLod(scene,uv+bend,0.).rgb;
    float gold=S(39.33,40.57,t+.26*mat.z);
    vec3 env=radiance(r,gold);
    vec3 sky=radiance(T,gold);
    float F=.018+.982*pow(1.-i,5.);
    float ridges=facet*(.72+.26*veins.x)+.13*(1.-i);
    vec3 clear=mix(through*mix(vec3(.793,1.08,1.25),vec3(1.09,.883,.724),gold),sky,.285+.32*ridges);
    float split=dot(r,normalize(vec3(.41,.85,.343)));
    vec3 reflected=mix(vec3(.38,.79,1.56),vec3(1.18,.91,.67),S(-.13,.413,r.x));
    float ref=ridges*(.42+.55*S(-.42,.34,split));
    vec3 edge=mix(env*.52,reflected*2.45,S(-.07,.66,split));
    float flash=pow(sat(dot(r,normalize(vec3(.397,.19,.897)))),48.);
    vec3 outLight=mix(clear,edge,clamp(F+.83*ridges,0.,1.));
    outLight+=vec3(1.,.897,.703)*(flash*12.+ref*ref*1.6);
    float shade=S(-.48,.042,split+.15*veins.z);
    outLight*=.153+.87*shade;
    // Thin basal faces carry a clear image of the slope. At the
    // bevels a tightly confined ray of sun reflects off the broken rib.
    vec3 transmitted=through*mix(vec3(.723,1.023,1.18),vec3(.98,.89,.76),gold);
    outLight=mix(transmitted,outLight,.24+.586*facet+.134*shade);
    outLight+=vec3(.062,.131,.188)*ridges*(1.-gold);
    
    float depth=abs(1.-focus/P.z);
    cov*=mix(.95,.53,S(.24,.68,depth));
    frag=vec4(outLight*cov,cov);
}

