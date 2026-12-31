uniform vec3 eye;
uniform float fl;
uniform int passId;
in vec3 point,normal,local;
flat in vec4 id;
flat in vec3 size;
in float depth0;
const vec3 gold=vec3(1.721,.599,.121);
const vec3 flame=vec3(2.034,1.037,.318);
const vec3 ice=vec3(.063,.71,1.324);
const vec3 white0=vec3(1.28,1.116,.853);
float wire(float y,float freq,float w,float aa){
    float g=abs(fract(freq*y+.5)-.5);
    return (1.-S(max(.0,w-aa*freq*.693),w+aa*freq*.693,g))*(1.-S(.19,.941,aa*freq));
}
float stepHeight(vec2 q,float lod){return textureLod(depthmap,q/vec2(110.,72.)+.5,lod).r;}
float shadows(vec3 p){
    float oc=.0;
    for(int i=0;i<10;i++){
        float a=float(i)*2.399963;
        float d=.045+.689*sq((float(i)+.5)*.1);
        float high=stepHeight(p.xy+d*vec2(sin(a),cos(a)),max(.0,log2(d*18.)));
        oc+=S(.035,.863,(high-p.z)/d);
    }
    float shade=.0;
    for(int j=0;j<9;j++){
        float d=.151+.113*float(j*j);
        float high=stepHeight(p.xy+vec2(-.814,.586)*d,log2(1.+2.9*d));
        shade=max(shade,S(.041*d,.179*d,high-p.z-.372*d));
    }
    return exp(-.207*oc)*(1.-.52*shade);
}
vec3 studio(vec3 p,vec3 n,vec3 I,float rough){
    vec3 r=reflect(I,n);
    float sharp=1./(.135+rough);
    float f=pow(sat(1.+dot(I,n)),4.);
    vec3 v=normalize(r+vec3(.019*p.xy,0.));
    float box0=ga((v.x+.51-.136*v.y-.028*(t-169.))*sharp);
    float box1=ga((v.y-.411-.34*v.x)*sharp);
    float swing=ga((v.x-.21*v.y-.876+.038*(t-169.))*sharp);
    vec3 light=mix(vec3(.214,.132,.083),vec3(.031,.079,.152),.5+.5*v.z);
    light+=vec3(1.14,1.276,1.621)*box0*(.437+.814*ga(1.47*v.y));
    light+=vec3(.414,.831,1.21)*box1*(.184+ga(2.*v.x));
    light+=vec3(1.796,.699,.316)*swing;
    light+=gold*ga((v.z-.037)*sharp*2.)*(.364+.827*sq(v.x));
    light+=white0*ga((v.y-.056+.614*v.x)*sharp*2.17)*.82;
    return light*(.511+1.12*f);
}
float padshape(vec2 p,vec2 rect,float aa){
    vec2 delta=abs(p)-rect;
    return 1.-S(-aa,aa,max(delta.x,delta.y));
}
vec3 mask(vec2 p,float aa,float dark){
    vec2 s=p*vec2(.467,.321);
    vec2 q=fract(s)-.5;
    vec2 c=floor(s);
    if(h(c)>.59)q=q.yx;
    float y=abs(q.y)+max(.0,abs(q.x)-.267);
    float w=wire(y,11.,.116,aa*.38);
    float hair=wire(q.x,8.,.021,aa*.42);
    float dash=1.-S(.446,.49,abs(q.x));
    float key=ga((length(q-vec2(.269,-.171))-.06)*68.);
    float mark=padshape(q+vec2(.216,.0),vec2(.057,.28),.006);
    float dots=ga(length(fract(q*vec2(7.,9.))-.5)*4.93);
    vec3 film=mix(vec3(.0051,.012,.018),vec3(.017,.056,.063),h(c*1.743));
    film+=vec3(.036,.083,.114)*(.3+.67*h(c+1.7))*w*dash;
    film+=vec3(.062,.078,.091)*hair*mark;
    film+=vec3(.082,.076,.046)*(key+mark*dots)*(1.-S(.037,.145,aa));
    film*=.51+.47*N(vec3(p*11.7,2.));
    return film*dark;
}
// Place the warm and cool strands on the same conductor paths as the edge
// contacts, giving the observer a second way to read the simulated image.
vec3 diagram(vec2 p,vec2 st,float aa,vec3 original,vec3 specular){
    vec2 frame=vec2(5.995,4.893);
    float pixel1=min(1.,aa*1.2);
    float edge=min(frame.x-abs(p.x),frame.y-abs(p.y));
    float strike=ease(164.41,167.52);
    float born=ease(165.06,170.82);
    float lift=ease(166.58,171.71);
    float recall=ease(175.82,178.83);
    float spacing=.116;
    // Nearest copper edge in coordinates along and across each conductor.
    vec2 q=p;
    if(abs(p.x/frame.x)<abs(p.y/frame.y)){q=p.yx;frame=frame.yx;}
    float x=abs(q.x);
    float z=abs(q.y);
    float w=frame.x-x;
    float h0=floor((z+.002)*2.155);
    float bias=h(vec2(h0,sign(q.x)*21.+sign(q.y)));
    float sign0=sign(q.y);
    float turn=clamp(w-.263-.131*h0,.0,.26+.16*bias);
    float bus=z+turn;
    float id0=floor(bus/spacing);
    float strip=abs(fract(bus/spacing)-.5);
    float tag=h(vec2(id0,11.*sign(q.x)+33.*sign0+frame.x));
    float seg=wire(bus-spacing*.5,1./spacing,.119,pixel1);
    float stripe=wire(bus-spacing*.5,1./spacing,.286,pixel1);
    float fillet=wire(bus-1.22*spacing,1./(spacing*4.),.014,pixel1);
    float inside=S(.53,1.87,x-.25*tag);
    float shield=1.-S(1.67+tag*1.42,2.44+tag*1.76,w);
    float conduction=(seg+.066*stripe+.34*fillet)*inside*shield;
    float join=ga((w-.11)*9.)*(1.-S(.01,.076,strip*.107));
    // Fitted memory tiles and buses share a reflection with the real bond wires.
    vec2 g0=p*vec2(1.187,.961);
    vec2 c=floor(g0);
    vec2 q0=fract(g0)-.5;
    float hue=h(c);
    vec2 g=q0;
    if(hue>.55)g=g.yx;
    float pass=padshape(q0,vec2(.427,.436),pixel1*.63);
    float split=padshape(q0+vec2(.0,.099),vec2(.403,.28),pixel1);
    float channel=wire(g.x,13.,.117,pixel1*1.13)*split;
    float low=wire(g.y,4.,.077,pixel1)*pass;
    float sparse=wire(g.x,4.,.066,pixel1)*low;
    float field=padshape(q0,vec2(.466,.454),pixel1*.861);
    float etching=pass*(.033+.183*hue+.071*channel)+.136*low+.276*sparse;
    float block=S(.12,.54,hue)*field;
    float lit=ga((t-169.4)*.766);
    float imprint=exp(-abs(edge)*.55);
    float rim=exp(-abs(edge)*27.);
    float ramp=S(164.8,170.81,t+.384*w-.301*bias);
    float burn=ga((w-4.98+1.97*(t-166.621))*.82);
    float flash=ga((t-178.73)*5.6);
    float phase=ga((w-(t-177.653)*4.3+tag*.971)*2.83);
    float sweeper=ga((dot(p,vec2(.8,.49))+.31-3.11*(t-168.86))*.92);
    float ring=ga((length(p)-6.46*(1.-ease(166.11,170.54)))*1.243)*(1.-ease(169.,171.));
    vec3 c0=original;
    vec3 dif=textureLod(src,st,2.41).rgb;
    vec3 fine=textureLod(src,st,1.117).rgb;
    float energy=dot(dif,vec3(.461,.37,.213));
    float cool=S(-.071,.131,dif.b-dif.r);
    vec3 maskColor=mix(vec3(.031,.119,.193),vec3(.817,.263,.044),S(-.36,1.34,.21+.71*hue+.17*p.x));
    vec3 busColor=mix(ice,gold,S(.23,.79,tag));
    vec3 glow=mix(gold,ice,cool);
    vec3 face=mix(vec3(.011,.026,.043),vec3(.073,.039,.017),hue);
    // A continuous coating. The stellar material excites the tracks as they
    // become visible; the center still retains detail and parallax.
    float engraved=born*(.21+.66*imprint+.093*field);
    c0*=1.-engraved*(.743-.316*etching-.14*block);
    c0+=maskColor*engraved*etching*(.376+.314*hue);
    c0+=face*engraved*(.132+.287*pass);
    c0+=fine*lift*(.076+.596*etching+.486*channel+.26*sparse);
    c0+=.51*lift*energy*glow*(.14+conduction);
    c0+=conduction*(gold*(.036+.163*tag)+busColor*(.26*burn+.095*ring))*strike*shield;
    c0+=flame*ramp*(.072*join+.42*join*tag);
    c0+=specular*(.008+.052*imprint)*strike*pass;
    c0+=sweeper*lit*(.137*ice+.073*white0)*(.16+engraved*(.51+.49*hue));
    c0+=gold*rim*(.013+.127*strike+.19*recall);
    float wave=ga((w-5.64*(t-177.833))*.937);
    c0+=wave*(flame+.216*ice)*(.168+.437*low+3.1*conduction+.713*channel)*recall;
    c0+=busColor*conduction*phase*recall;
    c0+=flash*gold*(.111+.233*block)*ga(length(p)*.47);
    // Local traces register ejecta at the position of the glass surface
    vec2 u0=p*vec2(3.1,3.96);
    vec2 u1=fract(u0)-.5;
    float rh=h(floor(u0));
    float pc=min(.47,pixel1*2.86);
    float cell=padshape(u1,vec2(.446,.392),pc);
    float lead=wire(p.y,8.21,.137,pixel1);
    float lead2=wire(p.x+clamp(abs(p.y)-.54,.0,.89),5.764,.134,pixel1);
    float band=ease(165.06,170.919);
    float bright=S(.044,.367,energy);
    float lay=band*(.87+.13*bright);
    vec3 active0=mix(fine,dif,.41);
    c0*=1.-lay*(.363-.228*cell+.086*rh+.066*lead);
    c0+=lay*(.82*lead+.393*lead2+.604*rh*cell+.36*channel)*active0;
    c0+=lay*bright*glow*(.047*lead+.067*lead2+.046*cell+.18*conduction);
    c0+=lay*engraved*ice*(.128*sparse+.038*channel+.022*padshape(q0,vec2(.41,.351),pixel1)*rh);
    return c0;
}

