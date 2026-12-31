"""Focus and occlusion test in the projected 3D path of mineral 1252."""
import cv2
import sys
import subprocess as sp
exec(open('checks/trace.py').read().split('if __name__')[0])
file=sys.argv[1]
out=sys.argv[2]
X=[]
frames=[1206+i*6 for i in range(36)]
proc=sp.Popen(['ffmpeg','-nostdin','-v','error','-ss','40','-i',file,'-an','-frames:v','223','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
for f in range(1200,1423):
 b=proc.stdout.read(1920*1080*3)
 if f in frames:
    x,y=np.round(np.array([960,540])+sample(f/30)[2]*np.array([1,-1])).astype('i')
    a=np.frombuffer(b,dtype='uint8').reshape(1080,1920,3)[y-78:y+78,x-103:x+103]
    print(round(f/30,2),x,y, 'Y',round(float(np.mean(a[65:91,90:116]))))
    X.append(cv2.resize(a,(158,120),interpolation=cv2.INTER_AREA))
assert proc.wait()==0
grid=np.vstack([np.hstack(X[i:i+6]) for i in range(0,len(X),6)])
cv2.imwrite('checks/'+out+'.jpg',grid,[1,95])
