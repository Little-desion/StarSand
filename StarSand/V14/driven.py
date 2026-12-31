# Every chip which hangs in the sunlight has a home on the strand.
from scene import level
rngWave=np.random.default_rng(927314)
origin=camera(0.)
Fo=np.array(origin['view']).reshape(3,3).T
Fpos=np.array(origin['eye'])+np.array([-.708,3.95,-1.62])
plans=[]
def settling(row,free):
    m=len(row)
    def u():return rngWave.uniform(size=m)
    def g():return rngWave.normal(size=m)
    coord=(row[:,:3]-Fpos)@Fo.T
    x,y,z=coord.T
    # Ridges of windblown grains. Direction and spin are shared across the crest.
    wave=.87*np.sin(x*.54+.32*z)+.57*np.cos(.77*z-.18*x)+.42*np.sin(x*.26+.91*z)
    R=np.clip((row[:,3]-.035)/.162,0.,1.)
    if free:
        rim=np.clip((5.4+y)/5.4,.0,1.)
        gate=np.clip((np.hypot(x+.76,y-.006)-.25)/3.2,0.,1.)
        amount=gate*(.58+.4*u())
        h=(np.maximum(-1.2,.44+.98*g()+.88*wave+1.11*rim)-y*.54)
        complete=7.31+.155*u()-.08*rim
        carry=1.26+.68*g()+.42*wave
        deep=-1.63+1.48*g()+.73*wave
    else:
        beach=row[:,1]-level(row[:,0],row[:,2])
        exposed=(beach>-.104)&(row[:,3]>.074)&(z>3.3)&(z<26.)
        amount=exposed*(u()<(.315+.036*R))*(.79+.26*u())
        h=1.67*g()+.69*wave+.153*x+1.26-.62*y
        complete=6.84+.67*(u()-.5)+.34*np.sin(.32*x+.41*z)+.08*wave+.22*g()-.19*R
        complete=np.clip(complete,5.46,7.37)
        carry=1.16+.52*wave+1.31*g()
        deep=-2.79+1.62*g()+.44*wave
    ids=np.flatnonzero(amount>0.)
    drift=np.array([carry,h,deep]).T@Fo
    spin=np.array([g()*2.+1.63,g()*.85+.57,g()*2.5-.7]).T
    return ids,drift[ids]*amount[ids,None],spin[ids]*amount[ids,None],complete[ids]
def displace(data,curves,tm,free):
    ix,wind,spin,end=curves
    # Release times vary with local exposure, so the slipstream has no second leading edge.
    n=np.clip((end-tm)/np.maximum(.70,end-5.27),0.,1.72)
    q=np.where(n<=1.,n*n*(2.-n),n)
    data[ix,:3]+=wind*q[:,None]
    if free:
        orient=Rotation.from_rotvec(spin*q[:,None])*Rotation.from_quat(data[ix,8:])
        data[ix,8:]=orient.as_quat()
    else:data[ix,8:]=Rotation.from_rotvec(spin*q[:,None]).as_quat()
    return data
for b,r in duneBuffers:plans.append((b,r,settling(r,False)))
mobileCurve=settling(state(shore(5.42)),True)
def wind(t,data):
    for b,r,curves in plans:
        if curves[0].size:b.write(displace(r.copy(),curves,t,False))
    return displace(data,mobileCurve,t,True)


