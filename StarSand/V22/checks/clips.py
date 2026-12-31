import subprocess as sp, numpy as np, sys, json
from scipy import signal
def segment(path,start,duration,track):
    video=['-an','-vf','scale=192:108:flags=area,format=gray','-f','rawvideo']
    audio=['-vn','-ac','1','-ar','24000','-f','f32le']
    result=sp.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',path,'-t',str(duration)]+(audio if track else video)+['-'])
    if track:return np.frombuffer(result,'<f4')
    return np.frombuffer(result,'u1').reshape((-1,108,192)).astype('float32')
for f,t,d in [(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))]:
    data=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration,codec_name,channels,width,height,avg_frame_rate,nb_frames','-of','json',f]))
    print('Start',t, 'length',d,'seconds',data)
    v,a=data['streams']
    assert (int(v['nb_frames']),v['width'], v['height'],v['avg_frame_rate'],a['channels'])==(30*d,1920,1080,'30/1',2)
    x,y=[segment(file,offset,d,False) for file,offset in [(sys.argv[1],t),(f,0)]]
    assert x.shape==y.shape and len(x)==d*30
    err=np.mean(np.abs(x-y),axis=(1,2))
    print('Frame deviation (mean, worst)',round(float(err.mean()),3),round(float(err.max()),3))
    assert err.max()<3
    x,y=[segment(file,offset,d,True) for file,offset in [(sys.argv[1],t),(f,0)]]
    corr=signal.correlate(y,x,method='fft')
    print('Audio offset (24kHz samples)',np.argmax(corr)+1-len(x),'normalized correlation',np.max(corr)/(np.linalg.norm(x)*np.linalg.norm(y)))
    assert abs(np.argmax(corr)+1-len(x))<24

