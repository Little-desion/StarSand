from pathlib import Path
folder=Path('checks')
def mod(p,*patterns):
    f=folder/p
    text=f.read_text()
    for a,b in patterns:
        if b in text:continue
        if a not in text: raise ValueError((f,a,b))
        text=text.replace(a,b)
    f.write_text(text)
mod('clips.py',('(sys.argv[2],33,12)','(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))'))
mod('pair.py',('35.6','40.0'),('str(19+i)','str(20+i)'))
mod('../sync.py',('range(0,108,6)]+[(108,110)]','range(0,138,6)]+[(138,142),(108,112),(41,45),(126,129)]'))
mod('editorcheck.py',('render/Filament110.mp4','render/Journey142.mp4'),('==3300','==4260'),('(104.0,108.3)]','(104.0,108.3),(111.,115.),(130.,133.6)]'))
p=folder/'editorcheck.py'
if 'clock plate' not in p.read_text():
 with p.open('a') as f:f.write("""
for t in [40,42.1667,42.45,43.065,44.27,48,50,110,121,128,135]:
    i=round(t*30)
    print('edit',t,'difference from source',err[i-1:i+2].round(2),'motion',motion[i-2:i+1].mean((1,2)).round(2))
for t in [112,113.5,116,127,131,141.9]:
    print('clock plate', t, 'difference', delta[round(t*30),8:23,10:46].mean().round(2))
print('mean frame changes 41, 41.5, 42 ... 44.5',motion[41*30:45*30].reshape(8,-1).mean(1).round(2))
""")
q=Path('../V20/checks/together.zsh').read_text()
q=q.replace('前110秒-v20.mp4','前142秒-v21.mp4').replace('前110秒-v19.mp4','前110秒-v20.mp4').replace('风雪奔流-上19下20','运镜对比-上20下21').replace('35.6','40.0')
(folder/'together.zsh').write_text(q.replace('-t 8 ','-t 10 '))
swift=(folder/'preflight.swift').read_text().split('run(0.06')[0].replace('(initial)<38','(initial)<60').replace('Since(initial)<38','Since(initial)<60')
(folder/'end.swift').write_text(swift+"""run(0.06,34.92,1.0,0.27,"pass/whole")
run(12.9,24.2,0.5,0.092,"pass/pressure")
""")
q=Path('../V20/checks/playback.swift').read_text().replace('109.91]','109.91,'+','.join(['%.2f'%(110.035+.40*i) for i in range(80)]+['141.94'])+']')
q=q.replace('109.96','141.96').replace('Since(start)<144','Since(start)<180')
q=q.replace('seek(0.0)','\n'.join('seek(%.2f)'%v for v in [41.62,42.67,44.11,47.51,109.53,109.97,110.08,116.3,122.01,126.59,127.64,132.0,138.35,141.36,0]))
(folder/'playback.swift').write_text(q)
print('cues',len(q.split('let cue:[Double]=[')[1].split(']')[0].split(',')))
