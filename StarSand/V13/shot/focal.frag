void main(){
    vec4 c=textureLod(src,uv,0.);
    float focus=1.374-.535*ease(49.83,51.44)+.244*ease(51.52,52.)+2.055*ease(52.,53.27)+3.98*ease(53.27,54.44)+10.6*ease(54.23,56.71);
    float blur=.0148*abs(1.-focus/max(.061,c.a));
    blur=min(.026,blur)*mix(.99,.095,ease(52.24,55.37));
    blur+=.013*ease(56.45,60.14);
    float lod=clamp(log2(blur*res.y*.176),0.,5.3);
    vec3 color=textureLod(src,uv,lod).rgb;
    for(int i=0;i<19;i++){
        float fi=float(i);
        float ang=fi*2.399+6.28*h(gl_FragCoord.xy);
        vec2 q=uv+sqrt((fi+.48)/19.)*blur*vec2(cos(ang)*.5625,sin(ang));
        color+=textureLod(src,q,lod).rgb;
    }
    frag=vec4(color*.05,1.);
}

