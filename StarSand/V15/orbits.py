from shot.debris import Belt
belt=Belt(ctx)
disc=Shader("veil")
globe=Shader("magma")
# All distances use the same frame, co-rotating with the planet.
home=np.array([1.202,.029,-2.191])
radius0=.0092
# solar trajectory while looking through the mineral sheets
high=knots([[14.,.42,.164,.069,.56,6.97,1.36],
[15.,.277,.09,.078,.682,6.749,1.327],
[16.15,.146,.013,.105,.712,6.16,1.3],
[17.41,.07,-.038,.142,.551,5.628,1.27],
[18.62,-.029,-.028,.214,.345,5.172,1.212],
[19.94,-.108,.038,.415,.123,4.87,1.152],
[21.15,-.162,.098,.574,-.052,4.44,1.083],
[22.36,-.172,.109,.597,-.145,4.11,1.028],
[24.,-.175,.117,.62,-.13,3.72,1.02]])
# Time, range in common units, heading, descent angle, optical shift, bank, lens, tilt above the line to the planet.
track=np.array([
[19.,3.3,.37,.423,.431,-.175,.329,1.16,0.],
[20.42,2.86,.56,.741,.348,-.156,.081,1.111,0.],
[21.55,2.409,.713,.887,.344,-.184,-.045,1.054,0.],
[22.38,1.916,.817,.753,.329,-.179,-.126,1.024,0.],
[23.42,1.193,.911,.529,.264,-.135,-.174,1.043,0.],
[24.36,.593,.967,.284,.187,-.054,-.179,1.068,0.],
[25.26,.234,1.048,.137,.124,.01,-.134,1.105,0.],
[26.31,.077,1.104,.071,.036,.034,-.056,1.151,.008],
[27.11,.033,1.087,.033,-.039,.011,.046,1.179,.044],
[27.81,.0209,.99,-.001,-.085,.0,.123,1.194,.153],
[28.51,.01472,.863,-.053,-.092,.0,.131,1.186,.435],
[29.3,.01142,.779,-.11,-.079,.0,.086,1.188,.715],
[30.1,.009941,.732,-.17,-.049,.0,.022,1.202,.981],
[30.89,.009481,.71,-.213,-.031,.0,-.031,1.227,1.221],
[31.8,.009307,.681,-.254,-.024,.0,-.053,1.237,1.385]])
track[:,1]=np.log(track[:,1]);dolly=knots(track)
def attitude(b,a,r):
    side=np.array([cos(b),0.,-sin(b)])
    axis=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    v=np.cross(axis,side)
    return np.array([side*cos(r)-v*sin(r),side*sin(r)+v*cos(r),axis])
def navigation(t):
    u=smooth(19.9,22.775,t)
    cx,cy,el,roll,d,f=high(min(t,23.))
    v=np.array([.0,d*sin(el),-d*cos(el)])
    dist,b,a,h,k,r,l,up=dolly(max(t,19.))
    eye=v+u*(home-math.exp(dist)*attitude(b,a,0.)[2]-v)
    view=attitude(b*u,el*(1.-u)+(a-up)*u,roll*(1.-u)+r*u)
    shift=np.array([cx+(h-cx)*u,cy+(k-cy)*u])+np.array(jitter(t))
    fl=f+(l-f)*u
    return eye,view,shift,fl
def system(t,dive=None):
    e,m,o,f=navigation(t) if dive is None else dive
    data=dict(eye=tuple(e),view=tuple(m.T.ravel()),axisShift=tuple(o),fl=f,home=tuple(home),radius0=radius0)
    D.clear(depth=1.)
    disc(Q,t,**data)
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<='
    globe(D,t,src=Q,**data)
    ctx.disable(gl.DEPTH_TEST)
    belt.render(D,t,e,m,o,f,home,radius0,dust)
    return D

