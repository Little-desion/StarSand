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
        float gain=ease(37.99,39.21)*(1.-ease(39.67,40.98));
        float extinction=1.-exp(-dens*.232*gain);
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
    else if(t>40.81)world=textureLod(tex,uv,.0).rgb;
    else{
       float phase=clock-.29*p.y-.23*p.x+.51*(flow-.5);
       float open=S(-.154,.593,phase)*ease(39.06,39.47);
       world=mix(textureLod(src,uv,0.).rgb,textureLod(tex,uv,0.).rgb,max(open,ease(40.5,40.807)));
    }
    frag=vec4(world*view+air,1.);
}

