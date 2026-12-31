from pathlib import Path
import sys, math
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shot.lens import camera

def D(t):
    b=np.clip((t+1.89)/4.65,0.,1.)
    return 5.67-.562*t-.079*t*t+.45*(1.-b*b*(3.-2.*b))
def R(t):
    u=np.maximum(0,t-2.94)
    return .959+.68*u+.079*u*u
def C(t):
    return D(t)/R(t)
def eye(t):return np.array(camera(t)['eye'])
def direction(t):return np.asarray(camera(t)['view']).reshape(3,3).T[-1]
print('time  center distance (stellar radii)  diameter as fraction of screen height')
for t in (0,.5,1,1.5,2,2.5,2.8,3):
    print('%5.2f  %8.3f  %8.3f'%(t,D(t),2*1.365/np.sqrt(D(t)**2-1.)))
a=np.arange(0.,6.,1./30.)
print('Star scene - decreasing normalized distance, error count',int(np.sum(np.diff(C(a))>=0)))
from scipy.optimize import brentq
print('Centerline meets ideal shell at %.3f seconds, dense leading knots can arrive earlier'%brentq(lambda x:C(x)-1,3.,5.4))
print('Ocean track - dot product of camera velocity in mm/s with optical axis')
rows=[]
for t in np.arange(3.14,18.,1./30.):
    v=(eye(t+.001)-eye(t-.001))/.002
    forward=direction(t)
    speed=np.dot(v,forward)
    rows.append([t,*eye(t),*v,speed])
rows=np.array(rows)
print('seconds  min axial speed  median axial speed  mean z speed  height range')
for l,h in [(3.14,5.1),(5.1,6.34),(6.34,7.75),(7.75,8.5),(8.5,9.8),(9.8,11.8),(11.8,13.9),(13.9,16.1),(16.1,18.)]:
    s=rows[(rows[:,0]>=l)&(rows[:,0]<h)]
    print('%5.2f-%5.2f  %7.3f  %7.3f  %7.3f   %5.2f-%5.2f'%(l,h,np.min(s[:,-1]),np.median(s[:,-1]),np.mean(s[:,-2]),np.min(s[:,2]),np.max(s[:,2])))
np.savetxt('checks/axis.tsv',rows,fmt='%.5f',header='t x y z vx vy vz v_forward')
