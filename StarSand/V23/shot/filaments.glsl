// Emission from thin, folded surfaces in an expanding remnant.
// This process resolves edges smaller than steps of the warm density volume.
vec3 laceSheet(vec3 o,vec3 v,vec3 sc,vec3 width,float side,float age,float size){
    vec3 a=(o-sc)/width;
    vec3 b=v/width;
    float factor=length(b);
    b/=factor;
    float mid=-dot(a,b);
    float impact=length(cross(a,b));
    if(impact>1.178||mid<-.96)return vec3(.0);
    float s0=sqrt(max(.0,1.-impact*impact));
    vec3 ray=a+b*mid;
    float z=sqrt(max(.0,1.226-impact*impact));
    vec3 total=vec3(.0);
    for(int i=0;i<2;i++){
        float sign0=i==0?-1.:1.;
        vec3 p=ray+sign0*b*z*.839;
        if(mid+sign0*s0<.0)continue;
        vec3 n=normalize(p);
        float R=1.;
        vec4 u=turb(n*.466+vec3(.0,.0,side+.0041*age));
        vec4 d=turb(n*1.167+.091*u.xyz+vec3(.004*age,.31,.0));
        R=.944+.105*u.z+.091*d.w-.071*u.w;
        vec3 q=n+.147*u.xyz+.078*d.xyz;
        q.xz=mat2(.944,.329,-.329,.944)*q.xz;
        vec4 j=turb(q*1.76+.017*d.xyz-.009*n*age);
        vec4 f=turb(q*4.94+.154*d.xyz+.115*j.xyz-.013*n*age);
        vec4 k=turb(q*13.661+.226*j.xyz+.128*f.xyz+.053*u.xyz);
        vec4 h0=turb(q*26.701+.234*k.xyz+.147*f.xyz-.029*n*age);
        float pin=impact-R-.036*j.z-.017*f.w-.008*k.x;
        float edge=exp(-abs(pin)*11.6);
        float depth=1.-S(-.021,.072,pin);
        float tide=.79*j.w+.55*d.z+.36*f.a+.21*k.x+.094*h0.z+.24*u.z;
        float twist=.623*u.w+.293*d.x+.18*j.z+.08*f.w+.075*h0.z;
        float ps=ga((tide+.117)*13.7);
        float phase=2.1*twist+.114+.046*sin(11.*twist+2.17*tide-.07*age);
        float electric=ga((phase+.692*tide)*11.7);
        float fiber=ga((phase+.077*f.z-.18)*34.);
        float white=ga((phase-.159*k.w+.319*tide+.19)*18.);
        float glint=ga((tide-.137+twist*.27+.05*f.y)*29.16);
        float stream=pow(sat(.563+.416*u.x+.381*d.z+.436*j.w+.209*k.z),2.41);
        float dust=exp(1.01*h0.w+.927*k.w+.623*f.w+.873*j.z-.716);
        float rise=pow(sat(.54+.661*d.w+.537*j.x+.36*k.y+.16*u.x),2.86);
        float jets=.023+1.03*ps+.886*electric+.38*white+.82*fiber+.451*glint;
        float current=(.159+.78*depth+.183*edge)*jets*(.076+.86*rise+.341*stream)*dust;
        float rim=edge*(.077+.36*rise+.34*stream+.66*jets)*dust;
        float sweep=ga(pin*84.)*(.076+.51*rise+.755*ps+.23*fiber);
        float mist=ga((phase+.3*tide)*3.6)*(.18+.29*stream)*(.291+rise)*dust;
        float energy=(depth*(current*.61+mist)+rim*.541+.688*sweep)*(i==0?1.:.57);
        float incandescent=sat(.257+.37*electric+.27*ps+.534*rise+.327*j.w+.236*f.x);
        vec3 orange=mix(vec3(1.33,.078,.017),vec3(1.944,.814,.23),incandescent);
        orange+=vec3(.518,.836,1.041)*pow(incandescent,6.);
        vec3 teal=mix(vec3(.014,.101,.584),vec3(.263,1.138,1.913),incandescent);
        vec3 col=side==0.?teal:mix(orange,teal,S(.42,1.13,.117+u.w+.33*j.a+.352*k.z));
        float d0=length(p.yz);
        float fringe=1.-S(1.083,1.176,impact);
        float band=side==0.?1.:S(-.673,-.061,n.y*side+.31*j.x+.16*u.z);
        total+=fringe*col*min(4.2,energy)*band;
    }
    return total*size;
}
vec3 windings(vec3 o,vec3 v,float age){
    vec3 f=laceSheet(o,v,vec3(.0,.018,-.025),vec3(.755,.913,.688),.0,age,.961);
    vec3 a=laceSheet(o,v,vec3(.062,-.691,.091),vec3(.51,.885,.612),-1.,age,1.86);
    vec3 b=laceSheet(o,v,vec3(-.031,.755,-.073),vec3(.619,.963,.713),1.,age,1.13);
    return f+a+b;
}
