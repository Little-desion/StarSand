import numpy as np
import original,design
from pathlib import Path
times=np.arange(255)/30.
def sample(fn,t):
    c=fn.camera(t)
    r=np.asarray(c['view']).reshape(3,3).T
    pitch=np.degrees(np.arcsin(-r[2,1]))
    tvec=r@np.array([.055,1,0])
    plane=.5+c['fl']*tvec[2]/tvec[1]
    u,v,rad=fn.project(t)
    return [*c['eye'],pitch,plane,u,v,rad]
def calc(fn):
    a=np.array([sample(fn,t) for t in times])
    pitch=a[:,3]
    horizon=a[:,4]
    y=a[:,1]
    print(fn.__name__)
    print('Height extrema',[(round(float(times[i]),2),round(float(y[i]),3)) for i in range(1,254) if (y[i]-y[i-1])*(y[i+1]-y[i])<0])
    print('Tilt turning points',[(round(float(times[i]),2),round(float(pitch[i]),2)) for i in range(1,254) if (pitch[i]-pitch[i-1])*(pitch[i+1]-pitch[i])<0])
    print('Tilt speed, deg/s', round(float(np.abs(np.diff(pitch)*30).max()),2),'height increases',np.sum(np.diff(y)>0))
    print('1.5s to 3.3s change in projected sea plane, % height',round(float(100*(horizon[99]-horizon[45])),2))
    print('Z reversals',np.sum(np.diff(a[:,2])<0))
    print('extent uv',a[:,5:7].min(axis=0).round(3),a[:,5:7].max(axis=0).round(3))
    return a
old=calc(original)
new=calc(design)
assert np.all(np.diff(new[:,3])>=-1e-8)
assert np.all(np.diff(new[:,1])<=1e-8)
assert np.all(np.diff(new[:,2])>=0)
assert all(np.array_equal(original.state(t),design.state(t)) for t in times)
np.savetxt('checks/comparison.csv',np.column_stack((times,old,new)),fmt='%.7f',delimiter=',',header=','.join(['seconds']+[ver+'_'+p for ver in ['old','new'] for p in ['x','y','z','pitch','sea_v','grain_u','grain_v','rad']]))

