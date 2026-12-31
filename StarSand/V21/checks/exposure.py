import sys
sys.path.insert(0,'.')
prefix=sys.argv[1]
width=sys.argv[2]
ts=[float(x) for x in sys.argv[3:]]
sys.argv=['camera','-W',width,'-s',*[str(t) for t in ts]]
exec(open('camera.py').read().split('if arg.snap:\n    for tm')[0])
for when in ts:
    frame=round(when*30.)
    t=frame/30.
    sm=np.zeros((H,w,3),'f')
    shutter=.354*(1.-.74*smooth(35.7,38.4,t)*(1.-smooth(39.95,41.94,t)))
    for sub in range(5):
        sm+=draw((frame+shutter*((sub+.5)/5-.5))/30.)
    img=(sm/5+.5).astype('u1')
    cv2.imwrite('checks/'+prefix+'/ic%05.2f.jpg'%when,img[::-1,:,::-1],[1,98])
    print(when,round(time.monotonic()-start,2),flush=True)
