import numpy as np
from math import sin,cos,pi
from scipy.interpolate import CubicSpline
tau=pi*2
def machine(s):
    # Machined ferrules and retainers on the induction plumbing.
    for sign in (-1,1):
        for j in range(4):
            x=sign*(1.504+.14*j)
            pts=[[x,.07,2.44],[x,.15,3.06],[x,1.04,3.71],[x,4.17,3.88],[x,4.87,4.22],[x,5.052,5.73],[x,5.128,6.66],[x,4.86,7.49],[x,3.38,7.77],[x,.55,7.84]]
            path=CubicSpline(np.arange(len(pts)),pts)
            for a in [1.9,2.23+j*.118,2.79,4.72,6.14]:
                for g,r,h,k in [(-.034,.069,.012,1),(0.,.074,.028,1),(-.013,.076,.003,2),(.016,.076,.003,0),(.029,.068,.006,0)]:
                    s.pipe(path(np.linspace(a+g-h,a+g+h,6)),r,k,tag=719.,n=18)
        # coax ports on the near banks and thermal breaks between the turns
        for j in (0,3):
            x=sign*2.014+.21
            z=5.47+(.18 if sign==1 else 0.)+(j//3)*2.471
            r=.861 if j==0 else .613
            for b in range(7):
                h=.622+b*.94
                s.band(x,z,h,r+.055,.064,.038,1,n=86)
                s.band(x,z,h-.026,r+.074,.063,.015,2,n=86)
                for off in (-1,1):
                   theta=pi*(.5+off*.287)
                   px,pz=x+cos(theta)*(r+.21),z+sin(theta)*(r+.21)
                   s.drum(px,pz,h-.16,h+.21,.051,1,n=12)
                   s.drum(px,pz,h-.087,h+.12,.063,0,n=12)
                   s.drum(px,pz,h-.054,h+.013,.065,2,n=12)
    # A two-level annular carrier with brass lugs, cap screws, seats, slots and heating elements.
    for r,ht,dep,h,k in [(4.867,1.154,.052,.094,0),(4.74,1.17,.016,.059,2),(4.588,1.19,.042,.051,0),(4.05,1.1,.11,.165,1),(3.966,1.134,.036,.054,2),(3.891,1.085,.060,.046,1),(3.79,1.068,.043,.037,0),(3.51,.911,.175,.037,2),(3.411,.887,.066,.059,1)]:
        s.band(0,14,ht,r,dep,h,k,n=212)
    for i in range(72):
        a=i*tau/72
        s.band(0,14,1.099,3.863,.073,.019,2 if i%6 else 3,n=5,a=a+.006,b=a+.079)
        s.band(0,14,.832,3.434,.113,.132,9,n=4,a=a+.004,b=a+.083)
        if i%2:continue
        px,pz=4.19*cos(a),14+4.19*sin(a)
        s.drum(px,pz,1.17,1.219,.081,1,n=22)
        s.drum(px,pz,1.218,1.236,.054,0,n=6)
        s.drum(px,pz,1.235,1.24,.029,1,n=6)
        s.band(0,14,1.045,4.94,.28,.293,0,n=5,a=a+.005,b=a+.032)
        s.band(0,14,1.21,4.9,.061,.018,4,n=3,a=a+.007,b=a+.025)
    # Instrumentation around the growth furnace and copper supply braids.
    for i in range(26):
        a=(i+.3)*tau/26.
        if sin(a)<-.732:continue
        px,pz=6.723*cos(a),14+6.723*sin(a)
        r=.167 if i%3 else .24
        s.drum(px,pz,.05,10.52,r,1,n=18)
        for b in (1.28,2.81,4.98,8.13,9.87):
            s.drum(px,pz,b,b+.151,r+.044,0,n=16)
            s.drum(px,pz,b+.057,b+.085,r+.046,2 if i%2 else 1,n=16)
        for k in (-1,1):
            s.drum(px-sin(a)*.313*k,pz+cos(a)*.313*k,.01,11.288,.031,2 if k<0 else 0,n=12)
        h=np.linspace(0.,1.,23)
        r=4.9+1.772*(1.-np.cos(h*pi*.5))
        s.pipe(np.array([r*np.cos(a+.071*h),.64+1.71*np.sin(h*pi*.5),14.+r*np.sin(a+.071*h)]).T,.077,2,n=12)
    for yy in [2.01,5.45,7.72]:
        s.band(0,14,yy,6.854,.38,.171,1,n=171,a=-.75,b=3.89)
        s.band(0,14,yy+.043,6.523,.066,.041,0,n=171,a=-.75,b=3.89)
        for i in range(11):
            s.band(0,14,yy-.077,6.504,.063,.028,4,n=17,a=-.71+i*.41,b=-.61+i*.41)
    # Chuck. Machined relief, sapphire glass and fingers on the moving axis.
    for y,r,d,k in [(1.246,.109,.093,0),(1.321,.126,.052,1),(1.391,.182,.032,2),(1.46,.202,.063,0),(1.58,.21,.024,0),(1.635,.213,.023,1),(1.82,.246,.045,0),(2.08,.291,.055,1),(2.123,.29,.027,0),(2.26,.158,.135,1),(2.489,.146,.093,2),(2.568,.169,.051,0)]:
        s.band(0.,14.,y,r,r*.45,d,k,809.,n=96)
    for i in range(24):
        a=i*tau/24
        s.band(0,14,1.581,.218,.016,.207,1,n=4,a=a,b=a+.113,tag=809.)
        if i%3:continue
        s.band(0,14,1.302,.143,.061,.185,1,n=6,a=a+.05,b=a+.488,tag=809.)
        s.band(0,14,1.963,.296,.033,.131,1,n=6,a=a+.05,b=a+.402,tag=809.)
        s.drum(.228*cos(a),14+.228*sin(a),1.836,1.901,.035,1,809.,n=6)
    # The meniscus rises from the melt at the contact line. Its radius follows the boule.
    s.lathe(0,14,[(1.216,.615),(1.22,.592),(1.23,.573),(1.248,.556),(1.268,.545),(1.31,.539),(1.375,.534)],14,detail=296)
    # Tensioned wire guides travel with the cutting plane.
    for i in range(-73,28):
        s.drum(4.88+i*.059,14.,-1.584,1.584,.0049,13,float(i),n=8,axis=0)
    for sign in (-1,1):
        x=sign*1.584
        for y0,y1,r,k in [(.57,6.65,.084,15),(.59,.754,.158,16),(6.49,6.66,.158,16),(.69,6.53,.103,15)]:
            s.drum(x,14.,y0,y1,r,k,n=38)
        for j in range(26):
            h=.573+j*.236
            s.drum(x,14.,h,h+.029,.108,16,n=20)
        s.drum(x+sign*.167,14.,.4,6.78,.053,15,n=20)
        for j in range(7):
            h=.689+j*.968
            s.drum(x,14.,h,h+.061,.119,17 if j%2 else 15,n=24)

