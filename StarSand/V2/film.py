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
ap.add_argument('--last',type=int,default=540)
ap.add_argument('--aa',default=1,type=int)
ap.add_argument('--part',default='')
arg=ap.parse_args()
w=arg.width;H=w*9//16;size=(w,H);fps=30
ctx=gl.create_standalone_context(require=410)
print(ctx.info['GL_RENDERER'],size,flush=True)
common=Path('src/common.glsl').read_text()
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
        source=common+Path('src/'+name+'.frag').read_text()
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
    return Shader(name) if Path('src/'+name+'.frag').is_file() else None
nova=shader('nova');beach=shader('beach');realm=shader('realm');glass=shader('glass')
post=Shader('post');bloom=Shader('bloom')
A=sheet(); B=sheet(); C=sheet(depth=True); D=sheet(); G=sheet((w//2,H//2)); Y=sheet(fmt='f1')
from src.network import Atoms,spr
from src.tide import Sand,camera
sand=Sand(ctx);macro=Shader("focus");F=sheet(depth=True)
lattice=Atoms(ctx);lens=Shader('lens')
E=sheet()
from src.particles import Stream
sparks=Stream(ctx)
from src.rocks import Rocks
rocks=Rocks(ctx)
def draw(t):
    if t<3.65:
        nova(A,t)
        sparks.render(t,A,lattice)
    layer=A
    if beach and 1.651<t<8.57:
        dest,eye,tri,frame,fl,d,rot,spin=camera(t)
        F.clear(depth=1.)
        beach(F,t,eye=tuple(eye),fl=fl,frame=tuple(frame),focus=d,view=tuple(tri.T.flatten()))
        sand.draw(t,F,col(A),dust)
        mip(F)
        macro(B,t,src=F,frame=tuple(frame),focus=d,fl=fl)
        layer=B
    if realm and t>7.04:
        C.clear(depth=1.)
        realm(C,t)
        lattice.draw(t,C,dust)
        mip(C)
        lens(E,t,src=C,hero=tuple(spr(t)))
        sparks.render(t,E,lattice)
        rocks.draw(t,E,dust)
        layer=E
    if glass and 4.09<t<8.5:
        mip(B);mip(E)
        from src.tide import wave
        glass(D,t,src=B,aux=E,fl=fl,focus=d,frame=tuple(frame),view=tuple(tri.T.flatten()),eye=tuple(eye),shore=wave(t),hero=tuple(spr(t)))
        layer=D
    mip(layer);bloom(G,t,src=layer);mip(G)
    post(Y,t,src=layer,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
if arg.snap:
    for tm in arg.snap:
        before=time.monotonic();arr=draw(tm)
        cv2.imwrite('checks/'+arg.part+'%05.2f.jpg'%tm,arr[::-1,:,::-1],[1,96])
        print(tm,round(time.monotonic()-before,3),flush=True)
else:
    dest=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{H}','-r',str(fps),'-i','-','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-preset','fast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-g','30','-movflags','+faststart',arg.out],stdin=sp.PIPE)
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
