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
        source=common+Path('shot/'+name+'.frag').read_text().replace('//BANK',Path('shot/bank.glsl').read_text()).replace('//WICK',Path('shot/wick.glsl').read_text())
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
mesh=ctx.program(vertex_shader=Path('shot/bed.vert').read_text().replace('//REACH',Path('shot/reach.glsl').read_text()),fragment_shader=Path('shot/bed.frag').read_text().replace('//EMBER',Path('shot/crust.glsl').read_text()))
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
if arg.part=='clear':lens=Shader('clarity')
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
        data=np.column_stack([row,np.tile([0.,0.,0.,2.],(len(row),1))]).astype('f4')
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
def knots(a,monotone=False):
    b=np.array(a)
    if monotone:return PchipInterpolator(b[:,0],b[:,1:],axis=0)
    return CubicSpline(b[:,0],b[:,1:],axis=0,bc_type="natural")
def basis(t,route):
    x,y,z,a,b,spin,f=route(t)
    front=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
    side=np.array([cos(b),0.,-sin(b)])
    vertical=np.cross(front,side)
    m=np.array([side*cos(spin)+vertical*sin(spin),vertical*cos(spin)-side*sin(spin),front])
    m[:2]+=m[2]*np.array(jitter(t)).reshape(2,1)/f
    return dict(eye=(x,y,z),view=tuple(m.T.ravel()),fl=f)
starttime=min(arg.snap) if arg.snap else arg.first/30-.035
endtime=max(arg.snap) if arg.snap else arg.last/30+.035
proto=state(8.7)[lead].copy()
R0=proto[3]
extra=sheet();Q=sheet(depth=True);R=sheet();T=sheet();D=sheet(depth=True);E=sheet(depth=True)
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
    if t<=40.:return 3.5-.266*math.tanh((43.-t)/.266)-.29*(43-t)
    # Ramp *into* the fast part within the dense wall of spray. All visible
    # descent, impact, skips and rolling run on one unbroken clock.
    h=t-40.
    if h<.32:return 2.364+.29*h+.710*(h**3/.32**2-.5*h**4/.32**3)
    return min(8.94,2.364+h-.1136)
exec(Path('slipstream.py').read_text())
if starttime<48.9 and endtime>40.:exec(Path('groundwind.py').read_text())
nearField=sheet(); middleField=sheet(); optical=sheet()
nearEdge=sheet();midDistance=sheet();further=sheet()
spread=Shader('disc');integrate=Shader('integrate')
def beach(t):
    global beachFrame,ice_path

    mesh['thaw'].value=t
    tau=shore(t);data=state(tau)
    if t>4.79:
        # A smaller weathered neighbour settles deeper into the pocket.
        # The two travelling grains retain their original size and lighting.
        size,colour,mica=(0.592, 0.402, 0.59)
        before=data[1270,3]
        data[1270,3]*=size
        data[1270,1]-=before*(1.-size)*1.062
        data[1270,6:8]=(mica,colour)
    d=camera(max(.0,min(tau,8.5)),jitter(t))
    eye=np.array(d['eye']);mat=np.array(d['view']).reshape(3,3).T
    if tau<0.:
        p=data[lead,:3];h=-tau
        eye[0]-=.613*h
        eye[1]+=2.79*h+.52*h*h
        eye[2]-=1.39*h
        d['focus']=float((mat@(p-eye))[2])-.06
    if 11.0<t<15.:eye=enter_camera(t,d,data,mat)
    if 37.82<t<40.:eye=surfacing(t,d,data,mat)
    if 40.<=t<=48.:
        d=travel21(t); eye=np.array(d["eye"])
    if t>48.:
        d=inshore(t)
        eye=np.array(d['eye'])
    storm17=37.82<t<42.46
    if storm17:
        data=carry(t,data);ice_path=data
        depth17=(np.array(d['view']).reshape(3,3).T@(data[lead,:3]-eye))[2]
        k=smooth(40.52,41.94,t)
        d['focus']=max(4.9,depth17-.078)*(1.-k)+k*d['focus']
    d['eye']=tuple(eye)
    beachFrame=d
    batches=groups+whirl if storm17 else groups
    for b,va,n,row in batches:
        if row is not None:b.write(np.ascontiguousarray(data[row],'f4'))
    if 40.003<t<48.75:
        drift=spray(t)
        for b,va,n,row in breezes:b.write(np.ascontiguousarray(drift[row],'f4'))
        batches=batches+breezes
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    sunpass.use();sunpass.clear(depth=1.)
    configure(d,True)
    if t>39.02:coastlight(t)
    if t<51.63:
        for b,va,n,row in groups:va.render(instances=n)
    if t>39.02:coastpass(t)
    A.use();A.clear(.74,.521,.33,1000. if t>48. else 200.,depth=1.)
    configure(d,False)
    if t>39.02:coastpass(t)
    for b,va,n,row in (batches if t<51.63 else []):
        if 11.<t<15. and b is chosen[0]:
            scoria(t,d,data)
        else:va.render(instances=n)
    ctx.disable(gl.DEPTH_TEST)
    if t>=52.76:return A
    skyShader(C,18.+tau,src=A,skyMap=sky,hand=t,topoSky=E if storm17 else sky,**d);mip(C)
    if t>48.:return C
    if 7.49<t<13.08 or 40.14<t<47.91:
        if t<41.83 or t>46.68:
            lens(optical,18.+tau,src=C,hand=t,closeup=t if 11.0<t<15. else .0,**d)
        for frame,layer in [(nearField,0.),(middleField,1.),(nearEdge,2.),(midDistance,3.),(further,4.)]:
            spread(frame,18.+tau,src=C,midplane=layer,hand=t,**d)
            mip(frame)
        integrate(B,18.+tau,src=C,tex=nearField,aux=middleField,soft=optical,edge=nearEdge,over=midDistance,skyback=further,hand=t,closeup=t if 11.0<t<15. else .0,**d)
    else:
        lens(B,18.+tau,src=C,hand=t,closeup=t if 11.<t<15. else .0,**d)
    return B
