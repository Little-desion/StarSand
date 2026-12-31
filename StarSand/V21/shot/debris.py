"""A common view transform for the volumetric nebula and its orbiting fragments."""
import numpy as np
import moderngl as gl
from math import sin,cos,pi
from shot.network import s
from shot.tide import eroded
from pathlib import Path
class Belt:
    def __init__(self,ctx):
        self.ctx=ctx
        self.p=ctx.program(vertex_shader=Path('shot/debris.vert').read_text(),fragment_shader=Path('shot/debris.frag').read_text())
        rng=np.random.default_rng(18521)
        self.catalog=[]
        for number,level,a,b,width in [(49000,12,.0011,.0069,.12),(2500,46,.0054,.026,.28),(360,184,.016,.064,.39),(92,891,.028,.078,.44)]:
            seed=rng.uniform(size=(9,number))
            x,y,u,v,h,j,k,t,angle=seed
            radius=.56+4.48*y**.49
            ring=np.where((j>.64)&(radius>1.5),3.33+.244*np.sin(6.283*x*3.)+.53*(y-.5),radius)
            mass=(a+(b-a)*u**4.)*[.603,.52,.34,.292][len(self.catalog)]
            phase=x*pi*2.+v*.03
            height=(h-.5)*width*(1.+2.2*k*k)
            self.catalog.append((ring,phase,height,mass,(.48+.53*j),t*71.,.18+.69*angle))
        self.batches=[]
        for ix,(number,level) in enumerate([(49000,12),(2500,46),(360,184),(100,891)]):
            vertices,indices=eroded(level,rng,2.36)
            buff=ctx.buffer(reserve=(number+7)*32,dynamic=True)
            va=ctx.vertex_array(self.p,[(ctx.buffer(vertices),'3f 3f','location','normal'),(buff,'4f 4f /i','pos','extra')],index_buffer=ctx.buffer(indices))
            self.batches.append((buff,va))
    def render(self,out,t,e,m,o,f,home,rp,field):
        if t<15.04 or t>=29.66:return
        ctx=self.ctx;p=self.p
        out.use();field.use(0);p['dust'].value=0;p['t'].value=t
        sun=m@(-e);p['core'].value=tuple(sun[:2]*f/max(sun[2],.47)+o)
        gain=s(15.04,17.64,t)*(1.-s(28.27,29.66,t))
        ctx.enable(gl.BLEND|gl.DEPTH_TEST)
        ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        ctx.depth_func='<'
        for ix,((buff,va),(rad,angle,height,mass,shape,seed,rate)) in enumerate(zip(self.batches,self.catalog)):
            era=(t-21.)*.64
            w=angle+era*(.56*(rad+.15)**-1.15-.181)
            xx=rad*np.cos(w);zz=rad*np.sin(w)
            yy=height*.716+.017*rad*np.sin(w+1.29+.049*era)
            # Nested scales orbit in the same coordinates and cross the same depth buffer.
            members=(seed<21.)&(ix<3)
            if np.any(members):
                q=rad[members]
                r=.014+.523*((q-.55)/4.52)**2.58
                a=angle[members]+(t-25.)*.034/(r+.06)
                xx[members]=home[0]+r*np.cos(a)
                zz[members]=home[2]+r*np.sin(a)
                yy[members]=home[1]+height[members]*r*2.
            coord=np.column_stack((xx-e[0],yy-e[1],zz-e[2]))
            X,Y,depth=(m@coord.T)
            x=X*f+o[0]*depth;y=Y*f+o[1]*depth
            size=mass*np.where(members,.003+((rad-.55)/4.52)**2.58*.127,.911)
            size=np.where(members,size*(1.+.84*rate),size)
            keep=(depth>size*5.)&(abs(x)<depth*.89+size)&(abs(y)<depth*.501+size)
            keep&=np.where(members,True,abs(rad-2.49)>.314)
            intensity=gain*(1.-s(4.82,8.,depth))*s(size*5.,size*19.,depth)
            intensity*=np.where(members,(1.-s(.35,1.32,depth)),s(.19,.997,depth)*(1.-s(23.9,26.47,t)))
            if ix<2:intensity*=.34+.57*rate
            keep&=intensity>.003
            table=np.column_stack((x,y,depth,size*f,shape,seed,rate,intensity))[keep]
            if not len(table):continue
            table=np.ascontiguousarray(table[np.argsort(-table[:,2])],dtype='f4')
            buff.write(table);va.render(gl.TRIANGLES,instances=len(table))
        ctx.disable(gl.BLEND|gl.DEPTH_TEST)
