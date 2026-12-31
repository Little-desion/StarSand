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

