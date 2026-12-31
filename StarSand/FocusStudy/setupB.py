from pathlib import Path
v7=Path('../V7')
v=(v7/'shot/bed.vert').read_text()
v=v.replace('in vec4 hub,seed;','in vec4 hub,seed,orientation;\nvec3 rotateQ(vec3 a){vec4 q=normalize(orientation);return a+2.*cross(q.xyz,cross(q.xyz,a)+q.w*a);}')
v=v[:v.index('    if(flying)')]+'''    x=rotateQ(x);normal=rotateQ(normal);
'''+v[v.index('    world=p+x'):]
v=v.replace('vec3(.0321,.0478,.008)','vec3(.057,.083,.013)').replace('.56+.49*seed.x','.765+.27*seed.x')
Path('shot/bed.vert').write_text(v)
f=(v7/'shot/bed.frag').read_text()
f=f.replace('uniform bool solar,shell;', 'uniform bool solar,shell; uniform bool identify; uniform float trace;')
f=f.replace('if(solar){','if(identify){frag=vec4(trace,trace,trace,1.);return;}\n if(solar){')
f=f.replace('float drop=S(16.13,16.48,t);','float drop=0.;')
f=f.replace('float oc=clamp(.605+.46*local.y+.213*n0.y,.126,1.);','float oc=clamp(.662+.34*n0.y+.09*local.y,.21,1.);')
f=f.replace('-.000072,.00014','-.000092,.00018')
f=f.replace('frag=vec4(c,depth);','c=mix(c,vec3(.59,.376,.197),.42*smoothstep(1.2,5.,depth/focus));frag=vec4(c,depth);')
f=f.replace("vec3(.166,.196,.253)","vec3(.093,.131,.196)").replace("vec3(1.6,.927,.426)","vec3(1.88,.972,.385)").replace("c*=.68+.51*mat.y;","c*=.64+.52*mat.y;").replace("c=mix(c,vec3(.59","c*=.68+.32*smoothstep(-.84,.6,n0.y)+.11*vis;c=mix(c,vec3(.59")
Path('shot/bed.frag').write_text(f)
s=(v7/'cine.py').read_text()
s=s[:s.index('sky=np.zeros')]+'stars=field\n'+s[s.index('class Shader:'):]
s=s[:s.index('def photo')]+Path('plate.py').read_text()+'\n'+s[s.index('if arg.snap:\n    for tm in'):]
s=s.replace('default=540','default=255').replace("'-crf','12'","'-crf','15'")
Path('cine.py').write_text(s)

