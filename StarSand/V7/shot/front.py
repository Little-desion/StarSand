"""A corrugated ejecta front, depth-sorted by the moment each clump passes the lens.
All coordinates live in the expanding shell, not in the film plane.
"""
from pathlib import Path
import numpy as np, cv2

def cloud():
    rng=np.random.default_rng(24201)
    families=[]
    # (time of passage, count, grain radius, lateral scale, drift)
    for row,(tau,n,sz,d,v) in enumerate([
        (4.105,46500,.87,.9,-.094),(4.41,75400,.91,.87,.11),
        (4.77,118000,1.,.967,-.061),(5.09,143000,1.06,1.,.045),
        (5.42,128000,1.,1.01,.074),(5.73,97100,1.06,.975,-.049),
        (6.02,71500,1.06,1.,.094),(6.26,33600,1.03,1.06,.12),
        (6.52,19000,1.,1.,.04),(6.84,12500,.94,1.18,.076)]):
        x,y=rng.uniform(-1.,1.,(2,n))
        x*=.742*d;y*=.464*d
        # Shared turbulent displacements fold a smooth shell into knots and wisps.
        def noise(x,y,freq):
            k=rng.random((96,96),dtype=np.float32)
            return cv2.remap(k,np.float32(51.+x*freq).reshape(-1,100),np.float32(47.+y*freq).reshape(-1,100),
                 cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP).reshape(-1)-.5
        phase=rng.uniform(-4.,4.)
        a=noise(x,y,3.73)
        b=noise(y,x,5.66)
        curl=noise(x+.16*a,y+.17*b,12.)
        curl2=noise(y+.14*a,x+.16*b,15.)
        k=noise(x+.02*b,y-.13*curl2,41.)
        k2=noise(y,x,38.)
        dx=.169*a+.072*curl+.023*k
        dy=.17*b+.078*curl2+.026*k2
        x+=dx+.056*np.sin(phase+9*y)
        y+=dy+.055*np.sin(phase*1.33+10*x)
        thorn=noise(x+.056*curl,y+.062*curl2,18.)
        ridge=noise(x+.068*b+.038*k,y+.067*a+.042*curl,6.4)
        q=rng.normal(0,1,n)
        arc=.118*np.sin(5.6*x+phase)*np.cos(5.7*y-phase)
        z=tau+arc+.06*a+.14*b+.062*ridge+.041*q+.037*curl
        # Dense, cooler knots next to broken ionized seams. Keep the large-scale
        # field attached to the same moving particles for temporal coherence.
        band=1.41*ridge+.53*thorn-.63*curl+.31*a+.082*q
        fil=np.exp(-np.abs(band-.166)*10.7)
        heat=.67*a-.43*b+.28*k+.374*ridge+.19*thorn+.177*curl+.445*fil
        hue=rng.uniform(.12,.85)+.51*b-.32*thorn+.087*q
        vx=v+.023*np.sin(phase+9*y)-.084*curl2+.032*k2+.011*rng.normal(size=n)
        vy=.054*np.cos(phase+7*x)+.093*curl-.028*b+.014*rng.normal(size=n)
        r=sz*(.000948+.00151*rng.random(n)**1.6+.00415*rng.random(n)**9.8)
        idx=rng.random(n)<.013
        r[idx]*=rng.uniform(1.4,2.8,idx.sum())
        attrs=rng.random((n,4))
        families.append(np.column_stack([x,y,z,r,vx,vy,heat,hue,attrs]).astype('f4'))
    data=np.vstack(families)
    return np.ascontiguousarray(data[np.argsort(-data[:,2])])

class Front:
    def __init__(self,ctx,gl,size):
        self.ctx=ctx; self.gl=gl; self.size=size
        self.p=ctx.program(vertex_shader=Path('shot/front.vert').read_text(),fragment_shader=Path('shot/front.frag').read_text())
        a=cloud()
        print('Front particles',len(a),flush=True)
        # Cull entire slabs once behind the lens or if not yet lit.
        self.bs=16384
        self.groups=[]
        unit=ctx.buffer(np.array([[-1,-1],[1,-1],[-1,1],[1,1]],'f4'))
        for i in range(0,len(a),self.bs):
            buf=ctx.buffer(a[i:i+self.bs])
            m=ctx.vertex_array(self.p,[(unit,'2f','quad'),(buf,'4f 4f 4f /i','point','move','rnd')])
            self.groups.append((a[i,2],a[min(i+self.bs,len(a))-1,2],m,len(a[i:i+self.bs])))
    def draw(self,dest,t):
        if not (3.18<t<6.92):return
        dest.use()
        gl=self.gl
        self.p['t'].value=t
        self.p['pix'].value=1./self.size[1]
        self.ctx.enable(gl.BLEND)
        self.ctx.blend_func=(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)
        for maxZ,minZ,mesh,n in self.groups:
            u=np.clip((t-3.86)/.93,0,1)
            march=t-.47*(t-4.19)*u*u*(3-2*u)
            if maxZ>march+.061 and minZ<march+1.89:
                mesh.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)
        self.ctx.disable(gl.BLEND)



