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
for j,indices in enumerate([list(range(0,540,15)),[56,59,62,67,78,93,101,104,105,106,114,119,132,142,158,182,207,216,230,232,236,239,242,244,250,265,282,294,309,326,337,350,366,380,402,414],[18,48,91,109,173,197,215,257,289,314,341,369,399,413,436,445,454,467,482,498,510,521,533,539]]):
    c=4 if j==2 else 6
    cv2.imwrite('checks/'+sys.argv[2]+str(j)+'.jpg',np.vstack([np.hstack(a[indices[k:k+c]]) for k in range(0,len(indices),c)]),[1,92])
