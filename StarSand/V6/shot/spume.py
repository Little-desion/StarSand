import cv2,numpy as np
from pathlib import Path
def foamtexture():
    cache=Path('assets/foam.npy')
    if cache.exists():return np.load(cache)
    s=1536
    tex=np.zeros((s,s,4),'f')
    rng=np.random.default_rng(154)
    # Froth: polydisperse surface cells and sub-pixel satellite bubbles.
    for _ in range(38000):
        r=min(87.,rng.lognormal(1.63,.906))
        u,v=rng.integers(0,s,size=2)
        if tex[v,u,0]>.03:continue
        b=int(r+3)
        x=np.arange(-b,b+1)
        p=x[None,:]/r;q=x[:,None]/r
        d=np.sqrt(p*p+q*q)
        I=np.ix_((v+x)%s,(u+x)%s)
        cur=tex[I]
        if np.max(cur[:,:,0]*(d<.91))>.03:continue
        a=np.clip((1.-d)*r+.5,0,1)
        vals=np.stack([a,.5+.49*p*a,.5+.49*q*a,a*rng.uniform(.0,1.)],axis=2)
        tex[I]=np.where((a>.004)[...,None],vals,cur)
    m=np.clip(tex*255,0,255).astype('u1')
    np.save(cache,m)
    return m
if __name__=='__main__':print(foamtexture().shape)
