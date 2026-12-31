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
       vec4 rock=textureLod(src,uv,0.);
       vec4 bed=textureLod(aux,uv,clamp(log2(res.y*.015),1.7,4.62));
       // The crest is first visible on the near side. Ice drains from
       // the individual grain faces before the whole beach is in focus.
       float hit=bed.a;
       vec3 d=transpose(lensAxes)*vec3(p/fl,1.);
       vec3 q=eye+min(51.,hit)*d;
       float top=-.285*q.x+.16*log(1.+exp(min(23.,q.x-4.)));
       top+=.11*sin(.982*q.z+.53*q.x)+.075*cos(q.x*1.95+q.z*.41)+.05*sin(1.8*q.z-.91*q.x);
       float proud=clamp(q.y-top,-.44,.42);
       vec3 v=vec3(q.x*.463,q.z*.38,.71);
       float hollow=fb(v+.32*V(v*1.21))-.5;
       float age=t-40.28;
       float r=clamp((hit-7.)/12.,-.34,1.18);
       float ridge=sin(.556*q.x+.176*q.z+1.297)*.13;
       float fray=age-.742*r+.252*proud-.435*ridge+.153*hollow+.225*p.x;
       float expose=S(-.52,.45,fray);
       float earth=1.-S(20.,38.,hit);
       float resolve=S(-.22,.97,age);
       float distance=S(1.29,3.71,log(rock.a+.42));
       float bkgd=S(.27,1.58,age+.41*distance);
       float cover=mix(bkgd,expose,earth);
       cover=max(cover,ease(41.27,41.94));
       cover*=ease(39.08,39.64);
       float focal=ease(39.36,40.94);
       float blur=4.31*S(.0,1.,.58*focal+expose*.53)*S(38.84,40.91,t);
       vec3 old=textureLod(src,uv,blur).rgb;
       float focalBed=1.-ease(39.65,41.56);
       vec3 near=textureLod(tex,uv,2.47*focalBed).rgb;
       float l=dot(near,vec3(.29,.58,.13));
       float salt=sat(.43+.136*(proud+.2)+.366*hollow);
       float frost=(1.-S(-.21,1.03,fray+.175*p.x))*earth;
       vec3 ice=mix(vec3(.102,.109,.141),vec3(.763,.57,.43),salt)*(.31+1.61*l);
       near=mix(near,ice,.76*frost);
       vec3 light=vec3(1.31,.682,.274)*S(.02,.54,p.y)*ga(2.5*(p.x-.293));
       old+=light*S(-.86,.84,age)*1.17;
       world=mix(old,near,cover);
    }
    frag=vec4(world*view+air,1.);
}