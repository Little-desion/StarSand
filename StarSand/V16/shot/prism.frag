//BANK
//WICK
const vec3 ice=vec3(.231,.574,1.062);
const vec3 amber=vec3(1.03,.546,.221);
const vec3 pearl=vec3(1.146,1.18,1.20);
const float Z=1.488;
const float halfx=3.14;
const float apex=3.08;
const float foot=-2.359;
const float table=-5.533;
const vec4 faces[5]=vec4[5](vec4(.8660254,.5,0.,1.54),vec4(-.8660254,.5,0.,1.54),vec4(.0,-1.,.0,2.359),vec4(.0,.0,-1.,Z),vec4(0.,.0,1.,Z));
float night;
float lamp;
vec3 spectrum(float w){
 vec3 c=vec3(ga((w-.164)*5.41)+.37*ga((w-.992)*8.87),ga((w-.452)*6.94),1.3*ga((w-.78)*5.73));
 c+=vec3(.34,.202,.016)*ga((w-.29)*11.21);
 return c;
}
vec3 cosmos(vec3 d){
 float x=atan(d.x,d.z)+.598;
 float y=asin(clamp(d.y,-.998,.998));
 vec2 a=vec2(x,y);
 vec3 n=d*3.42+vec3(1.,2.,5.);
 float g=fb(n+V(n*2.1)*.384);
 float density=fb(n*4.+.667*V(n*5.));
 float path=ga(4.22*(y+.26*x-.57+.238*(g-.51)));
 vec3 c=vec3(.003,.006,.021)+ice*.031*ga((y+.15)*5.);
 c+=mix(ice,amber,.26+.56*density)*path*(.024+.311*sq(g))*(.21+sq(density)*1.73);
 c+=skyStars(a*vec2(.68,.691)+vec2(.319,.0))*(.11+.33*path)*S(-.17,.32,y);
 float ground=S(-.081,.021,y+.071*(g-.56)+.016*density+.134);
 c=mix(vec3(.009,.018,.038),c,ground);
 for(int i=0;i<3;i++){
   float u=float(i);
   vec2 q=vec2((x+u*.319)*17.,(y+.148+.041*u)*22.);
   vec2 r=fract(q)-.5,id=floor(q);
   float sel=h(id+u*17.2);
   r+=.32*vec2(h(id+7.)-.5,h(id+51.)-.5);
   float rad=length(r)/(.096+.136*sel);
   c+=mix(ice,amber,h(id+3.))*S(.38,.995,sel)*ga(16.*(y+.124+.035*u))*(.058*ga(rad*.54)+.164*ga(rad));
 }
 return c;
}
vec3 desk(vec3 p){
 vec2 q=p.xz;
 float d=length(q-vec2(0.,.13));
 float u=atan(q.x,q.y);
 float g=fb2(q*vec2(1.4,7.6)+vec2(.0,.78*fb2(q*1.58)));
 float n=fb2(18.5*q+g*1.11);
 float circle=ga((d-4.527)*76.)+ga((d-4.68)*45.)+ga((d-4.81)*82.);
 float lines=ga((d-4.97)*10.)*S(.26,.9,cos(174.*u));
 vec3 a=vec3(.011,.006,.005)*(.217+1.76*g+.28*n);
 a+=amber*(.41+g)*(circle+lines)*.127;
 return a+ice*(.008+.041*n*g)*S(-4.,11.,p.x);
}
vec3 room(vec3 ro,vec3 d){
 vec3 c=cosmos(d);
 if(d.y<-.001){
    float z=(table-ro.y)/d.y;
    if(z>.0&&z<75.){
       vec3 pt=ro+z*d;
       vec3 table0=desk(pt);
       table0+=cosmos(reflect(d,vec3(.0,1.,.0)))*.078;
       c=mix(c,table0,1.-S(20.,75.,z));
    }
 }
 return c;
}
vec3 reflection(vec3 p,vec3 d){
 vec3 a=cosmos(d);
 vec2 q=vec2(atan(d.x,d.z),d.y);
 float az=q.x;
 vec3 strip=vec3(.859,1.091,1.37)*(.17*ga((az-.537)*19.)+1.8*ga((az+.89)*26.));
 strip+=vec3(.124,.509,1.27)*ga((az-.921)*37.)+vec3(.931,.677,.321)*ga((az+2.655)*19.);
 strip+=ice*(1.9*ga((az-1.96)*19.)+.37*ga((az-2.16)*6.));
 strip+=amber*(1.8*ga((az-2.971)*16.)+.58*ga((az+1.756)*21.));
 strip+=pearl*.84*ga((d.y+.717)*47.)+amber*.54*ga((d.y+.398)*41.);
 strip+=ice*ga((d.y-.458-.241*cos(3.*az))*19.)*.67;
 vec2 g=vec2(fract(az*.74+.031*p.x),d.y);
 float n=N2(g*18.381);
 strip+=vec3(.115,.227,.36)*n*n;
 a+=min(textureLod(skyMap,vec2(.514+.156*az,.5+.316*asin(clamp(q.y,-.97,.97))),3.).rgb*.034,vec3(.669,.572,.46));
 return .64*a+strip*.76;
}
vec2 cut(vec3 ro,vec3 rd,out vec3 front,out vec3 back){
 float a=-999.,b=999.;
 for(int i=0;i<5;i++){
   vec4 plane=faces[i];
   float q=dot(rd,plane.xyz);
   float h=(plane.w-dot(ro,plane.xyz))/(q+(q<0.?-1.e-7:1.e-7));
   if(q<0.&&h>a){a=h;front=plane.xyz;}
   if(q>=.0&&h<b){b=h;back=plane.xyz;}
 }
 return vec2(a,b);
}
float polish(vec3 p,vec3 n,out vec3 nn){
 float short0=99.;
 vec3 join=vec3(0.);
 for(int i=0;i<5;i++){
   vec4 plane=faces[i];float b=plane.w-dot(p,plane.xyz);
   if(dot(n,plane.xyz)<.45&&b<short0){short0=b;join=plane.xyz;}
 }
 float u=1.-S(.0,.053,short0);
 nn=normalize(n+.963*join*u+.0029*V(p*1.46));
 return max(.0,short0);
}
float box2(vec2 v,vec2 b){vec2 d=abs(v)-b;return min(.0,max(d.x,d.y))+length(max(d,0.));}
float pedestal(vec3 p){
 float r=length(p.xz);
 float v=abs(p.y+3.945);
 float a=box2(vec2(r,v),vec2(.486,1.579))-.045;
 a=min(a,box2(vec2(r,v-1.24),vec2(.79,.141))-.031);
 a=min(a,length(vec2(r-.56,v-.897))-.11);
 a=min(a,box2(vec2(r,p.y+5.32),vec2(3.764,.169))-.051);
 a=min(a,box2(vec2(r,p.y+5.091),vec2(3.462,.097))-.033);
 a=min(a,box2(vec2(r,p.y+2.523),vec2(3.864,.119))-.033);
 a=min(a,box2(vec2(r,p.y+2.78),vec2(2.883,.12))-.023);
 a=min(a,length(vec2(r-3.82,p.y+2.403))-.071);
 return a;
}
vec3 brass(vec3 p,vec3 d){
 vec2 e=vec2(.002,.0);
 vec3 n=normalize(vec3(pedestal(p+e.xyy)-pedestal(p-e.xyy),pedestal(p+e.yxy)-pedestal(p-e.yxy),pedestal(p+e.yyx)-pedestal(p-e.yyx)));
 float a=atan(p.x,p.z);
 float r=length(p.xz);
 float z=fb(p*11.507)+.31*N(p*42.);
 vec3 ref=reflection(p,reflect(d,normalize(n+.009*V(p*13.)+.011*V(p*51.))));
 float marks=ga((p.y+2.501)*15.)*S(.54,.863,cos(a*211.))+.47*ga((r-3.63)*58.);
 float stripes=ga((p.y+2.557)*72.)+ga((p.y+5.331)*51.);
 float brush=.64+.419*N(vec3(r*177.,a*4.67,1.21));
 float grooves=.46*ga((r-3.614)*81.)+.366*ga((r-3.378)*46.)+.58*ga((r-3.51)*77.);
 float tick=S(.24,.76,cos(a*151.))*ga((r-3.477)*11.);
 float seat=S(-2.56,-2.352,p.y);
 float shadow=1.-.79*ga(max(.0,max(abs(p.z)-1.44,abs(p.x)-3.16))*2.36)*seat;
 vec3 patina=mix(vec3(.293,.107,.046),vec3(.861,.505,.177),z*.857);
 vec3 brass=patina*(ref+.036)*brush*(1.-sat(marks+.59*stripes+grooves+.67*tick))+.007;
 brass+=pearl*.327*ga((r-3.767)*63.)*(.17+.786*sq(grooves));
 return shadow*brass;
}

