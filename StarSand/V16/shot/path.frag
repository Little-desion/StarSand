uniform sampler2D floorImage;
void main(){
    vec3 d=cameraRay(uv);
    float z=363.;
    vec3 c=vec3(.0014,.006,.017);
    float y=d.y;
    vec2 p=fixuv(uv);
    float high=ease(101.,104.1);
    if(d.y<-.001){
       z=-eye.y/d.y;
       vec3 q=eye+z*d;
       vec3 r=reflect(d,vec3(0,1,0));
       vec3 c0=fab(q.xz/1280.+vec2(0.,.43),d,r,t);
       float stage=max(ease(94.23,95.71),S(70.,371.,z)*ease(94.11,94.66));
       float v=abs(d.y);
       float fres=.273+.727*pow(1.-v,3.2);
       float occ0=visibility(q);
       float grit=N2(q.xz*118.);
       vec2 l=q.xz*vec2(1.88,.283);
       float groove=wireGrid(l,.006);
       vec3 alloy=mix(SMOKE,vec3(.021,.043,.077),.81*occ0)*(.688+.32*grit);
       float stone=fb2(q.xz*3.86+.57*grit);
       float delta=ga((fract(.5+q.x*.47)-.5)*8.4);
       float contact=exp(-(.81+.39*grit)*abs(q.x));
       float late=S(42.166,51.2,q.z);
       float pulse=blaze(q.z);
       vec2 disp=.00153*V(q*12.).xz;
       vec3 scene=textureLod(floorImage,uv+disp,mix(1.26,2.06,v)+.418*grit).rgb;
       vec3 floorColor=alloy*(.217+.78*stone)+.027*groove*ICE*(1.-.51*stone);
       floorColor+=.296*scene*fres;
       floorColor+=mix(CU,ICE,late)*.128*exp(-2.*abs(q.x));
       floorColor+=mix(SUN,OCEAN,late)*pulse*contact*.12;
       float indent=ga(q.x*(18.+2.*stone));
       floorColor+=mix(SUN,OCEAN,late)*indent*(.319+.67*pulse);
       float gap=ga((fract(q.x/5.432+.5)-.5)*4.14);
       floorColor+=late*gap*OCEAN*.044*(.21+activity(q));
       floorColor+=late*OCEAN*ga((fract(q.x/5.432+.5)-.5)*57.)*.038;
       c=mix(c0,haze(floorColor,q,d,z),stage);
       float beam=ga((q.z+18.-(t-94.695)*32.)*.172)*ease(94.27,94.74);
       c+=vec3(1.1,.492,.12)*beam*(.386+.662*groove)*(.168+.93*exp(-abs(q.x)*.31));
       c+=PALE*ga((q.x-.11*sin(.7*q.z))*6.)*ga((q.z-clock0())*.653)*ease(102.3,103.3);
       
    }else{
       c=haze(c,vec3(0.),d,z);
       vec3 p0=eye+d*max(.1,(17.8-eye.y)/max(.01,d.y));
       float lines=ga((fract((p0.x+.1)*.103)-.5)*38.);
       float cells=ga((fract(p0.z*.076)-.5)*1.31);
       vec2 cell=vec2(p0.x*.103,p0.z*.076);
       float grid=wireGrid(cell,.016);
       float highbay=S(98.56,103.86,t)*(1.-ease(106.62,107.61));
       vec3 lateSky=vec3(.006,.012,.029)*(.413+.679*N2(p0.xz*.134));
       lateSky+=OCEAN*(.683*lines*cells+.031*grid);
       float range=max(1.,length(p0-eye));
       c=mix(c,haze(lateSky,p0,d,range*.449),.96*highbay*S(.028,.213,d.y));
       float cool=ga((d.y-.244)*6.)*(.47+.4*sin(12.13*d.x));
       c+=OCEAN*.032*cool;
    }
    frag=vec4(c,z*fl/length(vec3(p,fl)));
}
