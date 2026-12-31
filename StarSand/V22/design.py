from original import np, load, static, grains, sim, lead, pts, duration, timing, state, sm
from math import sin,cos
def ramp(q):
    a=max(0.,min(1.,q))
    return a*a*(3.-2.*a)
def rig(t):
    u=max(0.,1.-t/8.5)
    # Advance and lower the dolly on one continuous decelerating arc.
    x=2.53+.88*(1.-u**5.5)
    y=.602+4.071*max(0.,1.-t/3.2)**2.2
    z=-13.91+8.58*(1.-u**1.38)
    pitch=.102+.032*ramp(t/3.4)+.265*ramp((t-3.11)/5.97)
    yaw=-.184+1.067*ramp((t-.04)/8.90)
    return np.array([x,y,z]),pitch,yaw
def camera(t,jitter=(.0,.0)):
    eye,a,b=rig(t)
    forward=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    right=np.array([cos(b),0.,-sin(b)])
    up=np.cross(forward,right)
    # Respect the physical sea-plane normal used by the sky renderer.
    roll=-np.arctan2(.055*right[0],up[1]+.055*up[0])
    m=np.array([right*cos(roll)+up*sin(roll),up*cos(roll)-right*sin(roll),forward])
    fl=1.455
    # The focus pull alone uses the grain. Its collision never drives the camera body.
    d=(sm(t)-eye)@forward
    m[0]+=m[2]*jitter[0]/fl
    m[1]+=m[2]*jitter[1]/fl
    return dict(eye=tuple(eye),view=tuple(m.T.ravel()),fl=fl,focus=d-.078)
def project(t):
    c=camera(t)
    M=np.array(c['view']).reshape(3,3).T
    p=state(t)[lead]
    x,y,z=M@(p[:3]-np.array(c['eye']))
    k=c['fl']/z
    return np.array([.5+.5625*x*k,.5-y*k,p[3]*k])
if __name__=='__main__':
    for t in np.arange(0,8.6,.5):print(t,project(t).round(3))

