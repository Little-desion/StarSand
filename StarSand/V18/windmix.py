"""Edit the original environmental recording in place in time. All sound comes from v17's FX stem."""
from pathlib import Path
from math import pi
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfiltfilt,resample_poly
fx,r=sf.read('../V17/render/Foley.wav')
music,h=sf.read('../V17/render/Score.wav')
assert r==h and fx.shape==music.shape==(110*r,2)
orig=fx.copy()
def ramp(x):
    q=np.clip(x,0.,1.)
    return q*q*(3.-2.*q)
def wind(sec,dur):
    a=round(sec*r)
    return orig[a:a+round(dur*r)].copy()
for at,off,gain in [(37.485,37.875,.079),(39.391,39.007,.145)]:
    # Equal-power fades across the old impact, with matching ambience from a few feet away.
    a=round((at-.066)*r)
    b=round((at+.243)*r)
    t=np.arange(a,b)/r-at
    clean=wind(off,(b-a)/r)
    level=np.std(fx[a:a+int(.056*r)],axis=0)/clean.std(axis=0)
    tail=np.std(fx[b-int(.043*r):b],axis=0)/clean.std(axis=0)
    clean*=level+(tail-level)*ramp((t[:,None]+.021)/.245)
    shape=ramp((t+.066)/.062)*ramp((.243-t)/.125)
    k=np.arccos(gain)*shape[:,None]
    fx[a:b]=np.cos(k)*fx[a:b]+np.sin(k)*clean
# A low, off-axis draft crosses the slope before the larger crest gust.
# This is a slowed copy of the existing wind, not a newly sourced sound.
lead=resample_poly(wind(37.745,1.515),201,100,axis=0)
lead=sosfiltfilt(butter(2,[210,3140],fs=r,btype='bandpass',output='sos'),lead,axis=0)
x=np.arange(len(lead))/r
level=(ramp(x/1.814)*ramp((3.035-x)/1.589))[:,None]
p=ramp(x/2.63)[:,None]
a=round(34.615*r)
fx[a:a+len(x)]+=.508*level*lead*np.hstack([1.12-.67*p,.424+.72*p])
assert np.array_equal(fx[:34*r],orig[:34*r]) and np.array_equal(fx[40*r:],orig[40*r:])
mixed=music+fx
assert np.max(np.abs(mixed))<.99
for name,w in [('RidgeWind',fx),('ReviewMix',mixed)]:
    dst=Path('render/'+name+'.wav')
    assert not dst.is_symlink()
    sf.write(dst,w,r,subtype='PCM_24')
for at in [35.74,36.3,37.485,39.391,40.666,44.84]:
    k=round(at*r);sec=slice(k,k+round(.112*r))
    print(at,'FX peak and rms, before/after',*[np.round([abs(u[sec]).max(),u[sec].std()],4) for u in [orig,fx]])
print('Mix peak dBFS',round(float(20*np.log10(np.max(abs(mixed)))),2))

