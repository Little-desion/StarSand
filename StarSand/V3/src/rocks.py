from .particles import *
from scipy.spatial import ConvexHull
class Rocks:
    def __init__(self,ctx):
        self.ctx=ctx
        self.p=ctx.program(vertex_shader=Path('src/rocks.vert').read_text(),fragment_shader=Path('src/rocks.frag').read_text())
        self.rng=np.random.default_rng(194)
        pos=self.rng.normal(size=(146,3))
        pos/=np.linalg.norm(pos,axis=1)[:,None]
        mesh=pos[ConvexHull(pos).simplices].copy()
        flip=(np.cross(mesh[:,1]-mesh[:,0],mesh[:,2]-mesh[:,0])*mesh[:,0]).sum(1)<0
        mesh[flip]=mesh[flip,::-1]
        mesh=mesh.reshape(-1,3)
        self.mesh=ctx.buffer(mesh.astype('f4'))
        self.buf=ctx.buffer(reserve=12000*32,dynamic=True)
        self.va=ctx.vertex_array(self.p,[(self.mesh,'3f','stone'),(self.buf,'4f 4f /i','world','turn')])
        self.seed=self.rng.random((9,4700))
    def draw(self,t,out,dust):
        if t<14.05:return
        target=aim(t);x,y,z,r,g,h,l,u,v=self.seed
        k=s(12.,18.26,t);slope=.88-.805*k
        dist=3.6-1.65*k
        R=.87+y*3.33
        theta=x*2*pi+.46*np.log(.14+R)+.28*(t-12.)*np.maximum(.35,R)**(-.94)
        z=R*np.sin(theta)
        ht=(h-.5)*(.047+.42*g*g)
        depth=dist+z*cos(slope)-ht*sin(slope)
        pts=turn(np.column_stack([R*np.cos(theta),z*sin(slope)+ht*cos(slope)]),-dr(t))+depth[:,None]*target
        size=(.0024+.025*r**7)*(.62+.82*h)
        visible=(depth>.18)&(depth<2.95)&(np.abs(pts[:,0])<depth+size)&(np.abs(pts[:,1])<depth*.52+size)
        wt=s(14.05,15.76,t)*s(.18,.44,depth)*(1.-s(1.52,2.94,depth))
        table=np.column_stack([pts,depth,size,.46+.47*u,3.1*l-1.35,wt,113.*v])[visible]
        pairs=[]
        for when,direction,seed in [(15.19,-1,3.3),(16.5,1,42.1)]:
            a=t-when
            if abs(a)<.76:
                z=.81-.52*a
                y=-.515+.09*sin(a*4.)+.28*a
                pairs.append([(-.37+a*1.76)*direction,y*z,z,(.071 if when<16. else .151),.6,1.74,1.,seed])
        if pairs: table=np.vstack([table,pairs])
        table=np.ascontiguousarray(table[np.argsort(-table[:,2])],dtype='f4')
        if len(table)==0:return
        out.use();dust.use(0)
        self.ctx.front_face='cw';self.ctx.enable(gl.BLEND|gl.CULL_FACE);self.ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        self.buf.write(table);self.p['dust'].value=0;self.p['t'].value=t;self.p['focus'].value=tuple(target)
        self.va.render(gl.TRIANGLES,instances=len(table))
        self.ctx.disable(gl.BLEND|gl.CULL_FACE);self.ctx.front_face='ccw'
