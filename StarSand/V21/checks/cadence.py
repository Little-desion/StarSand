"""Test animation clock, camera velocity, and evidence of duplicate frames in the actual film."""
import subprocess as sp, math, numpy as np, sys
from pathlib import Path
import cv2
def clock(path):
 src=Path(path).read_text()
 env={'math':math}
 exec(src[src.index('def smooth('):src.index('def jitter(')].split('def samples(')[0],env)
 exec(src[src.index('def shore('):src.index('def beach(')].split('exec(')[0],env)
 return env['shore']
def cmp(f):
 data=sp.check_output(['ffmpeg','-v','error','-ss','40','-i',f,'-t','10','-an','-vf','scale=448:252:flags=area,format=gray','-f','rawvideo','-'])
 gray=np.frombuffer(data,'u1').reshape(-1,252,448)
 assert len(gray)==300
 pts=np.arange(1200,1499)/30
 q=np.mean(np.abs(np.diff(gray.astype('float32'),axis=0)),axis=(1,2))
 print(f,'unique adjacent frames',sum(q>0),'of',len(q),'minimum', round(float(q.min()),2))
 assert q.min()>.1
 # Measure motion in foreground only. Corners are reselected each frame as they disappear.
 moves=[]
 for a,b in zip(gray[:-1],gray[1:]):
    p=cv2.goodFeaturesToTrack(a[112:],maxCorners=200,qualityLevel=.014,minDistance=8)
    p[:,:,1]+=112
    dst,ok,err=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(17,17),maxLevel=2)
    keep=(ok[:,0]>0)&(err[:,0]<23.)
    mags=np.linalg.norm((dst-p)[:,0,:],axis=1)[keep]
    moves.append(np.median(mags) if len(mags)>3 else np.nan)
 print('sec, mean frame difference, median track motion (px @ 448w)')
 for t in np.arange(40,50,.5):
    sl=(pts>=t)&(pts<t+.5)
    print('%5.1f   %5.2f   %5.2f'%(t,q[sl].mean(),np.nanmedian(np.array(moves)[sl])))
 return q
old,new=map(clock,['../V20/camera.py','camera.py'])
for t in (40.,40.32,41.,41.5,42.,42.29,42.45,42.75,43.,43.5,44.,45.,46.,46.6):
 print('time %.2f, prior %.4f, current %.4f'%(t,*[(s(t+.0001)-s(t-.0001))/.0002 for s in (old,new)]))
times=np.arange(1210,1401)/30
assert np.max(abs(np.diff([new(t) for t in times])*30-1))<1.e-8
print('Simulation time equals elapsed time throughout flight and landing.')
for f in sys.argv[1:]:cmp(f)