def finish(src,t):
    mip(src);bloom(G,t+18.,src=src);mip(G)
    post(Y,t+18.,src=src,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
def read(dst):
    return np.frombuffer(dst.read(components=3,alignment=1),np.uint8).reshape(H,w,3)

if starttime<7.53:
    video=None
    exec(Path('rush.py').read_text())
else:
    def samples(f,n):return n
if endtime>=11. and starttime<18.7:exec(Path('inclusion.py').read_text())
if endtime>14.8 and starttime<32.96:exec(Path('orbits.py').read_text())
if endtime>=27.2 and starttime<43.:exec(Path('storm.py').read_text());exec(Path('icewind.py').read_text());exec(Path('crystals.py').read_text());exec(Path('squall.py').read_text())
if endtime>39.02:exec(Path('bench.py').read_text())
def draw(t):
    if t<7.5:return flashover(max(t,0.))
    if t<11.:layer=beach(t)
    elif t<18.7:layer=inside(t)
    elif t<27.2:layer=system(t)
    elif t<42.5:layer=mount(t)
    elif t<47.93:layer=beach(t)
    else:layer=glass(t)
    return finish(layer,t)
if arg.snap:
    for tm in arg.snap:
        before=time.monotonic();arr=draw(tm)
        cv2.imwrite('checks/'+arg.part+'%05.2f.jpg'%tm,arr[::-1,:,::-1],[1,96])
        print(tm,round(time.monotonic()-before,3),flush=True)
else:
    dest=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{H}','-r',str(fps),'-i','-','-vf','vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','fast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-g','30','-movflags','+faststart',arg.out],stdin=sp.PIPE)
    for f in range(arg.first,arg.last):
        if arg.aa>1:
            sm=np.zeros((H,w,3),'f')
            count=1 if f<104 else samples(f,arg.aa)
            if 208<=f<418:count=6
            if 1470<=f<1590:count=max(count,6+round(4*math.exp(-((f-1545)/32.)**2)))
            for sub in range(count):
                shutter=(.41 if f>1950 else (.354+.143*smooth(41.3,43.14,f/30.)+.083*smooth(46.5,49.,f/30.)))
                ice_window=smooth(35.7,38.4,f/30.)*(1.-smooth(39.95,41.94,f/30.))
                shutter*=1.-.74*ice_window
                sm+=draw((f+shutter*((sub+.5)/count-.5))/fps)
            a=(sm/count+.5).astype('u1')
        else:a=draw(f/fps)
        dest.stdin.write(a.tobytes())
        if f%30==0:print(f,'frames,',round(time.monotonic()-start,2),'s',flush=True)
    dest.stdin.close()
    sys.exit(dest.wait())










