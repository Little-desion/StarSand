from .fourth import camera as original
import numpy as np
from scipy.interpolate import PchipInterpolator,CubicHermiteSpline
from math import sin,cos,exp
# eye in mm, focus, pitch, yaw, bank angle and lens in picture heights
keys=[
[2.95,-10.87,15.3,-124.1,66.2,-.149,.092,-.005,1.191],
[3.86,-10.01,12.9,-115.8,49.5,-.114,.092,-.031,1.216],
[4.55,-8.96,11.51,-109.6,33.8,-.081,.09,-.061,1.235],
[5.1,-7.83,9.71,-104.08,24.7,-.075,.077,-.085,1.249],
[5.71,-6.27,7.33,-98.6,17.81,-.041,.059,-.092,1.265],
[6.34,-5.09,5.34,-94.46,13.27,.029,.042,-.068,1.282],
[6.97,-4.36,4.46,-90.4,11.92,.083,.024,-.037,1.29],
[7.55,-3.76,4.23,-87.27,12.3,.104,.011,-.013,1.298],
[8.12,-3.28,4.39,-84.05,15.23,.112,-.002,.012,1.304],
[8.73,-2.51,4.99,-79.8,25.71,.106,-.026,.027,1.303],
[9.52,-1.18,6.11,-70.97,59.63,.081,-.072,.034,1.298],
[10.21,.17,7.37,-60.64,66.25,.076,-.122,.034,1.307],
[10.87,1.06,8.62,-50.7,56.12,.099,-.158,.032,1.321],
[11.37,1.46,9.37,-43.24,47.18,.127,-.19,.027,1.327],
[12.,1.72,10.08,-34.95,39.66,.172,-.223,.022,1.335],
[12.67,1.94,10.26,-26.92,31.378,.226,-.248,.014,1.351],
[13.31,1.77,9.47,-19.93,23.7,.27,-.223,.005,1.362],
[13.89,1.61,7.76,-16.55,18.92,.289,-.198,-.006,1.369],
[14.36,1.13,6.33,-14.95,16.88,.265,-.156,-.022,1.378]]
m=np.array(keys);m[:,4]=np.log(m[:,4])
spline=PchipInterpolator(m[:,0],m[:,1:],axis=0)
def camera(t):
    if t>18.:return crest(t)
    if t>=13.91:return original(t)
    x,y,z,ld,a,b,spin,f=spline(t)
    forward=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(forward,right)
    v=np.array([right*cos(spin)+up*sin(spin),up*cos(spin)-right*sin(spin),forward])
    d=dict(eye=(x,y,z),view=tuple(v.T.ravel()),fl=f,focus=exp(ld))
    if t>12.96:
        o=original(t)
        f=(t-12.96)/.95;f=f*f*(3.-2.*f)
        for k in d:
            r=np.array(d[k])*(1.-f)+f*np.array(o[k])
            d[k]=tuple(r) if r.ndim else float(r)
    return d


from .fourth import path as old
at=np.array(original(18)['eye'])
start=np.r_[at,old(18)[[0,1,2,3,4]]]
pre=np.r_[np.array(original(17.999)['eye']),old(17.999)[[0,1,2,3,4]]]
out=np.array([
 [18.,*start],
 [18.37,-2.37,3.323,-7.06,np.log(8.62),.346,.36,.01,1.445],
 [18.88,-1.01,3.016,-5.89,np.log(9.4),.247,.412,.034,1.363],
 [19.52,2.18,2.58,-3.92,np.log(12.37),.133,.376,.091,1.273],
 [20.18,5.48,2.97,-.69,np.log(15.5),.029,.255,.127,1.183],
 [20.97,8.45,4.96,4.21,np.log(19.38),-.066,.171,.107,1.082],
 [21.85,10.82,9.21,10.4,np.log(27.9),-.088,.209,.038,.984],
 [22.81,12.16,15.4,16.7,np.log(40.),-.112,.266,-.034,.932]])
der=PchipInterpolator(out[:,0],out[:,1:],axis=0)(out[:,0],1)
der[0]=(start-pre)*1000
loft=CubicHermiteSpline(out[:,0],out[:,1:],der,axis=0)
def crest(t):
    x,y,z,ld,a,b,spin,f=loft(t)
    forward=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(forward,right)
    v=np.array([right*cos(spin)+up*sin(spin),up*cos(spin)-right*sin(spin),forward])
    return dict(eye=(x,y,z),view=tuple(v.T.ravel()),fl=f,focus=exp(ld))
def setting(t):
    m=crest(min(22.81,t))
    x,y,z=np.array(m["view"]).reshape(3,3).T@np.array([.157,.092,.9833])
    return np.array([x,y])*m["fl"]/z

