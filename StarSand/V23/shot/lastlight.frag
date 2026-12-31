// The last signal contracts around the same coordinate as the stellar core.
void main(){
    vec4 a=textureLod(src,uv,0.);
    vec2 p=fixuv(uv);
    vec3 col0=a.rgb;
    float z=a.a;
    float coc=min(2.64,abs(z-1.)*4.78);
    vec3 soft0=textureLod(src,uv,coc).rgb;
    col0=mix(col0,soft0,.51);
    col0=mix(textureLod(tex,uv,0.).rgb,col0,ease(163.56,164.065));
    float r=length(p);
    float on=ease(177.31,179.01);
    float fade=ease(178.95,179.53);
    float dot0=ga((t-179.123)*8.61);
    col0*=1.-fade*.986;
    col0+=vec3(1.433,1.028,.434)*(.5+1.97*dot0)*on*(.031*ga(r*43.)+.31*ga(r*149.)+.53*ga(r*351.));
    col0+=vec3(1.51,.79,.187)*dot0*(.068*ga(r*7.)+.146*exp(-abs(p.y)*289.-abs(p.x)*7.81));
    col0*=1.-.946*ease(179.59,180.07);
    frag=vec4(col0,1.);
}
