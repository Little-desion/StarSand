from throws import traverse
exec(Path('gas.py').read_text())
mass=np.load('checks/throws.npy')
passage=Shader("passage");through=Shader("depth")
stream=ctx.program(vertex_shader=Path("shot/stream.vert").read_text(),fragment_shader=Path("shot/stream.frag").read_text())
jets=[]
for portion in np.array_split(mass,48):
    vao=ctx.vertex_array(stream,[(ctx.buffer(portion),'4f 4f 4f /i','start','velocity','energy')])
    jets.append((vao,len(portion),portion[-1,7]))
def streamlight(t,D,focal,focus,px,pupil):
    for k,v in dict(time=t,advance=float(D),focal=focal,focus=focus,sampleOffset=px,optics=pupil).items():
        stream[k].value=v
    for va,n,latest in jets:
        if latest>t:va.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
# A broad swash of grains passing through the same focal plane as the beach.
def surf():
    rand=np.random.default_rng(169147)
    count=2980
    def g():return rand.normal(size=count)
    def u():return rand.uniform(size=count)
    x=g()*9.12
    y=2.49*g()+x*.34+1.264*np.sin(.34*x+1.)
    z=9.4+5.32*g()+.14*x
    pos=np.array([x,y,np.clip(z,-2.,22.)]).T
    vel=np.array([1.95+.32*x+2.35*g(),-5.83+g()*1.88,-4.32+1.55*g()]).T
    spin=np.array([g()*2.55,g()*2.36,g()*3.77]).T
    r=.149*np.clip(np.exp(.347*g()-.1),.335,1.59)
    m=np.column_stack([pos,r,rand.random((count,4)),g(),g(),g(),g()]).astype('f')
    def handles():
        for ix in np.array_split(rand.permutation(count),16):
            v,f=rock(90,rand)
            b,va=pack(v,f,m[ix])
            yield (b,va,len(ix),ix)
    return pos,vel,spin,m,list(handles())
coords,velocity,spin,dry,spray=surf()
def entrain(t,base,rot):
    dt=t-5.54
    a=coords+velocity*dt
    a[:,1]-=max(0.,dt)**2*5.18
    dry[:,:3]=base+a@rot
    dry[:,8:]=Rotation.from_rotvec(spin*(dt+.65)).as_quat()
    for b,va,n,row in spray:b.write(np.ascontiguousarray(dry[row],'f4'))
aperture=PchipInterpolator([3.2,3.65,4.,4.4,4.84,5.13,5.48,5.9,6.36,6.85,7.5],[0.,.00072,.0021,.0037,.0042,.0060,.010,.021,.036,.049,.054])
def flashover(t):
    gas=radiance(t)
    if t<=3.465:return finish(gas,t-18.)
    tau=shore(t)
    dt=t-round(t*30)/30.
    t-=dt*(.233-.147*smooth(3.88,4.99,t)+.302*smooth(5.31,6.22,t)*(1.-smooth(6.45,7.47,t)))
    D=float(traverse(t))
    data=state(tau);d=camera(0.)
    base=np.array(d['eye']);m=np.array(d['view']).reshape(3,3).T
    h=-tau
    base+=np.array([-.613*h,2.79*h+.52*h*h,-1.39*h])
    dz=(m@(data[lead,:3]-base))[2]-.06
    fl=d['fl']
    centre=np.array([.061/fl,.018/fl,1.])
    eye=base-D*(centre@m)
    focus=(dz+D)*(.584+.416*smooth(4.46,5.99,t))
    iris=float(aperture(t))
    frac=(t*30-round(t*30))/.58
    xp=(frac+.5)
    # stratified points in lens and shutter, in sensor coordinates
    phase=smooth(5.0,5.62,t)*(1.-smooth(6.44,7.32,t))
    count=samples(round(t*30),arg.aa)
    ang=2.*math.pi*(xp*5.35+phase*(xp*(count*.381966011-5.35)))
    pupil=iris*focus*(.81-.39*phase)*(1.-smooth(5.78,7.23,t))*math.sqrt((1.-phase)*((xp*3.665)%1.)+phase*((xp*count*.73667+.1)%1.))
    pupil=pupil*np.array([math.cos(ang),math.sin(ang)]) if abs(frac)>.00001 else np.zeros(2)
    px=np.array(jitter(t))
    d.update(eye=tuple(eye+pupil@m[:2]/fl),focus=focus)
    if t<7.49:
        entrain(t,base,m)
        visible=spray
    else:visible=[]
    m[:2]+=np.outer((pupil/focus+px)/fl,m[2])
    d['view']=tuple(m.T.ravel())
    for b,va,n,row in groups:
        if row is not None:b.write(np.ascontiguousarray(data[row],'f4'))
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    sunpass.use();sunpass.clear(depth=1.)
    configure(d,True)
    for b,va,n,row in groups+visible:va.render(instances=n)
    A.use();A.clear(.74,.521,.33,2000.,depth=1.)
    configure(d,False)
    mesh['timeOfFlight'].value=t
    for b,va,n,row in groups+visible:va.render(instances=n)
    if t<6.34:streamlight(t,D,fl,focus,tuple(px),tuple(pupil))
    ctx.disable(gl.DEPTH_TEST)
    passage(C,t,src=A,aux=gas,skyMap=sky,flight=t,advance=D,**d);mip(C)
    through(B,t+18,src=C,flight=t,iris=iris,**d)
    return finish(B,t-18.)



