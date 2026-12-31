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

