"""Playback detail sheet and join pairs sampled directly from the delivery file."""
import sys,cv2,numpy as np, os
from pathlib import Path
cap=cv2.VideoCapture(sys.argv[1]);cv2.setNumThreads(1)
d=Path('checks')
cues=[int(round(t*30)) for t in [0,2.9,4.27,5.,5.5,6.,6.6,7.4,8.72,11.98,15.15,16.26,19.37,20.36,21.38,22.86,25.,28.6,30.64,32.78,35.91,37.92,40.23,41.57,43.7,45.21,47.56,48.75,49.52,51.68,53.907,55.923,56.93,58.995,61.653,63.55,64.886,66.04,67.899,68.463,70.761,72.21,73.63,73.96667]]
joins=[89,154,238,540,675,851,1152,1440,1627,1884,1944,2062]
pairs=[n+k for n in joins for k in [-1,0]]
alt=[268,369,688,1059,1663,1809,1983]
compare=[round(30*t) for t in (3.86,4.31,4.77,5.15,5.47,5.79,6.14,6.72)]
scan=set(cues+pairs+alt+compare)
tiles={}
for i in range(2220):
    ok=cap.grab()
    assert ok
    if i not in scan:continue
    f=cap.retrieve()[1]
    tiles[i]=cv2.resize(f,(432,243),interpolation=cv2.INTER_AREA)
    if i in alt or i in (150,180,2219,0):
        cv2.imwrite(str(d/f'proof-{i:04d}.jpg'),f,[1,96])
cap.release()
def montage(filename,ids,cols=4,w=346):
    h=int(w*9/16)
    images=[cv2.resize(tiles[k],(w,h),interpolation=cv2.INTER_AREA) for k in ids]
    while len(images)%cols: images.append(images[-1])
    combo=np.vstack([np.hstack(images[k:k+cols]) for k in range(0,len(images),cols)])
    cv2.imwrite(str(d/filename),combo,[1,95])
montage("P1.jpg",cues[:16],4,353)
montage("P2.jpg",cues[16:28],4,353)
montage("P3.jpg",cues[28:],4,353)
montage("P4.jpg",pairs,4,279)
montage("P5.jpg",alt+[2219],2,422)
prior=cv2.VideoCapture('../../output/一粒沙的宇宙史-开篇18秒-v6.mp4')
for i in range(221):
    prior.grab()
    if i in compare:
        tiles[i+3000]=cv2.resize(prior.retrieve()[1],(432,243),interpolation=cv2.INTER_AREA)
montage("density-before-after.jpg",[n+k for n in compare for k in (3000,0)],2,389)
prior.release()
print("Full film checked",len(scan),"distinct frames.")
