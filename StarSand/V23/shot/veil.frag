uniform mat3 view;
uniform vec3 eye,home;
uniform float fl,radius0;
uniform vec2 axisShift;
vec3 onward(vec2 p){return normalize(transpose(view)*vec3(p-axisShift,fl));}

vec3 disc(vec2 p){
 vec3 ray=onward(p);
 float distance0=length(eye);
 vec3 solar=normalize(-eye);
 vec3 a0=view*ray;
 vec3 toSun=view*solar;
 vec2 q=(a0.xy-toSun.xy)*fl;
 float epoch=(t-21.)*.64;
 vec3 basis=ray;
 basis.xz=R(-epoch*.057)*basis.xz;
 vec2 u=vec2(atan(basis.x,basis.z),asin(basis.y))+vec2(.193,.07);
 vec3 deep=basis*2.18+vec3(3.25,3.,-1.);
 vec3 cloud=deep+V(deep*1.83)*.37+.17*V(deep*4.87);
 float dusty=fb(cloud*1.93);
 float spray=fb(cloud*7.28+.61*V(cloud*6.));
 float galaxy=ga((u.y+.46*u.x+.179+.37*(dusty-.52))*3.);
 vec3 backdrop=vec3(.0007,.0017,.0051)+vec3(.012,.031,.063)*galaxy;
 backdrop+=skyStars(u*.892+vec2(.234,.112))*(.077+.34*dusty+.12*galaxy);
 backdrop+=galaxy*mix(vec3(.029,.114,.283),vec3(.246,.123,.074),S(.28,.76,dusty))*pow(max(0.,dusty-.222)*2.41,3.2)*sq(spray);
 backdrop*=.68+.75*spray;
 float angular=length(ray-solar)*fl;
 float tw=fb(vec3(normalize(q+vec2(.0001,.0))*14.,.23*epoch));
 float halo=exp(-angular*4.06);
 vec3 light=vec3(1.18,.63,.251);
 vec3 star=vec3(3.91,2.83,1.61)*(1.-S(.018,.0208,angular));
 star+=light*(.00271+.0026*tw*tw)*halo/(.000069+dot(q,q));
 star+=vec3(1.17,.879,.469)*ga(angular*23.);
 star+=light*.288*ga(q.y*246.)*exp(-abs(q.x)*10.74);
 star+=light*.025*exp(-abs(q.y)*49.-abs(q.x)*3.1);
 float viewTr=1.;
 vec3 appearance=vec3(0.);
 star*=S(.1,.54,toSun.z);
 float coreTr=1.;
 float jitter=.08+.84*h(gl_FragCoord.xy+121.*fract(t*15.137));

 float size=.403;
 float hd=abs(ray.y)<.000001?.00001:ray.y;
 float a1=(-size-eye.y)/hd, a2=(size-eye.y)/hd;
 float start=max(.00001,min(a1,a2));
 float finish=min(max(a1,a2),distance0+5.5);
 if(start<finish){
    int steps=66;
    float stepSize=(finish-start)/float(steps);
    for(int i=0;i<steps;i++){
      float dst=start+(float(i)+jitter)*stepSize;
      vec3 pos=eye+ray*dst;
      float r=length(pos.xz);
      if(dst<.0001||r>5.45||r<.135)continue;
      float th=atan(pos.z,pos.x);
      float swept=epoch*(.56*pow(r+.15,-1.15)-.181);
      float phi=th-swept;
      vec2 d=vec2(cos(phi),sin(phi));
      float a=log(r+.52);
      float arm=phi+3.32*a;
      vec2 cyl=vec2(cos(arm),sin(arm));
      vec3 pool=vec3(d*(.51+r*.91),r*7.9+pos.y*2.3);
      float coarse=N(pool+2.41);
      float knurl=N(2.18*pool+.41*coarse);
      float fuzz=N(5.27*pool+.59*knurl+coarse);
      float lane=a+.0055*coarse+.009*sin(arm*2.)+.003*knurl;
      float ridge=N2(vec2(251.*lane,29.9));
      float needle=N2(vec2(872.*lane+knurl*.174,43.));
      float arms=pow(.5+.5*cos(3.*arm+.81*coarse),3.);
      float open=1.-.818*ga((lane-1.066)*28.)-.819*ga((lane-1.395)*46.)-.91*ga((lane-1.566)*34.);
      float fold=.023*(coarse-.5)+.014*knurl+.017*r*sin(th+1.29+.049*epoch);
      float thick=.017+.0138*r+.021*arms;
      float z=(pos.y-fold)/thick;
      float coreDust=ga(z*1.18);
      float wisps=ga(z*.49);
      float features=(.14+.94*coarse+.16*knurl)*(.055+1.45*ridge*ridge+needle*.37)*(.36+1.13*fuzz);
      float rim=(1.-S(3.86,5.44,r))*S(.285,.68,r);
      float density=features*rim*open*(coreDust*1.41+.079*wisps)*(.57+.62*arms);
      float channel=S(.184,.69,abs(r-2.499)+.067*knurl);
      density*=channel;
      float alphaCell=1.-exp(-density*stepSize*8.81);
      float intensity=(.074+9.31/pow(.51+r,2.75))*(.36+arms*.88+sq(ridge)*.83+.39*needle)*(.15+.96*sq(fuzz)+.59*coarse);
      float facing=S(-.28,1.14,z);
      float gas=ga(z*.7);
      float wall=(.22+.43*facing+.23*gas)*(1.-.74*coreDust);
      vec3 dustcol=mix(vec3(1.48,.515,.142),vec3(1.53,.973,.547),S(.66,5.29,intensity));
      dustcol=mix(dustcol,vec3(.21,.411,.857),S(2.24,4.96,r)*(.39+.79*coarse));
      float breakage=N2(vec2(2112.*lane,knurl*24.+2.4*d.y)); 
      vec3 glow=dustcol*intensity*wall*(.40+1.5*breakage*breakage);
      glow+=vec3(1.3,.844,.415)*pow(breakage,8.)*.75*needle;
      glow+=vec3(.54,.356,.22)*(.19+1.92*ridge*ridge)*(.23+needle)*S(.41,.94,fuzz)*S(-.45,.71,z)*(.14+arms);
      glow*=.39+.48*facing;
      float graze=(1.-S(.03,.269,abs(ray.y)))*ease(22.,25.2);
      glow*=mix(vec3(1.),vec3(.119,.194,.342),graze);
      glow+=vec3(.197,.081,.023)*graze*sq(coarse)*S(-.1,.78,dot(ray,solar));
      appearance+=viewTr*glow*alphaCell;
      viewTr*=1.-alphaCell;
      if(dst<distance0)coreTr=viewTr;
      if(viewTr<.008)break;
    }
 }
 vec3 cloudPos=ray*6.75+vec3(.69,.0,(t-16.)*1.47);
 float passing=fb(cloudPos*1.317+1.2*V(cloudPos*1.17));
 float veil=ga((t-17.58)*.84)*S(.28,.74,passing)*(.27+.91*spray);
 vec3 fog=mix(vec3(.018,.034,.074),vec3(.176,.089,.048),S(-.2,.38,dot(p,vec2(.59,.8))));
 vec3 c=fog*veil+appearance+backdrop*viewTr+star*min(1.,.173+coreTr)*(.28+.72*ease(15.3,18.91));
 c+=vec3(1.02,.552,.219)*halo*.061*(.39+1.21*tw*tw);
 c+=vec3(.13,.23,.38)*galaxy*.019;
 return c;
}
void main(){frag=vec4(disc(fixuv(uv)),1.);}

