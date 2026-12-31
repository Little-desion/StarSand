"""Render the next continuous stretch of the star sand flight."""
from pathlib import Path
base=Path("camera.py").read_text()
exec(base[:base.index('from design import')])
from steer import *
from metal import hall
startT=min(arg.snap) if arg.snap else arg.first/30-.046
endT=max(arg.snap) if arg.snap else arg.last/30+.046
import time
ramp=Path('shot/room.glsl').read_text()+Path('shot/reticle.glsl').read_text()+Path('shot/chips.glsl').read_text()
def uniform(p,**d):
 for i,(k,v) in enumerate(d.items()):
    if k not in p:continue
    if isinstance(v,gl.Framebuffer):v=col(v)
    if isinstance(v,(gl.Texture,gl.Texture3D)):
        v.use(i);p[k].value=i
    else:p[k].value=v
def fs(name):return Path('shot/'+name).read_text()
def square(body):
 p=ctx.program(vertex_shader=vp,fragment_shader=common+ramp+body)
 va=ctx.vertex_array(p,[])
 def fn(t,d,**kw):
    uniform(p,dust=dust,field=field,t=t,res=size,**d,**kw)
    va.render(gl.TRIANGLES,vertices=3)
 return fn
scene=sheet(depth=True);baseOut=sheet();G=sheet((w//2,H//2));Y=sheet(fmt='f1')
post=Shader('post');bloom=Shader('bloom');optics=Shader('finishlens')
if startT<94.:
   bridge=fs('furnace.frag').split('void main()')[0].replace('//BANK',fs('bank.glsl')).replace('//WICK',fs('wick.glsl'))
   ground=square(bridge+fs('reservoir.frag'))
   prog=ctx.program(vertex_shader=fs('plant.vert'),fragment_shader=common+ramp+fs('plant.frag'))
   v,f=hall()
   faces=f.reshape(-1,3)
   # profile breaks have coincident vertices. The common corner is not shaded twice.
   f=faces[np.sum((v[faces[:,0],:3]-v[faces[:,1],:3])**2,axis=1)>.000000001]
   va=ctx.vertex_array(prog,[(ctx.buffer(v),'3f 3f 2f 4f','pos','nor','coord','param')],ctx.buffer(f))
   del v,f,faces
def line(t,sub):
    d=project(lens(t),sub,H)
    scene.use();scene.clear(depth=1.)
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<='
    ground(t,d)
    uniform(prog,dust=dust,field=field,res=size,t=t,**d)
    va.render(gl.TRIANGLES)
    ctx.disable(gl.DEPTH_TEST)
    return d['focus'],(.562-.21*ease(80.,81.,t)+.14*ease(82.4,85.,t))*ease(74.56,75.88,t)*(.0137-.006*ease(78.,79.54,t)+.011*ease(80.4,81.77,t)-.005*ease(85.,86.44,t)+.001*ease(90.44,91.59,t))
if endT>=93.99:exec(Path('network.py').read_text())
def draw(t,sub):
    focus,aperture=(line if t<93.99 else wires)(t,sub)
    mip(scene)
    optics(baseOut,t,src=scene,focus=focus,blurAmount=aperture)
    mip(baseOut);bloom(G,t,src=baseOut);mip(G)
    post(Y,t+18.,src=baseOut,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
if arg.snap:
 for tm in arg.snap:
    before=time.monotonic();arr=draw(tm,0.)
    cv2.imwrite('checks/'+arg.part+'%06.2f.jpg'%tm,arr[::-1,:,::-1],[1,97])
    print(tm,round(time.monotonic()-before,3),flush=True)
else:
 dest=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{H}','-r',str(fps),'-i','-','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','fast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-g','30','-movflags','+faststart',arg.out],stdin=sp.PIPE)
 for f in range(arg.first,arg.last):
    n=arg.aa
    sm=np.zeros((H,w,3),'f')
    for i in range(n):
        sub=(i+.5)/n-.5
        sm+=draw((f+(.322 if f<2910 else .297)*sub)/fps,sub)
    dest.stdin.write((sm/n+.5).astype('u1').tobytes())
    if f%30==0:print(f,'frames,',round(time.monotonic()-start,2),'s',flush=True)
 dest.stdin.close();sys.exit(dest.wait())

