"""Verify both views are the same frames as their own master, in sync with one another."""
import numpy as np,subprocess as sp, sys
from scipy.signal import correlate
def run(a): return sp.check_output(['ffmpeg','-v','error']+a+['-'])
def frames(f,flt,t):
    data=run(['-ss',str(t),'-i',f,'-t','10','-an','-vf',flt+'scale=224:126:flags=area,format=gray','-f','rawvideo'])
    return np.frombuffer(data,'u1').reshape(-1,224*126).astype('f')
for i,off in enumerate([0,728]):
    master=frames(sys.argv[i+1],'',40.0)
    pair=frames(sys.argv[3],'crop=1280:720:0:%d,'%off,0.)
    assert len(master)==len(pair)==300
    diff=np.abs(master-pair).mean(axis=1)
    print('V'+str(20+i),len(pair),'frames, average and max deviation at 224x126',float(diff.mean()),float(diff.max()))
    assert diff.max()<4.
def samples(file,t):
    b=run(['-ss',str(t),'-i',file,'-vn','-t','10','-ar','48000','-ac','1','-f','f32le'])
    return np.frombuffer(b,'f')
a,b=samples(sys.argv[2],40.0),samples(sys.argv[3],0.)
xc=correlate(b,a,'full',method='fft')
print('audio offset, samples',xc.argmax()+1-len(a),'correlation',float(xc.max()/np.linalg.norm(a)/np.linalg.norm(b)))
assert abs(xc.argmax()+1-len(a))<60

