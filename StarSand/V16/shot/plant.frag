in vec3 P,N0,A;
in vec2 plan;
in float z,xtra;
flat in vec4 flag;
uniform vec3 eye;
void main(){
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
    if(k==3)c=HONEY*2.64+PALE*(1.34*sq(v));
    if(k==4)c=CYAN*.722+ICE*(.292*v);
    if(k==6){
       float slag=fb(A*18.4+4.*V(A*5.8));
       c=hot((.314+.621*slag+.209*grain)*(.313+sq(.458+v*.816))*(.466+.72*S(.57,4.,y)))+ref*.094;
    }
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
              if(id!=0.)c*=.526+.063*sin(id*.76);
          }else{
              float side=ga((abs(P.y-4.88)-.004)*161.);
              c+=CYAN*.149*side;
              c+=.082*rainbow(phase+id*.16)*ease(87.52,89.32);
              c+=.422*ICE*max(.0,plane-.24);
          }
       }
    }
    if(k==13)c=(PALE*.38+ref*.23+HONEY*8.6*ga((radius-1.21)*15.))*ease(86.2,86.76)*(1.-ease(87.41,88.06));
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
