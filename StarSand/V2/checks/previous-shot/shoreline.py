import numpy as np
import moderngl as gl
from pathlib import Path
from src.tide import eroded,shellmesh
class Detail:
    def __init__(self,ctx,shared):
        self.ctx=ctx
        s=shared.split('vec3 disk(')[0].replace('in vec2 uv;','').replace('layout(location=0) out vec4 frag;','')
        v=s+'uniform mat3 view;uniform float focus,fl;\n'+Path('shot/bank.glsl').read_text()+Path('shot/detail.vert').read_text()
        self.program=ctx.program(vertex_shader=v,fragment_shader=Path('shot/detail.frag').read_text())
        rng=np.random.default_rng(593)
        vertex,index=eroded(24488,rng,1.52)
        buf=np.column_stack((vertex,np.zeros((len(vertex),2),'f4')))
        self.grain=ctx.vertex_array(self.program,[(ctx.buffer(buf.astype('f4')),'3f 3f 2f','location','norm','coord')],index_buffer=ctx.buffer(index))
        poly,ix=shellmesh()
        self.shell=ctx.vertex_array(self.program,[(ctx.buffer(poly),'3f 3f 2f','location','norm','coord')],index_buffer=ctx.buffer(ix))
    def render(self,t,frame,d,tri,fl,dust,field,grit):
        if t<8.8:return
        ctx=self.ctx;p=self.program
        frame.use()
        ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
        for i,(k,obj) in enumerate(zip(['dust','field','grit'],[dust,field,grit])):
            if k in p:obj.use(i);p[k].value=i
        p['view'].write(tri.T.copy().astype('f4'))
        p['fl'].value=fl;p['focus'].value=d;p['t'].value=t
        if t<14.5:
            p['shell'].value=True;self.shell.render()
        if t>11.8:
            p['shell'].value=False;self.grain.render()
        ctx.disable(gl.DEPTH_TEST)

