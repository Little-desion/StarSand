import cv2, numpy as np,sys
cap=cv2.VideoCapture(sys.argv[1])
i=int(sys.argv[2]) if len(sys.argv)>2 else 0
a=i
if not i:cap.set(1,90);i=90
images=[]
while i<=230:
 ok,fr=cap.read()
 if not ok:break
 im=cv2.resize(fr,(384,216),interpolation=cv2.INTER_AREA)
 images.append(im);i+=1
p=np.asarray(images)
d=np.zeros((len(p),))
d[1:]=np.mean(np.abs(np.diff(p.astype('f'),axis=0)),axis=(1,2,3))
if a==0:a=90
gray=p.mean((1,2,3))
print('luma')
for j in range(0,len(p),10):print(round(float((a+j)/30),2),*[int(x) for x in gray[j:j+10]])
print('greatest changes: frame, seconds, difference, delta-light')
for n in np.argsort(-d)[:10]: print(n+a,round(float((n+a)/30),2),round(float(d[n]),1),round(float(gray[n]-gray[n-1]),1))
