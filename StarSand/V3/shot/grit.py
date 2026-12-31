"""Height, translucency and albedo lookup from periodic, irregular mineral grains."""
import numpy as np,cv2
from scipy.spatial import cKDTree
from pathlib import Path
def material():
    p=Path('assets/littoral.npy')
    if p.exists():return np.load(p)
    rng=np.random.default_rng(63414)
    sz=1536; pitch=6.
    grid=np.mgrid[:sz:pitch,:sz:pitch].reshape(2,-1).T
    pts=(grid+rng.uniform(-.55,.55,grid.shape)*pitch)%sz
    tr=cKDTree(pts,boxsize=sz)
    types=rng.random((len(pts),3))
    tex=np.empty((sz,sz,4),'f')
    for y in range(0,sz,96):
        coords=np.mgrid[y:y+96,:sz].reshape(2,-1).T
        dst,idx=tr.query(coords,k=3,p=2.65,workers=4)
        mat=types[idx[:,0]]
        d0,d1,d2=dst.T
        j=.19*rng.random(len(d0))
        elev=.072+.61*(1.-np.minimum(1.,d0/(d1+.02))**1.91)**.66
        elev=elev*(.46+.53*mat[:,0])+j+.17*np.clip(.1*(d2-d0),0,1)
        tex[y:y+96]=np.column_stack([elev,mat]).reshape(96,sz,4)
    tex[:,:,0]=cv2.GaussianBlur(tex[:,:,0],(3,3),.49)
    tex=(np.clip(tex,0,1)*255).astype('u1')
    np.save(p,tex);return tex
if __name__=='__main__':print(material().shape)
