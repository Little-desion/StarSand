import numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
class Silica:
    def __init__(self,ctx,gl,size):
        self.c,self.g=ctx,gl
        rng=np.random.default_rng(343)
        b=np.array([[0,0,0],[2,2,0],[2,0,2],[0,2,2]])
        b=np.vstack([b,b+1])
        cells=np.mgrid[-6:7,-6:7,-7:8].reshape(3,-1).T
        v=(cells[:,None]*4+b[None]).reshape(-1,3)*.69
        v=Rotation.from_euler('xyz',[.37,.25,.21]).apply(v)+[.46,.24,18.]
        v=v[(abs(v[:,0])<8.9)&(abs(v[:,1])<7.)&(v[:,2]>1.)&(v[:,2]<38.)&(np.linalg.norm(v[:,:2],axis=1)>.81)]
        tree=cKDTree(v)
        ps=tree.query_pairs(1.25,output_type='ndarray')
        v+=rng.normal(0,.068,v.shape)
        a,z=v[ps[:,0]],v[ps[:,1]]
        mid=.5*(a+z)+rng.normal(0,.066,a.shape)
        def column(pos,w):return np.column_stack([pos,np.full(len(pos),w)])
        def atom(pos,r):return np.c_[column(pos,r),column(pos,rng.uniform(.001,.998,len(pos)))]
        def bond(x,y):
            a=np.c_[column(x,-.012),column(y,rng.random(len(x)))]
            return a[np.linalg.norm((x+y)[:,:2],axis=1)>1.6]
        spots=rng.uniform([-7,-5,1],[7,5,55],(22000,3))
        data=np.vstack([atom(v,.151),atom(mid,.087),bond(a,mid),bond(mid,z),atom(spots,.0)])
        data=data[np.argsort(-data[:,2]-data[:,6])]
        self.p=p=ctx.program(vertex_shader=Path('shot/atoms.vert').read_text(),fragment_shader=Path('shot/atoms.frag').read_text())
        self.va=ctx.vertex_array(p,[(ctx.buffer(data.astype('f4')),'4f 4f /i','ca','cb')])
        self.n=len(data)
        p['H'].value=size[1]
    def render(self,dest,t,dist,ofs):
        p=self.p
        p['t'].value=t;p['dist'].value=dist;p['off'].value=ofs
        dest.use();self.c.enable(self.g.BLEND)
        self.c.blend_func=self.g.ONE,self.g.ONE_MINUS_SRC_ALPHA
        self.va.render(mode=self.g.TRIANGLE_STRIP,vertices=4,instances=self.n)
        self.c.disable(self.g.BLEND)
