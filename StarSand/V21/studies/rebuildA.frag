// Structural lights and the first field samples lie on the same rack pitch.
vec3 deck(vec3 ro,vec3 rd,vec3 sky){
 float l=(-1.089-ro.y)/min(rd.y,-.00001);
 vec3 p=ro+l*rd;
 vec2 xy=p.xz*17.5+vec2(0.,102.);
 float spread=length((xy-vec2(0.,86.24))*vec2(1.,.807));
 float reach=spread-19.4*(t-109.95);
 float fd=l*17.5/(max(.1,-rd.y)*res.y*fl);
 vec2 cell=vec2(xy.x/5.432,(xy.y-48.89)/1.586);
 float emit=.18+.82*ga((fract(.069*xy.y-.58*t+.203*round(cell.x))-.5)*12.);
 float pulse=ga(reach*.25);
 float memory=.43+.46*sin(.58*xy.x+.351*xy.y-3.*t);
 float fade=exp(-.0107*spread)*S(-.087,.19,-rd.y);
 float roll=atan(p.x,p.z);
 float tick=.69+.31*cos(roll*11.+1.36*t);
 float reveal=ease(109.998,110.96);
 float fold=S(110.16,112.37,t-spread*.0161);
 vec3 below=t<113.86?textureLod(src,uv,0.).rgb:vec3(0.);
 vec3 line=vec3(0.);
 float edge0=thin(cell.x+.456,.0124,fd/5.432)+thin(cell.x-.456,.0124,fd/5.432);
 float cross0=thin(cell.y,.042,fd/1.586);
 float spine=thin(cell.x,.0054,fd/5.432);
 float pair=thin(cell.x+.18,.006,fd/5.432)+thin(cell.x-.18,.006,fd/5.432);
 float flash=line.x+ga((fract(.0215*xy.y-.209*t+.067*round(cell.x))-.5)*15.);
 line+=arctic*(.126+.31*memory)*(edge0+.186*cross0+.26*spine);
 line+=solder*(spine+pair*.581)*(.294+1.62*emit+1.141*pulse);
 line+=(milk+.446*arctic)*cross0*(edge0+spine)*(.651+6.4*flash);
 line+=solder*(pulse*(.614+5.*edge0+1.27*spine)+.25*ga(reach*.063));
 float sun=exp(-length(p.xz)*1.39);
 vec3 floorHue=arctic*(.006+.014*emit)+vec3(.02,.039,.061)*sun;
 vec3 board=mix(below,sky*.23+floorHue,fold);
 float wake=S(114.,116.1,t);
 line*=reveal*(1.-wake*.64)*(1.-ease(117.1,121.4))*fade;
 board=mix(board,sky,ease(113.,116.1));
 board+=line;
 // The same sample spacing propagates into the polar grid.
 float rho=length(p.xz),aj=fd/17.5;
 float marks=thin(rho*5.,.026,aj*5.);
 float wedge=thin(roll*19.098593,.045,aj*19./max(.01,rho));
 float front=ga(2.5*(rho-.5-1.66*(t-112.56)));
 float lines=marks*(.064+.32*wedge+.33*tick)+.094*wedge;
 float u=S(111.43,113.94,t-rho*.198)*(1.-ease(117.4,121.97))*exp(-rho*.64);
 board+=u*(arctic*lines+(milk+2.*solder)*front*(.21+lines)+solder*sun*.22);
 board+=solder*.9*exp(-rho*4.)*ease(111.61,113.9);
 return board;
}
vec3 stack(vec3 ro,vec3 rd,vec3 sky){
 // 104 independently sampled, obliquely viewed cross-sections. Their inner
 // surfaces remain visible all the way through the last equatorial gap.
 float show=ease(113.41,114.8);
 if(t<113.41 || length(cross(ro,rd))>2.72)return sky;
 float rise=ease(113.48,116.14);
 float full=ease(114.61,118.32);
 float join=ease(117.91,121.24);
 float pyro=ease(116.83,120.15);
 float openSlot=(.19+.51*(1.-join))*(1.-ease(121.67,123.89));
 float spread=1.+.137*(1.-join);
 float glow=ease(115.53,117.94);
 float base=(-1.064)*(1.-rise);
 float dir=sign(rd.y);
 float tr=1.;
 vec3 sum=vec3(0.);
 for(int i=0;i<104;i++){
    float k=(float(i)-51.5)*dir/52.;
    float j=abs(k);
    float rim=sqrt(1.-k*k);
    float q=sign(k);
    float delay=.47*j+.62*(1.-j);
    float born=S(113.5,115.16,t-2.*j);
    if(born<.001)continue;
    float h0=base+(.009+rise*.991)*(k*spread+openSlot*q);
    float a=(h0-ro.y)/rd.y;
    if(a<=.001)continue;
    vec2 l=ro.xz+rd.xz*a;
    float w=a/(res.y*fl*max(.056,abs(rd.y)));
    float decor=length(l);
    float radius=rim*(.057+.943*born);
    if(decor>radius+.033+min(.041,w))continue;
    float u=decor-radius;
    float m=sat(.72-u/max(.0008,w*.84));
    float edge=ga(u/max(.0031,w))*.0031/max(.0031,w);
    float band=.16+.84*sq(sin(k*5.37+.726*t));
    float pulse=ga(10.*(j-(t-115.92)*.463+.414));
    vec3 s=vec3(l.x,k,l.y);
    s.xz=R(.179*t+.353*s.y)*s.xz;
    float r=length(s);
    vec4 n=turb(s*.78+vec3(0.,.036*t,.0));
    float b=gas(s*3.1+.116*n.xyz).a;
    float z=r+.032*n.w+.016*n.z+.013*(b-.5);
    float iso=ga(sin(z*43.+1.29*t)*6.);
    float ang=atan(l.y,l.x);
    float sectors=thin(ang*10.185916,.027,w*10./max(.02,decor));
    float contour=thin(z*6.,.026,5.*w);
    vec3 color=mix(arctic,vec3(.86,1.44,1.69),j)*(.064+.18*n.w+.27*b);
    color+=arctic*(.67*contour+.27*sectors+.38*iso);
    color+=solder*(1.45+1.5*b)*ga((z-.604)*22.);
    color+=milk*.41*pulse;
    float flame=exp(1.37*n.w+.61*n.y+1.26*b-1.36)*(.28+.78*band+.44*iso);
    vec3 heat=carbon(min(4.1,flame*(1.27+.41*b)));
    float light=sat(.52+n.w+.46*n.z+.27*(b-.5));
    vec3 plasma=heat+arctic*(.11+.673*contour)*pow(1.-light,3.);
    plasma+=solder*ga((z-.792)*62.)*.38+vec3(.14,.031,.009);
    float gild=S(.07,.84,pyro+.134*n.z+(1.-r)*.82-.162*j);
    color=mix(max(color,vec3(.001)),plasma,gild);
    float shade=.112+.842*pow(1.-sat(j),2.);
    color*=.92+.48*shade;
    float strength=show*born;
    float alpha=mix(.072,.867,pyro)*m*strength;
    float aura=.33+.227*sin(63.*k+1.3*t)+.52*band;
    vec3 shell=mix(edgeIce,solder+milk*.35,gild)*(.49+1.18*band+.644*n.w+2.64*pulse);
    shell*=1.-.47*pyro;
    float flare=(.072+.49*pulse)*ga(u*102.);
    sum+=tr*(alpha*color+strength*shell*(edge*.714+flare)*aura);
    tr*=1.-min(.996,alpha);
    if(tr<.004)break;
 }
 return sum+sky*tr;
}
void main(){
 vec3 ro=(eye-birth)/17.5;
 vec3 rd=rayAt(uv);
 vec3 sky=outer(ro,rd);
 vec3 c=deck(ro,rd,sky);
 c=stack(ro,rd,c);
 frag=vec4(max(vec3(0.),c),1.);
}
