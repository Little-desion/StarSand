from pathlib import Path
def make(out,template,*changes):
    p=Path(out)
    text=Path('../V22/'+template).read_text()
    for old,new in changes:
        assert old in text,old
        text=text.replace(old,new)
    p.write_text(text)
    if '.zsh' in out:p.chmod(0o755)
make('checks/length.py','checks/length.py',('4260','5400'),('==142.','==180.'))
make('checks/seams.py','checks/seams.py',('4260','5400'),('141.94):','141.94,142.,145.17,148.7,149.6,152.,153.,155.43,160.04,163.57,164.,165.12,168.,172.,175.92,177.,178.56,179.12,179.77):'),('(109,142)','(109,180)'),('assert diff.min()>0','assert diff[:179*30].min()>0 and not np.any(avg[:179*30]<1.)'))
make('checks/editorcheck.py','checks/editorcheck.py',('4260','5400'),('Journey142','Journey180'),('(130.,133.6)]','(130.,133.6),(152.,155.6),(172.1,176.5)]'),('121,128,135]','121,128,135,142,145.17,153,164,170,178,179.12]'),('131,141.9]','131,141.9,142.15,148.71,149.53,150.8]'))
make('sync.py','sync.py',('0,138,6','0,180,6'),('ReviewMix.wav','Printmaster.wav'),('(138,142)','(140,144),(144,146),(152,155),(162,166),(178,180)'))
make('checks/continuous.swift','checks/continuous.swift',('initial)<60','initial)<101'),('0.04,40.0','0.04,90.0'))
make('checks/playback.swift','checks/playback.swift',('141.63,141.94]', '141.63,141.94,'+','.join(str(round(i*.4+142.03,3)) for i in range(95))+',179.92]'),('now>141.96','now>179.96'),('(start)<180','(start)<204'))
q=Path('checks/playback.swift')
s=q.read_text().split('seek(73.98)')[0]+''.join('seek(%.3f)\\n'%x for x in (4.8,6.41,17.81,30.29,38.5,39.78,41.62,42.67,44.11,47.51,53.28,60.21,63.89,68.05,73.25,73.98,77.71,80.45,86.89,87.49,91.38,94.,96.77,102.54,104.55,107.,109.39,109.53,109.97,110.08,116.3,122.01,126.59,127.64,132.,138.35,141.36,141.942,144.71,148.42,151.56,152.65,153.01,155.11,157.4,160.2,163.71,164.24,167.19,169.5,171.1,172.76,175.6,177.88,178.67,179.17,0.))
q.write_text(s.replace('\\n','\n')+'\nprint("Replay complete",item.error as Any)\n')
change=('一粒沙的宇宙史-前142秒-v22.mp4','一粒沙的宇宙史-完整版-180秒-v23.mp4')
make('checks/final.zsh','checks/final.zsh',change)
make('checks/excerpt.zsh','checks/excerpt.zsh',change,('一粒沙的宇宙史-顺坡而下-第36至53秒-v22.mp4','一粒沙的宇宙史-顺坡而下-第36至53秒-v23.mp4'),('-crf 13','-crf 15'))
make('checks/tail.zsh','checks/tail.zsh',change,('一粒沙的宇宙史-逃出那颗星-第103至142秒-v22.mp4','一粒沙的宇宙史-半秒与回头-第103至180秒-v23.mp4'),('-crf 13','-crf 16'),('-t 39','-t 77'),('103 39','103 77'))

