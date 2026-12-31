"""Check presentation cadence independently of packet decoding order."""
import sys,subprocess as sp
from fractions import Fraction
import json
file=sys.argv[1]
v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts:stream=width,height,duration,avg_frame_rate,time_base','-of','json',file]))
s=v['streams'][0]
pts=sorted(row['pts'] for row in v['packets'])
epoch=Fraction(s['time_base'])
assert (s['width'],s['height'],len(pts))==(1920,1080,5400)
assert Fraction(s['avg_frame_rate'])==30 and float(s['duration'])==180.
errs=[i for i,k in enumerate(pts) if k*epoch!=Fraction(i,30)]
print('Frames',len(pts),'nominal fps',s['avg_frame_rate'],'duration',s['duration'],'presentation mismatches',len(errs),errs[:8])
assert not errs
