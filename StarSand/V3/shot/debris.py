"""A common view transform for the volumetric nebula and its orbiting fragments."""
import numpy as np
import moderngl as gl
from math import sin,cos,pi
from src.network import s
from src.tide import eroded
from pathlib import Path
class Belt:
    def __init__(self,ctx):
        self.ctx=ctx
        self.p=ctx.program(vertex_shader=Path('shot/debris.vert').read_text(),fragment_shader=Path('shot/debris.frag').read_text())
        rng=np.random.default_rng(912)
        self.catalog=[]
        for number,level,a,b,width in [(49000,12,.0011,.0069,.12),(2500,46,.0054,.026,.28),(360,184,.016,.064,.39),(79,891,.037,.103,.46)]:
            seed=rng.uniform(size=(9,number))
            x,y,u,v,h,j,k,t,angle=seed
            radius=.56+4.48*y**.49
            ring=np.where((j>.64)&(radius>1.5),3.33+.244*np.sin(6.283*x*3.)+.53*(y-.5),radius)
            mass=a+(b-a)*u**4.
            phase=x*pi*2.+v*.03
            height=(h-.5)*width*(1.+2.2*k*k)
            self.catalog.append((ring,phase,height,mass,(.48+.53*j),t*71.,.18+.69*angle))
        self.batches=[]
        for ix,(number,level) in enumerate([(49000,12),(2500,46),(360,184),(100,891)]):
            vertices,indices=eroded(level,rng,2.36)
            buff=ctx.buffer(reserve=(number+7)*32,dynamic=True)
            va=ctx.vertex_array(self.p,[(ctx.buffer(vertices),'3f 3f','location','normal'),(buff,'4f 4f /i','pos','extra')],index_buffer=ctx.buffer(indices))
            self.batches.append((buff,va))
    def render(self,out,t,core,observer,field,layer=0):
        if t<20.01:return
        alpha,tilt,distance,fl=observer
        ctx=self.ctx;p=self.p
        out.use();field.use(0);p['dust'].value=0;p['core'].value=core;p['t'].value=t
        ca,sa=cos(alpha),sin(alpha)
        ct,st=cos(tilt),sin(tilt)
        gain=s(20.01,22.,t)*(1.-s(26.66,29.59,t))
        if gain<.001:return
        ctx.enable(gl.BLEND|gl.DEPTH_TEST)
        ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        ctx.depth_func='<'
        for ix,((buff,va),(rad,angle,height,mass,shape,seed,rate)) in enumerate(zip(self.batches,self.catalog)):
            w=angle+(t-21.)*(.44*(rad+.15)**-1.15-.054)
            x=rad*np.cos(w)
            z=rad*np.sin(w)
            y=height+.028*rad*np.sin(w+.074*(t-21.))
            depth=distance+z*ca-y*sa
            vertical=z*sa+y*ca
            xx=(ct*x-st*vertical)*fl+core[0]*depth
            yy=(st*x+ct*vertical)*fl+core[1]*depth
            keep=(depth>.43)&(abs(xx)<depth*.92+mass)&(abs(yy)<depth*.54+mass)
            intensity=s(.43,1.3,depth)*gain*(1.-s(7.1,10.91,depth))
            if ix<2:intensity*=.21+.68*rate
            table=np.column_stack((xx,yy,depth,mass*fl,shape,seed,rate,intensity))[keep]
            # Close debris crosses in the foreground, travelling in the disc's plane.
            if layer==2:table=table[:0]
            if ix==3 and layer!=1:
                for start,size,level,rate,seed in [(21.4,.082,-.276,.44,37.7),(22.73,.14,-.358,.52,14.3),(23.36,.069,.32,.38,17.),(24.76,.206,-.496,.5,8.1),(25.81,.055,.26,.41,52.),(26.51,.182,-.452,.54,75.2)]:
                    age=t-start
                    x=age*rate+.15*age*age*.096
                    y=level+x*.18+.08*x*x
                    depth=1.06+.19*age*age
                    if abs(x)<1.19:
                        table=np.vstack([table,[x*depth,y*depth,depth,size,.77,seed,.42,(1. if start==26.51 else gain)]])
            if not len(table):continue
            table=np.ascontiguousarray(table[np.argsort(-table[:,2])],dtype='f4')
            buff.write(table);va.render(gl.TRIANGLES,instances=len(table))
        ctx.disable(gl.BLEND|gl.DEPTH_TEST)