vec3 shaft(vec3 ro,vec3 v,vec3 a,vec3 b,float width,float limit,vec3 color){
 vec3 d=normalize(b-a);
 vec3 w=ro-a;float k=dot(v,d);
 float x=(dot(w,d)-k*dot(w,v))/max(.0021,1.-k*k);
 float along=dot(x*d-w,v);
 float len=distance(a,b);
 if(x<-.46||x>len+.56||along<=.005||along>limit+.38)return vec3(0.);
 vec3 h=w+v*along-x*d;
 float r=length(h);
 float lenClip=S(-width,width,x)*(1.-S(len-.015,len+width,x));
 float alpha=lenClip*(1.-S(limit-width,limit+.17,along));
 float u=r/width;
 float focus=ga(u);
 float wide=ga(.238*u);
 float mist=ga(.063*u);
 float n=fb(1.427*(a+d*x+h)+vec3(.127,.24,.055)*t);
 float speck=N((a+d*x+h)*176.);
 float m=.278+1.39*sq(n)+.09*speck+.62*pow(speck,12.);
 alpha/=sqrt(max(.16,1.-k*k));
 return color*alpha*m*(focus+.071*wide+.018*mist);
}
const vec3 A=vec3(-1.7782,0.,0.);
vec3 transfer(float n){
 vec3 inc=normalize(vec3(1.,.413,0.));
 vec3 inward=refract(inc,faces[1].xyz,1./n);
 return A+inward*((1.54-dot(A,faces[0].xyz))/dot(inward,faces[0].xyz));
}
vec3 outlet(float n,vec3 B){return refract(normalize(B-A),-faces[0].xyz,n);}
vec3 edgeflash(vec3 ro,vec3 rd,vec3 pos,float v){
 vec3 k=pos-ro;
 float d=dot(rd,k);
 float e=length(k-rd*d);
 return pearl*v*max(.0,1.-S(.0,1.86,e))*(1.28*ga(14.*e)+.47*ga(e*4.3)+.0052/(e*e+.003));
}
vec3 crown(vec3 ro,vec3 rd,float z,vec3 normal){
 vec3 p=ro+rd*z;
 vec3 n;
 float front=polish(p,normal,n);
 float below=1.-S(-2.35,-.83,p.y);
 float g=N(8.12*p);
 float stamp=S(.86,.973,N2(p.xy*243.1));
 float scratches=pow(N2(vec2(p.x*6.+p.y*3.5,p.y*201.+p.x*72.)),7.);
 vec3 c=vec3(0.);
 for(int j=0;j<3;j++){
    vec3 ck=j==0?vec3(1.,.0,.0):(j==1?vec3(.0,1.,.0):vec3(.0,.0,1.));
    float ior=1.505+.022*float(j);
    vec3 ray=refract(rd,n,1./ior);
    vec3 q=p;
    vec3 carry=vec3(1.);
    vec3 through=vec3(0.);
    for(int k=0;k<3;k++){
       vec3 f,tanN;vec2 hit=cut(q,ray,f,tanN);
       vec3 end=q+ray*hit.y;
       vec3 outN;
       float w=polish(end,tanN,outN);
       if(hit.y<.0001)break;
       float surface=abs(dot(outN,ray));
       vec3 exitR=refract(ray,-outN,ior);
       vec3 shade=reflection(end, dot(exitR,exitR)<.1?reflect(ray,outN):exitR);
       float fres=.044+.937*pow(1.-surface,4.);
       float out0=dot(exitR,exitR);
       if(out0<.021)fres=1.;
       vec3 trail=shaft(q,ray,A,transfer(ior),.031,hit.y,vec3(2.27,2.65,2.91));
       vec3 wine=spectrum(float(j)*.381+.042);
       vec3 strip=vec3(.137,.412,.741)*ga(w*46.);
       vec3 glaze=exp(-vec3(.134,.077,.042)*hit.y);
       through+=carry*(glaze*(.61*shade*(1.-fres)+strip)+lamp*trail);
       carry*=fres*glaze;
       ray=reflect(ray,outN); q=end-.00031*outN;
       if(fres<.2)break;
    }
    c+=through*ck;
 }
 float fres=.053+.883*pow(1.-abs(dot(rd,n)),4.);
 vec3 mirror=reflection(p,reflect(rd,n));
 c=mix(c,mirror*1.13,fres)+vec3(.003,.006,.013);
 c+=ice*(.26+.51*g)*ga(46.*front);
 c+=amber*(.134+.43*stamp)*ga(94.*(front-.014));
 c+=ice*(.061*scratches+.17*pow(stamp,12.))*(.057+.35*below+.17*mirror);
 c+=ice*.046*below+.022*ice*pow(g,3.);
 float v=dot(rd,vec3(.7,.226,.287));
 c+=vec3(.812,.523,.31)*ga((v-.11)*32.)*.131*(.4+.73*below);
 c+=ice*ga((p.y-1.56*p.x-13.7*v+.87)*8.)*.106;
 return c;
}
const vec3 slit=vec3(-9.3482,-3.12641,0.);
float cellSensor(vec3 pos){
    vec3 p=pos-slit;
    vec3 q=p;q.xy=R(-.391666)*q.xy;
    float body=box2(vec2(length(q.yz),q.x+1.411),vec2(.671,1.028))-.033;
    float r=length(q.yz);
    body=min(body,box2(vec2(r,q.x+.23),vec2(.442,.21))-.016);
    body=min(body,box2(vec2(r,q.x+.41),vec2(.751,.057))-.029);
    body=min(body,box2(vec2(r,q.x+2.41),vec2(.739,.107))-.036);
    body=min(body,length(vec2(r-.677,q.x+1.867))-.058);
    body=min(body,length(vec2(r-.677,q.x+1.703))-.017);
    body=min(body,length(vec2(r-.677,q.x+.91))-.027);
    body=min(body,length(vec2(r-.449,q.x+.046))-.032);
    // Brass foot on the table.
    vec2 u=p.xz+vec2(1.15,.0);
    body=min(body,box2(vec2(length(u),p.y+1.44),vec2(.174,.89))-.044);
    body=min(body,box2(vec2(length(u),p.y+2.28),vec2(1.,.074))-.048);
    return body;
}
vec3 sourceMetal(vec3 p,vec3 d){
    vec2 e=vec2(.001,.0);
    vec3 n=normalize(vec3(cellSensor(p+e.xyy)-cellSensor(p-e.xyy),cellSensor(p+e.yxy)-cellSensor(p-e.yxy),cellSensor(p+e.yyx)-cellSensor(p-e.yyx)));
    vec3 q=p-slit;q.xy=R(-.391666)*q.xy;
    float r=length(q.yz);
    float window=(1.-S(.211,.312,r))*S(-.063,-.037,q.x);
    float brass=1.-S(.634,.682,r)*(1.-S(.68,.715,r));
    vec3 ref=reflection(p,reflect(d,n));
    vec3 a=vec3(.017,.023,.041)+ref*.205;
    vec3 b=amber*(.063+ref)*(.34+.86*fb(p*27.4));
    vec3 c=mix(a,b,brass);
    c+=window*mix(ice*.19,pearl*(2.81+3.8*ga(11.*q.y)),lamp);
    return c;
}
void lampBody(vec3 ro,vec3 rd,inout vec3 c,inout float limit){
    vec3 loc=slit-vec3(1.12,.97,.0);
    float z=max(.01,dot(loc-ro,rd)-2.8);
    if(length(cross(ro-loc,rd))>2.9||z>limit)return;
    for(int i=0;i<67;i++){
        vec3 point=ro+rd*z;
        float step0=cellSensor(point);
        if(step0<.0017){c=sourceMetal(point,rd);limit=z;break;}
        z+=step0*.93;
        if(z>limit||z>42.5)break;
    }
}
void main(){
 vec3 ro=eye;
 vec3 rd=cameraRay(uv);
 float appear=ease(54.55,55.96);
 lamp=ease(57.36,60.17)*(1.-ease(64.62,66.21));
 vec3 c=t>=60.8?room(ro,rd):textureLod(src,uv,.0).rgb;
 if(t>58.37&&t<60.8)c=mix(c,room(ro,rd),ease(58.37,60.77));
 vec3 before=c;
 float limit=999.;
 vec3 n,m;
 vec2 seg=cut(ro,rd,n,m);
 bool prism=seg.x<seg.y&&seg.x>.0;
 if(prism){limit=seg.x;c=crown(ro,rd,limit,n);}
 if(rd.y<-.001&&ro.x<5.67){
    float start=max(.01,(-2.292-ro.y)/rd.y);
    vec3 q=ro+rd*start;
    if(length(q.xz)<9.85)for(int i=0;i<55;i++){
       if(start>limit||q.y< -5.545)break;
       float r=pedestal(q);
       if(r<.0031){
          limit=start;c=brass(q,rd);break;
       }
       start+=max(.0021,r*.828);q=ro+rd*start;
    }
 }
 if(t<62.)lampBody(ro,rd,c,limit);
 if(t>=61.){
    float land=(-3.82-ro.y)/min(rd.y,-.00001);
    vec3 p0=ro+rd*land;
    vec2 rel=p0.xz-vec2(10.65,.16+1.177*1.187);
    float r=length(rel);
    float rim=S(5.37,5.544,r);
    float loss=1.-S(5.72,5.95,r);
    float a=loss*ease(61.01,61.65);
    if(land<limit||t>65.){
       float open=ease(64.81,67.57);
       vec3 basin=textureLod(tex,uv,.0).rgb;
       vec3 raw=basin*(1.-.84*rim);
       raw+=amber*(ga((r-5.671)*41.)*.21+ga((r-5.855)*18.)*.064);
       c=mix(c,mix(raw,basin,open),max(a,open));
       if(loss>.7)limit=land;
    }
 }
 if(lamp>.0001){
    vec3 white=vec3(1.29,1.12,.96);
    vec3 beam=shaft(ro,rd,slit,A,.044,limit,white*1.92);
    beam+=edgeflash(ro,rd,slit,.63)+edgeflash(ro,rd,A,.75)+edgeflash(ro,rd,vec3(1.77,0.,0.),.78);
    float rise=ease(58.81,60.51);
    vec2 landed=(ro+rd*limit).xz;
    float receiving=1.;
    if(t>63.2 && limit<41.)receiving=1.-S(-.125,.374,kilnPhase(landed,t,dust));
    for(int i=0;i<29;i++){
       float v=(float(i)+.5)/29.;
       float index=1.501+.108*v;
       vec3 B=transfer(index);
       vec3 outRay=outlet(index,B);
       vec3 hit=B+outRay*(-3.82-B.y)/outRay.y;
       vec3 w=spectrum(v)*S(.0,.11,v)*(1.-S(.89,1.,v));
       vec3 tail=shaft(ro,rd,B,hit,.072+.029*v,limit,w*.261);
       beam+=tail*rise*(.31+.69*receiving)*(.322+.373*S(1.1,4.2,ro.x))*(1.-.895*S(4.67,8.71,ro.x));
       vec3 cell=ro+rd*limit;
       float d=length((cell.xz-hit.xz)*vec2(1.,1.91));
       if(d<1.87){
          float det=fb(vec3(cell.xz*73.,.431));
          float gleam=sat(dot(c,vec3(3.42,4.619,3.51)));
          float fire=sat((c.r-c.b)*1.8);
          float fluence=(.086+.484*det+2.982*gleam)*(.664*ga(3.91*d)+.072*ga(d*1.667));
          beam+=w*fluence*rise*(1.-fire)*receiving;
       }
    }
    float ash=.34+.66*ease(58.8,61.);
    c+=beam*lamp;
    c+=vec3(1.21,.52,.214)*lamp*ga((t-65.494)*1.43)*ga((uv.x-.645)*4.1)*ga((uv.y-.534)*6.3)*.113;
 }
 c=mix(before,c,appear);
 frag=vec4(c,1.);
}

