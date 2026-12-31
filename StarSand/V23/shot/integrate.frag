uniform float focus,closeup,hand;
float radius(float z) {
 float a=mix(.009,.054,S(.32,1.41,focus));
 float k=ease(5.13,5.39)*(1.-ease(7.93,8.94));
 a+=.005*k*(1.-S(.32,.62,z/focus));
 if(closeup>11.)a=mix(a,.048,S(11.6,13.29,closeup)*S(1.19,2.8,z/focus));
 float aperture=1.-.831*ease(66.016,66.901)*(1.-ease(67.297,68.55));
 a*=1.-.724*ease(55.81,56.85)*(1.-ease(58.29,60.29));
 float blur=min(.036+.009*k,a*abs(1.-focus/max(.001,z)));
 blur=min(blur,.036-.022*ease(56.,57.)*(1.-ease(58.72,60.22)));float distant=S(48.,78.,z);
 blur*=1.-.58*S(37.8,38.9,hand)*(1.-S(40.13,41.81,hand));
 blur*=1.-.32*S(42.9,46.7,hand)*(1.-S(47.1,50.18,hand));
 return (1.-S(14.03,14.45,closeup))*blur*mix(aperture,1.,distant*.54);
}
uniform sampler2D edge,over,skyback;
vec4 through(sampler2D plane,float rad,float angle){
    float lod=clamp(log2(rad*res.y*.164),.0,4.14);
    vec4 c=vec4(0.);
    float w=.0;
    for(int i=0;i<32;i++){
        float u=(float(i)+.5)/32.;
        float r=sqrt(u);
        float a=2.399963*float(i)+angle;
        vec2 dp=r*vec2(.5625*cos(a),sin(a));
        float k=1.+.122*u-.43*S(.743,1.,u);
        w+=k;
        c+=textureLod(plane,uv+rad*dp,lod)*k;
    }
    return c/w;
}
// Fill disocclusions with a progressively larger gather on the back surface.
// The near-field radiance has already been taken out of the mip pyramid.
vec4 spaceBehind(float lod){
    vec3 base=textureLod(src,uv,lod).rgb;
    vec4 block=textureLod(tex,uv,lod)+textureLod(aux,uv,lod);
    return vec4(max(vec3(.0),base-block.rgb),sat(1.-block.a));
}
vec4 raiseLayer(vec4 one,vec4 two){
    float take=min(1.,(1.-sat(one.w))/max(.0001,two.w));
    return one+take*two;
}
void main(){
    vec4 s=textureLod(src,uv,0.);
    float a=h(gl_FragCoord.xy*.617+floor(573.*t)*.000031)*TAU;
    float full=radius(.486*focus)*(hand<7.5?.812+.188*S(6.,7.21,hand):1.);
    float softRadius=full*.449;
    float halo=full*.164;
    vec4 frontA=through(tex,full*.96,a);
    vec4 frontB=through(aux,softRadius,a+1.43);
    vec4 shell=through(edge,halo,a+.887);
    vec4 behindA=through(over,softRadius,a+1.8);
    vec4 behindB=through(skyback,full*.947,a-.251);
    float d=1.-focus/max(.001,s.a);
    float sharpness=1.-S(.013,.137,abs(d));
    vec4 subject=vec4(s.rgb,1.)*sharpness;
    // Preserve the edge of in-focus minerals against the broad sunset.
    vec4 base=raiseLayer(subject,shell);
    base=raiseLayer(base,behindA);
    base=raiseLayer(base,behindB);
    if(base.w<.99) {
        for(int j=0;j<5;j++){
            float lod=1.86+float(j)*1.078;
            vec4 z=spaceBehind(lod);
            base=raiseLayer(base,z*S(.009,.373,z.w));
        }
    }
    vec3 back=base.rgb/max(.0001,base.w);
    if(base.w<.19)back=mix(textureLod(src,uv,4.1).rgb,back,S(.0,.19,base.w));
    vec4 near0=frontA+frontB;
    vec3 c=mix(back,near0.rgb/max(.0001,near0.w),sat(near0.w));
    float transition=S(5.99,7.32,hand)*(1.-S(12.03,13.08,hand))+S(40.14,41.83,hand)*(1.-S(46.68,47.91,hand));
    if(transition<.99998)c=mix(textureLod(soft,uv,.0).rgb,c,transition);
    frag=vec4(c,1.);
}

