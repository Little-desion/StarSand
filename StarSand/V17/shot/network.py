import numpy as np,moderngl as gl
from pathlib import Path
from scipy.spatial import cKDTree
from math import sin,cos,exp,pi
def s(lo,hi,x):
    v=np.clip((x-lo)/(hi-lo),0.,1.)
    return v*v*(3.-2.*v)
def ramp(x):
    return .5*(x+np.sqrt(x*x+.16))
