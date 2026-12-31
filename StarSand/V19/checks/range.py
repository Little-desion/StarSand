"""Check shadows and retained facets at normal speed over the final export and V18.
Ignore all text overlays by using only the storm's uncaptioned section."""
import cv2 as cv, sys, numpy as np
def region(name):
    cap=cv.VideoCapture(name)
    assert cap.isOpened()
    cap.set(cv.CAP_PROP_POS_FRAMES,1125)
    rows=[]
    for i in range(105):
        ok,frame=cap.read()
        assert ok
        frame=cv.resize(frame,(960,540),interpolation=cv.INTER_AREA)
        y=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
        ref=cv.GaussianBlur(y,(17,17),3.1)
        dark=ref<93
        high=cv.subtract(y,ref)
        ct=np.mean((high>72)&dark)
        ds=np.percentile(y,[1,10,90,99,99.92])
        rows.append([np.mean(y),np.mean(y<53),np.mean(y>=241),ct,*ds])
    cap.release()
    return np.array(rows)
v18=region('../../output/一粒沙的宇宙史-前110秒-v18.mp4')
v19=region(sys.argv[1])
print('in each window: mean Y, fraction dark, fraction bright, isolated reflections on dark, p1 p10 p90 p99 p99.92')
for a,b in [(0,17),(17,39),(39,60),(54,61),(60,74),(74,93),(93,105)]:
    print('start %.2f end %.2f'%(37.5+a/30.,37.5+b/30.))
    for k,r in enumerate([v18,v19]):
        print('V'+str(k+18),np.round(np.mean(r[a:b],axis=0),5))
for i,d in enumerate([v18,v19]):
    for k in [0,1,2,3]:
        jump=np.diff(d[:,k])
        peak=np.argmax(np.abs(jump))
        print('V%d peak interframe change in column %d at %.3f delta %.4f'%(i+18,k,37.5+peak/30,jump[peak]))

