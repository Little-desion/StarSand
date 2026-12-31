"""Lit samples leaving the racks and the material streams near the shock."""
def splinters():
    rng=np.random.default_rng(511032)
    bins=[]
    src=fs('strand.vert').replace('//LAW',fs('clock.glsl'))
    for family,n in [(0,114400),(1,72122),(2,17390),(3,49434)]:
        # Allocate in the same sequence used for the full 110-to-142 second film.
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
            if fam in (1,3) and t>145.74:continue
            if (fam==0 and t>=119.86) or (fam==1 and t<119.48) or (fam==2 and t<119.77) or (fam==3 and t<127.13):continue
            uniform(p,**cam,t=t,H=float(H),birth=tuple(cen),pos=np.float32(0.))
            va.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
        ctx.disable(gl.BLEND)
    return particles
tracer=splinters()

