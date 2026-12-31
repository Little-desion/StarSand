from .fourth import camera as original
import numpy as np
from scipy.interpolate import PchipInterpolator,CubicHermiteSpline
from math import sin,cos,exp
# eye in mm, focus, pitch, yaw, bank angle and lens in picture heights
keys=[
[2.95,-14.2,14.1,-110.,51.,-.182,.048,-.008,1.12],
[4.3,-13.,12.1,-105.,33.2,-.138,.067,-.047,1.14],
[5.1,-11.,9.7,-101.,24.,-.10,.072,-.116,1.191],
[5.71,-8.7,7.42,-97.,17.62,-.036,.067,-.136,1.24],
[6.34,-5.7,5.04,-93.66,12.34,.044,.031,-.091,1.286],
[6.97,-2.9,3.81,-90.,11.28,.086,.016,-.037,1.29],
[7.56,-.94,3.91,-86.8,13.14,.082,.019,-.003,1.28],
[8.12,.87,4.89,-83.6,18.13,.089,.018,.031,1.263],
[8.73,2.74,7.17,-80.5,32.7,.121,-.016,.057,1.22],
[9.52,3.81,12.62,-76.4,63.1,.167,-.069,.069,1.183],
[10.21,2.83,19.91,-70.86,74.3,.258,-.114,.057,1.188],
[10.87,1.66,25.08,-61.,67.78,.353,-.15,.051,1.216],
[11.32,1.27,25.761,-50.71,60.9,.407,-.171,.049,1.24],
[11.64,1.3,24.1,-43.2,53.,.427,-.193,.051,1.26],
[12.16,1.54,19.37,-33.61,41.,.43,-.226,.047,1.29]]
m=np.array(keys);m[:,4]=np.log(m[:,4])
spline=PchipInterpolator(m[:,0],m[:,1:],axis=0)
def camera(t):
    if t>=11.6:return original(t)
    x,y,z,ld,a,b,spin,f=spline(t)
    forward=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(forward,right)
    v=np.array([right*cos(spin)+up*sin(spin),up*cos(spin)-right*sin(spin),forward])
    d=dict(eye=(x,y,z),view=tuple(v.T.ravel()),fl=f,focus=exp(ld))
    if t>10.52:
        o=original(t)
        f=(t-10.52)/1.08;f=f*f*(3.-2.*f)
        for k in d:
            r=np.array(d[k])*(1.-f)+f*np.array(o[k])
            d[k]=tuple(r) if r.ndim else float(r)
    return d
