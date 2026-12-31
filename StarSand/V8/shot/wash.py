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
        self.motion=sheet(depth=True);self.H=sheet()
        self.veil=Shader("bokehmask");self.glass=Shader("bokehglass")
        self.cut=Shader('crossing')
        self.rocks=sheet(depth=True);self.C=sheet();self.D=sheet();self.F=sheet()
        self.p=ctx.program(vertex_shader=Path('shot/bed.vert').read_text().replace('//TRAJECTORY',Path('shot/flight.glsl').read_text()),fragment_shader=Path('shot/bed.frag').read_text())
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
        # A subsample of existing grains on the upwind slope. Separate them from the bed.
        source=np.arange(len(pts))<504*513
        x,y,z=pts[:,:3].T
        close=(x>-26.)&(x<38.)&(z>-103.)&(z< -53.05)
        mask=source&close&(np.random.default_rng(11536).random(len(pts))<.121)
        self.spray=pts[mask]
        from .embers import Stream
        self.jet=Stream(ctx,gl,size,self.spray)
        self.upwind=pts[close&~mask]
        r=np.maximum(abs(pts[:,0]),np.abs(pts[:,2])*.83)
        last=0.
        self.sets=[]
        for cutoff,n,nmesh in [(6.8,295,19),(13.,99,16),(24.,41,14),(44.,19,9),(65.,12,8),(103.,9,7)]:
            pack=pts[(r>=last)&(r<cutoff)]
            group=[]
            for piece in np.array_split(rng.permutation(pack),nmesh):
                vert,index=rock(n,rng)
                if cutoff>44.:
                    inside=(piece[:,0]>-26.)&(piece[:,0]<38.)&(piece[:,2]>-103.)&(piece[:,2]<-53.05)
                    piece=piece[~inside]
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
        self.loft=[]
        self.chips=[]
        self.lees=[]
        rng4=np.random.default_rng(297)
        # Finer particles in the wake, with landing sites sampled from the terrain.
        subsoil=pts[close&source&(x<25.)&(x>-18.)&(z< -57.)&(z> -97.)].copy()
        subsoil[:,3]=rng4.uniform(.044,.094,len(subsoil))
        subsoil[:,4:]=rng4.random((len(subsoil),4))
        subsoil[:,1]-=rng4.uniform(.04,.112,len(subsoil))
        print('Fine landing grains',len(subsoil),flush=True)
        rng3=np.random.default_rng(2907)
        for data,rank,count,dest in [(self.spray,108,17,self.loft),(self.upwind,49,13,self.sets[-1][1]),(np.repeat(self.spray[::2],2,axis=0),26,6,self.chips),(subsoil,23,11,self.lees)]:
            for part in np.array_split(rng3.permutation(data),count):
                vert,index=rock(rank,rng3)
                g=ctx.vertex_array(self.p,[(ctx.buffer(vert),'3f 3f 2f','location','norm','coord'),(ctx.buffer(part),'4f 4f /i','hub','seed')],ctx.buffer(index))
                dest.append((g,len(part)))
    def draw(self,tm,params,solar,loft=False):
        p=self.p
        for k,v in dict(**params,t=tm,solar=solar).items():
            if k in p:p[k].value=v
        self.dust.use(1);p['dust'].value=1
        (self.empty if solar else self.zbuf).use(2);p['shadow'].value=2
        p['chip'].value=False
        p['lee'].value=False
        p['flying'].value=loft
        if loft:
            p['shell'].value=False
            for g,n in self.loft:g.render(instances=n)
            if tm>5.146 and tm<7.924:
                p['lee'].value=True
                for g,n in self.lees:g.render(instances=n)
                p['lee'].value=False
            if tm>5.779 and tm<9.34 and not solar:
                p['chip'].value=True
                for g,n in self.chips:g.render(instances=n)
            return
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
        self.motion.use();self.motion.clear(0.,0.,0.,16000.,depth=1.)
        if t>3.12:
            ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
            if t>=5.11 and (not self.sun or t>18.):
                self.occlusion.use();self.occlusion.clear(depth=1.)
                self.draw(t,d,True)
                self.draw(t,d,True,True)
                self.sun=t>=11.36 and t<18.
            elif t<5.11 and not self.sun:
                self.occlusion.use();self.occlusion.clear(depth=1.)
            self.motion.use()
            self.draw(t,d,False,True)
            if t>=5.11:
                A.use()
                self.draw(t,d,False)
            ctx.disable(gl.DEPTH_TEST)
        self.mip(A)
        B=A
        if self.wash and t>=5.11:
            self.wash(self.C,t,src=A,aux=star,skyMap=self.env,foamMap=self.foam,**d);B=self.C;self.mip(B)
        self.cut(self.H,t,src=B,aux=star,rocks=self.motion,**d);B=self.H
        if t<6.364:self.jet.draw(B,t,d)
        self.mip(B)
        if self.lens and t>11.68:
            self.lens(self.F,t,src=B,skyMap=self.env,**d);B=self.F;self.mip(B)
        self.bokeh(self.D,t,src=B,**d)
        if 5.112<t<8.45:
            self.veil(self.F,t,src=self.motion,aux=self.C,**d);self.mip(self.F)
            self.glass(self.C,t,src=self.D,aux=self.F,**d)
            return self.C
        return self.D


