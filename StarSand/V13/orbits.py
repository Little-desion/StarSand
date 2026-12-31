from shot.debris import Belt
belt=Belt(ctx)
disc=Shader('veil')
globe=Shader('magma')
# Inclination and roll follow the tracked mica stratum. The camera
# drifts down to the near side of the disk before catching the planet.
orbit=knots([
[14.6,.352,.121,.067,.671,6.851,1.34],
[15.37,.245,.048,.075,.793,6.68,1.319],
[16.52,.148,-.024,.095,.732,6.03,1.287],
[17.88,.048,-.05,.154,.496,5.29,1.27],
[19.46,-.079,-.004,.268,.166,4.88,1.201],
[20.86,-.191,.091,.542,-.152,4.39,1.118],
[22.37,-.178,.129,.691,-.224,4.127,1.067],
[23.73,-.102,.123,.492,-.021,3.95,1.022],
[25.17,-.188,.112,.277,.236,3.787,.97],
[26.8,-.413,.182,.197,.353,3.593,.93],
[28.22,-.657,.301,.208,.24,3.17,.906],
[30.64,-1.327,.357,.21,.09,2.57,.91],
[31.91,-1.7,.429,.176,.01,2.37,.903]])
approach=knots([
[22.5,1.084,-.44,.029,1.269],
[23.47,.837,-.274,.056,1.155],
[24.36,.561,-.115,.133,1.031],
[25.55,.296,-.014,.237,.839],
[26.54,.123,.018,.363,.619],
[27.48,.013,-.077,.526,.443],
[28.37,-.078,-.379,.813,.296],
[29.21,-.134,-.996,1.352,.154],
[30.08,-.234,-2.179,2.404,.081],
[30.93,-.254,-3.834,4.052,.028],
[31.88,-.212,-5.616,5.79,-.054]],True)
def system(t):
    p=orbit(t)
    core=tuple(p[:2]+jitter(t))
    obs=tuple(p[2:])
    Q.clear(depth=1.)
    disc(Q,t,core=core,observer=obs)
    near=0.0 if t<=22.52 else float(1.25*(math.sqrt(1.+(.97/approach(t)[2])**2)-1.))*.48
    belt.render(Q,t,core,obs,dust,1 if t>22.52 else 0,near)
    if t>22.52:
        a=approach(t)
        D.clear(depth=1.)
        globe(D,t,src=Q,core=core,body=tuple(a[:3]),spin=a[3])
        belt.render(D,t,core,obs,dust,2,near)
        return D
    return Q

