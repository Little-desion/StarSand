uniform sampler3D gasData;
uniform sampler2D infrared;
vec3 ejecta(vec2 p,float age,out float cover){
 float l=length(p);
 float quake=ease(2.94,3.46);
 float radius=.226+.316*pow(max(0.,age),.842);
 vec2 g=p/radius;
 float radial=length(g);
 vec3 outlight=vec3(0.);
 float tr=1.;
 if(radial<1.56){
    float jitter=h(gl_FragCoord.xy+fract(t*56.78)*317.);
    float depth=sqrt(max(0.,2.28-radial*radial));
    float stepz=depth*.021739;
    vec2 proj=R(-.054*age)*g;
    for(int i=0;i<92;i++){
      float z=(float(i)+jitter-46.)*stepz;
      vec3 x=vec3(proj,z);
      x.xz=R(.125*age)*x.xz;
      float r=length(x);
      vec3 dir=x/(r+.001);
      vec3 q=x+(.026+.023*age)*V(3.8*x-.103*age)+.008*V(27.*x+.12*age);
      q+=dir*.126*(1.-quake)*(r-.43);
      vec4 f=textureLod(gasData,.5+q/3.04,0.);
      if(f.r+f.g<.008) continue;
      float flame=N(71.*q-.7*age*dir);
      float silk=N(142.*q+flame);
      float hotgas=pow(2.25*f.r,1.76)*(.34+1.52*flame+.81*silk);
      float scatter=f.g*(.5+.83*flame);
      float opaque=(f.r*.86+f.a*1.73+scatter*.39)*stepz;
      vec3 amber=vec3(1.45,.30,.045)*(.53+.85*flame);
      vec3 blue=vec3(.092,.354,.93);
      vec3 col=mix(amber,blue,f.b*f.b*.96);
      vec3 lights=col*(hotgas*6.88+.26*scatter);
      lights+=vec3(.86,.61,.39)*hotgas*hotgas*1.97;
      lights+=vec3(.8,.27,.048)*scatter*.89*pow(max(.0,1.-r),1.44);
      lights+=vec3(.38,.55,.74)*scatter*.23*S(.8,1.3,r);
      outlight+=tr*lights*stepz;
      tr*=exp(-opaque*3.37);
    }
    // Optical line emission from the knots in the stretched shell. Only the
    // long-wavelength colour excess contributes to the simulated radiance.
    vec2 a=R(.34-age*.03)*g;
    float fold=fb(vec3(4.*a,age*.091));
    vec2 coord=vec2(.444,.537)+vec2(.333,.296)*(a+.057*V(vec3(a*5.2,.04*age)).xy);
    vec3 ref=textureLod(infrared,coord,clamp(log2(1.12*540./(res.y*radius)),0.,3.5)).rgb;
    float lines=max(.0,ref.r-ref.g*.88-ref.b*.17-.009);
    float edge=exp(-abs(radial-.927)*3.2)*S(.47,.83,radial)*(1.-S(1.19,1.47,radial));
    outlight+=edge*pow(lines,1.22)*(1.14+4.81*fold)*mix(vec3(1.6,.42,.10),vec3(.23,.75,1.27),S(.19,.74,-a.x));
 }
 float fade=exp(-age*1.91);
 float thick=ease(3.11,4.13);
 vec3 c=(.72+fade*3.7)*outlight;
 vec3 diffuse=mix(vec3(.44,.67,1.),vec3(1.07,.513,.198),thick);
 vec3 d=normalize(vec3(g,.03));
 float n=fb(vec3(d.xy*8.,radial*.64-age*.32));
 float stem=fb(vec3(d.xy*17.,radial*1.62-age*.67)+.28*n);
 float tail=clamp(1.26*n+.62*stem-.15,.0,1.);
 float dustlight=tr*(.19+.81*tail);
 float falloff=(.022*fade+.0031+.0007*ease(4.7,5.96))/(.000072+l*l);
 c+=diffuse*falloff*(.24+1.18*dustlight)*exp(-l*(2.54+age*.59));
 c+=diffuse*ga(radial*1.43)*fade*5.47*(.35+tail);
 c+=vec3(.8,.54,.38)*ga(l*14.)*(.32+1.08*ease(4.23,5.87));
 c+=diffuse*(.076*exp(-89.*abs(p.y)-l*3.2)+.038*ga(l*6.));
 cover=tr;
 return c;
}
