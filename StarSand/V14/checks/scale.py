from pathlib import Path
import numpy as np
cam=Path('camera.py').read_text()
exec(cam[cam.index("from scipy.interpolate"):cam.index("def basis(")])
exec(cam[cam.index("def smooth("):cam.index("def shore(")])
fps=30
H=1080
orb=Path('orbits.py').read_text()
exec(orb[orb.index('home='):orb.index('def system')])
print("seconds,x/width,y/height,diameter/frame_height,range/radius")
for t in [20,21,22.36,22.87,23,23.42,24.,24.36,731/30,24.8,25,25.26,25.93,26.31,26.6,27,27.11,27.47,27.81]:
    eye,view,shift,fl=navigation(t)
    x,y,z=view@(home-eye)
    cx,cy=shift+fl*np.array([x,y])/z
    dia=2.*fl*radius0*np.sqrt(y*y+z*z-radius0**2)/(z*z-radius0**2)
    print(f"{t:.4f},{.5+cx*9./16.:.5f},{.5-cy:.5f},{dia:.5f},{np.linalg.norm(home-eye)/radius0:.4f}")
