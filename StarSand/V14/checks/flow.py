import cv2,sys,numpy as np
from pathlib import Path
movie,stage=sys.argv[1:3]
cap=cv2.VideoCapture(movie)
small=[];big=[]
while True:
    ok,x=cap.read()
    if not ok:break
    small.append(cv2.resize(x,(176,99),interpolation=cv2.INTER_AREA))
    if len(small)-1 in [0,80,141,146,149,167,224,263,270,272,277,328,329,330,333,375,408,464,465,505,609,618,619,701,702,773,783,795,903,969,1019,1104,1111,1123,1146,1202,1212,1216,1228,1229,1241,1289,1290,1345,1433,1434,1459,1494,1508,1512,1524,1534,1564,1627,1712,1739,1740,1747,1770,1821,1837,1860,1880,1900,1926,1943,2020,2078,2079,2110,2139,2165,2208,2219]:
        big.append(cv2.resize(x,(320,180),interpolation=cv2.INTER_AREA))
cap.release()
diff=np.array([np.mean(cv2.absdiff(x,y)) for x,y in zip(small,small[1:])])
ratio=diff/(.16+np.array([np.median(diff[max(i-6,0):i+7]) for i in range(len(diff))]))
print(stage,len(small),'frames')
for what,v in [('change',diff),('local spike',ratio),('stasis',-diff)]:
 ids=np.argsort(-v)[:15];print(what,[(int(i+1),round(float(v[i]),2)) for i in ids])
np.save('checks/'+stage+'diff.npy',diff)
for j in range(0,len(big),20):
 q=big[j:j+20]
 q+=[q[-1]]*(-len(q)%4)
 cv2.imwrite(f'checks/{stage}grid{j}.jpg',np.vstack([np.hstack(q[i:i+4]) for i in range(0,len(q),4)]),[1,95])
for j in range(0,len(small),390):
 q=small[j:j+390:10]
 q+=[q[-1]]*(-len(q)%7)
 cv2.imwrite(f'checks/{stage}pass{j}.jpg',np.vstack([np.hstack(q[i:i+7]) for i in range(0,len(q),7)]),[1,94])

