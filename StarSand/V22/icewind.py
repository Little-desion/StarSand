"""An ice rosette and an eroded mineral share a rigid centre until the last branch is gone."""
from shot.grains import rock
cloud17=np.random.default_rng(18260)
# Drifting material in front of the crest. These particles follow an oblique wind
# in the landing shot's coordinate system. On descent they embed into the bed.
count17=2752
sg=cloud17.random((count17,12))
g17=sg.copy()
g17[:,0]=-10+sg[:,0]*30
g17[:,1]=-2.04+sg[:,1]*8.3
g17[:,2]=-11.9+sg[:,2]*23.
g17[:,3]=.022+.123*sg[:,3]**3.1
g17[:,8:]=Rotation.random(count17,random_state=cloud17).as_quat()
near17=state(shore(41.93))
# The two returning grains and the rest of the beach use their original tracks once the gust passes.
def carry(t,data):
    e=42.03-t-.36*smooth(40.,41.56,t)
    u=t-40.
    a=data.copy()
    b=g17.copy()
    seed=b[:,4:]
    gust=np.sin(.71*b[:,0]+b[:,2]*.33+.42*u)
    b[:,0]+=u*(1.79+seed[:,0]*1.36+gust*.38)
    b[:,1]+=gust*.687-.041*b[:,0]-(.58+seed[:,1]*1.62)*u-.34*u**2
    b[:,2]-=u*(1.4+1.7*seed[:,2])
    b[:,1]-=max(.0,t-40.2)**2*1.3
    b[:,3]*=np.clip((b[:,1]+1.24+.18*b[:,0])/.82,.0,1.)
    b[:,3]*=1.-smooth(41.87,42.41,t)
    adv=max(0.,e)**1.46
    a[:,:3]+=np.column_stack([-(1.31+(.9*a[:,4]))*adv,
               (.823+.928*a[:,5])*adv+.36*max(.0,e)**2,
               (.34+.439*a[:,6])*adv])
    a[:,0]+=np.sin(e*1.24+6.2*a[:,5])*smooth(.0,2.2,e)*.39
    sel=np.ones(len(a),bool);sel[[lead,1251]]=False
    a[sel,3]*=(.42+.57*a[sel,5])+(1.-(.42+.57*a[sel,5]))*smooth(41.11,42.05,t)
    # Reduce oversize for grains that pass inside the near field, before their contact.
    arm0=np.clip((b[:,2]+12.73-u*1.86)/4.82,.08,1.)
    b[:,3]*=arm0
    a[sel,3]*=.355+.645*smooth(39.43,41.47,t)
    # Let the lee-side stream descend with the camera rather than leak out
    # of the top of the frame. Scale the stagger by seed, not screen-space.
    bow=smooth(38.35,40.19,t)*(1.-smooth(40.21,41.94,t))
    sag=1.6*(1.-smooth(38.47,39.92,t))+.65*smooth(38.47,39.92,t)
    a[:,1]-=1.02*sag*(1.-smooth(40.31,41.97,t))+bow*.71
    a[sel,1]-=bow*(1.09+.69*np.sin(19.5*a[sel,5]+a[sel,7]*12.1))
    a[:,0]+=bow*.21
    # A free arc toward the simulated slope. Release drag before any contact.
    k=smooth(40.,40.68,t)*(1.-smooth(41.07,42.04,t))
    a[[lead,1251],1]+=.46*k
    # Leeward fragments get swept down to the descending surface until
    # their parabolic trajectories meet the mineral shelf.
    b[:,1]-=(.784+1.06*seed[:,1])*smooth(38.19,40.18,t)*(1.-smooth(40.55,41.84,t))
    a[lead,0]+=adv*.694
    a[lead,1]-=adv*.074
    a[1251,0]+=adv*.414
    a[1251,1]+=adv*.154
    # Faster lee-side current, then drag. Near the valley floor the
    # fragments turn across the beach. Retain the two lead trajectories.
    front=1.-smooth(40.17,41.96,t)
    sweep=.57*np.tanh((t-39.87)*2.2)*front
    phase=.79*g17[:,0]+.69*g17[:,2]-4.55*u
    b[:,0]+=sweep*(2.37+1.27*seed[:,3])+.282*np.sin(phase)*front
    b[:,2]-=sweep*(1.4+1.35*seed[:,1])
    b[:,1]+=.347*np.cos(phase)*front-.243*sweep
    b[:,3]*=.88+.146*seed[:,2]
    b[:,3]*=np.clip((b[:,1]+1.26+.18*b[:,0])*1.37,.0,1.)
    return np.vstack([a,b,runout(t)]).astype('f')
exec(Path('saltation.py').read_text())
big17=np.arange(len(grains))
whirl=[]
for idx in np.array_split(cloud17.permutation(count17),9):
   vd,ii=rock(62,cloud17)
   b,va=pack(vd,ii,g17[idx]);whirl.append((b,va,len(idx),idx+len(grains)))

for idx in np.array_split(r20.permutation(n20),9):
   vd,ii=rock(60,r20)
   b,va=pack(vd,ii,mobile20[idx]);whirl.append((b,va,len(idx),idx+len(grains)+count17))
