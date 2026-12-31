"""Continuous world-space dolly. Beach distance in metres, orientation in radians."""
import numpy as np
from math import pi,cos,sin,atan,exp
from scipy.interpolate import PchipInterpolator
# time, focus distance, azimuth, elevation, film roll, lens scale
nodes=np.array([
 [5.4,11.88,.315,.127,-.008,.965],
 [6.85,9.62,.304,.139,-.006,.960],
 [8.63,5.86,.254,.182,.002,.941],
 [9.90,2.66,.158,.251,.013,.935],
 [10.79,1.12,.013,.323,.021,.941],
 [11.72,.342,-.172,.368,.027,.964],
 [12.75,.117,-.381,.382,.031,.986],
 [13.58,.0485,-.469,.393,.026,1.05],
 [14.54,.0175,-.482,.376,.013,1.12],
 [15.65,.00635,-.418,.339,.005,1.19],
 [16.75,.00398,-.316,.312,-.004,1.27],
 [17.95,.00356,-.191,.299,-.023,1.31],
 [18.98,.00387,-.046,.210,-.053,1.29],
 [20.10,.00487,.183,.069,-.095,1.22],
 [21.08,.00673,.364,-.031,-.087,1.15],
 [22.53,.0102,.451,-.081,-.045,1.09],
 [24.5,.018,.473,-.109,.011,1.05]])
nodes[:,1]=np.log(nodes[:,1])
path=PchipInterpolator(nodes[:,0],nodes[:,1:],axis=0)
def camera(t):
    distance,yaw,tilt,b,fl=path(min(24.5,max(5.4,t)))
    d=exp(distance)
    forward=np.array([sin(yaw)*cos(tilt),-sin(tilt),cos(yaw)*cos(tilt)])
    right=np.array([cos(yaw),0.,-sin(yaw)])
    up=np.cross(forward,right)
    tri=np.array([right*cos(b)+up*sin(b),up*cos(b)-right*sin(b),forward])
    return d,tri,fl
sunDir=np.array([.352,.055,1.])
sunDir/=np.linalg.norm(sunDir)
def setting(t):
    d,m,f=camera(t)
    p=m@sunDir
    return p[:2]*f/p[2]

