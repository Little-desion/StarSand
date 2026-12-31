import numpy as np
from shot.lens import setting
from shot.network import s
from math import pi,sin,cos
from scipy.interpolate import PchipInterpolator
# X,Y: projected young Sun. Observer pitch, optical rotation, distance, projection.
path=np.array([
    [19.0,-.28,.28,.091,-.10,7.96,1.01],
    [20.4,.11,.117,.105,-.131,7.66,.98],
    [21.1,-.031,.033,.142,-.115,7.33,.94],
    [22.1,-.10,.013,.253,-.061,6.82,.915],
    [23.5,-.139,.025,.46,.14,6.19,.925],
    [24.74,-.183,.093,.507,.231,5.83,.932],
    [26.12,-.266,.177,.381,.204,5.52,.95],
    [27.4,-.384,.212,.262,.138,5.19,.97],
    [28.42,-.492,.225,.234,.082,4.87,.985],
    [30.2,-.646,.28,.186,.041,4.43,1.]])
travel=PchipInterpolator(path[:,0],path[:,1:],axis=0)
def camera(t):
    q=travel(np.clip(t,path[0,0],path[-1,0]))
    q[:2]+=(setting(t)-q[:2])*(1.-s(20.96,22.64,t))
    return tuple(q[:2]),tuple(q[2:])

# Projection of an approaching sphere. The upper limb flattens into the next shot.
arrival=PchipInterpolator([23.98,24.56,25.32,26.21,27.16,27.87,28.42,29.15,30.2,31.03,31.63,32.32],[
 [1.086,-.188,.043,1.136],[.834,-.139,.076,1.058],[.587,-.103,.132,.959],
 [.359,-.057,.206,.801],[.215,-.046,.315,.661],[.159,-.098,.423,.523],
 [.124,-.237,.586,.39],[.092,-.636,.927,.275],[.046,-1.675,1.943,.094],[.017,-3.1,3.33,-.072],[0.,-4.87,5.09,-.246],[0.,-7.07,7.3,-.43]],axis=0)


