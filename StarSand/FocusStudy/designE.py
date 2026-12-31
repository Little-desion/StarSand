import numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.ndimage import gaussian_filter1d
from math import sin,cos
from scene import load
static,grains,sim=load()
lead=1252
duration=8.5
mapping=PchipInterpolator([0,1.55,3.28,4.76,6.1,7.6,8.5],[1.529,2.043,2.598,3.16,3.72,4.68,5.54])
def timing(t):
    return np.clip(mapping(t)*60,0,599)
keys=np.array([
# time  distance   downward angle   yaw   roll    lens    u     v
[0.,   8.95, .368,-.163, .047, 1.418,.457,.334],
[1.08,  7.43, .396,-.155, .028, 1.433,.467,.452],
[1.64,  6.89, .315,-.146,.004, 1.447,.498,.588],
[2.51,  6.24, .132,-.089,-.016, 1.465,.521,.516],
[3.35,  5.92, .011,.022,-.012, 1.475,.498,.445],
[4.62,  5.68, .243,.271,.006, 1.48,.455,.537],
[5.72,  5.47, .497,.461,.019, 1.474,.495,.589],
[6.87,  5.35, .646,.566,.018, 1.465,.594,.506],
[7.76,  5.28, .724,.601,.013, 1.458,.584,.538],
[8.77,  5.21, .782,.628,.006, 1.451,.541,.565],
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

