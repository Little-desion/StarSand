// Early molten planet. Intersect a unit sphere with a pinhole camera ray.
uniform vec2 core;
uniform vec3 body;
uniform float spin;
vec3 turnPlanet(vec3 p,float wind){
 p.xy=R(-.22)*p.xy;
 p.yz=R(.132+.077*(t-25.))*p.yz;
 p.xz=R(spin+wind)*p.xz;
 return p;
}
float crust(vec3 p){
 vec3 q=turn*p;
 float sum=.48*N(q);
 q=turn*q*2.13;sum+=.253*N(q);
 q=turn*q*2.03;sum+=.126*N(q);
 q=turn*q*2.18;sum+=.07*N(q);
 q=turn*q*2.31;sum+=.038*N(q);
 q=turn*q*2.09;sum+=.018*N(q);
 return sum;
}
vec3 basalt(vec3 n,vec3 light,float facing,float rim,float radius){
 vec3 loc=turnPlanet(n,0.)+vec3(1.99,4.76,7.11);
 float key=dot(n,light);
 float age=t-24.;
 vec3 u=loc*3.9;
 float basin=crust(u+V(2.*u)*.21);
 vec3 shelf=loc*7.4+.52*V(u*1.07)+.21*V(u*4.8);
 vec3 river=shelf+.66*V(shelf*1.72)+.164*V(6.19*shelf)+.062*V(18.1*shelf);
 float v=crust(river);
 float turnTime=.055*age;
 float detail=crust(river*4.4+.49*v);
 float cinder=crust(river*13.21+.24*detail);
 float sparks=crust(river*52.6+.32*cinder);
 float plate=v+.047*(cinder-.51)+.021*(sparks-.5);
 float rivulet=abs(plate-.497);
 float fissure=abs(detail+.061*v-.529);
 float glaze=abs(cinder-.494);
 float spread=1.-S(.246,.724,basin);
 float island=N(15.*loc);
 float cone=S(.284,.724,island+.051*cinder);
 float s=1.+.23*max(.0,1./radius-3.);
 float ridge=exp(-rivulet*128./s)/s;
 float shelf2=exp(-fissure*197./s)/s;
 float streak=ga(rivulet*37.);
 float flow=crust(river*1.89+V(river*6.2+.7*turnTime)*.42+turnTime);
 float bed=S(.564,.723,.97*basin-.44*(v-.56)+.17*detail+.06*sparks-.146);
 float glow=.894*bed*(.24+2.13*sq(flow)+.81*streak);
 glow+=ridge*(.26+2.44*cone)*(.15+1.38*sq(spread+.13));
 glow+=streak*(.072+.47*cone)*(.17+spread*.96);
 glow+=shelf2*(.032+.84*S(.37,.74,flow))*S(.41,.69,v+.23*basin);
 glow+=exp(-glaze*143.)*(.12+.56*bed)*S(.51,.7,detail);
 glow*=.18+.96*sparks+.87*cinder;
 glow+=.038*pow(sat((detail-.31)*2.26),2.41)*(.24+1.51*cone);
 float fracture=S(.29,.72,flow+.053*island+.37*(basin-.54));
 glow*=.124+.98*fracture;
 vec3 molten=mix(vec3(.968,.035,.001),vec3(1.25,.244,.011),S(.08,.94,glow));
 molten=mix(molten,vec3(1.48,.79,.212),S(.86,2.89,glow));
 vec3 blaze=molten*glow;
 vec3 rough=normalize(n+1.19*V(shelf*8.6)+.92*V(shelf*29.)+.27*V(shelf*76.));
 float diffuse=pow(max(.0,dot(rough,light)),1.28)*S(-.13,.41,key);
 float spec=pow(max(.0,dot(rough,normalize(vec3(.0,.0,1.)+light))),31.)*S(-.09,.44,key);
 float temp=sq(v+.22)*(.39+detail+.67*cinder);
 vec3 rock=(vec3(.021,.029,.048)*(.62+.62*n.y)+vec3(.66,.424,.21)*diffuse+vec3(.421,.251,.133)*spec)*temp;
 vec3 extra=turnPlanet(n,-.028*age);
 vec3 smoke=extra*5.13+V(extra*4.12+age*.029)*.8;
 float haze=crust(smoke+.32*V(smoke*3.7));
 float m=crust(smoke*3.6+.58*haze);
 float plume=S(.45,.738,haze+.067*m)*(.59+.41*m);
 vec3 ash=mix(vec3(.021,.017,.031),vec3(.792,.335,.086),S(-.041,.91,key))*m;
 ash+=vec3(.091,.024,.016)*(.41+streak+bed);
 vec3 c=mix(rock+blaze,ash,.69*plume);
 float tint=S(-.44,.86,key);
 c*=.74+.39*S(.07,.94,facing);
 c+=vec3(1.18,.263,.024)*(.091*bed+.039*streak+.0026);
 c+=mix(vec3(.038,.101,.263),vec3(1.34,.589,.246),tint)*pow(rim,3.3)*(.47+.93*plume);
 return c;
}
void main(){
 vec2 p=fixuv(uv);
 vec2 q=(p-body.xy)/body.z;
 float r=length(q);
 float border=(r-1.)*body.z;
 vec3 c=textureLod(src,uv,0.).rgb;
 vec2 sun=core-body.xy;
 vec3 light=normalize(vec3(sun.x-.22,sun.y+.15,-.73-.72*body.z));
 vec2 d=normalize(q+.00001);
 float angle=dot(d,normalize(sun));
 float side=S(-.51,.97,angle);
 float edge=pow(max(.0,angle),7.);
 float scale=min(.92,body.z);
 float spot=fb(vec3(d*26.,2.18+.26*t));
 float glare=exp(-abs(border)*13.3/max(.14,sqrt(scale)));
 vec3 atmo=mix(vec3(.066,.167,.416),vec3(1.82,.691,.196),side);
 vec3 hotrim=vec3(1.41,.86,.273)*(.54+2.*spot)*edge;
 float g=S(.018,.082,body.z);
 float w=max(.00081,1.61/res.y);
 if(r<1.){
    float edgef=sqrt(max(.0,1.-r*r));
    float inv=body.z/1.32;
    float dist=sqrt(1.+1./sq(inv));
    float z=(dist-edgef)/(1.+dot(q,q)*sq(inv));
    vec3 n=normalize(vec3(q*z*inv,dist-z));
    vec3 solid=basalt(n,light,edgef,1.-edgef,body.z);
    c=mix(c,solid,g*(1.-S(-w,0.,border)));
 }
 float line=exp(-abs(border)*270./(.28+scale));
 float mist=exp(-abs(border)*79./(.39+scale));
 c+=g*(atmo*(line*.97+mist*.153+glare*.061)+hotrim*(.171*glare+.44*mist+1.82*line));
 c+=vec3(1.1,.292,.053)*exp(-abs(border)*21.)*.035*g;
 float spark=pow(max(0.,angle),132.);
 c+=g*vec3(2.,1.469,.76)*spark*exp(-abs(border)*131.)*.91;
 if(t>24.67 && t<29.86){
    // Parallel entrants skim the limb and disappear down into the atmosphere.
    vec2 sweep=normalize(vec2(.891,-.451));
    vec2 q0=vec2(-.043,.10);
    for(int i=0;i<18;i++){
        float id=float(i);
        vec3 freq=vec3(hash(id+.916),hash(id*3.72+.15),hash(id+1.83));
        float f0=i==0?1.:.24+.37*freq.z;
        float hit=28.53+(i==0?.0:(freq.x-.65)*3.49);
        float age=hit-t;
        if(age<-.33||age>2.15)continue;
        vec2 spot=q0+vec2(.161,-.023)*(t-28.)+(i==0?vec2(0.):(freq.yz-.5)*vec2(.624,.497));
        float w=age*(.406+.247*freq.y+.164*age);
        vec2 u=spot-sweep*w;
        u.y-=.09*w*w;
        vec2 tangent=normalize(sweep+vec2(.0,.193*w));
        vec2 d=p-u;
        float along=dot(d,tangent);
        float perp=abs(dot(d,vec2(tangent.y,-tangent.x)));
        float ashes=S(-.138,.08,age)*(1.-S(.62,1.6,age))*S(.17,.26,body.z);
        float rad=(.0011+.0019*f0+.001*ga(along*8.))*(.79+.61*f0);
        float head=exp(-length(d)/(rad*2.91));
        float wake=exp(min(.0,along)*(9.+5.*freq.x))*(1.-S(-.001,.003,along));
        float path=ga(perp/(.53*rad+.01*abs(along)));
        c+=ashes*f0*vec3(2.32,1.23,.453)*(head*(.8+1.92*f0)+1.56*wake*path+.16*exp(-perp/(.019+abs(along)*.04))*wake);
    }
 }
 frag=vec4(c,1.);
}

