#version 410 core
uniform mat3 view;
uniform vec3 eye;
uniform float t,fl;
in vec3 pos,nor;
in vec2 coord;
in vec4 param;
out vec3 P,N0,A;
out vec2 plan;
out float z,xtra;
flat out vec4 flag;
#define S smoothstep
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
void main(){
 int kind=int(param.x+.5);
 flag=param;
 P=A=pos; N0=nor;plan=coord;
 xtra=0.;
 float seed=.536+2.08*(1.-S(78.96,80.46,t));
 float swell=S(80.41,82.78,t);
 float rise=5.937*S(81.67,87.12,t);
 float y=seed+rise;
 float f=param.y;
 float open=S(87.52,92.34,t);
 float wait=S(87.55,90.97,t);
 float head=2.22*wait+open*4.;
 float spacing=.113*open+.087*wait;
 float spin=1.145*min(t,85.)+.64*clamp(t-85.,0.,2.);
 float shaft=1.-S(89.,91.,t);
 if(f==809.){
    P.y+=y+head+27.*spacing-.865*(1.-swell);
 }else if(kind==10||kind==11){
    if(kind==10){
      P.y=.532+pos.y*(y-.532);
    }else{
      P.y=y+pos.y*max(.028,swell)+head+27.*spacing;
    }
    float rr=length(plan);
    float k=mix(min(1.0,.077/max(rr,.001)),1.,swell);
    P.xz=plan*k+vec2(.0,14.);
    N0.y*=max(.3,swell);
    if(kind==10&&t>87.12){gl_Position=vec4(4.,4.,0.,1.);return;}
    plan=R(spin)*coord;
 }else if(kind==12){
    if(t<87.12||(t>92.41&&f!=0.)){gl_Position=vec4(4.,4.,0.,1.);return;}
    float d=f*spacing;
    float u=S(87.42,91.95,t);
    float step0=S(87.58+abs(f)*.023,90.41+abs(f)*.023,t);
    float clear=f>0.?head:(f<0.?-.674*wait:0.);
    float a=(f==.0?.0: .038*sin(f*.159+u)*u);
    P.y+=clear+d;
    P.y-=.574*S(87.26,90.12,t)*(pos.y-4.88-f*.059);
    vec2 drift=vec2(sin(.224*f)*.67,cos(f*.143)*.32)*step0;
    if(f!=.0){
       vec3 vec0=vec3(coord.x,pos.y-4.88-f*.059,coord.y);
       vec0.xy=R(a)*vec0.xy;
       N0.xy=R(a)*N0.xy;
       P.xz=vec0.xz+vec2(.0,14.)+drift;
       P.y+=vec0.y-(pos.y-4.88-f*.059);
    }
    plan=R(spin)*coord;
    xtra=wait;
 }else if(kind==14){
     if(t<80.28){gl_Position=vec4(4.,4.,0.,1.);return;}
     float r=length(plan);
     P.xz=normalize(plan)*(r-1.218+mix(.077,1.218,swell))+vec2(0.,14.);
     float phi=atan(plan.x,plan.y);
     float dh=.0038*sin(21.*phi-4.1*t)+.00393*sin(37.*phi-3.5*t)+.00675*sin(12.*phi+8.2*t);
     P.y=.531+(pos.y-.532+dh*.641)*S(80.32,80.66,t);
     P.xz+=normalize(plan)*(.004+dh)*(1.-S(.12,.156,r-1.218));
     N0.y+=.086*sin(21.*phi-4.1*t)+.062*cos(37.*phi-2.81*t);
 }else if(kind==13||kind>=15){
     if(t<85.51||t>88.71){gl_Position=vec4(4.,4.,0.,1.);return;}
     float cut=-3.04+6.71*S(86.02,88.19,t);
     float reveal=S(85.58,86.61,t)*(1.-S(87.67,88.62,t));
     P.z+=cut;
     P.y+=9.1*(1.-reveal);
     if(kind==13)P.z+=.011*sin(f*.62+t*11.2);
 }else if(t>92.03&&kind<10){
    if(t>93.95){gl_Position=vec4(4.,4.,0.,1.);return;}
 }
 vec3 q=view*(P-eye);
 z=q.z;
 gl_Position=vec4(q.xy*vec2(1.125,2.)*fl,z-.0012,z);
}

