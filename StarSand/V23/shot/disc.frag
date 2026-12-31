// A point of depth z illuminates a disc proportional to |1 - F / z|.
// Five tapered layers straddle the actual focal sheet, which stays sharp.
uniform float focus,midplane;
void main(){
    vec4 s=textureLod(src,uv,0.);
    float v=1.-focus/max(.001,s.a);
    float q=abs(v);
    float width=S(.013,.137,q);
    float outskirts=S(.101,.319,q);
    float endstop=S(.292,.611,q);
    float w=.0;
    if(midplane==0.)w=v<.0?endstop:.0;
    if(midplane==1.)w=v<.0?outskirts-endstop:.0;
    if(midplane==2.)w=width-outskirts;
    if(midplane==3.)w=v>.0?outskirts-endstop:.0;
    if(midplane==4.)w=v>.0?endstop:.0;
    frag=vec4(w*s.rgb,w);
}

