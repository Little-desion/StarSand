from pathlib import Path
g=Path('shot/spray.frag');s=g.read_text()
s=s.replace('float suncone=ga(2.35*(screen.x-.387))*ga(2.11*(screen.y-.28));','''// The luminous opening moves with the physical pitch of the camera.
    // Its rays break against the lower terrain and emerge with the sea reflection.
    vec3 ray=view*normalize(vec3(.977,-.043,.851));
    vec2 opening=fl*ray.xy/max(.28,ray.z);
    vec2 shift=mix(vec2(.426,.36),opening,.57*ease(35.32,38.81));
    shift=mix(shift,vec2(.175,.379),ease(39.1,41.47));
    vec2 loc=screen-shift;
    float fogPatch=fb(rd*vec3(5.4,8.4,5.4)+vec3(-.77*t,.193*t,.23*t));
    float crack=loc.y-.23*loc.x+.158*(fogPatch-.51);
    float openingLight=ga(2.36*loc.x)*ga(2.73*crack);
    float geometry=S(.48,2.73,ridge.a);
    float suncone=openingLight*(.51+.52*geometry)*(.745+.464*fogPatch);
    float strand=ga(crack*7.91)*ga(2.69*loc.x);
    float bars=fb(vec3(rd*vec3(12.,27.,8.)+vec3(.413*t,-.21*t,.11*t)));
    float beams=ga(3.2*loc.x)*ga((crack+.14)*2.91)*(.47+.683*bars);''')
s=s.replace('(.004+.426*suncone+.051*edge+.346*sunward+.294*(c-.46)','(.004+.495*suncone+.051*edge+.214*sunward+.13*beams+.325*(c-.46)').replace('shaped+=light*pow(suncone,2.8)*(.2+.82*min(1.,c));','''shaped+=light*pow(suncone,2.74)*(.054+1.17*min(1.,c))*(.68+.96*strand);
    shaped+=vec3(.966,.607,.317)*(.23*strand+.136*beams)*geometry;
    shaped*=.82+.21*min(1.,trans)+.07*bars;''')
g.write_text(s)
g=Path('shot/ice.frag');s=g.read_text().replace('vec3(.68,1.07,1.18)','vec3(.723,1.023,1.18)').replace('vec3(.054,.135,.179)','vec3(.062,.131,.188)')
g.write_text(s)

