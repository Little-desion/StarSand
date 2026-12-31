"""Lit samples leaving the racks and the material streams near the shock."""
def splinters():
    rng=np.random.default_rng(511032)
    bins=[]
    src=fs('ember.vert')
    for family,n in [(0,156000),(1,88200),(2,62300),(3,101800)]:
        if family==0 and startT>122.8 or family>0 and endT<120.0:continue
        d=rng.random((n,8),dtype=np.float32)
        if family==0:
            ix=rng.integers(-10,11,n)
            iz=rng.integers(0,53,n)
            d[:,0]=(ix*5.432+rng.choice([-2.49,-1.77,1.77,2.49],n))/17.5
            d[:,1]=(48.7+iz*1.412+(iz//9)*1.83-102.)/17.5
        else:
            d[:,0:3]=rng.normal(size=(n,3));d[:,:3]/=np.linalg.norm(d[:,:3],axis=1,keepdims=True)
        p=ctx.program(vertex_shader=src.replace('FAMILY',str(family)),fragment_shader=fs('ember.frag'))
        va=ctx.vertex_array(p,[(ctx.buffer(d),'4f 4f /i','home','vary')])
        bins.append((family,n,p,va))
    def particles(t,cam,buf):
        if t<110.021:return
        buf.use();ctx.enable(gl.BLEND);ctx.blend_func=gl.ONE,gl.ONE
        for fam,n,p,va in bins:
            if (fam==0 and t>=122.86) or (fam==1 and t<120.28) or (fam==2 and t<133.54) or (fam==3 and t<138.73):continue
            uniform(p,**cam,t=t,H=float(H),birth=tuple(cen),pos=np.float32(0.))
            va.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
        ctx.disable(gl.BLEND)
    return particles
tracer=splinters()

