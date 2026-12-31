starttime=91.;endtime=92.
import math,numpy as np,sys
sys.path.insert(0,'.')
from pathlib import Path
from design import *
from scipy.spatial.transform import Rotation
from scipy.interpolate import CubicSpline, CubicHermiteSpline, PchipInterpolator
from scene import level
s=open("camera.py").read()
exec(s[s.index('def smooth('):s.index('def jitter(')])
exec(s[s.index("def shore("):s.index("nearField=sheet()")])
exec(s[s.index('def knots('):s.index('starttime=min(')])
jitter=lambda t:(0.,0.)
exec(open("storm.py").read().split("# Welt")[0])
exec(open('icewind.py').read().split('for idx in np.array_split')[0])
def sample(t):
 tau=shore(t)
 d=camera(tau);p=state(tau)
 e=surfacing(t,d,p,np.array(d['view']).reshape(3,3).T) if 37.82<t<40 else np.array(d['eye'])
 if 40.<=t<=48.:
    d=travel21(t);e=np.array(d['eye'])
 if t<42.46:p=carry(t,p)
 l=np.array(d['view']).reshape(3,3).T@(p[lead,:3]-e)
 return e,p[lead,:3],l[:2]*d['fl']*1080/l[2]
def row(t):
 u=sample(t)
 v=sample(t+.008)
 print('%5.2f %4.2f '%(t,shore(t)),*(z.round(2) for z in u),*(round(np.linalg.norm(y-x)*125,2) for x,y in zip(u,v)))
if __name__=='__main__':
 for t in np.arange(40.,48.,.4):row(t)

