"""The processor at the other end of the light path. Dimensions in board units."""
import numpy as np, math
from collections import defaultdict
from math import sin,cos,atan2,pi
from boxmesh import shape
# The surface of the die lies at z=0. +x = screen right, +y = screen up.
def design():
    rng=np.random.default_rng(380176)
    mesh=defaultdict(list)
    def box(x,y,z,w,h,d,kind,theta=0.,seed=None,m=0,phase=0.):
        if seed is None:seed=rng.random()
        mesh[m].append((x,y,z,.5*w,.5*d,.5*h,kind,theta,seed,phase))
    def line(p,q,z,w,d,kind,seed=None,phase=0.,m=2):
        x,y=p;v,u=q
        l=math.hypot(v-x,u-y)
        if l<.002:return
        box((v+x)*.5,(u+y)*.5,z,l+w*.36,w,d,kind,atan2(u-y,v-x),seed,m,phase)
    def dot(x,y,z,r,d,k=7,tag=None):
        box(x,y,z,r*2,r*2,d,k,0.,tag,5)
    def border(rx,ry,z,width,depth,k,seed=.5,chamfer=.0):
        # Straight bars meet bevelled corners.
        for side in (-1,1):
            box(0,side*ry,z,2*(rx-chamfer)+.41*width,width,depth,k,0.,seed,0)
            box(side*rx,0,z,width,2*(ry-chamfer)+.41*width,depth,k,0.,seed,0)
            if chamfer:
                for b in (-1,1):
                    line((side*rx,b*(ry-chamfer)),(side*(rx-chamfer),b*ry),z,width,depth,k,seed,m=0)
    # 0 mask, 1 ceramic, 2 glass die, 3 gold, 4 nickel, 5 anodised,
    # 6 trace, 7 solder, 8 passives, 9 light, 10 copper, 11 etched centres
    box(0,0,-1.799,240,208,.26,0,m=2)
    box(0,0,-1.349,18.96,16.31,.57,1)
    box(0,0,-1.019,18.57,15.76,.144,5)
    box(0,0,-.876,17.98,15.44,.207,1)
    box(0,0,-.611,15.69,13.43,.508,5)
    box(0,0,-.324,13.007,10.75,.211,10)
    box(0,0,-.165,12.19,10.016,.263,1)
    box(0,0,-.038,11.99,9.79,.076,2,m=2)
    for x,y,z,w,d,k,j in [
       (5.993,4.894,.004,.034,.029,3,.12),
       (6.049,4.952,-.006,.035,.049,5,.132),
       (6.125,5.021,-.047,.121,.139,4,.196),
       (6.223,5.13,-.104,.048,.146,3,.226),
       (6.343,5.243,-.212,.117,.121,5,.227),
       (6.566,5.425,-.269,.149,.147,4,.392),
       (6.773,5.595,-.325,.093,.077,10,.426),
       (7.532,6.447,-.391,.317,.218,1,.472),
       (7.859,6.718,-.53,.134,.206,4,.36),
       (8.568,7.277,-.78,.058,.041,3,.403),
       (8.811,7.496,-.751,.121,.178,5,.317),
       (9.156,7.803,-1.078,.044,.041,3,.36)]:
        border(x,y,z,w,d,k,.44,j)
    # Mechanical registration at the ceramic corners. Three concentric pieces per pin.
    for sx in [-1,1]:
      for sy in [-1,1]:
        for x,y in [(8.14,6.91),(7.132,6.028)]:
            dot(x*sx,y*sy,-.322 if x<8 else -.459,.212,.733,5)
            dot(x*sx,y*sy,-.155 if x<8 else -.231,.157,.443,4)
            dot(x*sx,y*sy,.081 if x<8 else .017,.091,.096,1)
            box(x*sx,y*sy,.132 if x<8 else .07,.147,.034,.013,4,.33*sy*sx)
        line((sx*6.17,sy*4.716),(sx*6.485,sy*5.19),-.097,.146,.083,10)
    # Busses leave the four edges of the package. Their engraved traces widen
    # after crossing successive ranks of solder pads, with no billboard lines.
    for axis in range(2):
      A,B=((5.99,4.895) if axis==0 else (4.895,5.99))
      for sign in (-1,1):
        def uv(u,v):return (sign*u,v) if axis==0 else (v,sign*u)
        def pad(u,v,z,w,h,d,k,seed=.0,m=0):
            box(*uv(u,v),z,w if axis==0 else h,h if axis==0 else w,d,k,seed=seed,m=m)
        def rail(a,b,z,w,d,k,seed,phase=0.,m=2):line(uv(*a),uv(*b),z,w,d,k,seed,phase,m)
        N=round((B-.36)/.116)
        for i in range(-N,N):
          r=(i+.5)*.116;j=(i+N)%9
          tag=rng.random()
          pad(A+.266,r,-.102,.334,.069,.069,3,tag)
          pad(A+.869,r*1.084,-.202,.267,.077,.074,3,tag)
          # Arch of bonding wire with a dip at each end.
          for u in range(6):
            def point(p):return (A+.347+.514*p,r*(1.+.084*p),-.067-.087*p+.212*sin(p*pi)**.81)
            x0,y0,z0=point(u/6);x1,y1,z1=point((u+1)/6)
            p0=uv(x0,y0);p1=uv(x1,y1)
            dx=p1[0]-p0[0];dy=p1[1]-p0[1];dd=math.hypot(dx,dy)
            # A single bar rotating in its own xz plane for each short arc.
            box(.5*(p1[0]+p0[0]),.5*(p1[1]+p0[1]),.5*(z0+z1),
                math.hypot(dd,z1-z0)+.012,.021,.022,12,atan2(dy,dx),tag,2,atan2(z1-z0,dd))
          rail((A+1.03,r*1.084),(A+1.328,r*1.084),-.326,.033,.071,3,tag)
          v0=r*1.237
          v1=r*1.285
          pad(A+2.218,v0,-.708,.373,.111,.173,4,tag)
          pad(A+2.216,v0,-.614,.234,.064,.054,3,tag)
          pad(A+3.27,v1,-1.131,.624,.12,.147,10,tag)
          pad(A+3.52,v1,-1.349,.162,.087,.51,4,tag)
          pad(A+3.815,v1,-1.558,.572,.137,.154,7,tag)
          # Sparse serial trench contacts; no repeated text.
          if j in (0,2,4,6):
            for k in range(2):
              dot(*uv(A+1.85+.512*k,v0),-.692,.047,.064,9 if j==0 and k==1 else 7,tag)
          side=1 if r>0 else -1
          digit=abs(i+.5)
          lane=int(digit//8)
          offset0=.63+(N-digit)*.117+lane*.247
          p0=A+3.84
          p1=p0+offset0
          v2=v1*1.37+side*(1.236*lane)
          p2=p1+abs(v2-v1)
          p3=p2+1.216+2.4*abs(sin(3.181*lane+.21*sign))
          v3=v2+side*(1.718+.361*lane)
          p4=p3+abs(v3-v2)
          v4=v3+side*(.58+.216*lane)
          end=67. if axis==0 else 45.
          p5=p4+3.971+.327*digit
          pts=[(p0,v1),(p1,v1),(p2,v2),(p3,v2),(p4,v3),(p5,v3),(p5+abs(v4-v3),v4),(end,v4)]
          if j==8 or lane==1 and j==0:pts=pts[:5]
          for k,(u,v) in enumerate(zip(pts,pts[1:])):
            base=-1.612+.004*(j%3)
            w=.049+.026*(j==0)+.007*tag
            rail(u,v,base,w+.031,.067,5,tag)
            rail(u,v,base+.038,w,.034,6,tag,lane+.5*axis)
          for u,v in pts[2::2]:
            dot(*uv(u,v),-1.569,.059,.059,3,tag)
            dot(*uv(u,v),-1.527,.028,.036,1,tag)
          if len(pts)<8:
            dot(*uv(*pts[-1]),-1.619,.099,.136,9,tag)
        # Repeating components in breaks between channels.
        for cohort in (-1,1):
          for i in range(6):
            r=(i+.5)*1.16*cohort
            for j in range(3):
              tag=rng.random()
              u=A+2.662
              v=r+j*.141
              pad(u,v,-.642,.253,.116,.234,8,tag)
              pad(u-.091,v,-.529,.064,.121,.067,4,tag)
              pad(u+.091,v,-.529,.064,.121,.067,4,tag)
    # Microfabrication around the central controller: regulators, banks of
    # ceramic capacitors, sense resistors, pad arrays and copper guard rings.
    def lump(x,y,a,b,rotation):
        def sub(u,v,z,w,h,d,k,seed=None,m=0):
            box(x+u*cos(rotation)-v*sin(rotation),y+u*sin(rotation)+v*cos(rotation),z,w,h,d,k,rotation,seed,m)
        seed=rng.random()
        sub(0,0,-1.602,a+.119,b+.148,.142,5,seed)
        sub(0,0,-1.513,a,b,.193,8,seed)
        for q in [-.393,.393]:
            sub(a*q,0,-1.47,.212*a,b+.011,.28,4,seed)
    def ic(x,y,w,h,tall):
        z=-1.513
        tag=rng.random()
        box(x,y,z,w+.297,h+.22,.302,1,seed=tag)
        box(x,y,z+.38*tall,w,h,.773*tall,5,seed=tag)
        box(x,y,z+.781*tall,w-.117,h-.126,.033,11,seed=tag)
        for i in [-1,1]:
          for j in range(-int(w/.56),int(w/.56)+1):
            box(x+j*.241,y+(h*.5+.124)*i,-1.431,.116,.325,.229,4,seed=tag)
            box(x+j*.241,y+(h*.5+.327)*i,-1.557,.122,.227,.123,10,seed=tag)
        for i in (-1,1):
          for j in (-1,1):
            dot(x+i*(w/2-.23),y+j*(h/2-.24),z+.794*tall+.041,.06,.011,7,tag)
    for sx in (-1,1):
      for sy in (-1,1):
        for i,j in [(10.3,8.3),(10.71,8.3),(10.3,9.1),(11.41,8.3)]:
           lump(sx*i,sy*j,.598,.252,.5*pi)
        for k in range(5):
           for j in range(5):
             lump(sx*(12.367+j*.411),sy*(8.428+k*.709),.609,.227,.5*pi)
        for ax,ay,w,h in [(18.63,11.9,4.4,3.16),(24.26,13.349,3.77,4.577),(27.4,6.7,2.37,3.07),(35.1,11.51,6.57,4.42),(39.77,21.72,6.7,4.39),(11.22,23.9,4.31,3.23),(52.,9.1,4.39,5.778),(18.4,26.2,3.43,2.42),(28.11,25.8,7.9,5.017)]:
           ic(sx*ax,sy*ay,w,h,rng.uniform(.67,1.46))
        for i in range(9):
            y=9.318+i*.886
            trace=[(sx*(8.65-i*.011),sy*y),(sx*(9.96+i*.112),sy*y),(sx*(13.29+i*.112),sy*(y+3.33)),(sx*15.88,sy*(y+3.33))]
            for a,b in zip(trace,trace[1:]):line(a,b,-1.611,.059,.079,6,i*.1,1.3)
            dot(*trace[-1],-1.554,.091,.088,10)
        for j in range(6):
          for k in range(5):
            lump(sx*(20.11+j*.49),sy*(17.07+k*.94),.776,.271,pi*.5)
            lump(sx*(30.91+j*.48),sy*(15.35+k*.971),.687,.263,pi*.5)
        for x0,y0 in [(13.323,4.11),(31.96,3.6),(5.68,14.78),(4.61,30.67),(24.91,24.16),(47.4,1.61),(23.7,6.41),(45.,15.16),(34.086,22.04)]:
          for j in range(7):
            yy=y0+j*.469
            for k in range(2):
                lump(sx*(x0+1.342*k),sy*yy,.863,.364,0.)
        for x0,y0 in [(10.3,10.92),(47.5,23.91),(19.93,20.33),(43.1,7.21),(37.86,26.64),(7.91,18.76)]:
            for j in range(6):
                for k in range(5):
                    u=sx*(x0+.282*k);v=sy*(y0+.28*j)
                    dot(u,v,-1.634,.106,.103,7)
                    dot(u,v,-1.573,.054,.044,1)
    # Power regulators; capacitor banks along the left supply rails.
    for y in (14.86,19.11,23.36,27.61):
        for j in range(3):
            x=-26.72-4.63*j
            if y>21. and j<2:continue
            t=rng.random()
            box(x,y,-.876,3.612,3.286,1.617,5,seed=t)
            box(x,y,-.034,3.283,2.946,.112,11,seed=t)
            for s in (-1,1):
                for z,w,h,d,k in [(-1.03,.387,2.082,1.298,4),(-1.486,.791,2.092,.333,10),(-1.351,.911,1.181,.113,7)]:
                    box(x+s*1.764,y,z,w,h,d,k,seed=t)
    for y in [-15.49,-21.74]:
        for j in range(4):
            x=-24.98-4.02*j
            t=rng.random()
            box(x,y,-1.509,3.57,3.636,.369,1,seed=t)
            for r,z,d,k in [(1.69,-1.273,.17,4),(1.512,-.541,1.614,5),(1.49,.287,.093,4),(1.28,.341,.013,1),(1.226,.35,.019,7)]:dot(x,y,z,r,d,k,t)
            for a in [0.,pi*.5]:box(x,y,.364,1.73,.061,.008,1,a,t,2)
    for i in range(15):
        y=14.871+.386*i
        for a,b in (((36.7,y),(34.17,y)),((34.17,y),(31.945,y-2.225)),((31.945,y-2.225),(28.3,y-2.225))):line(a,b,-1.602,.072,.051,6,.08+i*.052)
        dot(36.7,y,-1.532,.113,.072,4)
        dot(36.7,y,-1.478,.058,.051,1)
    # Differential pairs across the side channels
    for sx in [-1,1]:
        for i in range(6):
            seed=rng.random()
            for k in range(2):
                y=(i-2.5)*.486+.142*k
                route=[(10.5,y*.61),(15.21+i*.045,y*.61),(15.8+i*.045,y),(21.96,y),(22.62,.476+y),(29.31,.476+y),(30.33,-.327+y),(43.3,-.327+y)]
                for (a,b),(c,d) in zip(route,route[1:]):line((sx*a,b),(sx*c,d),-1.612,.037+.017*k,.072,6,seed)
                dot(sx*43.3,-.327+y,-1.536,.063,.071,4,seed)
        for i in range(4):
            x=sx*(22.67+1.161*i)
            for j in range(2 if sx==1 else 4):lump(x,-1.88-.478*j,.908,.307,.0)
        for i in range(3):
            x=sx*(16.672+.572*i)
            for j in range(3 if sx==-1 else 1):lump(x,2.564+1.031*j,.803,.318,pi*.5)
    for x,y,w,h in [(39.327,-16.452,6.184,4.136),(14.636,-15.271,3.237,3.87),(27.3,16.532,3.286,4.761),(-17.231,18.67,2.73,5.628),(-14.312,-24.843,1.013,5.21),(43.92,18.72,3.38,7.99)]:ic(x,y,w,h,.931)
    for i in range(18):
        u=16.43+i*.316
        for a,b in [((u,-12.69),(u,-14.07)),((u,-14.07),(u+1.371,-15.441)),((u+1.371,-15.441),(u+1.371,-18.353))]:line(a,b,-1.606,.057,.058,6,i*.05)
        dot(u+1.371,-18.353,-1.557,.079,.074,7)
    return mesh
if __name__=='__main__':
    for k,v in design().items():
       print(k,len(v),len(v)*len(shape(k)[1])//3)

