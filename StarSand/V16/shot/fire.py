from math import cos,sin
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from .tide import eroded
class Flow:
    def __init__(self,ctx,gl):
        self.ctx=ctx; self.gl=gl
        self.shards=ctx.program(vertex_shader=Path('shot/shard.vert').read_text(),fragment_shader=Path('shot/shard.frag').read_text())
        rng=np.random.default_rng(593)
        self.stone=[]
        for n,s,m,k,groups in [(12612,.003,.028,26,6),(2873,.012,.072,87,11),(149,.051,.101,382,9)]:
            a,b,c,d,e,f,g,h=rng.random((8,n))
            x=.445+rng.normal(0,.297,n)+.283*(a-.44)
            z=1.25+rng.normal(0,.443,n)
            hit=rng.triangular(68.327,69.918,71.922,n)
            radius=s+(m-s)*a*a
            data=np.column_stack((x,z,hit,radius,e,f,g,h)).astype('f4')
            for item in np.array_split(data,groups):
                vert,ind=eroded(k,rng,3.57)
                va=ctx.vertex_array(self.shards,[(ctx.buffer(vert),'3f 3f','loc','normal'),(ctx.buffer(item),'4f 4f /i','site','seed')],ctx.buffer(ind))
                self.stone.append((va,len(item)))
        self.spray=ctx.program(vertex_shader=Path('shot/sparks.vert').read_text(),fragment_shader=Path('shot/sparks.frag').read_text())
        n=39500
        self.va=ctx.vertex_array(self.spray,[(ctx.buffer(rng.random((n,4)).astype('f4')),'4f /i','p')])
        self.n=n
    def render(self,out,t,U,dust):
        gl=self.gl;out.use()
        for p in [self.shards,self.spray]:
            for k,v in dict(**U,t=t).items():
                if k in p:p[k].value=v
        dust.use(0);self.shards['dust'].value=0
        self.ctx.enable(gl.DEPTH_TEST); self.ctx.depth_func='<'
        for v,n in self.stone:v.render(instances=n)
        self.ctx.enable(gl.BLEND);self.ctx.blend_func=gl.SRC_ALPHA,gl.ONE
        self.va.render(gl.TRIANGLES,vertices=6,instances=self.n)
        self.ctx.disable(gl.BLEND|gl.DEPTH_TEST)


