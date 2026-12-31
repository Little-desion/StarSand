def surfacing(t,d,data,mat):
    # The beach appears beyond the summit with forward travel still positive.
    dt=43.-t
    k=smooth(.0,4.24,dt)
    offset=np.array([-1.27*k,2.22*k+.105*dt**2,-1.856*k-.157*dt**2])
    pos=np.array(d['eye'])+offset
    pos[1]+=2.92*(1.-smooth(39.13,40.72,t))
    spin=Rotation.from_euler('xyz',[.47*k,-.098*k,.117*k]).as_matrix()
    # Positive pitch on the view forward vector looks up in camera space.
    m=(Rotation.from_euler('xyz',[-.245*k,.006*k,.12*k]).as_matrix())@mat
    d['view']=tuple(m.T.ravel())
    d['focus']=float((m@(data[lead,:3]-pos))[2])-.078+1.12*k+2.36*(1.-smooth(39.51,41.51,t))
    return pos
# Welt coordinates have one fixed origin at the foot of the summit.
# The scale and rotation here are a change of units, not an animated zoom.
Rc=164.
origin_c=np.array([0.,5.70-Rc,0.])
def frame3(d):return np.array(d['view']).reshape(3,3).T
def topo(t,r0):
    pos,frame,offset,l=navigation(t)
    x=r0@(pos-home)*Rc/radius0+origin_c
    mat=frame@r0.T
    return np.r_[x,math.asin(-mat[2,1]),math.atan2(mat[2,0],mat[2,2]),math.atan2(mat[0,1],mat[1,1]),l]
if starttime<32.96:
    local=frame3(basis(0,lambda _: [0.,0.,0.,.913,1.22,.019,1.197]))
    orbitToRock=local.T@navigation(28.2)[1]
    anchor=topo(28.2,orbitToRock)
    speed=(topo(28.201,orbitToRock)-topo(28.199,orbitToRock))/.002
else:
    anchor=np.array([-105.02,125.16,-23.69,.913,1.22,.019,1.1905])
    speed=np.array([59.1,-145.24,-49.2,-.48,-.418,-.408,-.017])
points=np.array([
 [28.2,*anchor],
 [28.61,-84.82,79.2,-34.08,.728,1.104,-.0915,1.187],
 [29.08,-62.31,45.6,-28.94,.569,1.115,-.121,1.198],
 [29.67,-39.98,24.32,-17.55,.423,1.182,-.085,1.213],
 [30.21,-25.26,14.94,-10.31,.303,1.218,-.043,1.219],
 [30.78,-16.85,10.21,-5.72,.186,1.227,-.013,1.199],
 [31.55,-10.76,7.52,-3.06,.071,1.22,.04,1.17],
 [32.36,-7.19,7.063,-1.58,-.119,1.358,.085,1.12],
 [33.47,-4.84,7.56,-.74,-.181,1.504,.015,1.124],
 [34.44,-3.17,7.918,-.469,-.17,1.517,-.096,1.179],
 [35.91,-1.702,8.13,-.641,-.162,1.249,-.133,1.231],
 [36.96,-.836,8.317,-.471,-.237,1.018,-.039,1.137],
 [37.91,-.272,8.756,-.231,-.097,.811,.073,1.144],
 [38.54,.158,8.96,.063,.141,.674,.109,1.086],
 [39.25,.641,8.742,.73,.283,.489,.102,1.102],
 [40.28,1.68,7.875,1.913,.337,.404,.073,1.13],
 [41.51,3.14,7.723,3.315,.33,.287,.042,1.111],
 [42.57,4.18,7.343,4.391,.163,.19,.029,1.154]])
route1=CubicSpline(points[:,0],points[:,1:],axis=0,bc_type=((1,speed),'natural'))
def onApproach(t):
    if t<28.2:
        e,m,delta,l=navigation(t)
        return dict(eye=tuple(orbitToRock@(e-home)*(Rc/radius0)+origin_c),view=tuple((m@orbitToRock.T).T.ravel()),fl=l),delta
    d=basis(t,route1)
    off=np.array([-.0925,-.00048])*(1.-smooth(28.2,30.93,t))
    return d,off
terrain=Shader('peak')
atlas=ctx.texture((4096,4096),4,np.load('../V8/assets/relief.npy'),dtype='f4')
atlas.build_mipmaps();atlas.repeat_x=atlas.repeat_y=False
aerosol=Shader('spray')
gust=ctx.program(vertex_shader=Path('shot/snow.vert').read_text(),fragment_shader=Path('shot/snow.frag').read_text())
rsnow=np.random.default_rng(719)
plumes=[]
for n,scale in [(153000,1.38),(19300,3.21),(1624,5.38)]:
    x,y,z,s,g,col0,sig,spin=rsnow.uniform(size=(8,n))
    u=(x-.5)*5.
    a=(y-.5)*2.8
    along=(z-.5)*4.8
    k=rsnow.normal(0.,.21,n)+.14*np.sin(2.94*u+1.46*along)
    a=np.where(spin<.53,a,k)
    rad=(.00082+(.00173+.0008*col0)*s**3)*scale
    cloud=np.column_stack([u,a,along,rad,g,col0,sig,spin]).astype('f')
    plumes.append(cloud)
allcloud=np.vstack(plumes)
allcloud=allcloud[np.argsort(-allcloud[:,2])]
icePass=ctx.vertex_array(gust,[(ctx.buffer(allcloud),'4f 4f /i','a','b')])
def mount(t):
    d,offset=onApproach(t)
    far=D
    if t<28.2:far=system(t)
    elif t<32.94:
        e=home+orbitToRock.T@(np.array(d['eye'])-origin_c)*(radius0/Rc)
        far=system(t,(e,frame3(d)@orbitToRock,offset,d['fl']))
    if t<42.04:
        terrain(E,t,src=far,tex=atlas,skyMap=sky,drift=tuple(offset),**d)
    if t<36.61:return E
    if t>37.82:beach(t)
    if arg.part=='left':return E
    if arg.part=='right':return B
    mip(E);mip(B)
    if t>42.48:return B
    extraArgs=dict(lensAxes=beachFrame['view'],eye=beachFrame['eye'],fl=beachFrame['fl']) if t>39.03 else {}
    aerosol(T,t,src=E,tex=B,aux=C,**extraArgs)
    T.use();ctx.enable(gl.BLEND);ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    gust['t'].value=t;gust['H'].value=float(H)
    icePass.render(gl.TRIANGLE_STRIP,vertices=4,instances=len(allcloud))
    ctx.disable(gl.BLEND)
    return T

