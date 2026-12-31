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
        source=common+Path('shot/'+name+'.frag').read_text().replace('//BANK',Path('shot/bank.glsl').read_text())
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
def photo(name):
    im=cv2.imread("assets/"+name,-1)
    hdr=im.dtype==np.float32
    if im.shape[2]==4: im=im[:,:,:3]
    if hdr:im=np.minimum(270.,im).astype('f2')
    obj=ctx.texture((im.shape[1],im.shape[0]),3,np.ascontiguousarray(im[::-1,:,::-1]),dtype='f2' if hdr else 'f1')
    obj.build_mipmaps();obj.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    return obj



post=Shader("post");bloom=Shader('bloom')
A=sheet(); B=sheet(depth=True); C=sheet(); D=sheet(); G=sheet((w//2,H//2)); Y=sheet(fmt='f1')
E=sheet(depth=True); F=sheet(depth=True)
env=photo("belfast_sunset_puresky_4k.hdr");env.repeat_y=False
starttime=min(arg.snap) if arg.snap else arg.first/30-.035
endtime=max(arg.snap) if arg.snap else arg.last/30+.035
from shot.beach import camera as dune
if starttime<63.51:
    from shot.beach import camera as dune
    surge=Shader("tide")
    dry=photo("coast_sand_01_diff_2k.jpg"); poresize=photo("coast_sand_01_nor_gl_2k.jpg")
    grains=photo("sand_02_diff_2k.jpg");normal=photo("sand_02_nor_gl_2k.jpg")
    washtex=ctx.texture((1536,1536),4,np.load('assets/foam.npy'))
    washtex.build_mipmaps()
    mark=ctx.texture((4096,640),1,np.load('assets/glyphs.npy'),dtype='f2')
    mark.build_mipmaps();mark.repeat_x=mark.repeat_y=False
    hour=Shader("hour")
    focus=Shader("optics")
    seeds=ctx.program(vertex_shader=Path('shot/fall.vert').read_text(),fragment_shader=Path('shot/fall.frag').read_text())
    n=117000
    items=rng.random((n,4)).astype('f4')
    sand=ctx.vertex_array(seeds,[(ctx.buffer(items),'4f /i','p')])
if starttime<65.84 and endtime>54.29:
    moon=cv2.imread('assets/lroc_color_16bit_srgb_4k.tif',-1).astype('f')/65535.
    satmap=ctx.texture((4096,2048),3,np.ascontiguousarray(moon[::-1,:,::-1]).astype('f2'),dtype='f2')
    del moon
    satmap.build_mipmaps()
    zmap=cv2.imread('assets/ldem_16.tif',-1)
    dem=ctx.texture((5760,2880),1,np.ascontiguousarray(zmap[::-1]),dtype='f4')
    dem.build_mipmaps()
    telescope=Shader('telescope')
# LUNAR
if endtime>62.85:
    from shot.fire import camera as fly,Flow
    flow=Flow(ctx,gl)
    cast=Shader("furnace"); tunnel=Shader('tube')
def draw(t):
    layer=E
    if t<63.51:
        params=dune(t)
        if t<50.38:
            surge(C,t,src=A,skyMap=env,dunes=dry,pore=poresize,grainMap=grains,nrm=normal,foamMap=washtex,imprint=mark,**params)
            layer=C
        if t>48.87:
            hour(A,t,src=layer,skyMap=env,grainMap=grains,nrm=normal,dunes=dry,pore=poresize,**params)
            mip(A)
            focus(D,t,src=A)
            layer=D
            if t<57.81:
                D.use()
                ctx.enable(gl.BLEND);ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
                for k,value in dict(**params,t=t).items():
                    if k in seeds:seeds[k].value=value
                sand.render(gl.TRIANGLES,vertices=6,instances=n)
                ctx.disable(gl.BLEND)
    if 54.29<t<65.84:
        telescope(B,t,src=layer,aux=A,skyMap=env,satMap=satmap,relief=dem,**dune(t))
        layer=B
    # LENS
    if t>62.85:
        d=fly(t)
        F.clear(depth=1.)
        cast(F,t,**d)
        if t>67.24:flow.render(F,t,d,dust)
        mip(F)
        tunnel(C,t,aux=F,src=layer)
        layer=C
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












