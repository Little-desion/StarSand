"""Chapter 5. Native mesh flight, reconstruction volumes and shock in one lens."""
from pathlib import Path
exec(Path('advance.py').read_text().split('if startT<94.:')[0])
from voyage import flight,cen,unit,orbit
import math
if startT<113.86:
    exec(fs('../network.py').replace('settings=project(follow(t),sub,H)','settings=flight(t,sub,H)'))
plasma=ctx.texture3d((160,160,160),4,Path('render/matter.bin').read_bytes())
plasma.repeat_x=plasma.repeat_y=plasma.repeat_z=True
plasma.filter=(gl.LINEAR,gl.LINEAR)
boundary=sheet()
last=sheet()
headers=common+fs('nucleus.glsl')
def nebula(file):
    p=ctx.program(vertex_shader=vp,fragment_shader=headers+fs(file))
    va=ctx.vertex_array(p,[])
    def fire(t,sub,src,buf,cam):
        buf.use()
        uniform(p,dust=dust,field=field,stars=stars,curlmap=plasma,src=src,t=t,res=size,birth=tuple(cen),**cam)
        va.render(gl.TRIANGLES,vertices=3)
    return fire
if startT<123.55:
    gates=nebula('rebuild.frag')
if endT>121.36:
    plasmaShot=nebula('inside.frag')
if Path("splinters.py").exists():exec(Path('splinters.py').read_text())
def draw(t,sub):
    d=flight(t,sub,H)
    if t<113.86:
        f,ap=wires(t,sub)
        mip(scene)
        optics(baseOut,t,src=scene,focus=f,blurAmount=ap)
    if t<123.55:gates(t,sub,baseOut,boundary,d)
    if t>121.36:plasmaShot(t,sub,boundary,last,d)
    surf=last if t>121.36 else boundary
    if 'tracer' in globals():tracer(t,d,surf)
    mip(surf)
    bloom(G,t,src=surf);mip(G)
    post(Y,t+18.,src=surf,soft=G)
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
            sm+=draw((f+.414*sub)/fps,sub)
        dest.stdin.write((sm/n+.5).astype('u1').tobytes())
        if f%30==0:print(f,'frames,',round(time.monotonic()-start,2),'s',flush=True)
    dest.stdin.close();sys.exit(dest.wait())

