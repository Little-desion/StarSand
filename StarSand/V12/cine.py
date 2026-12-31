#!/usr/bin/env python3
from pathlib import Path
import subprocess as sp, time, sys, argparse
import numpy as np, cv2, moderngl as gl
start=time.monotonic()
ap=argparse.ArgumentParser()
ap.add_argument('-W','--width',default=960,type=int)
ap.add_argument('-s','--snap',nargs='+',type=float)
ap.add_argument('-o','--out',default="render/flight.mp4")
ap.add_argument('--first',type=int,default=0)
ap.add_argument('--last',type=int,default=2220)
ap.add_argument('--aa',default=1,type=int)
ap.add_argument('--part',default='')
arg=ap.parse_args()
w=arg.width;H=w*9//16;size=(w,H);fps=30
ctx=gl.create_standalone_context(require=410)
print(ctx.info['GL_RENDERER'],size,flush=True)
common=Path('shot/common.glsl').read_text()
vp="""#version 410 core
out vec2 uv;
void main(){
  uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
  gl_Position=vec4(uv*2.-1.,0.,1.);}
"""
def sheet(dim=size,fmt='f2',depth=False):
    c=ctx.texture(dim,4,dtype=fmt)
    c.repeat_x=c.repeat_y=False
    d=ctx.depth_texture(dim) if depth else None
    return ctx.framebuffer([c],depth_attachment=d)
def col(f):
    return f.color_attachments[0]
def mip(f):
    c=col(f);c.build_mipmaps();c.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
rng=np.random.default_rng(36)
def noise(d):
    v=rng.integers(0,256,(*d,4),dtype=np.uint8)
    tt=(ctx.texture3d if len(d)==3 else ctx.texture)(d,4,v)
    return tt
dust=noise((128,)*3);field=noise((1024,1024))
sky=np.zeros((2048,4096,3),np.float32)
for num,bright,sig in [(66000,.58,.4),(9500,1.28,.67),(1200,2.8,1),(280,4,1.8)]:
    x=rng.integers(4096,size=num);y=rng.integers(2048,size=num)
    c=rng.uniform(.12,bright,(num,1))*rng.choice([[.38,.65,1.],[.65,.77,1.],[1.,.67,.34],[1.,.94,.86]],size=num)
    s=np.zeros_like(sky);s[y,x]=c
    sky+=cv2.GaussianBlur(s,(0,0),sig)*max(1.,sig*sig*5)
stars=ctx.texture((4096,2048),3,sky.astype('f2'),dtype='f2');stars.build_mipmaps()
del sky,s

class Shader:
    def __init__(self,name):
        source=common+Path('shot/'+name+'.frag').read_text().replace('//PLATE',Path('shot/plate.glsl').read_text()).replace('//CARRY',Path('shot/carry.glsl').read_text()).replace('//BANK',Path('shot/bank.glsl').read_text())
        self.p=ctx.program(vertex_shader=vp,fragment_shader=source)
        self.va=ctx.vertex_array(self.p,[])
    def __call__(self,out,t,**kw):
        out.use();p=self.p
        for i,(k,v) in enumerate(dict(dust=dust,field=field,stars=stars,t=t,res=out.size,**kw).items()):
            if k not in p:continue
            if isinstance(v,gl.Framebuffer):v=col(v)
            if isinstance(v,(gl.Texture,gl.Texture3D)):
                v.use(i);p[k].value=i
            else:p[k].value=v
        self.va.render(gl.TRIANGLES,vertices=3)
def shader(name):
    return Shader(name) if Path('shot/'+name+'.frag').is_file() else None
