from pathlib import Path
p=Path('shot/inside.frag')
s=p.read_text();Path('studies/sunB.glsl').write_text(s)
s=s.replace('vec3(.983,.154,-.074)','vec3(-.993,.048,-.043)').replace('vec3(.801,-.296,-.594)','vec3(-.923,-.267,-.314)').replace('vec3(.888,.236,.458)','vec3(-.811,.226,.519)')
s=s.replace('.393+.23*u.x','.273+.167*u.x')
s=s.replace('float flare','float flare')
s=s.replace('float w0=.00153+.00031*stall+.0021*fly;','float w0=.00241+.00009*stall+.0016*fly;')
s=s.replace('(.22+.78*stall)*flutes','(.46+.53*stall)*flutes')
s=s.replace('float env=exp','float env=exp').replace('light+=(1.-.692*dawn)*mix(blue,blue*vec3(3.67,.37,.027),golden)*.724;','light+=(1.-.213*dawn)*mix(blue,blue*vec3(3.71,.45,.08),golden)*1.821;')
s=s.replace('light+=outside*(fuel*(.267+entrain)*1.23','light+=outside*(fuel*(.267+entrain)*1.48')
s=s.replace('body+=region*(.163+.27*density+12.61*hotzone*shroud+pressure*.52);','body+=region*(.098+.067*density+2.54*hotzone*shroud+pressure*.28);')
s=s.replace('hotzone*(1.-.91*ash)*(1.33+3.167*dawn)','hotzone*(1.-.97*ash)*(.63+1.56*dawn)').replace('float reach=(.397+.34*dawn+.53*lob+perturb);','float reach=(.314+.066*dawn+.127*lob+perturb);')
s=s.replace('light+=overturn*vec3(2.31,.14,.038)*ember*hotzone;','light+=overturn*vec3(2.31,.14,.038)*ember*hotzone*.18;')
s=s.replace('float stepSize=ds*inv*depth;', 'float stepSize=ds*inv*depth;')
s=s.replace('outcol*=mix(vec3(.75,.545,.458),vec3(.493,.459,.541),cold);','outcol*=mix(vec3(.75,.545,.458),vec3(.596,.607,.764),cold);')
s=s.replace('outcol+=vec3(.002,.002,.006);','''outcol+=vec3(.002,.002,.006);
 // Resolve the radiatively thin folded sheets at their first intersection.
 if(blast>0.){
    vec3 web=vec3(0.);
    float facing=0.;
    float depth0=0.;
    float v0=max(.0,mid-sqrt(max(.0,sq(1.181*shock*(1.+.213*dawn))-b*b)));
    float v1=max(.0,mid+sqrt(max(.0,sq(1.198*shock*(1.+.213*dawn))-b*b)));
    float mag=0.;
    if(v1>v0){
        float len=(v1-v0)/38.;
        float prev=100.;
        for(int j=0;j<38;j++){
            float x=v0+(float(j)+.42)*len;
            vec3 p=ro+x*rd;
            float r=length(p);
            vec3 m=p/max(.0001,r);
            vec4 f=turb(m*.539+vec3(.0,.0,.076)*wind);
            vec4 v=turb(m*1.937+.113*f.xyz+vec3(.034,.067,.021)*wind);
            float grow=ga(length(m-plume)*3.26)*S(135.08,139.68,t)+.79*ga(length(m-plumeB)*3.41)*S(135.6,138.3,t)+.61*ga(length(m-plumeC)*3.61)*S(134.64,137.71,t);
            float u=(r/shock-1.)-(.077*f.z+.084*f.a+.058*v.w+.023*v.x)*(.46+.53*stall)-grow*(.273+.167*f.x)*(.45+.55*dawn);
            if(abs(u)<.048 || (j>0 && prev*u<.0)){
              float q=.0;
              if(j>0 && prev*u<.0)q=u/(u-prev);
              vec3 point=normalize(p-q*len*rd);
              vec4 v0=turb(point*.784+.09*f.xyz+vec3(.039,.056,.077)*wind);
              vec4 w=turb(point*3.287+.215*v0.xyz+vec3(.04,.057,.143)*wind);
              vec4 strand=turb(point*10.41+.118*w.xyz+.31*v0.xyz+.031*wind);
              float thin0=gas(point*27.+.311*w.xyz+.176*strand.xyz).a;
              float flux=.67*v0.a+.49*w.w+.23*strand.z+.136*thin0+.29*f.a;
              float line=ga(flux*9.16);
              float dust0=exp(1.27*w.z+.726*v0.w+1.04*strand.x+.21*thin0);
              float limb=pow(1.-abs(dot(m,rd)),2.);
              float profile=exp(-abs(u)*61.)+.69*float(j>0&&prev*u<.0);
              float depth=S(.0,.024,x)*(1.-S(.414,1.08,x));
              float gain=profile*depth*min(3.4,dust0)*(.168+1.047*line+.097*thin0)*(.38+1.98*limb);
              vec3 kelvin=mix(vec3(.024,.213,.946),vec3(.267,1.08,1.597),line);
              kelvin*=.16+1.43*sat(.44+.63*v0.z+.228*f.y+.531*w.x);
              vec3 brass=vec3(1.98,.383,.043)*(1.+line+.13*thin0);
              web+=gain*mix(kelvin,brass,S(.27,1.19,.31*w.x+.33*line+grow*.71+rise*.292));
              mag+=gain;
            }
            prev=u;
        }
    }
    outcol+=blast*web*(1.-.44*dawn)*(.682+.76*stall)/(.81+.241*mag);
 }
 ''')
