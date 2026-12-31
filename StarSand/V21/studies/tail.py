from pathlib import Path
p=Path('splinters.py');s=p.read_text().replace('(2,62300)','(2,62300),(3,101800)').replace('(fam==2 and t<133.54)','(fam==2 and t<133.54) or (fam==3 and t<138.73)');p.write_text(s)
p=Path('shot/ember.vert');s=p.read_text().replace('#else\n    float a=fract(home.w+(u-132.)','''#elif CASE==3
    float a=u-138.62-home.w*2.76;
    float radius=.061+.078*(a+.31)+.054*sq(max(.0,a));
    float trail=.29-.139*cos(vary.y*14.);
    float arc=radius*10.6+1.82*home.z+vary.x*.33+.41*a;
    float arm=.062*(.78+home.z*.64)*(.36+.74*radius);
    vec2 off=vec2(sin(arc),cos(arc))*arm;
    off+=vec2(.049*home.y,.047*home.x)*(.33+1.79*vary.w);
    float bank=radius-.48;
    return vec3(-radius,-.062+.119*bank+off.x,-.089+.359*bank+off.y);
#else
    float a=fract(home.w+(u-132.)''').replace('#else\n    float r=fract(home.w+(t-132.)','''#elif CASE==3
    float a=t-138.62-home.w*2.76;
    gain=S(.0,1.37,a)*S(138.73,141.04,t)*(1.-S(.58,.97,d));
    gain*=.037+1.74*pow(vary.z,6.5);
    tint=mix(vec3(.74,.078,.008),vec3(2.87,1.471,.412),vary.y);
    rad=.000063+.000327*sq(vary.w);
#else
    float r=fract(home.w+(t-132.)''')
p.write_text(s)
p=Path('shot/inside.frag');s=p.read_text().replace('outcol+=vec3(.002,.002,.006);','''outcol+=vec3(.002,.002,.006);
 float tail=ease(139.11,142.76);
 outcol*=1.+tail*vec3(.82,.89,.78);
 vec3 flareDir=normalize(vec3(-1.,.074,.234));
 float streak=pow(max(.0,dot(rd,flareDir)),8.);
 outcol+=tail*solder*streak*(.064+.27*gas(rd*2.713+vec3(.41*t,.11,.73)).w);''')
p.write_text(s)

