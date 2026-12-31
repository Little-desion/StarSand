from pathlib import Path
import subprocess, urllib.parse, json,concurrent.futures
import numpy as np,soundfile as sf,scipy.signal as sg
root=Path('cache/instruments');root.mkdir(exist_ok=True)
db=Path('cache/orchestra.json')
if not db.exists():subprocess.run(['curl','-fsSL','https://api.github.com/repos/sgossner/VSCO-2-CE/git/trees/master?recursive=1','-o',str(db)],check=True)
s={v['path'].split('/')[-1]:v['path'] for v in json.loads(db.read_text())['tree'] if v['path'].endswith('.wav') and '/temp/' not in v['path']}
selected=['BDrumNewhit_v7_rr1_Sum','tenor_fff_1','tenor_ff_2','snare_f','susp_hit_softmall_f','susp_hit_softmall_roll2_cresc','crash_hit_ff_loose','gong_hit_f','BellTree_Stroke2_v1_Sum','Claves1_Hit_v3_rr1_Sum']
for fmt,notes in [('VlnEns_susVib_{}_v2','G2 D3 A3 C4 E4 G4 B4'),('VlnEns_Spic_{}_v2_rr1','G2 D3 A3 C4 E4'),('spic_{}_v2_RR1','C1 G1 D2 F2 A2'),('MOHorn_sus_{}_v2_1','G1 D2 F2 A2 C3'),('tenortbn_sus_{}_v2_1','A#0 F1 D2')]:
    selected +=[fmt.format(n) for n in notes.split()]
def grab(name):
    fn=name+'.wav';pth=root/fn
    if fn not in s:print('Unavailable',fn);return
    url='https://raw.githubusercontent.com/sgossner/VSCO-2-CE/master/'+urllib.parse.quote(s[fn])
    if not pth.exists():subprocess.run(['curl','-fsSL','--retry','2',url,'-o',str(pth)],check=True)
    x,fs=sf.read(pth,always_2d=True);a=x.mean(axis=1)
    a=a[int(.045*fs):int(min(.6,len(a)/fs)*fs)]
    c=sg.fftconvolve(a,a[::-1])[len(a)-1:]
    peaks=sg.find_peaks(c)[0]
    peaks=peaks[(peaks>fs/1800)&(peaks<fs/45)]
    if len(peaks):
        best=peaks[c[peaks].argmax()]
        print(name,round(len(x)/fs,2),round(69+12*np.log2(fs/best/440),1),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(grab,selected))