s=s.replace('    // Radiance and extinction, in linear light.','''    // Convection fingers. Each has a rising cap, a rolled lip and a narrower
    // trailing stream. Sample the inside wall from just off the lifting column.
    if(t>131.25 && n.x<-.032){
        float heatTime=ease(131.31,135.12);
        float spread=S(137.41,142.,t);
        vec3 point=p/shock;
        float height=-point.x;
        float a=dot(point,plume);
        vec2 pt=point.yz;
        float drift0=.086*sin(height*5.517+wind*.94);
        vec2 loc=pt-vec2(-.105+.033*sin(wind*.92+height*3.71),-.122+.073*cos(height*5.18+.361*wind));
        float phase=height-.162*wind;
        vec3 q=vec3(phase,loc);
        vec4 bb=turb(q*.84+.107*n0.xyz);
        vec4 ff=turb(q*2.07+.122*bb.xyz+.037*v.xyz);
        float g=ga((height-.59)*8.);
        float z1=height-(.45+.593*S(134.4,141.66,t));
        float a1=length(loc+vec2(.012,.021)*bb.xy);
        float rr=.153+.069*dawn;
        float eddy=length(vec2(a1-rr,z1+.087));
        float cap=length(vec2(a1*.68,z1))-.198;
        float waist=a1-(.105+.054*bb.w)+.013*ga(z1*7.);
        float stem=max(waist,z1);
        float g0=min(cap,min(eddy-.109,stem));
        float h1=height-(.316+.718*S(133.83,139.77,t));
        float r2=length(pt-vec2(.26+.08*sin(height*4.+t*.98),.035+drift0));
        float f2=length(vec2(.61*r2,h1))-.133;
        float f3=max(r2-.13,h1);
        float h2=height-(.376+.719*S(136.32,141.263,t));
        float r3=length(pt-vec2(-.213+.086*sin(height*6.+t*.53),.163+drift0));
        float g1=min(min(f2,f3),min(length(vec2(r3*.62,h2))-.172,max(r3-.089,h2)));
        float distance0=min(g0,g1)+.059*bb.w+.026*ff.z+.018*n2.x;
        if(distance0<.104){
            vec4 vein=turb(q*7.123+.29*bb.xyz+.16*ff.xyz);
            float u0=gas(q*21.7+.143*vein.xyz+.32*ff.xyz).a;
            float fine=ga((vein.z+.57*bb.w+.41*ff.z)*8.);
            float furnace=.629+.427*vein.w+.413*ff.w+.91*bb.y+.39*fine+.25*u0;
            float z0=distance0+.014*vein.x+.009*(u0-.5);
            float blade=ga(z0*92.);
            float roll=ga((z0-.019-.018*vein.z)*32.);
            float fill=1.-S(-.043,-.01,z0);
            float shine=exp(-126.*abs(z0+.008))+.371*fine*roll;
            float form=heatTime*S(.17,.53,height)*S(.006,.067,x);
            vec3 charge=carbon(min(5.91,exp(1.61*furnace-1.16)))*(.12+.71*fine+.72*u0);
            light+=form*(charge*(5.8*blade+2.72*roll+1.81*fill)+solder*(1.61+3.84*sq(furnace))*shine);
            body+=form*(3.81*roll+12.1*blade+22.1*fill);
        }
    }
    // Radiance and extinction, in linear light.''')
p.write_text(s)

