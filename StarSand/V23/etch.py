from pathlib import Path
def base(f):
 s=Path('studies/'+f.replace('/','_')+'.before')
 if not s.exists():s.write_text(Path(f).read_text())
 return s.read_text()
s=base('home.py').replace("    if k>0.:\n        a=unitv(-e)","""    if k>0.:
        # Climb away from the near row of contacts as it comes into view.
        theta=.349*ease(164.,170.27,t)*(1.-.87*ease(170.4,179.8,t))
        sideward=.168*ease(164.4,171.12,t)*(1.-.948*ease(171.5,179.8,t))
        x,y,z=e
        x,z=x*cos(theta)-z*sin(theta),x*sin(theta)+z*cos(theta)
        x,y=x*cos(sideward)+y*sin(sideward),-x*sin(sideward)+y*cos(sideward)
        e=np.array([x,y,z])
        a=unitv(-e)""")
Path('home.py').write_text(s)
p=Path('shot/relay.frag')
s=base('shot/relay.frag')
s=s[:s.index('vec3 die(')]+Path('shot/engraved.glsl').read_text().replace('S(.076,.01,strip*.107)','(1.-S(.01,.076,strip*.107))')+s[s.index('void main()'):]
s=s.replace('die(uv,p,aa,I,gloss)','diagram(p,uv,aa,textureLod(src,uv,.0).rgb,gloss)')
s=s.replace("(.241*att","(.241*att")
s=s.replace("float ao=shadows(point);","float ao=shadows(point);")
s=s.replace("c+=ice*etch*(.021+.121*grain)*spec;","""c+=ice*etch*(.023+.211*grain)*spec;
    float backing=S(1.15,2.67,near);
    float diagonal=ga((dot(p,vec2(.78,.42))+5.-3.41*(t-170.231))*.167);
    c*=.665+.413*diagonal+.206*ga(r/11.87);
    c+=ice*.047*spec*diagonal*front;
    if(k==12)c+=gold*(.033+.24*etch+.077*diagonal)*(.37+.67*seed);""")
s=s.replace("signal=lanes*(spark0+(pulse0*.966+pulse1*2.3+pulse2*.47)*speed)*(.31+.898*seed);","signal=lanes*(spark0+(pulse0*1.41+pulse1*3.76+pulse2*.761)*speed)*(.31+.898*seed);")
s=s.replace("if(k==9)signal+=.86*tick+.047;","if(k==9)signal+=1.02*tick+.047;")
p.write_text(s)
p=Path('shot/lastlight.frag')
s=base('shot/lastlight.frag').replace('ease(163.56,164.97)','ease(163.56,164.065)')
s=s.replace('float coc=min(3.,abs(z-1.)*2.31);','float coc=min(2.64,abs(z-1.)*4.78);')
p.write_text(s)

