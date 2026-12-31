uniform int coastMode;
uniform float coastTime;
uniform mat3 landing;
uniform vec3 toe,shadowCentre;
float sandLift(vec2 u){
    float r=length(u);
    float age=smoothstep(39.035,39.76,coastTime);
    float rho=length(u*vec2(.917,1.052)+vec2(.034*sin(5.*u.y)+.021*sin(7.*u.x),.036*sin(5.2*u.x-.6*u.y)));
    float summit=.696-.486*sqrt(.002+rho*rho);
    float apron=.047+.022*sin(3.7*u.x+2.3*u.y)+.014*sin(7.1*u.y-u.x);
    float a=summit-apron;
    float sm=max(.0,min(1.,.5+.5*a/.153));
    float heap=apron+sm*a+.153*sm*(1.-sm);
    float crease=.013*sin(14.3*u.x+5.4*u.y)*sin(8.62*u.y)+.006*sin(33.*u.x+12.*u.y)+.004*sin(47.32*u.y-15.*u.x);
    float wrinkle=.021*sin(5.94*u.x-4.*u.y+r)*sin(10.*r);
    float weld=smoothstep(.985,1.97,r);
    float skirt=.684-.545*r+.027*sin(2.16*u.x-2.16*u.y)*sqrt(r);

    float grow=smoothstep(39.035,39.56,coastTime);
    float skin=mix(apron,heap,age)+crease+wrinkle;
    return mix(skin,skirt,weld*smoothstep(50.24,52.25,coastTime))-(1.-grow)*.292
           -.15*smoothstep(1.25,1.95,r)*(1.-smoothstep(50.47,52.18,coastTime));
}
void extendBeach(inout vec3 grain,inout vec3 norm0){
    vec3 p=hub.xyz;
    float size=hub.w;
    if(coastMode!=2){
        vec2 u=p.xz;
        p.y+=sandLift(u);
    }else{
        // A cusp of falling grains follows ballistic arcs. At the foot the
        // same grains roll downhill, decelerate and settle below the surface.
        float a=6.283185*p.z;
        float age=fract(p.x+(coastTime-49.8)*(.251+.034*seed.y))/.488;
        float after=max(.0,age-1.);
        float r=sqrt(p.y)*(.039+.012*min(1.,age));
        r+=.011*sin(age*4.+a*2.+coastTime*2.)*age;
        if(seed.x<.061)r+=.047*pow(min(1.,age),3.1)*seed.z;
        vec2 dir=vec2(cos(a),sin(a));
        float hit=sandLift(dir*r);
        float height=5.088-(5.088-hit-.017)*(.799*age*age+.201*age);
        if(after>.0){
            float travel=(1.-exp(-after*(2.+seed.y)))*(.22+seed.x*.95);
            float turn=a+.11*sin(3.16*a+seed.z*4.+after)*travel;
            dir=vec2(cos(turn),sin(turn));
            r+=travel;
            float hop=abs(sin((32.+seed.z*30.)*after))*exp(-13.7*after)*(.032+.078*seed.z);
            height=sandLift(dir*r)+hop+.018-.067*smoothstep(.09+seed.z*.215,.356+seed.z*.324,after);
        }
        p=vec3(dir.x*r,height,dir.y*r);
        float first=smoothstep(39.05+seed.x*.1,39.39+seed.x*.14,coastTime);
        size*=first;
        float spin=age*(3.+seed.z*9.);
        grain.xy=R(spin)*grain.xy;
        norm0.xy=R(spin)*norm0.xy;
    }
    float scale=11.8;
    world=toe+landing*(p*scale)+grain*size;
}

