"""Follow the lee side, intercept the pair *before* impact and skim the slope.
The velocity of the lens is independent of the grain's contacts and rotation.
Angles are pitch, yaw and bank. The last metre is shared with the hourglass.
"""
# The incoming position and velocity come from the storm, the exit from the
# lifted view of the neck. No landing-time hold or follow-camera spring.
keys21=np.array([
[40.0, 2.2558,4.7749,-13.6879,.3207,-.0200,-.1547,1.455],
[40.48,2.454,2.957,-12.822,.280,.009,-.138,1.455],
[41.06,2.604,1.950,-11.708,.227,.082,-.108,1.455],
[41.83,2.525,1.250,-10.172,.192,.221,-.072,1.459],
[42.54,2.223,.822,-8.839,.184,.411,-.051,1.468],
[43.21,1.856,.651,-7.759,.208,.653,-.037,1.474],
[43.97,1.551,.558,-6.793,.255,.883,-.016,1.493],
[44.93,1.446,.499,-5.822,.292,1.087,.008,1.524],
[45.88,1.704,.410,-5.021,.327,1.254,.005,1.542],
[46.73,2.258,.323,-4.513,.339,1.297,-.021,1.536],
[47.43,3.078,.262,-4.215,.317,1.228,-.047,1.493],
[48.,4.077,.368,-4.017,.286,1.128,-.065,1.455]])
exit21=np.array([2.175,.387,.472,-.058,-.138,-.013,-.038])
run21=CubicSpline(keys21[:,0],keys21[:,1:],axis=0,bc_type=((1,[.41,-4.172,1.842,-.068,.047,.037,0]),(1,exit21)))
feet21=PchipInterpolator([40.,40.44,40.98,41.5,42.,42.65,43.22,44.,44.88,45.8,46.7,47.42,48.],[10.09,9.13,7.92,7.15,6.61,6.13,5.94,5.77,5.44,5.06,4.38,3.63,4.28])
def travel21(t):
    d=basis(t,run21)
    d['focus']=float(feet21(t))
    return d

