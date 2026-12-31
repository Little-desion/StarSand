# Reference coordinates in units of the tracked grain's radius. The slant
# of the sunlit inclusion is preserved through the change of scale.
eta=3.688
look=np.array(camera(eta)['view']).reshape(3,3).T
model=Rotation.from_matrix(look)*Rotation.from_quat(state(eta)[lead,8:])
def align(points):
    sx,sy,sz=proto[4:7]
    return model.apply(Rotation.from_euler('y',-sx*math.tau).apply(Rotation.from_euler('z',sy*math.tau*1.73).apply(points*np.array([.88+.41*sz,.765+.27*sx,1.097]))))
rockSpace=align(np.eye(3))
# Subdivide in the actual grain's own triangular coordinates, so its
# orientation and the surface contours persist into extreme macro.
def weather(n):
    ij=np.stack(np.tril_indices(n+1),1)
    i,j=ij.T
    uvw=np.stack([n-i,i-j,j],1)/n
    k=np.flatnonzero(i<n)
    p=[k,k+i[k]+1,k+i[k]+2]
    q=k[j[k]>0]
    f=np.vstack([np.array(p).T,np.stack([q-1,q+i[q]+1,q],1)])
    high=(uvw@originalVerts[topology]).reshape(-1,8)
    high[:,3:6]/=np.linalg.norm(high[:,3:6],axis=1)[:,None]
    index=f[None]+np.arange(len(topology))[:,None,None]*len(i)
    return high.astype('f'),index.astype('u4')
piece,faces=weather(26)
crust=pack(piece,faces,state(eta)[lead:lead+1])
Zroute=knots([[11.,29.77],[11.5,24.25],[12.,13.1],[12.5,6.96],[12.98,3.92],[13.32,2.67],[13.72,1.864],[14.18,1.334],[14.72,.954],[15.34,.632],[16.04,.274],[16.61,-.079],[17.18,-.48],[18.1,-1.19],[18.9,-1.87]],True)
routeXY=knots([[11.,-.17,-.22],[12.,-.18,-.17],[12.75,-.116,-.095],[13.36,-.026,-.023],[14.,.12,.041],[14.6,.261,.102],[15.48,.44,.201],[16.57,.633,.251],[17.7,.849,.374],[18.9,1.05,.52]])
def route(t):
    time=shore(t)
    frame=camera(time)
    mat=np.array(frame['view']).reshape(3,3).T
    vec=mat@(np.array(frame['eye'])-state(time)[lead,:3])/R0
    advanced=smooth(11.,12.08,t)
    z=-float(Zroute(t)[0])
    z=vec[2]*(1.-smooth(11.,11.29,t))+smooth(11.,11.29,t)*z
    xy=(vec[:2]*z/vec[2])*(1.-advanced)+routeXY(t)*advanced
    return np.array([xy[0],xy[1],z])
def enter_camera(t,d,data,m):
    e=route(t)
    eye=data[lead,:3]+R0*(m.T@e)
    focus0=-e[2]-.43-.398*smooth(11.93,13.62,t)
    d['focus']=max(.043,R0*focus0)
    return eye
def scoria(t,d,data):
    bb,va=crust
    bb.write(np.ascontiguousarray(data[lead:lead+1],'f4'))
    mesh['closeup'].value=t
    mesh['rockRef'].value=tuple(rockSpace.ravel())
    mesh['inside'].value=3
    mesh['port'].value=size
    col(R).use(3)
    va.render(instances=1)
    mesh['closeup'].value=.0
exec(Path('inlets.py').read_text())
strata=Shader('strata')
dawn=Shader('dawn')
def inclusion(t):
    global silica
    if t>12.66:
        e=route(t)
        if t>18.63:plate(t)
        v=(t-12.58)*4.46
        sx=(.044*sin((t-13)*.96),.039*sin((t-12.8)*1.1))
        dawn(Q,t,aux=background,glide=v,sunXY=sx)
        if t>14.76:
            if silica is None:silica=Silica(ctx,gl,size)
            silica.render(Q,t,v,sx)
            p=point(flight(t))
            x=t-15.
            rot=Rotation.from_rotvec([.49*x,.51*x,-.73*x])*anchor
            treat(t,p,rot,True)
            drift(T,t,hero=tuple(p),src=A,tex=Q,aux=background)
            skyframe=T
        else:skyframe=Q
        if t>=18.55:return skyframe
        last=skyframe
        for layer in range(5,-1,-1):
            dest=extra if layer%2==1 else R
            strata(dest,t,src=last,rayEye=tuple(e),subpixel=jitter(t),section=layer)
            mica(t,e,layer,dest)
            last=dest
        mip(R)
    else:
        R.clear(.038,.024,.018,1.);mip(R)
    if t<14.94:return beach(t)
    return R



