// Structural lights and the first field samples lie on the same rack pitch.
vec3 deck(vec3 ro,vec3 rd,vec3 sky){
 float l=(-1.089-ro.y)/min(rd.y,-.00001);
 vec3 p=ro+l*rd;
 vec2 xy=p.xz*17.5+vec2(0.,102.);
 float spread=length((xy-vec2(0.,86.24))*vec2(1.,.807));
 float reach=xy.y-67.-21.4*(t-109.95)+.71*abs(xy.x)+.84*sin(xy.x);
 float fd=l*17.5/(max(.1,-rd.y)*res.y*fl);
 vec2 cell=vec2(xy.x/5.432,(xy.y-48.89)/1.586);
 float emit=.18+.82*ga((fract(.069*xy.y-.58*t+.203*round(cell.x))-.5)*12.);
 float pulse=ga(reach*.252)*(.311+.666*sq(cos(.37*round(cell.x)+.109*xy.y)));
 float memory=.43+.46*sin(.58*xy.x+.351*xy.y-3.*t);
 float fade=exp(-.0107*spread)*S(-.087,.19,-rd.y);
 float roll=atan(p.x,p.z);
 float tick=.69+.31*cos(roll*11.+1.36*t);
 float reveal=ease(109.998,110.96);
 float fold=max(S(110.16,112.37,t-spread*.0161),ease(112.23,113.83));
 vec3 below=t<113.86?textureLod(src,uv,0.).rgb:vec3(0.);
 vec3 line=vec3(0.);
 float edge0=thin(cell.x+.456,.0124,fd/5.432)+thin(cell.x-.456,.0124,fd/5.432);
 float cross0=thin(cell.y,.042,fd/1.586);
 float spine=thin(cell.x,.0054,fd/5.432);
 float pair=thin(cell.x+.18,.006,fd/5.432)+thin(cell.x-.18,.006,fd/5.432);
 float flash=line.x+ga((fract(.0215*xy.y-.209*t+.067*round(cell.x))-.5)*15.);
 line+=arctic*(.126+.31*memory)*(edge0+.186*cross0+.26*spine);
 line+=solder*(spine+pair*.581)*(.209+.62*emit+.941*pulse);
 line+=(milk+.446*arctic)*cross0*(edge0+spine)*(.651+6.4*flash);
 line+=solder*(pulse*(.115+6.41*edge0+1.97*spine)+.043*ga(reach*.063));
 float sun=exp(-length(p.xz)*1.39);
 vec3 floorHue=arctic*(.006+.014*emit)+vec3(.02,.039,.061)*sun;
 vec3 board=mix(below,sky*.23+floorHue,fold);
 float wake=S(114.,116.1,t);
 line*=.67*reveal*(1.-wake*.64)*(1.-ease(114.8,118.8))*fade;
 board=mix(board,sky,ease(113.,116.1));
 board+=line;
 // The same sample spacing propagates into the polar grid.
 float rho=length(p.xz),aj=fd/17.5;
 float marks=thin(rho*5.,.026,aj*5.);
 float wedge=thin(roll*19.098593,.045,aj*19./max(.01,rho));
 float front=ga(2.5*(rho-.5-1.66*(t-112.56)));
 float lines=marks*(.064+.32*wedge+.33*tick)+.094*wedge;
 float u=.67*S(111.43,113.94,t-rho*.198)*(1.-ease(115.7,119.27))*exp(-rho*.64);
 board+=u*(arctic*lines+(milk+2.*solder)*front*(.031+lines)+solder*sun*.22);
 board+=solder*.9*exp(-rho*4.)*ease(111.61,113.9);
 return board;
}
vec3 iron(vec3 p,vec3 rd,float rad,float quench){
    vec3 n=normalize(p);
    vec3 q=n;
    q.xz=R(.084*(t-121.)+.421*n.y+.384*quench)*q.xz;
    q.yz=R(.123*quench)*q.yz;
    vec4 n0=turb(q*.447+vec3(.013,.014,.011)*t);
    vec4 n1=turb(q*.983+.099*n0.xyz+vec3(.018,.023,.024)*t);
    vec4 n2=turb(q*3.384+.197*n1.xyz+.071*n0.xyz);
    vec4 n3=turb(q*10.41+.091*n2.xyz+.291*n1.xyz);
    float a=gas(q*28.8+.321*n2.xyz+.151*n3.xyz).w;
    float ps=n3.w*.46+n2.x*.446+.118*n3.y+.139*n1.x+.181*n0.z;
    float cells=pow(sat(1.-abs(ps)),6.);
    float heat=.973*n0.a+.88*n1.z+.722*n2.w+.351*n3.z+.68*a;
    float rim=1.-abs(dot(rd,n));
    float intensity=.381+.751*rim*rim+.037*turb(q*22.).x;
    float chisel=.67+.29*q.y+.685*ga(n2.w*9.)+.354*ga(n1.w*12.)+.151*ga(n3.z*12.);
    float v=clamp(intensity*exp(heat-.403)*chisel*(.532+1.14*cells),.036,4.);
    vec3 flux=carbon(v*(1.45+quench));
    vec3 c=flux+vec3(.044,.012,.004)+solder*.631*pow(rim,3.);
    c+=solder*(.051+1.431*quench)*(.42+cells);
    return mix(c,(vec3(1.314,2.32,3.51)+.147*c)*(.31+.64*cells+3.*rim*rim),ease(126.84,127.14));
}
