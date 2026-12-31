"""Track the broad colour and light of the crest, independently of individual glints."""
import sys, subprocess as sp, numpy as np, cv2
def read(f,o):
    v=sp.check_output(['ffmpeg','-v','error','-ss',str(o),'-i',f,'-t','12','-an','-vf','scale=320:180:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'])
    return np.frombuffer(v,'u1').reshape(-1,180,320,3).astype('f')/255.
print("time    old   new   diff red-blue-old/new   old/new bright-area   old/new light change")
def summary(z):
    c=z.mean((1,2))
    y=z@np.array([.213,.715,.072],dtype='f')
    d=y.mean((1,2));bright=(y>.9).mean((1,2)); 
    return np.column_stack([d,c[:,0]-c[:,2],bright,np.r_[0,np.abs(np.diff(d))]])
a,b=summary(read('../V18/render/Filament110.mp4',33)),summary(read(sys.argv[1],sys.argv[2]))
for i in range(30,315,6):
    print((i/30+33),*np.stack([a[i:i+6].mean(0),b[i:i+6].mean(0)]).T.ravel().round(3))
for st,end in [(33,36),(36,38),(38,40.5),(40.5,42.5),(42.5,45)]:
    x,y=int((st-33)*30),int((end-33)*30)
    print("From",st,"to",end,"peak single-frame light change",[round(float(np.max(q[x:y,3])),4) for q in (a,b)],"peak blue minus red",[round(float(np.max(q[x:y,1]*-1)),3) for q in (a,b)])

