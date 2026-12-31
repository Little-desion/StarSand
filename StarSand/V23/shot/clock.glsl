// A warm pocket swept back by the rebounding wave, near the right limb.
// All lengths here are in the simulation's world space.
float heart(float u){
    return .128-.019*S(121.2,125.24,u)-.052*S(125.24,127.02,u)-.034*S(126.51,127.07,u)
           +.009*exp(-pow(abs((u-127.19)*13.),2.));
}
float shock(float u){
    float dt=max(.0,u-127.052);
    return .035+.152*(1.-exp(-dt*1.61))-.023*S(129.43,134.08,u)+.013*S(134.25,137.92,u)+.031*pow(max(.0,u-137.05),1.55);
}
float parcel(float u){
    float s=max(.0,u-146.);u=min(u,146.);
    float first=.582-.428*S(119.34,126.66,u)-.104*S(124.76,127.11,u);
    float bounce=.131*(1.-exp(-1.62*max(.0,u-127.052)));
    float outflow=.021*pow(max(.0,u-133.72),1.632)-.011*pow(max(.0,u-139.7),1.48);
    return first+bounce-.045*S(129.21,133.96,u)+outflow+.1277*s+.0243*(sqrt(1.+s*s)-1.)+.012*pow(max(.0,s-1.),1.29);
}
float axisOf(float r,float u){
    return .206+.028*sin(r*13.47-.61*(u-134.))*(1.-S(143.01,146.94,u))+.114*(1.-S(125.,128.5,u))-.099*S(129.13,133.16,u)*(1.-S(133.52,136.77,u));
}

