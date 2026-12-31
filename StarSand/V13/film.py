from scipy.spatial.transform import Rotation
from scipy.interpolate import CubicSpline,PchipInterpolator
from math import pi,sin,cos

import math
path='../V9/render/Lens74.mp4'
video=None;backix=-5
background=ctx.texture(size,3,dtype='f1')
background.repeat_x=background.repeat_y=False
def plate(t):
    global backix,video,prev
    i=max(0,min(2219,int(round(t*30))))
    if backix==i:return prev
    if video is None:video=cv2.VideoCapture(path,cv2.CAP_FFMPEG)
    if backix<0 or i<backix or i>backix+15:
        video.set(cv2.CAP_PROP_POS_FRAMES,i)
    else:
        for j in range(i-backix-1):video.grab()
    ok,picture=video.read()
    if not ok:raise RuntimeError(i)
    if w!=1920:picture=cv2.resize(picture,size,interpolation=cv2.INTER_AREA)
    prev=np.ascontiguousarray(picture[::-1,:,::-1])
    background.write(prev);background.build_mipmaps()
    backix=i
    return prev
extra=sheet();Q=sheet();R=sheet();T=sheet()

def smooth(a,b,t):
    k=min(1.,max(0.,(t-a)/(b-a)));return k*k*(3.-2.*k)
def jitter(t):
    f=(t*fps-round(t*fps))/.58
    return f/H,((2.*f+.5)%1.-.5)/H
def shore(t):
    # One uninterrupted ballistic state, with a 32 second interval seen from inside.
    if t<7.5:
        h=t-7.5
        return 1.53*(math.exp(h/1.53)-1)
    if t<=11:return t-7.5
    if t<25:return 3.5+.188*math.tanh((t-11)/.188)
    if t<43:return 3.5-.188*math.tanh((43-t)/.188)
    if t<=48:return t-39.5
    return 8.5+.20*math.tanh((t-48)/.20)
def beach(t):

    tau=shore(t);data=state(tau)
    d=camera(max(.0,min(tau,8.5)),jitter(t))
    eye=np.array(d['eye']);mat=np.array(d['view']).reshape(3,3).T
    if tau<0.:
        p=data[lead,:3];h=-tau
        eye[0]-=.613*h
        eye[1]+=2.79*h+.52*h*h
        eye[2]-=1.39*h
        d['focus']=float((mat@(p-eye))[2])-.06
    if 11<t<43:
        elapsed=t-11 if t<25 else 43-t
        k=smooth(.0,2.97,elapsed)
        # Forward pass through the turning facet, then out through the opposite side.
        p=data[lead,:3].astype(float)
        target=p+mat.T@np.array([.018*k,-.013*k,0])
        length=np.linalg.norm(target-eye)
        z=length*math.exp(-3.016*k)
        eye=target+(eye-target)*z/length
        d['focus']=max(.115,d['focus']*(1.-k)+k*(z-.153))
        d['focus']=max(.132,z-.079-.079*smooth(.28,.9,k))
    if 11.0<t<15.:eye=enter_camera(t,d,data,mat)
    if 39.7<t<41.:
        dest=point(flight(t))
        z=1.455*R0/dest[2]
        target=p-mat.T@np.array([dest[0]*z/1.455,dest[1]*z/1.455,z])
        r=smooth(40.83,40.96,t)
        eye=(1.-r)*target+r*eye
        d['focus']=(1.-r)*max(.13,z-.152)+r*d['focus']
    if t>48.:
        b=t-48;f=smooth(.18,3.78,b)
        eye+=mat.T@np.array([.052*b+.60*f,-.088*f,.19*b+.63*f])
        d['focus']=max(1.,float((mat@(data[lead,:3]-eye))[2])-.079)
    d['eye']=tuple(eye)
    for b,va,n,row in groups:
        if row is not None:b.write(np.ascontiguousarray(data[row],'f4'))
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    sunpass.use();sunpass.clear(depth=1.)
    configure(d,True)
    for b,va,n,row in groups:va.render(instances=n)
    A.use();A.clear(.74,.521,.33,200.,depth=1.)
    configure(d,False)
    for b,va,n,row in groups:
        if 11.<t<15. and b is chosen[0]:
            scoria(t,d,data)
        else:va.render(instances=n)
    ctx.disable(gl.DEPTH_TEST)
    skyShader(C,18.+tau,src=A,skyMap=sky,**d);mip(C)
    lens(B,18.+tau,src=C,closeup=t if 11.<t<15. else .0,**d)
    return B
def finish(src,t):
    mip(src);bloom(G,t+18.,src=src);mip(G)
    post(Y,t+18.,src=src,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
def read(dst):
    return np.frombuffer(dst.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
from shot.atoms import Silica
silica=None
marrow=Shader("marrow")
def inner(t):
    global silica
    if t<14.23:beach(t)
    if t>18.63:plate(t)
    v=(t-12.58)*4.46
    sx=(.044*sin((t-13)*.96),.039*sin((t-12.8)*1.1))
    marrow(Q,t,src=B,aux=background,glide=v,sunXY=sx)
    if silica is None:silica=Silica(ctx,gl,size)
    silica.render(Q,t,v,sx)
    return Q
#CARRY
#LAND
#RUSH
#ENTRY
def draw(t):
    if 11.<t<18.82:return finish(inclusion(t),t)
    if t>=47.783:return finish(human(t),t)
    if 15.484<=t<=40.96:return finish(history(t),t)
    if 12.58<=t<=20.6:return finish(inner(t),t)
    if t<3.07:return plate(t)
    if t<7.5:return flashover(t)
    return finish(beach(t),t)



