def surfacing(t,d,data,mat):
    # The beach appears beyond the summit with forward travel still positive.
    dt=43.-t
    k=smooth(.0,4.24,dt)
    offset=np.array([-1.27*k,2.22*k+.105*dt**2,-1.856*k-.157*dt**2])
    pos=np.array(d['eye'])+offset
    spin=Rotation.from_euler('xyz',[.47*k,-.098*k,.117*k]).as_matrix()
    # Positive pitch on the view forward vector looks up in camera space.
    m=(Rotation.from_euler('xyz',[-.245*k,.006*k,.12*k]).as_matrix())@mat
    d['view']=tuple(m.T.ravel())
    d['focus']=float((m@(data[lead,:3]-pos))[2])-.078+1.12*k
    return pos
route1=knots([
 [28.15,-30.317,17.23,-9.62,.413,1.272,-.165,1.323],
 [29.54,-21.261,12.34,-7.82,.307,1.266,-.13,1.252],
 [30.56,-15.93,9.91,-5.78,.143,1.237,-.034,1.235],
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
terrain=Shader('peak')
atlas=ctx.texture((4096,4096),4,np.load('../V8/assets/relief.npy'),dtype='f4')
atlas.build_mipmaps();atlas.repeat_x=atlas.repeat_y=False
aerosol=Shader('spray')
gust=ctx.program(vertex_shader=Path('shot/snow.vert').read_text(),fragment_shader=Path('shot/snow.frag').read_text())
rsnow=np.random.default_rng(719)
plumes=[]
for n,scale in [(108000,1.2),(14400,3.8),(1863,9.1)]:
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
    far=system(t) if t<31.69 else D
    if t<41.97:
        terrain(E,t,src=far,tex=atlas,skyMap=sky,**basis(t,route1))
    if t<36.61:return E
    if t>39.03:beach(t)
    mip(E);mip(B)
    if t>42.48:return B
    aerosol(T,t,src=E,tex=B)
    T.use();ctx.enable(gl.BLEND);ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    gust['t'].value=t;gust['H'].value=float(H)
    icePass.render(gl.TRIANGLE_STRIP,vertices=4,instances=len(allcloud))
    ctx.disable(gl.BLEND)
    return T

