//BANK
const vec3 L=vec3(-.829,.288,.481);
vec4 atlas(vec2 x,float n){return textureLod(tex,(x*.01447147+vec2(.50219727,.36645508)),n);}
float elev(vec2 x){
 float a=atlas(x,0.).r;
 if(t<31.14)return a;
 return a+ease(31.14,32.73)*(.014*(N2(x*77.)-.5)+.0063*(N2(x*174.)-.5)+.0027*(N2(x*443.)-.5));
}
float timeIce;
float distanceTo(vec3 q){return q.y-elev(q.xz);}
float trace(vec3 o,vec3 d){
 float t0=.004;
 float pad=.0;
 float back=.001;
 for(int i=0;i<162;i++){
    vec3 q=o+t0*d;
    if(t0>49. ||(q.y>8.9 && d.y>.0)||abs(q.x)>34.45||q.z>43.47||q.z< -25.15)break;
    float h=distanceTo(q);
    if(h<0.){
       float lo=back,hi=t0;
       for(int k=0;k<8;k++){
            float u=.5*(lo+hi);
            if(distanceTo(o+d*u)<0.)hi=u;else lo=u;
       }
       return (lo+hi)*.5;
    }
    back=t0;
    t0+=max(.002+t0*.0027,h*.509);
 }
 return 94.;
}
vec3 mountains(vec3 q,vec3 dir,float dist){
 vec4 top=atlas(q.xz,0.);
 float lod=clamp(log2(max(.015,dist*.002)/.016),0.,2.);
 float e=.0178*(1.+lod);
 vec2 dx=vec2(e,0.);
 vec3 n=normalize(vec3(atlas(q.xz-dx,lod).r-atlas(q.xz+dx,lod).r,2.*e,atlas(q.xz-dx.yx,lod).r-atlas(q.xz+dx.yx,lod).r));
 vec3 warp=q*vec3(9.2,7.63,10.9);
 vec3 turb=V(warp)+.424*V(warp*3.273);
 vec3 streak=q*vec3(9.53,4.14,11.13)+turb*.17;
 streak.y+=.34*streak.x+.28*streak.z;
 float ridge=fb(streak*1.611);
 float tail=fb(streak*8.+.37*V(streak*7.));
 float strata=fb(vec3(streak.x,streak.y*26.,streak.z)*1.4);
 float broken=fb(q*261.+turb*1.6);
 float vein=fb(q*631.+.71*V(q*284.));
 float k=.42*(ridge-.48)+.28*(strata-.49)+.53*(tail-.52)+.29*(broken-.5)+.224*(vein-.55);
 vec3 fine=V(streak*4.5)+.7*V(streak*12.61)+.58*V(q*266.)+.309*V(q*645.);
 float drifts=fb(vec3(q.x*1.4,q.z*1.31,q.y*1.8));
 vec3 n0=normalize(vec3(atlas(q.xz-dx*4.,1.68).r-atlas(q.xz+dx*4.,1.68).r,8.*e,atlas(q.xz-dx.yx*4.,1.68).r-atlas(q.xz+dx.yx*4.,1.68).r));
 float slope=mix(n.y,n0.y,.27)+.52*k+.09*(.52-top.w)+.17*(drifts-.49)+.083*n.z;
 slope+=.162*(tail-.5)+.111*(vein-.46)+.105*(broken-.53)-.111*n0.x;
 float snow=S(.636,.765,slope+.114*(q.y-7.18));
 float roof=S(5.55,6.71,q.y+.24*drifts+.488*k);
 snow*=roof;
 float oc=(.19+.772*top.b);
 float key=dot(n,L);
 vec3 rockflakes=V(q*vec3(19.,4.,18.)*1.89+turb*.26);
 vec3 micro=normalize(n+mix(.611,.252,snow)*fine+mix(.524,.162,snow)*rockflakes);
 float direct=max(.0,dot(L,micro));
 float bright=direct*(.36+.74*top.g)*S(-.16,.34,dot(n0,L))*S(-.138,.07,key);
 float shadow=mix(.024,1.,S(.02,.85,top.g));
 float bounce=sat(dot(micro,vec3(.58,.69,.22)))*(.193+.85*oc);
 vec3 ice=vec3(.576,.667,.721)*(.846+.349*tail+.27*k);
 vec3 granite=vec3(.074,.078,.083)*(.28+.976*sq(.42+strata)+.68*k+.192*vein);
 granite*=1.+.61*(strata-.489)+.12*sin(1771.*q.y+tail*2.);
 vec3 ground=mix(granite,ice,snow);
 vec3 light=mix(vec3(2.62,.924,.336),vec3(2.73,1.34,.538),S(31.24,36.33,t));
 float gleam=pow(max(.0,dot(micro,normalize(L-dir))),56.);
 vec3 cold=(vec3(.061,.128,.281)*(.23+.98*oc)*(.41+.81*n.y)+vec3(.108,.173,.34)*bounce*.43+.037*vec3(.93,.664,.469)*top.g);
 vec3 base=ground*(light*bright*shadow+cold*oc)+gleam*shadow*vec3(.711,.387,.234)*(.25+snow*.55);
 float lightpath=exp(-abs(q.y-8.4)*1.6);
 base+=vec3(.362,.327,.32)*pow(max(.0,1.-abs(dot(dir,n))),6.)*1.*lightpath*top.g*bright;
 // The cooling surface follows real gullies and fracture contours.
 float scale=2.1+.61*ridge;
 vec3 v=q*vec3(1.43,1.69,1.63);
 float strand=fb(v+.81*V(v)+.38*V(v*4.1)+.166*V(v*10.7));
 float damage=abs(strand+.079*tail-.518);
 float cracks=abs(fb(q*12.1+1.04*V(q*6.))+.08*broken-.533);
 float thick=S(.279,.677,drifts+.26*(ridge-.48));
 float stream=abs(.162*sin(q.x*2.63+.82*turb.z)+.071*sin(q.x*6.43)+q.x*.431-.94*(q.z+1.46)+.216*sin(.97*q.x)+.374*sin(.81*q.z)+.562*(strand-.5)+.104*turb.x);
 float heat=(.64+.77*thick)*exp(-damage*48.)+.37*exp(-cracks*127.);
 heat*=.113+2.92*sq(.14+thick);
 heat+=exp(-stream*10.9)*(.39+6.91*tail);
 heat+=sq(1.-top.b)*thick*.533;
 float freeze=S(31.07,34.71,t+.7*(q.y-7.04)+1.21*(ridge-.48)+.73*(tail-.46));
 vec3 crust=vec3(.052,.023,.028)*(.613+1.016*top.b)*(.48+.89*strata+.56*k);
 float hotness=(1.-freeze);
 vec3 molten=hot(heat*(.27+1.26*broken+.63*vein)*hotness)+crust+vec3(.181,.033,.006)*thick;
 return mix(molten,base,freeze)+vec3(.66,.381,.132)*exp(-stream*32.)*freeze*(1.-timeIce);
}
vec3 atmosphere(vec3 d){
 vec2 coord=vec2(.415+.171*atan(d.x,d.z),.534+.308*asin(clamp(d.y,-.98,.98)));
 vec3 scene=textureLod(skyMap,coord,1.).rgb;
 vec3 col=mix(vec3(.721,.454,.289),vec3(.043,.108,.241),S(-.07,.234,d.y));
 col=mix(col,vec3(.005,.021,.084),S(.23,.72,d.y));
 float y=max(.002,d.y+.051);
 vec2 p=d.xz/(y+.197);
 float high=fb2(p*vec2(2.1,3.62)+.125*fb2(p*4.));
 float cirrus=S(.442,.79,high+.114*fb2(p*vec2(3.26,8.5)))*S(.041,.211,y);
 col+=vec3(.61,.55,.53)*cirrus*(1.-S(.31,.58,y))*.71;
 col+=min(scene*vec3(.009,.008,.009),vec3(.34,.23,.136))*(1.-S(.12,.42,y));
 col+=vec3(.89,.5,.22)*pow(max(.0,dot(L,d)),4.);
 vec3 dark=vec3(.026,.007,.011)+vec3(.562,.178,.052)*exp(-abs(d.y)*9.6);
 dark+=skyStars(d.xy)*.098+vec3(.279,.113,.028)*exp(-abs(d.y)*77.);
 return mix(dark,col,timeIce);
}
vec4 clouds(vec3 d,float z){
 float th=.0;
 vec3 g=vec3(.0);
 float fade=ease(30.48,34.26);
 float down=ease(37.81,40.76);
 float foggy=ga((t-31.32)*1.33);
 float bottom=5.17+.27*sin(t*.87)+.51*down;
 float roof=7.037+.3*down;
 float a=min((bottom-eye.y)/d.y,(roof-eye.y)/d.y);
 float b=max((bottom-eye.y)/d.y,(roof-eye.y)/d.y);
 float start=max(.01,a),end=min(min(z,29.),b);
 float dt=(end-start)/34.;
 if(dt<.0001 || (fade+foggy)<.001)return vec4(.0);
 float j=h(gl_FragCoord.xy+t*88.97);
 for(int i=0;i<34;i++){
    vec3 p=eye+d*(start+(float(i)+j)*dt);
    p.x+=t*.098;
    vec3 q=p*vec3(.69,1.23,.568);
    float m=N(q+.485*V(q*2.12));
    float det=fb(4.13*q+.6*V(q*6.3));
    float u=.54*m+.626*det;
    float v=(p.y-bottom)/(roof-bottom);
    float mist=S(.538,.741,u+.21*(.57-v)+down*.061);
    float density=mist*ga((v-.52)*3.1)*(.43+.21*down+.37*foggy);
    float alpha=1.-exp(-dt*density*2.27);
    vec3 material=mix(vec3(.136,.222,.41),vec3(1.216,.917,.647),sat(v*.96+.42*det-.41*mist));
    material=mix(vec3(.732,.29,.091)*(.73+.61*det),material,timeIce);
    g+=(1.-th)*material*alpha;
    th+=(1.-th)*alpha;
    if(th>.991)break;
 }
 return vec4(g,th)*max(fade,foggy);
}
void main(){
 vec3 dir=cameraRay(uv);
 float z=trace(eye,dir);
 timeIce=S(31.36,34.19,t);
 vec3 air=atmosphere(dir);
 vec3 fog=mix(vec3(.47,.136,.045),vec3(.224,.37,.618),timeIce);
 vec3 c=air;
 if(z<85.){
    vec3 p=eye+z*dir;
    c=mountains(p,dir,z);
    float coverage=exp(-.032*z*(1.+.58*sat(7.-p.y)));
    vec3 horizon=mix(fog,air,S(16.,49.,z));
    c=mix(horizon,c,coverage);
 }
 vec4 mist=clouds(dir,z);
 c=c*(1.-mist.a)+mist.rgb;
 if(t<31.68){
    vec3 lava=textureLod(src,uv,.0).rgb;
    vec2 p=fixuv(uv);
    float v=p.y-.209+.151*p.x*p.x+.022*p.x;
    // Transmittance above the rim and below vapor cover are evaluated
    // separately. The new terrain is already solid under the cloud deck.
    float depth=sat((t-28.73)/2.67);
    float haze=fb(vec3(3.1*p.x,4.8*p.y,2.1)-vec3(.66,.19,.34)*(t-29.));
    float gust=fb(vec3(8.9*p.x,20.*p.y,1.1)-vec3(1.59,.61,.43)*(t-29.)+haze*2.8);
    float fog=ga((t-30.17+.64*(haze-.49)+.37*(gust-.56))*1.13);
    float low=S(.003,.28,-v+.16*(haze-.38));
    float advance=t-.38*v+.67*(haze-.493)+.25*(gust-.429);
    float window=S(29.47,31.09,advance)*mix(low,1.,ease(30.15,31.22));
    float hazeht=exp(-abs(v+.134*(haze-.6))*8.);
    vec3 plume=vec3(.81,.233,.061)*(.14+1.09*haze*haze+.35*gust)+vec3(1.29,.551,.21)*hazeht*(.135+.77*haze);
    float warm=1.-ease(30.76,31.63);
    c=mix(lava,c*(1.-.307*warm),max(window,ease(31.05,31.61)));
    float a=1.-exp(-fog*1.91*ease(28.62,29.56)*(1.-ease(31.,31.66))*(.25+1.74*sq(haze)+.27*gust));
    c=mix(c,plume,a*(.612+.283*hazeht));
 }
 if(t>33.13 && t<39.28){
   vec3 q=eye+dir*max(.01,dot(vec3(.0,8.756,.0)-eye,dir));
   vec3 local=q-vec3(.0,8.765,.0);
   vec3 flow=local+vec3(-.24,.0,.13)*(t-35.);
   vec3 streak=flow*vec3(1.02,3.6,4.3);
   float wind=fb(streak*2.7+V(streak*6.67)+.94*V(streak*2.3));
   float ice=fb(streak*8.8+2.4*wind);
   float spin=S(.53,.76,wind+.21*ice);
   float weight=ga((local.y-.03+.19*abs(local.z)+.086*wind)/(.068+.136*abs(local.x)))*ga((local.x-.18)*1.456)*ga(local.z*2.41);
   c+=weight*(.043+.596*spin)*vec3(1.12,.869,.667)*ease(33.13,35.82)*(1.-ease(38.41,39.28));
 }
 if(t>37.5){
    // The far faces take the colour of the evening first. Warm and cold
    // portions share the terrain normals, ridges, ambient light and parallax.
    float back=ease(37.9,40.96);
    vec2 field1=fixuv(uv);
    float depth=S(2.,19.,z);
    float near0=ga(1.36*length(field1-vec2(.332,.19)));
    float sunward=ga(3.65*length(field1-vec2(.237,.333)));
    vec3 cell=eye+dir*min(z,29.);
    float ground=fb(cell*3.68+.338*V(cell*5.184));
    float temp=sat(back*(.53+.5*depth+.45*near0));
    float l=dot(c,vec3(.26,.6,.14));
    c=mix(c,c*vec3(1.241,.848,.492)+vec3(.125,.043,.012)*(.41+.71*ground),temp);
    c+=temp*vec3(1.24,.649,.196)*(.565*sunward+.207*near0)*S(.64,12.,z);
    if(z<31.){
      vec3 rust=vec3(.672,.363,.196)*(.166+.994*l)*(.412+1.386*sq(ground));
      c=mix(c,rust,S(38.41,41.,t+.84*(ground-.54)-.136*cell.z)*.921);
    }
 }
 frag=vec4(c,z);
}



