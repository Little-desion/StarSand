//BANK
uniform sampler2D coastDepth,coastImage;
uniform sampler2D grainMap,nrm,dunes,pore;
const vec3 pivot=vec3(8.7,0.,27.306);
const vec3 L=vec3(-.821,.407,.424);
const vec3 warm=vec3(1.61,.832,.263);
const vec3 cold=vec3(.287,.542,1.);
float show;
vec2 disk2(vec2 p){
 float a=atan(p.y,p.x);
 return vec2(a,length(p));
}
vec3 lights(vec3 d){
 vec2 u=vec2(atan(d.x,d.z)/TAU+.432,asin(clamp(d.y,-.997,.997))/PI+.544);
 vec3 hd=textureLod(skyMap,u,3.5).rgb;
 vec3 c=min(hd*.062,vec3(2.3,1.71,1.113));
 c+=vec3(.087,.164,.324)*S(-.21,.14,d.y);
 float a=atan(d.x,d.z);
 float beam=ga((a+1.91)*5.6)+ga((a+2.86)*11.57)+ga((a+.972)*17.);
 float edge=ga((a-2.15)*5.67)+ga((a-1.09)*28.)+.252*ga((a-.703)*21.);
 c+=vec3(1.336,.724,.346)*beam*3.57+cold*edge*2.9;
 c+=warm*(.16*ga((d.y+.113)*55.)+.124*ga((d.y-.544)*42.));
 c+=vec3(1.,.726,.419)*13.*pow(max(.0,dot(d,L)),68.);
 return c;
}
vec3 studio(vec3 ro,vec3 rd){
 vec2 p=rd.xy/max(.071,rd.z);
 vec3 c=vec3(.003,.009,.023)+vec3(.019,.047,.118)*exp(-abs(rd.y+.189)*7.);
 float x=atan(rd.x,rd.z),y=rd.y;
 vec2 sky=vec2(x+.2*y,y-.16*x);
 float g=fb2(sky*2.71+.385*fb2(sky*7.34));
 float gal=ga((sky.y-.117+.117*g)*3.7);
 c+=gal*mix(cold*.081,warm*.025,S(.33,.679,g))*pow(g*1.29,3.1);
 c+=skyStars(vec2(x*1.23+.125,y*1.23))*(.216+.23*g)*S(-.074,.183,y);
 for(int i=0;i<3;i++){
    float j=float(i);
    float az=x+ro.x*.003*(1.+j);
    float ridge=-.193+.035*j+.151*(fb2(vec2(az*4.3,j*17.41))-.26)+.023*fb2(vec2(az*26.,j*.6));
    vec3 hill=mix(vec3(.0035,.008,.018),vec3(.029,.058,.113),.37*j);
    c=mix(c,hill*(.53+.63*g),1.-S(ridge-.023,ridge+.023,y));
 }
 for(int i=0;i<3;i++){
    float j=float(i);
    vec2 st=vec2((x+ro.x*.008+j*.317)*16.,(y+.153+.068*j)*21.);
    vec2 id=floor(st);
    vec2 v=fract(st)-.5;
    float q=h(id+j*37.1);
    v+=vec2(h(id+11.)-.5,h(id+37.)-.5)*.56;
    float radius=(.09+.18*q);
    float orb=length(v)/radius;
    float lit=(1.-S(.74,1.03,orb))*(.48+.46*orb)+.11*ga(orb*.43);
    float view=ga((y+.067+.053*j)*19.)*S(.49,.91,q);
    c+=mix(vec3(.31,.64,.98),vec3(1.3,.657,.244),h(id+17.8))*lit*view*.42;
 }
 float dark=S(50.21,56.28,t);
 vec3 ocean=rd;
 ocean.xz=R(-.67)*ocean.xz; ocean.xy=R(-.167)*ocean.xy;
 ocean.y+=.055*ocean.x+.022;
 float dusk=ease(47.978,48.53);
 vec3 look=rd;
 look.xz=R(-.67*(1.-dusk))*look.xz;look.xy=R(-.167*(1.-dusk))*look.xy;
 look.y+=(.055*look.x+.022)*(1.-dusk);
 vec3 horizonColor=horizon(normalize(look))*mix(vec3(1.),vec3(.73,.477,.33),ease(48.29,51.68));
 c=mix(horizonColor,c,dark);
 c+=ga((x+.527)*3.1)*ease(48.,52.)*ga((y-.021)*4.56)*vec3(.83,.265,.068)*(.99-.84*dark);
 if(rd.y<-.001 && ro.y> -4.){
    vec3 table=ro+rd*(-4.07-ro.y)/rd.y;
    float r=length(table.xz);
    vec2 u=table.xz*vec2(1.63,.242);
    float wood=fb2(u+.5*fb2(u*3.));
    float grain=fb2(u*vec2(21.,3.)+2.7*wood);
    vec3 gloss=vec3(.041,.013,.006)*(.1+1.4*sq(wood)+.31*grain);
    // Etched latitude circles and radial ticks on the dark desk.
    vec2 sky=table.xz-vec2(8.34,-2.55);
    float rad=length(sky);
    float az=atan(sky.x,sky.y);
    float weight=1.-S(8.,21.,rad);
    float ring=ga((rad-5.42)*25.)+ga((rad-5.67)*91.)+ga((rad-8.6)*52.)+.47*ga(sin(3.12*rad)*19.);
    float marks=ga((rad-5.79)*9.)*S(.41,.93,cos(az*228.));
    marks+=.72*ga(sin(az*12.)*rad*16.);
    gloss+=vec3(.236,.117,.043)*(ring+marks)*weight*(.34+.93*grain);
    gloss+=lights(reflect(rd,normalize(vec3(.04*(grain-.5),1.,.012*(wood-.5)))))*(.009+.039*pow(1.+rd.y,4.));
    gloss+=warm*ga((table.x+5.4)*.32)*exp(-.083*r)*.206;
    c=mix(c,gloss*(.041+.959*S(5.4,8.46,r)),show*(1.-S(19.,68.,r)));
 }
 return c;
}
float box(vec2 p,vec2 b){vec2 v=abs(p)-b;return length(max(v,0.))+min(.0,max(v.x,v.y));}
float rad(float y){
 y=abs(y-5.);
 float a=sqrt(max(.0,1.-sq((y-4.93)/3.73)))*4.4;
 float b=.166+.146*y+.602*y*y-.078*y*y*y;
 return mix(b,a,S(1.72,2.68,y));
}
vec2 scene(vec3 q){
 float x=length(q.xz);
 float y=abs(q.y-5.);
 float d=box(vec2(x,y-8.47),vec2(5.82,.34))-.107;
 d=min(d,box(vec2(x,y-8.05),vec2(5.42,.132))-.066);
 d=min(d,box(vec2(x,y-7.76),vec2(4.43,.19))-.09);
 d=min(d,length(vec2(x-5.777,y-8.457))-.214);
 d=min(d,length(vec2(x-5.28,y-8.136))-.191);
 d=min(d,length(vec2(x-3.248,y-7.595))-.18);
 float a=atan(q.x,q.z);
 float angle=mod(a-.382+PI/4.,PI/2.)-PI/4.;
 float dx=length(vec2(sin(angle)*x,cos(angle)*x-5.14));
 float radius=.162+.035*sq(y/7.774);
 radius+=.083*ga((y-5.89)*1.73)+.098*ga((y-7.45)*5.31)+.027*ga((y-3.98)*9.1);
 float stem=box(vec2(dx,y),vec2(radius,7.91));
 stem=min(stem,box(vec2(dx,y-7.77),vec2(.459,.256))-.051);
 stem=min(stem,box(vec2(dx,y-6.99),vec2(.273,.48))-.065);
 stem=min(stem,length(vec2(dx,y-6.31))-.365);
 stem=min(stem,length(vec2(dx,y-7.38))-.417);
 stem=min(stem,length(vec2(dx-.236,y-5.831))-.051);
 stem=min(stem,length(vec2(dx-.216,y-4.071))-.043);

 float result=min(stem,d);
 return vec2(result,stem<d?2.:1.);
}
vec3 grad(vec3 q){
 vec2 e=vec2(.002,.0);
 return normalize(vec3(scene(q+e.xyy).x-scene(q-e.xyy).x,scene(q+e.yxy).x-scene(q-e.yxy).x,scene(q+e.yyx).x-scene(q-e.yyx).x));
}
vec3 brass(vec3 q,vec3 rd,float mode){
 vec3 n=grad(q);
 float az=atan(q.x,q.z);
 float hgt=abs(q.y-5.);
 float r=length(q.xz);
 float tick=S(.6,.94,cos(az*168.))*ga((hgt-8.598)*19.);
 float band=ga((hgt-8.666)*83.)+ga((hgt-8.424)*63.)+.65*ga((hgt-8.14)*97.);
 float etch=ga((r-5.68)*69.)+.97*ga((r-5.46)*58.)+.79*ga((r-4.94)*46.);
 float detail=mode<1.5?min(1.,band+tick+etch):.82*ga((hgt-7.09)*34.)+.78*ga((hgt-6.956)*61.)+.56*ga((hgt-5.874)*71.);
 vec3 w=vec3(q.xz*4.,q.y*56.);
 float patina=fb(q*5.87)+.225*fb(w*2.);
 vec3 axis=normalize(n+.009*V(w*11.)+.019*V(w*3.2)+.016*V(q*6.3));
 vec3 ref=reflect(rd,axis);
 vec3 f=lights(ref);
 float l=sat(dot(n,L));
 float rim=pow(1.-sat(-dot(n,rd)),3.4);
 vec3 color=mix(vec3(.091,.028,.007),vec3(.821,.421,.141),S(.27,.804,patina));
 vec3 sheen=mix(color,vec3(.995,.864,.712),rim*.84);
 vec3 c=color*(.027+.35*l)+sheen*(.003+f*.804);
 c+=warm*(.22+.62*l)*pow(max(.0,dot(ref,vec3(-.713,.035,-.7))),31.);
 c*=.76+.243*N(w*17.);
 c*=1.-.862*detail;
 return c;
}
float height(vec2 u){
 float x=length(u);
 return max(-1.34,.274-.569*sqrt(.0001+dot(u,u))+.011*fb2(u*19.14)+.004*fb2(u*61.9)+.039*sin(2.12*u.x-2.5*u.y)*sqrt(x));
}
float topSand(vec3 q){
 float e=rad(q.y);
 return max( length(q.xz)-max(.043,e-.077),max(5.04-q.y,q.y-10.49+.14*sin(3.3*length(q.xz))+.044*(t-52.)));
}
vec3 mineral(vec3 q,vec3 n,vec3 rd,float z,bool top){
 vec2 uv1=q.xz+q.y*vec2(.23,-.45);
 float m=clamp(log2(z*1.21),.0,5.);
 vec3 grains=textureLod(grainMap,uv1*1.44,m-.33).rgb;
 vec3 normal=textureLod(nrm,uv1*1.44,m-.33).xzy-.5;
 float crystal=N2(702.*uv1)*.53+.47*N2(351.*uv1);
 vec3 ripple=V(q*162.);
 vec3 face=normalize(n+.89*normal+.25*ripple);
 float edge=sat(dot(face,L));
 float spec=pow(max(.0,dot(reflect(rd,face),L)),21.);
 float glow=fb2(uv1*8.16);
 float fine=fb2(uv1*31.);
 float warmth=.57+1.72*glow*glow+.284*crystal;
 float caustic=ga((length(q.xz)-2.66-.12*sin(6.*q.y))*12.);
 vec3 dust=pow(grains,vec3(2.11))*vec3(1.44,.904,.582);
 vec3 mat=dust*(vec3(.092,.094,.144)*warmth+warm*(.029+.61*edge+.046*crystal));
 mat+=warm*(.014+.079*edge)*(.56+crystal)+spec*warm*.75;
 float glint=pow(max(.0,ripple.y*1.131+.56),11.);
 mat+=vec3(1.,.641,.363)*glint*(.19+.69*edge)*(.16+.61*fine);
 mat+=vec3(.82,.419,.114)*(.014+.049*caustic)*glow;
 if(top)mat*=mix(vec3(.87,.92,1.),vec3(1.87,1.26,.991),edge);
 return mat*(1.-.638*exp(-length(q.xz)*5.1))*(top?1.:mix(.142,1.,S(1.05,4.4,length(q.xz))))+vec3(.015,.007,.005);
}
void main(){
 vec3 rd=cameraRay(uv);
 vec3 ro=eye-pivot;
 show=ease(51.8,54.47);
 float change=ease(49.179,49.752);
 vec3 back=studio(ro,rd);
 float closest=4000.;
 vec3 color=back;
 bool under=false;
 if(t>52.33){
    float z=max(.016,length(ro-vec3(0.,5.,0.))-11.2);
    for(int i=0;i<116;i++){
        vec3 p=ro+rd*z;
        vec2 f=scene(p);
        if(f.x<.0025){
            color=mix(color,brass(p,rd,f.y),S(52.33,53.17,t));
            closest=z;break;
        }
        z+=max(.0023,f.x*.89);
        if(z>52.)break;
    }
 }
 float y0=5.;
 if(t>52.61 && (rd.y<.68||ro.y<.81)){
    float z=max(.004,(ro.y-.76)/max(.002,-rd.y));
    for(int i=0;i<86;i++){
        vec3 q=ro+rd*z;
        if(z>closest || q.y< -1.461 ||z>52.)break;
        float s=q.y-height(q.xz);
        if(s<.0021){
            // The occluder only fills tiny gaps beneath the grains within the lower bulb.
            if(length(q.xz)<3.607){
                vec2 e=vec2(.0091,.0);
                vec3 n=normalize(vec3(height(q.xz-e)-height(q.xz+e),.0182,height(q.xz-e.yx)-height(q.xz+e.yx)));
                color=vec3(.018,.009,.006);
                closest=z;
                under=true;
            }
            break;
        }
        z+=max(.0018,s*.726);
    }
 }
 if(t<59.2){
    vec4 bed=textureLod(coastDepth,uv,0.);
    float z=bed.a/11.8*length(vec3(fixuv(uv),fl))/fl;
    if(bed.a<800. && z<closest){
        vec3 g=bed.rgb;
        if(t<52.76)g=mix(textureLod(coastImage,uv,0.).rgb,g,ease(51.73,52.72));
        vec3 at=ro+rd*z;
        float s=1.-ease(58.66,59.16);
        float through=S(-.02,1.4,at.y);
        float shade= .143+.857*S(-1.431,.873,at.y);
        g*=mix(vec3(1.),vec3(.673,.609,.619)*shade,ease(51.68,55.12));
        g+=ease(52.7,55.41)*vec3(.018,.009,.004)*(.166+.834*shade);
        g+=vec3(.054,.023,.006)*S(1.,3.,at.y);
        color=mix(color,g,s);
        closest=z;
    }
 }
 if(t>51.74 && rd.y>.0){
    float z=max(.005,(5.-ro.y)/rd.y);
    for(int i=0;i<95;i++){
       vec3 q=ro+rd*z;
       if(z>=closest||z>53.||q.y>10.62)break;
       float hit=topSand(q);
       if(hit<.0031){
          vec3 n=normalize(vec3(q.x,-length(q.xz)*(rad(q.y+.01)-rad(q.y-.01))*50.,q.z));
          if(q.y>10.177)n=vec3(.0,1.,.0);
          vec3 fill=mineral(q,n,rd,z,true);
          color=mix(color,fill,show);closest=z;
          break;
       }
       z+=max(.0029,.385*hit);
    }
 }
 if(t>53.15){
    float z=max(.007,length(ro-vec3(.0,5.,.0))-9.54);
    for(int i=0;i<109;i++){
       vec3 q=ro+rd*z;
       if(z>closest || z>48.)break;
       float outside=abs(q.y-5.)-7.811;
       float d=max(length(q.xz)-rad(q.y),outside);
       if(d<.0028){
          float slope=(rad(q.y+.018)-rad(q.y-.018))/.036;
          vec2 a=normalize(q.xz);
          vec3 n=normalize(vec3(a.x,-slope,a.y));
          float cosi=sat(abs(dot(n,rd)));
          float fres=.049+.93*pow(1.-cosi,3.);
          vec3 env=lights(reflect(rd,n));
          vec3 rim=vec3(.198,.414,.724)*ga((cosi-.192)*11.);
          vec3 c=color*(1.-fres*.89)*vec3(.936,.951,1.021)+env*fres*.767+rim*.63;
          float lines=ga((cosi-.05)*77.)+.33*ga((cosi-.299)*53.);
          float env0=atan(n.x,n.z);
          c+=vec3(.42,.711,.94)*ga((env0+2.59-.048*n.y)*55.)*(.71-.61*n.y)*.49;
          c+=vec3(.86,.55,.21)*ga((env0-2.49+.027*n.y)*73.)*(.19+.68*n.y*n.y);
          c*=.967-.062*pow(1.-cosi,2.);
          c+=.009*V(q*8.).z;
          c+=vec3(.461,.598,.75)*lines*.75;
          color=mix(color,c,ease(53.37,53.96));
          closest=mix(closest,z,ease(53.37,53.96));
          break;
       }
       z+=max(.0023,d*.432);
    }
 }
 frag=vec4(color,closest);
}






