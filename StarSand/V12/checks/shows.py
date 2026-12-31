import cv2,sys,numpy as np
movie=sys.argv[1]
out=sys.argv[2]
v=cv2.VideoCapture(movie)
print(movie,v.get(7))
prev=[]
for j in range(min(int(v.get(7)),625)):
    ok,im=v.read()
    assert ok
    prev.append(cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(384,216),interpolation=cv2.INTER_AREA))
samples=np.stack(prev).astype('f')
mean=samples.mean((1,2))
diff=np.abs(np.diff(samples,axis=0)).mean((1,2))
def show(a,b):
 print(a,b,'jump',max(abs(np.diff(mean[a:b]))).round(2),'contrast',min(diff[a:b]).round(2),max(diff[a:b]).round(2),'frame',np.argmax(diff[a:b])+a+1)
for a,b in [(110,130),(145,191),(228,240),(308,342),(340,389),(395,417),(417,443),(448,489),(481,550),(550,571),(575,594)]:show(a,b)
for j in [117,118,146,234,235,329,330,331,433,435,436,437,439,460,465,554,555,564,565,582,583]:print(j,round(float(mean[j]),2),round(float(diff[j-1]),2))
for a,b in [(139,233),(325,428),(428,478),(477,566),(550,594)]:
 p=[prev[i] for i in np.linspace(a,b,18).round().astype('i')]
 cv2.imwrite('checks/'+out+str(a)+'.jpg',cv2.resize(np.concatenate([np.concatenate(p[i:i+6],axis=1) for i in range(0,len(p),6)]),(1200,339),interpolation=cv2.INTER_AREA))

