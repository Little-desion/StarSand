from matrix import design,shape
from home import lens
import numpy as np
package=design()
body=ctx.program(vertex_shader=fs("bevel.vert"),fragment_shader=common.replace("in vec2 uv;","")+fs("relay.frag"))
base=sheet(depth=True)
static=sheet((4096,2688),'f2',depth=True)
layers=[]
for k,v in package.items():
    a,b=shape(k)
    vs=[(ctx.buffer(a),'3f 3f','loc','axis'),(ctx.buffer(np.array(v,'f')),'3f 3f 4f /i','hub','extent','parameters')]
    layers.append((ctx.vertex_array(body,vs,ctx.buffer(b),skip_errors=True),k,len(v)))
def stamp(buf,scat,shads,t,sub,stage):
    buf.use()
    buf.clear(.0,.0,.0,.0,depth=1.)
    ctx.enable(gl.DEPTH_TEST)
    ctx.depth_func='<'
    pos,cam,f=lens(t)
    orient=np.array([[.0,.0,1.],[-1.,.0,.0],[.0,1.,.0]])
    m=cam@orient
    m[:2]+=m[2]*np.array([[sub],[(sub*2.+.5)%1.-.5]])/(f*H)
    uniform(body,t=t,res=size,eye=tuple(orient.T@pos),view=tuple(m.T.ravel()),fl=f,passId=stage,src=scat,field=field,dust=dust,depthmap=shads)
    for vao,k,n in layers:
        body['variant'].value=k
        vao.render(instances=n)
    ctx.disable(gl.DEPTH_TEST)
stamp(static,baseOut,baseOut,168.,.0,1)
mip(static)
bake=Shader("lastlight")
def board(t,sub,source,d):
    mip(source)
    stamp(base,source,static,t,sub,0)
    mip(base)
    bake(screen,t,src=base,tex=source,flip=tuple(sub*np.array([.0,.0])))
    return screen

