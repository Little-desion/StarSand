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
 float spin=1.145*t-.79*max(.0,t-87.);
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
    float a=(f==.0?.0: .124*sin(f*.159+u)*u);
    P.y+=clear+d;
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
 }else if(kind==13){
    if(t<86.08||t>88.83){gl_Position=vec4(4.,4.,0.,1.);return;}
    P.z+=-3.04+6.71*S(86.02,88.19,t)+.0039*f;
    float fade=S(86.24,86.83,t)*(1.-S(87.31,88.04,t));
    P.x*=fade;
    P.y+=(.0-pos.y+4.88+f*.059)*(1.-fade);
    P.z+=(14.-pos.z)*(1.-fade);
    P.y+=f*spacing+(f>.0?head:-.674*wait);
 }else if(t>92.03&&kind<10){
    if(t>93.95){gl_Position=vec4(4.,4.,0.,1.);return;}
 }
 vec3 q=view*(P-eye);
 z=q.z;
 gl_Position=vec4(q.xy*vec2(1.125,2.)*fl,z-.0012,z);
}

