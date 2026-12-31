"""Use the existing foley session to follow the slope and the moving star material."""
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal
rng=np.random.default_rng(49803)
fx,R=sf.read('../V21/render/Gale.wav')
music,sr=sf.read('render/Score.wav')
assert R==sr==48000 and len(fx)==len(music)==142*R
water=np.zeros_like(fx)
old=Path('../V15/mix.py').read_text()
exec(old[old.index('def S('):old.index('def pop(')])
exec(old[old.index('def filtered('):old.index('# In the first pass')])
exec(old[old.index('def contact('):old.index('# Retain the original')])
# Each first arriving pebble sounds briefly on the right. The cascade enters
# before the camera finds focus and is almost centred by the time we get there.
for j in range(1594):
 u=rng.triangular(43.08,48.93,51.33)
 a=S(43.08,46.42,u)*(1.-S(49.61,51.33,u))
 pan=.46-.318*S(43.89,50.32,u)+rng.uniform(-.18,.18)
 contact(u,a*rng.uniform(.002,.017),rng.random()*.73,pan,.72)
for j in [-1,1]:
 hiss(43.94+.126*j,6.9,1837,10369,.0034,.23+.29*j,1.57)
# Keep the individual contacts of the grey grain on the same frames.
ts=np.arange(6*R)/R+40
pos=np.interp(ts,[40,41.6,42.4,43.21,44.36,45.6,46.],[-.17,.073,.004,.041,-.12,-.43,-.62])
env=0.
for origin in (42.17,42.445,43.065,43.43,44.27,44.64):
 env=env+np.exp(-((ts-origin-.009)/.041)**2)
fx[40*R:46*R]*=np.sqrt(1.+(env*pos)[:,None]*np.array([-1.,1.]))
# Eliminate the sound of passing the old split and the repeated orbit.
u=np.arange(32*R)/R+110.
a=1.-.42*S(116.1,118.25,u)*(1.-S(124.12,126.32,u))-.29*S(127.43,128.94,u)*(1.-S(134.16,135.48,u))
spatial=np.interp(u,[110.,119.,121.7,126.94,127.43,129.,132.4,135.,137.6,140.,142.],[0.,0.,.101,0.,.04,.129,.092,.12,.233,.143,.0])
fx[110*R:]*=a[:,None]*np.sqrt(1.+spatial[:,None]*np.array([-1.,1.]))
# Pull this fine granular timbre out of the same material as the cascade.
for j in range(1344):
 t=rng.triangular(134.41,139.8,141.92)
 a=S(134.45,137.37,t)*(1.-S(141.12,141.92,t))
 contact(t,rng.uniform(.002,.013)*a,.15+.61*rng.random(),rng.uniform(-.34,.1)+.36,.47)
stem=fx+water
mix=stem+music
print('stereo',R,'peak',np.max(abs(mix)),'peak foley',np.max(abs(stem)),'new impacts max',np.max(abs(water)))
assert np.max(abs(mix))<.991 and np.max(abs(stem))<.99
sf.write('render/Current.wav',stem,R,subtype='PCM_24')
sf.write('render/ReviewMix.wav',mix,R,subtype='PCM_24')

