exec(open('checks/trace.py').read().split('if __name__')[0])
exec(s[s.index('def knots('):s.index('starttime=min(')])
jitter=lambda t:(0.,0.)
starttime=38.
bs=open('bench.py').read()
exec(bs[:bs.index('def photo(')])
exec('if True:\n'+bs[bs.index('    first=camera'):bs.index('    if starttime<59.21:')])
exec('if True:\n'+bs[bs.index('    sharp='):bs.index("def timepiece")])
def pose(t):
 if t<40.:
    v=shore(t)
    d=camera(v)
    e=surfacing(t,d,state(v),np.array(d['view']).reshape(3,3).T)
 elif t<=48.:
    d=travel21(t);e=d['eye']
 else:
    d=inshore(t);e=d['eye']
 m=np.array(d['view']).reshape(3,3).T
 return np.r_[e,math.asin(-m[2,1]),math.atan2(m[2,0],m[2,2]),math.atan2(m[0,1],m[1,1]),d['fl'],d['focus']]
def lenspath(t):
 a=pose(t)
 return a,((pose(t+.0008)-pose(t-.0008))/.0016)
def facing(u):
 p,y=u[3:5]
 return np.array([np.sin(y)*np.cos(p),-np.sin(p),np.cos(y)*np.cos(p)])
for t in np.arange(38.,52.95,.5):
 u,v=lenspath(t)
 print(round(t,2),u[:6].round(3),'velocity',v[:3].round(2),'forward',round(np.dot(v[:3],facing(u)),3))
xs=[lenspath(t) for t in np.arange(40.,50.,1/30)]
print('minimum forward from 40-50',round(min(np.dot(v[:3],facing(u)) for u,v in xs),4))
print('minimum dx,dz',np.min([v[[0,2]] for u,v in xs],axis=0))
print('peak bank after touchdown',np.degrees(np.max([abs(u[5]) for u,v in xs[66:]])))
from voyage import flight,cen,unit
for t in np.arange(110.,143.,1.):
 d=flight(t,0.,1080)
 print(t,((np.array(d['eye'])-cen)/unit).round(4),np.array(d['view']).reshape(3,3).T[2].round(4))
