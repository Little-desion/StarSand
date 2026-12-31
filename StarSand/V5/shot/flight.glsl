// Centroids are actual millimetre samples of the topmost layer.
// The same instance is drawn at the stellar end of the move and after the last bounce.
float frand(float a) {vec3 x=fract(vec3(a)*vec3(.1031,.1027,.0973)); x+=dot(x,x.yzx+31.32);return fract(x.x*x.z+x.y*x.z);}
vec2 sourceXY(float tm){
 float q=smoothstep(3.14,6.,tm);
 return vec2(-.103,.007)+vec2(.256,.021)*q;
}
vec3 travel(float tm,vec4 hub,vec4 s,out float warmth,out float flight,out float spin){
 float n=frand(s.x*41.+s.z*1.34),k=frand(s.z*73.+s.w*15.);
 float r=frand(145.*s.y+19.);
 float j=frand(s.z*107.+17.);
 float b=frand(17.01+201.*s.w+s.x);
 float impact=6.796+.017*(hub.x+2.)+.006*(hub.z+74.)+.094*sin(hub.z*.31+.25*hub.x)+.82*(n-.43)+.88*pow(k,5.);
 float u=tm-impact;
 float duration=.307+.285*s.y;
 float time1=duration;
 float time2=duration*1.513;
 float time3=duration*1.78;
 float first=max(0.,min(u,time1));
 float second=max(0.,min(u-time1,time2-time1));
 float roll=min(max(0.,u-time2),time3-time2);
 float past=min(0.,u);
 float advance=past+.55*(first-time1)+.26*(second-(time2-time1))+.088*(roll-(time3-time2));
 float jump=11.82*(first*(time1-first)+second*(time2-time1-second)+roll*(time3-time2-roll));
 float height=jump+min(2.2,-past)*((6.22+5.31*r)-1.14*max(-1.5,-past));
 vec2 vel=vec2(5.98+7.5*b,-1.41-5.94*j);
 vec3 loc=hub.xyz+vec3(vel.x*advance,height-.026*vel.y*advance,vel.y*advance);
 loc.xz+=vec2(.72*cos(7.1*s.z),.71*sin(s.y*18.))*min(.93,-advance);
 spin=advance*(6.8+12.*n)*sign(.5-s.w);
 flight=max(0.,height);
 // A narrow plume exiting towards the observer fans out into downwind saltation.
 float gate=5.97+.51*(k-.62)+.14*(n-.5);
 float heat=1.-smoothstep(4.517+.75*r,gate+.53*b+.07,tm);
 warmth=(heat*heat*(.164+2.14*j*j)+.26*heat)*(.148+1.592*s.z*s.z);
 if(tm<gate){
    vec3 v=view*(loc-eye);
    float time=gate-tm;
    float sr=smoothstep(.0,1.727,time);
    float q=frand(3.49+s.w*217.);
    // In the long shot the same trajectories converge to a small knot within the stellar blast.
    // Remove perspective compression progressively as the camera catches up.
    float drag=smoothstep(.0,.91,time);
    float extra=time*time*(6.+21.73*n*n)+5.7*time*time*time;
    extra*=.83+1.57*q;
    vec2 center=sourceXY(tm);
    float phi=6.2831853*(.57*j+.211*b+.216*s.x)-.41+.18*sin(7.*j);
    vec2 flow=vec2(cos(phi),sin(phi));
    vec2 remove=vec2(8.4,-2.2)+vec2(5.8*(j-.5),8.3*(b-.5));
    v.xy+=remove*sr+flow*(6.7+20.1*s.y)*sr;
    v.xy+=vec2(1.,-.31)*sin(sr*3.14159)*1.43;
    v.y-=.228*v.x*sr;
    v.xy+=center*extra/fl;
    v.z+=extra;
    loc=eye+transpose(view)*v;
    flight=max(flight,1.);
 }
 return loc;
}
