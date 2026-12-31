"""Continuity at the change of units, then the one turn back toward the remnants."""
import sys
sys.path.insert(0,'.')
from home import lens,head,previous,flight
from scipy.spatial.transform import Rotation
import numpy as np
from pathlib import Path
t=np.arange(142*30,180*30).astype(float)/30.
A=[];M=[]
for u in t:
    e,m,f=lens(u)
    M.append(m)
    p=m@(head(u)-e)
    h=m@(-e)
    assert p[2]>0
    px,py=f*p[:2]/p[2]*[.5625,-1]+.5
    sx,sy=(f*h[:2]/h[2]*[.5625,-1]+.5) if h[2]>0 else [np.nan,np.nan]
    A.append([u,*e,f,np.linalg.norm(e),px,py,sx,sy])
A=np.array(A)
m=np.array(M)
diff=m[1:]@np.transpose(m[:-1],(0,2,1))
w=np.degrees(Rotation.from_matrix(diff).as_rotvec())*30
W=np.vstack([w,w[-1]])
v=np.gradient(A[:,5])*30
np.savetxt('reviews/arc.csv',np.column_stack([A,W,v]),fmt='%.7f',delimiter=',',header='s,camera_x,camera_y,camera_z,focal,radial_distance,dust_x,dust_y,star_x,star_y,pitch_rate,yaw_rate,roll_rate,radial_speed')
for lo,hi in [(142,145.17),(145.17,152),(152,158.2),(158.2,164),(164,171),(171,179.2),(179.2,180)]:
    selected=(t>=lo)&(t<hi)
    turn=np.linalg.norm(W[selected],axis=1)
    pointing=A[selected,6:8]
    print(lo,hi,'Dust x,y',pointing.min(axis=0).round(3),pointing.max(axis=0).round(3),'radial velocity',np.quantile(v[selected],[0,1]).round(3),'peak angle speed',round(float(turn.max()),3))
assert np.min(v[:37*30])>0.
assert np.all((A[:21*30,6:8]>.19)&(A[:21*30,6:8]<.825))
for u in [141.99996,142.00004]:
    a,b=previous(u,0.,1080),flight(u,.0,1080)
    for term in ['eye','fl','view']:
        assert np.max(abs(np.subtract(a[term],b[term])))<.00001
print('Core enters x=0 at',t[np.flatnonzero((t>155.)&(A[:,8]>=0.))[0]])
print('Playback interval',len(A),'frames. End remains on the core.',A[-1,8:10])
