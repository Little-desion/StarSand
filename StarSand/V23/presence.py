"""Restore the changing physical distance of the grains across the orchestral swells.
The original score and effects are read-only. Work at 48 kHz in linked stereo."""
from pathlib import Path
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy import signal
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from scipy.interpolate import PchipInterpolator
rng=np.random.default_rng(659784)
R=48000
music,sr=sf.read('render/Score180.wav')
environment,rate=sf.read('render/Current180.wav')
assert sr==rate==R and len(music)==180*R
water=np.zeros_like(music)
old=Path('../V15/mix.py').read_text()
exec(old[old.index('def S('):old.index('def pop(')])
exec(old[old.index('def filtered('):old.index('# In the first pass')])
exec(old[old.index('def contact('):old.index('# Retain the original')])
def panTape(track,marks):
    m=np.array(marks)
    k=PchipInterpolator(m[:,0],m[:,1])
    for i in range(180):
        sl=slice(R*i,R*(i+1))
        track[sl]*=10.**(k(i+np.arange(R)/R)[:,None]*.05)
# Avoid making the whole wind bed louder. Let the close sound breathe
# between the last two gusts and the onset of the glass resonance.
panTape(music,[(0,0),(5.6,0),(7.2,-.5),(9.06,-.97),(10.6,0),(39.05,0),
    (40.98,-.4),(41.89,-1.49),(42.24,-2.09),(42.68,-1.73),(43.21,-1.45),(44.27,-1.12),
    (45.51,-.66),(47.77,-.43),(48.76,-1.33),(50.34,-1.21),(52.51,0),(76.,0),
    (80.31,-.878),(82.74,0),(86.82,-.339),(87.884,-.981),(89.42,-.368),(91.76,0),
    (169.,0),(180.,0)])
panTape(environment,[(0,0),(6.18,0),(8.68,1.51),(9.25,1.4),(11.,0),(12.99,1.2),(14.31,2.9),(18.12,1.1),(20.,0),
    (36.7,0),(38.31,.46),(39.69,1.39),(40.36,1.27),(41.19,.07),(42.06,.66),
    (42.48,.16),(44.62,.741),(45.73,2.04),(46.65,3.86),(48.61,6.3),(49.84,6.12),
    (51.47,3.51),(54.,3.28),(55.92,5.941),(58.73,2.3),(59.8,4.532),(61.,5.61),(62.86,3.72),(64.98,.421),(66.,0),
    (80.12,.761),(81.31,1.316),(84.4,1.074),(86.96,.19),(89.71,.646),(91.42,.813),(93.,0),
    (138.,0),(179.,0),(180.,0)])
def closeTap(at,f,amp,p):
    a=np.arange(int(R*.067))/R
    s=2*np.pi*f*a
    tick=(np.sin(s)+.43*np.sin(1.755*s+.74)+.382*np.sin(3.11*s+.281))*np.exp(-a*(84+f*.033))
    rustle=filtered(len(a),671,12461)*np.exp(-a*236.)*.487
    pour((tick+rustle)*S(0.,.00017,a)*(1.-S(.049,.067,a)),at,p,amp)
def glass(at,f,amp,p,t60):
    u=np.arange(int(R*t60))/R
    x=sum(g*np.sin(2*np.pi*mult*f*u)*np.exp(-u*(6.42+1.28*mult)/t60)
          for mult,g in [(1.,1.),(1.003,.417),(2.794,.539),(4.341,.39),(6.182,.062)])
    pour(x*S(0.,.00044,u)*(1.-S(.83*t60,t60,u)),at,p,amp)
# Two quartz bodies strike, turn and roll past the listener. Their contacts have
# the spectral profile of the grain which closes the score at 179.123.
for t,f,g,p in [(9.047,952,.057,-.164),(9.137,1427,.044,.17),(42.161,807,.137,.046),
                 (42.447,1143,.083,.09),(43.061,911,.091,.127),(43.439,1051,.059,.093),
                 (44.271,767,.069,-.123),(44.634,979,.066,-.166),(44.957,1123,.047,-.261)]:
    closeTap(t,f,g,p)
    contact(t+.004,g*.731,.332,p,.813)
    for j in range(27):
        dt=rng.exponential(.044)
        contact(t+.011+dt,g*rng.uniform(.049,.234)*np.exp(-dt*17.),rng.uniform(.13,.77),p+rng.uniform(-.09,.11),.593)
# The source of the stream is off to the right before the camera turns uphill.
# The sound narrows and loses its high frequencies when the glass comes between.
for j in range(5481):
    when=rng.triangular(43.03,49.653,54.32)
    pan=.419-.401*S(44.,51.7,when)+rng.uniform(-.16,.169)
    u=S(43.13,48.817,when)*(1.-S(51.37,54.176,when))
    scale=(.12+.88*u)*(.723+.18*np.sin(7.376*when)+.097*np.sin(13.281*when))
    color=rng.uniform(.11,.69)*(1.-.71*S(51.,54.,when))
    contact(when,scale*rng.uniform(.003,.027),color,pan,rng.uniform(.341,.877))
for i in range(22):
    at=rng.normal(49.48,1.37)
    closeTap(at,rng.uniform(921.,2488.),rng.uniform(.011,.058),rng.uniform(-.03,.28))
glass(52.73,587.34,.021,-.17,.977)
glass(53.94,880.,.012,.496,1.72)
glass(60.276,659.2,.018,.357,1.146)
# Rotary draw and a steeper motor partial as the crystal is lifted.
t=np.arange(int(R*8.58))/R
f=46.218+3.334*S(1.27,4.366,t)+12.981*S(4.318,8.53,t)+.346*np.sin(t*2.18)
phase=np.cumsum(f/R)*2*np.pi
env=S(0.,1.151,t)*(1.-S(7.106,8.58,t))
for p in [-.53,.53]:
    y=np.sin(phase*1.5+p)*.531+np.sin(phase*3.+p*1.9)*.101+.049*np.sin(phase*12+.033*p)
    y+=.471*filtered(len(t),284,711)+.13*filtered(len(t),1241,3741)
    pour(y*env*(.821+.179*np.sin(3.33*t+.71*p)),78.364,p,.023)
for n in range(15):
    at=87.142+n*.152+.024*np.sin(n*.946)
    closeTap(at,1291+134*n,.042+.013*np.cos(n*1.12),(-1)**n*(.2+.022*n))
    glass(at,436.7+16.1*n,.009+(n%5==0)*.013,(-1)**n*.39,.321)
# Above the layout, the light runs out along the gold and returns on the blue.
for n in range(16):
    t=174.83+n*.213
    for p in (-1.,1.):
        closeTap(t,1106+n*74,.021,p*(.84-.041*n))
# Stereo-linked safety gain only on the revised stretches.
environment+=water
pk=maximum_filter1d(np.abs(music+environment).max(axis=1),3211)
gain=uniform_filter1d(np.minimum(1.,.835/(pk+.0000007)),1067)
music*=gain[:,None];environment*=gain[:,None]
meter=pyln.Meter(R)
for name,bus in [('ScoreFull',music),('CurrentFull',environment),('Printmaster',music+environment)]:
    peak=np.max(abs(bus))
    print(name,'LUFS',meter.integrated_loudness(bus),'peak',peak,flush=True)
    assert peak<.995 and np.isfinite(bus).all()
    sf.write('render/'+name+'.wav',bus,R,subtype='PCM_24')

