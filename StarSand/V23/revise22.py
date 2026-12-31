from pathlib import Path
def edit(f,*changes):
 p=Path(f)
 if not Path(f+'.v0').exists():Path(f+'.v0').write_text(p.read_text())
 x=Path(f+'.v0').read_text()
 for a,b in changes:
    assert a in x,a
    x=x.replace(a,b)
 p.write_text(x)
edit("shot/cutaway.glsl",
 ("min(5.8,temp)","min(4.9,.695*temp)"),("(.62+.64*turn0)","(.47+.586*turn0)"),
 ("float rise=2.45*ease(112.31,115.47)-1.17;","float rise=2.48*ease(111.96,115.53)-1.21;"),
 ("float ring=rise-s.z;","float ring=rise-s.z+.107*a.w+.071*m.z;"),
 ("float wake=S(-.06,.194,ring);","float wake=S(-.18,.247,ring);"),
 ("(.246+.754*flame)","(.156+.65*flame)"),
 ("float arc=ga","float arc=ga"),
 ("float energy=max(.003,min(5.,ember*strand*stream));","float energy=max(.003,min(2.32,.652*ember*strand*stream));"),
 ("vec3 base=carbon(energy)*(.214+.895*warm)+vec3(.017,.0014,.0008)*warm;","vec3 base=carbon(energy)*vec3(.904,.61,.49)*(.184+.79*warm)+vec3(.023,.0014,.0008)*warm;"))
edit("shot/answer.frag",
 ("float rmax=wave*(1.24+.48*release);","float rmax=wave*(1.28+.46*release);"),
 ("float jitter=h(gl_FragCoord.xy*.71);","float jitter=.5;"),
 ("(finish-start)/32.","(finish-start)/34."),
 ("i<32","i<34"),
 ("+.14+.72*fract(jitter+.61803*float(i))","+.5"),
 ("float wake=S(-.22,.006,-wall)","float wake=S(-.22,.006,-wall)"),
 ("*stepSize*(4.73+2.1*hold)","*stepSize*(1.013+.431*hold)"),
 ("(front*2.94+mist*2.82+crest*.253+convection*.16)","(front*2.34+mist*2.41+crest*.331+convection*.18)"),
 ("(.201+1.584*limb)","(.12+1.194*limb)"),
 ("float front=crest","float front=crest"),
 ("vec3(.025,.121,.62),vec3(.221,1.114,2.09)","vec3(.009,.064,.379),vec3(.093,.823,1.881)"),
 ("return mix(behind,acc+behind*trans*mix(.25,1.,S(.65,.99,b/wave)),fire);","""acc+=filigree(ro,rd,depth,b,wave,dome,drift,hold,release);
    return mix(behind,acc+behind*trans*mix(.087,1.,S(.67,.99,b/wave)),fire);"""),
 ("float speed=.047*clock0+.158*a+.042*max(.0,t-127.);","float speed=.062*clock0+.256*a+.011*max(.0,t-127.);"),
 ("float visible=(1.-S(.976,1.01,rho));","float visible=1.-S(.949,1.002,b);"),
 ("vec3 sum=sky*(1.-.986*visible);","vec3 sum=sky*(1.-.998*visible);"),
 ("float swell=1.-.72*blast*(1.-ease(136.1,140.));","float swell=1.-.58*blast*(1.-ease(136.1,140.));"),
 ("sum+=(.093+.171*heat)*matter*swell;","""sum+=(.174+.101*heat)*matter*swell;
    float storm=ease(120.,122.5);
    vec4 cell=turb(slab*3.1+vec3(.016*t,.042*t,.0));
    float rust=ga((rho-.84+.116*cell.z)*8.7)+.43*ga((rho-.67+.11*cell.x)*16.);
    sum+=solder*(.018+.099*rust+.21*exp(-abs(b-.984)*29.))*visible*(1.-storm*.93);"""),
 ("sum=mix(sum,iron0,float(hard));","sum=mix(sum,iron0*vec3(.694,.435,.247)*mix(vec3(1.),vec3(.91,1.38,3.52),blast),float(hard));"),
 ("sum+=c*(.42*halo+.18*exp(-b/(1.89*rad))+.067*a*exp(-b*11.));","sum+=c*(.38*halo+.083*exp(-b/(1.89*rad))+.033*a*exp(-b*11.));"),
 ("    sum+=vec3(.689,1.,1.54)*flash","""    sum=trail(ro,rd,sum,sec);
    sum+=vec3(.689,1.,1.54)*flash"""))
p=Path("shot/answer.frag");s=p.read_text()
p.write_text(s[:s.index("    float scan=ease")]+'''    // The transparent upper layers remain on the very same limb.
    // A single depth plane approaches the core through them, so no edge
    // wipes from one image to the next.
    float depth=ease(117.31,121.89);
    vec3 surface=ro+rd*(mid-sqrt(max(.0,1.-b*b)));
    vec4 flux=turb(surface*.76+vec3(.0,.0,.014*t));
    float z=sqrt(max(.0,1.-b*b));
    float reveal=depth*(1.44+.35*z+.184*flux.w)-.34*(1.-z);
    float amount=S(.082,1.01,reveal);
    if(t>121.88)amount=max(amount,ease(121.88,122.51));
    if(amount<1.)c=skin(ro,rd,b,c);
    if(amount>.0){
        vec3 inner=exposed(ro,rd,sky,b,mid);
        float ghost=.84*amount+.16*sqrt(amount);
        float pass=mix(1.,.04,depth);
        float mesh=thin(surface.z*17.,.024,.038)+thin(atan(surface.x,surface.y)*8.276,.024,.04);
        float near=ga((z-pass)*8.)*(1.-S(.92,1.04,b));
        c=mix(c,inner,ghost);
        c+=arctic*mesh*(.064+.37*near)*4.*depth*(1.-depth);
    }
    frag=vec4(max(c,vec3(.0)),1.);
}
''')
p=Path("pulse.py")
s=p.read_text()
if "veins.glsl" not in s:s=s.replace("+fs('cutaway.glsl')","+fs('cutaway.glsl')+fs('veins.glsl')")
p.write_text(s)

