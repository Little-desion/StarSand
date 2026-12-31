exec(open('checks/profile.py').read().split('for t in np.arange')[0])
for t in np.arange(38.2,40.81,.2):
    tau=shore(t);data=state(tau)
    d=camera(tau,(0.,0.));mat=np.array(d['view']).reshape(3,3).T
    e=surfacing(t,d,data,mat)
    M=np.array(d['view']).reshape(3,3).T
    m=carry(t,data)
    p=(m[:,:3]-e)@M.T
    z=p[:,2];xy=p[:,:2]/z[:,None]*d['fl']*np.array([.5625,-1.])+.5
    r=m[:,3]*1080*d['fl']/z
    k=(z>.01)&(xy.min(axis=1)>.02)&(xy.max(axis=1)<.98)&(m[:,3]>.009)
    print('%.2f'%t,round(z[lead],2),np.histogram(r[k],[1,4,8,12,18,24,35,45,70,400])[0],np.round(np.quantile(z[k&(r>8)],[.1,.5,.9]),2))
