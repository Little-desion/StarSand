from shot.grains import bed
def charge():
    r=np.random.default_rng(8193)
    beddata=bed()
    pts=beddata.copy()
    pts[:,0]=pts[:,0]*.142+10.65
    pts[:,2]=pts[:,2]*.142+1.557
    # The broad field shares the beach's mineral distribution.
    selection=((pts[:,0]-10.65)**2+(pts[:,2]-1.557)**2<5.49**2)
    top=np.arange(len(pts))<504*513
    selection&=(top|(r.random(len(pts))<.32))
    pts=pts[selection]
    pts[:,3]*=.14
    pts[:,1]=r.uniform(-.018,.002,len(pts))+np.where(top[selection],.0,-.016)
    verts=Path('shot/frit.vert').read_text().replace('//WICK',Path("shot/wick.glsl").read_text())
    stroke=ctx.program(vertex_shader=verts,fragment_shader=Path('shot/frit.frag').read_text())
    streams=[]
    for row in np.array_split(r.permutation(pts),9):
        v,f=rock(19,r)
        va=ctx.vertex_array(stroke,[(ctx.buffer(v),'3f 3f 8x','location','norm'),(ctx.buffer(row),'4f 4f /i','hub','seed')],ctx.buffer(f))
        streams.append((va,len(row)))
    return stroke,streams
sinter,courses=charge()
def enamel(out,t,d):
    out.use()
    dust.use(0)
    for k,v in dict(**d,t=t,vol=0).items():
        if k in sinter:sinter[k].value=v
    ctx.enable(gl.DEPTH_TEST|gl.BLEND)
    ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    for va,num in courses:va.render(instances=num)
    ctx.disable(gl.DEPTH_TEST|gl.BLEND)

