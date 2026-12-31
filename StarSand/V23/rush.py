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
exec(Path('driven.py').read_text())
aperture=PchipInterpolator([3.2,3.65,4.,4.4,4.84,5.13,5.48,5.9,6.36,6.85,7.5],[0.,.00072,.0021,.0037,.0045,.0072,.0155,.029,.043,.049,.054])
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
    data=wind(t,data)
    # The graphite neighbour exists in both passes through the strand.
    size,colour,mica=(0.592, 0.402, 0.59)
    data[1270,1]-=data[1270,3]*(1.-size)*1.062
    data[1270,3]*=size
    data[1270,6:8]=(mica,colour)
    m[:2]+=np.outer((pupil/focus+px)/fl,m[2])
    d['view']=tuple(m.T.ravel())
    for b,va,n,row in groups:
        if row is not None:b.write(np.ascontiguousarray(data[row],'f4'))
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    sunpass.use();sunpass.clear(depth=1.)
    configure(d,True)
    for b,va,n,row in groups:va.render(instances=n)
    A.use();A.clear(.74,.521,.33,2000.,depth=1.)
    configure(d,False)
    mesh['timeOfFlight'].value=t
    for b,va,n,row in groups:va.render(instances=n)
    if t<6.34:streamlight(t,D,fl,focus,tuple(px),tuple(pupil))
    ctx.disable(gl.DEPTH_TEST)
    passage(C,t,src=A,aux=gas,skyMap=sky,flight=t,advance=D,**d);mip(C)
    if t>5.99:
        through(optical,t+18,src=C,flight=t,iris=iris,**d)
        for frame,layer in [(nearField,0.),(middleField,1.),(nearEdge,2.),(midDistance,3.),(further,4.)]:
            spread(frame,t+18.,src=C,midplane=layer,hand=t,**d)
            mip(frame)
        integrate(B,t+18.,src=C,tex=nearField,aux=middleField,soft=optical,edge=nearEdge,over=midDistance,skyback=further,hand=t,closeup=.0,**d)
    else:
        through(B,t+18,src=C,flight=t,iris=iris,**d)
    return finish(B,t-18.)





