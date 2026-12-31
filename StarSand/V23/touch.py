"""Use the same production Foley session, but move six impacts to the upcoming slope. 
Keep its impulses / reverb and other cues identical by preserving the RNG sequence."""
from pathlib import Path
import soundfile as sf,numpy as np
x=Path('../V15/mix.py').read_text().split('meter=pyln.Meter')[0]
for old,new in [('44.84,.144,.03','42.17,.144,-.12'),('45.198,.081,.078','42.445,.081,-.028'),('46.031,.111,.143','43.065,.111,.097'),('46.297,.047,.156','43.43,.047,.173'),('47.064,.056,.13','44.27,.056,.082'),('47.364,.037,.21','44.64,.037,.061'),('41.,40.666,44.84','41.,40.666,42.17'),('37.485,39.391,40.666,44.84','37.485,39.391,40.666,42.17'),('44.65+.11*side','42.97+.11*side'),('47.92+.15*side','46.58+.15*side')]:
    x=x.replace(old,new)
d={}
exec(x,d)
r=d['R']
stem=sf.read('../V20/render/Gale.wav')[0]
v15=sf.read('../V15/render/Foley.wav')[0]
residual=d['fx']-v15
a=41*r
b=50*r
u=np.arange(a,b)/r
# The sound of wind continues across contact. Avoid adding another gust.
L=d['S'](41,41.41,u)*(1.-d['S'](49.17,50.,u))
stem[a:b]+=residual[a:b]*L[:,None]
rng=np.random.default_rng(4423)
for side in [-1,1]:
    s=d['filtered'](len(u),180,1925)+.37*d['filtered'](len(u),2307,8871)
    airy=(d['S'](41.04,42.17,u)*(1.-d['S'](42.47,46.03,u))*(1.-.33*np.cos(4.42*u+side)))
    stem[a:b,int(side>0)]+=.012*s*airy
print('Landing',np.max(abs(residual[a:b])),np.std(residual[41*r:42*r]),np.std(residual[49*r:50*r]))
sf.write('render/Ride.wav',stem,r,subtype='PCM_24')
