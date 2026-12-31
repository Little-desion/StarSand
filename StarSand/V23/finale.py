"""The final passage of Star Sand. One camera, one continuous light field."""
from pathlib import Path
exec(Path('advance.py').read_text().split('if startT<94.:')[0])
from home import flight,cen,unit
import math
plasma=ctx.texture3d((160,160,160),4,Path('render/matter.bin').read_bytes())
plasma.repeat_x=plasma.repeat_y=plasma.repeat_z=True
plasma.filter=(gl.LINEAR,gl.LINEAR)
boundary=sheet();last=sheet();screen=sheet()
headers=common+fs('nucleus.glsl')+fs('clock.glsl')+fs('deck.glsl')+fs('cutaway.glsl')+fs('veins.glsl')
preamble=headers+fs('answer.frag').split('void main()')[0]+fs("comet.glsl")+fs('remnant.glsl')
def nebula(file):
    p=ctx.program(vertex_shader=vp,fragment_shader=preamble+fs(file))
    va=ctx.vertex_array(p,[])
    def fire(t,sub,buf,cam):
        buf.use()
        uniform(p,dust=dust,field=field,stars=stars,curlmap=plasma,src=baseOut,t=t,res=size,birth=tuple(cen),**cam)
        va.render(gl.TRIANGLES,vertices=3)
    return fire
escape=nebula('homeward.frag')
exec(Path('wake.py').read_text())
if startT<166.1:exec(Path('splinters.py').read_text())
if endT>163.51 and Path('circuit.py').is_file():exec(Path('circuit.py').read_text())
def draw(t,sub):
    d=flight(t,sub,H)
    escape(t,sub,boundary,d)
    if t<166.1:tracer(t,d,boundary)
    ashflow(t,d,boundary)
    surf=boundary
    if t>163.56 and 'board' in globals():surf=board(t,sub,surf,d)
    mip(surf)
    bloom(G,t,src=surf);mip(G)
    post(Y,t+18.,src=surf,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
exec('if arg.snap:'+Path('pulse.py').read_text().split('if arg.snap:')[1])

