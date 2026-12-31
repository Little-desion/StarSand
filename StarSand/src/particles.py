from .network import *
def dr(t):
    return -.57+1.31*s(12.7,15.58,t)-.64*s(15.66,18.41,t)
def turn(p,a):
    x,y=p.T
    return np.column_stack([np.cos(a)*x-np.sin(a)*y,np.sin(a)*x+np.cos(a)*y])
def aim(t):
    return np.array([.21*sin((t-13.6)*1.25)+.109*exp(-((t-14.87)/.83)**2),.078*cos(t*1.62)-.082*exp(-((t-14.4)/.74)**2)])
class Stream:
    def __init__(self,ctx):
        self.ctx=ctx
        self.batch=Batch(ctx,'motes',('seg','paint'),60000,'4f 4f')
        rng=np.random.default_rng(319)
        self.seed=rng.random((12,31000))
        self.scatter=rng.normal(size=(31000,3))
        self.trace=np.array([spr(a) for a in np.arange(9,18.6,.005)])
    def strokes(self,a,b,color,radius):
        ok=(abs(b[:,0])<1.07)&(abs(b[:,1])<.63)&(radius>.0001)&(color.sum(axis=1)>.001)&(np.abs(b-a).sum(axis=1)<.74)
        if np.any(ok):
            self.batch.render(np.column_stack((a[ok],b[ok],color[ok],radius[ok])))
    def blast(self,t):
        n=9920
        x,y,z,r,g,h,l,gain,u,v,d,e=self.seed[:,:n]
        def step(t):
            cen=np.array([-.47,-.15])+np.array([.416,.16])*s(-.05,2.7,t)
            zoom=1.22-.75*s(-.4,2.85,t)
            ang=2*pi*x+.21*sin(t*1.4)-.24+.19*t
            ll=(.085+.63*l**3)+((t+3.5*y)*(.13+.91*r**4))%1.92
            ll/=1.4-.89*z
            ang+=.052*ll+.05*t*z
            p=np.column_stack([np.cos(ang),np.sin(ang)])*(ll*zoom)[:,None]
            return cen+p,ll
        b,dst=step(t);a,_=step(t-.023)
        r=(.00074+.006*h**9)*(.49+.92*z)*(.85+.33*dst)
        c=np.where((u<.73)[:,None],[1.,.44,.089],[.31,.72,1.])
        power=(.082+gain**5*2.8)*s(.2,.56,dst)*(1.-s(1.42,2.6,dst))*(1.-s(2.25,3.9,t))*(.5+.5*np.sin(t*7+v*30)**2)
        self.strokes(a,b,c*power[:,None],r)
    def comet(self,t):
        n=4900
        x,y,z,r,g,h,l,gain,u,v,d,e=self.seed[:,:n]
        lag=(x**1.68)*(.88+.4*u)
        head=spr(t)
        def step(t):
            tt=(t-lag-9)*200
            lo=tt.astype(int).clip(0,len(self.trace)-2)
            arr=self.trace[lo]+(tt-lo)[:,None]*(self.trace[lo+1]-self.trace[lo])
            angle=lag*8.55+t*3.34
            freq=lag*(.22+.23*s(11.85,14.7,t))
            track=np.column_stack([np.cos(angle)*freq,np.sin(angle)*freq*.53])
            arc=np.column_stack([np.sin(angle)*freq*.28,np.cos(angle)*freq*.22])
            offset=track+np.where((r<.5)[:,None],arc,-arc)
            eased=arr[:,:2]+offset*.89
            diff=eased-head[:2]
            dff=diff/np.maximum(.002,np.linalg.norm(diff,axis=1))[:,None]
            a=np.column_stack([-dff[:,1],dff[:,0]])
            return eased+self.scatter[:n,:2]*(.019*lag[:,None]+head[2]*.27)+a*((z-.5)*.015)[:,None]
        b=step(t);a=step(t-.018)
        powr=(.055+.72*h**6)*np.exp(-3.21*lag)*s(11.,12.37,t)
        c=np.where((u<.87)[:,None],[1.,.34,.034],[1.,.9,.36])
        self.strokes(a,b,c*powr[:,None],.00093+.0036*g*g+.003*np.exp(-3.*lag))
    def dust(self,t):
        n=21000
        x,y,z,r,g,h,l,gain,u,v,d,e=self.seed[:,:n]
        far=s(13.66,17.61,t)
        def step(t):
            angle=dr(t)
            depth=(z*19.3-(t-12.)*(2.15+1.3*d)-5.*s(12.,15.1,t))%19.3
            a=(x-.5)*14.+.61*sin(t*1.7)
            b=(y-.5)*10.+.26*cos(t*2.34)
            yy=((b+.2*np.sin(a*.7+1.68*t))*(1.-far*.91)-.54*far)
            aa=a+far*.25*(t-15.1)
            points=np.column_stack([aa,yy])/np.maximum(.06,depth)[:,None]
            return turn(points,-angle)+aim(t),depth
        b,q=step(t);a,_=step(t-.027)
        gain=(.08+3.58*l**12)*s(.33,.73,q)*(1.-s(10.3,19.3,q))*(.76-.38*far)*s(9.27,13.8,t)
        gain*=.7+.45*np.sin(t*3.75+g*56)
        size=np.minimum(.041,.00061+(.0016+.021*r**9)/np.maximum(q,.3))
        c=np.where((h<.23+.62*s(12.5,14.9,t))[:,None],[1.,.47,.095],[.23,.64,1.15])
        self.strokes(a,b,c*gain[:,None],size)
    def orbit(self,t):
        n=26700
        x,y,z,r,g,h,l,gain,u,v,d,e=self.seed[:,:n]
        R=.35+3.9*y**1.6
        def step(t):
            angle=dr(t)
            k=s(12.,18.26,t);slope=.88-.805*k
            dist=3.6-1.65*k
            theta=x*2*pi+.46*np.log(.14+R)+.28*(t-12.)*np.maximum(.35,R)**(-.94)
            rr=R+.019*np.sin(theta*2.1+.6)
            z=rr*np.sin(theta)
            height=.039*self.scatter[:n,2]*(rr+.05)+.006
            depth=dist+z*cos(slope)-height*sin(slope)
            p=np.column_stack([rr*np.cos(theta),z*sin(slope)+height*cos(slope)])/np.maximum(.05,depth)[:,None]
            return turn(p,-angle)+aim(t),depth
        b,q=step(t);a,_=step(t-.043)
        gate=np.sin(R*42+3*y)**2
        gain=(.041+gain**10*2.14)*s(.12,.62,q)*(1.-s(2.3,5.52,q))*s(13.4,16.6,t)*(.23+.77*gate)
        size=.00047+(.00073+.0041*h**8)/np.maximum(q,.13)
        c=np.where((v>.21)[:,None],[1.,.54,.26],[.46,.73,1.11])
        self.strokes(a,b,c*gain[:,None],size)
    def detach(self,t,network):
        v,fl=network.xyz(t)
        old,f0=network.xyz(t-.018)
        depth=v[:,2]
        ok=(depth>.46)&(old[:,2]>.46)&(depth<17)
        ok[network.id0]=False
        a=project(old[ok],f0);b=project(v[ok],fl)
        col=np.array([.34,.76,1.2])*(s(11.65,12.91,t)*(1.-s(13.,14.22,t)))
        self.strokes(a,b,np.tile(col,(len(a),1)),.0016+.023/depth[ok])
    def render(self,t,out,lattice):
        out.use();self.ctx.enable(gl.BLEND);self.ctx.blend_func=(gl.ONE,gl.ONE)
        if t<3.94:self.blast(t)
        if 11.6<t<14.22:self.detach(t,lattice)
        if t>9.27:self.dust(t)
        if t>13.4:self.orbit(t)
        if t>11.:self.comet(t)
        self.ctx.disable(gl.BLEND)
