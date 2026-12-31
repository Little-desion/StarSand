from pathlib import Path
import cv2, numpy as np,subprocess as sp
from concurrent.futures import ThreadPoolExecutor
def load(pair):
    x,y=pair
    dest=Path(f'assets/maps/{x}-{y}.png')
    if not dest.exists():
        sp.run(["curl","--retry","3","-sfL","--max-time","30",f'https://elevation-tiles-prod.s3.amazonaws.com/terrarium/12/{x}/{y}.png',"-o",str(dest)],check=True)
    a=cv2.imread(str(dest),1).astype('f')
    return a[:,:,0]/256.+a[:,:,1]+256*a[:,:,2]-32768.
xs,ys=range(3033,3041),range(1711,1719)
with ThreadPoolExecutor(max_workers=6) as pool:
    chunks=list(pool.map(load,[(x,y) for y in ys for x in xs]))
height=np.array(chunks).reshape(len(ys),len(xs),256,256).transpose(0,2,1,3).reshape(2048,2048)
height=height[::-1].copy()*.001
print(height.min(),height.max(),np.unravel_index(height.argmax(),height.shape))
np.save("assets/height.npy",height)
v,u=np.gradient(height/.03374)
l=(u*.71+.49-v*.63)/(u*u+v*v+1.)**.5
cv2.imwrite('checks/survey.jpg',cv2.resize((np.clip(65.+124*l+(height-5.)*23.,0,255)).astype('u1')[::-1],(768,768)))
