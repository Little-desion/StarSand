// The cutaway closes behind the observer. Units are outer stellar radii.
// Each ray integrates a turbulent column in the falling mantle, the advancing
// front and the buoyant heated matter beneath it, in order from the lens.
float shockAt(float u){
    return .046+.151*(1.-exp(-max(0.,u-127.056)*1.324))-.019*S(129.2,134.87,u)+.075*S(137.57,141.04,u)+.048*sq(max(.0,u-140.21));
}
float ironAt(float u){
    return .126-.014*S(122.3,125.1,u)-.051*S(125.21,126.99,u)-.041*S(126.48,127.06,u)
     +.009*ga((u-127.192)*13.)+.0026*ga((u-127.57)*11.);
}
vec3 iron(vec3 p,vec3 rd,float rad,float quench){
    vec3 n=normalize(p);
    vec3 q=n;
    q.xz=R(.189*(t-121.)+.421*n.y+.384*quench)*q.xz;
    q.yz=R(.123*quench)*q.yz;
    vec4 n0=turb(q*.447+vec3(.013,.014,.011)*t);
    vec4 n1=turb(q*.983+.099*n0.xyz+vec3(.018,.023,.024)*t);
    vec4 n2=turb(q*3.384+.197*n1.xyz+.071*n0.xyz);
    vec4 n3=turb(q*10.41+.091*n2.xyz+.291*n1.xyz);
    float a=gas(q*28.8+.321*n2.xyz+.151*n3.xyz).w;
    float ps=n3.w*.46+n2.x*.446+.118*n3.y+.139*n1.x+.181*n0.z;
    float cells=pow(1.-abs(ps),6.);
    float heat=.973*n0.a+.88*n1.z+.722*n2.w+.351*n3.z+.68*a;
    float rim=1.-abs(dot(rd,n));
    float intensity=.381+.751*rim*rim+.037*turb(q*22.).x;
    float chisel=.67+.29*q.y+.685*ga(n2.w*9.)+.354*ga(n1.w*12.)+.151*ga(n3.z*12.);
    float v=clamp(intensity*exp(heat-.403)*chisel*(.532+1.14*cells),.036,4.);
    vec3 flux=carbon(v*(1.45+quench));
    vec3 c=flux+vec3(.044,.012,.004)+solder*.631*pow(rim,3.);
    c+=solder*(.051+1.431*quench)*(.42+cells);
    return mix(c,(vec3(1.314,2.32,3.51)+.147*c)*(.31+.64*cells+3.*rim*rim),ease(126.84,127.14));
}
float distanceShock(vec3 p,float shock,float wind,float stall,float dawn){
 float r=length(p);
 vec3 m=p/max(.0001,r);
 vec4 f=turb(m*.539+vec3(.0,.0,.076)*wind);
 vec4 v=turb(m*1.937+.113*f.xyz+vec3(.034,.067,.021)*wind);
 float a=dot(m,normalize(vec3(-.993,.048,-.043)));
 float b=dot(m,normalize(vec3(-.923,-.267,-.314)));
 float c=dot(m,normalize(vec3(-.811,.226,.519)));
 float grow=exp((a-1.)*21.26)*S(135.08,139.68,t)+.79*exp((b-1.)*23.25)*S(135.6,138.3,t)+.61*exp((c-1.)*26.08)*S(134.64,137.71,t);
 return (r/shock-1.)-(.077*f.z+.084*f.a+.058*v.w+.023*v.x)*(.46+.53*stall)-grow*(.273+.167*f.x)*(.45+.55*dawn);
}
vec3 burn(vec3 ro,vec3 rd){
 float blast=ease(126.972,127.157);
 float quench=ease(125.55,127.016);
 float shock=shockAt(t);
 float rc=ironAt(t);
 float rise=ease(134.76,140.12);
 float fly=ease(139.21,142.67);
 float fold=ease(122.19,125.11);
 float stall=ease(128.103,130.84);
 float cold=ease(127.081,128.094);
 float ca=ease(124.52,126.941);
 float flash=ga((t-127.078)*7.65);
 float b=length(cross(ro,rd));
 float mid=-dot(ro,rd);
 float d=length(ro);
 vec2 impact=sphereHit(ro,rd,rc);
 bool hard=impact.x>0.;
 float rmax=mix(1.191,.562,ease(123.,126.53))+.379*fly;
 float left=max(.0,d-rmax);
 float right=min(d+rmax,length(ro)*1.884+.233+.783*fly);
 if(hard)right=min(right,impact.x);
 vec3 endColor=vec3(.001,.0012,.004)+.003*outer(ro,rd);
 if(hard)endColor=iron(ro+rd*right,rd,rc,quench);
 float behind=S(-.026,.041,mid);
 float halo=exp(-abs((b-rc)/rc)*3.1);
 float lobe=exp(-max(.0,b-rc)/(rc*.82));
 float limb=(1.-S(.932,1.072,b/rc))*(1.-float(hard));
 vec3 hot0=mix(vec3(1.81,.516,.061),vec3(.39,1.08,2.4),blast);
 endColor+=hot0*behind*(.116*lobe+.361*halo+.61*limb+.129*quench*exp(-b*11.))*(1.+2.71*flash);
 // A cross section of the hot core below the stalled shock.
 float fore=1.;
 vec3 sum=vec3(0.);
 float total=max(.000001,right-left);
 float entry=d-.001;
 float jit=h(gl_FragCoord.xy);
 float wind=t-123.;
 vec3 plume=normalize(vec3(-.993,.048,-.043));
 vec3 plumeB=normalize(vec3(-.923,-.267,-.314));
 vec3 plumeC=normalize(vec3(-.811,.226,.519));
 float dawn=ease(135.22,139.47);
 float speed=.031*wind+.319*ca+.178*blast;
 float closeup=ease(127.,129.924);
 float nearest=length(ro);
 float drift=.027*(t-128.);
 float scale=mix(.512,.229,ease(122.,126.))*mix(1.,1.61,fly);
 float inv=1./scale;
 float x0=0.;
 float stepL=.0;
 for(int i=0;i<96;i++){
    float a=(float(i)+.082+.823*fract(jit+float(i)*.618034))/96.;
    // Distribute more samples at the moving boundary. A distance driven
    // step keeps the lit layer from flattening to a hard polygon edge.
    float x=left+total*mix(a,a*a,.671*closeup);
    float ds=total*(1.+.671*closeup*(2.*a-1.))/96.;
    vec3 p=ro+rd*x;
    float r=length(p);
    if(r>rmax)continue;
    vec3 n=p/max(.0001,r);
    vec3 z=p*inv;
    float depth=1.-S(.68*rmax,rmax,r);
    vec4 u=turb(n*.459+z*.176+vec3(.0,.0,.076)*wind);
    vec4 v=turb(n*1.472+.113*u.xyz+.52*z+vec3(.034,.067,.021)*wind);
    // Intermittent lobes in the gain region, advected up toward the pressure front.
    vec3 radial=n*(r/max(shock,.001)+.114);
    float lob=ga(length(n-plume)*3.26)*S(135.08,139.68,t)+.79*ga(length(n-plumeB)*3.41)*S(135.6,138.3,t)+.61*ga(length(n-plumeC)*3.61)*S(134.64,137.71,t);
    float flutes=.077*u.z+.084*u.a+.058*v.w+.023*v.x;
    float disp=(.46+.53*stall)*flutes;
    float lift=lob*(.273+.167*u.x)*(.45+.55*dawn);
    float edge=shock*(1.+disp+lift);
    float sd=r-edge;
    float w0=.00241+.00009*stall+.0016*fly;
    // Heating and propagation depend on position within the flow.
    float region=blast*(1.-S(-.012,.012,sd));
    vec3 zc=z*.79+n*(.071+speed);
    zc.yz=R(.13*r-.091*wind)*zc.yz;
    zc.xy=R(.074*u.w+.116*zc.z)*zc.xy;
    vec4 n0=turb(zc*.671+.107*u.xyz);
    vec4 n1=turb(zc*1.736+.172*n0.xyz+.072*v.xyz);
    vec4 n2=turb(zc*5.133+.133*n1.xyz+.15*n0.xyz);
    float density=clamp(.386+.49*n0.w+.23*n1.z+.194*n2.x+.119*n2.y,.0,1.29);
    float body=0.;
    vec3 light=vec3(0.);
    float fog=.013+.18*S(.21,.83,density);
    // Sparse, optically thick accretion streams. Stretch in angle so that
    // the motion of the inflow can be read while the lens pans tangent.
    float yarn=pow(sat(.494+.571*u.w+.31*v.z+.14*n1.w),3.22);
    float ar=1.-sat(abs(dot(n,rd)));
    float outside=1.-region;
    float env=exp(-max(.0,r-mix(rc,edge,blast))*mix(5.1,10.32,closeup));
    float bright=.161+.45*env+.24*pow(sat(.76+.45*v.w),3.);
    float notch=ga((r-rc)*52.);
    float kettle=(.096+.69*density+1.049*yarn)*(.51+.42*n2.w+.29*n1.w);
    vec3 fuel=carbon(min(3.,max(.001,bright*kettle*(.89+1.68*yarn))))*(.27+.871*env);
    float shell=ga((r-rc)*mix(8.,52.,closeup));
    float g=ga((r-rc-rc*.109-.032*n0.y)*mix(39.,96.,closeup));
    float before=.92*(1.-.63*fold);
    float band=exp(-abs(n.y+.09*v.z)*8.)*(.29+.819*yarn);
    float haze=(.111+.27*fold+.14*quench)*fog;
    float entrain=(.161+.83*yarn+band)*(.281+.719*density);
    body+=outside*(haze+.57*entrain+shell*.74*sq(density)+.156*yarn);
    light+=outside*(fuel*(.267+entrain)*1.58+vec3(.012,.004,.005)*density);
    light+=outside*hot0*notch*sq(density)*.261;
    light+=outside*hot0*(.24*shell*yarn+g*.667*sq(density))*(1.+quench*1.362);
    // The blue-white arc thickens at grazing angles. Veins run through
    // the shell, independent of both the camera and the field of view.
    if(blast>.0 && abs(sd)<.079+.21*fly){
        float rim=sd/w0+.91*n1.z+.56*n2.x;
        float crest=ga(.553*rim);
        float area=ga(.133*rim);
        float froth=ga(.641*(rim+2.13+1.92*n0.a));
        float split=exp(-abs(rim)*.46);
        float high=.35+.67*density+1.02*sq(max(.0,n2.z));
        float k0=.19+.81*pow(sat(.412+.82*n1.w+.596*v.z+.291*n2.w),2.72);
        float k1=exp(-abs(.26*v.x+.47*n1.w+.34*n0.w+n2.w*.143)*12.);
        vec3 line=mix(vec3(.019,.13,1.18),vec3(.271,.933,1.96),high*.71);
        float pores=gas(z*14.16+.273*n1.xyz+vec3(.0,.0,.116)*wind).a;
        float areaL=pow(sat(.54+.688*(u.z+v.z*.57)+.27*n2.x),3.);
        float texture0=.12+2.56*areaL+3.82*k1;
        float flecks=.023+.29*k0+.62*sq(pores);
        float vein=ga((pores-.38)*9.3);
        float intensity=blast*(1.+.47*ar)*(.74+.26*n1.w);
        float inside=1.-S(-.22,1.1,rim);
        float pulse=.233+1.132*high+.38*ar;
        vec3 blue=(line*crest*(.42+.43*sq(high))+edgeIce*froth*.145+.008*arctic*area)*intensity*flecks*texture0;
        blue+=.613*vec3(.843,1.471,1.94)*vein*k1*sq(high)*crest;
        blue+=.015*arctic*area;
        blue+=vec3(.21,.697,1.51)*split*high*.096;
        float golden=ease(135.16,141.16)*S(.098,.817,lob+.481*n1.y);
        light+=(1.-.498*dawn)*mix(blue,blue*vec3(3.71,.45,.08),golden)*1.296;
        light+=carbon(.819+1.82*density)*crest*yarn*1.84;
        body+=blast*(crest*(.63+2.236*areaL)+area*.43+split*.585);
    }
    if(region>.001){
        vec3 buoy=p/max(.061,shock);
        buoy*=.98;
        buoy.xz=R(.085*wind-.22*r)*buoy.xz;
        vec4 q=turb(buoy*.61-.41*n*dawn+.109*n0.xyz);
        vec4 f=turb(buoy*1.87+.148*q.xyz);
        float perturb=.123*u.a+.088*q.x+.064*f.w+.044*n2.a;
        float reach=(.314+.066*dawn+.127*lob+perturb);
        float y=r/shock;
        float inside=reach-y;
        float hotzone=S(-.069,.016,inside);
        float pressure=ga(inside*32.);
        vec4 film=turb(buoy*5.921+.187*q.xyz+.124*f.xyz);
        float ornate=gas(buoy*17.98+.281*f.xyz+.167*film.xyz).w;
        float corkscrew=.31*n1.w+.201*v.a+.43*q.x+.19*film.z;
        float waves=ga((f.w+.29*q.y+.48*v.w+.145*film.x)*9.91);
        float hot=clamp(.191+.43*q.z+.29*f.w+.421*v.a+.268*film.z+.117*ornate,.0,1.61);
        float trace=1.24/(1.+r*r*736.);
        float overturn=region*ease(128.44,132.18);
        float arc=(1.-.79*hotzone)*(1.-.91*dawn);
        float rift=pow(sat(.63*ornate+.43*film.w+.19+.421*corkscrew),2.16);
        float crust=(.127+.53*rift+waves*.561+hot*hot*.86);
        vec3 lave=carbon(min(4.31,crust*(.496+.711*dawn)))*(.736+.462*lob);
        float ember=pow(max(.0,.12+corkscrew),4.);
        float shroud=.23+.664*(1.-rift);
        float ash=S(.076,.254,inside);
        light+=region*arctic*(.017+.039*hot)*(.43+sq(density))*(.066+arc)+hot0*region*.159*trace;
        body+=region*(.098+.067*density+2.54*hotzone*shroud+pressure*.28);
        vec3 plumeLight=2.45*lave+.32*solder*sq(ornate)+vec3(.018,.002,.0);
        light+=overturn*plumeLight*hotzone*(1.-.97*ash)*(.63+1.56*dawn);
        light+=overturn*(solder+milk*rift)*pressure*(.127+4.39*hot*hot+4.18*waves+.826*lob)*(.511+1.11*rise);
        light+=overturn*vec3(2.31,.14,.038)*ember*hotzone*.18;
    }
    // Convection fingers. Each has a rising cap, a rolled lip and a narrower
    // trailing stream. Sample the inside wall from just off the lifting column.
    if(t>131.25 && n.x<-.032){
        float heatTime=ease(131.31,135.12);
        float spread=S(137.41,142.,t);
        vec3 point=p/shock;
        float height=-point.x;
        float a=dot(point,plume);
        vec2 pt=point.yz;
        float drift0=.086*sin(height*5.517+wind*.94);
        vec2 loc=pt-vec2(-.105+.033*sin(wind*.92+height*3.71),-.122+.073*cos(height*5.18+.361*wind));
        float phase=height-.162*wind;
        vec3 q=vec3(phase,loc);
        vec4 bb=turb(q*.84+.107*n0.xyz);
        vec4 ff=turb(q*2.07+.122*bb.xyz+.037*v.xyz);
        float g=ga((height-.59)*8.);
        float z1=height-(.342+.677*S(135.65,141.7,t));
        float a1=length(loc+vec2(.012,.021)*bb.xy);
        float rr=.153+.069*dawn;
        float eddy=length(vec2(a1-rr,z1+.087));
        float cap=length(vec2(a1*.68,z1))-.198;
        float waist=a1-(.105+.054*bb.w)+.013*ga(z1*7.);
        float stem=max(waist,z1);
        float g0=min(cap,min(eddy-.092,stem));
        float h1=height-(.282+.751*S(133.83,139.77,t));
        float r2=length(pt-vec2(.26+.08*sin(height*4.+t*.98),.035+drift0));
        float f2=length(vec2(.61*r2,h1))-.133;
        float f3=max(r2-.13,h1);
        float h2=height-(.376+.719*S(136.32,141.263,t));
        float r3=length(pt-vec2(-.213+.086*sin(height*6.+t*.53),.163+drift0));
        float g1=min(min(f2,f3),min(length(vec2(r3*.62,h2))-.172,max(r3-.089,h2)));
        float distance0=min(g0,g1)+.059*bb.w+.026*ff.z+.018*n2.x;
        if(distance0<.104){
            vec4 vein=turb(q*7.123+.29*bb.xyz+.16*ff.xyz);
            float u0=gas(q*21.7+.143*vein.xyz+.32*ff.xyz).a;
            float fine=ga((vein.z+.57*bb.w+.41*ff.z)*7.73);
            float furnace=.423+.683*vein.w+.546*ff.w+.869*bb.y+.64*fine+.166*u0;
            float z0=distance0+.016*vein.x+.011*(u0-.5);
            float blade=ga(z0*87.);
            float roll=ga((z0-.019-.018*vein.z)*32.);
            float fill=1.-S(-.043,-.01,z0);
            float shine=exp(-126.*abs(z0+.008))+.371*fine*roll;
            float form=heatTime*S(.17,.53,height)*S(.012,.080,x);
            vec3 charge=carbon(min(5.91,exp(1.61*furnace-1.16)))*(.092+.87*fine+.74*u0);
            light+=form*(charge*(5.8*blade+2.72*roll+1.81*fill)+solder*(.724+1.89*sq(furnace))*shine);
            body+=form*(3.81*roll+12.1*blade+22.1*fill);
        }
    }
    // Radiance and extinction, in linear light.
    float stepSize=ds*inv*depth;
    float alpha=1.-exp(-stepSize*body*(2.19+.571*stall));
    sum+=fore*stepSize*light*mix(3.69,4.11,blast);
    fore*=1.-alpha;
    if(fore<.007)break;
 }
 vec3 outcol=sum+fore*endColor;
 outcol*=mix(vec3(.75,.545,.458),vec3(.596,.607,.764),cold);
 outcol*=mix(vec3(1.),vec3(1.214,.947,.726),dawn);
 outcol=outcol*pow(clamp(outcol,vec3(.0001),vec3(1.45)),vec3(.503+.131*stall));
 outcol+=vec3(.002,.002,.006);
 float tail=ease(139.11,142.76);
 outcol*=1.+tail*vec3(.82,.89,.78);
 vec3 flareDir=normalize(vec3(-1.,.074,.234));
 float streak=pow(max(.0,dot(rd,flareDir)),8.);
 outcol+=tail*solder*streak*(.064+.27*gas(rd*2.713+vec3(.41*t,.11,.73)).w);
 // Resolve the radiatively thin folded sheets at their first intersection.
 if(blast>0.){
    vec3 web=vec3(0.);
    float facing=0.;
    float depth0=0.;
    float v0=max(.0,mid-sqrt(max(.0,sq(1.181*shock*(1.+.213*dawn))-b*b)));
    float v1=max(.0,mid+sqrt(max(.0,sq(1.198*shock*(1.+.213*dawn))-b*b)));
    float mag=0.;
    if(v1>v0){
        float len=(v1-v0)/56.;
        float prev=100.;float previousRay=v0;
        for(int j=0;j<56;j++){
            float x=v0+(float(j)+.04+.92*fract(jit+.618034*float(j)))*len;
            vec3 p=ro+x*rd;
            float r=length(p);
            vec3 m=p/max(.0001,r);
            vec4 f=turb(m*.539+vec3(.0,.0,.076)*wind);
            vec4 v=turb(m*1.937+.113*f.xyz+vec3(.034,.067,.021)*wind);
            float grow=ga(length(m-plume)*3.26)*S(135.08,139.68,t)+.79*ga(length(m-plumeB)*3.41)*S(135.6,138.3,t)+.61*ga(length(m-plumeC)*3.61)*S(134.64,137.71,t);
            float u=(r/shock-1.)-(.077*f.z+.084*f.a+.058*v.w+.023*v.x)*(.46+.53*stall)-grow*(.273+.167*f.x)*(.45+.55*dawn);
            if(j>0 && prev*u<.0){
              float lo=previousRay,hi=x,dl=prev,dh=u;
              // Refine intersections in the moving fluid, not in camera steps.
              for(int s=0;s<4;s++){
                 float v=mix(lo,hi,clamp(dl/(dl-dh),.19,.81));
                 float val=distanceShock(ro+rd*v,shock,wind,stall,dawn);
                 if(val*dl>0.){lo=v;dl=val;}else{hi=v;dh=val;}
              }
              vec3 point=normalize(ro+rd*mix(lo,hi,clamp(dl/(dl-dh),0.,1.)));
              f=turb(point*.539+vec3(.0,.0,.076)*wind);
              vec4 v0=turb(point*.784+.09*f.xyz+vec3(.039,.056,.077)*wind);
              vec4 w=turb(point*3.287+.215*v0.xyz+vec3(.04,.057,.143)*wind);
              vec4 strand=turb(point*10.41+.118*w.xyz+.31*v0.xyz+.031*wind);
              float thin0=gas(point*27.+.311*w.xyz+.176*strand.xyz).a;
              float flux=.67*v0.a+.49*w.w+.23*strand.z+.136*thin0+.29*f.a;
              float line=ga(flux*9.16);
              float dust0=exp(1.27*w.z+.726*v0.w+1.04*strand.x+.21*thin0);
              float limb=sq(1.-abs(dot(point,rd)));
              float profile=.981;
              float depth=S(.0,.052,x)*(1.-S(.414,1.08,x));
              float gain=profile*depth*min(6.1,dust0)*(.082+1.72*line+.107*thin0)*(.176+1.11*limb);
              vec3 kelvin=mix(vec3(.014,.121,.836),vec3(.281,.996,1.554),line);
              kelvin*=.16+1.43*sat(.44+.63*v0.z+.228*f.y+.531*w.x);
              vec3 brass=vec3(1.98,.383,.043)*(1.+line+.13*thin0);
              web+=gain*mix(kelvin,brass,S(.27,1.19,.31*w.x+.33*line+grow*.71+rise*.292));
              mag+=gain;
            }
            prev=u;previousRay=x;
        }
    }
    web*=mix(.63,1.09,S(.019,.462,mag));
    outcol+=blast*web*(1.-.65*dawn)*(.641+.476*stall)/(.876+.243*mag);
 }
 
 outcol+=hot0*(.063+.047*quench)*behind*ga(1.41*b/(rc+.049))*fore;
 outcol+=vec3(.591,.974,1.61)*flash*(.062+2.87*exp(-12.8*b))*behind;
 return outcol;
}
void main(){
 vec3 ro=(eye-birth)/17.5;
 vec3 rd=rayAt(uv);
 vec3 a=burn(ro,rd);
 if(t<123.55){
    vec3 b=textureLod(src,uv,0.).rgb;
    float z=length(cross(ro,rd));
    float w=ease(121.36,123.55);
    float reveal=S(.0,1.,w+.77*w*(1.-w)*(.83-4.41*z));
    a=mix(b,a,reveal);
 }
 frag=vec4(max(a,vec3(.0)),1.);
}
