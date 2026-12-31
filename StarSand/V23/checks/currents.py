"""Compare screen-space motion on the slope and in the core at 30 Hz."""
import numpy as np,cv2,sys,subprocess as sp
def take(path,beg,last):
    y=sp.check_output(['ffmpeg','-hide_banner','-nostdin','-v','error','-ss',str(beg),'-i',path,'-t',str(last-beg),'-an','-vf','scale=448:252:flags=area,format=gray','-f','rawvideo','-'])
    return np.frombuffer(y,'uint8').reshape(-1,252,448)
def drift(seq,first):
    rows=[]
    cv2.setNumThreads(3)
    for i in range(0,len(seq)-3,3):
        a=seq[i]
        b=seq[i+3]
        v=cv2.calcOpticalFlowFarneback(a,b,None,.5,3,23,3,7,1.5,0)
        coords=np.stack(np.meshgrid(np.arange(448)-224,126-np.arange(252)),axis=2)
        v[:,:,1]*=-1.
        tangential=(v[:,:,1]*coords[:,:,0]-v[:,:,0]*coords[:,:,1])*1./(np.sum(coords**2,axis=2)+.1)
        central=coords[:,:,0]**2+coords[:,:,1]**2
        region=(central>1000)&(central<18000)
        bank=np.median(tangential[region])*10.*180./np.pi
        rows.append((first+i/30,*np.median(v[region],axis=0),bank,*np.quantile(np.linalg.norm(v[region],axis=1),[.5,.9])))
    return np.array(rows)
for a,b in [(38,53),(110,142)]:
 print('sequence',a,b)
 for name,path in [('prior','../V21/render/Journey142.mp4'),('current','render/Journey142.mp4')]:
    if not __import__('pathlib').Path(path).exists():
      if a==38:path='render/Filament110.mp4'
      else:continue
    d=drift(take(path,a,b),a)
    np.savetxt('reviews/'+name+str(a)+'.csv',d,delimiter=',',header='time,x,y,apparent_angle_deg_s,median_speed,p90_speed',fmt='%.4f')
    for begin,end in ([(38.,40.),(40.,44.),(44.,48.),(48.,50.),(50.,53.)] if a==38 else [(110.,116.),(116.,123.),(123.,127.),(127.,135.),(135.,142.)]):
        x=d[(d[:,0]>=begin)&(d[:,0]<end)]
        print(name,begin,end,'median and p90 apparent angular motion, median speed per 0.1s',np.round([*np.quantile(abs(x[:,3]),[.5,.9]),np.median(x[:,4])],2),flush=True)

