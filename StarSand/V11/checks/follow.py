from pathlib import Path
import sys, math
sys.path.insert(0,str(Path.cwd()))
from design import *
from throws import traverse
import cv2
def p(t):
 tau=1.53*(math.exp((t-7.5)/1.53)-1) if t<7.5 else t-7.5
 d=camera(max(0,tau))
 m=np.array(d['view']).reshape(3,3).T
 e=np.array(d['eye'])
 D=float(traverse(t)) if t<7.5 else 0.
 h=max(0,-tau)
 e+=np.array([-.613*h,2.79*h+.52*h*h,-1.39*h])
 e-=D*(np.array([.061/1.455,.018/1.455,1.])@m)
 v=state(tau)
 x,y,z=m@(v[lead,:3]-e)
 return np.array([960.+x*1.455*1080/z,540.-y*1.455*1080/z,v[lead,3]*1.455*1080/z])
pos=np.stack([p(t/30) for t in range(143,330)])
np.savetxt('checks/lead.csv',np.column_stack([np.arange(143,330)/30,pos]),fmt='%.3f',header='t u v r')
if len(sys.argv)<2:
 for i in range(7,len(pos),6):print(round((143+i)/30,2),*pos[i].round(1))
 sys.exit()
cap=cv2.VideoCapture(sys.argv[1])
cap.set(1,143)
group=[]
for j,(u,v,r) in enumerate(pos):
 ok,a=cap.read()
 if not ok:break
 frame=j+143
 if 157<=frame<=238 and not (frame-157)%3:
    x,y=int(round(u)),int(round(v))
    group.append(cv2.resize(a[y-98:y+98,x-151:x+151],(246,160),interpolation=cv2.INTER_AREA))
cv2.imwrite('checks/detail.jpg',np.vstack([np.hstack(group[i:i+4]) for i in range(0,28,4)]),[1,95])

