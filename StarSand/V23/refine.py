from pathlib import Path
def original(name):
    a=Path('studies/'+Path(name).name+'.v2')
    if not a.exists():a.write_text(Path(name).read_text())
    return a.read_text()
m=original('matrix.py')
extra="""    # Power regulators; capacitor banks along the left supply rails.
    for y in (14.86,19.11,23.36,27.61):
        for j in range(3):
            x=-26.72-4.63*j
            if y>21. and j<2:continue
            t=rng.random()
            box(x,y,-.876,3.612,3.286,1.617,5,seed=t)
            box(x,y,-.034,3.283,2.946,.112,11,seed=t)
            for s in (-1,1):
                for z,w,h,d,k in [(-1.03,.387,2.082,1.298,4),(-1.486,.791,2.092,.333,10),(-1.351,.911,1.181,.113,7)]:
                    box(x+s*1.764,y,z,w,h,d,k,seed=t)
    for y in [-15.49,-21.74]:
        for j in range(4):
            x=-24.98-4.02*j
            t=rng.random()
            box(x,y,-1.509,3.57,3.636,.369,1,seed=t)
            for r,z,d,k in [(1.69,-1.273,.17,4),(1.512,-.541,1.614,5),(1.49,.287,.093,4),(1.28,.341,.013,1),(1.226,.35,.019,7)]:dot(x,y,z,r,d,k,t)
            for a in [0.,pi*.5]:box(x,y,.364,1.73,.061,.008,1,a,t,2)
    for i in range(15):
        y=14.871+.386*i
        for a,b in (((36.7,y),(34.17,y)),((34.17,y),(31.945,y-2.225)),((31.945,y-2.225),(28.3,y-2.225))):line(a,b,-1.602,.072,.051,6,.08+i*.052)
        dot(36.7,y,-1.532,.113,.072,4)
        dot(36.7,y,-1.478,.058,.051,1)
    # Differential pairs across the side channels
    for sx in [-1,1]:
        for i in range(6):
            seed=rng.random()
            for k in range(2):
                y=(i-2.5)*.486+.142*k
                route=[(10.5,y*.61),(15.21+i*.045,y*.61),(15.8+i*.045,y),(21.96,y),(22.62,.476+y),(29.31,.476+y),(30.33,-.327+y),(43.3,-.327+y)]
                for (a,b),(c,d) in zip(route,route[1:]):line((sx*a,b),(sx*c,d),-1.612,.037+.017*k,.072,6,seed)
                dot(sx*43.3,-.327+y,-1.536,.063,.071,4,seed)
        for i in range(4):
            x=sx*(22.67+1.161*i)
            for j in range(2 if sx==1 else 4):lump(x,-1.88-.478*j,.908,.307,.0)
        for i in range(3):
            x=sx*(16.672+.572*i)
            for j in range(3 if sx==-1 else 1):lump(x,2.564+1.031*j,.803,.318,pi*.5)
    for x,y,w,h in [(39.327,-16.452,6.184,4.136),(14.636,-15.271,3.237,3.87),(27.3,16.532,3.286,4.761),(-17.231,18.67,2.73,5.628),(-14.312,-24.843,1.013,5.21),(43.92,18.72,3.38,7.99)]:ic(x,y,w,h,.931)
    for i in range(18):
        u=16.43+i*.316
        for a,b in [((u,-12.69),(u,-14.07)),((u,-14.07),(u+1.371,-15.441)),((u+1.371,-15.441),(u+1.371,-18.353))]:line(a,b,-1.606,.057,.058,6,i*.05)
        dot(u+1.371,-18.353,-1.557,.079,.074,7)
"""
Path('matrix.py').write_text(m.replace('    return mesh',extra+'    return mesh'))
p=original('shot/relay.frag')
mark="""    // Local traces register ejecta at the position of the glass surface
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
"""
p=p.replace('    return c0;\n}',mark+'    return c0;\n}')
p=p.replace('baseColor=mask(p,aa,1.16);spec=.037;','baseColor=mask(p,aa,1.74);spec=.067;')
p=p.replace('spec=.083+.067*ridge;','spec=.109+.097*ridge+.076*seed;')
p=p.replace('vec3(.129,.194,.203)*(lines+test)','vec3(.579,.752,.803)*(lines+test)')
Path('shot/relay.frag').write_text(p)