from design import *
from shot.grains import rock
import json
mesh=ctx.program(vertex_shader=Path('shot/bed.vert').read_text(),fragment_shader=Path('shot/bed.frag').read_text().replace('//EMBER',Path('shot/crust.glsl').read_text()))
zbuf=ctx.depth_texture((2048,2048) if w<1100 else (3072,3072));zbuf.compare_func=''
zbuf.repeat_x=zbuf.repeat_y=False
sunpass=ctx.framebuffer(depth_attachment=zbuf)
dummy=ctx.texture((4,4),1)
skyShader=Shader("world")
map0=cv2.imread("assets/belfast_sunset_puresky_4k.hdr",-1)
map0=cv2.resize(map0,(2048,1024),interpolation=cv2.INTER_AREA)
sky=ctx.texture((2048,1024),3,np.minimum(270.,map0[::-1,:,::-1]).copy().astype('f2'),dtype='f2');sky.build_mipmaps()
C=sheet()
post=Shader('post');bloom=Shader('bloom');lens=Shader('dof')
A=sheet(depth=True);B=sheet();G=sheet((w//2,H//2));Y=sheet(fmt='f1')
def pack(v,idx,data):
    b=ctx.buffer(np.ascontiguousarray(data,'f4'))
    va=ctx.vertex_array(mesh,[(ctx.buffer(v),'3f 3f 2f','location','norm','coord'),(b,'4f 4f 4f /i','hub','seed','orientation')],ctx.buffer(idx))
    return b,va
groups=[];duneBuffers=[]
random=np.random.default_rng(3252)
x,y,z=static[:,:3].T
lo=np.minimum(pts[92:340].min(axis=0),pts[92:340].max(axis=0))
hi=pts[92:340].max(axis=0)
dist=np.maximum(np.maximum(lo[0]-x,x-hi[0]),np.maximum(lo[2]-z,z-hi[2]))
last=-100.
for limit,count,meshcount in [(2.5,234,17),(5.1,92,13),(9.5,32,11),(17.,14,7),(30.,8,5)]:
    nearby=static[(dist<limit)&(dist>=last)&(z>lo[2]-8)&((dist<6)|(static[:,3]>.091))]
    last=limit
    for row in np.array_split(random.permutation(nearby),meshcount):
        if len(row)==0:continue
        data=np.column_stack([row,np.tile([0.,0.,0.,1.],(len(row),1))]).astype('f4')
        v,f=rock(count,random)
        b,va=pack(v,f,data)
        groups.append((b,va,len(row),None))
        duneBuffers.append((b,data))
mob=state(0)
sel=np.arange(len(grains))
for row in np.array_split(random.permutation(sel),21):
    v,f=rock(217,random)
    # Split off one instance for the optional ID pass only. Same geometry, material and shading as the rest.
    if lead in row:
        data=mob[lead:lead+1]
        geometry=v[:,:3].copy();topology=f.copy();originalVerts=v.copy()
        bb,vv=pack(v,f,data)
        chosen=(bb,vv,1,np.array([lead]))
        row=row[row!=lead]
    b,va=pack(v,f,mob[row])
    groups.append((b,va,len(row),row))
groups.append(chosen)
def configure(d,solar,identify=False):
    dummy.use(3)
    for k,v in dict(**d,travel=.0,timeOfFlight=0.,closeup=0.,inside=3,t=18.,solar=solar,shell=False,identify=identify,trace=.0).items():
        if k in mesh:mesh[k].value=v
    dust.use(1);mesh['dust'].value=1
    (dummy if solar else zbuf).use(2);mesh['shadow'].value=2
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
def knots(a,monotone=False):
    b=np.array(a)
    if monotone:return PchipInterpolator(b[:,0],b[:,1:],axis=0)
    return CubicSpline(b[:,0],b[:,1:],axis=0,bc_type="natural")
# Screen destinations are evaluated in camera space. No device motion follows the collisions.
def bend(u,v,r):return np.array([(u-.5)*16./9.,.5-v,r])
def point(p):
    return bend(*p)
flight=knots([[15.,.481,.461,.012],[16.03,.431,.447,.023],[17.34,.390,.536,.034],[18.74,.408,.569,.036],[19.79,.456,.517,.031],[20.67,.493,.469,.028],[21.53,.51,.469,.032],[22.7,.483,.511,.042],[23.38,.444,.557,.052],[24.45,.414,.578,.069],[25.17,.426,.597,.079],[25.92,.453,.624,.083],[26.78,.504,.603,.089],[28.,.546,.57,.098],[29.41,.538,.535,.105],[30.88,.468,.587,.102],[32.66,.409,.682,.102],[34.8,.427,.701,.088],[36.8,.476,.645,.078],[37.74,.479,.598,.074],[38.63,.444,.528,.075],[39.43,.440,.466,.111],[39.99,.446,.407,.266],[40.38,.450,.354,.47],[40.67,.455,.334,.562],[40.88,.4603,.3414,.53],[41.,.465,.347,.4606]])
proto=state(8.7)[lead].copy()
R0=proto[3]
refcam=np.array(camera(8.5)['view']).reshape(3,3).T
anchor=(Rotation.from_matrix(refcam)*Rotation.from_quat(proto[8:]))
batch=groups[-22:-1]
rs=np.random.default_rng(829)
n=280
a0=rs.normal(size=(n,3))
a0/=np.linalg.norm(a0,axis=1)[:,None]
rad=rs.uniform(1.14,5.3,n)
spare=rs.uniform(size=(n,4))
smalls=rs.uniform(.023,.155,n)**1.3
def make_chips(t,hero,theta):
    s0=(.4+smooth(15.45,16.52,t)*.6)*(1.-smooth(23.27,25.59,t))
    leaping=smooth(36.87,39.1,t)*(1.-smooth(40.,41.61,t))
    a=Rotation.from_rotvec([.171*t,.331*t,-.195*t]).apply(a0)
    x=a*rad[:,None]
    sz=smalls.copy()*s0
    opening=smooth(17.15,23.85,t)
    x*=.655+14.7*opening**2
    x[:,2]*=.43
    x[:,1]+=x[:,0]*.255*opening
    x[:,0]*=1.+.81*opening
    sz*=1.+8.4*opening**2
    if t>=35:
        k=spare[:,3]
        v=np.maximum(0.,(t-36.48-k*1.85))
        x=a0*rad[:,None]*(.54+1.38*v[:,None]**1.68)
        x[:,1]+=(.69-v*.8)*v-v*v*(.47+k*.62)
        x[:,2]*=.51
        sz=smalls*(1.5+spare[:,1]*4.78)*np.clip(v*3.,0,1)*(1.-smooth(40.,41.75,t))
    return x,sz
def treat(t,hero,rot,chips=False):
    f=1.455
    P=hero.copy()
    step=jitter(t)
    P[:2]+=step
    z=R0*f/P[2]
    origin=np.array([P[0]*z/f,P[1]*z/f,z])
    row=proto[None,:].copy()
    row[0,:3]=origin;row[0,8:]=rot.as_quat()
    d=dict(eye=(0.,0.,0.),view=tuple(np.eye(3).ravel()),fl=f,focus=max(.145,z-.121))
    sunpass.use();sunpass.clear(depth=1.)
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    A.use();A.clear(.0,.0,.0,200.,depth=1.)
    configure(d,False);mesh['travel'].value=t
    bb,vv=chosen[:2];bb.write(row.astype('f4'));vv.render(instances=1)
    if chips:
        cloud,scale=make_chips(t,P,rot)
        data=np.zeros((n,12),'f')
        data[:,:3]=cloud*R0+origin
        data[:,3]=scale*R0
        data[:,4:8]=spare
        data[:,8:]=Rotation.from_rotvec(a0*((spare[:,1,None]-.5)*t*2.97)).as_quat()
        for group,sl in zip(batch[:7],np.array_split(data,7)):
            b,va,cap,_=group
            assert len(sl)<=cap
            b.write(sl);va.render(instances=len(sl))
    ctx.disable(gl.DEPTH_TEST)
    return A
drift=Shader("drift");ridge=Shader("ridge")
exitQ=Rotation.from_matrix(np.array(camera(3.312)['view']).reshape(3,3).T)*Rotation.from_quat(state(3.312)[lead,8:])
initialQ=Rotation.from_rotvec([.49*11.5,.51*11.5,-.73*11.5])*anchor
arc=(exitQ*initialQ.inv()).as_rotvec()
def history(t):
    if t<20.62:inner(t)
    else:
        plate(t)
        if t<23.67:
            global silica
            if silica is None:silica=Silica(ctx,gl,size)
    p=point(flight(t))
    x=min(t,26.5)-15.
    if t>36.47:x+=1.15*(t-36.47)**1.43
    rot=Rotation.from_rotvec([.49*x,.51*x,-.73*x])*anchor
    if t>36.47:
        k=smooth(36.56,40.41,t)
        rot=Rotation.from_rotvec(arc*k+np.array([0.,.62,-.39])*sin(pi*k))*initialQ
    if t>39.76: beach(t)
    if t<27.94 or t>36.94:treat(t,p,rot,t<25.59 or t>=36.95)
    proc=drift if t<23.41 else ridge
    proc(T,t,hero=tuple(p),src=A,tex=Q if t<23.41 else B,aux=background)
    if 20.62<=t<23.67:
        silica.render(T,t,(t-12.58)*4.46,(.044*sin((t-13)*.96),.039*sin((t-12.8)*1.1)))
    return T



def true_shape():
    sx,sy,sz=proto[4:7]
    g=geometry*np.array([.88+.41*sz,.765+.27*sx,1.097])
    g=Rotation.from_euler('z',sy*math.tau*1.73).apply(g)
    return Rotation.from_euler('y',-sx*math.tau).apply(g)
dimensions=true_shape()
# The rotation and convex hull drive the rolling contact. Only the little grain rises on its facets.
slide=knots([[47.7,.585,.5828,.0687],[48,.5853,.5828,.0687],[48.6,.5764,.5848,.0713],[49.,.5613,.5846,.074],[49.34,.5431,.5837,.077],[49.8,.5116,.5817,.0819],[50.,.4959,.5807,.0843],[50.35,.4664,.5787,.0888],[50.56,.4512,.5668,.092],[51.1,.442,.531,.093],[51.85,.463,.565,.089],[53.42,.539,.602,.081],[54.8,.577,.613,.074],[56.47,.578,.579,.073],[57.52,.527,.544,.075],[58.16,.487,.536,.077],[58.73,.474,.555,.076],[59.32,.466,.578,.074],[60.1,.443,.586,.067],[61.31,.405,.542,.061],[62.26,.397,.476,.057],[63.5,.445,.441,.052],[64.4,.518,.459,.056],[65.3,.49,.484,.062],[66.7,.449,.542,.066],[67.6,.44,.571,.066],[68.76,.477,.557,.071],[69.49,.504,.497,.082],[70.23,.498,.492,.151],[70.89,.475,.501,.486],[71.52,.475,.493,1.41],[72.5,.52,.504,1.54],[74,.54,.49,1.46]],True)
angle=knots([[47.6,0],[50.22,.0],[50.83,.55],[51.14,1.45],[52.22,3.68],[54.1,6.53],[56.8,10.32],[58.15,13.09],[58.6,13.99],[61.47,17.06],[64.8,20.17],[68.,23.3],[69.46,24.32],[70.39,24.77],[71.88,24.94],[74.,25.]],True)
glass=Shader("glass")
def human(t):
    if t<51.75:beach(t)
    if t>=49.86:plate(t)
    p=point(slide(t))
    a=float(angle(t)[0])
    turn=smooth(57.52,61.27,t)
    rot=Rotation.from_euler("xyz",[.074*a+.59*sin(.46*a)*turn,-.17*sin(a*.45)+.14*(t-58.12)*turn,-a])*anchor
    tilt=.145+.093*sin((t-50.31)*.671)+.16*smooth(56.71,58.19,t)
    q=rot.apply(dimensions)
    # Intersect the projected hull against the contact tangent of the curved surface.
    pix=p[2]*(q[:,:2]-p[:2]*q[:,2,None]/1.455)/(1.+q[:,2,None]*p[2]/1.455)
    touch=(pix[:,1]+tilt*pix[:,0]).min()
    roll=smooth(50.35,51.39,t)*(1.-smooth(58.05,58.61,t))
    p[1]+=(-touch-.94*p[2])*roll
    if t>=50.02 and t<71.864:treat(t,p,rot)
    glass(R,t,src=A,aux=background,tex=B,hero=tuple(p),tilt=tilt,sole=float(touch),rotation=a)
    return R


def samples(f,n):return min(n,4) if f<366 or f>537 else n
# Reference coordinates in units of the tracked grain's radius. The slant
# of the sunlit inclusion is preserved through the change of scale.
eta=3.688
look=np.array(camera(eta)['view']).reshape(3,3).T
model=Rotation.from_matrix(look)*Rotation.from_quat(state(eta)[lead,8:])
def align(points):
    sx,sy,sz=proto[4:7]
    return model.apply(Rotation.from_euler('y',-sx*math.tau).apply(Rotation.from_euler('z',sy*math.tau*1.73).apply(points*np.array([.88+.41*sz,.765+.27*sx,1.097]))))
rockSpace=align(np.eye(3))
# Subdivide in the actual grain's own triangular coordinates, so its
# orientation and the surface contours persist into extreme macro.
def weather(n):
    ij=np.stack(np.tril_indices(n+1),1)
    i,j=ij.T
    uvw=np.stack([n-i,i-j,j],1)/n
    k=np.flatnonzero(i<n)
    p=[k,k+i[k]+1,k+i[k]+2]
    q=k[j[k]>0]
    f=np.vstack([np.array(p).T,np.stack([q-1,q+i[q]+1,q],1)])
    high=(uvw@originalVerts[topology]).reshape(-1,8)
    high[:,3:6]/=np.linalg.norm(high[:,3:6],axis=1)[:,None]
    index=f[None]+np.arange(len(topology))[:,None,None]*len(i)
    return high.astype('f'),index.astype('u4')
piece,faces=weather(26)
crust=pack(piece,faces,state(eta)[lead:lead+1])
Zroute=knots([[11.,29.77],[11.44,25.22],[12.,12.37],[12.44,6.40],[12.91,3.18],[13.32,2.01],[13.72,1.47],[14.17,1.097],[14.64,.851],[15.34,.561],[16.04,.234],[16.61,-.069],[17.18,-.416],[18.1,-1.19],[18.9,-1.87]],True)
routeXY=knots([[11.,-.17,-.22],[12.,.228,-.366],[12.75,.105,-.124],[13.36,.028,-.011],[14.,.134,.049],[14.6,.261,.102],[15.48,.44,.201],[16.57,.633,.251],[17.7,.849,.374],[18.9,1.05,.52]])
def route(t):
    time=shore(t)
    frame=camera(time)
    mat=np.array(frame['view']).reshape(3,3).T
    vec=mat@(np.array(frame['eye'])-state(time)[lead,:3])/R0
    advanced=smooth(11.,12.08,t)
    z=-float(Zroute(t)[0])
    z=vec[2]*(1.-smooth(11.,11.26,t))+smooth(11.,11.26,t)*z
    xy=(vec[:2]*z/vec[2])*(1.-advanced)+routeXY(t)*advanced
    return np.array([xy[0],xy[1],z])
def enter_camera(t,d,data,m):
    e=route(t)
    eye=data[lead,:3]+R0*(m.T@e)
    focus0=-e[2]-.43-.398*smooth(11.93,13.62,t)
    d['focus']=max(.043,R0*focus0)
    return eye
def scoria(t,d,data):
    bb,va=crust
    bb.write(np.ascontiguousarray(data[lead:lead+1],'f4'))
    mesh['closeup'].value=t
    mesh['rockRef'].value=tuple(rockSpace.ravel())
    mesh['inside'].value=3
    mesh['port'].value=size
    col(R).use(3)
    va.render(instances=1)
    mesh['closeup'].value=.0
exec(Path('inlets.py').read_text())
strata=Shader('strata')
dawn=Shader('dawn')
def inclusion(t):
    global silica
    if t>12.66:
        e=route(t)
        if t>18.63:plate(t)
        v=(t-12.58)*4.46
        sx=(.044*sin((t-13)*.96),.039*sin((t-12.8)*1.1))
        dawn(Q,t,aux=background,glide=v,sunXY=sx)
        if t>14.76:
            if silica is None:silica=Silica(ctx,gl,size)
            silica.render(Q,t,v,sx)
            p=point(flight(t))
            x=t-15.
            rot=Rotation.from_rotvec([.49*x,.51*x,-.73*x])*anchor
            treat(t,p,rot,True)
            skyframe=Q
        else:skyframe=Q
        if t>=18.55:
            drift(T,t,hero=tuple(p),src=A,tex=Q,aux=background)
            return T
        last=skyframe
        for layer in range(5,-1,-1):
            dest=extra if layer%2==1 else R
            strata(dest,t,src=last,rayEye=tuple(e),subpixel=jitter(t),section=layer)
            mica(t,e,layer,dest)
            last=dest
            if layer==2 and t>14.76:
                drift(T,t,hero=tuple(p),src=A,tex=last,aux=background)
                last=T
        mip(R)
    else:
        R.clear(.038,.024,.018,1.);mip(R)
    if t<14.53:return beach(t)
    return R






def draw(t):
    if 11.<t<18.82:return finish(inclusion(t),t)
    if t>=47.783:return finish(human(t),t)
    if 15.484<=t<=40.96:return finish(history(t),t)
    if 12.58<=t<=20.6:return finish(inner(t),t)
    if t<3.07:return plate(t)
    if t<7.5:return flashover(t)
    return finish(beach(t),t)




if arg.snap:
    for tm in arg.snap:
        before=time.monotonic();arr=draw(tm)
        cv2.imwrite('checks/'+arg.part+'%05.2f.jpg'%tm,arr[::-1,:,::-1],[1,96])
        print(tm,round(time.monotonic()-before,3),flush=True)
else:
    dest=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{H}','-r',str(fps),'-i','-','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','fast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-g','30','-movflags','+faststart',arg.out],stdin=sp.PIPE)
    for f in range(arg.first,arg.last):
        if arg.aa>1 and (3.46<=f/30.<37.79 or 37.8<f/30.<68. or 68.<f/30.<73.5):
            sm=np.zeros((H,w,3),'f')
            count=samples(f,arg.aa)
            for sub in range(count):
                sm+=draw((f+.58*((sub+.5)/count-.5))/fps)
            a=(sm/count+.5).astype('u1')
        else:a=draw(f/fps)
        dest.stdin.write(a.tobytes())
        if f%30==0:print(f,'frames,',round(time.monotonic()-start,2),'s',flush=True)
    dest.stdin.close()
    sys.exit(dest.wait())








