"""Two wind fronts on the same physical flight. Both cross the ridge; the second front
carries deposited grains and broken ice down the lee slope. All positions are in
mountain or shoreline world units. No screen-aligned particle overlays."""
galeProgram=ctx.program(vertex_shader=Path('shot/squall.vert').read_text(),fragment_shader=Path('shot/squall.frag').read_text())
storm_rng=np.random.default_rng(522091)
def cloud_rows(peak,span,mid,scale,kind,count,second,fluff):
    rng=storm_rng
    key=rng.random((count,4))
    u=rng.uniform(-1,1,count)
    h=rng.normal(0.,1.,count)
    a=peak+rng.normal(0,span,count)+.16*u
    z=rng.uniform(-1.,1.,count)
    if second:
        # Source sheets curl around the valley wall, tangent to the wind.
        x=1.9+u*10.7
        depth=mid+scale*z
        y=6.48-.248*depth+fluff*h-.256*x+.66*np.cos(x*.93+.713*depth)
        y+=1.46*np.sin(.481*depth+1.14*x/4.+kind*2.1)
        y-=3.77*(a-39.83)
        pos=np.column_stack((x,y,-14.02+1.83*(a-39.84)+depth))
        speed=4.3+3.6*key[:,0]
        v=np.stack((speed+1.09*np.cos(x*.83+depth),-4.6-1.43*key[:,1]+1.09*np.cos(.7*x),-4.1-4.4*key[:,2]),axis=-1)
    else:
        across=.019+u*2.07
        along=.962*(a-38.22)+mid+scale*z
        y=8.72+.205-.139*along-.198*across+.09*np.sin(4.*across+3.43*along)+h*fluff
        if kind==3:
            # Pulverized snow above the approach side, in front of the lip.
            along-=.24
            y-=.383+.091*np.cos(across+1.)
        pos=np.column_stack((.763*across+.646*along,y,-.646*across+.763*along))
        speed=1.15+1.85*key[:,0]
        v=np.stack((.763*speed-.43,-.08-.59*key[:,1],-.646*speed-.67*key[:,2]),axis=-1)
    sz=(.44+1.89*rng.power(.50,count))
    sz*= (.0115 if second else .00213)*(.78+.28*key[:,3])
    if kind==0 or kind==3: sz*=1.40
    if kind==4: sz*=.73
    return np.column_stack((pos,sz,v,a,key)).astype('f4')
def shearfield(layers,lee):
    a=np.concatenate([cloud_rows(*row[:4],i,row[4],lee,row[5]) for i,row in enumerate(layers)])
    a=a[np.argsort(-a[:,2])]
    return ctx.vertex_array(galeProgram,[(ctx.buffer(a),'4f 4f 4f /i','base','flow','spin')]), len(a)
front=shearfield([(37.86,.515,.78,1.019,26500,.302),(38.24,.383,1.3,1.41,57500,.48),(38.67,.492,1.73,1.79,48200,.623),(37.22,.44,.322,.68,18400,.49)],False)
roller=shearfield([(39.23,.43,5.38,4.31,34300,1.44),(39.81,.31,6.66,6.18,68500,2.91),(40.17,.331,9.76,6.42,49100,2.85),(40.24,.39,4.35,4.31,20700,2.11),(40.51,.24,9.01,5.15,26200,2.84),(40.82,.341,5.31,5.05,31900,2.06)],True)
def at_shore(t):
    if t>=40.:return travel21(t)
    tau=shore(t)
    d=camera(tau,jitter(t))
    pos=surfacing(t,d,state(tau),frame3(d))
    return dict(eye=tuple(pos),view=d['view'],fl=d['fl'])
def gust_cross(target,t,isLee):
    if not isLee:
        if t<36.12 or t>=39.68:return
        d=basis(t,route1); dn=basis(t+.006,route1);va,n=front
    else:
        if t<38.02 or t>=41.82:return
        d=beachFrame;dn=at_shore(t+.006);va,n=roller
    target.use()
    ctx.enable(gl.BLEND)
    ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    col(E).use(0);col(C if isLee else E).use(1)
    for k,v in dict(t=t,H=H,hill=0,beach=1,first=not isLee,eye1=dn['eye'],view1=dn['view'],**d).items():
        if k in galeProgram:galeProgram[k].value=v
    va.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
    ctx.disable(gl.BLEND)

