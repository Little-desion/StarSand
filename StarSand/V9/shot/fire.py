from math import cos,sin
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from .tide import eroded
# Retreat of the last bronze ring through a fixed plane ends above a crucible.
times=np.array([
 [62.6,-.88,3.54,-9.704,.254,.067,.238,1.1],
 [65.42,-.65,3.38,-8.163,.27,.083,.128,1.07],
 [67.25,-.38,3.17,-6.481,.331,.106,-.092,1.16],
 [69.14,-.287,2.66,-4.65,.432,.193,-.165,1.155],
 [70.16,-.122,2.277,-3.661,.465,.239,-.098,1.19],
 [71.76,.236,1.612,-2.18,.493,.133,.052,1.186],
 [72.83,.455,1.098,-1.274,.414,-.072,.119,1.129],
 [73.47,.467,.744,-.65,.302,-.251,.119,1.071],
 [74.36,.197,.394,.351,.239,-.359,.063,1.01]])
path=CubicSpline(times[:,0],times[:,1:],axis=0)
def camera(t):
    x,y,z,a,b,spin,f=path(t)
    ahead=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(ahead,right)
    view=np.array([right*cos(spin)+up*sin(spin),up*cos(spin)-right*sin(spin),ahead])
    return dict(eye=(x,y,z),view=tuple(view.T.ravel()),fl=f)
class Flow:
    def __init__(self,ctx,gl):
        self.ctx=ctx; self.gl=gl
        self.shards=ctx.program(vertex_shader=Path('shot/shard.vert').read_text(),fragment_shader=Path('shot/shard.frag').read_text())
        rng=np.random.default_rng(332)
        self.stone=[]
        for n,s,m,k,groups in [(8520,.004,.026,26,6),(1780,.019,.098,87,11),(168,.086,.143,382,9)]:
            a,b,c,d,e,f,g,h=rng.random((8,n))
            x=.44+rng.normal(0,.356,n)+.283*(a-.44)
            z=1.25+rng.normal(0,.569,n)
            hit=rng.triangular(68.54,71.04,74.31,n)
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

