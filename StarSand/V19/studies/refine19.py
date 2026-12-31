from pathlib import Path
def update(f,*edits):
    p=Path(f);c=p.read_text()
    for a,b in edits:
        assert a in c,a
        c=c.replace(a,b)
    p.write_text(c)
update('crystals.py',('j=key%7','j=[5,1,2,3,5,2,0,2,1,4,5,2,6,2,3,1,1,2,2,5,1][key]'),('.67 if j==0 else .49,.119','.39 if j==0 else .35,.068'),('if j==0:plate(np.array([0.,0.,.037]),.13,.42,.11,.24)','''if j==0:
            for k in range(6):
                phi=k*math.pi/3
                if k in (0,1,3,4):branch(axis(phi)*.32,phi,.265,.11)
                else:branch(axis(phi)*.29,phi,.165,.11)'''),('if j==4:branch(-axis(.8)*.63,.8,1.54,.213)','if j==4:branch(-axis(.8)*.45,.8,1.12,.111)'),('0,.082,.052,.113,0,.065,.135','0,.079,.054,.079,0,.068,.088'),('mat.xyz','mat.xyz') if 'mat.xyz' in Path('crystals.py').read_text() else ('crystal_buffers()\niceImage','crystal_buffers()\niceImage'),('t=t,res=(w,H),**d','t=t,res=(w,H),aperture=lens_sample(t),**d'),('bodies=[]','''bodies=[]
def lens_sample(t):
    f=t*30-round(t*30)
    t0=round(t*30)/30
    q=.354*(1.-.74*smooth(35.7,38.4,t0)*(1.-smooth(39.95,41.94,t0)))
    a=f/q*2*math.pi
    return (math.sin(a),math.cos(2.*a))'''))
update('shot/ice.vert',('uniform vec3 eye;', 'uniform vec3 eye;uniform vec2 aperture;'),('1.14+.89*seed.y+.19*seed.w','1.45+.89*seed.y+.15*seed.w'),('(.76+.73*smoothstep(.57,.98,seed.z))','(.73+.85*smoothstep(.63,.98,seed.z)+.79*smoothstep(.963,1.,seed.x))'),('float through=smoothstep','P.xy+=aperture*clamp((v.z-focus)*.00165,-.017,.028);\n float through=smoothstep'))
update('shot/ice.frag',('vec3(.002,.011,.041)','vec3(.006,.058,.145)'),('outLight*=.085+.93*shade;', '''outLight*=.153+.87*shade;
    // Thin basal faces carry a clear image of the slope. At the
    // bevels a tightly confined ray of sun reflects off the broken rib.
    vec3 transmitted=through*mix(vec3(.68,1.07,1.18),vec3(.98,.89,.76),gold);
    outLight=mix(transmitted,outLight,.24+.586*facet+.134*shade);
    outLight+=vec3(.054,.135,.179)*ridges*(1.-gold);
    '''),('float flash=pow(sat(dot(r,normalize(vec3(.397,.19,.897)))),36.);','float flash=pow(sat(dot(r,normalize(vec3(.397,.19,.897)))),48.);'),('mix(.98,.58,S(.27,.87,depth))','mix(.95,.53,S(.24,.68,depth))'))
update('shot/post.frag',('dot(p,p)*.00051;', 'dot(p,p)*.00051*(1.-.972*ease(53.2,55.5)*(1.-ease(58.7,60.1)));'))
update('shot/snow.vert',('float stretch=.132*span;', 'float stretch=.215*span;'),('1.23*density*pow(cov,.837)','1.18*density*pow(cov,.77)'),('(.46+.42*smoothstep','(.296+.527*smoothstep'))
update('shot/snow.frag',('vec3(1.34,1.72,2.02)','vec3(.87,1.31,1.73)'),('vec3(2.31,1.93,1.38)','vec3(1.53,1.41,1.23)'))
update('shot/spray.frag',('ga(1.9*(screen.x-.387))*ga(1.96*(screen.y-.28))','ga(2.35*(screen.x-.387))*ga(2.11*(screen.y-.28))'),('(.023+.54*suncone','(.004+.426*suncone'),('.39*sunward+.44*(c-.39)','.346*sunward+.294*(c-.46)'),('vec3(.033,.135,.345)','vec3(.015,.143,.292)'),('float toneRange=pow(max(.0,c/.49),1.51)','float toneRange=pow(max(.0,c/.49),1.76)'),('vec3(1.41,1.17,.91)','vec3(2.36,1.97,1.58)'),('vec3(.006,.022,.047)','vec3(.006,.014,.033)'))

