import numpy as np
from pathlib import Path
class Stream:
    def __init__(self,ctx,gl,size,spray):
        self.ctx=ctx; self.gl=gl;self.size=size
        self.p=ctx.program(vertex_shader=Path('shot/embers.vert').read_text().replace('//TRAJECTORY',Path('shot/flight.glsl').read_text()),fragment_shader=Path('shot/embers.frag').read_text())
        quad=ctx.buffer(np.array([[0,-1],[1,-1],[0,1],[1,1]],'f'))
        rng=np.random.default_rng(777)
        # Jetted plumes split unevenly into much smaller, luminous fibres.
        sets=[]
        for i in range(267):
            n=rng.integers(26,111)
            phi=rng.uniform(-np.pi,np.pi) if i>88 else rng.normal(rng.choice([.73,2.11,-2.39,-.89]),.23)
            a=rng.normal(phi,rng.uniform(.006,.071),n)
            speed=(.029+.391*rng.uniform()**1.24)*rng.uniform(.56,1.31,n)
            delay=rng.uniform(3.02,3.63)+rng.uniform(-.09,.098,n)
            power=rng.uniform(.22,.91)*rng.uniform(.76,1.25,n)
            attrs=rng.random((n,8))
            attrs[:,1]=np.clip(rng.random()+.31*(attrs[:,1]-.5),.0,1.)
            sets.append(np.column_stack([attrs,speed,a,power,delay]))
        plume=np.vstack(sets)
        self.streaks=[]
        for data in [plume,np.column_stack([spray,np.zeros((len(spray),4))])]:
            mesh=ctx.vertex_array(self.p,[(quad,'2f','quad'),(ctx.buffer(data.astype('f4')),'4f 4f 4f /i','hub','seed','lane')])
            self.streaks.append((mesh,len(data)))
    def draw(self,target,tm,d):
        gl=self.gl;ctx=self.ctx
        target.use()
        ctx.enable(gl.BLEND)
        ctx.blend_func=(gl.ONE,gl.ONE)
        for k,v in dict(**d,t=tm,res=self.size).items():
            if k in self.p:self.p[k].value=v
        for idx,(mesh,n) in enumerate(self.streaks):
            self.p['sparks'].value=idx==0
            mesh.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
        ctx.disable(gl.BLEND)

