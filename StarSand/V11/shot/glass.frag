//PLATE
//CARRY
uniform float sole,tilt,rotation;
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
vec3 beachWater(vec2 p,out float film,out vec2 refr){
    float ti=t-48.15;
    vec2 q=p-hero.xy;
    float level=ease(47.82,49.76);
    vec2 v=p+vec2(.045*ti,.067*ti);
    float f=ripple(v,ti);
    float d1=ripple(v+vec2(.0024,0),ti);
    float d2=ripple(v+vec2(0,.0024),ti);
    vec2 n=clamp(vec2(d1-f,d2-f)*22.,-.65,.65);
    float b=.62-.94*level+.53*ease(49.67,51.1)-.14*p.x+.24*(f-.43);
    float dist=p.y-b;
    float water=S(-.02,.027,dist);
    float caustic=ga(54.*(f-.429))+.35*ga(23.*(f-.59));
    float skin=ease(48.06,49.85)*(1.-ease(49.85,51.6));
    float line=ga(74.*dist);
    vec2 bell=q*vec2(.86,1.12);
    float pocket=length(bell)-hero.z-.032+.121*(f-.5)+.036*ease(49.37,50.5);
    float drop=ga(pocket*81.)*skin*S(-.014,.066,q.x-.98*q.y);
    vec2 bend=vec2(.063,-.035)*ga(32.*dist)+n*.043;
    vec2 defl=level*(bend*water+drop*n*.17+.052*line*n);
    vec3 coast=textureLod(tex,uv+defl,0.).rgb;
    vec3 tint=mix(vec3(.046,.128,.142),vec3(.123,.361,.42),sat(.51+1.5*n.y+.45*p.y));
    vec3 mirror=mix(vec3(.13,.15,.192),vec3(2.22,1.18,.534),S(.21,.88,.25*p.y-.16*p.x+1.6*n.y));
    float gloss=pow(sat(.52*n.x+n.y*1.45+.39),7.4);
    float spray=ga(13.*dist);
    vec3 wet=coast*vec3(.49,.71,.79)+tint*(.21+.63*f)+.22*caustic*coast;
    wet+=mirror*(.84*gloss+.34*line+.08*spray);
    vec3 froth=vec3(.0);
    if(spray>.021){
       vec2 flow=vec2(p.x+.21*ti,dist*.95+f*.13+ti*.033)+.026*n;
       vec3 cell=foam(flow*29.,ti),suds=foam(flow*123.,ti);
       float ring=ga((cell.x-.97)*6.);
       float skim=ga((suds.x-.91)*3.);
       float bubbles=ring*.86+.19*skim+.17*(1.-S(.61,.94,suds.x));
       froth=vec3(.85,.94,.959)*bubbles*spray*(.42+.64*f+.56*line);
       froth+=ring*spray*vec3(1.61,1.49,1.23)*pow(sat(.65*cell.y+.72*cell.z),4.);
    }
    vec3 c=mix(coast,wet,level*water);
    c+=level*(froth+.36*line*vec3(1.1,.94,.67));
    c+=vec3(1.21,.93,.67)*drop*(.09+.56*gloss+.14*ga(pocket*179.));
    c*=1.-.38*skin*S(-.1,.24,p.y)*(1.-S(-.33,.38,p.x));
    float sweep=ease(49.84,51.69);
    float edge=(sweep-.45)*2.19+p.y*.86+.17*p.x+.45*(f-.46);
    film=mix(S(-.107,.124,edge),1.,ease(51.41,51.68))*ease(49.9,50.38);
    refr=n*ga(6.*edge)*.062;
    c+=vec3(1.13,.79,.51)*ga(edge*36.)*(.31+gloss)*ease(49.92,50.59);
    return c;
}
vec3 pane(vec2 p,vec3 bg,float blur,vec2 refr){
    if(t>59.84)return bg;
    vec2 a=p-hero.xy;
    float fall=ease(57.92,59.62);
    float x=a.x;
    float y=a.y+tilt*x-sole-.38*fall+.22*fall*fall;
    float end=1.22-2.64*ease(56.86,59.75);
    float lip=x-end;
    float surface=y+.022*x*x;
    float w=.163-.066*x+.045*sin((t-51.)*.61);
    float front=surface+w;
    float thick=front+.062-.017*x;
    float outer=max(lip*.93,surface-.029);
    float cut=(1.-S(-.003,.004,outer));
    float under=(1.-S(-.005,.005,front));
    float wall=(1.-S(-.004,.004,thick));
    float atLip=ga(lip*59.);
    float upper=ga((surface-.026)*472.)+.28*ga((surface-.015)*327.);
    float lower=ga(front*219.)+.24*ga(front*52.);
    float endPoint=ga(thick*246.);
    vec2 curve=vec2(-tilt,.65)*(.12+.113*under-.063*wall+.088*atLip);
    vec2 z=vec2(p.x+.077*rotation,p.y+tilt*x);
    float fleck=fb2(z*vec2(14.,443.));
    float waviness=fb2(z*vec2(.73,18.));
    vec3 r=photograph(aux,uv+curve+refr+vec2(.0,.042*waviness),blur+1.);
    vec3 steel=mix(vec3(.16,.293,.36),vec3(1.13,.636,.28),S(.04,.28,.14+x*.16+.61*(waviness-.47)));
    vec3 refl=steel*(.63+.88*waviness);
    vec3 transmit=mix(r*.86,bg,.47)*vec3(.61,.79,.96)+vec3(.013,.029,.043);
    float haze=.24+.12*cos(15.*surface+.5)+.054*fleck;
    vec3 up=mix(transmit,refl,haze);
    up+=steel*.026*ga(25.*(surface+.074))*fleck;
    vec3 band=transmit*vec3(.71,.86,1.08)*.48+refl*(.11+.29*fleck*fleck)+vec3(.089,.131,.159)*pow(sat((.08+front)*19.),4.);
    vec3 c=mix(up,mix(band,bg,.73*wall),under);
    float L=surface/(1.+tilt*tilt);
    vec2 look=p-vec2(tilt,1.)*(2.06*L);
    vec4 reflection=textureLod(src,fixp(look),0.);
    c=mix(c,mix(reflection.rgb,refl*.4,.23),cover(reflection.a)*.68*(1.-wall)*S(-.19,.0,surface));
    float shade=ga((x-.01)*10.3)*ga(surface*36.)*(1.-fall);
    c*=1.-.85*shade;
    c*=1.-.26*ga(8.*x)*ga(surface*8.);
    vec3 spark=vec3(1.17,.982,.84)*(.4+ga((x-.42+.79*sin(.82*t))*9.)*2.7);
    c+=spark*(upper*.62+lower*.54+endPoint*.48)*(.71+.72*fleck);
    c+=atLip*vec3(.91,1.15,1.55)*(.54+ga(138.*lip))*(1.-wall);
    c+=.01*vec3(.81,.94,1.28)*fleck;
    float side=(1.-S(-.013,.017,lip));
    c=mix(bg,c,cut*(1.-wall*.6)*side);
    c+=vec3(.21,.33,.41)*side*ga((surface-.025)*118.);
    return c;
}
float metalFlow(vec2 m,float clock){
    vec3 x=vec3(m*vec2(1.85,5.39)-vec2(.283*clock,.38*clock),.32*clock);
    vec3 o=V(x*.89+vec3(0,0,.24*clock));
    x+=.91*o;
    x+=.37*V(2.9*x);
    return .76*fb(x)+.24*fb(x*vec3(.93,2.61,.27));
}
vec3 quicksilver(vec2 p,float clock){
    float f=metalFlow(p,clock);
    float dx=f-metalFlow(p+vec2(.0023,.0),clock);
    float dy=f-metalFlow(p+vec2(.0,.0023),clock);
    vec3 norm=normalize(vec3(dx*15.,dy*6.8,.23));
    vec3 v=reflect(normalize(vec3(.23,.054,-1.)),norm);
    float g=sin(8.3*f+1.54*v.x+2.*v.y+.23*clock)*.5+.5;
    float b=fb(vec3(p*vec2(13.,29.),clock*.12)+.98*V(vec3(.77*p,clock*.62)));
    float hotSide=sat(.23+.89*v.y);
    float dark=.37+1.14*b;
    vec3 bright=mix(vec3(.12,.17,.226),vec3(1.8,1.76,1.56),g*g);
    bright+=vec3(.64,.91,1.52)*ga((g-.43)*12.);
    bright+=vec3(2.12,1.45,.781)*ga((v.y+.38)*17.)*(.61+2.11*f);
    bright=mix(bright,vec3(2.7,1.38,.4)*g+.18,hotSide);
    bright+=vec3(1.38,.72,.19)*pow(sat(1.-norm.z),2.4)*.31;
    return bright*dark;
}
vec3 flux(vec3 bg,vec4 m,vec2 p){
    vec2 q=(p-hero.xy);
    float dt=t-69.32;
    float spread=ease(70.,71.5);
    float pour=ease(70.53,71.94);
    float reverse=ease(71.41,73.36);
    float twist=ease(72.31,74.61);
    vec2 z=q/hero.z;
    float heat=ease(69.32,70.8);
    vec3 rock=m.rgb*(.43+.39*heat);
    float c=fb(vec3(z*2.2,27.51)+V(vec3(4.*z,dt*.39))*.59);
    float s=fb(vec3(z*7.,5.3)+V(vec3(z*3.2,2.3))*.61);
    float a=abs(c-.509+.12*(s-.48));
    float crack=ga(a*57.)+.21*ga(a*9.);
    rock=mix(rock,(.37+1.1*s)*rock*(.34+1.6*c),heat);
    rock+=hot(heat*(crack*1.74+.06*s));
    vec3 base=mix(bg,rock,cover(m.a)*(1.-ease(71.51,71.82)));
    float glide=ease(71.73,74.45);
    vec2 uv2=R(-.24+.62*twist)*(p*(1.-glide*.39)+vec2(.15*glide,-.04*twist));
    float spin=.67*glide*exp(-dot(uv2,uv2)*3.87);
    uv2=R(spin*1.81)*uv2;
    float y=uv2.y-.035-.102*sin(4.09*uv2.x+1.14*dt)-.061*sin(5.*uv2.x-.91*dt);
    vec2 uv3=vec2(uv2.x,y);
    vec3 spiral=vec3(uv3*vec2(2.2,4.89),dt*.33);
    float heatWave=fb(spiral+.96*V(spiral*1.74));
    float wiggle=fb(vec3(uv3*vec2(2.75,8.12)-vec2(.65*dt,0),.42*dt)+.57*V(spiral*2.02));
    float crease=y-.16*(heatWave-.5)-.076*(wiggle-.41);
    float plane=abs(crease);
    float fine=abs(crease+.129*sin(2.1*uv2.x-dt*.72)+.123*(wiggle-.5));
    float vein=ga(plane*8.4)+.36*ga(fine*24.);
    float route=length((z-vec2(.045,.029))*vec2(.74,.98))-.37*c-.24*s;
    float channel=spread*1.67-.53-route-.34*abs(z.y)+.087*s;
    float melt=mix(S(-.062,.11,channel),1.,ease(71.24,71.5))*ease(70.09,70.92);
    vec3 fires=hot(.051+.78*wiggle*wiggle+.23*heatWave+vein*(.37+1.25*wiggle));
    fires+=hot(.39*ga(22.*plane));
    base=mix(base,mix(fires,bg*(.41+wiggle),reverse*.79),melt);
    base+=hot(1.42*ga(15.2*channel)*ease(70.32,70.92)*(.51+.81*s));
    if(t>70.5){
        float width=.062+.084*pour+.033*sin(4.13*uv2.x+1.2*dt)+.143*(wiggle-.4)+.287*twist;
        float sweep=fb(vec3(uv3*vec2(3.51,17.62),.47*dt)+V(spiral*2.)*.65);
        float front=plane-width+(.098+.133*twist)*(sweep-.48)+.061*(c-.58);
        float eddy=(1.-S(-.037,.039,front))+.16*ga(fine*57.);
        float weight=sat(eddy*(.34+.945*pour))*pour;
        vec3 silver=quicksilver(uv3*(1.29-.71*twist)*vec2(1.,1.-.23*twist),dt);
        silver*=.38+.88*wiggle+.21*twist;
        silver=mix(silver*vec3(1.6,.69,.21),silver,ease(71.66,73.89));
        base=mix(base,silver,weight);
        base+=vec3(1.41,.65,.21)*ga(front*105.)*pour*(.068+wiggle);
        base+=vec3(1.39,1.22,.94)*ga((front-.01)*44.)*pour*.13;
    }
    return base;
}

void main(){
 vec2 p=fixuv(uv);
 float erase=1.;vec2 wave=vec2(.0);vec3 c=vec3(.0);
 if(t<51.73)c=beachWater(p,erase,wave);
 if(t>=49.86){
    float blur=mix(3.19,.51,ease(50.,53.45))+.48*ease(63.2,67.2);
    vec3 scene=photograph(aux,uv+wave,blur);
    vec3 wet=pane(p,scene,blur,wave);
    vec4 rock=textureLod(src,uv,0.);
    if(t>=50.03&&t<69.32){
        vec3 steel=vec3(.71,.83,.99);
        float moon=ease(58.5,60.64)*(1.-ease(62.67,63.94));
        rock.rgb*=1.-.91*moon;
        rock.rgb+=steel*moon*.004;
        rock.rgb*=1.-.57*ease(64.23,68.99);
        float pickup=ease(50.29,50.69);
        wet=combine(wet,rock,pickup);
    }
    if(t>=69.32)wet=flux(wet,rock,p);
    c=mix(c,wet,erase);
 }
 frag=vec4(c,1.);
}



