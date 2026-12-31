import cv2,sys,numpy as np
cv2.setNumThreads(1)
cap=cv2.VideoCapture('render/Lens74.mp4')
movie=cv2.VideoCapture(sys.argv[1])
times=[]
for idx in range(2220):
    y1,x1=cap.read()
    y2,x2=movie.read()
    assert y1 and y2 and x1.shape==x2.shape
    raw=cv2.resize(x1,(320,180),interpolation=cv2.INTER_AREA).astype('f')
    out=cv2.resize(x2,(320,180),interpolation=cv2.INTER_AREA).astype('f')
    dif=np.abs(raw-out)
    times.append([idx, idx/30, dif[:124].mean(),dif[145:161,91:228].mean(),dif[145:161,91:228].max(),dif[145:161,91:228].std()])
times=np.array(times)
print('frames',len(times),'out-of-verse area mean difference %.2f, largest %.2f at %.3f s' % (times[:,2].mean(),times[:,2].max(),times[times[:,2].argmax(),1]))
ind=(times[:,5]>7)
for i in np.nonzero(np.diff([0,*ind,0]))[0].reshape(-1,2):
    print('high-contrast subtitle from %.3f to %.3f'%(i[0]/30,i[1]/30))
print('image delta >3',times[times[:,2]>3.,0][:20])
np.savetxt('checks/frame_difference.tsv',times,fmt=['%i','%.4f','%.3f','%.3f','%.3f','%.3f'],delimiter='\t',header='frame\tsec\tmean\tcaption_mean\tcaption_max\tcaption_sd')




