# Use the same eroded mesh, colour selection, orientation, thickness and
# light transport as the beach. The submerged courses fill interstices.
from shot.grains import bed
def beyond_bank():
    generator=np.random.default_rng(19054)
    carpet=bed()
    # Extend the same bed across the former world limit. Distances are
    # in millimetres before the rigid change of coordinate system.
    garden=carpet[(carpet[:,0]**2+carpet[:,2]**2)<(1.976*metre)**2].copy()
    u=garden[:,[0,2]].copy()
    radial=np.linalg.norm(u,axis=1)/metre

    garden[:,0]=u[:,0]/metre;garden[:,2]=u[:,1]/metre
    offset=np.arange(len(carpet))[(carpet[:,0]**2+carpet[:,2]**2)<(1.976*metre)**2]
    layer=offset//(504*513)
    garden[:,1]=(generator.uniform(-.052,.055,len(u))+np.where(layer==1,-.206,np.where(layer==2,.001,.0)))/metre
    wx=contactOrigin[0]+u@oRot[0,[0,2]]
    # Sink the edge below the established beach, leaving a rough interlock.
    garden[:,1]-=.085*(1.-np.clip((wx-13.)/8.,.0,1.))**2
    garden[:,1]-=.009*(1.-np.clip((1.95-radial)/.34,.0,1.))
    saved=[]
    for k,pool in enumerate([garden[(radial<.79)],garden[(radial>=.79)&(radial<1.39)],garden[radial>=1.39]]):
        quality=[116,65,27][k]
        for arr in np.array_split(generator.permutation(pool),8):
            v,f=rock(quality,generator)
            data=np.column_stack([arr,np.tile([0.,0.,0.,1.],(len(arr),1))]).astype('f4')
            b,va=pack(v,f,data)
            saved.append((va,len(arr),1))
    # Extra course in the recesses only. The uncovered face keeps real gaps.
    base=garden[(radial<1.7)&(layer==0)].copy()
    base[:,1]-=.037
    base[:,0]+=.016
    base[:,2]+=.014
    base[:,3]*=1.26
    for mat in np.array_split(generator.permutation(base),5):
        verts,faces=rock(18,generator)
        data=np.column_stack([mat,np.tile([0.,0.,0.,1.],(len(mat),1))]).astype('f4')
        b,va=pack(verts,faces,data)
        saved.append((va,len(mat),1))
    # Far outer bank is revealed only on the other side of the bulb.
    rad=np.linalg.norm(carpet[:,[0,2]],axis=1)/metre
    skirt=carpet[(rad>=1.976)&(rad<3.523)].copy()
    skirt[:,[0,2]]/=metre
    skirt[:,1]=generator.uniform(-.016,.006,len(skirt))
    for arr in np.array_split(generator.permutation(skirt),6):
        v,f=rock(14,generator)
        data=np.column_stack([arr,np.tile([0.,0.,0.,1.],(len(arr),1))]).astype('f4')
        b,va=pack(v,f,data)
        saved.append((va,len(arr),3))
    for j in range(9):
        k=1136
        arr=generator.random((k,8))
        arr[:,3]=np.clip(generator.lognormal(-2.078,.362,k),.048,.218)
        arr[:k//3,3]*=.51
        v,f=rock(52,generator)
        data=np.column_stack([arr,np.tile([0.,0.,0.,1.],(k,1))]).astype('f4')
        b,va=pack(v,f,data)
        saved.append((va,k,2))
    return saved
reach=beyond_bank()
def coastpass(t):
    mesh['coastTime'].value=t
    mesh['landing'].value=tuple(oRot.T.ravel())
    mesh['toe'].value=tuple(contactOrigin)
    for va,n,m in reach:
        if m==3 and t<52.91:continue
        mesh['coastMode'].value=m
        va.render(instances=n)
    mesh['coastMode'].value=0
def coastlight(t):
    a=smooth(46.51,48.51,t);k=smooth(48.2,50.44,t)
    centre=np.array([4.,-.3,-4.])*a*(1.-k)+(contactOrigin+.26*metre*oRot[:,1])*k
    mesh['shadowCentre'].value=tuple(centre)

