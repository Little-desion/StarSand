#version 410 core
in vec2 quad;
in vec4 point,move,rnd;
uniform float t,pix;
out vec2 uv;
flat out vec4 spec;
flat out vec4 matter;
flat out vec4 heat;
#define S smoothstep
#define sat(x) clamp(x,0.,1.)
mat2 R(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
void main(){
    gl_Position=vec4(-4.,-5.,0.,1.);
    float march=t-.47*(t-4.19)*S(3.86,4.79,t);
    float z=point.z-march;
    if(z<.065 || z>1.88)return;
    float f=S(4.67,6.67,t);
    float near=1.-S(.10,.48,z);
    float life=S(.071,.216,z)*(1.-S(1.148,1.87,z));
    float wave=point.z-4.73;
    float clock=march-4.38;
    float eject=clamp(.77+.178*clock,.53,1.18);
    float seed=rnd.x;
    float onset=3.55+.206*wave+.293*point.x-.197*point.y-.13*move.z+.062*rnd.y;
    float born=S(onset,onset+.628,t);
    float fall=S(4.76,6.75,t);
    vec2 gas=point.xy*eject+move.xy*(march-point.z+.73);
    gas+=vec2(.074*fall+.048*clock,-.204*fall+.014*sin(3.*point.z));
    gas+=vec2(.019*sin(1.64*t+15.*point.y+point.z),.014*cos(1.89*t+16.*point.x));
    vec2 axis=mix(vec2(-.059,-.022),vec2(.108,.04),S(1.51,5.97,t));
    vec2 p=axis+gas/z;
    if(abs(p.x)>1.14||abs(p.y)>.71)return;
    float curtain=.35*move.z+.18*sin(17.04*point.y+6.34*point.x+3.1*point.z)-.14*point.y;
    float pass=length((p-axis)*vec2(.62,1.14));
    float end=1.-S(5.17+.43*rnd.x+.29*point.y,6.02+.39*rnd.z,t+curtain+.26*exp(-pass*5.));
    end*=1.-S(5.249,6.23,t)*(1.-S(-.38,-.105,p.y));
    end*=1.-S(6.21,6.81,t);
    float opacity=born*life*end*(.46+.54*S(3.75,4.53,t));
    if(opacity<.002)return;
    float radius=point.w*eject/z*(.739+.344*S(4.08,5.49,t));
    float cc=near*near*(.009+.009*rnd.w)+.00045*S(1.02,1.64,z);
    float r=sqrt(radius*radius+cc*cc+pix*pix*.37);
    opacity*=min(1.,(radius*radius)/(r*r)*1.26);
    float phase=rnd.z*6.28+t*(rnd.w*5.2-2.2);
    float aspect=.682+.318*rnd.y+.097*sin(phase*1.71);
    vec2 st=quad*1.36;
    vec2 v=R(phase)*vec2(st.x,st.y*aspect)*r;
    float edge=clamp(.062+.37*pix/r+.65*cc/r,.06,.97);
    gl_Position=vec4((p+v)*vec2(1.125,2.),0.,1.);
    uv=st;
    float x=move.z;
    float spot=exp(-length(p-axis)*4.);
    float temp=1.-S(4.42+.42*seed+.16*x,5.65+.19*rnd.y+.33*x,t);
    float inSunset=S(4.97+.081*x,5.74+.13*x,t);
    float shadow=S(.32,1.4,z);
    float arc=sin(point.x*13.+point.y*9.3+point.z*8.12)+.58*cos(point.y*17.-point.x*6.+4.3*point.z);
    float path=point.y-.64*point.x-.076*cos(point.x*15.+point.z*2.24)-.053*sin(point.x*17.+point.z*4.1+move.w*.86);
    float band=exp(-abs(path)*5.7);
    float core=exp2(clamp((5.75-2.64*inSunset)*x+(.97*arc +2.6*band-.605)*temp,-6.07,4.35));
    float glint=step(.94,rnd.w)*(.89+1.08*pow(abs(sin(phase)),6.));
    float hot=core*(.011+.065*rnd.z+.56*pow(rnd.y,6.)+1.61*glint);
    float haze=.145*spot+.247*S(.59,1.88,z);
    float s=S(.294,.85,rnd.w+.082*move.y);
    vec3 chroma=mix(vec3(2.65,.41,.019),vec3(1.82,1.146,.487),s);
    chroma=mix(chroma,vec3(.271,.77,1.68),S(.411,.75,move.w+.117*arc)*(1.-S(4.69,5.59,t)));
    vec3 flame=chroma*hot*(.76+1.57*spot)*temp*(.29+.82*shadow);
    vec3 tint=mix(vec3(.89,.4,.18),vec3(1.07,.944,.804),rnd.y);
    float v0=mix(.021,.523,pow(rnd.x,1.48))*(.44+.29*core);
    vec3 mineral=tint*v0*(.006+.994*(1.-temp))*(.54+.43*shadow);
    vec3 halo=vec3(1.43,.635,.187)*(.025+spot*spot*2.14)*S(4.94,5.56,t)*(.04+.79*shadow);
    halo+=chroma*(.074+.102*core)*temp*(.14+.67*shadow)*band;
    vec3 scatter=mix(vec3(.137,.072,.054),chroma*.067,temp)*haze*(.37+.46*core);
    float rim=(.28+.179*core+.72*spot)*(.024+.976*inSunset);
    matter=vec4(mineral+scatter+halo,rim);
    heat=vec4(flame,temp);
    spec=vec4(opacity,phase,edge,rnd.w);
}


