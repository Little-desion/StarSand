import numpy as np
from math import sin,cos,exp
from scipy.interpolate import PchipInterpolator
# seconds, focus distance (mm), pitch, yaw, roll, focal length, fixation x/y/z
marks=np.array([
 [5.1,331.,.49,.008,-.023,.988,48.,10.,-128.],
 [6.0,297.,.372,.009,-.031,.995,44.,8.,-110.],
 [7.35,205.,.128,.017,-.024,1.037,32.,6.,-64.],
 [8.4,156.,.102,.028,-.007,1.06,20.,3.6,-32.],
 [9.22,121.,.155,.016,.017,1.113,6.,2.43,-12.],
 [10.47,83.,.296,-.071,.045,1.19,-6.8,1.8,1.],
 [11.6,54.,.426,-.191,.052,1.26,-8.,2.11,4.24],
 [12.67,32.,.42,-.245,.028,1.32,-5.16,2.52,3.],
 [13.9,18.8,.296,-.198,-.006,1.37,-1.92,2.28,1.14],
 [15.13,14.1,.189,-.047,-.039,1.395,-.67,1.84,.62],
 [15.94,12.18,.197,.063,-.04,1.427,-.45,1.41,.53],
 [16.48,10.7,.24,.139,-.029,1.452,-.41,.787,.47],
 [17.15,9.55,.295,.235,-.008,1.46,-.28,.491,.39],
 [18.3,8.61,.372,.331,.008,1.462,.01,.283,.32]])
marks[:,1]=np.log(marks[:,1])
path=PchipInterpolator(marks[:,0],marks[:,1:],axis=0)
def camera(t):
    logd,a,y,b,f,x,h,z=path(t)
    d=exp(logd)
    forward=np.array([sin(y)*cos(a),-sin(a),cos(y)*cos(a)])
    right=np.array([cos(y),0.,-sin(y)])
    up=np.cross(forward,right)
    view=np.array([right*cos(b)+up*sin(b),up*cos(b)-right*sin(b),forward])
    eye=np.array([x,h,z])-forward*d
    return dict(eye=tuple(eye),view=tuple(view.T.flatten()),fl=f,focus=d)
