import sys
sys.path.insert(0,'.')
sys.argv=['camera','-W','384','-s','34.0','40.1']
exec(open('camera.py').read().split('if arg.snap:\n    for tm')[0])
for t in np.arange(38.0,42.,.2):
    tau=shore(t);data=state(tau)
    d=camera(tau,(0.,0.));mat=np.array(d['view']).reshape(3,3).T
    e=surfacing(t,d,data,mat)
    M=np.array(d['view']).reshape(3,3).T
    m=carry(t,data)
    p=(m[:,:3]-e)@M.T
    z=p[:,2:3];xy=p[:,:2]/z*d['fl']*np.array([.5625,-1.])+.5
    good=(z[:,0]>.01)&(xy.min(axis=1)>0)&(xy.max(axis=1)<1)&(m[:,3]>.009)
    mask=good&(np.arange(len(m))<len(grains));mask2=good&~mask
    def field(k):
        return np.round(np.histogram(xy[k,1],bins=4,range=(0,1))[0],2)
    print('%.2f'%t,e.round(1),xy[lead].round(3),round(float(z[lead,0]),2),field(mask),field(mask2))
