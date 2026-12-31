in vec3 P,N0,A;
in vec2 plan;
in float z,xtra;
flat in vec4 flag;
uniform vec3 eye;
void main(){
    if(int(flag.x)==14 && length(plan)>1.281+.016*sin(P.x*31.+t))discard;
    vec3 I=normalize(P-eye);
    vec3 n=normalize(N0);
    if(dot(I,n)>.0)n=-n;
    vec3 rr=reflect(I,n);
    float v=clamp(-dot(I,n),.0,1.);
    float fres=pow(1.-v,3.8);
    int k=int(flag.x+.5);
    float id=flag.y;
    float radius=length(P.xz-vec2(0.,14.));
    float y=P.y;
    float metal=ga((radius-1.3)*.557);
    float a=atan(P.x,P.z-14.);
    float coarse=N(P*12.6);
    float grain=N(P*161.37);
    float fibre=N2(vec2(P.y*566.,a*8.169));
    float bruise=fb(P*3.);
    float dusting=.794+.256*grain+.161*(coarse-.5);
    float lathe=(sin(y*881.)*.028+.097*(fibre-.5))*(1.-S(.001,.013,fwidth(y)));
    vec3 beam=normalize(vec3(-.39,.771,.54));
    float light=.019+.144*max(.0,dot(n,beam));
    float lip=ga((y-.69)*3.2);
    float heat=1.82*lip*ga((radius-2.4)*.615);
    float rough=k==1?.274:.083;
    vec3 ref=reflected(normalize(rr+.018*V(P*14.)+.012*V(P*181.)+.016*vec3(0.,fibre-.5,0.)),P,rough);
    vec3 coat=vec3(.49,.551,.631);
    if(k==1)coat=vec3(.093,.131,.186);
    if(k==2)coat=CU;
    vec3 c=(light*.31+ref*(.68+.298*fres))*coat;
    c*=dusting+lathe;
    c*=.87+.249*bruise;
    c+=.025*fres*ICE;
    c+=HONEY*(heat+.175*ga(y*1.67));
    if(k==1){
       float slot=ga((fract(y*2.97)-.5)*41.);
       float panel=S(.01,.047,abs(fract(a*31.12)-.5));
       c*=.57+.43*panel-.387*slot;
    }
    if(k==3)c=(HONEY*1.762+PALE*(.813*sq(v)))*(.697+.372*coarse);
    if(k==4)c=CYAN*.722+ICE*(.292*v);
    if(k==6){
       float slag=fb(A*18.4+4.*V(A*5.8));
       c=hot((.314+.621*slag+.209*grain)*(.313+sq(.458+v*.816))*(.466+.72*S(.57,4.,y)))+ref*.094;
    }
    if(k==9)c=vec3(1.74,.46,.061)*(.46+.76*grain+.25*fibre);
    if(k==7)c+=HONEY*(.36+.31*coarse);
    if(k==8)c+=HONEY*.48*ga((y-.66)*3.);
    if(k==10||k==11||k==12){
       float phase=atan(plan.x,plan.y);
       float spun=sin(y*331.+.788*sin(2.*phase)+.382*coarse);
       float cuts=.032*spun+.018*sin(y*428.553+phase*.32);
       vec3 crystal=reflected(normalize(rr+vec3(.002*grain,cuts*.24,.002*coarse)),P,.032);
       float tint=.34+.086*cos(phase*4.6+.5);
       vec3 gloss=crystal*(.22+.613*fres)*mix(ICE,vec3(1.,.976,1.),tint);
       vec3 warmth=HONEY*(.859*exp(-max(.0,y-.535)*1.22)*(.328+2.1*ga((y-.55)*6.))+2.36*ga((y-.585)*34.));
       c=(gloss+vec3(.008,.017,.029)+warmth)*(.931+cuts+.137*(grain-.5));
       c+=vec3(1.84,.712,.166)*ga((y-.56)*18.);
       if(k==11)c*=.84+.45*S(.4,.888,abs(n.y));
       if(k==10){
         float planeY=14.-3.04+6.71*ease(86.02,88.19);
         float dist=planeY-P.z;
         float fine=ga((fract((y-4.88)/.059+.5)-.5)*23.);
         c*=1.-.691*fine*S(-.05,.036,dist);
         c+=HONEY*ga(dist*26.)*(.026+.96*fine);
       }
       if(k==12){
          float plane=abs(n.y);
          if(plane>.86){
              vec3 film=fab(A.xz-vec2(0.,14.),I,rr,t);
              float area=S(87.31,90.15,t);
              c=mix(c,film,.1+.9*area);
              c*=.12+.88*max(S(1.13,1.234,radius),area);
              if(id!=0.)c*=.421+.089*sin(id*.76);
          }else{
              float side=ga((abs(P.y-4.88)-.004)*161.);
              c+=CYAN*.149*side;
              c+=.082*rainbow(phase+id*.16)*ease(87.52,89.32);
              c+=.422*ICE*max(.0,plane-.24);
          }
       }
    }
    if(k==13)c=vec3(.172,.218,.294)*(.28+.471*ref)+PALE*(.039+.45*ga((radius-1.214)*41.));
    if(k==14){
       float phi=atan(plan.x,plan.y);
       float wave=.006*sin(21.*phi-4.1*t)+.0036*sin(37.*phi-3.5*t)+.0051*sin(12.*phi+8.2*t);
       float hi=P.y-.558-wave;
       float liquid=S(.54,.58,y);
       c=ref*.417+HONEY*(.37+.48*coarse)+PALE*.27;
       c+=vec3(1.41,.701,.11)*(.47+1.48*ga(hi*61.))*(.83+.52*grain);
       c+=PALE*ga((hi-.013)*386.)*(.93+2.27*fibre);
       c+=HONEY*.7*sq(sin(phi*17.+t*5.73));
       c*=.741-.219*liquid;
    }
    if(k>=15)c=ref*(k==15?.131:.311)*mix(vec3(.412,.56,.83),CU,float(k==16))+.008*ICE;
    if(k==17)c=HONEY*.66+ref*.12;
    if(k==10||k==11||k==12){
       float theta=atan(plan.x,plan.y);
       float level= k==11 ? 1.021-length(plan) : y;
       float cyl=S(.21,.86,1.-abs(n.y));
       float flux=sin(3.06*level+2.*theta+.652*sin(level*3.));
       float strand=level+.004*flux+.00054*sin(7.*theta+level*.96);
       float m0=N2(vec2(strand*239.,sin(theta)*2.));
       float m1=N2(vec2(strand*641.,cos(theta)*5.));
       float whorl=sin(strand*429.+.75*flux)+.58*sin(strand*752.+.81*flux);
       float speck=.35*ga((m0-.732)*24.)+.031*m1;
       float polish=1.-S(.005,.022,fwidth(level));
       float line=ga(((fract(strand*12.45)-.5)*48.));
       float f0=.166*whorl+(.52*m0+.48*m1-.5)*.49+speck;
       vec3 reflection=vec3(0.);
       for(int j=0;j<4;j++){
            float i=float(j);
            float strand0=(atan(rr.x,rr.z)+.06*P.y+.033*sin(level*5.2+theta))*.5+i*.769;
            float lamina=sin(strand0+.013*f0*polish);
            float x=abs(lamina);
            reflection+=mix(vec3(.517,.739,1.121),vec3(1.27,.649,.248),float(j==2))*(.57*ga((x-.082)*94.)+.333*ga((x-.123)*69.)+.137*ga((x-.051)*21.));
       }
       float therm=ease(80.88,82.4)*(1.-ease(83.44,85.7));
       if(k!=12||abs(n.y)<.91) {
          float val=k==11?1.:cyl;
          c*=.724+.103*flux*val+.21*f0*val*polish;
          c+=reflection*val*(.234+.123*f0*polish)*(.547+.453*fres);
          c+=ICE*(.069+.039*therm)*fres*val*(.313+.74*m0);
          c+=vec3(.68,.437,.312)*(.017+.042*therm)*ga((m0-.38)*29.)*val*polish;
          c+=.049*HONEY*therm*line;
          if(k==11){
             c+=.129*HONEY*(.152+.48*f0)*therm;
             c+=ICE*.071*pow(1.-abs(n.y),3.);
          }
          float blade=-3.04+6.71*ease(86.02,88.19)+14.;
          float gap=abs(fract((P.y-4.88)/.059+.5)-.5);
          float saw=ga(gap*8.4)*S(-.034,.017,blade-P.z)*(1.-ease(87.56,88.22));
          c*=1.-saw*.821;
          c+=ICE*.175*ga((gap-.075)*29.)*S(-.067,.012,blade-P.z)*(1.-ease(87.46,88.18));
          c+=PALE*.827*ga((blade-P.z)*8.)*ga(gap*16.);
       }
    }
    float back=S(5.94,8.144,radius);
    float gallery=S(8.2,11.,P.z)*S(4.97,8.2,radius)+(1.-S(8.2,11.,P.z))*S(4.97,8.2,abs(P.x));
    if(P.z<10.)gallery=S(4.86,7.51,abs(P.x));
    if(k<8 && id!=809.){
       float edge=sat(gallery);
       float bar=S(78.3,81.44,t)*S(4.51,7.95,radius);
       float lull=1.-.41*ease(85.11,86.84);
       float tone=.096+.846*pow(sat(.41+.433*cos(a*3.+.8)+.211*sin(11.*a)+.19*cos(y*2.16)),2.);
       if(k==3||k==4)tone=.272+.52*tone;
       c*=mix(1.,tone*.476,sat(edge+bar));
       c*=lull;
       if(k==6)c*=.49+.28*grain;
       if(id==718.||id==702.){
          float wave=length(vec2(y-(t-74.8)*1.92+1.1,P.z-4.25));
          float stripe=ga((P.x+1.51)*3.91)*ga((P.z-4.15)*.961)*ga((y-1.977*(t-75.32))*1.83);
          stripe+=ga((P.x+1.641)*2.4)*ga((y-4.1)*.94)*ga((P.z-(t-77.37)*3.-4.5)*1.31);
          c+=stripe*PALE*(.32+1.701*grain);
       }
    }
    if(k<3||k>=15){
       float grid=ga((fract(y*2.133+.25)-.5)*39.);
       float notch=S(.2,.67,abs(n.y));
       float etch=N2(vec2(P.y*748.,26.*atan(n.x,n.z)));
       float stretch=ga((fibre-.754)*15.)*(1.-S(.0012,.012,fwidth(y)));
       c*=.874+.123*etch+.107*notch-.17*grid+.075*stretch;
       c+=ICE*(.013+.103*notch)*pow(fres,.72);
       if(k==2){c*=vec3(1.36,1.01,.828);c+=HONEY*.038*stretch;}
       if(k==1)c*=.647;
       c+=CYAN*.061*ga((rr.y-.321)*29.)+.05*PALE*ga((rr.y+.397)*36.);
    }
    c=airlight(c,eye,I,z);
    c*=1.-.755*S(5.1,14.,z)*(.553+.438*ease(82.,86.16));
    c+=CYAN*.014*ga((z-8.)*.62);
    if(k==10||k==11||k==12){
       if(abs(n.y)<.83)c*=.83;
       float key=ga((y-1.42*max(.0,t-82.38)-.64)*2.63);
       float streak=ga(5.11*sin(a-.037-(t-81.47)*.872));
       c+=HONEY*key*(.053+.87*streak)*ease(81.39,82.61)*(1.-ease(85.56,86.39));
    }
    frag=vec4(c,z);
}
