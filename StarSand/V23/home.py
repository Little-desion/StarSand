"""Flight of an element through the front, overtake and look back.
Coordinates in initial stellar radii. Axes tied to the outgoing flow."""
import numpy as np
from math import sin,cos,sqrt,atan2
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
from voyage import flight as previous,cen,unit,unitv
from steer import ease
direction=.206
T=np.array([[cos(direction),0.,sin(direction)],[.0,1.,.0],[-sin(direction),0.,cos(direction)]])
def distance(t):
    u=min(t,146.)
    h=.136+.021*max(.0,u-133.72)**1.632-.011*max(.0,u-139.7)**1.48
    s=max(.0,t-146.)
    return h+.1277*s+.0243*(sqrt(1.+s*s)-1.)+.012*max(.0,s-1.)**1.29
def head(t): 
    h=distance(t)
    a=.028*sin(h*13.47-.61*(t-134.))*(1.-ease(143.01,146.94,t))
    return np.array([h*cos(a),.009,h*sin(a)])
def old(u):
    f=previous(u,0.,1080)
    eye=T@((np.array(f['eye'])-cen)/unit)
    frame=np.array(f['view']).reshape(3,3).T@T.T
    return np.r_[eye-head(u),atan2(frame[2,0],-frame[2,1]),np.arcsin(frame[2,2]),atan2(frame[0,2],frame[1,2]),f['fl']]
# The star slips out of view as the stream catches the camera. After the
# passage we take the high side of the current and turn with it only once.
startAt=142.
trace=np.array([
[142.,*old(142.)],
[143.,-.111,.326,-.019,.015,.008,.171,1.176],
[144.31,-.131,.305,-.015,.139,.013,.104,1.163],
[145.68,-.169,.262,-.009,.403,-.008,.041,1.141],
[147.29,-.218,.204,.016,.786,-.021,-.034,1.07],
[148.83,-.248,.126,.034,1.096,-.068,-.095,1.008],
[150.38,-.241,.071,.041,1.288,-.086,-.105,.964],
[151.64,-.222,.054,.038,1.351,-.137,-.071,.944],
[152.54,-.194,.076,.031,1.256,-.175,-.031,.936],
[153.48,-.146,.143,.018,.936,-.152,.034,.917],
[154.51,-.038,.216,.011,.319,-.065,.086,.899],
[155.5,.113,.245,.029,-.314,-.046,.101,.908],
[156.66,.296,.224,.074,-.887,-.088,.069,.929],
[157.71,.479,.154,.114,-1.256,-.099,.012,.954],
[158.72,.688,.089,.179,-1.433,-.105,-.048,.982],
[160.03,1.014,.026,.251,-1.542,-.099,-.063,1.013],
[161.47,1.437,-.066,.352,-1.586,-.071,-.036,1.041],
[163.,2.05,-.122,.483,-1.594,-.079,-.018,1.073],
[164.61,3.054,-.179,.716,-1.6,-.103,-.009,1.099],
[166.,4.472,-.327,.969,-1.612,-.117,-.001,1.134],
[168.,8.195,-.925,1.798,-1.649,-.135,.023,1.175],
[170.,15.02,-2.384,4.711,-1.688,-.205,.043,1.212],
[172.21,26.218,-4.616,9.12,-1.72,-.266,.048,1.251],
[174.45,39.148,-7.10,12.67,-1.73,-.256,.017,1.304],
[176.56,55.664,-8.,13.1,-1.698,-.215,-.008,1.345],
[178.72,73.04,-7.42,11.61,-1.661,-.141,-.021,1.362],
[180.28,77.23,-7.2,11.23,-1.655,-.13,-.023,1.367]])
arc=CubicSpline(trace[:,0],trace[:,1:],axis=0,bc_type=((1,(old(142.0002)-old(141.9998))/.0004),'natural'))
def lens(t):
    q=arc(t)
    e=q[:3]+head(t)
    u,v,b,f=q[3:]
    side=np.array([cos(u),sin(u),.0])
    front=np.array([sin(u)*cos(v),-cos(u)*cos(v),sin(v)])
    up=np.cross(front,side)
    matrix=np.array([side*cos(b)+up*sin(b),up*cos(b)-side*sin(b),front])
    # Final sightline lands on the die without any independent counter-turn.
    k=ease(164.0,169.6,t)
    if k>0.:
        # Climb away from the near row of contacts as it comes into view.
        theta=.349*ease(164.,170.27,t)*(1.-.87*ease(170.4,179.8,t))
        sideward=.168*ease(164.4,171.12,t)*(1.-.948*ease(171.5,179.8,t))
        x,y,z=e
        x,z=x*cos(theta)-z*sin(theta),x*sin(theta)+z*cos(theta)
        x,y=x*cos(sideward)+y*sin(sideward),-x*sin(sideward)+y*cos(sideward)
        e=np.array([x,y,z])
        a=unitv(-e)
        front=unitv(front*(1.-k)+a*k)
        side=unitv(np.cross(np.array([.0,.0,1.]),front))
        up=np.cross(front,side)
        matrix=np.array([side*cos(b)+up*sin(b),up*cos(b)-side*sin(b),front])
    return e,matrix,f
def flight(t,sub,H):
    if t<=142.:return previous(t,sub,H)
    e,m,f=lens(t)
    m=m@T
    m[:2]+=m[2]*np.array([[sub],[(2*sub+.5)%1.-.5]])/(f*H)
    return dict(eye=tuple(cen+unit*(T.T@e)),view=tuple(m.T.ravel()),fl=f,focus=unit*np.linalg.norm(e-head(t)))
def sample(a,b,c):
    for t in np.arange(a,b,c):
        e,m,f=lens(t)
        def project(p):
            q=m@(p-e)
            return (f*q[:2]/q[2]*np.array([.5625,-1.])+.5).round(3) if q[2]>0 else ['--']
        print(t,e.round(3),'head',project(head(t)),'star',project(np.zeros(3)),'d',round(np.linalg.norm(e),2))
if __name__=='__main__':sample(142.,181.,1.)

