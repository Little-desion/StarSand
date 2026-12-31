#version 410 core
in vec3 location,norm;
in vec2 coord;
in vec4 hub,seed,orientation;
vec3 rotateQ(vec3 a){vec4 q=normalize(orientation);return a+2.*cross(q.xyz,cross(q.xyz,a)+q.w*a);}
flat out vec4 mat;
out vec2 st;
out vec3 normal,world,local;
out float depth;
out vec3 sm;
uniform mat3 view;
uniform vec3 eye;
uniform float t,focus,fl,closeup,thaw;
uniform mat3 rockRef;
flat out vec2 iceShape;
uniform sampler3D dust;
out vec3 roche;
float D(vec3 a){return textureLod(dust,a/128.,0.).r-.5;}
uniform bool solar,shell,flying,chip,lee;
flat out vec2 kinetic;
//TRAJECTORY
const vec3 dir=vec3(.398,.376,1.);
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
//REACH
vec3 lightSpace(vec3 a){
 a-=shadowCentre;
 vec3 L=normalize(dir);
 vec3 right=normalize(cross(vec3(0.,1.,0.),L));
 vec3 up=cross(L,right);
 a.z+=68.*(1.-smoothstep(8.6,11.36,t));
 return vec3(dot(right,a),dot(up,a),-dot(L,a))*vec3(.057,.083,.013);
}
void main(){
 iceShape=vec2(0.);roche=vec3(0.);kinetic=vec2(0.);mat=seed;local=location;st=coord;
 if(shell){ world=location; normal=norm; }
 else{
    float u=seed.x*6.2831853;
    float v=seed.y*6.2831853;
    vec3 scale=vec3(.88+.41*seed.z,.765+.27*seed.x,1.097);
    vec3 x=location*scale;
    normal=norm/scale;
    x.xy=R(v*1.73)*x.xy;normal.xy=R(v*1.73)*normal.xy;
    x.xz=R(u)*x.xz;normal.xz=R(u)*normal.xz;
    vec3 p=hub.xyz;
    x=rotateQ(x);normal=rotateQ(normal);
    if(closeup>.1){
       roche=rockRef*location;
       vec3 a=roche+vec3(19.,1.,0.);
       float q=roche.y-.365*roche.x+.052*D(a*6.)+.024*D(a*18.);
       float shoulder=smoothstep(.058,.166,abs(q));
       float de=.048*D(a*7.)+.022*D(a*21.)+.008*D(a*43.);
       de+=.029*abs(D(a*26.+vec3(19.)));
       de-=.009*(1.-shoulder)+.014*abs(D(a*11.));
       x+=normalize(normal)*de*smoothstep(11.,12.17,closeup);
    }
    bool gust=(thaw>37.82&&thaw<42.46);
    bool mobile=abs(orientation.w)<1.5;
    if(gust && mobile){
       float pin=seed.y+.68*seed.x-.046*hub.z;
       float gate=smoothstep(37.77,39.03,thaw-.309*seed.z);
       float melted=smoothstep(39.022,41.38,thaw+.877*(seed.z-.42)+.53*(seed.w-.55)-.036*p.y+.049*p.x+.091*sin(.742*p.z+.31*p.x));
       float arm=1.-smoothstep(.152,.89,melted);
       float core=mix(.001,1.,smoothstep(.115,.91,melted));
       iceShape=vec2(1.-melted,float(coord.x>10.));
       if(coord.x>10.){
          float turn=(thaw-40.)*(.89+seed.y*2.17)+seed.x*14.;
          float tilt=.43+(1.32*seed.z)*sin(turn*.89+pin*3.);
          float slant=.886*sin(1.69*turn+.21*seed.x);
          x=location;normal=norm;
          float shard=smoothstep(.13,.84,seed.z);
          float crystalForm=atan(x.y,x.x);
          float ridge=pow(abs(cos(3.*crystalForm)),.71);
          // A few resolved branches between rimed chips, sectors eroded individually.
          float lobe=floor(crystalForm*.95493+.5);
          float loss=.62+.38*sin(seed.y*153.+lobe*7.79+seed.x);
          float broken=.36+.64*loss;
          float size=mix(.76+.24*ridge,1.,shard)*broken;
          x.z+=(.092+.154*seed.y)*sin(3.*crystalForm)*length(x.xy);
          x.z+=dot(x.xy,vec2(.48*seed.y-.21,.14*seed.w))+.052*D(x*8.+vec3(seed.x));
          x.xy*=size;
          x.z*=.75+.68*seed.y;
          x.xy=R(turn)*x.xy;normal.xy=R(turn)*normal.xy;
          x.xz=R(tilt)*x.xz;normal.xz=R(tilt)*normal.xz;
          x.yz=R(slant)*x.yz;normal.yz=R(slant)*normal.yz;
          x*=arm*(1.01+.629*seed.y+.34*seed.w)*(.85+.29*smoothstep(.82,.98,seed.z));
          if(arm<.001){gl_Position=vec4(3.,0.,0.,1.);return;}
       }else{x*=core;}
       x*=gate;
    }
    world=p+x*hub.w;
    if(!mobile && thaw>37.82 && thaw<41.94){
       float h=thaw-38.61;
       float back=-13.47+5.4*h+.368*h*h*h;
       back+=.774*p.x-.53*sin(.861*p.x+3.)-.18*sin(p.x*2.27);
       float dz=max(.0,p.z-back);
       world.y-=4.4*(1.-smoothstep(38.98,41.29,thaw));world.y-=dz*(.128+.245*dz)*(1.-smoothstep(41.15,41.925,thaw));
    }
    if(coastMode>0)extendBeach(x,normal);
 }
 if(thaw>37.82&&thaw<42.46 && (hub.w<.002)){gl_Position=vec4(3.,0.,0.,1.);return;}
 sm=lightSpace(world);
 vec3 v=view*(world-eye);
 depth=v.z;
 gl_Position=solar?vec4(sm,1.):vec4(v.xy*vec2(1.125,2.)*fl,v.z*.99998-.002,v.z);
}



