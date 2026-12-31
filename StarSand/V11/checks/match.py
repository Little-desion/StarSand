import cv2,numpy as np,sys
movie=cv2.VideoCapture(sys.argv[1])
reference=cv2.VideoCapture('../../output/一粒沙的宇宙史-贴沙跟拍试镜.mp4')
assert reference.get(7)==255 and movie.get(7)==2220
def small(x):
    return cv2.resize(cv2.cvtColor(x[:817],cv2.COLOR_BGR2GRAY),(640,272),interpolation=cv2.INTER_AREA)
def trial():
    movie.set(1,225)
    for n in range(255):
        if n==105:movie.set(1,1290)
        yes,a=reference.read();ok,b=movie.read()
        assert yes and ok
        a,b=small(a),small(b)
        err=cv2.absdiff(a,b)
        yields=[n,n+225 if n<105 else n+1185,np.mean(err),np.mean(err[:,180:451])]
        yield yields
err=np.array(list(trial()))
print('trial index, long take frame, mean gray deviation (0–255), center deviation')
for i in [0,40,79,99,104,105,106,111,147,165,240,254]:print(*err[i].round(3))
for p in [err[:105],err[105:],err]:
 print('frames',len(p),'mean error',p[:,2].mean().round(3),'worst frame',int(p[p[:,2].argmax(),1]),'worst mean error',p[:,2].max().round(3))

