import math
from original import *
from design import camera
from scipy.spatial.transform import Rotation
exec(open('camera.py').read().split('def smooth(a,b,t):')[0][-1:]+'\ndef smooth(a,b,t):'+open('camera.py').read().split('def smooth(a,b,t):')[1].split('def jitter')[0])
exec(open("cross.py").read().split("# Welt")[0])
exec('def shore(t):'+open("camera.py").read().split("def shore(t):")[1].split('def beach')[0])
for t in [39.3,39.9,40.55,41,41.65,42,42.58]:
 u=shore(t)
 d=camera(u)
 e=surfacing(t,d,state(u),np.array(d['view']).reshape(3,3).T)
 m=np.array(d['view']).reshape(3,3).T
 print(t,'eye',e.round(2),'forward',m[2].round(3),'focus',round(d['focus'],2),'ranges',end=' ')
 for y in [-.45,-.15,.0,.12,.28,.42]:
    a=m.T@np.array([0.,y/1.455,1.])
    k=-(e[1]+.245*e[0])/(a[1]+.245*a[0])
    print(round(k,1),end=' ')
 print()
