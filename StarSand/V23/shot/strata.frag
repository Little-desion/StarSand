uniform vec3 rayEye;
uniform int section;
uniform vec2 subpixel;
// Intersections with distinct inclined lamellae seen through smoky quartz.
const vec3 ginger=vec3(1.64,.727,.213);
const vec3 ice=vec3(.375,.673,.916);
vec2 fracture(vec2 x,float n){
    vec2 q=floor(x);
    vec2 r=fract(x);
    vec2 ab=vec2(4.);
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
        vec2 v=vec2(i,j);
        vec2 stay=textureLod(field,(q+v+.5+floor(n)*71.)/1024.,0.).xy;
        vec2 p=v+.966*stay-r;
        float u=dot(p,p);
        ab=vec2(min(ab.x,u),min(ab.y,max(ab.x,u)));
    }
    return vec2(sqrt(ab.y)-sqrt(ab.x),sqrt(ab.x));
}
vec4 foil(vec3 eye,vec3 dir,float i,vec3 last){
    vec2 tip=vec2(.282+.223*sin(i*5.1),.963*cos(i*2.5));
    vec3 n=vec3(tip*.68,1.);
    if(i<.1)n=vec3(-.081,-.16,1.);
    vec3 org=vec3(.23+.104*i,.075+.039*i,-.627+.309*i);
    if(i<.1)org=vec3(0.,0.,-.705);
    float d=dot(org-eye,n)/dot(dir,n);
    if(d<.011)return vec4(last,0.);
    vec3 hit=eye+dir*d;
    vec3 p=hit-org;
    vec2 u=R(-.363+.123*sin(i*1.45)-.035*i)*p.xy;
    u.y+=.131*p.z+.13*sin(2.9*u.x+.87*i);
    u.x+=.16*p.z;
    vec3 coord=vec3(u.x,u.y*1.62,hit.z*.22+i*14.6);
    vec3 wave=V(coord*5.8);
    vec3 s=coord+.0187*wave+.042*V(coord*2.3)+.0028*V(coord*61.);
    float side=sin(i*1.49+.71)>.0?-1.:1.;
    float zone=side*(u.y-.049*u.x)+.025*wave.y+.027*wave.x;
    float amp=.72+.31*sin(i*5.21);
    float wide=fb(s*vec3(4.,14.,5.));
    float tail=fb(s*vec3(6.,75.,9.)+.81*V(s*11.));
    float broken=fb(s*41.+.61*V(s*9.));
    float rock=fb(s*139.+.72*V(s*25.));
    float speck=N(s*513.);
    vec2 cells=fracture(s.xy*vec2(5.51,7.15)+i*3.691,i);
    vec2 mica=fracture(s.xy*vec2(8.8,23.35)+i*5.132,i+5.);
    float crease=abs(tail-.513);
    float line=ga(crease*42.);
    float rift=ga(cells.x*39.)+.26*ga(cells.x*9.);
    float fractures=ga(mica.x*28.);
    float border=zone-.024-.07*(wide-.5)-.016*(tail-.5)-.027*(cells.y-.44);
    if(i<.01){
        vec3 rest=vec3(.076,.018,-1.384);
        vec3 a=mix(rest,hit,.82+.11*length(hit.xy));
        a.z=-.821+a.x*.081+.16*a.y+.127*dot(a.xy,a.xy);
        vec3 q=a+vec3(19.,1.,0.);
        vec3 aa=V(q*6.);vec3 bb=V(q*18.);
        float g=a.y-.365*a.x+.052*aa.x+.024*bb.x+.055*aa.y+.045*bb.y;
        g+=.029*sin(8.2*a.x+1.41)-.045*a.x*a.x+.013;
        border=-g-.016*(rock-.5);
    }
    float cliff=S(-.035,.029,border);
    float spec=.58*ga(108.*border)+.31*ga((border-.021)*109.)+.71*ga(373.*border);
    float brow=ga(border*13.);
    float mineral=sat(.17+wide*.79+.42*(broken-.5)+.4*(rock-.5));
    float glint=pow(sat(.04+rock+.46*speck),8.);
    float midb=sat((tail-.41)*3.19);
    float black=S(.517,.716,wide+.12*wave.y);
    float haze=.59+.71*d;
    vec3 body=mix(vec3(.002,.006,.018),vec3(.025,.091,.198),wide*wide);
    vec3 seam=mix(ice,ginger,S(.39,.612,wide+.14*wave.x+.113*midb));
    float sunny=sat(.41+.51*dir.x+.39*dir.y+.29*sin(7.*u.x+2.3*i)+.24*mineral);
    body*=.41+.94*tail+.88*broken+.59*speck;
    body+=seam*(.01+.31*pow(mineral,3.8))*(.31+1.47*broken*broken)*(.5+rock);
    body*=.644+.893*midb;
    body+=vec3(.084,.075,.067)*line*(.1+.68*midb);
    body+=seam*(rift*(.11+.52*midb)+fractures*.084)*(.31+1.44*glint);
    body+=ginger*brow*(.09+.86*glint)*(.23+.81*mineral);
    body+=mix(vec3(.91,1.12,1.16),ginger,.74)*spec*(.151+1.67*mineral)*(.24+tail);
    body+=(.12*ice+1.18*ginger*midb)*glint*(.16+fractures)*sunny;
    body*=.19+sunny*.91;
    body*=1.-.64*black*black;
    float alpha=sat((.11+cliff*.72+.15*mineral)*(.96-.28*black)+spec*.28);
    float resolve=S(.08,.39,d)*(1.-S(.65,2.74,d));
    float fall=S(.026,.206,d)*(1.-S(1.69,3.38,d));
    // The far fractures contain scattered dust. Their boundaries lose coherence.
    float gaps=S(.23,.622,wide*.89+.15*tail+.13*broken-.09);
    float emptying=S(1.1,5.17,i);
    alpha*=mix(1.,.16+.88*gaps,emptying);
    alpha*=fall*(1.-ease(15.76+.15*i,17.14+.193*i));
    body=mix(mix(ice,ginger,wide)*(.13+.25*brow)*(.16+mineral*mineral),body,resolve);
    float reflection=pow(sat(1.217*mineral+.15*wide),6.);
    vec3 ab=mix(vec3(.084,.24,.468),ginger,S(.08,.87,wide-.26*tail));
    body+=ab*reflection*(.021+.25*rift+.29*fractures)*(.31+1.33*glint)*resolve;
    alpha*=1.-.81*S(14.58,16.44,t)*S(.16,1.,d);
    float thin=S(13.67,14.97,t)*(1.-S(16.41,17.88,t));
    body*=mix(vec3(1.),mix(vec3(.54,.78,1.21),vec3(1.27,.93,.63),S(.21,.84,midb*.38+.79*wide+.25*dir.x-.27*dir.y)),thin);
    return vec4(mix(last,body,alpha),alpha);
}
void main(){
    vec2 f=fixuv(uv)-subpixel;
    vec3 dir=vec3(f/1.455,1.);
    vec3 scene=textureLod(src,uv,0.).rgb;
    vec3 a=rayEye;
    vec3 c=scene;
    float air=1.-ease(15.63,18.12);
    vec3 sky=mix(vec3(.012,.023,.036),vec3(.183,.092,.039),sat(.36+f.x*.71+f.y*.71));
    float stripe=ga((f.y-.31*f.x)*3.3);
    if(section==5)c+=air*sky*(.33+.44*stripe);
    {int i=section;
        vec4 layer=foil(a,dir,float(i),c);
        c=layer.rgb;
    }
    frag=vec4(c,1.);
}





