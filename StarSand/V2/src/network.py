import numpy as np,moderngl as gl
from pathlib import Path
from scipy.spatial import cKDTree
from math import sin,cos,exp,pi
def s(lo,hi,x):
    v=np.clip((x-lo)/(hi-lo),0.,1.)
    return v*v*(3.-2.*v)
def ramp(x):
    return .5*(x+np.sqrt(x*x+.16))
from scipy.interpolate import CubicSpline
# Keep the same luminous speck under the eye through refraction, focus and release.
_t=[6.5,7.45,8.24,9.36,10.50,11.26,12.22,13.56,14.8,16.16,17.11,18.15]
_track=CubicSpline(_t,[[.041,.046],[.079,.041],[.088,.059],[-.028,.046],[-.063,-.017],
              [-.032,.042],[.094,.148],[.189,.082],[.038,-.077],[-.126,.036],[-.024,.152],[.182,.061]],bc_type='natural')
def anchor(t):
    return _track(t)
def camera(t):
    rel=t-10.6
    z=-2.08+2.43*rel-.71*ramp(rel+2.)+.73*ramp(2.)+1.74*ramp(rel-.7)+3.3*ramp(rel-2.42)
    center=np.array([-.16-.16*sin(t*1.78)+.09*s(9.41,11.6,t),.81+.11*cos(t*2.01)-.51*s(9.7,11.4,t),z])
    zhero=.0+2.68*ramp(rel-.14)+1.16*ramp(rel-1.2)+3.26*ramp(rel-2.29)
    hero=np.array([.0,.0,zhero])
    dist=zhero-z
    S=.65+.35*s(9.21,11.1,t)
    roll=-.81+1.63*s(7.27,11.52,t)-1.04*s(11.38,14.7,t)
    right=np.array([cos(roll),sin(roll),0.])
    up=np.array([-sin(roll),cos(roll),0.])
    focal=1.14-.27*s(7.4,10.1,t)+.38*s(10.55,11.54,t)-.45*s(11.94,13.97,t)
    tx,ty=anchor(t)

    e = center +(hero-center)*S
    fwd=np.array([(e[0]-center[0])/dist,(e[1]-center[1])/dist,1.])
    fwd-=S*(tx*right+ty*up)/focal
    fwd/=np.linalg.norm(fwd)
    right=np.cross(up,fwd);right/=np.linalg.norm(right)
    up=np.cross(fwd,right)
    mat=np.array([right,up,fwd]).T
    if t>10.65:
        hero[0]+=.37*s(10.65,15.3,t)*sin((t-11.14)*1.27)
        hero[1]+=.14*s(10.65,15.8,t)*sin((t-10.88)*1.49)
    return center,mat,focal,hero
def project(pt,fl):
    return pt[...,:2]*fl/np.maximum(.04,pt[...,2:3])
def spr(t):
    center,m,fl,hero=camera(t)
    v=(hero-center)@m
    size=(.142+.154*s(9.5,11.01,t))*(1.-.779*s(11.14,13.37,t))*(1.-.41*s(13.4,17.93,t))
    p=anchor(t)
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
        v=(pos-center)@m
        shift=anchor(t)-project(v[self.id0],fl)
        v[:,:2]+=v[:,2:3]*shift/fl
        return v,fl
    def draw(self,t,out,dust):
        ctx=self.ctx
        v,fl=self.xyz(t)
        n=len(v)
        z=v[:,2]
        b=s(11.12,13.42,t+self.seeds[:,0]*.77-z*.022)
        radius=(.166-.079*self.kind)*(.74+.38*self.seeds[:,0])*(1.-.947*b)*(1.-s(13.,14.4,t))
        tint=(1.-self.kind)*.42+.47*self.seeds[:,1]+.05
        em=np.zeros(n)
        radius[self.id0]=spr(t)[2]*v[self.id0,2]/fl
        em[self.id0]=1.
        visible=(z>radius*.28)&(z<22)&(np.abs(v[:,0])<z*.91/fl+radius)&(np.abs(v[:,1])<z*.53/fl+radius)
        away=(1.-s(.02,.99,np.linalg.norm(v[:,:2],axis=1)/np.maximum(z,.06)))*s(10.82,11.92,t)*(1.-s(.48,2.14,z))
        away[self.id0]=0
        radius*=(1.-away)*s(.1,.93,z)
        visible&=(radius>.002)
        out.use();ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
        if t<13.48:
            left,right=self.idx.T
            vis=(z[left]>.07)&(z[right]>.07)&(np.minimum(z[left],z[right])<15.)
            w=(1.-.5*(b[left]+b[right]))*(1.-np.maximum(away[left],away[right]))
            special=(left==self.id0)|(right==self.id0)
            w*=s(.17,.75,np.minimum(z[left],z[right]))
            w[special]*=1.-s(10.42,10.96,t)
            vis&=w>.022
            array=np.column_stack([v[left],v[right],w*.010,w,self.seeds[left,2]])
            self.bond.render(array[vis],t=t,focal=fl)
        dust.use(2)
        self.atom.render(np.column_stack([v,radius,tint,em])[visible],t=t,focal=fl,dust=2,key=tuple(v[self.id0]))
        ctx.disable(gl.DEPTH_TEST)
