import cv2,numpy as np
from pathlib import Path
folder=Path('../../../output')
caps=[cv2.VideoCapture(str(folder/('一粒沙的宇宙史-'+which+'.mp4'))) for which in ['跟拍试镜','贴沙跟拍试镜','运镜对照']]
assert all(c.get(cv2.CAP_PROP_FPS)==30. for c in caps)
scores=[]
for i in range(255):
 a,b,ab=[c.read()[1] for c in caps]
 assert a.shape==b.shape==(1080,1920,3) and ab.shape==(1448,1280,3)
 if i%12==0 or i==254:
    scores.append([np.mean(cv2.absdiff(cv2.resize(src,(1280,720),interpolation=cv2.INTER_LANCZOS4),dest)) for src,dest in ((a,ab[:720]),(b,ab[-720:]))])
assert all(not c.grab() for c in caps)
print('255 frames per sample; match of top with old, bottom with new: mean /255',np.mean(scores,axis=0),'maximum',np.max(scores,axis=0))
assert np.max(scores)<5
for c in caps:c.release()

