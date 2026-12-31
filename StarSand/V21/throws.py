"""Positions are expressed in the freely falling camera frame, in mm."""
import numpy as np,cv2
from scipy.interpolate import PchipInterpolator
from pathlib import Path
traverse=PchipInterpolator([3.06,3.23,3.41,3.62,3.92,4.2,4.45,4.67,4.90,5.15,5.4,5.66,6,6.4,6.83,7.26,7.5,8.2],
 [2260.,1310.,664.,341.,161.,107.,75.,52.,36.,23.,13.,7.2,3.33,1.1,.27,.024,0.,0.])
if __name__=='__main__':
    rng=np.random.default_rng(9217)
    allrows=[]
    fields=rng.standard_normal((12,128,128)).astype('f')
    for j,(epoch,width,N,rms) in enumerate([
      (3.78,245,59000,.146),(4.035,154,93000,.143),(4.26,108,113000,.130),
      (4.49,76,118000,.122),(4.72,51,99000,.118),(4.967,37,93000,.101),
      (5.18,28,64000,.088),(5.35,21,35000,.079),(5.53,16,11000,.078),
      (5.71,13,3800,.080),(5.90,11,750,.093),(6.05,10,105,.103)]):
        def u():return rng.random(N)
        def g():return rng.normal(size=N)
        x=g()*.62;y=g()*.413
        def fb(k,f):
            a,b=x*f+32+j*4.5,y*f+29
            return cv2.remap(fields[k],a.astype('f').reshape(-1,10 if N%10==0 else 5),b.astype('f').reshape(-1,10 if N%10==0 else 5),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP).reshape(-1)
        x+=.069*fb(0,4)+.030*fb(1,14)+.011*fb(2,46)
        y+=.094*fb(3,3.3)+.025*fb(4,19)+.008*fb(5,43)
        ridge=.55*x+.053*np.sin(x*6+j)+.07*fb(1,4.6)
        cloud=u()<.44
        y[cloud]=ridge[cloud]+y[cloud]*.36
        p=.34*fb(7,2.7)+.14*fb(6,6.5)+.069*fb(8,22)
        heat=np.clip(.456+p+.14*g()+.16*np.exp(-((y-ridge)/.146)**2),.01,1.)
        color=.45*fb(10,1.7)+.15*fb(9,4.2)+.086*fb(2,15)+.07*g()
        s=np.clip(epoch+.058*g()+.092*fb(11,2.4)-.053*x+.044*fb(4,7),epoch-.3,epoch+.28)
        cx=width*(x+.062*np.sin(2.2*j)-.048)
        cy=width*(y-.059*np.cos(1.7*j)+.008)
        r=rms*np.clip(np.exp(.548*g()-.262),.165,2.34)
        vz=(.074*width+5.)*(.63+.76*u())
        vx=(.095*width*fb(0,3)+.039*width*g()+.07*width*x+1.35)
        vy=(.083*width*fb(4,2.1)+.036*width*g()+.06*width*y-1.89)
        # grains whose paths intersect the lens are diverted just outside it
        use=np.hypot(cx,cy)>.54+r*1.94
        z=traverse(s)
        rows=np.column_stack([cx,cy,-z,r,vx,vy,vz,s,heat,color,u(),u()])
        allrows.append(rows[use])
    data=np.vstack(allrows).astype('f')
    np.save('checks/throws.npy',data[np.argsort(data[:,7])])
    print(len(data))

