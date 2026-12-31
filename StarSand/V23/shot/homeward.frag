void main(){
    vec3 ro=(eye-birth)/17.5;
    vec3 rd=rayAt(uv);
    vec3 a=coordinates(ro),b=coordinates(rd);
    vec3 sky=starfield(a,b);
    vec3 base=sky;
    if(t<146.84){
        vec3 c=exposed(ro,rd,outer(ro,rd),length(cross(ro,rd)),-dot(ro,rd));
        base=mix(c,sky,ease(142.48,146.84));
    }
    if(t>=153.)base=mother(a,b,base);
    vec4 rim=surfaceGas(a,b);
    vec4 ash=streamGas(a,b);
    vec3 c=rim.rgb+rim.a*base;
    c=c*ash.a+ash.rgb;
    frag=vec4(max(c,vec3(.0)),1.);
}
