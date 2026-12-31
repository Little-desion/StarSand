import numpy as np,cv2,sys
cap=cv2.VideoCapture(sys.argv[1])
frames=[]
while True:
    ok,im=cap.read()
    if not ok:break
    frames.append(cv2.resize(im,(320,180),interpolation=cv2.INTER_AREA))
a=np.array(frames)
d=abs(np.diff(a.astype('float32'),axis=0)).mean(axis=(1,2,3))
b=d.reshape((-1,))
print(len(a),'frame count | average diff',d.mean(),'lowest',d.min(),d.argmin(),'peak',d.max(),d.argmax(),'jumps',[(i+1,round(float(d[i]),1)) for i in np.argsort(-d)[:8]])
print('local spikes',[(i+1,round(float(d[i]),1)) for i in range(3,len(d)-3) if d[i]>1.6*np.mean([d[i-2],d[i+2]])])
np.savetxt('checks/'+sys.argv[2]+'.txt',d)
for b in (360,570,720):
    print('join at',b,'mean RGB deltas',d[b-4:b+3].round(2))
for j,indices in enumerate([list(range(0,900,30)),[0,63,84,93,101,117,139,164,175,182,189,194,200,209,227,251,298,333,359,377,397,430,467,495,511], [525,540,555,570,580,591,600,612,621,637,648,658,676,703,720,745,770,784,806,818,832,845,856,880,899]]):
    c=5
    cv2.imwrite('checks/'+sys.argv[2]+str(j)+'.jpg',np.vstack([np.hstack(a[indices[k:k+c]]) for k in range(0,len(indices),c)]),[1,94])
