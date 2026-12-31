# Mapzen Terrarium elevations in kilometres. Add a sub-grid rocky relief for the close passes.
import numpy as np, cv2
rng=np.random.default_rng(634)
a=np.load('assets/height.npy')
b=cv2.resize(a,(4096,4096),interpolation=cv2.INTER_CUBIC)
ao=np.zeros_like(a)
for size,weight in [(3,.29),(11,.27),(32,.29),(104,.24)]:
    blur=cv2.GaussianBlur(a,(0,0),size)
    ao+=np.clip(.57+1.76*(a-blur)/(.03374*size),0,1)*weight
ao=cv2.resize(ao,(4096,4096))
sx=.03374/2
def surface(n,h=1.):
    return cv2.resize(rng.normal(size=(round(n*h),n)).astype('f'),(4096,4096),interpolation=cv2.INTER_CUBIC)
d1,d2=np.gradient(b,sx)
slope=np.minimum(1.1,.13+np.sqrt(d1*d1+d2*d2)*1.29)
del d1,d2
b+=slope*(.0038*surface(382)+.0028*surface(790)+.0024*surface(1602)+.0019*surface(3080)+.0008*surface(4096))
# Directional slope visibility for the low setting sun.
shadow=b.copy()
for off in [1,2,4,8,16,32,64,128,256,512,1024]:
    cast=np.roll(shadow,(round(-off*.58),off),axis=(0,1))-sx*off*.347
    np.maximum(shadow,cast,out=shadow)
    del cast
shadow=np.clip(1.-(shadow-b)/.031,0.,1.)
np.save('assets/relief.npy',np.stack([b,shadow,ao,slope],axis=-1).astype('f4'))
print('DEM written')

