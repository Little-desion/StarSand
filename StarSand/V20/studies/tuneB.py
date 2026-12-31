from pathlib import Path
def adjust(f,*pairs):
    p=Path(f);s=p.read_text()
    for key,new in pairs:
        assert key in s,key
        s=s.replace(key,new)
    p.write_text(s)
adjust('icewind.py',('big17=np.arange(len(grains))',"""exec(Path('saltation.py').read_text())
big17=np.arange(len(grains))"""),('np.vstack([a,b])','np.vstack([a,b,runout(t)])'))
with open('icewind.py','a') as f:f.write('''
for idx in np.array_split(r20.permutation(n20),9):
   vd,ii=rock(60,r20)
   b,va=pack(vd,ii,mobile20[idx]);whirl.append((b,va,len(idx),idx+len(grains)+count17))
''')
adjust('crystals.py',('np.arange(len(grains)+count17)','np.arange(len(grains)+count17+n20)'))
adjust('squall.py',('sz*= (.0132 if second else .00236)','sz*= (.0115 if second else .00213)'),('if kind==0 or kind==3: sz*=1.51','if kind==0 or kind==3: sz*=1.40'),('front=shearfield([(37.86','front=shearfield([(37.86'),('(38.67,.492,1.73,1.79,48200,.623)','(38.67,.492,1.73,1.79,48200,.623),(37.22,.44,.322,.68,18400,.49)'),('pos=np.column_stack((.763*across','''if kind==3:
            # Pulverized snow above the approach side, in front of the lip.
            along-=.24
            y-=.383+.091*np.cos(across+1.)
        pos=np.column_stack((.763*across'''),('(40.51,.24,9.01,5.15,26200,2.84)','(40.51,.24,9.01,5.15,26200,2.84),(40.82,.341,5.31,5.05,31900,2.06)'))
adjust('shot/squall.vert',('float en=first?.94:1.;','''// The leading and trailing edges are turbulent, with a short clear slot
    // between them so that a turning ice plate can be read in the backlight.
    float pulse=first?g((t-38.04-.094*q.x)/.494):g((t-39.985-.187*q.x-.121*q.y)/.528);
    vec3 s0=p*(first?2.23:.465);
    float f0=sin(.759*s0.x+3.13*s0.y+.687*s0.z+1.29*t+.84*cos(s0.y+1.4*s0.x-t));
    float f1=cos(1.73*s0.x+5.3*s0.y+.42*s0.z+t*2.29);
    float stream=smoothstep(-.87,1.01,.71*f0+.447*f1+.21*sin(5.1*s0.z-.56*t));
    float en=(first?.37:.29)+(.477+.66*stream)*pulse+.13*stream;
    en+=.38*frac*smoothstep(40.29,40.89,t);'''),('float roll=first?.78:1.0;', 'float roll=first?.746:1.04;'),('(.67+.36*spin.y)','(.44+.76*spin.y)'),('float blur=.29/H+.000716','float blur=.355/H+.00102'),('(.72+.64*spin.x)','(.67+.594*spin.x)'))
adjust('shot/squall.frag',('float d=length(x);','''x.y+=uv.x*.092*sin(shape.w+face.y*8.)*uv.x;
    float d=length(x);'''),('d+rim','d+rim+.107*uv.x*uv.x'),('1.-.97*slit*pow(abs(uv.x),2.8)','1.-.916*slit*pow(abs(uv.x),1.65)'),('vec3(.683,1.06,1.65)','vec3(.49,.88,1.44)'),('vec3(1.44,1.31,.945)','vec3(1.19,1.131,.938)'))
adjust('shot/snow.vert',('(.296+.725*smoothstep','(.296+.631*smoothstep'))

