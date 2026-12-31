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
# Local XZ plane turns around the core in the part after impact.
knots=[
 [anchor,*flat(anchor)],
 [111.34,.28,1.633,-.637,.058,-1.315,-.761,-.303,1.045],
 [112.45,.215,2.724,-.467,-.063,-1.189,-.466,-.412,1.061],
 [113.8,-.314,3.981,-.547,-.216,-.826,-.205,-.462,1.128],
 [115.17,-1.201,4.316,-1.14,-.333,-.372,-.06,-.312,1.199],
 [116.91,-2.45,3.376,-2.038,-.203,-.111,.021,-.163,1.228],
 [118.83,-2.512,1.738,-2.909,.126,-.042,.016,.012,1.218],
 [120.3,-1.585,.61,-3.018,.164,.026,.014,.118,1.182],
 [121.53,-.532,.137,-2.167,.09,.06,.004,.166,1.126],
 [122.43,-.091,.036,-1.24,.026,.035,.0,.134,1.042],
 [123.31,.073,.021,-.733,.003,.017,.002,.049,.949],
 [124.46,.122,-.026,-.517,-.015,-.009,.002,-.048,.998],
 [125.68,.083,-.055,-.427,-.005,-.012,.013,-.123,1.122],
 [126.65,.008,-.037,-.355,.003,.006,.01,-.071,1.184],
 [127.29,-.014,.003,-.313,.011,.011,.001,.054,1.098],
 [128.22,-.007,.032,-.269,.063,.006,-.052,.187,.957],
 [129.22,.0,.034,-.223,.153,.031,-.124,.248,.907],
 [130.66,.0,.025,-.212,.166,.056,-.156,.143,.932],
 [132.39,.0,.009,-.197,.172,.041,-.133,.042,1.042],
 [133.65,.0,-.011,-.188,.144,.017,-.116,-.145,1.11],
 [134.97,.0,-.026,-.151,.113,.012,-.116,-.352,1.094],
 [136.31,.0,-.032,-.116,.078,.018,-.143,-.192,.993],
 [137.51,.0,-.016,-.095,.043,.012,-.168,-.062,.942],
 [138.76,.0,.004,-.124,.011,.029,-.227,.084,.954],
 [140.03,.0,.028,-.182,-.009,.015,-.318,.169,.985],
 [141.21,.0,.016,-.291,-.042,-.013,-.515,.097,.928],
 [142.41,.0,-.023,-.516,-.127,-.096,-.962,-.051,.861],
 [143.04,.0,-.061,-.714,-.154,-.176,-1.33,-.116,.842]]
passage=rail(knots,(flat(anchor+.0005)-flat(anchor-.0005))/.001)
phase=CubicSpline([125.,126.2,127.7,129.,131.51,134.45,135.92,137.25,139.91,142.5],[0.,.016,.193,.563,1.728,3.41,4.119,4.531,4.774,4.866],bc_type=((1,0.),(1,.031)))
def orbit(t):
    a=phase(max(t,125.))
    return np.array([[cos(a),0.,-sin(a)],[0.,1.,0.],[sin(a),0.,cos(a)]])
def flight(t,sub,H):
    if t<=anchor:
        d=project(follow(t),sub,H)
        return d
    q=passage(t)
    f=unitv(q[3:6]-q[:3])
    r=unitv(np.eye(3)[0]-f[0]*f)
    y=unitv(np.cross(np.eye(3)[1],f))
    r=unitv(r+ease(115.52,120.91,t)*(y-r))
    u=np.cross(f,r)
    a=q[6]-1.124*ease(127.43,132.08,t)*(1.-ease(133.16,137.31,t))
    m=np.array([r*cos(a)+u*sin(a),u*cos(a)-r*sin(a),f])@orbit(t).T
    m[:2]+=m[2]*np.array([[sub],[(2*sub+.5)%1.-.5]])/(q[7]*H)
    e=cen+unit*(orbit(t)@q[:3])
    return dict(eye=tuple(e),view=tuple(m.T.ravel()),fl=q[7],focus=np.linalg.norm(q[3:6]-q[:3])*unit)
if __name__=='__main__':
 print(flat(anchor))
 for t in np.arange(110.,143.,.5):
    d=flight(t,.0,1080)
    print(round(t,3),np.round((np.array(d['eye'])-cen)/unit,3),np.round(np.array(d['view']).reshape(3,3).T[2],3))

