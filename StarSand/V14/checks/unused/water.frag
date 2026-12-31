float ripple(vec2 p,float t0){
    vec3 r=vec3(p*vec2(2.75,5.2)-vec2(.21,.62)*t0,.42*t0);
    vec3 u=V(1.26*r);
    return .58*fb(r+.84*u)+.41*fb(2.17*r+.53*V(r*1.65));
}
vec3 foam(vec2 x,float time){
    vec2 grid=floor(x),a=fract(x);
    float d=3.;vec2 dir=vec2(.0);
    for(int y=-1;y<=1;y++)for(int i=-1;i<=1;i++){
       vec2 u=vec2(i,y);
       vec2 m=grid+u;
       float n=h(m);
       vec2 c=u+vec2(.13,.13)+vec2(.74,.74)*vec2(n,h(m+32.))+.07*sin(time+vec2(n,n+1.)*7.);
       vec2 delta=c-a;
       float rad=.081+.36*h(m+13.1);
       float z=length(delta)/rad;
       if(z<d){d=z;dir=delta/rad;}
    }
    return vec3(d,dir);
}
void main(){
   vec2 p=fixuv(uv);
   float time=t-48.;
   float k=ease(47.98,49.921);
   float rise=ease(49.35,51.49);
   vec2 u=vec2(p.x*(.76-.12*k),p.y+time*.051);
   float f=ripple(u,time);
   vec2 slope=vec2(ripple(u+vec2(.0032,0.),time)-f,ripple(u+vec2(.0,.0032),time)-f);
   slope=clamp(slope*27.,vec2(-.83),vec2(.83));
   vec2 step0=vec2(.061,-.026)+slope*.097;
   float surf=.714-1.512*k+.25*(f-.43)-.112*p.x+.036*sin(12.*u.x+7.*f);
   float d=p.y-surf;
   float water=S(-.021,.025,d);
   float lip=ga(32.*d);
   vec2 offset=water*(.043*slope+.035*step0)+lip*step0;
   vec2 clipEdge=4.*uv*(1.-uv);
   vec2 sampleP=uv+offset*clipEdge;
   float froth=ga(d*10.8);
   float spark=pow(sat(.36+.47*slope.x+1.56*slope.y),8.);
   vec3 c=textureLod(src,sampleP,.0).rgb;
   vec3 glint=mix(vec3(.159,.31,.416),vec3(2.239,1.236,.61),S(.0,.93,p.y+1.3*slope.y+.47*slope.x+.16));
   vec3 tint=vec3(.016,.152,.194)*(.34+.99*f+.22*slope.y);
   vec3 wet=c*vec3(.37,.67,.696)+tint+glint*(.77*spark+.68*lip+.069*froth);
   wet+=c*(.55*ga((f-.528)*39.)+.219*ga((f-.414)*19.));
   vec3 foam0=foam((vec2(p.x+.116*time,d)+.03*slope)*38.,time);
   vec3 foam1=foam((p+.028*slope+vec2(.124,-.096)*time)*126.,time);
   float bubbles=ga((foam0.x-.913)*8.)+.29*ga((foam1.x-.963)*4.9)+.29*(1.-S(.52,.873,foam1.x));
   float whites=(.71+f+.38*slope.y)*bubbles*froth;
   c=mix(c,wet,water);
   c+=vec3(.838,.942,1.)*whites+.26*glint*lip;
   if(t>49.44){
       // A curved retreating meniscus: the upper edge of the bed exposes
       // the catchlight first, then the running sand and its contact point.
       float pull=ease(49.52,51.49);
       float x=p.x-.08;
       float edge=p.y-.808+1.573*pull-.135*x+.063*sin(3.77*x+pull*6.)+.21*(f-.49);
       float on=S(-.088,.078,edge);
       float depth=ga(edge*4.38);
       float rim=ga(edge*49.);
       float ridge=.167-.371*(t-50.762);
       float spec=exp(-abs(p.x-ridge+.078*slope.x)*15.);
       float skew=(1.-pull)*4.*pull;
       vec2 def=(1.-on)*.027*slope+vec2(.037*slope.x,-.132+.064*slope.y)*depth;
       vec3 hour=textureLod(tex,uv+def*clipEdge*(1.-ease(50.82,51.44)),depth*3.44*(1.-ease(50.82,51.49))).rgb;
       vec3 sun=vec3(1.761,1.179,.524);
       vec3 light=vec3(.091,.107,.127)+sun*(.217+.57*spec);
       c=mix(c,c*vec3(1.46,.93,.61)+light*(.55+.93*spark),ease(49.55,50.41)*.79);
       c+=sun*spec*(.163+.31*spark)*skew;
       float caust=pow(max(.04,.84+.26*slope.x+.51*slope.y),4.);
       c=mix(c,hour,on);
       c+=sun*(.22*depth*(.44+spark+spec)+rim*.222*caust)*skew;
       c=mix(c,hour,ease(51.29,51.62));
   }
   frag=vec4(c,1.);
}


