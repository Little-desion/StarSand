import numpy as np,moderngl as gl
from pathlib import Path
from scipy.spatial import cKDTree
from math import sin,cos,exp,pi
def s(lo,hi,x):
    v=np.clip((x-lo)/(hi-lo),0.,1.)
    return v*v*(3.-2.*v)
def ramp(x):
    return .5*(x+np.sqrt(x*x+.16))
def camera(t):
    rel=t-10.6
    z=-2.08+2.43*rel-.71*ramp(rel+2.)+.73*ramp(2.)+1.74*ramp(rel-.7)+3.3*ramp(rel-2.42)
    center=np.array([-.71+.097*sin(t*2.73)+.38*s(8.74,10.82,t),.68+.29*cos(t*2.16)-.54*s(8.22,10.8,t),z])
    zhero=.0+2.68*ramp(rel-.14)+1.16*ramp(rel-1.2)+3.26*ramp(rel-2.29)
    hero=np.array([.0,.0,zhero])
    dist=zhero-z
    S=s(9.21,11.1,t)
    roll=.074*(t-9.8)+.67*sin(t*1.54-.21)+.83*s(10.,12.9,t)
    right=np.array([cos(roll),sin(roll),0.])
    up=np.array([-sin(roll),cos(roll),0.])
    focal=1.14-.27*s(7.4,10.1,t)+.38*s(10.55,11.54,t)-.45*s(11.94,13.97,t)
    tx=.14*exp(-((t-16.38)/.63)**2)+.181*sin(rel*2.07+.18)*(.56+.49*s(11.52,13.57,t))
    ty=.068*exp(-((t-16.44)/.49)**2)+.082*cos(rel*2.57)+.046
    e = center +(hero-center)*S
    fwd=np.array([(e[0]-center[0])/dist,(e[1]-center[1])/dist,1.])
    fwd-=S*(tx*right+ty*up)/focal
    fwd/=np.linalg.norm(fwd)
    right=np.cross(up,fwd);right/=np.linalg.norm(right)
    up=np.cross(fwd,right)
    mat=np.array([right,up,fwd]).T
    if t>10.65:
        hero[0]+=.68*s(10.65,16.3,t)*sin((t-11.14)*1.71)
        hero[1]+=.27*s(10.65,15.8,t)*sin((t-10.88)*2.41)
    return center,mat,focal,hero
def project(pt,fl):
    return pt[...,:2]*fl/np.maximum(.04,pt[...,2:3])
def spr(t):
    center,m,fl,hero=camera(t)
    v=(hero-center)@m
    size=(.238+.08*s(9.3,10.74,t))*(1.-.78*s(11.,13.24,t))*(1.-.54*s(13.4,17.93,t))
    p=project(v,fl)
    return np.array([p[0],p[1],size*fl/v[2]])
class Batch:
    def __init__(self,ctx,name,layout,n,fmt='3f 3f'):
        vert=Path('src/'+name+'.vert').read_text()
        frag=Path('src/'+name+'.frag').read_text()
        self.p=ctx.program(vertex_shader=vert,fragment_shader=frag)
        self.buf=ctx.buffer(reserve=n*4*16,dynamic=True)
        self.va=ctx.vertex_array(self.p,[(self.buf,fmt+' /i',*layout)])
    def render(self,points,**kw):
        n=len(points)
        if not n:return
        for k,v in kw.items():
            if k in self.p:self.p[k].value=v
        self.buf.write(np.asarray(points,dtype='f4',order='C'))
        self.va.render(mode=gl.TRIANGLE_STRIP,vertices=4,instances=n)
class Atoms:
    def __init__(self,ctx):
        self.atom=Batch(ctx,'atoms',('center','attrs'),10000)
        self.bond=Batch(ctx,'bonds',('start3','end3','parm'),24000,'3f 3f 3f')
        self.ctx=ctx
        # Two offset tetrahedral sublattices. The central site moves independently.
        v=np.mgrid[-4:5,-4:5,-5:9].reshape(3,-1).T
        basis=np.array([[0,0,0],[2,2,0],[0,2,2],[2,0,2]])
        atoms=(v[:,None,:]*4+basis).reshape(-1,3)
        x=np.vstack([atoms,atoms+1])*.758
        x=x[np.linalg.norm(x[:,:2],axis=1)<9.4]
        self.id0=np.argmin(np.linalg.norm(x,axis=1))
        self.points=x
        self.idx=cKDTree(x).query_pairs(1.4,output_type='ndarray')
        self.kind=(x[:,0]/.758).round()%2
        rng=np.random.default_rng(974)
        self.seeds=rng.random((len(x),3))
        self.vel=rng.normal(size=x.shape)
    def xyz(self,t):
        center,m,fl,hero=camera(t)
        pos=self.points.copy()
        k=s(10.85,13.8,t)
        disp=self.vel*(.003+.83*k*k)
        pos+=disp
        pos[self.id0]=hero
        return (pos-center)@m,fl
    def draw(self,t,out,dust):
        ctx=self.ctx
        v,fl=self.xyz(t)
        n=len(v)
        z=v[:,2]
        b=s(11.12,13.42,t+self.seeds[:,0]*.77-z*.022)
        radius=(.245-.093*self.kind)*(1.-.947*b)*(1.-s(13.,14.4,t))
        tint=(1.-self.kind)*.64+.25
        em=np.zeros(n)
        radius[self.id0]=spr(t)[2]*v[self.id0,2]/fl
        em[self.id0]=1.
        visible=(z>radius*.28)&(z<22)&(np.abs(v[:,0])<z*.91/fl+radius)&(np.abs(v[:,1])<z*.53/fl+radius)
        away=(1.-s(.02,.99,np.linalg.norm(v[:,:2],axis=1)/np.maximum(z,.06)))*s(10.82,11.92,t)*(1.-s(.48,2.14,z))
        away[self.id0]=0
        radius*=(1.-away)*s(.1,.93,z)
        visible&=(radius>.003)
        out.use();ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
        if t<13.48:
            left,right=self.idx.T
            vis=(z[left]>.07)&(z[right]>.07)&(visible[left]|visible[right])
            w=(1.-.5*(b[left]+b[right]))*(1.-np.maximum(away[left],away[right]))
            special=(left==self.id0)|(right==self.id0)
            w*=s(.17,.75,np.minimum(z[left],z[right]))
            w[special]*=1.-s(10.42,10.96,t)
            vis&=w>.022
            array=np.column_stack([v[left],v[right],w*.028,w,w])
            self.bond.render(array[vis],t=t,focal=fl)
        dust.use(2)
        self.atom.render(np.column_stack([v,radius,tint,em])[visible],t=t,focal=fl,dust=2)
        ctx.disable(gl.DEPTH_TEST)
