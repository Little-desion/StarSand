"""Track local motion over the two passages in each silent plate.
Short interval tracks measure continuity only. They do not imply shared 3D material."""
import cv2 as cv, numpy as np
cv.setNumThreads(2)
def study(path, start, end,step=6):
    cap=cv.VideoCapture(path)
    cap.set(1,start-1)
    prev=None
    rows=[]
    def read():
        ok,pic=cap.read()
        if not ok:raise IOError()
        return cv.cvtColor(cv.resize(pic,(768,432),interpolation=cv.INTER_AREA),cv.COLOR_BGR2GRAY)
    prev=read()
    for i in range(start,end):
        cur=read()
        pts=cv.goodFeaturesToTrack(prev,450,0.006,8,blockSize=7)
        opts=dict(winSize=(23,23),maxLevel=3,criteria=(3,12,.02))
        q,m,err=cv.calcOpticalFlowPyrLK(prev,cur,pts,None,**opts)
        back,n,c=cv.calcOpticalFlowPyrLK(cur,prev,q,None,**opts)
        valid=((m*n).ravel()>0)&(np.linalg.norm((back-pts).reshape(-1,2),axis=1)<.9)
        pos=pts[valid,0]
        flow=q[valid,0]-pos
        if start<250:
            take=(pos[:,1]<312)&(pos[:,1]>76)
        else:take=(abs(pos[:,1]-216)<128)&(abs(pos[:,0]-384)<230)
        if take.sum()>5:
            sub=flow[take]
            v=np.linalg.norm(sub,axis=1)
            rows.append((i,valid.mean(),*np.median(sub,axis=0),np.quantile(v,.90),np.quantile(sub[:,1],.90)-np.quantile(sub[:,1],.1)))
        prev=cur
    cap.release()
    print(path,'seconds, % valid tracks, median dx/dy, speed p90, vertical spread 80%, units px/frame at width 768')
    r=np.asarray(rows)
    for f in range(start,end,step):
        sel=r[(r[:,0]>=f)&(r[:,0]<f+step)]
        print('%.2f'% (f/30.),*np.median(sel[:,1:],axis=0).round(2))
for start,end in [(156,219),(378,466)]:
    for path in ['../V11/render/Crossing74.mp4','render/Crossing74.mp4']:
        study(path,start,end)

