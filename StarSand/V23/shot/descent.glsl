uniform vec2 drift;
const vec3 centerRock=vec3(.0,-158.3,.0);
const float radiusRock=164.;
vec2 chord(vec3 o,vec3 d,float r){
    vec3 toward=centerRock-o;
    float v=dot(toward,d);
    vec3 cross0=cross(toward,d);
    float h=r*r-dot(cross0,cross0);
    if(h<0.)return vec2(1.e3,-1.e3);
    return v+vec2(-1.,1.)*sqrt(h);
}
// Integrate ash at a fixed altitude above the rotating surface.
// A grazing ray sees dozens of kilometres more material than a steep ray.
vec4 emberAir(vec3 o,vec3 ray,float hit){
    vec2 span=chord(o,ray,radiusRock+13.2);
    float start=max(.0,span.x), end=min(span.y,hit);
    vec3 light=vec3(0.);
    float tr=1.;
    if(start>=end)return vec4(light,tr);
    float step0=(end-start)/23.;
    float j=.84*h(gl_FragCoord.xy+t*117.21)+.08;
    vec3 q=o+(start+step0*j)*ray;
    vec3 march=step0*ray;
    for(int i=0;i<23;i++){
        float height=length(q-centerRock)-radiusRock;
        float w=exp(-max(.0,height)*.283);
        float layer=ga((height-3.34)*.337);
        vec3 wind=vec3(.61,.013,-.24)*(t-28.);
        vec3 p=vec3(q.x,height,q.z)+wind;
        vec3 x=p*vec3(.217,.426,.138);
        float v=N(x+.493*V(x*1.91));
        float det=N(4.96*x+1.7*v);
        float cover=S(.428,.766,v*.69+.441*det+.043*N(x*18.));
        float den=.0134*w+.0039*layer+.0251*layer*cover*cover;
        float absorb=1.-exp(-den*step0);
        float sun=S(-.82,.7,dot(normalize(q-centerRock),vec3(-.72,.29,.48)));
        float r=pow(sat(dot(ray,vec3(.91,.083,.405))),23.);
        vec3 hue=mix(vec3(.041,.084,.184),vec3(.594,.157,.046),sun*.88);
        hue+=vec3(.106,.127,.191)*S(2.,8.,height);
        hue+=vec3(.941,.357,.087)*(.33+.67*sun)*(.5+det*.73)*cover;
        hue+=vec3(.482,.171,.035)*r;
        light+=tr*absorb*hue;
        tr*=1.-absorb;
        q+=march;
    }
    return vec4(light,tr);
}
float bend(vec2 x){
    return dot(x,x)/(radiusRock+sqrt(max(0.,radiusRock*radiusRock-dot(x,x))))*(1.-ease(30.84,33.73));
}
float bounds(vec2 u){
    vec2 sep=vec2(34.,34.)-abs(u-vec2(0.,8.74));
    return min(sep.x,sep.y);
}
