from math import sin,cos,pi,exp
from scipy.interpolate import CubicSpline,PchipInterpolator
import numpy as np
# Camera space uses +Z as the forward direction. The first derivative follows the silver flow.
def rail(points,begin=None,end=None):
 d=np.array(points,float)
 return CubicSpline(d[:,0],d[:,1:],axis=0,bc_type=((1,np.array(begin)) if begin is not None else 'natural',(1,np.array(end)) if end is not None else 'natural'))
def ease(a,b,x):
 u=min(1.,max(0.,(x-a)/(b-a)))
 return u*u*(3.-2.*u)
def project(p,sub=0.,height=1080):
 x,y,z,a,b,r,f,focus=p
 front=np.array([sin(b)*cos(a),-sin(a),cos(b)*cos(a)])
 right=np.array([cos(b),0.,-sin(b)])
 up=np.cross(front,right)
 mat=np.array([right*cos(r)+up*sin(r),up*cos(r)-right*sin(r),front])
 mat[:2]+=mat[2]*np.array([[sub],[(2*sub+.5)%1.-.5]])/(f*height)
 return dict(view=tuple(mat.T.ravel()),eye=(x,y,z),fl=f,focus=focus)
# Melt to the first bank of coils and on to the suspended crystal.
rack=rail([
 [74.,.5537,.4212,.3003,.62548,-.52944,-.10169,1.20449,.76],
 [74.62,.315,.392,.788,.543,-.526,-.098,1.173,.85],
 [75.23,-.024,.432,1.458,.29,-.423,-.106,1.099,1.76],
 [75.92,-.503,.688,2.47,-.109,-.339,-.117,.996,2.96],
 [76.72,-.641,1.52,3.89,-.351,-.219,-.062,.931,2.79],
 [77.34,-.393,2.63,5.38,-.333,.019,.039,.914,2.25],
 [77.96,.028,3.78,7.115,-.046,.226,.129,.965,2.68],
 [78.57,.672,4.456,8.823,.376,.088,.139,1.022,4.19],
 [79.27,1.674,4.266,10.39,.71,-.373,.093,1.093,5.01],
 [80.02,2.41,3.314,11.71,.671,-.766,.048,1.229,4.37],
 [80.86,2.29,2.05,13.168,.474,-1.157,-.05,1.331,2.63],
 [81.57,1.975,1.213,14.146,.187,-1.579,-.115,1.27,1.63],
 [82.47,1.798,.95,15.328,-.101,-2.156,-.113,1.139,1.367],
 [83.35,.726,1.38,16.91,-.244,-2.856,-.064,1.159,2.021],
 [84.23,-1.494,2.45,17.606,-.251,-3.494,.033,1.161,2.965],
 [85.26,-3.917,3.601,16.083,-.115,-4.162,.069,1.077,3.626],
 [86.14,-4.657,4.705,13.668,.013,-4.756,.083,.975,4.206],
 [87.01,-4.38,5.648,11.455,.145,-5.226,.084,1.022,4.46],
 [87.9,-3.425,5.937,10.519,.204,-5.553,.079,1.162,4.56],
 [88.86,-2.128,5.651,10.209,.161,-5.819,.024,1.325,3.89],
 [89.78,-.996,5.368,10.411,.125,-6.046,-.038,1.394,3.5],
 [90.45,-.424,5.482,10.932,.169,-6.166,-.082,1.313,3.22],
 [91.,-.154,5.748,11.608,.301,-6.219,-.138,1.217,2.42],
 [91.63,-.04,5.943,12.566,.531,-6.271,-.134,1.054,1.93],
 [92.2,.0,5.728,13.419,.722,-2*pi,-.081,.979,1.32]],
 [-.383,-.075,.671,.073,-.124,-.079,-.034,.145],
 [.02,-.815,1.161,.202,0.,.107,-.061,-1.37])
PLATE=4.88
MID=14.43
FACTOR=1280.
# At close range switch units only, following the same wafer plane.
def descent(t):
    p=rack(92.2).copy()
    dt=t-92.2
    a=dt
    dy=p[1]-PLATE; dz=MID-p[2]
    p[0]=.02*a*exp(-a*2.71)
    p[1]=PLATE+dy*exp(-.815/dy*a-.318*a*a)
    p[2]=MID-dz*exp(-1.161/dz*a-.117*a*a)
    p[3]=.722+.202*a*exp(-a*1.62)-.627*ease(92.72,96.18,t)
    p[5]=-.081+.107*a*exp(-a*1.53)+.117*ease(92.6,94.74,t)-.112*ease(94.74,96.8,t)
    p[6]=.979-.061*a*exp(-a)+.02*ease(94.1,96.,t)
    p[7]=max(.002,(p[1]-PLATE)/sin(p[3]))
    return p
def lens(t):
 if t<=92.2:return rack(t)
 return descent(t)
if __name__=='__main__':
 for t in np.arange(92.2,96.44,.2):
    p=descent(t)
    print(round(t,2),np.round((p[:3]-[0,PLATE,MID])*FACTOR,2),round(p[3],2),round(p[7]*FACTOR,2))

