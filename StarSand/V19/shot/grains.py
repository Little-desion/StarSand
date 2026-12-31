"""World-space mineral bed. Units are millimetres. No camera-dependent growth."""
import numpy as np,cv2
from pathlib import Path
from scipy.spatial import cKDTree,ConvexHull
def unit(x):
    return x/np.maximum(1.e-10,np.linalg.norm(x,axis=-1,keepdims=True))
def rock(n,rng):
    phase=np.arange(n)*2.39996323
    l=(np.arange(n)+.5)*2/n-1
    u=np.stack([np.sqrt(1.-l*l)*np.cos(phase),l,np.sqrt(1.-l*l)*np.sin(phase)],axis=1)
    idx=ConvexHull(u).simplices.copy()
    f=u[idx];flip=(np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])*f[:,0]).sum(1)<0
    idx[flip]=idx[flip,::-1]
    count=rng.integers(8,23)
    proj=unit(rng.normal(size=(count,3)))
    # Broken, then lightly abraded surfaces
    radial=1./np.maximum(.906,((u@proj.T)*rng.uniform(.89,1.6,count)).max(axis=1))
    w=np.zeros(n)
    for k,h in [(2.3,.243),(6.5,.089),(16.,.037),(41.,.013)]:
        w+=h*np.sin(u@(rng.normal(size=(3,7))*k)+rng.uniform(0,6.28,7)).mean(axis=1)
    pos=u*(.095+radial+w)[:,None]
    pos-=.5*(pos.min(axis=0)+pos.max(axis=0))
    pos=pos/np.std(pos)*.54
    norm=np.zeros_like(pos)
    f=pos[idx];no=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])
    for j in range(3):np.add.at(norm,idx[:,j],no)
    return np.column_stack([pos,unit(norm),np.zeros((n,2))]).astype('f4'),idx.astype('u4')
def scallop():
    w,h=690,303
    a,r=np.meshgrid(np.linspace(-1.34,1.34,w),np.linspace(.001,1.,h))
    def xyz(a,r):
        k=35.*(a-.424)+.58*np.sin(4.6*a+2.)+.23*np.sin(a*9.)+.22*np.sin(24.*r+a*4)
        bump=(.5+.5*np.cos(k))**.57
        small=.048*np.sin(157.*a+4*r)+.02*np.sin(303.*a+11*r)
        rings=.048*np.sin(181.*r+.41*np.sin(k)+np.sin(a*14.))+.016*np.sin(499.*r+a*5.)
        edge=1.6*np.cos(a*2.1)+.87*np.sin(a*6.93)+.19*np.cos(a*17.5)-.57*np.exp(-((a-.161)/.023)**2)-.29*np.exp(-((a-.618)/.045)**2)
        rad=r*(20.+edge+.79*bump+.15*np.sin(106.*a)+.066*np.sin(215.*a)+.037*np.sin(373.*a))
        x=rad*np.sin(a)*1.16;z=-rad*np.cos(a)
        y=-1.62+7.68*(np.abs(np.sin(3.1415926*r**1.23))**.85)*np.cos(a*1.14)+(.89*bump+small+rings)*r**.47
        y+=r*(4.89*np.cos(a*1.44)+.57*np.sin(3.*a)+.48*np.sin(5*a))
        return np.stack((x,y,z),axis=-1)
    pivot=xyz(.424,1.)
    p=xyz(a,r)-pivot+np.array([-.65,3.47,.6])
    pr,pa=np.gradient(p,axis=(0,1))
    n=unit(np.cross(pa,pr))
    idx=np.arange(w*h).reshape(h,w)[:-1,:-1].ravel()[:,None]
    return np.concatenate([p,n,r[...,None],a[...,None]],axis=2).astype('f4'),(idx+[0,1,w,w,1,1+w]).astype('u4')
def bed():
    file=Path('assets/strand.npy')
    if file.is_file():return np.load(file)
    rng=np.random.default_rng(27458)
    # Variable radii, Poisson-like relaxation. The bed extends beyond the edge
    # of the frame as the waterline retreats. No circular transition region.
    pitch=.381
    pts=np.mgrid[-252:252,-292:221].reshape(2,-1).T
    pts=(pts+rng.random(pts.shape)-.5)*pitch
    rad=np.clip(rng.lognormal(-1.66,.24,len(pts)),.076,.299)
    for j in range(6):
        pp=cKDTree(pts).query_pairs(.58,output_type='ndarray')
        a,b=pp.T
        d=pts[a]-pts[b];r=np.linalg.norm(d,axis=1)
        size=rad[a]+rad[b]
        v=.57*d*np.maximum(0.,size*.923/(r+.0001)-1.)[:,None]
        np.add.at(pts,a,v*(rad[b]/size)[:,None]);np.add.at(pts,b,-v*(rad[a]/size)[:,None])
    groups=[]
    for rank in [0,1,2]:
        if rank==0:
            coords=pts; rr=rad; shift=0.
        elif rank==1:
            coords=pts+np.array([.151,-.185]);rr=rad*rng.uniform(.62,1.16,len(rad));shift=-.176
        else:
            ind=(np.abs(pts[:,0])<36.)&(np.abs(pts[:,1])<30.)
            coords=pts[ind].repeat(2,axis=0)+rng.uniform(-.23,.23,(ind.sum()*2,2))
            rr=rad[ind].repeat(2)*rng.uniform(.14,.51,len(coords));shift=.033
        n=len(coords);x,z=coords.T
        y=-.026*z+.28*np.sin(.13*x+.37*z)*np.cos(.175*x-.043*z)+.11*np.sin(.718*x+.63*z+.031*x*z)
        y+=.062*np.sin(2.33*x-.512*z)*np.sin(1.04*z+.72*x)+.036*np.cos(3.*z+x)
        y+=rng.uniform(-.080,.064,n)+shift
        seed=rng.random((n,4))
        groups.append(np.column_stack((x,y,z,rr,seed)))
    arr=np.vstack(groups).astype('f4')
    np.save(file,arr)
    return arr
if __name__=='__main__':print(bed().shape,scallop()[0].shape)
