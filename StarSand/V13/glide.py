#!/usr/bin/env python3
from pathlib import Path
import subprocess as sp, time, sys, argparse
import numpy as np, cv2, moderngl as gl
start=time.monotonic()
ap=argparse.ArgumentParser()
ap.add_argument('-W','--width',default=960,type=int)
ap.add_argument('-s','--snap',nargs='+',type=float)
ap.add_argument('-o','--out',default="render/flight.mp4")
ap.add_argument('--first',type=int,default=0)
ap.add_argument('--last',type=int,default=255)
ap.add_argument('--aa',default=1,type=int)
ap.add_argument('--part',default='')
arg=ap.parse_args()
w=arg.width;H=w*9//16;size=(w,H);fps=30
ctx=gl.create_standalone_context(require=410)
print(ctx.info['GL_RENDERER'],size,flush=True)
common=Path('shot/common.glsl').read_text()
vp="""#version 410 core
out vec2 uv;
void main(){
  uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
  gl_Position=vec4(uv*2.-1.,0.,1.);}
"""
def sheet(dim=size,fmt='f2',depth=False):
    c=ctx.texture(dim,4,dtype=fmt)
    c.repeat_x=c.repeat_y=False
    d=ctx.depth_texture(dim) if depth else None
    return ctx.framebuffer([c],depth_attachment=d)
def col(f):
    return f.color_attachments[0]
def mip(f):
    c=col(f);c.build_mipmaps();c.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
rng=np.random.default_rng(36)
def noise(d):
    v=rng.integers(0,256,(*d,4),dtype=np.uint8)
    tt=(ctx.texture3d if len(d)==3 else ctx.texture)(d,4,v)
    return tt
dust=noise((128,)*3);field=noise((1024,1024))
sky=np.zeros((2048,4096,3),np.float32)
for num,bright,sig in [(66000,.58,.4),(9500,1.28,.67),(1200,2.8,1),(280,4,1.8)]:
    x=rng.integers(4096,size=num);y=rng.integers(2048,size=num)
    c=rng.uniform(.12,bright,(num,1))*rng.choice([[.38,.65,1.],[.65,.77,1.],[1.,.67,.34],[1.,.94,.86]],size=num)
    s=np.zeros_like(sky);s[y,x]=c
    sky+=cv2.GaussianBlur(s,(0,0),sig)*max(1.,sig*sig*5)
stars=ctx.texture((4096,2048),3,sky.astype('f2'),dtype='f2');stars.build_mipmaps()
del sky,s

class Shader:
    def __init__(self,name):
        source=common+Path('shot/'+name+'.frag').read_text().replace('//PLATE',Path('shot/plate.glsl').read_text()).replace('//CARRY',Path('shot/carry.glsl').read_text()).replace('//BANK',Path('shot/bank.glsl').read_text())
        self.p=ctx.program(vertex_shader=vp,fragment_shader=source)
        self.va=ctx.vertex_array(self.p,[])
    def __call__(self,out,t,**kw):
        out.use();p=self.p
        for i,(k,v) in enumerate(dict(dust=dust,field=field,stars=stars,t=t,res=out.size,**kw).items()):
            if k not in p:continue
            if isinstance(v,gl.Framebuffer):v=col(v)
            if isinstance(v,(gl.Texture,gl.Texture3D)):
                v.use(i);p[k].value=i
            else:p[k].value=v
        self.va.render(gl.TRIANGLES,vertices=3)
def shader(name):
    return Shader(name) if Path('shot/'+name+'.frag').is_file() else None
from design import *
from shot.grains import rock
import json
mesh=ctx.program(vertex_shader=Path('shot/bed.vert').read_text(),fragment_shader=Path('shot/bed.frag').read_text().replace('//EMBER',Path('shot/crust.glsl').read_text()))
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
groups=[];duneBuffers=[]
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
        duneBuffers.append((b,data))
mob=state(0)
sel=np.arange(len(grains))
for row in np.array_split(random.permutation(sel),21):
    v,f=rock(217,random)
    # Split off one instance for the optional ID pass only. Same geometry, material and shading as the rest.
    if lead in row:
        data=mob[lead:lead+1]
        geometry=v[:,:3].copy();topology=f.copy();originalVerts=v.copy()
        bb,vv=pack(v,f,data)
        chosen=(bb,vv,1,np.array([lead]))
        row=row[row!=lead]
    b,va=pack(v,f,mob[row])
    groups.append((b,va,len(row),row))
groups.append(chosen)
def configure(d,solar,identify=False):
    dummy.use(3)
    for k,v in dict(**d,travel=.0,timeOfFlight=0.,closeup=0.,inside=3,t=18.,solar=solar,shell=False,identify=identify,trace=.0).items():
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


if arg.snap:
    for tm in arg.snap:
        before=time.monotonic();arr=draw(tm)
        cv2.imwrite('checks/'+arg.part+'%05.2f.jpg'%tm,arr[::-1,:,::-1],[1,96])
        print(tm,round(time.monotonic()-before,3),flush=True)
else:
    dest=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{H}','-r',str(fps),'-i','-','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','15','-preset','fast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-g','30','-movflags','+faststart',arg.out],stdin=sp.PIPE)
    for f in range(arg.first,arg.last):
        if arg.aa>1:
            sm=np.zeros((H,w,3),'f')
            for sub in range(arg.aa):
                sm+=draw((f+.58*((sub+.5)/arg.aa-.5))/fps)
            a=(sm/arg.aa+.5).astype('u1')
        else:a=draw(f/fps)
        dest.stdin.write(a.tobytes())
        if f%30==0:print(f,'frames,',round(time.monotonic()-start,2),'s',flush=True)
    dest.stdin.close()
    sys.exit(dest.wait())








