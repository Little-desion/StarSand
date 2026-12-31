// Volumetric rotating dust disk. Sample equal-height slabs front to back.
uniform vec2 core;
uniform vec4 observer;
vec3 disc(vec2 p){
 float alpha=observer.x;
 float roll=observer.y;
 float distance0=observer.z;
 float f=observer.w;
 float ca=cos(alpha),sa=sin(alpha);
 vec2 q=R(-roll)*(p-core);
 vec3 eye=vec3(0.,sa,-ca)*distance0;
 vec3 ray=normalize(vec3(q.x,q.y*ca-f*sa,q.y*sa+f*ca));
 float epoch=t-21.;
 vec3 basis=ray;
 basis.xz=R(-epoch*.057)*basis.xz;
 vec2 u=basis.xy+vec2(.193,.07);
 vec3 deep=basis*2.18+vec3(3.25,3.,-1.);
 vec3 cloud=deep+V(deep*1.83)*.37+.17*V(deep*4.87);
 float dusty=fb(cloud*1.93);
 float spray=fb(cloud*7.28+.61*V(cloud*6.));
 float galaxy=ga((u.y+.46*u.x+.179+.37*(dusty-.52))*3.);
 vec3 backdrop=vec3(.0007,.0017,.0051)+vec3(.012,.031,.063)*galaxy;
 backdrop+=skyStars(u*.892+vec2(.234,.112))*(.077+.34*dusty+.12*galaxy);
 backdrop+=galaxy*mix(vec3(.029,.114,.283),vec3(.246,.123,.074),S(.28,.76,dusty))*pow(max(0.,dusty-.222)*2.41,3.2)*sq(spray);
 backdrop*=.68+.75*spray;
 float angular=length(q);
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
 float coreTr=1.;
 float jitter=h(gl_FragCoord.xy+121.*fract(t*15.137));
 if(ray.y<-.002 && q.y<sa*(f+.137)/ca){
    float size=.381;
    float stepSize=(2.*size/48.)/(-ray.y);
    float start=(eye.y-size)/(-ray.y);
    for(int i=0;i<48;i++){
      float dst=start+(float(i)+jitter)*stepSize;
      vec3 pos=eye+ray*dst;
      float r=length(pos.xz);
      if(dst<.012||r>5.45||r<.135)continue;
      float th=atan(pos.z,pos.x);
      float swept=epoch*(.56*pow(r+.15,-1.15)+.022);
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
      float open=1.-.924*ga((lane-1.066)*28.)-.819*ga((lane-1.395)*46.)-.91*ga((lane-1.566)*34.);
      float fold=.026*(coarse-.5)+.009*knurl+.028*r*sin(arm*.0+th+.074*epoch);
      float thick=.029+.020*r+.028*arms;
      float z=(pos.y-fold)/thick;
      float coreDust=ga(z*1.18);
      float wisps=ga(z*.49);
      float features=(.14+.94*coarse+.16*knurl)*(.055+1.45*ridge*ridge+needle*.37)*(.36+1.13*fuzz);
      float rim=(1.-S(3.86,5.44,r))*S(.285,.68,r);
      float density=features*rim*open*(coreDust*1.41+.079*wisps)*(.57+.62*arms);
      float alphaCell=1.-exp(-density*stepSize*8.2);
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
      appearance+=viewTr*glow*alphaCell;
      viewTr*=1.-alphaCell;
      if(dst<distance0)coreTr=viewTr;
      if(viewTr<.008)break;
    }
 }
 vec3 c=appearance+backdrop*viewTr+star*min(1.,.48+coreTr)*(.28+.72*ease(15.3,18.91));
 c+=vec3(1.02,.552,.219)*halo*.061*(.39+1.21*tw*tw);
 c+=vec3(.13,.23,.38)*ga((q.y-.079)*2.1)*galaxy*.045;
 return c;
}
void main(){frag=vec4(disc(fixuv(uv)),1.);}

