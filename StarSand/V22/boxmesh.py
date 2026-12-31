import numpy as np
from itertools import product
from math import cos,sin,pi
def shape(kind):
    data=[];ids=[]
    def face(pts,n=None):
        a=len(data)
        if n==None:
           n=np.cross(np.subtract(pts[1],pts[0]),np.subtract(pts[2],pts[0]));n=n/np.linalg.norm(n)
           if np.dot(n,pts[0])<0:n=-n
        for v in pts:data.append((*v,*n))
        ids.extend([a,a+1,a+2])
        if len(pts)==4:ids.extend([a,a+2,a+3])
    if kind in (3,4,6):
        # Bent glass fibres, rooftop loopbacks and straight longitudinal coolant pipes.
        N=9 if kind==3 else 11
        L=17 if kind==3 else (13 if kind==4 else 2)
        t=np.linspace(0.,1.,L)
        def unit(v):return v/np.maximum(1.e-9,np.linalg.norm(v,axis=-1,keepdims=True))
        if kind==3:
            p=np.column_stack([-np.sin(t*pi)**.793,-.593*np.sin(t*pi*.737)**1.4,t+.024*np.sin(t*pi*2.)])
            radius=.052
            start=[.0,1.,.0]
        if kind==4:
            p=np.column_stack([t,np.sin(t*pi)**.78-.146,.163*np.sin(t*pi)])
            radius=.067
            start=[.0,.0,1.]
        if kind==6:
            p=np.column_stack([t*0.,t*0.,t*2.-1.])
            radius=1.
            start=[.0,1.,.0]
        forward=unit(np.gradient(p,axis=0))
        r=unit(np.cross(forward,start))
        s=np.cross(r,forward)
        for i in range(L):
            for j in range(N):
                q=2*pi*j/N
                n=r[i]*cos(q)+s[i]*sin(q)
                data.append([*(p[i]+radius*n),*n])
                if i<L-1:
                    a=i*N+j
                    b=i*N+(j+1)%N
                    ids.extend([a,a+N,b,b,a+N,b+N])
    elif kind==5:
        n=12
        for i in range(n):
           a=len(data)
           for j in (i,i+1):
              c,s=cos(2*pi*j/n),sin(2*pi*j/n)
              data.extend([[c,-1,s,c,0,s],[c,1,s,c,0,s],[c,1,s,0,1,0]])
           data.append([0,1,0,0,1,0])
           ids.extend([a,a+1,a+3,a+3,a+1,a+4,a+2,a+5,a+6])
    elif kind==1:
        # circular contacts
        n=24
        for i in range(n):
           sin0,cos0=sin(2*pi*i/n),cos(2*pi*i/n)
           sin1,cos1=sin(2*pi*(i+1)/n),cos(2*pi*(i+1)/n)
           a=len(data)
           profile=[(0,-1,-1,0),(.91,-1,-.866,.5),(1.,-.89,0.,1.),(1.,.89,0.,1.),(.93,1.,.799,.60),(0.,1.,1.,0.)]
           for r,y,up,out in profile:
              data.extend([(cos0*r,y,sin0*r,out*cos0,up,out*sin0),(cos1*r,y,sin1*r,out*cos1,up,out*sin1)])
           for j in range(5):
               k=a+2*j
               ids.extend([k,k+1,k+2,k+2,k+1,k+3])
    else:
       for axis in range(3):
         cv=lambda x,y,z:tuple(np.roll([x,y,z],axis))
         b=.9 if kind==0 else 1.
         for side in [-1,1]:
            face([cv(side,-b,b),cv(side,-b,-b),cv(side,b,-b),cv(side,b,b)])
         if kind==0:
            for s,r in product([-1.,1.],repeat=2):
                face([cv(s,b*r,b),cv(s,b*r,-b),cv(s*b,r,-b),cv(s*b,r,b)])
       if kind==0:
         for x,y,z in product([-1.,1.],repeat=3):
            face([(x,y*b,z*b),(x*b,y,z*b),(x*b,y*b,z)])
    return np.array(data,'f'),np.array(ids,'u4')

