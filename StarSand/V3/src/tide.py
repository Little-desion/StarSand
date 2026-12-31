"""A macro camera moving over eroded grains. Coordinates in grain radii."""
import numpy as np,moderngl as gl
from math import pi,sin,cos,exp,sqrt
from pathlib import Path
from scipy.spatial import ConvexHull
from scipy.interpolate import PchipInterpolator
from .network import s

def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)

# Cam-to-grain distance, elevation, azimuth, bank, horizontal and vertical framing.
path=np.array([
[1.32,1.23,.014,-.33,-.015,-.012,.006],
[1.86,1.39,.028,-.270,-.021,-.003,.001],
[2.20,1.85,.049,-.209,-.034,-.009,.018],
[2.68,3.20,.11,-.117,-.046,.004,.044],
[3.18,4.86,.243,.028,-.038,.028,-.002],
[3.50,6.26,.292,.161,.008,.049,-.09],
[3.83,8.38,.346,.29,.062,.062,.021],
[4.32,13.92,.37,.498,.088,.049,.05],
[4.88,21.18,.31,.744,.07,-.03,.069],
[5.32,23.82,.22,.937,.015,-.087,.076],
[5.85,20.16,.169,1.158,-.064,-.114,.066],
[6.38,11.84,.21,1.30,-.096,-.064,.05],
[6.94,5.16,.298,1.412,-.081,.022,.028],
[7.34,2.54,.372,1.48,-.042,.067,.036],
[7.81,1.26,.426,1.529,.023,.088,.053],
[8.48,.89,.44,1.552,.045,.095,.06]])
curve=PchipInterpolator(path[:,0],path[:,1:],axis=0)
def wave(t):
    return float(1.65-13.46*(t-6.32))
def camera(t):
    dt=t-3.50
    u=max(0,min(1,dt/.69))
    h=.55-.289*s(3.82,4.2,t)+max(0,-dt)*(3.5-1.75*dt)+u*(1.-u)*2.21+.077*exp(-((dt-.784)/.083)**2)
    dest=np.array([-.52+u*.52-.86*max(0,-dt),h,.0])
    d,e,yaw,b,x,y=curve(np.clip(t,path[0,0],path[-1,0]))
    forward=np.array([sin(yaw)*cos(e),-sin(e),cos(yaw)*cos(e)])
    right=np.array([cos(yaw),0.,-sin(yaw)])
    up=np.cross(forward,right)
    tri=np.array([right*cos(b)+up*sin(b),up*cos(b)-right*sin(b),forward])
    eye=dest-forward*d
    focal=1.48-.36*s(3.65,5.88,t)+.36*s(6.24,8.,t)
    rot=.12+.28*(t-3.11)*(1.-s(3.45,3.81,t))+.54*u
    spin=-.79*min(dt,0.)+.52-.84*u
    return dest,eye,tri,(x,y),focal,d,rot,spin

def eroded(n,rng,amount):
    phase=np.arange(n)*2.39996323
    l=(np.arange(n)+.5)*2/n-1
    u=np.stack([np.sqrt(1.-l*l)*np.cos(phase),l,np.sqrt(1.-l*l)*np.sin(phase)],axis=1)
    idx=ConvexHull(u).simplices.copy()
    f=u[idx];flip=(np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])*f[:,0]).sum(1)<0
    idx[flip]=idx[flip,::-1]
    proj=unit(rng.normal(size=(29,3)))
    radial=1./np.maximum(.965,((u@proj.T)*rng.uniform(.91,1.32,29)).max(axis=1))
    wave=np.zeros(len(u))
    for k,weight in [(2.8,.136),(6.8,.049),(13.,.018),(23.,.015),(54.,.006),(94.,.004)]:
        a=rng.normal(size=(3,9))
        wave+=weight*(np.sin(u@(a*k)+rng.random(9)*6.28)).mean(axis=1)
    pos=u*(.1+radial*.96+amount*wave)[:,None]
    pos+=pos[:,[2,0,1]]*np.array([.074,-.077,.08])
    pos-=.5*(pos.min(axis=0)+pos.max(axis=0))
    norm=np.zeros_like(pos)
    ff=pos[idx];no=np.cross(ff[:,1]-ff[:,0],ff[:,2]-ff[:,0])
    for j in range(3):np.add.at(norm,idx[:,j],no)
    return np.column_stack([pos,unit(norm)]).astype('f4'),idx.astype('u4')
