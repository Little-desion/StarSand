"""Track flicker and local changes after the final edit, at two different spatial scales.
The metric is the share of pixels moving by >15/255 between frames in a half-res scan.
It also sees pans and light changes, so compare identical time ranges and camera paths.
"""
from pathlib import Path
import numpy as np,subprocess as sp,cv2 as cv,sys
prev='../../output/一粒沙的宇宙史-前110秒-v19.mp4'
def local(path):
    raw=sp.check_output(['ffmpeg','-v','error','-ss','36','-i',path,'-t','7.1','-an','-vf','scale=960:540:flags=area,format=gray','-f','rawvideo','-'])
    frames=np.frombuffer(raw,'u1').reshape((-1,540,960))
    assert len(frames)>=211
    values=[]
    for a,b in zip(frames,frames[1:]):
        diff=cv.absdiff(a,b)
        small=cv.resize(a,(24,14),interpolation=cv.INTER_AREA)
        nxt=cv.resize(b,(24,14),interpolation=cv.INTER_AREA)
        coarse=cv.absdiff(small,nxt)
        values.append(((diff>15).mean(),(diff>45).mean(),diff.mean(),coarse.mean(),a.mean(),(a>246).mean(),(a<22).mean()))
    return np.asarray(values)
A,B=local(prev),local(sys.argv[1])
print('raw share abs>15, abs>45, mean abs diff, coarse abs diff, mean, white, black')
for start,end in [(36,36.7),(37.0,37.5),(37.85,38.25),(38.82,39.27),(39.75,40.25),(40.37,40.76),(40.8,41.18),(41.3,41.83),(42.10,42.50),(42.5,43.)]:
    a=round((start-36.)*30)
    b=round((end-36.)*30)
    for i,d in enumerate([A,B]):
        print('%.2f…%.2f V%d'%(start,end,19+i),' '.join('%.4f'%k for k in d[a:b].mean(axis=0)))
for i,d in enumerate([A,B]):
    l=np.abs(np.diff(d[:,4]))
    print('V%d strongest change in mean light at %.3f = %.2f/255, max fraction over 246 = %.4f'%(19+i,36.+np.argmax(l)/30.,np.max(l),d[:,5].max()))

