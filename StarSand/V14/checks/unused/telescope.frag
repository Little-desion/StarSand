//BANK
uniform sampler2D satMap,relief;
const vec3 center=vec3(23.42,6.184,31.604);
const vec3 gold=vec3(1.063,.524,.181);
const vec3 azure=vec3(.23,.486,1.);
mat3 body;
uniform vec3 moonPose;
uniform float phaseAngle;
vec3 lunar(vec2 p,float scale){
 float r=length(p);
 float w=clamp(1.14/(scale*res.y),.00051,.047);
 vec3 sky=vec3(.0014,.0022,.0067);
 sky+=skyStars(p*.39)*.083+azure*(.002+.017*sq(fb(vec3(p*.98,1.4))));
 if(r>1.02)return sky;
 vec3 n=vec3(p,sqrt(max(0.,1.-r*r)));
 n.xy=R(-.246+.21*ease(61.48,65.66))*n.xy;
 n.xz=R(-.107-.092*ease(61.42,66.4))*n.xz;
 n.yz=R(.076+.31*ease(62.6,66.8))*n.yz;
 vec2 u=vec2(.5+atan(n.x,n.z)/TAU,.5+asin(clamp(n.y,-1.,1.))/PI);
 float lod=max(.0,log2(669./(res.y*scale)));
 vec3 base=textureLod(satMap,u,lod-.63).rgb;
 vec2 d=vec2(.000175,.0)*exp2(lod*.64);
 float a=textureLod(relief,u-d,lod*.64).r-textureLod(relief,u+d,lod*.64).r;
 float b=textureLod(relief,u-2.*d.yx,lod*.64).r-textureLod(relief,u+2.*d.yx,lod*.64).r;
 float height=textureLod(relief,u,lod*.7).r;
 vec3 tangent=normalize(vec3(n.z,.0,-n.x));
 vec3 bitan=cross(n,tangent);
 vec3 normal=normalize(n+.599*(a*tangent+b*bitan)/exp2(lod*.36));
 vec3 light=normalize(vec3(-cos(phaseAngle),sin(phaseAngle),-.49+.49*ease(60.,65.71)));
 float phase=dot(n,light);
 float diffuse=max(.0,dot(normal,light))*S(-.149,.075,phase);
 vec3 albedo=pow(base,vec3(3.626))*1.971;
 vec3 moon=albedo*(vec3(.052,.061,.091)*(.74+.22*n.z)+vec3(1.937,1.927,1.79)*pow(diffuse,.769)*(.93+.046*height));
 float edgephase=pow(max(.0,phase),3.)*exp(-abs(1.-r)*192.);
 sky+=.003*vec3(.086,.167,.464);
 moon*=mix(vec3(.83,.921,1.14),vec3(.891,.863,.831),ease(62.45,64.91));
 moon+=edgephase*vec3(.326,.321,.286);
 return mix(sky,moon,1.-S(1.-w,1.+.19*w,r));
}
float edge(vec2 v,vec2 b){vec2 p=abs(v)-b;return length(max(p,.0))+min(.0,max(p.x,p.y));}
float barrel(vec3 q){
 float x=length(q.xy);
 float z=q.z;
 float a=atan(q.y,q.x);
 float cap=edge(vec2(x,z-.573),vec2(3.566,.357))-.081;
 float rim=edge(vec2(x-3.05,z-.048),vec2(.661,.208))-.06;
 float grip=edge(vec2(x-3.29,z-.96),vec2(.514,.664))-.101;
 float b=edge(vec2(x,z-3.004),vec2(3.418,2.07))-.16;
 float r=mod(z+.32,1.61)-.805;
 float sleeve=edge(vec2(x,z-14.16),vec2(4.03,9.67))-.183;
 float join=edge(vec2(x,z-4.73),vec2(4.29,.39))-.136;
 float flange=edge(vec2(x,z-18.74),vec2(4.441,.667))-.174;
 float rings=length(vec2(x-3.497,r))-.133;
 float collar=edge(vec2(x,z-10.23),vec2(4.386,.731))-.105;
 float core=min(min(min(cap,rim),min(b,grip)),min(min(sleeve,join),min(flange,collar)));
 core=min(core,max(rings,abs(z-3.32)-1.23));
 vec2 fastener=R(-floor(a*16./TAU+.5)*TAU/16.)*q.xy;
 core=min(core,length(vec3(fastener-vec2(3.395,0.),z+.19))-.109);
 core=min(core,length(vec2(q.z-8.76,q.y+1.067))-.642+max(0.,abs(q.x)-5.18));
 vec3 mount=transpose(body)*(q-vec3(.0,.0,9.21));
 float floorD=(transpose(body)*q).y+10.24;
 vec3 leg=mount-vec3(.0,-4.1,.0);
 vec2 u=abs(leg.xz);
 float support=edge(vec2(length(leg.xz),leg.y),vec2(1.284,1.568))-.116;
 float legs=length(vec2(abs(leg.x)-.38+leg.y*.386,leg.z-.629-leg.y*.273));
 float rear=length(vec2(leg.x,leg.z-.83+.358*leg.y));
 float rails=min(legs,rear)-.399+.013*abs(leg.y);
 if(floorD<.41)rails-=.114;
 rails=max(rails,max(-floorD,leg.y));
 return min(core,min(support,rails));
}
vec3 normal(vec3 q){
 vec2 e=vec2(.004,.0);
 return normalize(vec3(barrel(q+e.xyy)-barrel(q-e.xyy),barrel(q+e.yxy)-barrel(q-e.yxy),barrel(q+e.yyx)-barrel(q-e.yyx)));
}
vec3 metal(vec3 q,vec3 rd){
 vec3 n=normal(q);
 float z=q.z;
 float x=length(q.xy);
 float a=atan(q.y,q.x);
 float grain=N(vec3(q.x*11.,q.y*13.,q.z*343.));
 float stain=fb(q*6.)+.34*fb(q*24.);
 float groove=.81*ga((x-3.155)*47.)+.63*ga((x-3.638)*53.)+.887*ga((x-2.67)*46.);
 float score=ga((z-.575)*59.)+.83*ga((z-1.28)*74.)+.85*ga((z-1.482)*118.)+.83*ga((z-4.76)*36.);
 float etch=ga((x-2.951)*10.)*S(.81,.98,cos(a*144.))*(.72+.28*cos(a*24.));
 vec3 N=normalize(n+.013*V(q*35.)+.026*V(vec3(q.xy*18.,q.z*133.)));
 vec3 ref=transpose(body)*reflect(rd,N);
 vec3 light=normalize(vec3(-.819,.388,-.446));
 float dotN=max(.0,dot(transpose(body)*N,light));
 float bell=atan(ref.x,ref.z);
 vec2 map=vec2(.528+.14*bell,.523+.329*asin(clamp(ref.y,-.96,.96)));
 vec3 env=min(textureLod(skyMap,map,3.2).rgb*.071,vec3(1.57,1.24,.73));
 float trim=ga((bell+1.66)*6.9)+ga((bell+2.44)*21.)+.42*ga((bell-.67)*11.);
 env+=vec3(1.761,.87,.386)*trim+azure*(.97*ga((bell-1.841)*5.14)+2.18*ga((bell-2.68)*21.4));
 env+=vec3(.121,.204,.369)*S(.01,.73,ref.y);
 env+=vec3(3.481,2.87,2.03)*pow(max(.0,dot(ref,light)),14.);
 vec3 albedo=gold*(.124+.653*stain+.14*grain);
 float rubber=step(5.28,z)*step(z,18.)*(1.-S(4.17,4.359,x));
 rubber=max(rubber,1.-S(2.42,2.63,x));
 float ticks=S(.72,.97,cos(a*251.))*S(.414,.468,z)*(1.-S(1.241,1.331,z));
 float gloss=.23+.71*pow(1.-sat(-dot(rd,n)),2.7);
 vec3 c=albedo*(.03+.23*dotN+.769*env);
 c=mix(c,vec3(.003,.017,.023)*(.83+.76*dotN)+env*gloss*.28,rubber);
 c*=.94-.67*sat(groove+.88*etch+score+.37*ticks);
 c+=.051*albedo*ga((x-2.62)*68.);
 return c;
}
void main(){
 vec2 v=fixuv(uv);
 if(t>=62.96){
    vec2 q=(v-moonPose.xy)/moonPose.z;
    vec3 main=lunar(q,moonPose.z);
    float midnight=exp(-abs(length(q)-1.)*109.)*S(.153,1.,q.y);
    main+=vec3(.77,.37,.167)*midnight*ease(63.4,65.691);
    frag=vec4(main,1.);return;
 }
 vec3 rd=cameraRay(uv);
 vec3 ray=normalize(vec3(.768,.349,.591));
 vec3 right=normalize(cross(vec3(.0,1.,.0),ray));
 body=transpose(mat3(right,cross(ray,right),ray));
 vec3 r=body*rd;
 vec3 o=body*(eye-center);
 vec3 bg=t<63.16?textureLod(src,uv,0.).rgb:vec3(.003,.007,.016)+skyStars(rd.xy)*.176;
 float old=t<63.16?textureLod(aux,uv,.0).a:4000.;
 if(t<62.29 && rd.y<-.001){
    vec3 ref=eye+rd*(-4.05-eye.y)/rd.y;
    vec3 q=ref-center-ray*9.21;
    float footY=(-6.14-ray.y*9.21);
    float away=ga((q.z-.63-.273*footY)*1.65)*ga((abs(q.x)-.38+.386*footY)*1.29)+ga((q.z-.83+.358*footY)*1.86)*ga(q.x*1.32);
    bg*=(1.-.863*away)*(1.-.661*ga(q.z*.148)*ga(q.x*.14));
 }
 vec3 c=bg;
 float z=max(.006,-o.z-4.);
 float window=-o.z/max(.01,r.z);
 vec2 aperture=o.xy+r.xy*window;
 float radial=length(aperture);
 if(window>0.&&r.z>.0 && radial<2.389 && t<64.77){
    float size=mix(1.72,moonPose.z*length(eye-center)/fl,ease(58.93,60.79));
    float s=size*fl/max(.04,window);
    vec2 shift=vec2(.07+.287*(1.-ease(58.,62.)),.069)*(1.-ease(62.,64.));
    float sharpen=ease(60.46,62.946);
    vec2 moonproj=mix((aperture-shift)/size,(v-moonPose.xy)/moonPose.z,sharpen);
    vec3 disk=lunar(moonproj,mix(s,moonPose.z,sharpen));
    disk*=mix(.46,1.,ease(56.81,60.14));
    float fres=pow(radial/2.39,4.);
    vec3 n=normalize(vec3(aperture*.133,-1.));
    vec3 back=transpose(body)*reflect(r,n);
    float dir=atan(back.x,back.z);
    float glow=ga((dir+1.327)*5.27)+.47*ga((dir-2.694)*21.);
    vec3 env=vec3(1.19,.47,.128)*glow+.221*azure*S(.0,.537,back.y);
    vec3 lens=disk+(.031+.514*fres)*env;
    lens+=azure*(.029+.21*ga((radial-2.18)*23.))*fres;
    lens+=vec3(.131,.293,.58)*ga((radial-2.339)*44.);
    lens+=vec3(.232,.401,.74)*ga((radial-2.309)*121.);
    lens+=gold*ga((radial-2.21)*76.)*ga((aperture.y-.571)*.91);
    lens+=vec3(.042,.091,.191)*ga((dir-.619)*18.)*fres;
    lens=mix(lens,disk,ease(61.7,62.91));
    if(window<old||t>59.81)c=lens;
 }else if(t<63.89){
    for(int i=0;i<119;i++){
        vec3 q=o+r*z;
        float d=barrel(q);
        if((t<59.83&&z>=old)||z>68.)break;
        if(d<.0027){c=metal(q,r);break;}
        z+=max(.0022,d*.777);
    }
 }
 frag=vec4(mix(bg,c,ease(54.01,54.612)),1.);
}

