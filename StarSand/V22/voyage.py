"""The aisle, reconstruction planes and shock front share one spatial frame.
Distances inside the calculation are normalized to the stellar cutaway."""
import numpy as np, math
from steer import project,rail,ease
from copper import follow
from scipy.interpolate import CubicSpline
from math import sin,cos
cen=np.array([.0,24.,102.])
unit=17.5
def unitv(v):
    return v/np.linalg.norm(v)
def flat(t):
    q=follow(t)
    d=project(q)
    m=np.array(d['view']).reshape(3,3).T
    p=(q[:3]-cen)/unit
    front=m[2]
    right=unitv(np.eye(3)[0]-front*front[0])
    up=np.cross(front,right)
    a=math.atan2(m[0]@up,m[0]@right)
    return np.r_[p,p+front*q[7]/unit,a,q[6]]
anchor=110.42
# A single axis above the same reconstruction. Allow the light of the aisle
# to finish its roll, square off, then stay on the line of collapse. Only the
# material breaking out gives the dolly any sideways movement.
knots=[
 [anchor,*flat(anchor)],
 [111.21,.281,1.562,-.679,.221,-1.391,-.542,-.392,1.053],
 [112.43,.204,2.693,-.324,.091,-1.087,-.129,-.246,1.128],
 [113.74,.082,3.49,-.081,.012,-.794,.02,-.107,1.171],
 [115.3,.009,3.827,.009,-.009,-.181,.019,-.024,1.201],
 [117.6,0.,3.637,0.,0.,0.,0.,0.,1.218],
 [119.48,0.,3.014,0.,0.,0.,0.,0.,1.224],
 [121.19,0.,2.016,0.,0.,0.,0.,0.,1.223],
 [122.77,.004,1.285,.001,.004,0.,.001,0.,1.214],
 [124.56,.007,.879,.002,.007,0.,.002,0.,1.2],
 [126.28,.009,.694,.003,.009,0.,.003,0.,1.197],
 [127.06,.009,.648,.003,.009,0.,.003,0.,1.197],
 [128.47,.011,.619,.006,.011,0.,.006,0.,1.197],
 [130.02,.018,.608,.007,.018,0.,.007,0.,1.197],
 [132.57,.033,.588,.01,.033,0.,.01,0.,1.197],
 [134.45,.061,.553,.016,.061,0.,.016,0.,1.197],
 [135.93,.106,.508,.025,.106,0.,.025,0.,1.197],
 [137.44,.178,.453,.041,.178,0.,.041,0.,1.193],
 [138.88,.284,.401,.062,.284,0.,.062,0.,1.188],
 [140.46,.441,.366,.093,.441,0.,.093,0.,1.18],
 [142.15,.659,.341,.139,.659,0.,.139,0.,1.178],
 [143.7,.887,.329,.19,.887,0.,.19,0.,1.178]]
passage=rail(knots,(flat(anchor+.0005)-flat(anchor-.0005))/.001)
def flight(t,sub,H):
    if t<=anchor:return project(follow(t),sub,H)
    q=passage(t)
    f=unitv(q[3:6]-q[:3])
    r=unitv(np.eye(3)[0]-f[0]*f)
    u=np.cross(f,r)
    a=q[6]
    m=np.array([r*cos(a)+u*sin(a),u*cos(a)-r*sin(a),f])
    m[:2]+=m[2]*np.array([[sub],[(2*sub+.5)%1.-.5]])/(q[7]*H)
    e=cen+unit*q[:3]
    return dict(eye=tuple(e),view=tuple(m.T.ravel()),fl=q[7],focus=np.linalg.norm(q[3:6]-q[:3])*unit)
if __name__=='__main__':
 print(flat(anchor))
 for t in np.arange(110.,143.,.5):
    d=flight(t,.0,1080)
    print(round(t,3),np.round((np.array(d['eye'])-cen)/unit,3),np.round(np.array(d['view']).reshape(3,3).T[2],3))

