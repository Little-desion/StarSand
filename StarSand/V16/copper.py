from steer import *
import numpy as np
change=95.22
def lower(t):
 p=descent(t)
 p[:3]=(p[:3]-[0.,PLATE,MID])*FACTOR
 p[4]+=2.*pi
 p[7]*=FACTOR
 return p
paths=rail([
 [change,*lower(change)],
 [95.52,-.012,1.624,-7.635,.158,-.023,.004,.986,9.03],
 [95.98,-.223,.898,-2.002,.076,-.092,-.090,.964,6.03],
 [96.68,-.654,.753,2.343,-.037,-.059,-.167,.965,5.19],
 [97.41,-.737,1.096,6.143,.016,.173,-.124,.991,5.45],
 [98.24,.179,2.328,10.784,.184,.327,.053,1.025,7.456],
 [99.09,1.628,3.688,15.741,.391,.164,.195,1.031,8.913],
 [99.71,2.068,3.364,19.643,.388,-.103,.167,1.067,7.331],
 [100.51,1.242,2.114,25.413,.227,-.241,.046,1.146,7.47],
 [101.36,.112,1.124,31.003,.049,-.101,-.084,1.138,6.001],
 [102.17,-.512,.764,36.379,-.052,.048,-.124,1.052,5.929],
 [103.12,-.408,.701,42.76,-.129,.085,-.071,.948,6.872],
 [104.11,.072,1.184,49.35,-.158,.019,.033,.908,9.06],
 [105.,.312,1.972,55.37,-.123,-.061,.059,.956,11.12],
 [105.85,.114,2.893,61.324,-.021,-.045,.041,.979,16.1],
 [106.57,-.113,4.423,66.73,.186,.019,.014,.975,17.81],
 [107.23,.041,6.814,71.113,.498,.126,-.041,.951,14.618],
 [107.97,.929,10.211,74.994,.867,.183,-.089,.927,15.042],
 [108.83,2.253,16.94,79.16,1.193,.211,-.149,.953,21.61],
 [109.58,3.593,25.287,82.517,1.402,.179,-.217,.966,29.93],
 [110.48,4.676,38.412,86.242,1.554,.115,-.331,.995,43.15],
 [111.14,5.26,49.24,89.557,1.607,.089,-.387,1.046,53.21]
 ],(lower(change+.0001)-lower(change-.0001))/.0002)
