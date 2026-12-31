uniform float metre,fl;
void main(){
    vec4 a=textureLod(src,uv,0.);
    vec4 b=textureLod(tex,uv,0.);
    float cosine=normalize(vec3(fixuv(uv),fl)).z;
    b.a*=metre;
    b.a=min(b.a,80.);
    float near=1.-S(46.,71.,a.a);
    float inFront=1.-S(-.06,.06,a.a-b.a);
    float slope=S(48.,48.657,t);
    float bank=near*inFront;
    float join=mix(1.,bank,slope);
    join*=1.-ease(51.17,51.896);
    frag=mix(b,a,join);
}
