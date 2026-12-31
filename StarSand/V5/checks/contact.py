import cv2
from pathlib import Path
import sys
import numpy as np
ncols=int(sys.argv[1])
w=int(sys.argv[2]);h=w*9//16
paths=sorted(Path('checks').glob('play*.jpg'),key=lambda f:int(f.stem[4:]))
pics=[cv2.resize(cv2.imread(str(f)),(w,h),interpolation=cv2.INTER_AREA) for f in paths]
pics+=[pics[-1]]*(-len(pics)%ncols)
cv2.imwrite('checks/'+sys.argv[3]+'.jpg',np.vstack([np.hstack(pics[i:i+ncols]) for i in range(0,len(pics),ncols)]),[1,96])
