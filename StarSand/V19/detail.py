"""Procedural die, racks, trunking and three-dimensional wire looms for the fly-through."""
import numpy as np
from math import pi,sin,cos,sqrt,atan2
def die(add,parts,gen):
    # Angled bus exits, plated holes, registration marks and pairs of protection lines.
    old=list(parts[0])
    def short(x,y,z,w,h,d,m,stage=0,a=0,tag=0):add(x,y,z,w,h,d,m,stage,a,tag,2)
    def connect(a,b,y,w,d,m,stage=0):
        dx=b[0]-a[0]; dz=b[1]-a[1]
        length=sqrt(dx*dx+dz*dz)
        short((b[0]+a[0])*.5,y,(b[1]+a[1])*.5,w,d,length+w*.297,m,stage,atan2(-dx,dz))
    def cap(x,y,z,r,h,m,l=0):
        add(x,y,z,2*r,h,2*r,m,l,j=5)
    for side in (-1,1):
        for a in range(30):
            z=a*1.91-12.36
            if z>43.7:break
            for i in range(4):
                x=side*(.496+.071*i)
                v=z+.218*i
                path=[(x,v-.372),(x,v),(x+side*.179,v+.176),(side*(1.19+i*.091),v+.176),(side*(1.452+i*.091),v+.438),(side*(2.134+i*.091),v+.438)]
                for j,(p,q) in enumerate(zip(path,path[1:])):
                    connect(p,q,.084,.048,.042,3)
                    connect(p,q,.108,.023,.008,8 if i%2 else 0)
                cap(x,.106,v-.384,.039,.082,2)
                cap(x,.149,v-.384,.023,.009,6 if i==1 else 0)
            for i in range(3):
                x=side*(1.121+.277*i)
                cap(x,.098,z+.221,.128,.089,1)
                cap(x,.146,z+.221,.096,.06,3)
                cap(x,.184,z+.221,.072,.025,2)
                cap(x,.201,z+.221,.032,.016,8)
        # Inset moving filaments in the banks flanking the main data path.
        for j in range(10):
            x=side*(.583+.144*j)
            for i in range(7):
                z=-6.4+i*6.74+j*.11
                if j%4==0:short(x,.074,z,.017,.018,6.32,8)
            short(x-side*.058,.021,16.7,.023,.032,54.,3)
    # Place ribs in relief on the block that carries them and match its growth order.
    for x,y,z,w,h,d,k,variation,a,l,tag in old:
        if k not in (1,3,5) or h<.064 or w<.31 or d<.8 or abs(x)>9.35 or z<0 or z>44:continue
        u=x-np.sign(x)*w
        for j in range(5):
            dz=z+((j+.5)/5.-.5)*1.76*d
            short(u,1.21*y,dz,.057,1.283*h,.051,0,l)
            short(u,1.37*y,dz,.067,.041,.172,8 if j in (1,4) else 3,l)
        short(u,.463*y,z,.031,.016,d*1.76,8,l)
        for j in range(2):
            short(u,.67*y+j*.07,z,.044,.034,d*1.72,3 if j==0 else 0,l)
        for j in (-1,1):
            short(x,1.51*y,z+j*d,w*1.97,.072,.065,0,l)
            short(x,1.23*y,z+j*d,w*1.55,.033,.068,3,l)
    # Mechanical collars around through-vias.
    for x,y,z,w,h,d,k,variation,a,l,tag in list(parts[1]):
        if k!=2 or w<.123 or abs(x)>5.4 or h<.114 or z<1.: continue
        for direction in (-1.,1.):
            champ=1. if h<.261 else 2.
            for j in range(int(champ)):
                cap(x,y+(h*(.645+j*.172))*direction,z,w*(1.05+.028*j),min(.035,.147*h),3 if j==0 else 0,l)
        if h>.37:
            cap(x,y,z,w*1.036,.023,8,l)
            for j in range(8):
                q=pi*j*.25
                short(x+w*cos(q),y,z+w*sin(q),.043,h*.996,.015,3,l,q)
    for i,z in enumerate([3.16,5.91,9.53,12.55,17.44,22.47,26.31,29.36,31.52,34.97,37.96,40.34,42.93,45.204,47.24,49.805]):
        if i<7:continue
        height=[1.292,1.76,1.84,2.17,2.437,3.07,3.1,2.573,2.31,2.44,2.981,3.373,3.81,4.08,4.356,4.62][i]
        gap=2.033 if i<10 else 1.724
        half=.22 if i<9 else .387
        for side in (-1,1):
            x=side*gap
            for j in range(3):
                cap(x,height-.31-.073*j,z,half*.768,.051,3 if j!=1 else 0,1)
            short(x,height-.113,z,half*1.74,.037,half*1.6,8 if i<11 else 7,2)
        for j in range(-7,8):
            x=gap*j/8
            short(x,height+.02,z-half*.766,.165,.083,.023,1,2)
            short(x,height+.016,z-half*.821,.064,.027,.023,8 if j%3 else 3,2)

