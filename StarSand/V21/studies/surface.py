from pathlib import Path
p=Path('shot/inside.frag')
s=p.read_text();Path('studies/sunD.glsl').write_text(s)
s=s.replace('vec3 burn(vec3 ro,vec3 rd){','''float distanceShock(vec3 p,float shock,float wind,float stall,float dawn){
 float r=length(p);
 vec3 m=p/max(.0001,r);
 vec4 f=turb(m*.539+vec3(.0,.0,.076)*wind);
 vec4 v=turb(m*1.937+.113*f.xyz+vec3(.034,.067,.021)*wind);
 float a=dot(m,normalize(vec3(-.993,.048,-.043)));
 float b=dot(m,normalize(vec3(-.923,-.267,-.314)));
 float c=dot(m,normalize(vec3(-.811,.226,.519)));
 float grow=exp((a-1.)*21.26)*S(135.08,139.68,t)+.79*exp((b-1.)*23.25)*S(135.6,138.3,t)+.61*exp((c-1.)*26.08)*S(134.64,137.71,t);
 return (r/shock-1.)-(.077*f.z+.084*f.a+.058*v.w+.023*v.x)*(.46+.53*stall)-grow*(.273+.167*f.x)*(.45+.55*dawn);
}
vec3 burn(vec3 ro,vec3 rd){''')
s=s.replace('float prev=100.;','float prev=100.;float previousRay=v0;')
s=s.replace('if(abs(u)<.048 || (j>0 && prev*u<.0)){','if(j>0 && prev*u<.0){')
a=s.index('              float q=.0;')
b=s.index('              vec4 v0=turb',a)
s=s[:a]+'''              float lo=previousRay,hi=x,dl=prev,dh=u;
              // Refine intersections in the moving fluid, not in camera steps.
              for(int s=0;s<4;s++){
                 float v=mix(lo,hi,clamp(dl/(dl-dh),.19,.81));
                 float val=distanceShock(ro+rd*v,shock,wind,stall,dawn);
                 if(val*dl>0.){lo=v;dl=val;}else{hi=v;dh=val;}
              }
              vec3 point=normalize(ro+rd*mix(lo,hi,clamp(dl/(dl-dh),0.,1.)));
              f=turb(point*.539+vec3(.0,.0,.076)*wind);
''' +s[b:]
s=s.replace('float profile=exp(-abs(u)*62.)+.22*float(j>0&&prev*u<.0);','float profile=.981;')
s=s.replace('float limb=pow(1.-abs(dot(m,rd)),2.);','float limb=sq(1.-abs(dot(point,rd)));')
s=s.replace('.097+1.47*line+.097*thin0','.082+1.72*line+.107*thin0').replace('.221+1.21*limb','.176+1.11*limb')
s=s.replace('            prev=u;','            prev=u;previousRay=x;')
s=s.replace('pow(clamp(outcol,vec3(.0001),vec3(1.45)),vec3(.504+.14*stall))','pow(clamp(outcol,vec3(.0001),vec3(1.45)),vec3(.503+.131*stall))')
s=s.replace('(.415+.33*stall)/(.915+.433*mag)','(.641+.476*stall)/(.876+.243*mag)')
s=s.replace('float z0=distance0+.012*vein.x','float z0=distance0+.016*vein.x')
s=s.replace('float form=heatTime*S(.17,.53,height)*S(.012,.080,x);','float form=heatTime*S(.17,.53,height)*S(.012,.080,x);')
s=s.replace('float rift=','float rift=')
s=s.replace('float fine=ga((vein.z+.57*bb.w+.41*ff.z)*8.);','float fine=ga((vein.z+.57*bb.w+.41*ff.z)*7.73);')
s=s.replace('float d=length(ro);','float d=length(ro);')
# Soften noise while preserving the angular shells and filament edges.
p.write_text(s)
p=Path('pulse.py');s=p.read_text()
s=s.replace("    mip(surf)","    mip(surf)")
s=s.replace("        n=arg.aa", "        n=arg.aa")
p.write_text(s)