void main(){
    if(passId==1){frag=vec4(point.z,0.,0.,1.);return;}
    int k=int(id.x+.01);
    float seed=id.z;
    vec3 I=normalize(point-eye);
    vec3 n=normalize(normal);
    vec2 p=point.xy;
    vec2 uv=gl_FragCoord.xy/res;
    float aa=max(.0017,depth0/(res.y*fl));
    float r=length(p);
    float g=N(vec3(p*13.2+vec2(.0,seed),.15));
    float g0=N(vec3(p*216.,seed));
    float front=max(.0,n.z);
    float att=.41+.361*front+.229*sat(dot(n,normalize(vec3(-.61,.5,1.))));
    float near=length(p/vec2(6.,4.89));
    float dist=depth0/length(eye);
    vec3 gloss=studio(point,n,I,.094);
    if(k==2){
        frag=vec4(diagram(p,uv,aa,textureLod(src,uv,.0).rgb,gloss),dist);
        return;
    }
    float ao=shadows(point);
    vec3 white=vec3(.861,.97,1.164);
    vec3 copper=vec3(.81,.304,.096);
    vec3 brass=vec3(1.,.532,.19);
    vec3 gunmetal=vec3(.111,.149,.187);
    vec3 plastic=vec3(.002,.0087,.013);
    vec3 baseColor=gunmetal;
    float spec=.179;
    float noise0=.71+.21*g+.08*g0;
    float grain=.637+.52*seed;
    if(k==0) {
        baseColor=mask(p,aa,1.74);spec=.067;
    } else if(k==1) {
        baseColor=vec3(.021,.04,.046)+mask(p,aa,.63);spec=.128;
    } else if(k==3||k==12||k==9){
        baseColor=brass;spec=.814;
    } else if(k==4||k==7){
        baseColor=white*.574;spec=.793;
    } else if(k==5||k==11){
        baseColor=mix(gunmetal,plastic,.79);
        float ridge=wire(p.x+.116*p.y,18.,.261,aa);
        spec=.109+.097*ridge+.076*seed;
        if(k==11){
            vec2 q=local.xy;
            float mark=padshape(q+vec2(.524,.56),vec2(.213,.154),aa);
            float lines=wire(q.y,8.,.128,aa)*mark;
            float test=ga(length(q-vec2(.76,.71))*16.);
            baseColor+=vec3(.579,.752,.803)*(lines+test);
        }
    } else if(k==6){
        baseColor=mix(copper,brass,seed*.47);spec=.364;
    } else if(k==8){
        baseColor=mix(vec3(.203,.087,.043),plastic,S(.07,.43,seed));
        spec=.095;
    } else if(k==10){
        baseColor=copper*.667;spec=.599;
    }
    vec3 c=(baseColor*.241*att+gloss*spec*mix(white,baseColor,.612))*ao*noise0*grain;
    c+=vec3(.002,.004,.006);
    float board0=ga((r-8.)*.23);
    float sector=atan(p.y,p.x);
    c+=(gold*max(.0,dot(n,normalize(vec3(-point.xy,.167))))+ice*.081)*board0*.113;
    c*=.811+.127*sin(.46*r+.13*t+.204*p.x)+.13*seed;
    float etch=ga((r-6.92-(t-166.83)*6.1)*.961);
    c+=ice*etch*(.023+.211*grain)*spec;
    float backing=S(1.15,2.67,near);
    float diagonal=ga((dot(p,vec2(.78,.42))+5.-3.41*(t-170.231))*.167);
    c*=.665+.413*diagonal+.206*ga(r/11.87);
    c+=ice*.047*spec*diagonal*front;
    if(k==12)c+=gold*(.033+.24*etch+.077*diagonal)*(.37+.67*seed);
    float speed=ease(172.44,179.17);
    float pulse0=ga((r-7.37-9.1*(178.36-t)-5.7*seed)*.412);
    float pulse1=ga((r-7.12-17.49*(178.71-t))*.331);
    float pulse2=ga((r-7.61-13.14*(177.98-t)-8.11*sin(4.*sector-.72*r+.14*t))*.463);
    float signal=0.;
    if(k==6||k==7||k==9||k==12||k==3||k==10) {
        float rate=fract(.061*r+.69*t+1.78*seed);
        float tick=ga((rate-.42)*7.11);
        float lanes=(k==6||k==9||k==12)?1.:.311;
        float spark0=ease(168.26,172.1)*(.074+.27*seed)*tick*(.19+1.37*ga(sin(7.*sector)*3.71));
        signal=lanes*(spark0+(pulse0*1.41+pulse1*3.76+pulse2*.761)*speed)*(.31+.898*seed);
        if(k==9)signal+=1.02*tick+.047;
        vec3 brightness=mix(ice,flame,S(.267,.537,seed));
        c+=mix(brightness,flame,pulse1*.81)*signal;
        c+=gold*ga(r*.117)*.059*speed;
    }
    c+=mix(ice,flame,seed)*(.082*pulse0+.21*pulse1)*speed*gloss;
    c*=mix(1.,.061,S(178.681,179.13,t+.0064*r));
    frag=vec4(c,dist);
}
