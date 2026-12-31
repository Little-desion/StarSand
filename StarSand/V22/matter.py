"""Periodic multiscale density, vorticity and an advected detail map."""
import numpy as np
from scipy import ndimage
from pathlib import Path
out=Path('render/matter.bin')
def build():
    N=160
    coords=np.mgrid[:N,:N,:N].astype('f')/N
    gen=np.random.default_rng(74619)
    def layer(g,c=coords):
        v=gen.normal(0,1,(g,)*3).astype('f')
        return ndimage.map_coordinates(v,c*g,order=1 if g>=56 else 3,mode='grid-wrap')
    def band(r):
        g=layer(r)+.47*layer(2*r)+.26*layer(4*r)+.145*layer(8*r)
        return g/g.std()
    field=np.stack([band(4),band(5),band(4)])
    curl=np.empty_like(field)
    for i in range(3):
        def diff(i,j):return np.roll(field[i],-1,axis=j)-np.roll(field[i],1,axis=j)
        curl[i]=diff((i+1)%3,(i+2)%3)-diff((i+2)%3,(i+1)%3)
    curl*=.013/curl.std()
    v=coords+field*.037+curl
    wisps=layer(6,v)+.59*layer(13,v)+.25*layer(24,v)+.14*layer(61,v)
    density=band(7)
    raw=np.stack([field[0],field[1],density,wisps/wisps.std()],axis=-1)
    np.clip(128.+raw*45,0,255).astype('u1').tofile(out)
if __name__=='__main__':build()