def shellmesh():
    w,h=350,125
    a,r=np.meshgrid(np.linspace(-1.23,1.23,w),np.linspace(.001,1.,h))
    k=a*47.25+.09*np.sin(r*20+a)
    b=(.5+.5*np.cos(k))**.45
    radial=r*(4.58+.57*np.cos(a*2.02)+.162*b)
    X=radial*np.sin(a)
    Z=radial*np.cos(a)-2.59
    Y=1.94*(np.sin(np.pi*r**.94)**.86)*np.cos(a*.98)+.272*b*r**.54+.07*np.cos(2*a)-.5
    # Tilt the open rim towards the camera.
    u=Y*.838-Z*.545;v=Z*.838+Y*.545
    xyz=np.stack([X*.82+v*.572+4.23,u+.32,v*.82-X*.572-6.52],axis=2)
    dy,dx=np.gradient(xyz,axis=(0,1));norm=unit(np.cross(dy,dx))
    ix=np.arange(w*h).reshape(h,w)[:-1,:-1].ravel()[:,None]
    return np.concatenate([xyz,norm,r[:,:,None],a[:,:,None]],axis=2).astype('f4'),(ix+[0,w,1,w,w+1,1]).astype('u4')
class Sand:
    def __init__(self,ctx):
        self.ctx=ctx
        self.sp=ctx.program(vertex_shader=Path('src/grain.vert').read_text(),fragment_shader=Path('src/grain.frag').read_text())
        self.buf=ctx.buffer(reserve=16000*48,dynamic=True)
        self.mesh=[]
        rng=np.random.default_rng(593)
        for n in [24488,183,31]:
            vert,ix=eroded(n,rng,1.55 if n>10000 else 1.4)
            self.mesh.append(ctx.vertex_array(self.sp,[(ctx.buffer(vert),'3f 3f','point','vn'),(self.buf,'4f 4f 4f /i','hub','shape','shade')],index_buffer=ctx.buffer(ix)))
        # Tight packing on an undulating sand bar. Smaller grains fill the hollows.
        a=np.arange(-33,34,1.)
        groups=[]
        for i in range(3):
            x,z=np.meshgrid(a,a)
            x=x.ravel(); z=z.ravel(); n=len(x)
            x+=.5*(z%2)+rng.uniform(-.255,.255,n)+.47*i
            z=z*.855+rng.uniform(-.19,.19,n)+.405*i
            r=rng.uniform(.295,.67,n)*[1.02,1.05,.79][i]
            if i==2:r*=rng.uniform(.2,1,n)
            rad=np.hypot(x,z)
            y=(.31*np.sin(x*.39+z*.77)+.27*np.sin(z*.54-x*.25)+.20*np.cos(z*1.34+.44*x))*s(1.8,6.,rad)
            y+=[-.49,-.80,-.31][i]+rng.uniform(-.176,.166,n)
            y-=.00047*rad**2
            y+=.28*np.exp(-((rad-2.32)*.83)**2)
            y-=.52*(1.-s(.35,1.45,rad))
            side=rng.uniform(.69,1.15,n)
            ax=rng.uniform(0,6.28,n);ay=rng.uniform(0,6.28,n)
            groups.append(np.column_stack([x,y,z,r,side,rng.uniform(.65,1.,n),ax,ay,rng.random((n,3)),np.zeros(n)]))
        # A mix of tiny pale shell splinters and dark, iron-rich grit.
        big=groups[0]
        dusts=np.repeat(big,6,axis=0)
        n=len(dusts)
        q=unit(rng.normal(size=(n,3)))
        q[:,1]=abs(q[:,1]);q=unit(q)
        dusts[:,:3]+=q*dusts[:,3:4]*rng.uniform(.78,.928,(n,1))
        dusts[:,3]*=rng.uniform(.048,.267,n)
        dusts[:,4:7]*=rng.uniform(.72,1.35,(n,3))
        dusts[:,8:11]=rng.random((n,3))
        dusts=dusts[np.linalg.norm(dusts[:,[0,2]],axis=1)<20.]
        groups.append(dusts)
        self.world=np.concatenate(groups)
        shell=shellmesh(); self.sfrag=ctx.program(vertex_shader=Path('src/shell.vert').read_text(),fragment_shader=Path('src/shell.frag').read_text())
        self.shell=ctx.vertex_array(self.sfrag,[(ctx.buffer(shell[0]),'3f 3f 2f','pos','norm','param')],index_buffer=ctx.buffer(shell[1]))
        n=119
        angle=rng.uniform(0,2*pi,n)
        self.bounce=np.column_stack([np.cos(angle),np.sin(angle),rng.uniform(.25,1.,n),rng.random(n)])
        self.air=self.world[rng.integers(0,len(self.world),n)].copy()
        self.air[:,3]*=rng.uniform(.025,.247,n)
    def draw(self,t,out,src,dust):
        dest,eye,tri,frame,fl,d,rot,spin=camera(t)
        ctx=self.ctx;out.use();ctx.front_face='cw'
        ctx.enable(gl.DEPTH_TEST|gl.CULL_FACE);ctx.depth_func='<'
        src.use(1);dust.use(0);p=self.sp
        for key,v in dict(t=t,src=1,dust=0,eye=tuple(eye),fl=fl,frame=tuple(frame),hit=tuple(dest),focus=d,shore=wave(t)).items():
            if key in p:p[key].value=v
        p['view'].write(tri.T.copy().astype('f4'))
        main=np.array([[*dest,.965,1.18,.746,rot,spin,.5,.48,.27,1.]])
        self.buf.write(main.astype('f4'));self.mesh[0].render(instances=1)
        if t>1.65:
            w=self.world
            if 3.5<t<4.95:
                dx,dz,v,u=self.bounce.T
                tau=(t-3.5-.08*u)/(.56+.91*v)
                r=.49+(v*2.86+1.09)*tau
                a=self.air.copy()
                a[:,0]=-.49+dx*r+.6*tau
                a[:,2]=dz*r
                a[:,1]=-.21+(4.+4.*u)*v*tau*(1.-tau)
                a[:,6]+=tau*6.
                w=np.vstack((w,a))
            v=(w[:,:3]-eye)@tri.T
            z=v[:,2]
            ok=(z>.14)&(np.abs(v[:,0])<z*1.11/fl+1.2)&(np.abs(v[:,1])<z*.65/fl+1.2)&(z<d+34.)
            for k,mask in [(1,ok&(abs(z-d)<4.5)&(w[:,3]>.2)),(2,ok&((abs(z-d)>=4.5)|(w[:,3]<=.2)))]:
                if not mask.any():continue
                arr=w[mask];self.buf.write(arr.astype('f4'));self.mesh[k].render(instances=len(arr))
        ctx.disable(gl.CULL_FACE)
        if 1.65<t<7.99:
            p=self.sfrag
            for key,v in dict(dust=0,eye=tuple(eye),fl=fl,frame=tuple(frame)).items():
                if key in p:p[key].value=v
            p['view'].write(tri.T.copy().astype('f4'))
            self.shell.render()
        ctx.disable(gl.DEPTH_TEST);ctx.front_face='ccw'

