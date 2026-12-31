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
        # No featured grain. Pack all grains identically, including those at the optical axis.
        rng=np.random.default_rng(2701)
        from scipy.spatial import cKDTree
        pts=(np.mgrid[-36:36,-36:36].reshape(2,-1)[::-1].T+rng.random((72**2,2))-.5)*.000219
        for n in range(6):
            pairs=cKDTree(pts).query_pairs(.000188,output_type='ndarray')
            p0,p1=pairs.T
            v=pts[p1]-pts[p0]
            dist=np.linalg.norm(v,axis=1)
            force=.33*v*(.000188/dist-1.)[:,None]
            np.add.at(pts,p0,-force);np.add.at(pts,p1,force)
        dist=np.linalg.norm(pts,axis=1)
        self.field=[]
        step=0.
        for cutoff,level in [(.0030,638),(.00465,214),(.0078,62)]:
            keep=pts[(dist>step)&(dist<=cutoff)]
            step=cutoff
            for zone in np.array_split(rng.permutation(keep),13):
                n=len(zone)
                r=rng.uniform(.000082,.000133,n)
                high=rng.uniform(-.17,.29,n)
                sample=rng.random((n,4))
                data=np.column_stack((zone,r,high,sample)).astype('f4')
                vertex,index=eroded(level,rng,rng.uniform(.98,1.92))
                buf=np.column_stack((vertex,np.zeros((len(vertex),2)))).astype('f4')
                vao=ctx.vertex_array(self.program,[(ctx.buffer(buf),'3f 3f 2f','location','norm','coord'),
                   (ctx.buffer(data),'4f 4f /i','position','gritSeed')],index_buffer=ctx.buffer(index))
                self.field.append((vao,n))
        # A second course of smaller grains fills the gaps under the surface.
        for zone in np.array_split(rng.permutation(pts[dist<.0057]),11):
            n=len(zone)
            r=rng.uniform(.000059,.000107,n)
            high=rng.uniform(-.74,-.27,n)
            sample=rng.random((n,4));sample[:,0]*=.38
            data=np.column_stack((zone+np.array([.000112,-.000095]),r,high,sample)).astype('f4')
            vertex,index=eroded(109,rng,1.67)
            buf=np.column_stack((vertex,np.zeros((len(vertex),2)))).astype('f4')
            vao=ctx.vertex_array(self.program,[(ctx.buffer(buf),'3f 3f 2f','location','norm','coord'),
                   (ctx.buffer(data),'4f 4f /i','position','gritSeed')],index_buffer=ctx.buffer(index))
            self.field.append((vao,n))
        poly,ix=shellmesh()
        self.shell=ctx.vertex_array(self.program,[(ctx.buffer(poly),'3f 3f 2f','location','norm','coord')],index_buffer=ctx.buffer(ix))
        size=(1792,1792)
        self.shadow=ctx.depth_texture(size)
        self.shadow.compare_func=''
        self.shadow.repeat_x=self.shadow.repeat_y=False
        self.sunCam=ctx.framebuffer(depth_attachment=self.shadow)
        self.init=False
        self.empty=ctx.texture((4,4),1)
    def render(self,t,frame,d,tri,fl,dust,field,grit,bedding,future):
        if t<8.8:return
        ctx=self.ctx;p=self.program
        frame.use()
        ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
        for i,(k,obj) in enumerate(zip(['dust','field','grit','bedding'],[dust,field,grit,bedding])):
            if k in p:obj.use(i);p[k].value=i
        p['future'].value=7;future.use(7);p['size'].value=frame.size
        p['view'].write(tri.T.copy().astype('f4'))
        p['fl'].value=fl;p['focus'].value=d;p['t'].value=t
        if not self.init:
            p['solar'].value=True;p['shell'].value=False;p['t'].value=16.
            self.sunCam.use();self.sunCam.clear(depth=1.)
            p['occ'].value=6;self.empty.use(6)
            for vao,n in self.field:vao.render(instances=n)
            frame.use()
            p['t'].value=t
            self.init=True
        p['solar'].value=False
        self.shadow.use(6);p['occ'].value=6
        if t<14.5:
            p['shell'].value=True;self.shell.render()
        if t>12.23:
            p['shell'].value=False
            for vao,n in self.field:vao.render(instances=n)
        ctx.disable(gl.DEPTH_TEST)

