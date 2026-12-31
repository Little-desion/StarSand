from shot.grains import bed
import numpy as np,subprocess
def level(x,z):
    slope=-.285*x+.16*np.logaddexp(0.,x-4)
    return slope+.11*np.sin(.982*z+.53*x)+.075*np.cos(x*1.95+z*.41)+.05*np.sin(1.8*z-.91*x)
def prepare():
    r=np.random.default_rng(257)
    p=bed(); x,y,z=p[:,:3].T
    radius=p[:,3]
    rank=np.arange(len(p));first=rank<504*513
    inside=(abs(x)<22)&(abs(z)<24)
    y[:]=level(x,z)+np.where(first,0.,np.where(rank<504*513*2,-.219,-.016))+r.uniform(-.061,.054,len(y))
    fixed=p[inside].copy()
    tops=p[inside&first]
    bank=tops[(tops[:,0]>-14)&(tops[:,0]<7)&(abs(tops[:,2])<8)]
    bank=bank[r.random(len(bank))<.51]
    bank[:,1]+=np.clip(r.exponential(.99,len(bank))+.58,.59,3.87)
    # A coarser sheet catches up in the tail of the burst.
    tail=tops[(tops[:,0]<1.82)&(tops[:,0]>-14)&(abs(tops[:,2])<7)]
    tail=tail[r.random(len(tail))<.104]
    tail[:,1]+=r.uniform(5.75,10.84,len(tail))
    grains=np.vstack([bank,tail])
    grains[:,3]=np.clip(r.lognormal(-1.66,.235,len(grains)),.083,.296)
    grains[:,4:]=r.random((len(grains),4))
    stat=fixed[(abs(fixed[:,0])<18)&(abs(fixed[:,2])<12)]
    n=len(grains)
    nfull=n+len(stat)
    phys=np.zeros((nfull,10))
    phys[:,:4]=np.vstack([grains,stat])[:,:4];phys[:,3]*=.912
    phys[:n,4:7]=r.normal([1.14,-.24,-.12],[.66,.23,.61],(n,3))
    phys[n-len(tail):n,4:7]=r.normal([2.88,.16,-.18],[.56,.28,.41],(len(tail),3))
    phys[:n,7:]=r.normal(0.,3.,(n,3))
    np.savetxt('physics.txt',phys,fmt='%.7f',header=f'{n} {nfull}',comments='')
    np.savez('scene.npz',fixed=fixed,grains=grains)
    print(n, 'mobile grains', len(tail),'in second group')
    subprocess.check_call(['./simulate'])
def load():
    data=np.load('scene.npz')
    grains=data['grains']
    m=np.memmap('cache.bin','f4','r',shape=(601,len(grains),8))
    return data['fixed'],grains,m
if __name__=='__main__':prepare()

