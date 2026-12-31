//BANK
uniform sampler2D foamMap;
vec3 waves(vec2 p) {
 // height and two partial derivatives, including cross-chop
 float b=t-5.1;
 vec3 outp=vec3(.0);
 vec2 a=vec2(.038,.999);
 float k=.052,amp=1.23;
 for(int i=0;i<9;i++){
    float u=float(i);
    float w=sin(8.32*u)*4.+dot(a,p)*k+b*sqrt(137.*k);
    float h=sin(w),v=cos(w);
    outp+=vec3((h+.088*h*h)*amp,a*(v+.176*h*v)*amp*k);
    a=R(-.71+1.6*sin(u*9.8+.64))*a;
    k*=1.842;
    amp*=.369;
 }
 return outp;
}
float tide(){
 // Retreat in world space. Edge passes the scallop and leaves the near sand.
 float a=t-9.82;
 float first=-7.+51.*a-81.*pow(max(0.,-a),2.);
 return mix(first,44.+4.7*sin(2.8*(t-11.16)),ease(10.46,11.12));
}
float edge(vec2 p){
 float u=p.x*.084;
 float m=5.7*sin(.57*u+.46*t)+3.23*sin(1.43*u+t*.76);
 float v=fb2(vec2(.058*p.x+.36*t,.038*p.y-.43*t));
 float shell=6.5*ga((p.x+12.)*.052)*ga((p.y-4.)*.056);
 return p.y-tide()+.19*p.x+m+14.*(v-.481)+2.3*(fb2(.36*p)-.51)+shell;
}
vec4 foam(vec2 p,float cov,float dx,vec3 I,vec3 L) {
 vec2 q=vec2(.011*p.x+.022*t,.011*(p.y-.926*tide()))+.00028*vec2(sin(3.*p.y+t),cos(4.*p.x));
 vec4 v=textureLod(foamMap,q,dx);
 vec4 w=textureLod(foamMap,q*3.06-.017,dx+1.62);
 vec4 cell=mix(w,v,S(.015,.34,v.r));
 float a=cell.x;
 vec2 z=(cell.gb-.5)*2.;
 float rho=dot(z,z);
 vec3 n=normalize(vec3(z.x,sqrt(max(.016,1.-rho)),z.y));
 float glitter=sat(dot(reflect(I,n),L));
 float edge=ga((rho-.792)*5.39);
 vec3 color=mix(vec3(.095,.161,.224),vec3(1.19,.969,.811),cov)*(.56+.46*cell.a+.39*max(.0,dot(n,L)));
 color+=vec3(1.38,.77,.36)*(.52*edge+.88*pow(glitter,27.)+7.2*pow(glitter,192.));
 color+=vec3(.156,.192,.21)*S(.2,.6,-n.z);
 float alpha=sat(.38*cov+.83*a*(.38+edge*.62+pow(glitter,17.)));
 return vec4(color,alpha);
}
void main(){
 vec2 q=fixuv(uv);
 vec3 rd=cameraRay(uv);
 vec4 sand=textureLod(src,uv,0.);
 // Gaps between grains have dark damp sediment underneath, at bed depth.
 float zbed=(eye.y+.026*eye.z+.42)/max(.001,-rd.y-.026*rd.z);
 vec3 sub=eye+zbed*rd;
 if(sand.a>=4000. && abs(sub.x)<94. && sub.z> -108. && sub.z<59. && t>7.87){
    sand=vec4(vec3(.040,.028,.016)*(.45+fb2(sub.xz*5.)),zbed*dot(rd,transpose(view)*vec3(0.,0.,1.)));
 }
 float rec=tide();
 float arrive=ease(5.13,6.23);
 float coast=ease(5.54,7.58);
 float level=clamp(-.026*rec+.138, -1.86, 13.5);
 float a=max(.003,-rd.y);
 float dz=max(.01,(eye.y-level)/a);
 vec2 x=eye.xz+rd.xz*dz;
 vec3 w=waves(x);
 float calm=1.-S(6.51,9.87,t)*.46;
 dz=max(1.,(eye.y-level-w.x*calm)/a);
 x=eye.xz+rd.xz*dz;
 w=waves(x);
 float dist=edge(x);
 float turbulent=(.51+.47*S(35.,186.,dist))*(1.-.88*ease(9.15,12.1));
 float fresheye=dz*dot(rd,transpose(view)*vec3(0.,0.,1.));
 float film=.137+max(0.,dist)*.029;
 // A world-space swash line. The top of a shell breaks the water separately.
 vec3 land=eye+rd*sand.a/dot(rd,transpose(view)*vec3(0.,0.,1.));
 float d2=edge(land.xz);
 if(sand.a>4000.)d2=dist;
 float visible=(1.-S(-2.3,1.3,d2))*(1.-S(12000.,14000.,sand.a));
 float above=S(-.024,.178,land.y-level-w.x*turbulent*.38)*S(7.9,8.5,t)*(1.-S(3000.,5000.,sand.a));
 float exposed=max(visible,above);
 float slip=1.-S(1.1,3.1,abs(d2));
 if(d2< -14. && t>9.08 && sand.a<2000.){frag=sand;return;}
 vec2 chop=vec2(fb2(.28*x+vec2(.136*t,.79*t)),fb2(.269*x-vec2(.33*t,.73*t)+10.))-.493;
 vec2 shape=x-vec2(92.,-114.);
 float r=length(shape);
 float dt=max(.0,t-5.35);
 float phase=r-174.*dt;
 float amp=.228*S(.0,.073,dt)*exp(-dt*.39)*ga((phase+41.)/56.)*S(0.,10.,r);
 vec2 normal= -w.yz*turbulent*(.73+.23*ease(5.82,7.22))+vec2(.049,.112)*turbulent*chop;
 normal+=shape/(r+.001)*amp*(.79*cos(phase*.185)+.34*cos((phase+26.)*.349));
 vec3 n=normalize(vec3(normal.x,1.,normal.y));
 vec3 refl=reflect(rd,n);
 vec3 L=normalize(sun);
 float lens=length(refl-L);
 vec3 atmosphere=horizon(rd);
 vec3 env=skylight(refl);
 float fres=.029+.92*pow(1.-sat(-dot(rd,n)),4.12);
 float depthband=S(200.,2350.,dz);
 vec3 deep=mix(vec3(.015,.061,.077),vec3(.008,.031,.046),depthband);
 vec3 water=mix(deep,min(env,vec3(12.,7.,4.)),fres*.78);
 water+=vec3(1.36,.693,.301)*(.043+2.57*fres)*exp(-lens*15.);
 water+=vec3(2.3,1.54,.72)*9.*ga(lens*58.);
 water+=vec3(.193,.092,.041)*ga((rd.x-.156)*4.)*(1.-S(.021,.098,a));
 vec2 under=uv+vec2(n.x,n.z)*.049*(1.-exposed);
 vec3 bottom=textureLod(src,under,.68).rgb;
 float thickness=1.-S(.0,28.,max(0.,d2));
 float shininess=.46+.41*sat(1.3*fres);
 if(sand.a<1900.)water=mix(water,bottom*vec3(.48,.576,.61)+water*shininess,thickness*.92);
 // Traveling, connected ribbons of foam and isolated bubbles in their wake.
 vec2 river=x-vec2(-2.*t,rec*.822);
 float winds=fb2(.093*river+vec2(.36*t,.096*t));
 float high=fb2(.31*river+winds*1.66);
 float white=.58*winds+.42*high;
 float lace=ga((dist-2.)*.105)+.21*ga((dist-26.)*.036);
 float froth=S(.41,.87,white+.64*lace-.17);
 froth+=.37*S(.58,.76,white)*ga((dist-61.)*.019);
 froth*=S(-1.3,1.62,dist)*ease(6.31,7.41)*(1.-S(175.,275.,dist));
 if(froth>.003){
    float lod=clamp(log2(dz*17./(fl*res.y)),.0,5.);
    vec4 spot=foam(x,froth,lod,rd,L);
    water=mix(water,spot.rgb,sat(spot.a*froth*(.57+.73*high+.38*winds)));
 }
 vec3 ocean=mix(water,atmosphere,S(-.009,.002,rd.y+.005*sin(rd.x*61.+t)));
 float front=1.-S(.02,.69,max(.0,land.y-level));
 float damp=(1.-S(.24,1.67,land.y-level))*(1.-S(8.,14.,-d2));
 vec3 ground=sand.rgb * (.68+.32*S(1.,13.,-d2)) ;
 ground+=vec3(.071,.136,.179)*ga((d2+4.)/6.)*S(.3,.72,white);
 ground+=vec3(1.38,.812,.39)*ga((rd.x-.16)*6.)*ga((d2+6.)/8.)*(.11+.59*pow(max(0.,white),3.21));
 ground+=vec3(.47,.29,.127)*ga((d2+2.8)*.27)*(.21+1.5*pow(sat(dot(reflect(rd,n),L)),78.))*front;
 ground=mix(sand.rgb,ground,damp);
 if(t>8.1 && sand.a<1900. && d2> -9. && d2<.23 && above<.95) {
    vec4 trail=foam(land.xz,.74,clamp(log2(sand.a*17./(fl*res.y)),0.,4.),rd,L);
    ground=mix(ground,trail.rgb,trail.a*.86*S(-8.,-.91,d2)*S(.25,.51,fb2(land.xz*.34)));
 }
 vec3 coastLight=mix(ocean,ground,exposed);
 float distance0=mix(min(fresheye,16000.),sand.a,exposed);
 distance0=mix(distance0,9000.,S(-.013,.003,rd.y));
 // The field of stars is seen in a moving reflection before the eye clears the surface.
 vec2 wobble=(vec2(n.x,n.z)+.023*chop)*vec2(.72,1.67);
 float front0=S(5.12,5.89,t+.57*q.y+.24*q.x);
 vec2 coord=uv+wobble*arrive*front0;
 vec3 nova=textureLod(aux,clamp(coord,vec2(.001),vec2(.999)),arrive*1.39).rgb;
 float shade=(.81+.5*fres+.39*sin(27.*n.z));
 nova*=mix(1.,shade,front0*arrive);
 float mix0=S(5.56,7.39,t+.23*q.y-.11*q.x+.17*chop.x);
 vec3 c=mix(nova,coastLight,mix0);
 float sunlight=length(rd-L);
 c+=vec3(1.33,.632,.19)*.164*exp(-5.8*sunlight)*coast;
 frag=vec4(c,mix(focus,max(1.,distance0),mix0));
}
