"""Compare the final master to its approved silent plate, away from caption overlays."""
import numpy as np,cv2,sys
import subprocess as sp
def read(file):
    raw=sp.check_output(['ffmpeg','-v','error','-i',file,'-vf','scale=224:126:flags=area,format=gray','-pix_fmt','gray','-f','rawvideo','-'])
    return np.frombuffer(raw,'u1').reshape(-1,126,224)
plate=read('render/Journey180.mp4')
master=read(sys.argv[1])
print('frames',len(plate),len(master));assert len(master)==5400 and len(plate)==5400
delta=cv2.absdiff(plate.reshape(-1,224),master.reshape(-1,224)).reshape(master.shape)
motion=cv2.absdiff(master[1:].reshape(-1,224),master[:-1].reshape(-1,224)).reshape(-1,126,224)
print('minimal change between consecutive frames',np.min(motion.mean(axis=(1,2))))
err=delta[:,48:88,:].mean(axis=(1,2))
print('middle strip 0-255 absolute deviation',np.quantile(err,[.25,.50,.9,.99,1.]).round(3),'maximum at',int(np.argmax(err)))
n=np.where(err>6.)[0]
print('frames over threshold',len(n),n[:32])
times=[(6.366667,8.833333),(11.5,14.6),(21.166667,24.866667),(33.633333,37.233333),(49.066667,51.566667),(53.066667,56.733333),(58.666667,62.233333),(64.7,67.8),(104.0,108.3),(111.,115.),(121.8,125.6),(130.,133.6),(152.,155.6),(172.1,176.5)]
for k,(a,b) in enumerate(times):
    sub=delta[:,95:116,43:181] if k!=4 else delta[:,17:41,13:101]
    test=sub.mean(axis=(1,2))
    print('title' if k==4 else 'line',a,b,'change',np.round([test[round((a-.167)*30)],test[round((a+b)*15)],test[round((b+.167)*30)]],2))
print('first and last frame mean',np.mean(master[0]),np.mean(master[-1]))


for t in [38,40,42.1667,42.45,43.065,44.27,48,50,53,110,121,128,135,142,145.17,153,164,170,178,179.12]:
    i=round(t*30)
    print('edit',t,'difference from source',err[i-1:i+2].round(2),'motion',motion[i-2:i+1].mean((1,2)).round(2))
for t in [112,113.5,116,127,131,141.9,142.15,148.71,149.53,150.8]:
    print('clock plate', t, 'difference', delta[round(t*30),8:23,10:46].mean().round(2))
print('mean frame changes 41, 41.5, 42 ... 44.5',motion[41*30:45*30].reshape(8,-1).mean(1).round(2))
