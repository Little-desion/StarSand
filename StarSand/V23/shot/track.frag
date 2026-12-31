in vec3 P,N0,local;
in float z,born;
flat in vec4 flag,dim;
uniform int passId;
void main(){
 if(P.y<.0)discard;
 vec3 eye0=passId==1?eye*vec3(1.,-1.,1.):eye;
 vec3 rd=normalize(P-eye0);
 vec3 n=normalize(N0);
 if(dot(rd,n)>.0)n=-n;
 vec3 r=reflect(rd,n);
 vec3 axis=normalize(vec3(.631,1.,.436));
 float direct=max(.0,dot(axis,n));
 float v=sat(-dot(rd,n));
 float fres=pow(1.-v,4.5);
 int k=int(flag.x);
 float id=flag.y;
 vec2 panel=local.zy;
 vec2 wood=vec2(P.x+.072*P.z,P.y+.53*P.z);
 float swing=ga((fract(.224*P.z)-.5)*6.7);
 float edge=pow(abs(n.y),.4);
 float sep=1.-S(.051,.227,abs(n.y));
 float grain=N(P*244.);
 float flatDust=N2(wood*vec2(782.6,3.73));
 float scratch=N2(wood*vec2(159.2,1.4));
 float gloss=.841+.18*grain+.137*scratch;
 vec3 rr=normalize(r+.012*V(P*62.)+.006*V(P*182.));
 vec3 env=reflected(rr,P*.061,.183);
 vec3 mirror=normalize(reflect(rd,n));
 float shadow=passId==1?.667:visibility(P);
 float contact=.39+.61*S(.01,.44,P.y);
 float rough=.072+.04*id;
 float side=max(max(abs(local.x),abs(local.y)),abs(local.z));
 float gap=abs(abs(local.y)-1.);
 float shine=.1+.9*pow(max(.0,dot(rr,axis)),31.);
 float edge0=ga((1.-abs(local.y))*39.);
 float spark=blaze(P.z);
 float electric=S(39.,54.,P.z);
 vec3 wall=mix(vec3(.699,.211,.079),vec3(1.,.542,.284),.45*grain+.55*id);
 vec3 gold=vec3(1.315,.476,.103);
 vec3 col=vec3(.0);
 if(k<10){
     vec3 metal=wall;
     if(k==1)metal=vec3(.181,.066,.043);
     if(k==3||k==5)metal=mix(INK,vec3(.121,.162,.215),id);
     if(k==4)metal=vec3(.124,.411,.685);
     if(k==2)metal=mix(wall,vec3(.591,.719,.815),S(.68,.83,id));
     float l=direct*shadow;
     vec3 spot=(.266+.444*l)*ICE+.56*PALE*l;
     vec3 spill=SUN*(.17+.52*ga(P.x*.461))*exp(-.69*P.y)*(.11+spark);
     vec3 ref=env*(.29+.54*shadow);
     ref+=OCEAN*.832*ga((rr.y-.283+.09*rr.x)*41.)*shadow;
     ref+=SUN*2.09*ga((rr.y+.167)*21.)*ga(P.x*.27);
     col=(metal*(.221*spot+ref+.413*shine*shadow)+PALE*.058*fres)*gloss;
     col+=metal*vec3(.349,.56,.64)*max(.0,dot(n,normalize(vec3(-.83,.056,.61))))*.36;
     col*=mix(.615,1.,contact);
     col+=spill*metal;
     float plate=fwidth(P.z);
     if(k==2&&edge>.72){
        float d=length(local.xz);
        col*=.855+.145*cos(18.*d*d);
        col+=.061*ICE*ga((d-.74)*43.);
        col*=.751+.249*S(.43,.51,d);
     }
     if(k==1||k==3){
        float marks=ga((fract(P.y*17.4)-.5)*6.);
        col*=1.-.36*marks*sep;
        float strip=wireGrid(wood*.618,.008);
        col+=.076*strip*OCEAN;
        if(abs(n.y)>.8)col+=wireGrid(P.xz*vec2(8.,2.41),.027)*.093*OCEAN;
     }
     col+=ICE*.025*ga((abs(local.y)-.91)*67.)*sep;
     if(k==6)col+=gold*(.79+.77*id+2.941*spark);
     if(k==8){
        float chase=ga((fract(P.z*.103+t*-.873+P.x*.176)-.5)*22.);
        col+=mix(vec3(1.13,.268,.049),CYAN,S(37.,48.,P.z))*(.104+.22*chase+.747*spark);
     }
     if(k==0||k==1||k==2||k==3) {
        float bline=(P.y+.212*P.x)*9.718;
        float band=lane(bline,.043,fwidth(bline));
        vec2 die=mix(P.xz,P.zy,abs(n.x));
        float code=wireGrid(die*vec2(4.,2.),.018);
        float rib=lane(38.*P.y,.126,38.*fwidth(P.y));
        float cutout=(.133*band+.086*rib+.193*code)*S(.09,.23,P.y);
        col*=.938+.102*grain-cutout;
        if(k==2||k==0){
           float ring=ga((abs(local.y)-.796)*121.);
           float streak=ga((rr.y-.54)*21.);
           vec3 palette=mix(PALE,CYAN,electric);
           col+=palette*(.151*ring+.131*streak)*(1.-edge);
           col+=metal*.111*ga((abs(local.x)-.829)*61.)*max(.0,n.y);
        }else{
           col+=OCEAN*shadow*(.063*band+.027*code);
        }
     }
     if(k==7)col+=OCEAN*(1.12+2.12*spark);
     float median=1.-S(.31,.41,abs(P.x));
     float phase=ga((fract(P.z*.17+.13*P.x-.731*t)-.5)*19.);
     col+=median*(gold*.252+PALE*(4.2*spark+.099*phase))*S(.25,.79,n.y);
     col+=gold*(.046+.27*spark)*(1.-S(.0,.17,P.y));
     col+=HONEY*max(.0,1.-born)*.185;
     float headlight=ga((P.z+18.-(t-94.695)*32.)*.176)*ease(94.32,94.82);
     col+=headlight*(.062+.47*gold)*(1.138-.623*born);
     col*=.82-.187*S(.63,7.3,abs(P.x));
     
     if(P.z>36.)col=mix(col,col*vec3(.46,.643,1.112)+.042*CYAN,electric*.63);
 }else{
     float coarse=h(vec2(floor(P.y*7.1),floor(P.z*11.73)));
     float facing=abs(n.x);
     float along=abs(n.z);
     float bright=activity(P);
     float align=clamp((P.z-52.)*.005,.0,.69);
     vec3 cold=mix(vec3(.036,.526,.994),vec3(.179,1.21,.878),.48+.419*sin(dim.w*3.19+.23));
     vec3 mark=mix(cold,HONEY,S(.836,.913,id));
     float arrow=1.-S(-.1,3.,-signal(P.z));
     float shine0=.47+.533*shadow*direct;
     float intensity=bright*.571+.249*arrow;
     float hang=.294+.706*S(.47,2.,P.y);
     vec3 studio=env*.267+.297*CYAN*(.11+.96*direct*shadow);
     vec3 diffuse=vec3(.015,.025,.038)*(.17+.75*id)*(.711+.364*grain);
     col=(diffuse+studio*vec3(.021,.047,.108))*hang;
     col+=OCEAN*(.078*ga((P.y-4.34)*3.16)+.036*ga((P.y-.116)*3.16));
     if(k==10){
        col+=.026*CYAN*ga((P.y-2.)*1.85);
        col*=.62-.37*wireGrid(vec2(P.y*2.1,P.x),.017);
        col+=.089*env*along*(.016+.53*ga((abs(local.x)-.774)*12.));
     }
     if(k==11||k==15){
        vec2 vent=(k==15?P.xz:P.zy)*vec2(39.,28.);
        float mask=1.-S(.03,.763,length(fwidth(vent)));
        vec2 cells=fract(vent)-.5;
        float hole=1.-S(.245,.31,length(cells));
        col*=1.-mask*.693*hole;
        col+=OCEAN*.051*(.044+ga(9.3*(abs(local.z)-.673)));
        if(k==15)col+=OCEAN*.014;
     }
     if(k==12){
        vec2 loc=panel;
        float bank=floor(2.+loc.y*2.);
        float st=fract(loc.y*2.)-.5;
        float ln=1.-S(.291,.371,abs(st));
        float idx=floor((loc.x+.94)*7.1);
        float sub=fract((loc.x+.94)*7.1)-.5;
        float bar=1.-S(.33,.483,abs(sub));
        col*=.364;
        col+=ln*bar*(.48*diffuse+.026*ICE*facing)*(.545+.76*h(vec2(dim.w*61.+idx,bank)));
        vec2 p0=vec2(sub*3.7,st*3.1);
        float seed=h(vec2(idx+dim.w*151.,bank+id));
        float diode=ga(dot(p0,p0)*2.112);
        float phase=.53+.47*sin(7.4*t+seed*21.+dim.w*3.611);
        float life=S(.453,.77,phase+.21*bright);
        vec3 tint=mix(mark,PALE,S(.93,.98,seed));
        float pairs=facing*(.41+.59*id);
        col+=tint*diode*pairs*(.24+.76*life)*(.184+2.78*bright+2.01*spark+.92*arrow)*S(.32,.61,seed);
        col+=OCEAN*.118*ga((loc.y+.81)*31.);
     }
     if(k==13){
        float timed=.63+.37*cos(t*7.73+id*18.23);
        float base=.224+arrow*.559+1.7*bright+3.76*spark;
        vec3 glow=dim.x>.01?mark:CYAN;
        col+=glow*base*timed;
        if(P.y<.04)col=OCEAN*(.262+.56*bright)+PALE*(.061+.622*spark);
        if(P.y>4.56)col=mark*(.051+1.62*bright+.629*arrow+3.62*spark);
     }
     if(k==14){
        col+=env*vec3(.021,.04,.063)+ICE*.046*direct*shadow;
        col+=mark*.047*bright;
     }
     float time0=(t-106.263)*8.435;
     float dis=length((P.xz-vec2(0.,61.26))*vec2(1.,.682))-.17*sin(P.z*3.4);
     float pulse=ga((time0-dis)*.366);
     float halo=ga((time0-dis)*.14);
     float live=S(-1.21,2.28,time0-dis);
     float echo=ga((dis-6.81*(t-107.712))*.497);
     float flicker=ga((P.z-9.8*(t-108.)-63.)*.412);
     float signal2=ga((P.z-83.-4.9*(t-109.9))*.307);
     float rejoin=ga((P.x-5.29)*.637)*signal2*ease(109.01,110.14);
     
     float airLight=(.132+.505*bright+1.22*spark+.37*live+.214*arrow);
     vec3 pale=vec3(.764,.854,1.);
     float grazing=ga((rr.y-.263)*25.)+ga((rr.y+.417)*21.);
     float sourceLight=ga((fract((P.z+.56)*.15)-.5)*4.);
     vec3 store=vec3(.031,.061,.084)*(.491+.777*id)*(.661+.788*max(.0,n.y))*(.795+.247*grain);
     store+=ICE*(.012+.021*sourceLight+.022*fres);
     store+=env*vec3(.046,.085,.116)+ICE*(.109*grazing+.019*direct)*shadow;
     if(k==21){
        col=bladePanel(panel,dim.w,mark,store,bright,spark,live,id)*(.833+.291*arrow);
        if(facing<.52)col=store*.393;
     }
     if(k==20)col=abs(n.y)>.812?turbine(local.xz,store,mark,airLight,id):.41*store;
     if(k==18||k==22){
        col=store*(k==18?.422:1.29);
        col+=CYAN*(.064*fres+.023*live)*(.46+.64*grain);
        if(k==18 && dim.y>1.){
           float slot=lane(P.y*8.6,.087,fwidth(P.y)*8.6);
           col*=1.-.77*slot;
           col+=ICE*.059*ga((abs(local.z)-.79)*23.);
        }
     }
     if(k==11){
        vec2 vent=vec2(P.z+P.x,P.y)*vec2(22.,31.);
        col=store*.415*(1.-.94*honeycomb(vent));
        col+=mark*.028*ga((P.y-3.168)*22.);
     }
     if(k==23){
        bool end=dim.w-floor(dim.w)>.64;
        vec2 p0=(end?local.xy:panel)*vec2(1.0,1.);
        p0.x*=end?-sign(n.z):sign(n.x);
        float total=mod(floor(dim.w+.44),100.);
        float index=lcd((p0+vec2(.254,.0))*vec2(end?2.18:6.17,1.477),int(total*.1))+
                    lcd((p0+vec2(end?-.25:.066,.0))*vec2(end?2.18:6.17,1.477),int(mod(total,10.)));
        float plate=1.-S(.763,.841,abs(p0.y));
        col=.38*store*(1.-plate)+.088*store+.008*CYAN;
        if((end?along:facing)>.73) {
           col+=ICE*index*(end?.237:.157);
           col+=mark*(end?.951:1.96)*plate*ga((p0.y-.067)*9.)*S(.128,.147,p0.x)*(1.-S(.863,.924,p0.x))*float(!end);
           col+=ICE*(1.-S(-.828,-.754,p0.x))*plate*.046;
        }
     }
     if(k==19||k==24||k==25){
        vec3 colour=mix(vec3(.029,.058,.091),vec3(.672,.162,.03),S(.84,.86,id));
        if(k==25)colour=mix(vec3(.064,.077,.105),CU,S(.431,.866,id));
        if(k==19)colour=mix(vec3(.016,.456,.498),vec3(.013,.169,.387),S(.42,.774,id));
        float braid=lane(P.y*174.+P.z*91.,.136,fwidth(P.y*174.+P.z*91.));
        col=colour*(.274+.758*direct*shadow+env*.214)*(.914-.253*braid+.091*grain);
        col+=store*(.237+.31*fres);
        col+=pale*.044*fres+ICE*.078*grazing;
        if(k==19)col+=mix(CYAN,HONEY,S(.899,.928,id))*airLight*(.122+.213*fres+.081*pulse);
     }
     if(k==26){
        col=store*.34*(1.-.879*lane(P.z*27.,.311,27.*fwidth(P.z)));
        col+=.034*ICE*ga((abs(local.x)-.927)*46.);
     }
     if(k==27){
        vec2 f=fract((local.zy*.5+.5)*vec2(4.,3.))-.5;
        col=store*(1.-.937*bevelplate(f,vec2(.454,.408),.08,.042))*.394;
        col+=mark*(.279+airLight*.741)*ga((f.x-.163)*7.4)*ga((f.y+.237)*6.);
     }
     if(k==16){
         float linked=ga((time0-dis+7.4)*.498);
         col=(mix(vec3(.014,.037,.069),mark,live)*(.17+.732*id)+PALE*(5.1*pulse+.73*linked)+SUN*(3.83*pulse+.061*halo)+OCEAN*(2.3*echo+.67*flicker)+PALE*3.94*rejoin);
     }else{
         if(k==13||k==12){
             col*=.248+.284*live+.633*ga((P.z-clock0())*.412)+.437*arrow;
             col+=mark*(.173*halo+.152*pulse)*facing;
         }
         col+=SUN*pulse*(.024+.057*max(.0,n.y))+OCEAN*echo*(.10+.07*max(.0,n.y));
         col+=mark*.028*live*max(.0,n.y);
     }
     col*=.681+.319*contact;
     // Glancing softboxes reflect off the steel latches and the hanging cable jackets.
     float catchlight=ga((rr.y-.39)*36.)+ga((rr.y+.392)*32.)+.783*ga((rr.y-.127)*31.);
     float bounce=ga((P.y-4.492)*3.417)+.71*ga((P.y-.24)*5.27);
     float ceiling=ga((fract((P.z-.57)*.181)-.5)*4.33);
     float service=ga((P.z-3.1-6.72*(t-102.)-41.25)*.357);
     float deep=.277+.723*S(.86,4.61,P.y);
     if(k==14||k==18||k==19||k==22||k==24||k==25){
         float kick=ga((rr.x-.181*rr.z)*43.)+ga((rr.x+.286*rr.z)*52.);
         float tint=(k==19||k==24)?.39:1.;
         float steel=(k==22||k==25)?.71:.284;
         col*=.43+.26*ceiling+.11*service;
         col+=vec3(.568,.794,.963)*(.32*catchlight+.12*kick+.052*ceiling)*steel*(.43+.34*grain);
         col+=vec3(.012,.053,.119)*(fres+.2)*deep*bounce;
         col+=vec3(.256,.642,.801)*(.031+.113*tint)*fres*ceiling;
         col+=mark*(.016+.063*live)*ceiling+.011*HONEY*bright*ga((P.y-2.31)*1.91);
     }
     if(k==13){
         col*=1.229+.739*service;
         if(dim.z>.43)col+=CYAN*.264;
     }
     if(k==21){
         col*=.739+.918*service+.46*bright+.371*ceiling;
         col+=CYAN*.012*ceiling;
     }
     if(k==13||k==21||k==16||k==23) {
         float signal=ga((P.z-clock0()-1.6*P.y)*.834);
         col+=vec3(.798,.956,1.1)*signal*col*.941;
     }
     if(k==26)col*=.468;
     if(k==16||k==20||k==25) {
        float da=ga((time0-dis)*.681);
        float travel=ga((abs(P.x-5.31)+1.4*abs(P.z-83.29))*.713);
        if(k==16)col+=.38*CYAN*echo+PALE*(2.171*pulse+.34*echo+6.82*rejoin+1.59*travel*ease(109.48,110.13));
        if(k==25)col+=CYAN*echo*.113+PALE*da*.158;
     }
     col*=.967-.351*ease(107.,110.);
     float rowlight=.85+.16*sourceLight;
     if(k!=13&&k!=16)col*=rowlight*(.69+.31*S(.12,1.4,P.y));
     col+=OCEAN*.033*intensity;
     col+=SUN*.287*ga((P.z-48.)*.467)*max(0.,-n.z);
 }
 col=haze(col,P,rd,z);
 if(k>=10&&t<99.39){
    float low=1.-S(96.06,99.26,t);
    col=mix(col,haze(SMOKE,P,rd,121.),low);
 }
 frag=vec4(col,z);
}

