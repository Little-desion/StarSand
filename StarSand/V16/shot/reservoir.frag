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
 float heat=ga((r-3.27)*12.);
 vec3 normal=normalize(vec3(.091*n+.046*s,1.,.071*n+.024*s)+vec3(p.x,.0,p.y)*(.007*ripples+.012*(boil-.5))+.089*V(vec3(b0*3.,.39*t))+.27*vec3(noise0-.51,.0,noise1-.504)-.408*vec3(p.x,0,p.y)*g);
 vec3 ref=reflect(dir,normal);
 vec3 refl=reflected(ref,vec3(p.x,.54,p.y+14.),.077);
 vec3 b=HONEY*(.067+.51*n*n);
 b+=reflected(vec3(ref.x,-ref.y,ref.z),vec3(0.),.127)*vec3(.689,.31,.17);
 float impact=ga((r-(t-80.28)*1.66)*8.);
 float meltLight=.91*ga((d-.1)*4.4)+4.*ga((d-.036)*54.);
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
 c*=.568+.432*S(-.14,.029,d-.013*n);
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
          for(int i=0;i<6;i++){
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
