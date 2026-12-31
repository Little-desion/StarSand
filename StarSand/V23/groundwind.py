def gust21():
    """A final breath from the ridge. Parabolic hops through the shallow focal plane.
    All fragments are instances of the same eroded quartz as the beach. Their
    paths continue underneath the sand at both ends, with no edge mask."""
    from scene import level
    breezeR=np.random.default_rng(41139)
    bc=2540
    rand=breezeR.uniform
    toss=breezeR.random((bc,12))
    toss[:,8:]=Rotation.random(bc,random_state=breezeR).as_quat()
    toss[:,3]=.010+.047*rand(size=bc)**2.44
    toss[:,7]=breezeR.choice(grains[:,7],bc)
    foot=rand(-10.8,4.7,bc)
    vx=rand(2.87,5.97,bc)
    vz=rand(.13,1.21,bc)*vx
    pitch=breezeR.uniform(.58,1.35,bc)
    loft=.47+.80*rand(size=bc)**1.74
    first=rand(3.26,19.36,bc)
    # A broad stream low across the foot of the ridge, pulled out by faster flecks.
    age=41.08+rand(size=bc)**1.95*4.98 + .151*(first-4)+.13*np.sin(foot)
    tilt=rand(-.16,.15,bc)
    def spray(t):
        life=(t-age)/pitch
        s=np.where(life<0.,life,np.where(life<1.,life,np.minimum(1.48,1.+.71*(life-1.))))
        q=toss.copy()
        x=first+vx*pitch*(s-.5)
        z=foot+vz*pitch*(s-.5)
        h=loft*np.where(life<=1.,4.*life*(1.-life),2.41*(life-1.)*(1.54-life))
        q[:,:3]=np.stack([x,level(x,z)+.081+h+tilt,z],axis=1)
        q[:,3]*=np.clip((h+.18)/.26,0.,1.)
        return q
    breezes=[]
    for row in np.array_split(breezeR.permutation(bc),8):
        v,f=rock(54,breezeR)
        bf,va=pack(v,f,toss[row]);breezes.append((bf,va,len(row),row))


    return spray,breezes
spray,breezes=gust21()
