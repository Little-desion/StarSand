"""A macro camera moving over eroded grains. Coordinates in grain radii."""
import numpy as np,moderngl as gl
from math import pi,sin,cos,exp,sqrt
from pathlib import Path
from scipy.spatial import ConvexHull
from scipy.interpolate import PchipInterpolator
from .network import s

def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)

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
