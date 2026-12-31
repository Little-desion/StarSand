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
    float join=ga((w-.11)*9.)*S(.076,.01,strip*.107);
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
    return c0;
}

