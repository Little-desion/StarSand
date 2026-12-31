"""Review trajectory continuity across independently computed frame ranges."""
import cv2 as cv, numpy as np, subprocess as sp
from pathlib import Path
sections = [("burst",5.26),("shore",7.5),("micro",11.),("inlet",13.27),("ring",18.7),("dust",22.8),("day",24.36),("opening",26.),("spherical",27.2),("air",28.2),("floor",30.6),("peak",37.6),("weld",38.0),("snow",40.36),("return",42.5),("jump",46.0),("approach",46.51),("tilt",48.),("neck",51.5),("nearwall",51.9),("occlusion",52.6333),("outerglass",53.37),("farwall",54.8333),("glass",54.5),("beam",57.7),("base",60.8),("edge",61.),("heat",65.),("pour",67.61),("metal",70.8)]
sections=sorted(sections+[("spine",39.11),("sky",41.52),("silver",74.),("towers",76.91),("seed",80.44),("edge",87.134),("plate",92.41),("scale",94.0),("rise",94.681),("gate",102.983),("flow",106.421)],key=lambda x:x[1])
sections=sorted(sections+[("new ridge",37.),("crystal",38.26),("branches",39.41),("thaw",40.28),("pin",41.016),("resume",42.46),("prism",68.),("temperature",69.89),("saw",86.61),("stack",87.56),("die",89.27),("sensor",104.21),("table",106.92),("wave",108.46)],key=lambda x:x[1])
sections=sorted(sections+[("enter",33.),("vapor",34.78),("first",35.6),("drift",36.86),("lee",37.9),("lip",38.1),("over",38.35),("shadow",38.9),("wind",39.8),("bank",39.98),("break",40.19),("drain",40.65),("scatter",41.32),("settle",41.97),("restore",43.)],key=lambda x:x[1])
dim=(256,144)
# Examine only short temporal neighbourhoods for optical flow.
v=sp.check_output(["ffmpeg","-v","error","-i","render/Filament110.mp4","-vf","scale=256:144:flags=area,format=gray","-pix_fmt","gray","-f","rawvideo","-"])
frames=np.frombuffer(v,'u1').reshape(-1,dim[1],dim[0])
print("scene t mean_255 change_vs_nearby p85_motion_px delta_flow_p85 delta_flow_vs_nearby")
for name,t in sections:
    cut=round(t*30)
    flows=[]
    avg=[]
    for i in range(cut-6,cut+7):
        a=frames[i-1];b=frames[i]
        avg.append(cv.absdiff(a,b).mean())
        flows.append(cv.calcOpticalFlowFarneback(a,b,None,0.5,3,13,4,5,1.1,0))
    vel=np.linalg.norm(flows,axis=-1)
    acc=np.quantile(np.linalg.norm(np.diff(flows,axis=0),axis=-1),.85,axis=(1,2))
    print(name, t, *(round(float(k),3) for k in (avg[6],avg[6]/(1e-4+np.median(avg)),np.quantile(vel[6],.85),np.mean(acc[5:7]),np.mean(acc[5:7])/(1.e-4+np.median(acc)))))
