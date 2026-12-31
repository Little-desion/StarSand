import numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.ndimage import gaussian_filter1d
from math import sin,cos
from scene import load
static,grains,sim=load()
lead=1230
duration=8.5
mapping=PchipInterpolator([0,1.55,3.28,4.76,6.1,7.6,8.5],[1.013,1.507,1.944,2.508,3.094,3.773,4.609])
def timing(t):
    return np.clip(mapping(t)*60,0,599)
keys=np.array([
# time  distance   downward angle   yaw   roll    lens    u     v
[0.,   9.24, .342,-.193, .028, 1.418,.419,.343],
[1.08,  7.69, .411,-.17, .020, 1.433,.447,.487],
[1.64,  7.35, .292,-.134,-.003, 1.447,.486,.598],
[2.51,  6.57, .101,-.047,-.023, 1.465,.516,.484],
[3.55,  6.15,.046,.072,-.022, 1.475,.493,.437],
[4.82,  5.97, .281,.199,-.017, 1.48,.474,.574],
[5.72,  5.81, .487,.254,-.024, 1.474,.528,.556],
[6.87,  5.71, .673,.301,.007, 1.465,.609,.487],
[7.76,  5.65, .773,.279,.017, 1.458,.592,.54],
[8.77,  5.57, .828,.213,.02, 1.451,.566,.567],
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

