exec(open('checks/trace.py').read().split('if __name__')[0])
exec(s[s.index('def knots('):s.index('starttime=min(')])
jitter=lambda t:(0.,0.)
starttime=96.
bs=open('bench.py').read()
exec(bs[:bs.index('def photo(')])
exec('if True:\n'+bs[bs.index('    first=camera'):bs.index('    if starttime<59.21:')])
exec('if True:\n'+bs[bs.index('    sharp='):bs.index("def timepiece")])
def pose(t):
 if t<=43.:
    v=shore(t)
    d=camera(v)
    e=surfacing(t,d,state(v),np.array(d['view']).reshape(3,3).T)
 else:
    d=inshore(t);e=d['eye']
 m=np.array(d['view']).reshape(3,3).T
 return np.r_[e,math.asin(-m[2,1]),math.atan2(m[2,0],m[2,2]),math.atan2(m[0,1],m[1,1]),d['fl'],d['focus']]
for t in [39.98,40.,40.1,40.3,40.8,41.6,42,43,48,48.2,48.5,48.85,49,49.4]:
 print(t,pose(t).round(4), 'dv',((pose(t+.001)-pose(t))/.001).round(3) if t<43 or t>=48. else '-')
