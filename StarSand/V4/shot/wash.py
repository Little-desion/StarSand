import numpy as np
from pathlib import Path
from .grains import bed,scallop,rock
from .lens import camera
class Littoral:
    def __init__(self,gl,ctx,common,Shader,sheet,mip,dust,field,env,size):
        self.gl=gl;self.ctx=ctx;self.mip=mip
        self.size=size;self.dust=dust; self.env=env
        from .spume import foamtexture
        self.foam=ctx.texture((1536,1536),4,foamtexture())
        self.foam.build_mipmaps()
        self.rocks=sheet(depth=True);self.C=sheet();self.D=sheet();self.F=sheet()
        self.p=ctx.program(vertex_shader=Path('shot/bed.vert').read_text(),fragment_shader=Path('shot/bed.frag').read_text())
        self.wash=Shader('sea') if Path('shot/sea.frag').exists() else None
        self.bokeh=Shader('dof')
        self.lens=Shader('dew') if Path('shot/dew.frag').exists() else None
        self.zbuf=ctx.depth_texture((3072,3072))
        self.zbuf.compare_func=''
        self.zbuf.repeat_x=self.zbuf.repeat_y=False
        self.occlusion=ctx.framebuffer(depth_attachment=self.zbuf)
        self.empty=ctx.texture((4,4),1)
        rng=np.random.default_rng(149)
        pts=bed()
        r=np.maximum(abs(pts[:,0]),np.abs(pts[:,2])*.83)
        last=0.
        self.sets=[]
        for cutoff,n,nmesh in [(6.8,295,19),(13.,99,16),(24.,41,14),(44.,19,9),(65.,12,8),(103.,9,7)]:
            pack=pts[(r>=last)&(r<cutoff)]
            group=[]
            for piece in np.array_split(rng.permutation(pack),nmesh):
                vert,index=rock(n,rng)
                va=ctx.vertex_array(self.p,[(ctx.buffer(vert),'3f 3f 2f','location','norm','coord'),(ctx.buffer(piece),'4f 4f /i','hub','seed')],ctx.buffer(index))
                group.append((va,len(piece)))
            self.sets.append((last,group));last=cutoff
        # Chips and finer sediment beneath the coarse top layer.
        group=[]
        rng2=np.random.default_rng(3204)
        base=pts[:504*513]
        base=base[(abs(base[:,0])<35.)&(abs(base[:,2])<35.)]
        fine=np.repeat(base,7,axis=0)
        fine[:,[0,2]]+=rng2.uniform(-.18,.18,(len(fine),2))
        fine[:,1]-=rng2.uniform(.139,.36,len(fine))
        fine[:,3]=rng2.uniform(.078,.149,len(fine))
        fine[:,4:]=rng2.random((len(fine),4))
        for pack in np.array_split(rng2.permutation(fine),12):
            vert,index=rock(32,rng2)
            va=ctx.vertex_array(self.p,[(ctx.buffer(vert),'3f 3f 2f','location','norm','coord'),(ctx.buffer(pack),'4f 4f /i','hub','seed')],ctx.buffer(index))
            group.append((va,len(pack)))
        self.sets.append((0.,group))
        vert,index=scallop()
        self.shell=ctx.vertex_array(self.p,[(ctx.buffer(vert),'3f 3f 2f','location','norm','coord')],ctx.buffer(index))
        self.sun=False
    def draw(self,tm,params,solar):
        p=self.p
        for k,v in dict(**params,t=tm,solar=solar).items():
            if k in p:p[k].value=v
        self.dust.use(1);p['dust'].value=1
        (self.empty if solar else self.zbuf).use(2);p['shadow'].value=2
        p['shell'].value=True
        self.shell.render()
        p['shell'].value=False
        for step,group in self.sets:
            if solar and step>=44.:continue
            if not solar and step>params['focus']*5.3:continue
            for va,n in group:va.render(instances=n)
    def render(self,t,star):
        d=camera(t)
        frac=t*30.-round(t*30.)
        if abs(frac)>.001:
            j=frac/.58
            m=np.array(d["view"]).reshape(3,3).T
            m[0]+=m[2]*j/(self.size[1]*d["fl"])
            m[1]+=m[2]*((j*2.+.5)%1.-.5)/(self.size[1]*d["fl"])
            d["view"]=tuple(m.T.flatten())
        gl=self.gl;ctx=self.ctx
        A=self.rocks;A.use();A.clear(.041,.028,.017,16000.,depth=1.)
        if t>7.87:
            ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
            if not self.sun:
                self.occlusion.use();self.occlusion.clear(depth=1.)
                self.draw(t,d,True)
                self.sun=True
            A.use()
            self.draw(t,d,False)
            ctx.disable(gl.DEPTH_TEST)
        self.mip(A)
        B=A
        if self.wash:
            self.wash(self.C,t,src=A,aux=star,skyMap=self.env,foamMap=self.foam,**d);B=self.C;self.mip(B)
        if self.lens and t>9.1:
            self.lens(self.F,t,src=B,skyMap=self.env,**d);B=self.F;self.mip(B)
        self.bokeh(self.D,t,src=B,**d)
        return self.D
