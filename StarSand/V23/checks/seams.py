"""Decode and examine local interframe motion and endpoints at every local render join."""
import numpy as np, subprocess as sp, sys
file=sys.argv[1]
a=sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',file,'-an','-vf','scale=224:126:flags=area,format=gray','-f','rawvideo','-'])
frames=np.frombuffer(a,'u1').reshape(-1,126,224)
assert len(frames)==5400
f=frames.astype('int16')
avg=np.mean(f,axis=(1,2))
print('frame luminance range',np.min(avg),np.max(avg),'empty',np.sum(avg<1))
diff=np.abs(f[1:]-f[:-1]).mean((1,2))
print('exact repeats',np.where(diff==0)[0])
assert diff[:179*30].min()>0 and not np.any(avg[:179*30]<1.)
for at in (5.,5.99,7.5,11.,12.23,13.933333,26.,33.,38.,39.03,40.,42.45,46.,47.93,48.,50.,52.19,53.,61.,68.,74.,94.,110.,110.42,113.86,117.4,119.3,121.88,122.51,127.07,128.,135.,141.94,142.,145.17,148.7,149.6,152.,153.,155.43,160.04,163.57,164.,165.12,168.,172.,175.92,177.,178.56,179.12,179.77):
    j=round(at*30)-1
    mid=np.median(diff[max(0,j-6):j+7])
    print('%6.2f s  step relative to neighbours %4.2f   '%(at,diff[j]/max(.01,mid)),np.round(diff[max(0,j-2):j+3],2))
for a,b in ((38,53),(109,180)):
    ix=np.arange(a*30,b*30-1)
    vals=np.array([diff[i]/(.001+np.median(diff[i-8:i+9])) for i in ix])
    print('local peaks',[(round(float((ix[k]+1)/30),3),round(float(vals[k]),2)) for k in np.argsort(-vals)[:7]])
