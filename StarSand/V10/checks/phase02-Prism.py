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
ap.add_argument('--last',type=int,default=2220)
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
stars=field
class Shader:
    def __init__(self,name):
        source=common+Path('shot/'+name+'.frag').read_text().replace('//PLATE',Path('shot/plate.glsl').read_text()).replace('//BANK',Path('shot/bank.glsl').read_text())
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
from scipy.spatial.transform import Rotation
from scipy.interpolate import CubicSpline,PchipInterpolator
from math import pi,sin,cos
from shot.front import Front
import math
path='../V9/render/Lens74.mp4'
video=None;backix=-5
background=ctx.texture(size,3,dtype='f1')
background.repeat_x=background.repeat_y=False
def plate(t):
    global backix,video,prev
    i=max(0,min(2219,int(round(t*30))))
    if backix==i:return prev
    if video is None:video=cv2.VideoCapture(path,cv2.CAP_FFMPEG)
    if backix<0 or i<backix or i>backix+15:
        video.set(cv2.CAP_PROP_POS_FRAMES,i)
    else:
        for j in range(i-backix-1):video.grab()
    ok,picture=video.read()
    if not ok:raise RuntimeError(i)
    if w!=1920:picture=cv2.resize(picture,size,interpolation=cv2.INTER_AREA)
    prev=np.ascontiguousarray(picture[::-1,:,::-1])
    background.write(prev);background.build_mipmaps()
    backix=i
    return prev
extra=sheet();Q=sheet();R=sheet();T=sheet()
curtain=None
def smooth(a,b,t):
    k=min(1.,max(0.,(t-a)/(b-a)));return k*k*(3.-2.*k)
def jitter(t):
    f=(t*fps-round(t*fps))/.58
    return f/H,((2.*f+.5)%1.-.5)/H
def shore(t):
    # One uninterrupted ballistic state, with a 32 second interval seen from inside.
    if t<7.5:
        h=t-7.5
        return 1.53*(math.exp(h/1.53)-1)
    if t<=11:return t-7.5
    if t<25:return 3.5+.188*math.tanh((t-11)/.188)
    if t<43:return 3.5-.188*math.tanh((43-t)/.188)
    if t<=48:return t-39.5
    return 8.5+.20*math.tanh((t-48)/.20)
def beach(t):
    global curtain
    tau=shore(t);data=state(tau)
    d=camera(max(.0,min(tau,8.5)),jitter(t))
    eye=np.array(d['eye']);mat=np.array(d['view']).reshape(3,3).T
    if tau<0.:
        p=data[lead,:3];h=-tau
        eye[0]-=.613*h
        eye[1]+=2.79*h+.52*h*h
        eye[2]-=1.39*h
        d['focus']=float((mat@(p-eye))[2])-.06
    if 11<t<43:
        elapsed=t-11 if t<25 else 43-t
        k=smooth(.0,2.97,elapsed)
        # Forward pass through the turning facet, then out through the opposite side.
        p=data[lead,:3].astype(float)
        target=p+mat.T@np.array([.018*k,-.013*k,0])
        length=np.linalg.norm(target-eye)
        z=length*math.exp(-3.016*k)
        eye=target+(eye-target)*z/length
        d['focus']=max(.115,d['focus']*(1.-k)+k*(z-.153))
        d['focus']=max(.132,z-.079-.079*smooth(.28,.9,k))
    if t>48.:
        b=t-48;f=smooth(.18,3.78,b)
        eye+=mat.T@np.array([.052*b+.60*f,-.088*f,.19*b+.63*f])
        d['focus']=max(1.,float((mat@(data[lead,:3]-eye))[2])-.079)
    d['eye']=tuple(eye)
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
    skyShader(C,18.+tau,src=A,skyMap=sky,**d);mip(C)
    lens(B,18.+tau,src=C,**d)
    if t<6.92:
        if curtain is None:curtain=Front(ctx,gl,size)
        frac=t*30-round(t*30);f=min(1.,max(0.,(t-3.64)/.98))
        curtain.draw(B,t-frac*(.36+.28*f*f*(3.-2.*f))/30.)
    return B
def finish(src,t):
    mip(src);bloom(G,t+18.,src=src);mip(G)
    post(Y,t+18.,src=src,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
def read(dst):
    return np.frombuffer(dst.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
from shot.atoms import Silica
silica=None
marrow=Shader("marrow")
def inner(t):
    global silica
    if t<14.23:beach(t)
    if t>18.63:plate(t)
    v=(t-12.58)*4.46
    sx=(.044*sin((t-13)*.96),.039*sin((t-12.8)*1.1))
    marrow(Q,t,src=B,aux=background,glide=v,sunXY=sx)
    if silica is None:silica=Silica(ctx,gl,size)
    silica.render(Q,t,v,sx)
    return Q
def draw(t):
    if 12.58<=t<=20.6:return finish(inner(t),t)
    if t<4.855:return plate(t)
    if t<13.95 or 39.9<t<52:
        layer=beach(t)
        pix=finish(layer,t)
        if t<5.44:
            weight=smooth(4.855,5.44,t)
            return cv2.addWeighted(plate(t),1-weight,pix,weight,0.)
        return pix
    return plate(t)




if arg.snap:
    for tm in arg.snap:
        before=time.monotonic();arr=draw(tm)
        cv2.imwrite('checks/'+arg.part+'%05.2f.jpg'%tm,arr[::-1,:,::-1],[1,96])
        print(tm,round(time.monotonic()-before,3),flush=True)
else:
    dest=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{H}','-r',str(fps),'-i','-','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','fast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-g','30','-movflags','+faststart',arg.out],stdin=sp.PIPE)
    for f in range(arg.first,arg.last):
        if arg.aa>1 and (4.9<=f/30.<14.37 or 18.7<f/30.<20.5 or 37.8<f/30.<52.5 or 68.<f/30.<73.5):
            sm=np.zeros((H,w,3),'f')
            for sub in range(arg.aa):
                sm+=draw((f+.58*((sub+.5)/arg.aa-.5))/fps)
            a=(sm/arg.aa+.5).astype('u1')
        else:a=draw(f/fps)
        dest.stdin.write(a.tobytes())
        if f%30==0:print(f,'frames,',round(time.monotonic()-start,2),'s',flush=True)
    dest.stdin.close()
    sys.exit(dest.wait())