def datacentre(add,parts,gen):
    # Kind 18 – rails, 19 – patch cords, 20 – fans, 21 – blades, 22 – steel,
    # 23 – status display, 24 – braided cable, 25 – coil, 26 – floor grate, 27 – socket.
    for ix in range(-11,12):
        sx=ix*5.432
        for sign in [-1,1]:
            x=sx+1.771*sign
            for iz in range(54):
                z=48.7+iz*1.412+(iz//9)*1.83
                mid=abs(ix)<=5 and z<117.
                near=(ix==0 and z<91.)
                top=(abs(ix)<=7 and 56<z<117.) or near
                if not top and (z<51. or z>128.):continue
                code=(ix+23)*58+2*iz+int(sign>0)
                def box(x0,y,dx,dy,dz,kind,z0=0,sub=0,k=2,angle=0.):
                    add(x+sign*x0,y,z+z0,dx,dy,dz,kind,0,angle,code+sub,k)
                h=0 if mid else 2
                box(.426,2.211,.892,4.285,1.38,10,k=h)
                box(.441,4.38,.976,.154,1.394,14,k=h)
                box(.023,.147,.229,.247,1.372,18,k=h)
                box(.018,4.456,.062,.045,1.343,16,0.,.18)
                box(.87,4.507,.061,.057,1.355,16,0.,.46)
                box(.451,4.484,.803,.042,.052,16,.617,.53)
                box(.345,4.47,.554,.062,1.17,15)
                if top:
                    # Twin fan cartridges with a recessed rotor and guards.
                    for m in (-1,1):
                        box(.346,4.509,.519,.045,.526,20,m*.298,sign*.16)
                        if mid:
                            box(.329,4.526,.559,.042,.026,18,m*.563)
                    box(.67,4.537,.091,.213,1.249,18)
                    box(.721,4.512,.218,.087,1.321,14)
                    box(.169,4.559,.042,.037,.41,16,-.32,.611)
                    box(.462,4.559,.073,.027,.19,13,-.283,.547)
                    # Twin supply elbows cross the edge, rise into the trunk, and return to the manifold.
                    if mid or abs(ix)<7:
                        for k in (-1,1):
                            box(.553,4.559,sign*.602,.438,.435,24 if k>0 else 19,k*.329,.143 if k>0 else .319,4)
                    for j in (-1,1):
                        box(.803,4.684,.394,.091,.068,22,j*.52)
                        if mid:
                            box(.8,4.706,.25,.085,.079,18,j*.523)
                if not mid:
                    box(-.023,2.322,.087,3.968,1.288,12)
                    box(-.092,2.229,.071,4.,.033,13,.597,.396)
                    continue
                # Number plates and dark ventilated end cheeks.
                if iz%9 in (0,8):
                    m=-1 if iz%9==0 else 1
                    box(.398,2.266,.812,4.102,.032,11,m*.688)
                    box(.393,3.571,.668,.591,.04,23,m*.712,-.3)
                    box(.39,3.169,.568,.029,.045,13,m*.723,.66)
                    box(.63,1.79,.058,1.71,.061,22,m*.689)
                    box(.213,2.208,.034,3.996,.046,18,m*.724)
                box(-.005,2.289,.114,4.066,1.258,11)
                for dz in [-.661,.661]:
                    box(-.048,2.269,.14,4.184,.071,18,dz,k=0)
                    box(-.118,2.31,.024,4.12,.026,22,dz)
                    box(-.122,4.071,.041,.389,.037,13,dz,.115)
                    box(-.128,2.286,.026,3.524,.017,13,dz,.83)
                    if near:
                        for y in (.432,1.566,2.722,3.842):
                            box(-.127,y,.043,.173,.071,10,dz)
                            box(-.149,y,.053,.018,.038,22,dz)
                box(-.061,4.143,.087,.302,1.21,23,-.006,.137,k=0)
                box(-.088,.326,.132,.043,1.061,13,.005,.48)
                box(-.09,2.205,.145,3.671,.046,14,.567)
                box(-.157,2.221,.014,3.644,.028,13,.563,.31)
                for j in range(8):
                    yy=.611+j*.447
                    box(-.083,yy,.11,.412,1.099,21,-.034,.01*j,k=0 if near else 2)
                    if not near:continue
                    # Edge lips, latches, optical ports and patch panel breaks.
                    box(-.145,yy-.177,.051,.029,1.059,18,-.034,k=0)
                    for a in (-.088,.029):
                        box(-.139,yy+a,.019,.009,.678,22,-.209)
                    for s in (-1,1):
                        box(-.138,yy+.027,.018,.292,.019,18,-.164+.319*s)
                    box(-.152,yy+.166,.026,.021,.129,22,-.394)
                    box(-.152,yy+.164,.026,.028,.081,18,-.39)
                    box(-.143,yy+.186,.038,.014,1.014,22,-.034,k=0)
                    box(-.156,yy+.007,.059,.306,.216,27,.236,.01*j)
                    box(-.158,yy,.036,.362,.079,18,-.527)
                    box(-.174,yy+.074,.03,.062,.044,13,-.481,.01*j)
                    box(-.179,yy+.046,.08,.192,.026,22,-.526,k=0)
                    for q in (-1,1):
                        box(-.208,yy+.046+q*.091,.108,.031,.04,18,-.525)
                    for a in range(2):
                        accent=(iz*7+3*j+9*a)%17
                        tpe=19 if accent in [1,5,3,11,12] else 24
                        box(-.185,yy-.078+.142*a,.096,.068,.071,22,.186)
                        box(-.196,yy-.078+.142*a,.109,.046,.058,13,.196,.518*a+.10*j)
                        box(-.16,yy-.078+.142*a,sign*(.286+.076*a),.27+.082*a,.621,tpe,.201,.05*j+.41*a,3)
                        box(-.163,yy-.132+.121*a,.101,.069,.082,10,.502)
                        box(-.185,yy-.132+.121*a,.079,.038,.048,22,.49)
                        box(-.236,yy-.078+.142*a,.038,.043,.041,18,.196)
                    if j%2==0:
                        box(-.156,yy-.202,.039,.053,.737,10,-.066)
                        box(-.179,yy-.201,.021,.018,.382,13,-.184,.25)
                box(-.105,2.19,.084,3.52,.081,14,.49)
                box(-.172,2.271,.075,3.673,.041,22,.469)
            # Separate service aisles, guides, front shadow gap and continuous return mains.
            def row(dx,y,w,h,k,s=.0,start=48.,end=134.,kind=2):
                add(sx+sign*dx,y,(start+end)*.5,w,h,end-start,k,tag=s,j=kind)
            row(1.561,.015,.026,.03,13)
            row(1.613,.034,.047,.068,14)
            row(.044,.009,.023,.018,14)
            row(1.644,.075,.036,.15,18)
            for j in range(4):
                row(2.441+.081*j,4.628,.072,.074,25 if j!=2 else 22,kind=6,start=48.006,end=133.34)
            row(2.581,4.53,.27,.081,14)
            if abs(ix)<=4:
                for j in range(49):
                    z=48.89+j*1.586
                    add(sx+sign*.798,.014,z,1.332,.027,.019,18,j=2)
                    add(sx+sign*1.175,.015,z+.688,.523,.026,1.09,26,j=2)
                    add(sx+sign*1.527,.026,z+.701,.061,.04,.34,13,tag=j*.61,j=2)
                    if ix==0 and z<70:
                        for k in range(3):
                            add(sign*(1.186+.13*k),5.038,z,.094,.1,1.606,25 if k==1 else 14,j=6)
                        add(sign*1.213,4.917,z,.549,.157,.107,18)
                        add(sign*1.447,4.884,z,.071,.092,1.60,18)
                        if j%3==0 or j==13:
                            add(sign*1.607,4.913,z,.529,.115,.083,22)
                            add(sign*1.843,4.679,z,.112,.489,.107,18)
                            add(sign*1.843,4.516,z,.184,.094,.169,22)
                        add(sign*.962,4.888,z,.046,.07,1.59,22)
                        for dz in (-.37,.37):
                            add(sign*1.443,4.832,z+dz,.045,.044,.093,13,j=2)

