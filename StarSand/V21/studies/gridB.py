from pathlib import Path
p=Path("shot/rebuild.frag")
s=p.read_text();Path('studies/rebuildA.frag').write_text(s)
s=s.replace("float pulse=ga(reach*.25);","float pulse=ga(reach*.252)*(.311+.666*sq(cos(.37*round(cell.x)+.109*xy.y)));")
s=s.replace("float reach=spread-19.4*(t-109.95);","float reach=xy.y-67.-21.4*(t-109.95)+.71*abs(xy.x)+.84*sin(xy.x);")
s=s.replace("pulse*(.614+5.*edge0+1.27*spine)+.25*ga(reach*.063)","pulse*(.115+6.41*edge0+1.97*spine)+.043*ga(reach*.063)")
s=s.replace("(.294+1.62*emit+1.141*pulse)","(.209+.62*emit+.941*pulse)")
s=s.replace('line*=reveal','line*=.67*reveal').replace('front*(.21+lines)','front*(.031+lines)').replace("float u=S(111.43","float u=.67*S(111.43")
s=s.replace('float openSlot=(.19+.51*(1.-join))*(1.-ease(121.67,123.89));','float openSlot=(.083+.066*(1.-join)+.153*ga((t-117.38)*.881))*(1.-ease(121.67,124.9));')
s=s.replace('1.+.137*(1.-join)','1.+.427*(1.-join)').replace('float born=S(113.5,115.16,t-2.*j);','float born=S(113.71,115.41,t-.96*j-.096*sin(19.*j));')
s=s.replace('vec3 s=vec3(l.x,k,l.y);','vec3 s=vec3(l.x,k,l.y);\n    float ribbon=.44+.56*pow(.5+.5*cos(k*54.45+.172*t),4.);')
s=s.replace('float z=r+.032','float z=r+.032').replace('float flame=exp(1.37*n.w+.61*n.y+1.26*b-1.36)*(.28+.78*band+.44*iso);','''float g=gas(s*12.16+.27*n.xyz).a;
    float flame=exp(1.81*n.w+.75*n.y+1.044*b+.91*g-1.91)*(.22+.78*band+.24*iso);
    flame*=.39+.95*(1.-r)*(.93+.862*sin(r*23.15));''')
s=s.replace('(.11+.673*contour)','(.039+.34*contour)').replace('vec3(.14,.031,.009)','vec3(.049,.011,.002)')
s=s.replace('float strength=show*born;','float strength=show*born*ribbon;').replace('mix(.072,.867,pyro)','mix(.039,.651,pyro)').replace('sum+=tr*(alpha*color+strength*shell*(edge*.714+flare)*aura);','sum+=tr*(alpha*color+strength*shell*(edge*.59+.72*flare)*aura);')
s=s.replace('return sum+sky*tr;','''// The diagnostic planes condense onto one stellar surface. The scalloped
 // outer envelope is sampled at its actual visible depth, all around the eye.
 float b=length(cross(ro,rd));
 float mid=-dot(ro,rd);
 float riseSkin=S(116.18,120.514,t);
 vec3 veil=sky;
 if(b<1.48 && riseSkin>0.){
    float w=sqrt(max(.0,1.-b*b));
    vec3 pt=(ro+rd*(mid-w));
    float cyc=.1*(t-118.);
    vec3 q=pt;
    q.xz=R(.179*t+.353*q.y)*q.xz;
    vec4 n=turb(q*.76+vec3(0.,.036*t,.0));
    vec4 m=turb(q*2.06+.11*n.xyz);
    vec4 v=turb(q*5.71+.081*m.xyz+.149*n.xyz);
    float yarn=gas(q*19.87+.103*m.xyz+.243*n.xyz+.046*v.xyz).a;
    float fine=gas(q*61.64+.271*m.xyz+.163*v.xyz).w;
    float dr=.017*n.w+.009*m.z+.007*v.z+.006*yarn;
    float keep=S(.98,1.01,1.+dr-(b-1.));
    float slot=S(openSlot*.72,openSlot*1.21,abs(pt.y+.006*n.w));
    float opacity=slot*(1.-S(.982+dr,1.026+dr,b));
    float burn=exp(.79*n.w+1.09*m.a+.958*v.z+1.33*yarn+.621*fine-1.826);
    float stripe=.046+.74*S(.53,.98,abs(sin(n.z*7.+3.41*m.w+2.11*v.x+.513*cyc)));
    float pores=.348+.863*fine+2.7*ga(8.*(yarn-.497+.114*m.y));
    float ar=1.-sat(w);
    float trace=thin(pt.y*46.,.024,.044+2.*b/res.y);
    float size0=(.549+.436*stripe)*(.211+.78*pores);
    vec3 temp=carbon(min(6.,.837*size0*burn))*(.711+.519*ar);
    temp+=solder*(.121+.625*trace)*(.59+.45*n.x)+edgeIce*trace*(1.-pyro*.68);
    temp+=arctic*(.017+.026*sat(-n.w)*sq(ar));
    float canopy=exp(-abs(1.-b+dr)*12.);
    vec3 corona=solder*(.123+.123*yarn)*burn*canopy;
    vec3 tongue=arctic*(1.-pyro)*.274*canopy;
    temp+=corona*.131;
    float mask=riseSkin*opacity*S(.0,.301,mid-w);
    sum=mix(sum,temp,mask*.919);
    tr*=1.-mask;
    sum+=(corona+tongue)*riseSkin*(.24+.84*slot);
 }
 // The iron centre and field remain visible through the equatorial window.
 float lamp=ease(114.,116.54);
 float light=lamp*ga(b*2.46);
 float star=S(0.,.12,.24-b);
 vec3 core=solder*light*1.29+milk*(star*light*3.67);
 core+=solder*(.142+.57*light)*exp(-abs(ro.y+mid*rd.y)*11.)*exp(-b*.951)*lamp;
 return sum+(veil+core)*tr;''')
p.write_text(s)

