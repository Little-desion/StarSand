import soundfile as sf
from scipy import signal
import numpy as np
import sys,subprocess
base,sr=sf.read("render/Printmaster.wav")
out=subprocess.check_output(["ffmpeg","-v","error","-i",sys.argv[1],"-vn","-ar",str(sr),"-ac","2","-f","f32le","-"])
y=np.frombuffer(out,dtype='float32').reshape(-1,2)
for begin,end in [(i,i+6) for i in range(0,180,6)]+[(140,144),(144,146),(152,155),(162,166),(178,180),(108,112),(41,45),(126,129)]:
    a=base[begin*sr:end*sr].mean(1)
    b=y[begin*sr:end*sr].mean(1)
    xc=signal.correlate(b,a,method="fft")
    print(begin,end,"sec, offset",np.argmax(xc)+1-len(a),"samples, corr",round(xc.max()/(np.linalg.norm(a)*np.linalg.norm(b)),4))




