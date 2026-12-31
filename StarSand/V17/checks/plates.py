from pathlib import Path
import json,subprocess
def packets(path):
    cmd=['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts_time,data_hash','-of','json','-show_data_hash','sha256',str(path)]
    p=json.loads(subprocess.check_output(cmd))['packets']
    return {round(float(v['pts_time'])*30):v['data_hash'] for v in p}
current=Path('render/Filament110.mp4')
a,b=packets('../V16/'+str(current)),packets(current)
assert len(a)==len(b)==3300
for start,end in [(0,37),(37,46),(46,68),(68,74),(74,94),(94,110)]:
    same=sum(a[i]==b[i] for i in range(start*30,end*30))
    print(start,end,same,'/',(end-start)*30,'identical video packets')
