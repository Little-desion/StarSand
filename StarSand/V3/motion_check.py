"""Estimate the amount of screen travel. Includes motion of objects and light, not just the optical axis."""
import cv2,numpy as np,sys
cv2.setNumThreads(2)
def measure(path):
    cap=cv2.VideoCapture(path)
    fps=cap.get(cv2.CAP_PROP_FPS)
    w,h=384,216;vals=[]
    for i in range(900):
        if not cap.grab():break
        if i%2:continue
        ok,frame=cap.retrieve()
        if not ok:break
        b=cv2.cvtColor(cv2.resize(frame,(w,h),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        if i:
            flow=cv2.calcOpticalFlowFarneback(a,b,None,.5,3,19,3,5,1.2,0)
            # Skip the subtitle band, also exclude very edges. 
            z=np.linalg.norm(flow[18:165,42:342],axis=2)*(100.*fps/(2*w))
            vals.append([i/fps,*np.percentile(z,[50,80])])
        a=b
    v=np.array(vals)
    print(path.split('/')[-1],len(v),'2-frame intervals, abs. displacement as % width per sec')
    for t0,t1 in [(0,2.3),(2.3,3.4),(3.4,6.8),(6.8,10.8),(10.8,13.3),(13.3,15.7),(15.7,18),(0,18),(18,21),(21,24),(24,27),(27,30),(0,30)]:
        crop=v[(v[:,0]>t0)&(v[:,0]<=t1)]
        print(t0,t1, *np.median(crop[:,1:],axis=0).round(2))
    return v
for f in sys.argv[1:]:measure(f)
