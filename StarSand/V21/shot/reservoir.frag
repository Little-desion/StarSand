vec3 melt(vec2 p,vec3 dir){
 float r=length(p);
 float a=atan(p.x,p.y);
 float s=sin(a*2.+r*4.-t*1.37);
 float n=fb2(vec2(s,r*.933)+vec2(.14,.19)*t);
 vec2 b0=R(.52*t-.79*r+.27*n)*p;
 float noise0=fb2(b0*3.63+1.65*fb2(b0*1.72-.48*t)+.36*t);
 float noise1=fb2(b0*1.23+.46*noise0);
 float ripples=sin(r*32.32+8.61*n+.32*sin(6.*a)-5.2*t+2.*a+2.51*noise1);
 ripples*=.32+.68*ga((r-1.94*(t-80.26))*2.417);
 float front=ease(80.41,82.78);
 float d=r-mix(.071,1.218,front);
 float motion=(r-.013*pow(1.+s,3.)+.11*n-.005*t)*.97;
 float boil=N2(vec2(motion*192.,a*31.));
 float g=ga((r-1.24)*6.)*front;
 float impactLine=r-(t-80.42)*2.23;
 float wave0=sin(28.7*impactLine+1.147*n+.651*noise1)*ga(impactLine*.964)*ease(80.42,80.68);
 float wave1=sin(43.1*d-7.13*t+.993*noise0)*ga(1.924*d)*front;
 float edgeFilm=fb2(b0*9.54+vec2(-.14,.51)*t+.639*noise1);
 float curl=fb2(b0*23.18+.48*edgeFilm+.4*noise0);
 float vein=ga((noise0*.81+.42*noise1+.192*edgeFilm+.114*curl-.716)*77.);
 ripples+=2.6*wave0+1.8*wave1;
 float heat=ga((r-3.27)*12.);
 vec3 normal=normalize(vec3(.091*n+.046*s,1.,.071*n+.024*s)+vec3(p.x,.0,p.y)*(.007*ripples+.012*(boil-.5))+.089*V(vec3(b0*3.,.39*t))+.27*vec3(noise0-.51,.0,noise1-.504)-.408*vec3(p.x,0,p.y)*g);
 normal=normalize(normal+vec3(p.x,0.,p.y)*(.049*wave0+.031*wave1+.039*(edgeFilm-.5))+.019*V(vec3(b0*12.17,t*.68)));
 vec3 ref=reflect(dir,normal);
 vec3 refl=reflected(ref,vec3(p.x,.54,p.y+14.),.077);
 vec3 b=HONEY*(.067+.51*n*n);
 b+=reflected(vec3(ref.x,-ref.y,ref.z),vec3(0.),.127)*vec3(.689,.31,.17);
 float impact=ga((r-(t-80.28)*1.66)*8.);
 float meltLight=.412*ga((d-.091+.023*edgeFilm)*6.31)+1.21*ga((d-.052+.036*noise1)*71.);
 b+=HONEY*(.174*ripples+.17*(boil-.5)+.492*impact+1.06*heat);
 float rim=ga((r-3.16-.017*s)*64.);
 b+=vec3(1.671,.946,.311)*rim;
 vec3 c=mix(b,refl,.454)*(.427+.28*noise0)+HONEY*heat*1.31;
 c+=HONEY*(.61*ga((r-2.81-.44*(noise1-.45))*15.)+.215*abs(ripples))*(.437+.692*boil);
 c+=vec3(1.342,.515,.103)*ga((ref.y-.77)*16.)*(.407+.64*n);
 vec3 axis=reflect(dir,normal);
 vec2 close=p+axis.xz*max(.072,-dot(p,axis.xz)/max(.0001,dot(axis.xz,axis.xz)));
 float mir=1.-S(.056+.962*front,.131+1.248*front,length(close));
 c*=1.-.672*mir*ease(79.,80.21);
 c+=(PALE*.72+HONEY)*meltLight*ease(80.05,80.54);
 float rippleLight=ga((ref.y-.718)*47.)+.371*ga((ref.y-.921)*83.);
 c*=.62+.286*noise1+.18*curl+.073*vein;
 c*=.568+.432*S(-.14,.029,d-.013*n);
 c+=PALE*(.17*vein+.58*rippleLight)*(.141+.937*edgeFilm);
 c+=vec3(1.37,.641,.126)*(.066*sq(wave0)+.24*sq(wave1)+.13*vein+.42*ga((r-3.039+.071*edgeFilm)*87.));
 return c;
}
void main(){
 vec3 rd=cameraRay(uv);
 float d=114.;
 vec3 c=vec3(.023,.053,.104)*(1.+.81*rd.y);
 c+=.26*CYAN*ga(rd.y-.33);
 float k=dot(rd,normalize(vec3(-.324,.33,.801)));
 c+=mix(CYAN,ICE,pow(sat(k),60.))*1.9*pow(sat(k),25.);
 c+=vec3(.836,.284,.095)*(.52*ga((rd.y-.16)*4.27)+.23*ga((rd.x-.536)*8.));
 epoch=t-67.;
 bool liquid=false;
 if(rd.y<-.001){
    float z=-eye.y/rd.y;
    vec2 p=eye.xz+rd.xz*z;
    vec2 v=p-vec2(0.,14.);
    float furnace=(.536-eye.y)/rd.y;
    vec2 silicon=eye.xz+rd.xz*furnace-vec2(0.,14.);
    if(length(silicon)<3.51&&furnace>.0){
       d=furnace;
       vec2 x0=silicon;
       for(int i=0;i<3;i++){
          float r0=length(silicon);
          float dy=.008*sin(28.7*(r0-(t-80.42)*2.23))*ga((r0-(t-80.42)*2.23)*1.72)*ease(80.42,80.68);
          dy+=.0094*sin(13.*r0+3.11*N2(silicon*2.51+t*.61)-t*5.12)+.006*(N2(silicon*16.1+t*.3)-.5);
          d=furnace+dy/min(-.094,rd.y);
          silicon=x0+rd.xz*(d-furnace);
       }
       c=melt(silicon,rd);
    }else if(p.y<7.261&&t<79.4){
       liquid=true;
       if(z<12.&&rd.y<-.015){
          float r0=(eye.y-.154)/(-rd.y);
          float r1=(eye.y+.154)/(-rd.y);
          z=r0;float low=z;
          for(int i=0;i<31;i++){
              vec3 q=eye+z*rd;float err=q.y-bath(q.xz);
              if(err<.0014)break;
              low=z;z+=max(.005,err*.8/(.29-rd.y));if(z>r1)break;
          }
          for(int i=0;i<10;i++){
             float m=.5*(low+z);
             vec3 q=eye+m*rd;
             if(q.y-bath(q.xz)<.0014)z=m;else low=m;
          }
       }
       p=eye.xz+rd.xz*z;
       c=copper(p,rd);
       vec2 e=vec2(.012,.0);
       vec3 n=normalize(vec3(pool(p-e)-pool(p+e),.024,pool(p-e.yx)-pool(p+e.yx)));
       vec3 r=reflect(rd,n);
       vec3 hit=reflected(r,vec3(p.x,0.,p.y),.074);
       c=mix(c,hit*.349,.56*ease(74.22,75.61));
       c+=HONEY*ease(74.15,75.16)*ga((p.x+.83+.21*sin(p.y*1.4))*14.)*.59;
       d=z;
    }else{
       vec2 tile=p*.474;
       float ch=wireGrid(tile,.0078);
       vec3 r=reflect(rd,vec3(0,1,0));
       c=INK*1.08+reflected(r,vec3(p.x,0.,p.y),.32)*.04+ch*.084*ICE;
       d=z;
    }
 }
 float dist=d*fl/length(vec3(fixuv(uv),fl));
 c=mix(c,airlight(c,eye,rd,d),ease(74.03,75.53));
 gl_FragDepth=1.-.0006/max(.0001,dist);
 frag=vec4(c,dist);
}
