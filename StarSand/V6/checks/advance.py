import cv2,sys,numpy as np
cv2.setNumThreads(2)
def segment(path):
    w,h=384,216
    cap=cv2.VideoCapture(path)
    fps=cap.get(cv2.CAP_PROP_FPS)
    rows=[]
    yy,xx=np.mgrid[:h,:w]
    for idx in range(424):
        ok,fr=cap.read()
        if not ok:break
        b=cv2.cvtColor(cv2.resize(fr,(w,h),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        sec=idx/fps
        px=(xx-w/2.)/h;py=(yy-h/2.)/h
        if idx:
            F=cv2.calcOpticalFlowFarneback(a,b,None,.5,3,19,3,5,1.1,0)
            # median horizontal flow on both sides and change of separation
            d=(px>0.09)&(px<.64)
            f=(px<-.09)&(px>-.64)
            F*=fps*100/w
            res=[sec]
            for region in [(abs(py)<.37),(-.26<py)&(py<.14),(.18<py)&(py<.42)]:
                left=np.median(F[:,:,0][f&region])
                right=np.median(F[:,:,0][d&region])
                res.extend((round(float(left),3),round(float(right),3),round(float(right-left),3)))
            rows.append(res)
        a=b
    r=np.array(rows)
    print(path.split('/')[-1],'  median horizontal optical flow, % width per second, positive separation = widening. [L R R-L] for full / mid / bottom')
    for a,b in zip([0.,1,2,2.6,3.18,3.6,4.15,4.68,5.11,5.48,5.87,6.5,7.25,8.,8.6,9.3,10.,11.,12.,13.],[1,2,2.6,3.18,3.6,4.15,4.68,5.11,5.48,5.87,6.5,7.25,8.,8.6,9.3,10.,11.,12.,13.,14.08]):
        m=r[(r[:,0]>a)&(r[:,0]<=b)]
        if len(m)<4:continue
        print('%5.2f - %5.2f  '%(a,b),*((' %6.2f'%v) for v in np.median(m[:,1:],axis=0)))
for file in sys.argv[1:]:segment(file)
