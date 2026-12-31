# Shared observatory space. A tangential travel past the running sand,
# through the glass wall and along the brass uprights towards the prism.
pivot=np.array([8.7,0.,27.306])
route2=knots([
[47.58,-1.20,.16,-2.39,.261734,.241012,.073017,1.455],
[48.,-1.192,.16,-2.36,.261734,.241012,.073017,1.455],
[48.54,-1.135,.198,-2.246,.22,.279,.069,1.449],
[49.18,-1.025,.334,-1.928,.071,.325,.033,1.406],
[49.79,-.885,.535,-1.513,-.046,.37,.015,1.358],
[50.41,-.696,.748,-1.114,-.017,.377,-.028,1.295],
[51.06,-.462,.865,-.867,.089,.32,-.048,1.259],
[51.69,-.181,.977,-.826,.091,.192,-.036,1.205],
[52.19,.133,1.21,-1.078,.013,-.009,.018,1.159],
[52.72,.608,1.657,-1.91,-.139,-.263,.07,1.118],
[53.32,1.394,2.198,-3.389,-.234,-.396,.087,1.062],
[53.98,2.529,2.998,-5.831,-.242,-.37,.051,1.005],
[54.71,3.594,3.776,-9.323,-.169,-.291,.01,.965],
[55.66,4.708,4.493,-14.143,-.089,-.124,-.047,.934],
[56.66,5.64,5.007,-17.74,-.016,.006,-.05,.923],
[57.25,6.296,5.154,-18.732,.027,.093,-.039,.949],
[58.2,7.217,5.08,-18.912,.089,.218,.004,1.004],
[59.,7.843,4.657,-17.781,.122,.342,.048,1.054],
[59.85,8.59,4.038,-15.93,.138,.518,.076,1.174],
[60.66,9.514,3.57,-13.52,.148,.674,.076,1.272],
[61.46,10.811,3.05,-11.247,.154,.828,.051,1.34],
[62.47,12.97,2.487,-9.841,.186,.96,.058,1.381]])
zero=np.array([17.47,1.463,-4.29])
yaw=.598
glassAxis=Rotation.from_euler('y',yaw).as_matrix()
def room(u,x,y,z,a,b,r,f):
    return [u,*(zero+glassAxis@np.array([x,y,z])),a,b+yaw,r,f]
guide=route2.x
route2=knots([[u,*route2(u)] for u in guide[:-1]]+[
room(62.44,.08,1.29,-7.471,.224,.374,.064,1.379),
room(63.24,1.947,.912,-5.958,.315,.531,.089,1.361),
room(64.03,4.157,.541,-4.578,.424,.741,.097,1.343),
room(64.88,6.187,-.041,-3.846,.531,.831,.073,1.285),
room(65.83,7.833,-.58,-3.364,.633,.72,.031,1.205),
room(66.72,8.778,-.915,-2.962,.686,.536,-.036,1.141),
room(67.57,9.444,-1.148,-2.775,.624,.363,-.058,1.092),
room(68.86,10.074,-1.437,-2.485,.519,.267,.029,1.061),
room(69.83,10.679,-1.775,-2.367,.446,.171,.114,1.103),
room(70.77,11.296,-2.154,-1.953,.483,-.071,.153,1.177),
room(71.73,11.661,-2.674,-1.358,.473,-.268,.119,1.268),
room(72.57,11.705,-3.046,-.671,.49,-.342,.026,1.288),
room(73.34,11.559,-3.243,-.018,.569,-.443,-.046,1.236),
room(74.23,11.198,-3.344,.695,.642,-.558,-.121,1.197)])
def lensview(t):
    d=basis(t,continue_glide)
    d["eye"]=tuple(pivot+np.array(d["eye"]))
    return d
def photo(name):
    im=cv2.imread("assets/"+name,-1)
    obj=ctx.texture((im.shape[1],im.shape[0]),3,np.ascontiguousarray(im[::-1,:,::-1]),dtype='f1')
    obj.build_mipmaps();obj.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    return obj
