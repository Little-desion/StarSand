from pathlib import Path
import numpy as np
from math import exp,pi,sin,cos
from src.network import Batch,s
import moderngl as gl
class Blast:
    def __init__(self,ctx):
        self.ctx=ctx
        self.batch=Batch(ctx,'motes',('seg','paint'),60000,'4f 4f')
        rng=np.random.default_rng(278)
        n=31400
        self.seed=rng.random((8,n))
        angle=rng.uniform(-np.pi,np.pi,n)
        z=rng.uniform(-1.,1.,n)
        self.unit=np.column_stack([np.cos(angle),np.sin(angle)])*(1.-z*z)[:,None]**.5
        self.bands=.72+.12*np.sin(29.*angle+.6*np.sin(17.*angle))+.071*np.cos(11*angle)+.29*np.sin(17.*angle)**12
        self.z=z
    def jet(self,t,target,frame):
        ctx=self.ctx
        u=t-3.
        if u<=0:return
        a,b,c,d,e,f,g,h=self.seed
        pulse=s(.012,.22,u)*(1.-s(2.09,4.43,u))
        if pulse<=0:return
        def xyz(u):
            r=.06+.54*(.17+.84*c**.76)*self.bands*max(.01,u)**.786
            return self.unit*(r/np.maximum(.3,1.-r*self.z*.63))[:,None]+np.array(frame)
        x=xyz(u);y=xyz(max(.01,u-.052))
        r=.00067+.00163*b**6+.0037*d**18
        val=(.053+.79*a**4)*(.41+.6*e)*pulse*(.27+.73*np.sin(h*7.+u*1.601)**2)
        col=np.where((f>.34)[:,None],[1.83,.71,.175],[.47,.84,1.28])*val[:,None]
        target.use();ctx.enable(gl.BLEND);ctx.blend_func=(gl.ONE,gl.ONE)
        self.batch.render(np.column_stack([y,x,col,r]))
        ctx.disable(gl.BLEND)
