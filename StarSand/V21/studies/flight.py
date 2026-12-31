from pathlib import Path
p=Path("camera.py")
s=Path("../V20/camera.py").read_text()
s=s[:s.index('    if t<43:return 3.5')] + '''    if t<=40.:return 3.5-.266*math.tanh((43.-t)/.266)-.29*(43-t)
    # Ramp *into* the fast part within the dense wall of spray. All visible
    # descent, impact, skips and rolling run on one unbroken clock.
    h=t-40.
    if h<.32:return 2.364+.29*h+.795*(h**3/.32**2-.5*h**4/.32**3)
    return min(8.94,2.364+1.085*h-.1272)
exec(Path('slipstream.py').read_text())
''' +s[s.index('def beach(t):'):]
s=s.replace('if 37.82<t<43.:eye=surfacing(t,d,data,mat)','if 37.82<t<40.:eye=surfacing(t,d,data,mat)\n    if 40.<=t<=48.:\n        d=travel21(t); eye=np.array(d["eye"])')
s=s.replace("d['focus']=max(4.9,depth17-.078)","k=smooth(40.52,41.94,t)\n        d['focus']=max(4.9,depth17-.078)*(1.-k)+k*d['focus']")
s=s.replace('(.354 if f<1274 else .58)','(.354+.143*smooth(41.3,43.14,f/30.)+.083*smooth(46.5,49.,f/30.))')
p.write_text(s)
p=Path('squall.py');s=Path('../V20/squall.py').read_text().replace('def at_shore(t):','def at_shore(t):\n    if t>=40.:return travel21(t)');p.write_text(s)
p=Path('icewind.py');s=Path('../V20/icewind.py').read_text().replace('e=42.03-t','e=42.03-t-.36*smooth(40.,41.56,t)')
s=s.replace('a[lead,0]+=adv*.694','a[lead,0]+=adv*.694').replace('a[:,0]+=bow*.21','a[:,0]+=bow*.21\n    # A free arc toward the simulated slope. Release drag before any contact.\n    k=smooth(40.,40.68,t)*(1.-smooth(41.07,42.04,t))\n    a[[lead,1251],1]+=.46*k')
p.write_text(s)
p=Path('bench.py');s=Path('../V20/bench.py').read_text()
s=s.replace("    sharp=knots([[48.,3.6986],[48.43,4.38]","    sharp=knots([[48.,3.04],[48.43,4.26]")
s=s.replace('def inshore(t):','''# Match position, heading and velocity through the shared glass coordinates.
def toRoom(t):
    d=travel21(t)
    m=np.array(d['view']).reshape(3,3).T@oRot
    return np.r_[oRot.T@(np.array(d['eye'])-contactOrigin)/metre,math.asin(-m[2,1]),math.atan2(m[2,0],m[2,2]),math.atan2(m[0,1],m[1,1]),d['fl']]
if starttime<59.2:
    axle=toRoom(48.)
    edge=(axle-toRoom(47.9999))/.0001
    launch=CubicSpline([48.,48.62,49.22,49.98],np.array([axle,route2(48.62)+[.047,-.005,.027,.001,.108,-.021,-.016],route2(49.22)+[.007,.0,.0,.001,.021,-.009,-.001],route2(49.98)]),axis=0,bc_type=((1,edge),(1,route2(49.98,1))))
def continue_glide(t):
    return launch(t) if 48.<=t<49.98 else route2(t)
def inshore(t):''')
s=s.replace('d=travel21(t)\n    m=',"d=basis(t,run21)\n    m=")
s=s.replace('axle=toRoom(48.)','old_jitter=jitter\n    jitter=lambda t:(0.,0.)\n    axle=toRoom(48.)').replace('    launch=Cubic','    jitter=old_jitter\n    launch=Cubic')
p.write_text(s)
q=Path('checks/trace.py');v=q.read_text().replace("if 37.82<t<43 else np.array(d['eye'])","if 37.82<t<40 else np.array(d['eye'])\n if 40.<=t<=48.:\n    d=travel21(t);e=np.array(d['eye'])")
if "def basis" not in v:v=v.replace("exec(open(\"storm.py\")","exec(s[s.index('def knots('):s.index('starttime=min(')])\njitter=lambda t:(0.,0.)\nexec(open(\"storm.py\")")
q.write_text(v)

