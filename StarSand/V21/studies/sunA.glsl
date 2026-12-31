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
    float heat=.973*n0.a+.88*n1.z+.722*n2.w+.351*n3.z+.48*a;
    float rim=1.-abs(dot(rd,n));
    float intensity=.381+.751*rim*rim+.037*turb(q*22.).x;
    float chisel=.67+.29*q.y+.685*ga(n2.w*9.)+.354*ga(n1.w*12.)+.151*ga(n3.z*12.);
    float v=clamp(intensity*exp(heat-.403)*chisel*(.532+1.14*cells),.036,4.);
    vec3 flux=carbon(v*(1.45+quench));
    vec3 c=flux+vec3(.044,.012,.004)+solder*.631*pow(rim,3.);
    c+=solder*(.051+1.431*quench)*(.42+cells);
    return mix(c,(vec3(1.314,2.32,3.51)+.147*c)*(.31+.64*cells+3.*rim*rim),ease(126.84,127.14));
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
 float flash=ga((t-127.078)*4.47);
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
 vec3 plume=normalize(vec3(.983,.154,-.074));
 vec3 plumeB=normalize(vec3(.801,-.296,-.594));
 vec3 plumeC=normalize(vec3(.888,.236,.458));
 float dawn=ease(135.22,139.47);
 float speed=.031*wind+.319*ca+.178*blast;
 float closeup=ease(127.,129.924);
 float nearest=length(ro);
 float drift=.027*(t-128.);
 float scale=mix(.512,.229,ease(122.,126.))*mix(1.,1.61,fly);
 float inv=1./scale;
 float x0=0.;
 float stepL=.0;
 for(int i=0;i<84;i++){
    float a=(float(i)+.174+.65*jit)/84.;
    // Distribute more samples at the moving boundary. A distance driven
    // step keeps the lit layer from flattening to a hard polygon edge.
    float x=left+total*mix(a,a*a,.671*closeup);
    float ds=total*(1.+.671*closeup*(2.*a-1.))/84.;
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
    float disp=(.22+.78*stall)*flutes;
    float lift=lob*(.393+.23*u.x)*(.45+.55*dawn);
    float edge=shock*(1.+disp+lift);
    float sd=r-edge;
    float w0=max(.00098,.009*stall*shock+.00136+.009*fly);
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
    light+=outside*(fuel*(.267+entrain)*1.23+vec3(.012,.004,.005)*density);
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
        vec3 line=arctic*.789+vec3(.179,.897,1.62)*sq(high);
        float intensity=blast*(1.+.47*ar)*(.74+.26*n1.w);
        float inside=1.-S(-.22,1.1,rim);
        float pulse=.233+1.132*high+.38*ar;
        vec3 blue=(line*crest*(1.047+sq(high))+edgeIce*froth*.362+.17*arctic*area)*intensity;
        blue+=vec3(.747,1.268,1.517)*split*high*1.13;
        float golden=ease(135.16,141.16)*S(.098,.817,lob+.481*n1.y);
        light+=mix(blue,blue*vec3(3.11,.67,.171),golden);
        light+=carbon(.819+1.82*density)*crest*yarn*1.161;
        body+=blast*(crest*.86+area*.218+split*.318);
    }
    if(region>.001){
        vec3 buoy=p/max(.061,shock);
        buoy*=.98;
        buoy.xz=R(.085*wind-.22*r)*buoy.xz;
        vec4 q=turb(buoy*.61-.41*n*dawn+.109*n0.xyz);
        vec4 f=turb(buoy*1.87+.148*q.xyz);
        float perturb=.123*u.a+.088*q.x+.064*f.w+.044*n2.a;
        float reach=(.397+.34*dawn+.53*lob+perturb);
        float y=r/shock;
        float inside=reach-y;
        float hotzone=S(-.22,.17,inside);
        float pressure=ga(inside*9.81);
        float tongues=.117+.41*abs(q.z)+.81*sq(.881*f.y+.231*n1.z);
        float waves=ga((f.w+.29*q.y+.48*v.w)*7.87);
        float hot=clamp(.297+.629*q.z+.31*f.w+.371*v.a+.321*n2.z,.04,1.29);
        float flame=(.34+1.7*hot*hot)*(.612+.381*pressure+.45*waves);
        float trace=1.31/(1.+r*r*361.);
        float spark=(.38+.611*waves)*pressure+.287*trace;
        float overturn=region*ease(128.,131.17);
        float arc=(1.-.71*hotzone)*(1.-.86*dawn);
        light+=region*arctic*(.173+.227*hot)*(.3+sq(density))*(.57+arc)+hot0*region*.27*trace;
        body+=region*(.14+.48*density+(.511+.61*dawn)*hotzone);
        light+=overturn*carbon(min(3.64,flame*(.74+.51*dawn)))*(.356*spark+hotzone*(.382+.615*dawn)+.128*pressure*hot);
        light+=overturn*solder*pressure*sq(tongues)*(.26+.94*rise);
    }
    // Radiance and extinction, in linear light.
    float stepSize=ds*inv*depth;
    float alpha=1.-exp(-stepSize*body*(2.19+.571*stall));
    sum+=fore*stepSize*light*mix(3.69,4.11,blast);
    fore*=1.-alpha;
    if(fore<.007)break;
 }
 vec3 outcol=sum+fore*endColor;
 outcol+=hot0*(.126+.074*quench)*behind*ga(1.41*b/(rc+.049))*fore;
 outcol+=vec3(.591,.974,1.61)*flash*(.053+2.71*exp(-11.1*b))*behind;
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
