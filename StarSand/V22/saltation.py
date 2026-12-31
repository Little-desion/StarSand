"""Small fragments in the outflow find a point on the local bed, skip, and settle.
Positions and scales are in beach coordinates. High grains are sampled from the
same population as the immobile grains. Two larger grains keep separate paths."""
from scipy.spatial import cKDTree
r20=np.random.default_rng(712220)
strand=static[(static[:,0]>-5.)&(static[:,0]<11.)&(static[:,2]>-9.6)&(static[:,2]<4.5)]
highs=strand[(strand[:,3]>.095)&(strand[:,3]<.215)]
n20=1472
landing=highs[r20.choice(len(highs),n20,replace=False)]
seed20=r20.random((n20,12))
mobile20=seed20.copy()
mobile20[:,8:]=Rotation.random(n20,random_state=r20).as_quat()
mobile20[:,3]=np.clip(landing[:,3]*(.298+.336*seed20[:,3]),.023,.098)
mobile20[:,7]=landing[:,7]
centre=landing[:,:3].copy()
centre[:,1]+=.91*landing[:,3]+.76*mobile20[:,3]
hits=40.48+.76*seed20[:,1]+.145*seed20[:,0]+.216*np.maximum(0.,landing[:,2]/4.)
vel=2.79+2.17*seed20[:,5]
tan=.147+.352*seed20[:,2]
def sculpt(x,z,t):
    h=t-38.61
    line=-13.47+5.4*h+.368*h**3+.774*x-.53*np.sin(.861*x+3.)-.18*np.sin(x*2.27)
    d=np.maximum(.0,z-line)
    def smoothvec(x):
        q=np.clip(x,.0,1.)
        return q*q*(3.-2.*q)
    return -4.4*(1.-smoothvec((t-38.98)/2.31))-d*(.128+.245*d)*(1.-smoothvec((t-41.15)/.775))
# Record the reference bed at contact. The two hops each lose normal and tangential speed.
floor20=centre[:,1]+sculpt(centre[:,0],centre[:,2],hits)
flight=.274+.123*seed20[:,0]
rise=.184+.362*seed20[:,6]
def runout(t):
    b=mobile20.copy()
    d=t-hits
    fall=np.maximum(.0,-d)
    after=np.maximum(.0,d)
    phase=np.clip(after/flight,0.,1.)
    phase2=np.clip((after-flight)/(.515*flight),0.,1.)
    arc=4.*rise*phase*(1.-phase)+.84*rise*phase2*(1.-phase2)
    dx=vel*(-fall+.134*(1.-np.exp(-5.08*after)))
    sidewave=.245*np.sin(2.42*fall+centre[:,2]*1.714)*np.minimum(1.,2.*fall)
    b[:,0]=centre[:,0]+dx+sidewave
    b[:,2]=centre[:,2]-dx*tan-.37*sidewave
    loft=(4.*rise/flight+.96)*fall-1.35*fall**2
    landingY=centre[:,1]-.225*dx+sculpt(b[:,0],b[:,2],t)+arc
    b[:,1]=np.where(d<=0.,floor20+loft-.229*dx+sidewave,landingY)
    b[:,3]*=np.clip(1.-(fall-1.01)/.64,0.,1.)
    b[:,1]-=.31*np.clip((d-1.64*flight)/.31,0.,1.)**2
    b[:,3]*=(1.-smooth(42.14,42.384,t))
    return b

