"""Save the live view and its derivative for the first second of the next chapter."""
import numpy as np
from copper import follow
print('time,x,y,z,tilt,yaw,bank,focal,focus,vx,vy,vz,tilt_rate,yaw_rate,bank_rate,focal_rate,focus_rate')
for n in range(3255,3334):
    t=n/30
    v=(follow(t+.00001)-follow(t-.00001))/.00002
    print(','.join(f'{n:.9f}' for n in np.r_[t,follow(t),v]))
