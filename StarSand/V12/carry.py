def knots(a,monotone=False):
    b=np.array(a)
    if monotone:return PchipInterpolator(b[:,0],b[:,1:],axis=0)
    return CubicSpline(b[:,0],b[:,1:],axis=0,bc_type="natural")
# Screen destinations are evaluated in camera space. No device motion follows the collisions.
def bend(u,v,r):return np.array([(u-.5)*16./9.,.5-v,r])
def point(p):
    return bend(*p)
flight=knots([[15.,.481,.461,.012],[16.03,.431,.447,.023],[17.34,.390,.536,.034],[18.74,.408,.569,.036],[19.79,.456,.517,.031],[20.67,.493,.469,.028],[21.53,.51,.469,.032],[22.7,.483,.511,.042],[23.38,.444,.557,.052],[24.45,.414,.578,.069],[25.17,.426,.597,.079],[25.92,.453,.624,.083],[26.78,.504,.603,.089],[28.,.546,.57,.098],[29.41,.538,.535,.105],[30.88,.468,.587,.102],[32.66,.409,.682,.102],[34.8,.427,.701,.088],[36.8,.476,.645,.078],[37.74,.479,.598,.074],[38.63,.444,.528,.075],[39.43,.440,.466,.111],[39.99,.446,.407,.266],[40.38,.450,.354,.47],[40.67,.455,.334,.562],[40.88,.4603,.3414,.53],[41.,.465,.347,.4606]])
proto=state(8.7)[lead].copy()
R0=proto[3]
refcam=np.array(camera(8.5)['view']).reshape(3,3).T
anchor=(Rotation.from_matrix(refcam)*Rotation.from_quat(proto[8:]))
batch=groups[-22:-1]
rs=np.random.default_rng(829)
n=280
a0=rs.normal(size=(n,3))
a0/=np.linalg.norm(a0,axis=1)[:,None]
rad=rs.uniform(1.14,5.3,n)
spare=rs.uniform(size=(n,4))
smalls=rs.uniform(.023,.155,n)**1.3
def make_chips(t,hero,theta):
    s0=(.4+smooth(15.45,16.52,t)*.6)*(1.-smooth(23.27,25.59,t))
    leaping=smooth(36.87,39.1,t)*(1.-smooth(40.,41.61,t))
    a=Rotation.from_rotvec([.171*t,.331*t,-.195*t]).apply(a0)
    x=a*rad[:,None]
    sz=smalls.copy()*s0
    opening=smooth(17.15,23.85,t)
    x*=.655+14.7*opening**2
    x[:,2]*=.43
    x[:,1]+=x[:,0]*.255*opening
    x[:,0]*=1.+.81*opening
    sz*=1.+8.4*opening**2
    if t>=35:
        k=spare[:,3]
        v=np.maximum(0.,(t-36.48-k*1.85))
        x=a0*rad[:,None]*(.54+1.38*v[:,None]**1.68)
        x[:,1]+=(.69-v*.8)*v-v*v*(.47+k*.62)
        x[:,2]*=.51
        sz=smalls*(1.5+spare[:,1]*4.78)*np.clip(v*3.,0,1)*(1.-smooth(40.,41.75,t))
    return x,sz
def treat(t,hero,rot,chips=False):
    f=1.455
    P=hero.copy()
    step=jitter(t)
    P[:2]+=step
    z=R0*f/P[2]
    origin=np.array([P[0]*z/f,P[1]*z/f,z])
    row=proto[None,:].copy()
    row[0,:3]=origin;row[0,8:]=rot.as_quat()
    d=dict(eye=(0.,0.,0.),view=tuple(np.eye(3).ravel()),fl=f,focus=max(.145,z-.121))
    sunpass.use();sunpass.clear(depth=1.)
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    A.use();A.clear(.0,.0,.0,200.,depth=1.)
    configure(d,False);mesh['travel'].value=t
    bb,vv=chosen[:2];bb.write(row.astype('f4'));vv.render(instances=1)
    if chips:
        cloud,scale=make_chips(t,P,rot)
        data=np.zeros((n,12),'f')
        data[:,:3]=cloud*R0+origin
        data[:,3]=scale*R0
        data[:,4:8]=spare
        data[:,8:]=Rotation.from_rotvec(a0*((spare[:,1,None]-.5)*t*2.97)).as_quat()
        for group,sl in zip(batch[:7],np.array_split(data,7)):
            b,va,cap,_=group
            assert len(sl)<=cap
            b.write(sl);va.render(instances=len(sl))
    ctx.disable(gl.DEPTH_TEST)
    return A
drift=Shader("drift");ridge=Shader("ridge")
exitQ=Rotation.from_matrix(np.array(camera(3.312)['view']).reshape(3,3).T)*Rotation.from_quat(state(3.312)[lead,8:])
initialQ=Rotation.from_rotvec([.49*11.5,.51*11.5,-.73*11.5])*anchor
arc=(exitQ*initialQ.inv()).as_rotvec()
def history(t):
    if t<20.62:inner(t)
    else:
        plate(t)
        if t<23.67:
            global silica
            if silica is None:silica=Silica(ctx,gl,size)
    p=point(flight(t))
    x=min(t,26.5)-15.
    if t>36.47:x+=1.15*(t-36.47)**1.43
    rot=Rotation.from_rotvec([.49*x,.51*x,-.73*x])*anchor
    if t>36.47:
        k=smooth(36.56,40.41,t)
        rot=Rotation.from_rotvec(arc*k+np.array([0.,.62,-.39])*sin(pi*k))*initialQ
    if t>39.76: beach(t)
    if t<27.94 or t>36.94:treat(t,p,rot,t<25.59 or t>=36.95)
    proc=drift if t<23.41 else ridge
    proc(T,t,hero=tuple(p),src=A,tex=Q if t<23.41 else B,aux=background)
    if 20.62<=t<23.67:
        silica.render(T,t,(t-12.58)*4.46,(.044*sin((t-13)*.96),.039*sin((t-12.8)*1.1)))
    return T


