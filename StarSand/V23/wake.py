"""Turbulent sheet, accelerated particles and wind blown around the focal stream."""
def swarms():
    rnd=np.random.default_rng(83751)
    bins=[]
    for which,n in [(0,68150),(1,169320),(2,131100),(3,149703),(4,178400)]:
        u0=(143.43,144.62,144.83,144.04,154.4)[which]
        u1=(151.51,159.35,161.73,165.81,171.04)[which]
        # Never renumber an adjacent volume when rendering a time range.
        pos=rnd.random((n,8),dtype=np.float32)
        if startT>u1 or endT<u0:continue
        shader=fs('wake.vert').replace('FAMILY',str(which)).replace('//LAW',fs('clock.glsl'))
        p=ctx.program(vertex_shader=shader,fragment_shader=fs('ember.frag'))
        v=ctx.vertex_array(p,[(ctx.buffer(pos),'4f 4f /i','home','vary')])
        bins.append((u0,u1,p,v,n))
    def ashflow(t,d,buf):
        buf.use()
        ctx.enable(gl.BLEND)
        ctx.blend_func=gl.ONE,gl.ONE
        for u0,u1,p,v,n in bins:
            if t<=u0 or t>=u1:continue
            uniform(p,**d,H=float(H),birth=tuple(cen),t=t)
            v.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
        ctx.disable(gl.BLEND)
    return ashflow
ashflow=swarms()

