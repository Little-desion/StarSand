from design import *
def score(a,b,t):
 sa=np.sin(a);ca=np.cos(a);sb=np.sin(b);cb=np.cos(b)
 m=np.array([[cb,0,-sb],[sa*sb,ca,sa*cb],[ca*sb,-sa,ca*cb]])
 d=cam(t)[0];u=cam(t)[5];v=cam(t)[6];f=cam(t)[4]
 r=state(t)
 delta=(r[:,:3]-r[lead,:3])@m.T
 depth=d+delta[:,2]
 diff=np.sqrt(np.square(delta[:,:2]-delta[:,2:]*np.array([(u-.5)*16/9/f,(.5-v)/f])).sum(axis=1))
 sep=diff/(depth/d*r[lead,3]+r[:,3])
 sep[lead]=100
 sep[(np.abs(delta[:,2])>1.56)]=100
 return round(min(sep),1)
for t in [0.,.65,1.25,1.47,1.68,2.3,3.2,3.83,4.,4.2,4.45,4.6,4.9,5.1,5.35,5.6,5.9,6.5,7.7]:
 print('%4.2f'%t,' '.join('%3.1f'%score(cam(t)[1],b,t) for b in np.arange(-.6,.81,.1)))
print(grains[[1251,1252,1270,1273]])
