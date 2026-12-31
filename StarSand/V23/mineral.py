from pathlib import Path
import sys
def modify(name):
    store=Path("studies/"+Path(name).name+".v22")
    if not store.exists():store.write_text(Path("../V22/"+name).read_text())
    return store.read_text()
p=modify("camera.py")
branch=sys.argv[1]
style={'dune':(.592,.402,.59),'graphite':(.621,.379,.749),'warm':(.664,.631,.381), 'stone':(.608,.433,.532), 'cool':(.701,.408,.625)}[branch]
p=p.replace('tau=shore(t);data=state(tau)','''tau=shore(t);data=state(tau)
    if t>4.79:
        # A smaller weathered neighbour settles deeper into the pocket.
        # The two travelling grains retain their original size and lighting.
        size,colour,mica=%r
        before=data[1270,3]
        data[1270,3]*=size
        data[1270,1]-=before*(1.-size)*1.062
        data[1270,6:8]=(mica,colour)'''%(style,))
p=p.replace("def beach(t):","""nearField=sheet(); middleField=sheet(); optical=sheet()
nearEdge=sheet();midDistance=sheet();further=sheet()
spread=Shader('disc');integrate=Shader('integrate')
def beach(t):""")
p=p.replace("    lens(B,18.+tau,src=C,hand=t,closeup=t if 11.<t<15. else .0,**d)", """    if 7.49<t<13.08 or 40.14<t<47.91:
        if t<41.83 or t>46.68:
            lens(optical,18.+tau,src=C,hand=t,closeup=t if 11.0<t<15. else .0,**d)
        for frame,layer in [(nearField,0.),(middleField,1.),(nearEdge,2.),(midDistance,3.),(further,4.)]:
            spread(frame,18.+tau,src=C,midplane=layer,hand=t,**d)
            mip(frame)
        integrate(B,18.+tau,src=C,tex=nearField,aux=middleField,soft=optical,edge=nearEdge,over=midDistance,skyback=further,hand=t,closeup=t if 11.0<t<15. else .0,**d)
    else:
        lens(B,18.+tau,src=C,hand=t,closeup=t if 11.<t<15. else .0,**d)""")
Path("shot/integrate.frag").write_text(Path("shot/dof.frag").read_text().split("void main()")[0]+Path("shot/look.glsl").read_text())
Path('camera.py').write_text(p)

Path('slipstream.py').write_text(modify("slipstream.py").split("feet21=PchipInterpolator")[0]+"""
# Use the near face of the passing pair rather than the far side of the
# ridge for focus. Interpolate the tape marks independently of the bounce.
marks=PchipInterpolator(
 [38.,39.6,40.,40.55,41.,41.56,42.,42.5,43.,43.51,44.,44.54,44.86,45.09,45.48,45.9,46.44,47.08,47.86,48.51,49.32,50.,50.56,51.02,51.75,52.53,53.4],
 [12.6,11.56,10.69,9.81,9.34,8.612,8.117,7.521,6.832,6.078,5.422,4.752,4.29,4.105,4.461,5.47,7.37,10.79,14.55,17.19,18.56,16.86,13.72,11.68,10.83,23.55,48.53])
feet21=marks
"""+'def travel21('+modify("slipstream.py").split('def travel21(')[1])
source=modify("rush.py")
source=source.replace('    data=wind(t,data)',"""    data=wind(t,data)
    # The graphite neighbour exists in both passes through the strand.
    size,colour,mica=%r
    data[1270,1]-=data[1270,3]*(1.-size)*1.062
    data[1270,3]*=size
    data[1270,6:8]=(mica,colour)"""%(style,))
source=source.replace('    through(B,t+18,src=C,flight=t,iris=iris,**d)',"""    if t>5.99:
        through(optical,t+18,src=C,flight=t,iris=iris,**d)
        for frame,layer in [(nearField,0.),(middleField,1.),(nearEdge,2.),(midDistance,3.),(further,4.)]:
            spread(frame,t+18.,src=C,midplane=layer,hand=t,**d)
            mip(frame)
        integrate(B,t+18.,src=C,tex=nearField,aux=middleField,soft=optical,edge=nearEdge,over=midDistance,skyback=further,hand=t,closeup=.0,**d)
    else:
        through(B,t+18,src=C,flight=t,iris=iris,**d)""")
Path('rush.py').write_text(source)
# More temporal taps where the quartz fills the frame.
p=p.replace("            if 1470<=f<1590:","            if 208<=f<418:count=6\n            if 1470<=f<1590:")
Path("camera.py").write_text(p)

