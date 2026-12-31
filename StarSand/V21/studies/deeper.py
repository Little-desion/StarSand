from pathlib import Path
p=Path('shot/inside.frag')
s=p.read_text();Path('studies/sunA.glsl').write_text(s)
s=s.replace('ga((t-127.078)*4.47)','ga((t-127.078)*7.65)').replace('.173+.227*hot','.018+.037*hot')
s=s.replace('float w0=max(.00098,.009*stall*shock+.00136+.009*fly);','float w0=.00153+.00031*stall+.0021*fly;')
s=s.replace('int i=0;i<84','int i=0;i<96').replace('/84.','/96.')
s=s.replace('float brightness','float brightness0')
s=s.replace('vec3 line=arctic*.789+vec3(.179,1.09,1.67)','vec3 line=arctic*.789+vec3(.179,1.09,1.67)')
s=s.replace('vec3 line=arctic*.789+vec3(.179,.897,1.62)*sq(high);','''float k0=.19+.81*pow(sat(.412+.82*n1.w+.596*v.z+.291*n2.w),2.72);
        float k1=exp(-abs(.26*v.x+.47*n1.w+.34*n0.w+n2.w*.143)*12.);
        vec3 line=mix(vec3(.012,.181,1.51),vec3(.271,.933,1.96),high*.71);
        float pores=gas(z*14.16+.273*n1.xyz+vec3(.0,.0,.116)*wind).a;
        float areaL=pow(sat(.54+.688*(u.z+v.z*.57)+.27*n2.x),3.);
        float texture0=.12+2.56*areaL+3.82*k1;
        float flecks=.023+.29*k0+.62*sq(pores);
        float vein=ga((pores-.38)*9.3);''')
s=s.replace('vec3 blue=(line*crest*(1.047+sq(high))+edgeIce*froth*.362+.17*arctic*area)*intensity;','''vec3 blue=(line*crest*(.42+.43*sq(high))+edgeIce*froth*.145+.016*arctic*area)*intensity*flecks*texture0;
        blue+=.613*vec3(.843,1.471,1.94)*vein*k1*sq(high)*crest;
        blue+=.015*arctic*area;''')
s=s.replace('blue+=vec3(.747,1.268,1.517)*split*high*1.13;','blue+=vec3(.21,.697,1.51)*split*high*.096;')
s=s.replace('light+=mix(blue,blue*vec3(3.11,.67,.171),golden);','light+=(1.-.692*dawn)*mix(blue,blue*vec3(3.67,.37,.027),golden)*.724;')
s=s.replace('1.161;','1.84;')
s=s.replace('body+=blast*(crest*.86+area*.218+split*.318);','body+=blast*(crest*(.63+2.236*hotzone0)+area*.43+split*.585);'.replace('hotzone0','areaL'))
s=s.replace('vec3 buoy=p/max(.061,shock);','vec3 buoy=p/max(.061,shock);')
a=s.index('        float hotzone=')
b=s.index('    }\n    // Radiance',a)
s=s[:a]+'''        float hotzone=S(-.069,.016,inside);
        float pressure=ga(inside*32.);
        vec4 film=turb(buoy*5.921+.187*q.xyz+.124*f.xyz);
        float ornate=gas(buoy*17.98+.281*f.xyz+.167*film.xyz).w;
        float corkscrew=.31*n1.w+.201*v.a+.43*q.x+.19*film.z;
        float waves=ga((f.w+.29*q.y+.48*v.w+.145*film.x)*9.91);
        float hot=clamp(.191+.43*q.z+.29*f.w+.421*v.a+.268*film.z+.117*ornate,.0,1.61);
        float trace=1.24/(1.+r*r*736.);
        float overturn=region*ease(128.44,132.18);
        float arc=(1.-.79*hotzone)*(1.-.91*dawn);
        float rift=pow(sat(.63*ornate+.43*film.w+.19+.421*corkscrew),2.16);
        float crust=(.127+.53*rift+waves*.561+hot*hot*.86);
        vec3 lave=carbon(min(4.31,crust*(.496+.711*dawn)))*(.736+.462*lob);
        float ember=pow(max(.0,.12+corkscrew),4.);
        float shroud=.23+.664*(1.-rift);
        float ash=S(.076,.254,inside);
        light+=region*arctic*(.017+.039*hot)*(.43+sq(density))*(.066+arc)+hot0*region*.159*trace;
        body+=region*(.163+.27*density+12.61*hotzone*shroud+pressure*.52);
        vec3 plumeLight=2.45*lave+.32*solder*sq(ornate)+vec3(.018,.002,.0);
        light+=overturn*plumeLight*hotzone*(1.-.91*ash)*(1.33+3.167*dawn);
        light+=overturn*(solder+milk*rift)*pressure*(.127+4.39*hot*hot+4.18*waves+.826*lob)*(.511+1.11*rise);
        light+=overturn*vec3(2.31,.14,.038)*ember*hotzone;
''' +s[b:]
s=s.replace('vec3 outcol=sum+fore*endColor;','''vec3 outcol=sum+fore*endColor;
 outcol*=mix(vec3(.75,.545,.458),vec3(.493,.459,.541),cold);
 outcol*=mix(vec3(1.),vec3(1.214,.947,.726),dawn);
 outcol=outcol*pow(clamp(outcol,vec3(.0001),vec3(1.45)),vec3(.504+.14*stall));
 outcol+=vec3(.002,.002,.006);''')
s=s.replace('(.126+.074*quench)','(.063+.047*quench)')
s=s.replace('.053+2.71*exp(-11.1*b)','.062+2.87*exp(-12.8*b)')
s=s.replace('+.48*a;','+.68*a;').replace('+.373*mix','+.373*mix')
s=s.replace('    if(region>.001){','    if(region>.001){')
p.write_text(s)
p=Path('shot/ember.vert')
s=p.read_text().replace('.171*S(137.57,141.04,u)+.357*sq(max(.0,u-140.94))','.075*S(137.57,141.04,u)+.048*sq(max(.0,u-140.21))').replace('(.215+.393*vary.z)','(.164+.294*vary.z)').replace('rad=.000086+.000383*sq(vary.y);','rad=.000143+.000527*sq(vary.y);').replace('(.072+.142*vary.x)','(.093+.182*vary.x)').replace('gain*=.083+.556*pow(vary.w,5.);','gain*=.167+1.27*pow(vary.w,4.8);').replace('rad=.000092+.00048*sq(vary.w);','rad=.000115+.000593*sq(vary.w);')
p.write_text(s)
p=Path('voyage.py')
s=p.read_text().replace('a=q[6]','a=q[6]-1.124*ease(127.43,132.08,t)*(1.-ease(133.16,137.31,t))')
p.write_text(s)

