import numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.ndimage import gaussian_filter1d
from math import sin,cos
from scene import load
static,grains,sim=load()
lead=1252
# Neighbouring grains use the same mineral palette. Preserve every position, size and the tracked instance exactly.
grains[[1241,1271,1269,1270,1251,1273,779],7]=[.26,.671,.395,.319,.199,.274,.329]
duration=8.5
mapping=PchipInterpolator([0,1.55,3.28,4.76,6.1,7.6,8.5],[1.529,2.043,2.598,3.116,3.63,4.79,6.08])
def timing(t):
    return np.clip(mapping(t)*60,0,599)
keys=np.array([
# time  distance   downward angle   yaw   roll    lens    u     v
[0.,   8.52, .168,-.126, .048, 1.41,.49,.389],
[1.08,  7.15, .227,-.126, .022, 1.422,.484,.511],
[1.64,  6.67, .237,-.116,.006, 1.444,.511,.591],
[2.51,  6.06, .057,-.119,-.018, 1.461,.528,.506],
[3.35,  5.85,-.021,.021,-.021, 1.479,.493,.446],
[4.62,  5.58, .302,.398,-.018, 1.485,.414,.552],
[5.72,  5.31, .625,.721,.004, 1.479,.485,.604],
[6.87,  5.13, .741,.829,.018, 1.461,.617,.523],
[7.76,  5.02, .799,.898,.016, 1.448,.613,.53],
[8.77,  4.99, .826,.93,.012, 1.433,.599,.541],
])
cam=CubicSpline(keys[:,0],keys[:,1:])
pts=sim[:,lead,:3]
grid=np.linspace(-.4,9.2,1153)
positions=CubicSpline(np.arange(len(pts)),pts)(timing(grid))
sm=CubicSpline(grid,gaussian_filter1d(positions,120*.187,axis=0))
def camera(t,jitter=(.0,.0)):
    distance,a,b,spin,fl,u,v=cam(t)
    forward=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(forward,right)
    m=np.array([right*cos(spin)+up*sin(spin),up*cos(spin)-right*sin(spin),forward])
    offset=np.array([(u-.5)*16/9/fl,(.5-v)/fl,1.])*distance
    eye=sm(t)-m.T@offset
    m[0]+=m[2]*jitter[0]/fl
    m[1]+=m[2]*jitter[1]/fl
    return dict(eye=tuple(eye),view=tuple(m.T.ravel()),fl=fl,focus=distance-.055)
def state(t):
    n=timing(t)
    i=int(n);a=n-i
    v=(1.-a)*sim[i]+a*sim[i+1]
    return np.column_stack((v[:,:3],grains[:,3:],v[:,4:])).astype('f4')
def project(t):
    c=camera(t)
    M=np.array(c['view']).reshape(3,3).T
    p=state(t)[lead]
    x,y,z=M@(p[:3]-np.array(c['eye']))
    k=c['fl']/z
    return np.array([.5+.5625*x*k,.5-y*k,p[3]*k])
if __name__=='__main__':
    for t in np.arange(0,8.6,.5):print(t,project(t).round(3))

