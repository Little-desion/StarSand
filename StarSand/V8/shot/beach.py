import numpy as np
from scipy.interpolate import CubicSpline
from math import cos,sin
# metres across the water, altitude, metres downbeach, pitch, yaw, bank, lens
legs=np.array([
 [38.,-36.,73.,-97.,.41,.52,.32,1.],
 [39.9,-28.,49.,-51.,.64,.43,.107,.964],
 [40.91,-24.,33.,-27.,.872,.391,-.127,.993],
 [42.,-13.,21.,-11.,1.038,.347,-.204,1.021],
 [43.09,-4.1,14.21,1.44,1.153,.279,-.213,1.078],
 [44.29,2.29,10.2,8.86,1.295,.156,-.159,1.192],
 [45.46,4.28,8.39,12.03,1.361,.087,-.044,1.249],
 [46.89,4.68,7.61,12.92,1.464,.035,-.024,1.284],
 [48.16,4.92,7.38,13.37,1.53,-.005,-.004,1.289],
 [49.,5.281,7.23,13.71,1.532,-.05,.004,1.289]])
route=CubicSpline(legs[:,0],legs[:,1:],axis=0)
def camera(t):
    x,y,z,a,b,spin,f=route(t)
    forward=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(forward,right)
    v=np.array([right*cos(spin)+up*sin(spin),up*cos(spin)-right*sin(spin),forward])
    return dict(eye=(x,y,z),view=tuple(v.T.ravel()),fl=f)



