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
for b in (89,94,154,180,208,238,540,675,720,851,951,1152,1179,1258,1440,1627,1789,1884,1905,1944,2061):
    print('join at',b,'mean RGB deltas',d[b-4:b+3].round(2))




