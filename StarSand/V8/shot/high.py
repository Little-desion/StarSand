import numpy as np
from scipy.interpolate import CubicSpline
from math import cos,sin
# km E, elevation, km N relative to the summit. pitch positive down.
legs=np.array([
 [28.28,-27.,14.74,-15.65,.43,1.114,-.057,1.29],
 [29.26,-21.44,11.85,-11.84,.376,1.131,-.029,1.21],
 [30.18,-14.832,8.46,-8.28,.281,1.096,.057,1.151],
 [31.13,-9.2,6.74,-5.37,.111,1.142,.135,1.132],
 [32.16,-6.21,6.139,-4.04,-.234,1.159,.09,1.113],
 [33.1,-4.67,6.887,-3.427,-.386,1.147,-.054,1.074],
 [34.08,-3.676,7.912,-3.063,-.151,1.035,-.127,1.067],
 [35.07,-2.532,8.198,-2.474,.002,.859,-.092,1.164],
 [36.37,-1.277,8.244,-1.539,-.083,.734,.01,1.216],
 [37.57,-.482,8.729,-.774,.016,.486,.126,1.042],
 [38.23,-.108,8.949,-.168,.29,.398,.201,.923],
 [38.95,.327,8.903,.755,.523,.541,.229,.883],
 [40.,1.51,7.85,2.39,.639,.46,.024,.882],
 [41.09,2.48,6.87,4.07,.813,.38,-.143,.914],
 [42.06,2.912,6.67,5.31,.938,.328,-.192,.98]])
route=CubicSpline(legs[:,0],legs[:,1:],axis=0)
def camera(t):
    x,y,z,a,b,spin,f=route(t)
    forward=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(forward,right)
    v=np.array([right*cos(spin)+up*sin(spin),up*cos(spin)-right*sin(spin),forward])
    return dict(eye=(x,y,z),view=tuple(v.T.ravel()),fl=f)

