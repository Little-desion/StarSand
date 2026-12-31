from pathlib import Path
src=Path('studies/fog.glsl').read_text()
src=src.replace("2.261+.116","2.103+.097").replace(".168+.0042*dt",".115+.009*dt")
src=src.replace("int count=100;","int count=76;").replace("i<100","i<76")
src=src.replace(".374+.346*flank+.066*p.y",".237+.421*flank+.049*p.y+.057*sin(6.9*p.y+.2)")
src=src.replace("float cap=1.","float cap=1.")
src=src.replace("float bow=range+smooth0","float bow=range+1.447*smooth0")
src=src.replace("float edge=r0-sphere;","float edge=r0-sphere+.113*u.z;")
src=src.replace("vec3 fireColor=mix(vec3(1.43,.142,.017),vec3(1.87,.832,.203)","vec3 fireColor=mix(vec3(1.67,.062,.009),vec3(1.87,.591,.136)")
src=src.replace("float mass=(.36*skirt","float mass=(.47*skirt")
src=src.replace("sum+=trans*source*ds0*2.77;","sum+=trans*source*ds0*.936;")
src=src.replace("2.24*cloud0","4.33*cloud0")
src=src.replace("sum+=lamp*center;","""sum=pow(max(vec3(0.),sum),vec3(1.451,1.537,1.41))*1.341;
    vec3 strands=windings(o,v,dt);
    sum+=strands*exp(-1.61*heat);
    sum+=lamp*center*(1.124+.288*flash);""")
src=Path('shot/filaments.glsl').read_text()+'\n'+src
Path('shot/remnant.glsl').write_text(src)

