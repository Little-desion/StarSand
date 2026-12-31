"""Surfaces of revolution with true bevels. All dimensions in stage coordinates."""
import numpy as np
from math import cos,sin,pi,sqrt
TAU=pi*2
class Stage:
 def __init__(self):
    self.parts=[];self.tri=[];self.start=0
 def surface(self,xyz,normal,uv,params):
    m,n=xyz.shape[:2]
    row=np.empty((m,n,12),'f')
    row[:,:,:3]=xyz;row[:,:,3:6]=normal;row[:,:,6:8]=uv;row[:,:,8:]=params
    x=np.arange(m*n).reshape(m,n)[:-1,:-1].ravel()
    self.tri.append((x[:,None]+np.array([0,1,n,1,n+1,n])+self.start).astype('u4').ravel())
    self.start+=m*n;self.parts.append(row.reshape(-1,12))
 def lathe(self,x,z,profile,kind,tag=0,par=0,detail=128,axis=1,angles=(0.,TAU)):
    p=np.array(profile)
    r,y=p.T
    theta=np.linspace(*angles,detail+1)
    # Duplicate profile corners for physically distinct flat side and end normals.
    ids=np.column_stack([np.arange(len(p)-1),np.arange(1,len(p))]).ravel()
    rv=r[ids,None];yv=y[ids,None]
    cs=np.cos(theta);sn=np.sin(theta)
    ar=np.repeat(np.arctan2(-np.diff(r),np.diff(y)),2)[:,None]
    vv=np.dstack([rv*cs+x,yv+0*cs,rv*sn+z])
    nn=np.dstack([np.cos(ar)*cs,np.sin(ar)+0*cs,np.cos(ar)*sn])
    if axis==2:
       vv=vv[:,:,[0,2,1]];nn=nn[:,:,[0,2,1]]
    if axis==0:
       vv=vv[:,:,[1,0,2]];nn=nn[:,:,[1,0,2]]
    self.surface(vv,nn,np.dstack([rv*cs,rv*sn]),[kind,tag,par,x])
 def drum(self,x,z,bottom,top,r,k,tag=0,par=0,n=64,bevel=.012,axis=1):
    a=min(.25*(top-bottom),.17*r,bevel)
    p=[(0,bottom),(r-a,bottom),(r,bottom+a),(r,top-a),(r-a,top),(0,top)]
    self.lathe(x,z,p,k,tag,par,n,axis)
 def band(self,x,z,y,r,thick,high,k,tag=0,n=96,a=0.,b=TAU,par=0.):
    ri=r-thick; r0=max(.002,ri)
    m=min(thick*.24,high*.18,.025)
    begin=y-high*.5;end=begin+high
    p=[(r0,end-m),(r0,begin+m),(r0+m,begin),(r-m,begin),(r,begin+m),(r,end-m),(r-m,end),(r0+m,end),(r0,end-m)]
    self.lathe(x,z,p,k,tag,par,n,1,(a,b))
 def pipe(self,p,r,k,tag=0,par=0,n=18):
    p=np.asarray(p)
    forward=np.gradient(p,axis=0)
    def norm(d):return d/np.maximum(1.e-9,np.linalg.norm(d,axis=-1,keepdims=True))
    tangent=norm(forward)
    axis=[0.,0.,1.] if np.max(abs(tangent[:,2]))<.937 else [1.,0.,0.]
    u=norm(np.cross(axis,tangent));v=np.cross(tangent,u)
    ang=np.linspace(0.,TAU,n+1)[None,:,None]
    normals=np.cos(ang)*u[:,None,:]+np.sin(ang)*v[:,None,:]
    vv=p[:,None,:]+normals*r
    uv=vv[:,:,:2].copy()
    uv[:,:,0]=ang[:,:,0];uv[:,:,1]=np.cumsum(np.linalg.norm(forward,axis=1))[:,None]
    self.surface(vv,normals,uv,[k,tag,par,r])
 def screw(self,x,z,y,r,n,s,k=0,tag=0):
    for a in np.arange(n)*TAU/n:
      self.drum(x+r*cos(a),z+r*sin(a),y,y+.64*s,s,k,tag,n=6,bevel=.009)
 def arrays(self):
    return np.ascontiguousarray(np.vstack(self.parts),'f'),np.concatenate(self.tri)
def profiles():
    from scipy.interpolate import PchipInterpolator
    y=np.array([0.,.043,.093,.173,.37,.513,.617,.674,.778,1.014])
    r=np.array([1.218,1.212,1.193,1.077,.681,.341,.135,.086,.074,.068])
    p=PchipInterpolator(y,r)
    h=np.linspace(0.,1.014,49)
    return p(h),h
