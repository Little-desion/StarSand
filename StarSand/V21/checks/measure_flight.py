exec(open('checks/profile.py').read().split('for t in np.arange')[0])
for t in np.arange(37.85,42.31,.27):
    tau=shore(t);data=state(tau)
    d=camera(tau,(0.,0.));mat=np.array(d['view']).reshape(3,3).T
    e=surfacing(t,d,data,mat);M=np.array(d['view']).reshape(3,3).T
    m=carry(t,data);p=(m[:,:3]-e)@M.T
    z=p[:,2];xy=p[:,:2]/z[:,None]*d['fl']*np.array([.5625,-1.])+.5
    r=m[:,3]*1080*d['fl']/z
    k=(z>.01)&(xy.min(axis=1)>.02)&(xy.max(axis=1)<.98)&(r>8)
    if t>38.2 and t<38.45 or t>39.62 and t<39.91:
        print('view',M.round(2),'fl',d['fl'])
    print('%.2f'%t,'eye',e.round(2),'lead',xy[lead].round(2),round(r[lead]),'partner',xy[1251].round(2),round(r[1251]),'n',sum(k))
