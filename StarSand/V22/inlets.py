inlay=ctx.program(vertex_shader=Path('shot/inlay.vert').read_text(),fragment_shader=Path('shot/inlay.frag').read_text())
def build_layer(k):
    rng=np.random.default_rng(3981+811*k)
    count=23750
    def rng1():return rng.uniform(size=count)
    def g():return rng.normal(size=count)
    # Mica flakes along the same inclined fracture that lights them.
    tip=np.array([.282+.223*sin(k*5.1),.963*cos(k*2.5)])*.68
    orig=np.array([.23+.104*k,.075+.039*k,-.627+.309*k])
    ang=-.363+.123*sin(k*1.45)-.05*k
    x=rng1()*3.24-1.42
    clump=np.floor(rng1()*9.)
    bend=.022*np.sin(9*x+.633*clump)+.013*np.sin(x*24.+clump)
    ripple=.004*np.sin(x*86.+clump*2.3)+.003*np.sin(142.*x+clump)
    mid=clump<6
    ylim=(clump-2.7)*.043*x+(clump-2.7)*.034
    v=ylim+bend+ripple+g()*.006
    v[clump==0]*=.04
    v[~mid]=g()[~mid]*.41
    width=rng1()**4
    v+=width*g()*.12
    z=-rng1()*.045-rng1()**4*.23
    for _ in range(5):
        y=v-.131*z-.13*np.sin(2.9*x+.87*k)
        a=cos(ang)*x+sin(ang)*y
        b=-sin(ang)*x+cos(ang)*y
        z=-a*tip[0]-b*tip[1]
    if k==0:
        a=x+.12
        b=.365*a-(.032*np.sin(7.15*a+1.41)-.042*a*a+.017)+v
        z=-.705+.081*a+.16*b
        orig*=.0
    z+=.004*g()-width*.082
    col=np.clip(.39+.23*np.sin(x*9.+1.14*k)+.14*g()+.11*clump/6.+.083*g(),0.,1.)
    fire=rng1()
    rad=.00039*np.exp(np.clip(g()*1.09,-1.2,2.57))*(.92+.69*width)
    pos=orig+np.array([a,b,z]).T
    data=np.column_stack([pos,rad,col,fire,rng1(),rng1()]).astype('f')
    data=data[np.argsort(-data[:,2])]
    return ctx.vertex_array(inlay,[(ctx.buffer(data),'4f 4f /i','hub','spec')]),count
micas=[build_layer(i) for i in range(6)]
def mica(t,pos,layer,dest):
    for key,value in dict(H=float(H),time=t,eye=tuple(pos),scatter=jitter(t),ordr=float(layer)).items():
        inlay[key].value=value
    dest.use()
    ctx.enable(gl.BLEND);ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    va,num=micas[layer]
    va.render(mode=gl.TRIANGLE_STRIP,vertices=4,instances=num)
    ctx.disable(gl.BLEND)