def hall():
 s=Stage()
 rng=np.random.default_rng(321)
 # Silver spillway, inlet flange and two columns in front of the growth chamber.
 for sign in [-1,1]:
    al=np.linspace(-1.,4.41,140)
    path=np.array([sign*(1.154+.472*np.exp(-.51*(al-.952)**2)+(.537 if sign<0 else .051)+.114*np.cos(al*1.47))-.21*np.sin(al*1.4),.022+0*al,al]).T
    s.pipe(path,.108,1,n=40)
    s.pipe(path+[.062*sign,.099,0],.011,4,n=12)
    for j in range(7):
      x=sign*(2.014+1.881*(j%3))+.21
      z=5.47+(.18 if sign==1 else 0.)+(j//3)*2.471
      if j==6:x=sign*4.846
      r=[.861,.614,.733,.613,.78,.73,.46][j]
      top=7.+rng.uniform(-1.01,1.)
      s.drum(x,z,-1,top,r,1,tag=j,n=96)
      s.drum(x,z,top,top+.208,r*.8,0,n=48)
      for i in range(15):
        y=(.11+i*.47)
        s.band(x,z,y,r+.061,.067,.126,0,n=64)
        s.band(x,z,y+.068,r+.028,.054,.022,3 if i%3 else 4,n=64)
        if i%3==0:s.screw(x,z,y+.065,r+.038,14,.035,1)
      for a in np.linspace(0.,TAU,17)[:-1]:
        xx=x+cos(a)*(r+.093); zz=z+sin(a)*(r+.093)
        s.drum(xx,zz,.0,top,.035,0,n=12)
      if j in [0,3]:
        for i in range(2):
          b=np.linspace(-1.,20*pi,460)
          tube=np.array([x+(r+.18)*np.cos(b+i*pi),.37+b*.091,z+(r+.18)*np.sin(b+i*pi)]).T
          s.pipe(tube,.063,2 if i else 0,tag=702.,n=15)
    # The rounded shoulder of the deposition rods.
    for j in range(7):
       x=sign*(1.75+j*.585)
       z=8.84+.24*cos(j*1.74)
       b=np.linspace(0,pi,47)
       y=4.14+.63*sin(1.34*j+2.)
       path=np.array([x+.223*np.cos(b),y+.223*np.sin(b),z+0*b]).T
       path=np.vstack([[x+.223,.36,z],path,[x-.223,.36,z]])
       s.pipe(path,.105,6,n=24)
       for off in [-.223,.223]:
          s.drum(x+off,z,-1.,.717,.173,0,n=32)
    # U-bends run toward the furnace behind the towers.
    from scipy.interpolate import CubicSpline
    for j in range(4):
       x=sign*(1.504+.14*j)
       pts=[[x,.07,2.44],[x,.15,3.06],[x,1.04,3.71],[x,4.17,3.88],[x,4.87,4.22],[x,5.052,5.73],[x,5.128,6.66],[x,4.86,7.49],[x,3.38,7.77],[x,.55,7.84]]
       path=CubicSpline(np.arange(len(pts)),pts)(np.linspace(0.,len(pts)-1,187))
       s.pipe(path,.064,0 if j!=2 else 2,tag=718.,n=18)
 # Repeated port structures around the reactor.
 for j in range(3):
    rad=[8.36,10.81,15.72][j]
    for i in range(44):
       phi=i*TAU/44.+.027*j
       x,z=rad*cos(phi),14+rad*sin(phi)
       if abs(x)<5.5 and z<10.:continue
       s.drum(x,z,-1.,15.,.257+.094*(i%2),1,n=12)
       s.drum(x*.979,14+(z-14)*.979,1.5,10.59,.171,0,n=12)
       s.drum(x*.949,14+(z-14)*.949,2.5,9.+1.41*cos(i),.046,4 if i%4 else 3,n=8)
    for y in [1.1,3.77,6.01,9.1,11.17,12.095,15.8]:
       s.band(0,14,y,rad,.462,.581,1,n=110,a=-.51,b=3.66)
       s.band(0,14,y+.263,rad-.442,.113,.048,3 if y==1.1 else 4,n=120,a=-.51,b=3.66)
 # Quartz crucible and the segmented heater.
 for r,y,width,high,k in [(4.95,.29,1.36,1.41,1),(4.191,1.01,.65,.147,0),(4.932,1.04,.481,.256,1),(4.814,1.18,.066,.019,2),(3.731,.69,.3,.574,7),(3.58,.706,.309,.411,3),(3.469,.476,.209,.414,1),(4.37,1.089,.099,.035,3)]:
    s.band(0,14,y,r,width,high,k,n=211)
 s.screw(0,14,1.186,4.674,54,.064)
 for j in range(48):
    a=j*TAU/48
    s.band(0,14,1.,4.521,.477,.305,0,n=6,a=a+.004,b=a+.121)
    s.band(0,14,1.17,4.426,.37,.047,1,n=6,a=a+.008,b=a+.118)
 for j in range(3):
    s.band(0,14,10.47+j*.72,7.452-.8*j,.84,.488,0,n=151)
    s.band(0,14,10.21+j*.72,7.274-.8*j,.484,.033,4,n=151)
 # Animated silicon boule, shoulder, seed holder.
 s.lathe(0,14,[(1.218,0.),(1.218,1.)],10,detail=512)
 s.lathe(0,14,list(zip(*profiles())),11,detail=424)
 for y0,y1,r,k in [(.90,2.71,.068,8),(1.351,1.491,.168,0),(1.46,1.94,.206,1),(1.85,2.19,.284,0),(2.16,10.,.116,0)]:
    s.drum(0,14,y0,y1,r,k,809.,n=72)
 s.band(0,14,1.726,.221,.051,.042,4,809.)
 s.band(0,14,1.761,.226,.051,.019,2,809.)
 # Laser-cut, tight stack sharing the outer envelope with the extracted crystal.
 for i in range(-73,28):
    y=4.88+i*.059
    s.drum(0,14,y-.059,y,1.218,12,float(i),n=298,bevel=.0031)
 from plantcraft import machine
 machine(s)
 return s.arrays()