def follow(t):return paths(t) if t>=change else lower(t)
def geometry():
 # k0,1 copper track and darker face, 2 via,3 polished shield,4 traces,5 ceramic,6 gold,7 blue
 # k10 frame,11 vents,12 front panel,13 light slit,14 utilities,15 cooling fins
 from random import Random
 gen=Random(3892)
 ran=gen.random;choose=gen.choice;u=gen.uniform
 parts=[[],[],[]]
 def add(x,y,z,w,h,d,k,stage=0,a=0,tag=0,j=0):
    parts[j].append((x,y,z,w*.5,h*.5,d*.5,k,ran(),a,stage,tag))
 def road(x,z0,z1,w,h,k=0,level=0,tag=0):
    add(x,.5*h,(z0+z1)*.5,w,h,z1-z0,k,level,tag=tag)
 def via(x,y,z,r,h,k=2,level=0,tag=0):
    add(x,y,z,r*2,h,r*2,k,level,tag=tag,j=1)
 def bus(x,z0,z1,w,y,thick,k=0,level=0):
    add(x,y,.5*(z0+z1),w,thick,z1-z0,k,level)
 # Four central leads. The path out of the processor is continuous with the bevelled seam in the service aisle.
 for s in [-1,1]:
    road(s*.246,-46,47.94,.125,.102,0)
    for end in range(14):
        z=47.94+end*.378
        k=1.-end/14.
        road(s*(.056+.19*k),z,z+.395,.024+.095*k,.014+.088*k,6 if end>7 else 0)
    road(s*.316,-46,48.15,.012,.068,4)
    road(s*.103,-48,46.97,.061,.057,1)
    for j in range(10):
        x=s*(.583+.144*j)
        for z0,z1 in [(-54.,-7.+j*.72),(-6.91+j*.72,14.611+j*1.34),(14.713+j*1.34,36.+j*.87)]:
            road(x,z0,z1,.092,.029+.018*(j%3),choose((3,0,0,3,4)))
            via(x,.034,z0,.061,.073)
    for i in range(228):
        z=-8.+i*.234
        add(s*.427,.021,z,.085,.03,.107,6 if i%11==4 else 3)
    # Repeated broad leads, vias, test walls and dark cavities on each side.
    for j in range(18):
       x=2.164+j*1.516
       z=-34.+ran()*2.
       while z<47.81:
          span=u(2.037,5.64)
          a=z+span*.5
          level=gen.randrange(3)
          strength=(1.13+.17*j)*(.26+.74*ease(-11.,6.,z))*(.83+.82*ease(29.,41.,z))
          if j==0: strength*=.46+.991*ease(24.,34.,z)
          y=choose([.233,.438,.654,.734,.962,1.149])*strength
          row=1.12 if j>1 else .763
          q=s*(x+.363)
          add(q,.5*y,a,row,y,span-.156,choose((1,3,5,1)),level)
          add(q,y+.017,a,row*.94,.034,span-.253,choose((0,3,1)),level)
          if j<8:
             add(q-s*row*.474,y*.649,a,.104,.024,span-.112,0,level)
             add(q+s*.16,.55*y,z+.21,row*.77,.069,span*.17,4,level)
          code=ran()
          if j<7 and code<.334:
             for ii in range(4):
               for kk in range(2):
                   zz=z+span*(.19+ii*.197)
                   xx=q+(kk-.5)*row*.474
                   via(xx,y+.068,zz,row*.142,.106,2,level)
                   via(xx,y+.129,zz,row*.091,.021,choose([6,3,0,2]),level)
          elif code<.72:
             for ii in range(3):
                xx=q+row*(ii-1)*.277
                add(xx,y+.069,a,row*.164,.087,span-.393,0 if j<5 else 3,level)
             add(q,y+.123,z+.367,row*.768,.032,.164,1,level)
          else:
             for ii in range(6 if j<11 else 3):
                add(q,y+.071,a+(ii-2.5)*.151,row*.66,.086,.083,3,level)
          if j<=5:
             x1=s*(x+1.016)
             h2=max(.298,y+.13+u(.0,.912))
             via(x1,.5*h2,a,.177,h2,2,level)
             via(x1,h2,a,.218,.144,0,level)
             via(x1,.117,a,.218,.234,1,level)
             bus(x1,a,a+u(1.6,4.53),.187,h2,.139,0,level)
          z+=span
 # real arched overpasses with end caps, insulators and transverse signal lines
 for i,z in enumerate([3.16,5.91,9.53,12.55,17.44,22.47,26.31,29.36,31.52,34.97,37.96,40.34,42.93,45.204,47.24,49.805]):
    height=[1.292,1.76,1.84,2.17,2.437,3.07,3.1,2.573,2.31,2.44,2.981,3.373,3.81,4.08,4.356,4.62][i]
    gap= 3.85 if 3<=i<=6 else (2.033 if i<10 else 1.724)
    half=.22 if i<9 else .387
    s=1 if i%2 else -1
    length=gap*2+.243
    if 1<=i<=6:
       length=gap-.471
       middle=s*(gap*.5+.283)
       if i==5 or i==4:middle=-abs(middle)
       if i==2:middle=abs(middle)
    else:middle=0.
    for side in [-1.,1.]:
        x=side*gap
        via(x,height*.5,z,half*.693,height,2,1)
        via(x,.072,z,half,.146,0,1)
        via(x,height-.161,z,half*.883,.099,3,1)
        add(x,height-.219,z,half*1.22,.046,half*1.53,7 if i>8 else 6,1)
        add(x+side*.823,height+.01,z,1.646,.117,half*1.181,0,1)
    add(middle,height,z,length,.121,half*1.521,0,2)
    add(middle,height-.055,z-.72*half,length*.967,.043,.061,1,2)
    add(middle,height+.069,z,length*.932,.027,.044,6 if i<12 else 7,2)
    if i>=7:
       for j in range(5):
          add(middle,height+.16,z+(j-2)*.096,length+.093,.104,.076,1 if j%2 else 3,2)
       add(middle,height-.124,z,length-.436,.068,.046,6 if i<12 else 7,2)
    if i>=10:
       for side in (-1,1):
          for j in range(5):
             add(side*(gap+.061+j*.139),height*.614,z,.097,height*.814,.518,3,1)
 # Above the far side of the mask the upper interconnects hang from a second plane.
 for s in [-1,1]:
    for strip0 in range(14):
       x=s*(5.81+strip0*1.652)
       y=7.13+1.28*strip0
       for j in range(6):
          z=8.11+j*7.824+1.57*cos(strip0*11.+j)
          offset=.938*cos(strip0*13.+j)
          via(x,4.47+offset,z,.538,9.16+offset*2,2,2)
          via(x,8.901+offset*2,z,.768,.332,0,2)
          add(x,9.01+offset*2,z,.85,.323,7.59,1,2)
          add(x+s*.8,8.25+2.*offset,z+.48,1.91,.214,.47,0,2)
          add(x,9.12+offset*2,z,.062,.144,7.21,6,2)
          if strip0<8:
             via(x+1.27,.48*y,z+.418,.161,y,2,1)
             add(x+1.27,y,z+.48,2.41,.141,.46,0,2)
    for j in range(32):
       z=21.+j*.67
       x=s*(3.854+.39*cos(.48*j))
       h=4.721+.031*j+.393*sin(.79*j)
       via(x,h*.5,z,.137,h,2,1)
       add(x,h,z,.434,.129,.427,3,2)
    for j in range(7):
       z=50.3+2.476*j
       x=s*1.33
       add(x,4.934,z,.156,.186,2.523,14)
       add(x,4.817,z,.038,.042,2.169,13)
       add(.0,4.936,z,3.84,.152,.163,14)
       add(.0,4.849,z,1.626,.037,.046,13)
 # Separate server rows. Cabinet unit in each aisle has bevelled skins, drives, ventilation and repeated lights.
 # Centerline z=50 is shared by the last copper bridge and the first rack row.
 for ix in range(-12,13):
    sx=ix*5.432
    for sign in [-1,1]:
      x=sx+1.771*sign
      detail=abs(ix)<3
      for iz in range(56):
          z=48.7+iz*1.412+int(iz//9)*1.83
          if not detail and (z<56. or z>125.):continue
          index=ix*100+iz
          k=0 if detail else 2
          def box(x0,y,dx,dy,dz,kind,z0=0,sub=0):
              add(x+sign*x0,y,z+z0,dx,dy,dz,kind,0,tag=index+sub,j=k)
          box(.416,2.216,.879,4.362,1.377,10)
          box(.397,4.463,.968,.124,1.381,14)
          box(.349,4.537,.623,.054,.79,15)
          box(.292,4.58,.042,.032,.771,13,.0,.14)
          box(.83,4.561,.057,.067,1.358,16,.0,.63)
          box(.092,4.598,.031,.033,1.329,16,.0,.714)
          box(.452,4.569,.786,.032,.056,16,.605,.796)
          if detail:
             box(.017,.16,.243,.202,1.371,14)
             for delta in (-.66,.66):
               box(-.024,2.301,.12,4.284,.06,14,delta)
               box(-.042,4.263,.126,.24,.027,13,delta,.27)
             box(-.033,2.36,.118,4.03,1.212,11)
             box(-.09,2.376,.067,3.796,.037,13,.543,.38)
             box(-.09,.283,.05,.037,.986,13,.0,.041)
             for j in range(7):
                 box(-.103,.583+j*.547,.052,.452,1.032,12,-.041,j*.101)
             if ix==0:
                for j in range(28):
                    box(-.136,.427+.1367*j,.024,.028,.109 if j%3 else .197,13,-.472,.029*j)
                box(-.149,2.524,.054,.417,.031,10,-.588)
                box(.32,4.589,.317,.032,.026,13,-.533,.441)
          elif iz%3==0:
             box(-.071,2.378,.071,3.889,.041,13,.436,.383)
      add(sx+sign*1.571,.016,90.,.027,.032,83.,13,j=2)
      add(sx+sign*1.645,.037,90.,.061,.074,83.,14,j=2)
      add(sx+sign*.037,.009,90.,.018,.018,84.,14,j=2)
      if detail:
         for j in range(42):
             z=49.31+j*1.822
             add(sx+sign*.878,.011,z,1.217,.022,.009,10)
         for j in range(5):
             add(x+sign*(.497+j*.083),4.632,90.,.048,.057,83.,3 if j==1 else 14)
 return [np.array(a,'f') for a in parts]

