uniform float fl,focus;
uniform mat3 lensAxes;
uniform vec3 eye;
void main(){
    vec2 p=fixuv(uv);
    float clock=t-39.63;
    vec3 air=vec3(0.);
    float view=1.;
    float flow=0.;
    vec3 rd=normalize(vec3(p,1.12));
    float jitter=.8*h(gl_FragCoord.xy+.29*t);
    // The eye enters a windblown cloud of ice, clear closest to the lens.
    for(int i=0;i<21;i++){
        float z=.06+(float(i)+jitter)*.139;
        vec3 q=rd*z+vec3(-.69,.075,1.94)*clock;
        vec3 a=q*vec3(1.43,2.63,1.33);
        vec3 warp=.52*V(a*1.33)+.19*V(a*4.29)+.049*V(a*14.);
        float field0=N(a+warp);
        float wind=N(a*3.6+warp*3.3);
        float fine=N(a*10.+3.1*warp);
        float roll=q.y+.068*q.x+.274*sin(q.x*1.61+.53*q.z)+.17*warp.y;
        float bank=ga(roll*1.717)*ga(1.37*(q.z-1.05));
        float middle=ga(.94*(q.z-.817));
        float dens=bank*(.17+.92*field0+1.1*wind+fine*.28)+middle*(.19+.51*field0);
        float gain=.132*ease(37.75,38.48)*(1.-ease(39.36,41.42));
        float extinction=1.-exp(-dens*.121*gain);
        float light=.53+.47*sat(.32+p.x+.33*p.y)+.14*wind;
        vec3 base=mix(vec3(.295,.379,.534),vec3(1.602,1.132,.721),S(-.61,1.12,p.x+p.y+.66*field0+.28*clock+.31*wind-.245));
        vec3 sun=mix(vec3(1.58,1.31,.937),vec3(1.52,.822,.313),S(39.,40.78,t));
        vec3 fog=mix(base,vec3(.243,.153,.111)+sun*(.04+.11*wind),S(39.06,41.06,t+.28*field0));
        fog+=sun*ga(length(p-vec2(.314,.249))*2.51)*(.33+.854*fine);
        air+=view*fog*extinction*light*(.41+.463*field0+.34*wind+.267*fine);
        view*=1.-extinction;
        flow+=field0*.045;
    }

    vec3 world;
    if(t<39.06)world=textureLod(src,uv,.0).rgb;
    else if(t>=41.95)world=textureLod(tex,uv,.0).rgb;
    else{
       // The rolling bed rises against the background of the valley.
       // The far side bends below the contour and never covers the sun.
       float z=textureLod(aux,uv,0.).a;
       float beyond=ease(40.31,41.84);
       float farDepth=ease(39.49,41.18);
       vec3 high=textureLod(src,uv,4.9*farDepth).rgb;
       vec3 sand=textureLod(tex,uv,0.).rgb;
       float rock=1.-S(45.,75.,z);
       float blur=clamp(log2(res.y*mix(.0018,.0068,farDepth)),.0,4.);
       float raw=textureLod(aux,uv,blur).a;
       float under=1.-S(35.,76.,raw);
       float edge=mix(rock,under,.286+.714*farDepth);
       float l=dot(sand,vec3(.29,.58,.13));
       vec3 ash=vec3(1.074,.824,.612)*(.104+.956*l);
       sand=mix(sand,ash,.85*(1.-ease(39.75,41.3)));
       high+=vec3(1.64,.978,.454)*S(-.16,.46,p.y)*ga(2.75*(p.x-.233))*farDepth;
       world=mix(high,sand,edge+(1.-edge)*beyond);
    }
    frag=vec4(world*view+air,1.);
}