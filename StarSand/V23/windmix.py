"""Two waves of existing mountain wind, then a fading brush of fine sand."""
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, resample_poly
base,r=sf.read('../V19/render/RidgeWind.wav')
music,h=sf.read('render/Score.wav')
assert r==h==48000 and base.shape==music.shape==(110*r,2)
add=np.zeros_like(base)
def ramp(x):
    q=np.clip(x,0.,1.)
    return q*q*(3.-2.*q)
def gust(t0,tpeak,tfall,t1,src,speed,lo,hi,level,sweep,rev=False):
    # Low pressure wave precedes the rush. Sweep the upper bands across the field.
    a=round(t0*r)
    b=round(t1*r)
    need=round((b-a)*speed/100)+60
    j=round(src*r)
    s=base[j:j+need]
    if rev:s=s[::-1,::-1]
    s=resample_poly(s,100,speed,axis=0)[:b-a]
    s=sosfiltfilt(butter(2,(lo,hi),fs=r,btype='bandpass',output='sos'),s,axis=0)
    s=s/np.std(s)*level
    t=(np.arange(a,b)/r)[:,None]
    env=ramp((t-t0)/(tpeak-t0))*ramp((t1-t)/(t1-tfall))
    pan=np.pi*.25 + sweep*(ramp((t-tpeak+.47)/(.86+tfall-tpeak))-.5)
    bal=np.sqrt(2.)*np.hstack((np.cos(pan),np.sin(pan)))
    add[a:b]+=env*bal*s
gust(36.21,37.93,37.97,38.98,37.79,48,44,265,.033,.25,True)
gust(37.06,38.02,38.22,38.79,37.82,75,232,1960,.036,.9)
gust(37.69,38.05,38.08,38.57,37.92,129,1810,8790,.014,1.12,True)
gust(38.78,39.87,39.95,40.98,37.92,53,45,206,.036,.29)
gust(39.02,39.94,40.08,40.96,37.81,68,164,1620,.044,.74,True)
gust(39.31,39.97,40.21,40.72,37.90,87,1100,5120,.024,.97)
gust(39.95,40.57,40.67,41.75,37.76,72,1790,7910,.010,.49,True)
s=base+music
# Reserve headroom on the effects bus alone.
lim=np.minimum(1.,np.maximum(0.,(.85-abs(s))/np.maximum(1e-7,np.abs(add))))
fx=base+add*lim
assert np.array_equal(fx[:36*r],base[:36*r]) and np.array_equal(fx[42*r:],base[42*r:])
mix=fx+music
for name,w in [('Gale',fx),('ReviewMix',mix)]:
    dst=Path('render/'+name+'.wav')
    assert not dst.is_symlink() and np.max(np.abs(w))<.91
    sf.write(dst,w,r,subtype='PCM_24')
print('Seconds, peak and rms of V19 wind, V20 wind and V20 mix')
for at in [36.,37.1,37.85,38.1,38.94,39.3,39.92,40.33,40.73,41.27,42.]:
    k=round(at*r);sec=slice(k,k+round(.16*r))
    print(at,*[np.round([abs(u[sec]).max(),u[sec].std()],4) for u in [base,fx,mix]])
print('Mix peak dBFS',round(float(20*np.log10(np.max(abs(mix)))),2),'protected',np.sum(lim<1.))

