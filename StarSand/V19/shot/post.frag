vec3 tonemap(vec3 c) {
 // roll highlights off into warm white, holding texture well past one.
 vec3 x=max(c-vec3(.00085,.00083,.00071),0.);
 vec3 ac=x*(1.92*x+.14)/(x*(1.96*x+.55)+.194);
 vec3 g=pow(max(ac,0.),vec3(.463));
 return g;
}
void main() {
 vec2 p=fixuv(uv);
 vec2 d=p*dot(p,p)*.00051*(1.-.972*ease(53.2,55.5)*(1.-ease(58.7,60.1)));
 vec3 c=vec3(textureLod(src,uv+d,0.).r,textureLod(src,uv,0.).g,textureLod(src,uv-d,0.).b);
 if(t>5. && t<7.5){
    float q=1.-textureLod(src,uv,0.).a;
    float edge=1.-textureLod(src,uv,2.64).a;
    float radius=res.y*(.0067*min(q,edge)+.00165*q);
    float level=clamp(log2(max(1.,radius*.583)),0.,3.2);
    if(radius>.36){
        vec3 acc=vec3(0.);float sum=0.;
        vec2 sh=vec2(.5625,1.)/res.y;
        for(int i=0;i<13;++i){
            float di=float(i);
            float a=2.399963*di;
            float rho=sqrt((di+.02)/13.);
            vec4 s=textureLod(src,uv+vec2(cos(a),sin(a))*sh*(1.287*radius*rho),level);
            float w=(1.-.62*rho)*(.05+.95*S(.11,.42,1.-s.a+.13*(1.-q)));
            sum+=w;acc+=w*s.rgb;
        }
        c=mix(c,acc/sum,.974*S(.36,1.63,radius));
    }
 }
 vec3 bloom=textureLod(soft,uv,1.1).rgb*.36+textureLod(soft,uv,2.7).rgb*.29+textureLod(soft,uv,4.12).rgb*.28+textureLod(soft,uv,5.6).rgb*.3+textureLod(soft,uv,6.55).rgb*.14;
 float scatter=1.-.992*ease(51.2,54.9)*(1.-ease(58.48,60.36));
 scatter*=1.-ease(52.7,54.4)*(1.-ease(58.7,60.4));
 c+=(mix(.16,.064,ease(5.1,8.))+.082*ease(120.,122.49))*bloom*scatter;
 if(t>119.){
   c*=mix(vec3(1.),vec3(.855,1.04,1.075),ease(119.,122.63));
   float fall=1.-.11*dot(p,p);
   c*=mix(1.,fall,ease(119.,121.57));
 }
 c*=1.-.406*dot(p,p);
 c=tonemap(c);
 float carving=ease(52.75,56.27)*(1.-ease(57.76,60.31));
 c=mix(c,clamp((c-.474)*1.176+.461,0.,1.),carving);
 c=c*vec3(1.,.992,.985)+vec3(.01,.014,.022)*(1.-c);
 float v=h(gl_FragCoord.xy+fract(t*33.72)*123.74)-.5;
 c+=v*(.014+.012*c.g);
 frag=vec4(sat(c),1.);
}