if starttime<60.8:
    crystal=Shader("hour")
    shell=photo('sand_02_diff_2k.jpg')
    facet=photo('sand_02_nor_gl_2k.jpg')
    optics=Shader('focal')

    meeting=Shader('confluence')
    first=camera(8.5)
    metre=11.8
    oRot=Rotation.from_euler('z',-.167).as_matrix()@Rotation.from_euler('y',.67).as_matrix()
    contactOrigin=np.array(first['eye'])-metre*(oRot@route2(48.)[:3])
    if starttime<59.21:exec(Path("shoreline.py").read_text())
    sharp=knots([[48.,4.28],[48.43,5.39],[48.88,6.95],[49.33,12.6],[49.96,16.5],[50.48,14.93],[51.12,11.268],[51.86,10.74],[52.53,23.55],[53.4,48.53]],True)
# Match position, heading and velocity through the shared glass coordinates.
def toRoom(t):
    d=basis(t,run21)
    m=np.array(d['view']).reshape(3,3).T@oRot
    return np.r_[oRot.T@(np.array(d['eye'])-contactOrigin)/metre,math.asin(-m[2,1]),math.atan2(m[2,0],m[2,2]),math.atan2(m[0,1],m[1,1]),d['fl']]
if starttime<59.2:
    old_jitter=jitter
    jitter=lambda t:(0.,0.)
    sharp=lambda t: np.array([feet21(t)])
    axle=toRoom(48.)
    edge=(axle-toRoom(47.9999))/.0001
    jitter=old_jitter
    landing=np.array([48.,48.33,48.66,49.,49.55,50.,50.62,51.,51.42,51.82,52.19])
    def shoulder(t):
        w=smooth(48.98,51.69,t)
        return toRoom(t)*(1.-w)+route2(t)*w
    launch=CubicSpline(landing,np.array([shoulder(t) for t in landing]),axis=0,bc_type=((1,edge),(1,route2(52.19,1))))
def continue_glide(t):
    return launch(t) if 48.<=t<52.19 else route2(t)
def inshore(t):
    d=lensview(t)
    mat=np.array(d['view']).reshape(3,3).T
    e=contactOrigin+metre*(oRot@(np.array(d['eye'])-pivot))
    return dict(view=tuple((mat@oRot.T).T.ravel()),eye=tuple(e),focus=float(sharp(t)[0]),fl=d['fl'])
def timepiece(t):
    d=lensview(t)
    if t<59.2:beach(t)
    Q.clear(depth=1.)
    crystal(Q,t,coastDepth=A,coastImage=C,grainMap=shell,nrm=facet,skyMap=sky,**d)
    if t<52.58:
        meeting(R,t,src=C,tex=Q,metre=metre,fl=d['fl']);mip(R)
        if t<52.58:
            lens(T,t+18.,src=R,hand=t,focus=float(sharp(t)[0]),closeup=.0)
            if t<51.952:return T
    mip(Q)
    optics(D,t,src=Q)
    if t<52.58:
        blend(F,t,src=T,tex=D)
        return F
    return D
F=sheet()
blend=Shader('lensmatch')

if endtime>54.51:
    split=Shader("prism")
if endtime>=61.:
    from shot.fire import Flow
    fountain=Flow(ctx,gl)
    if starttime>=60.8:
        shell=photo('sand_02_diff_2k.jpg')
        facet=photo('sand_02_nor_gl_2k.jpg')
    forge=Shader("furnace")
    exec(Path("frit.py").read_text())
def laboratory(t):
    d=lensview(t)
    d['eye']=tuple(glassAxis.T@(np.array(d['eye'])-pivot-zero))
    d['view']=tuple((glassAxis.T@np.array(d['view']).reshape(3,3)).ravel())
    return d
def glass(t):
    if t<=48.:return beach(t)
    if t<60.8:base=timepiece(t)
    if t<=54.51:return base
    d=laboratory(t)
    if t>=61.:
        s=d.copy()
        s['eye']=tuple((np.array(d['eye'])-np.array([10.65,-3.82,.16]))/1.177)
        E.clear(depth=1.)
        forge(E,t,grainMap=shell,nrm=facet,**s)
        if t<67.61:enamel(E,t,d)
        if t>66.91:fountain.render(E,t,s,dust)
        if t>67.61:return E
    split(F,t,src=D if t<60.8 else T,tex=E,skyMap=sky,**d)
    return F
