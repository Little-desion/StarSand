from design import *
from shot.grains import rock
import json
mesh=ctx.program(vertex_shader=Path('shot/bed.vert').read_text(),fragment_shader=Path('shot/bed.frag').read_text())
zbuf=ctx.depth_texture((2048,2048) if w<1100 else (3072,3072));zbuf.compare_func=''
zbuf.repeat_x=zbuf.repeat_y=False
sunpass=ctx.framebuffer(depth_attachment=zbuf)
dummy=ctx.texture((4,4),1)
skyShader=Shader("world")
map0=cv2.imread("assets/belfast_sunset_puresky_4k.hdr",-1)
map0=cv2.resize(map0,(2048,1024),interpolation=cv2.INTER_AREA)
sky=ctx.texture((2048,1024),3,np.minimum(270.,map0[::-1,:,::-1]).copy().astype('f2'),dtype='f2');sky.build_mipmaps()
C=sheet()
post=Shader('post');bloom=Shader('bloom');lens=Shader('dof')
A=sheet(depth=True);B=sheet();G=sheet((w//2,H//2));Y=sheet(fmt='f1')
def pack(v,idx,data):
    b=ctx.buffer(np.ascontiguousarray(data,'f4'))
    va=ctx.vertex_array(mesh,[(ctx.buffer(v),'3f 3f 2f','location','norm','coord'),(b,'4f 4f 4f /i','hub','seed','orientation')],ctx.buffer(idx))
    return b,va
groups=[]
random=np.random.default_rng(3252)
x,y,z=static[:,:3].T
lo=np.minimum(pts[92:340].min(axis=0),pts[92:340].max(axis=0))
hi=pts[92:340].max(axis=0)
dist=np.maximum(np.maximum(lo[0]-x,x-hi[0]),np.maximum(lo[2]-z,z-hi[2]))
last=-100.
for limit,count,meshcount in [(2.5,234,17),(5.1,92,13),(9.5,32,11),(17.,14,7),(30.,8,5)]:
    nearby=static[(dist<limit)&(dist>=last)&(z>lo[2]-8)&((dist<6)|(static[:,3]>.091))]
    last=limit
    for row in np.array_split(random.permutation(nearby),meshcount):
        if len(row)==0:continue
        data=np.column_stack([row,np.tile([0.,0.,0.,1.],(len(row),1))]).astype('f4')
        v,f=rock(count,random)
        b,va=pack(v,f,data)
        groups.append((b,va,len(row),None))
mob=state(0)
sel=np.arange(len(grains))
for row in np.array_split(random.permutation(sel),21):
    v,f=rock(217,random)
    # Split off one instance for the optional ID pass only. Same geometry, material and shading as the rest.
    if lead in row:
        data=mob[lead:lead+1]
        bb,vv=pack(v,f,data)
        chosen=(bb,vv,1,np.array([lead]))
        row=row[row!=lead]
    b,va=pack(v,f,mob[row])
    groups.append((b,va,len(row),row))
groups.append(chosen)
def configure(d,solar,identify=False):
    for k,v in dict(**d,t=18.,solar=solar,shell=False,identify=identify,trace=.0).items():
        if k in mesh:mesh[k].value=v
    dust.use(1);mesh['dust'].value=1
    (dummy if solar else zbuf).use(2);mesh['shadow'].value=2
def draw(t):
    frac=(t*fps-round(t*fps))/.58
    jitter=(frac/H,((2.*frac+.5)%1.-.5)/H)
    d=camera(t,jitter)
    data=state(t)
    for b,va,n,row in groups:
        if row is not None:b.write(np.ascontiguousarray(data[row],'f4'))
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    sunpass.use();sunpass.clear(depth=1.)
    configure(d,True)
    for b,va,n,row in groups:va.render(instances=n)
    A.use();A.clear(.74,.521,.33,200.,depth=1.)
    configure(d,False)
    for b,va,n,row in groups:va.render(instances=n)
    ctx.disable(gl.DEPTH_TEST)
    skyShader(C,t+18.,src=A,skyMap=sky,**d)
    mip(C)
    lens(B,t+18.,src=C,**d)
    mip(B);bloom(G,t+18.,src=B);mip(G)
    post(Y,t+18.,src=B,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
if arg.part=='check':
    ids=sheet(fmt='f1',depth=True)
    report=[]
    for frame in range(arg.first,arg.last):
        t=frame/fps;d=camera(t)
        data=state(t)
        ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
        ids.use();ids.clear(0.,0.,0.,1.,depth=1.)
        configure(d,False,True)
        bb,vv,n,row=chosen
        bb.write(data[lead:lead+1].tobytes())
        mesh['trace'].value=1.
        vv.render(instances=1)
        full=np.frombuffer(ids.read(components=1,alignment=1),np.uint8).reshape(H,w)
        mesh['trace'].value=.0
        for b,va,n,row in groups[:-1]:
            if row is not None:b.write(data[row].tobytes())
            va.render(instances=n)
        visible=np.frombuffer(ids.read(components=1,alignment=1),np.uint8).reshape(H,w)[::-1]
        y,x=np.nonzero(visible)
        ux,uy,r=project(t)
        flag=len(x)/max(1,np.count_nonzero(full))
        report.append([ux,uy,r,flag])
        if frame==arg.last-1:
            cv2.imwrite('checks/mask.png',visible)
    a=np.array(report)
    print('coverage',np.round(np.percentile(a[:,3],[0,2,10,50,95,100]),3),np.where(a[:,3]<.74)[0])
    Path('render/track.json').write_text(json.dumps(a.round(5).tolist(),separators=(',',':')))
    sys.exit(0)

