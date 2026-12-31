exec(open('checks/scale.py').read().split('print("seconds')[0])
exec(open('camera.py').read().split('def basis')[0][-1:]+'\ndef basis'+open('camera.py').read().split('def basis')[1].split('starttime=')[0])
exec(open('cross.py').read().split('terrain=')[0])
R0=164.
def rot_at(a):return np.array(a['view']).reshape(3,3).T
t=28.2
m=navigation(t)[1]
local=rot_at(basis(0,lambda t: [0,0,0,.913,1.22,.019,1.197]))
rot=local.T@m
for t in [27.1,27.9,28.16,28.2,28.24,28.53,29.,29.43,30.,30.64,31.49]:
 e,m,s,f=navigation(t)
 e=rot@(e-home)*(R0/radius0)+np.array([0.,5.7-R0,0.])
 r=m@rot.T
 print(t,e.round(2),np.round([np.arcsin(-r[2,1]),np.arctan2(r[2,0],r[2,2]),np.arctan2(r[0,1],r[1,1]),*s,f],4))
 terrain=np.load('../V8/assets/relief.npy',mmap_mode='r')
for x in np.arange(-24,2,3):
 z=x*.27
 print(x,terrain[int(1501+z*59.275),int(2057+x*59.275),0].round(2),end=';')
