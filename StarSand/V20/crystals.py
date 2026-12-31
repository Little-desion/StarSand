"""Finite plates, hollow sector crystals and ribbed extensions carried by the beach particles.
Each crystal is a solid viewed from both sides. Facets never emit outside the geometry."""
def ice_model(key):
    rp=np.random.default_rng(2232+key)
    vertices=[]
    def tri(a,b,c,kind):
        vertices.extend([(*i,kind) for i in (a,b,c)])
    def band(X,Y,kind):
        for i in range(len(X)):
            j=(i+1)%len(X)
            tri(X[i],Y[i],X[j],kind);tri(Y[i],X[j],Y[j],kind)
    def plate(c,u,R,h,k):
        steps=np.arange(6)*np.pi/3+u
        p=R*np.stack((np.cos(steps),np.sin(steps),0.*steps),axis=-1)
        a=np.array([0.0,0.0,h])
        rim=c+p
        for s in [-1,1]:
            b=c+p*.78+a*s*.77
            d=c+p*.53+a*s*.39
            band(rim,b,.84);band(b,d,.35)
            for i in range(6):tri(d[i],d[(i+1)%6],c+a*s*.48,k)
    def branch(start,u,L,width,main=False,step=False):
        f=axis(u);r=axis(u+np.pi*.5)
        up=np.array([0.,0.,1.])
        # Unequal edge facets with a slightly recessed, clear central passage.
        profile=np.array([r, .52*r+.41*up, -.22*r+.49*up, -r, -.38*r-.36*up, .37*r-.38*up])
        b=start+width*(.68 if main else 1.0)*profile
        m=start+f*(L*.73)+width*(1.24 if main else .96)*profile
        band(b,m,.645 if main else .725)
        loc=start+f*L
        for i in range(6):tri(m[i],m[(i+1)%6],loc,.86)
        if step:
            apex=start+f*(L*.65)+.47*up*width
            for s in [-1,1]:
                tri(start+.28*f*L+.36*up*width,apex,start+.86*f*L+.046*s*r+.16*up*width,.27)
    def axis(u):return np.array([math.cos(u),math.sin(u),0.])
    empty=np.zeros(3)
    j=[5,1,2,3,5,2,0,2,1,4,5,2,6,2,3,1,1,2,2,5,1][key]
    if j==0 or j==4:
        plate(empty,rp.uniform(0,2),.39 if j==0 else .35,.068,.14)
        if j==0:
            for k in range(6):
                phi=k*math.pi/3
                if k in (0,1,3,4):branch(axis(phi)*.32,phi,.265,.11)
                else:branch(axis(phi)*.29,phi,.165,.11)
        if j==4:branch(-axis(.8)*.45,.8,1.12,.111)
    else:
        radial=[0,.91,.97,.85,0,.92,.79][j]
        side=[0,3,4,2,0,3,1][j]
        power=[0,.079,.054,.079,0,.068,.088][j]
        phase=rp.uniform(0,2)
        for i in range(6):
            u=phase+i*np.pi/3
            a=rp.uniform(.83,1.08)*radial
            if rp.random() < (.09 if j==2 else .22):a*=rp.uniform(.32,.77)
            width=power*rp.uniform(.81,1.17)
            branch(empty,u,a,width,True,True)
            for sign in [-1,1]:
                offs=rp.uniform(-.032,.032)
                for k in range(side):
                    at=(.242+offs+.546*(k+.21)/side)
                    reach=(1.-at)*rp.uniform(.49,.82)*a
                    base=axis(u)*at*a
                    if rp.random()<.12:continue
                    branch(base,u+sign*np.pi/3,reach,width*(.68-.15*k/side))
                    if j==2 and k==0:
                        fork=base+axis(u+sign*np.pi/3)*reach*.52
                        branch(fork,u,.18,.027)
            if j in (3,6):plate(axis(u)*a*.771,u,width*1.48,.075,.24)
        plate(empty,phase,.24,.087,.27)
    return np.array(vertices,dtype='f4')

crystal_program=ctx.program(vertex_shader=Path('shot/ice.vert').read_text(),fragment_shader=Path('shot/ice.frag').read_text())
bodies=[]
def lens_sample(t):
    f=t*30-round(t*30)
    t0=round(t*30)/30
    q=.354*(1.-.74*smooth(35.7,38.4,t0)*(1.-smooth(39.95,41.94,t0)))
    a=f/q*2*math.pi
    return (math.sin(a),math.cos(2.*a))
def crystal_buffers():
    # Counts also vary among the broken sector plates. Curved drift and tumbling
    # are evaluated continuously, never reassigned among neighbours.
    r=np.random.default_rng(310926)
    inds=np.arange(len(grains)+count17+n20)
    for i,row in enumerate(np.array_split(r.permutation(inds),21)):
        b=ctx.buffer(reserve=len(row)*48)
        v=ctx.buffer(ice_model(i))
        va=ctx.vertex_array(crystal_program,[(v,'4f','profile'),(b,'4f 4f 4f /i','hub','seed','orientation')])
        bodies.append((b,va,row))
crystal_buffers()
iceImage=sheet(depth=True)
iceBG=Shader('clarity')
def cut_ice(t,source):
    if t<=37.85 or t>=41.73:return source
    d=beachFrame
    eye=np.array(d['eye']);M=np.array(d['view']).reshape(3,3).T
    xyz=(ice_path[:,:3]-eye)@M.T
    dep=xyz[:,2]
    mask=(dep>1.8)&(np.abs(xyz[:,0]*d['fl'])<dep*.98)&(np.abs(xyz[:,1]*d['fl'])<dep*.61)
    mask &= ice_path[:,3]*d['fl']*H>dep*.65
    depth=iceImage.depth_attachment
    iceImage.use()
    iceImage.clear(depth=1.)
    iceBG(iceImage,t,src=source)
    iceImage.use()
    col(source).use(0);col(C).use(1);dust.use(2)
    for k,v in dict(scene=0,beach=1,dust=2,t=t,res=(w,H),aperture=lens_sample(t),**d).items():
        if k in crystal_program:crystal_program[k].value=v
    ctx.enable(gl.DEPTH_TEST | gl.BLEND);ctx.depth_func='<';ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    for b,va,row in bodies:
        take=row[mask[row]]
        if not len(take):continue
        b.write(np.ascontiguousarray(ice_path[take],'f4'))
        va.render(instances=len(take))
    ctx.disable(gl.DEPTH_TEST | gl.BLEND)
    return iceImage

