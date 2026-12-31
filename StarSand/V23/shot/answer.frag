// The outer shock has its own mass and trajectory. The pressure wall and
// the moving filament are separate volumes, so the obstruction is visible.
vec3 pressure(vec3 ro,vec3 rd,vec3 behind,float wave,float b,float depth){
    float fire=ease(127.024,127.165);
    float hold=ease(128.,131.15);
    float release=ease(133.61,137.5);
    float drift=t-127.;
    float rmax=wave*(1.28+.46*release);
    if(fire<.001||b>rmax)return behind;
    float z=sqrt(max(0.,rmax*rmax-b*b));
    float start=max(.0,depth-z);
    float finish=min(depth+z,depth+.59*wave);
    if(finish<=start)return behind;
    float jitter=.5;
    vec3 acc=vec3(.0);
    float trans=1.;
    float len=(finish-start)/34.;
    float dist=parcel(t);
    float dome=clamp((dist-.005)/wave-1.,.0,.487);
    for(int i=0;i<34;i++){
        float d=start+len*(float(i)+.5);
        vec3 p=ro+rd*d;
        float r=length(p);
        vec3 n=p/max(.00001,r);
        vec3 q=p/wave;
        float angle=axisOf(r,t);
        vec3 nn=vec3(cos(angle),.062,sin(angle));
        float esc=exp(-sq(length(n-nn)*3.7));
        vec4 m=turb(n*.657+vec3(.0,.0,.044)*drift);
        vec4 v=turb(n*1.764+.121*m.xyz+vec3(.019,.046,.005)*drift);
        vec4 f=turb(n*4.119+.146*v.xyz+.181*m.xyz+.023*drift);
        float grow=dome*esc+.081*release*ga((length(n-vec3(.66,.34,.59)))*4.);
        float wall=r/wave-1.-grow-(.48+.52*hold)*(.082*m.z+.09*v.w+.044*f.z+.031*m.x);
        if(wall>.219)continue;
        vec3 u=q-n*(.047*drift+.313*release);
        vec4 a=turb(u*1.121+.085*m.xyz);
        vec4 j=turb(u*3.07+.107*a.xyz+.132*v.xyz);
        vec4 k=turb(u*8.847+.229*a.xyz+.101*j.xyz);
        float lace=ga((.66*v.a+.644*j.x+.441*f.z+.217*k.w)*9.4);
        float limb=sq(1.-abs(dot(n,rd)));
        float crest=ga(wall*22.);
        float gaslog=exp(.957*m.x+.725*v.z+.757*f.w+.911*j.w+.78*k.z-1.29);
        float hot=pow(sat(.512+.573*a.z+.431*j.x+.268*k.z),2.5);
        float convection=exp(-abs(wall+.16-.127*a.x-.073*j.w-.064*k.y)*7.76);
        float flow=.31+.77*hold;
        float front=crest*(.07+gaslog*(.81+3.2*lace))*(.12+1.194*limb);
        float mist=convection*flow*(.079+.762*hot)*(.21+gaslog*(.214+lace));
        vec3 azure=mix(vec3(.009,.064,.379),vec3(.093,.823,1.881),sat(lace*.742+.42*hot+limb*.281));
        vec3 color=azure*(front+.831*mist)+.036*arctic*convection;
        color+=milk*(.182+1.17*hot)*lace*front;
        float mouth=esc*release;
        float wake=S(-.22,.006,-wall)*exp(-abs(wall+.104)*5.)*mouth;
        color+=solder*(.3+.8*lace)*hot*gaslog*mist;
        color=mix(color,color*vec3(3.9,.49,.114)+solder*gaslog*wake*(lace+hot),mouth*.91);
        float stepSize=len/wave;
        float dense=(front*2.34+mist*2.41+crest*.331+convection*.18)*stepSize;
        acc+=trans*color*stepSize*(1.013+.431*hold-.639*ease(137.56,141.4));
        trans*=exp(-dense);
    }
    // Intersection with the folded outer sheet is sharp even in a wide shot.
    float hit=(b/wave);
    if(hit<1.4){
        vec3 plane=normalize(ro+rd*depth);
        vec3 pt=normalize(ro+rd*(depth-sqrt(max(.0,wave*wave-b*b))));
        vec3 n=mix(plane,pt,.23);
        vec4 m=turb(n*.657+vec3(.0,.0,.044)*drift);
        vec4 v=turb(n*1.764+.121*m.xyz+vec3(.019,.046,.005)*drift);
        vec4 f=turb(n*4.119+.146*v.xyz+.181*m.xyz+.023*drift);
        vec4 w=turb(n*10.9+.18*m.xyz+.21*f.xyz+.039*drift);
        float line=ga((.56*v.w+.355*f.z+.186*w.w)*7.9);
        float web=exp(.553*m.x+.52*v.w+.71*f.z+.51*w.x-.76)*(.117+1.135*line);
        float escape=ga(length(n-vec3(.977,.062,.216))*3.6);
        float rad=hit-1.-dome*escape-(.48+.52*hold)*(.082*m.z+.09*v.w+.044*f.z+.031*m.x+.012*w.x);
        vec3 hue=mix(vec3(.131,.71,1.82),solder,release*escape);
        acc+=hue*(.133+.78*web)*ga(rad*75.)*(1.-S(1.21,1.4,hit))*(1.-ease(137.16,140.88));
    }
    acc+=filigree(ro,rd,depth,b,wave,dome,drift,hold,release);
    return mix(behind,acc+behind*trans*mix(.087,1.,S(.67,.99,b/wave)),fire);
}
vec3 exposed(vec3 ro,vec3 rd,vec3 sky,float b,float mid){
    float rad=heart(t),wave=shock(t);
    float a=ease(123.8,127.04);
    float flash=ga((t-127.079)*8.17);
    float blast=ease(127.,127.17);
    float clock0=max(.0,t-119.);
    float speed=.062*clock0+.256*a+.011*max(.0,t-127.);
    vec2 can=sphereHit(ro,rd,rad);
    bool hard=can.x>0.;
    vec3 iron0=hard?iron(ro+rd*can.x,rd,rad,a):vec3(.0);
    float wall=mix(rad,wave,blast);
    float threshold=1.-S(.746,1.017,b);
    float sec=max(.0001,ro.y)/max(.012,-rd.y);
    vec3 slab=ro+sec*rd;
    float rho=length(slab);
    float near=ease(121.3,125.6);
    float scale=mix(.98,.392,near)+.67*ease(136.,142.);
    float visible=1.-S(.949,1.002,b);
    vec3 sum=sky*(1.-.998*visible);
    float heat=exp(-abs(b-wall)/max(.082,wall*.69));
    float swell=1.-.58*blast*(1.-ease(136.1,140.));
    vec3 matter=vec3(.0);
    float weight=0.;
    for(int i=0;i<11;++i){
        float h0=(float(i)-5.)*.034;
        vec3 p=slab+rd*(h0*scale);
        float r=length(p);
        if(r<.001||r>1.05)continue;
        vec3 n=p/r;
        float m=exp(-abs(h0)*11.)*(1.-S(.954,1.04,r))*(1.-S(.22,1.41,r/scale));
        vec3 c=fuel(p,r,n,speed,wall,.35+.82*heat);
        matter+=c*m;
        weight+=m;
    }
    sum+=(.174+.101*heat)*matter*swell;
    float storm=ease(120.,122.5);
    vec4 cell=turb(slab*3.1+vec3(.016*t,.042*t,.0));
    float rust=ga((rho-.84+.116*cell.z)*8.7)+.43*ga((rho-.67+.11*cell.x)*16.);
    if(storm<1.) {
        vec4 d=turb(slab*6.74+.167*cell.xyz+.021*t);
        vec4 j=turb(slab*16.+.122*d.xyz+.17*cell.xyz);
        vec4 v=turb(slab*42.+.157*j.xyz+.317*d.xyz);
        float plates=exp(.817*d.z+.782*j.w+1.32*cell.x+.957*v.z-.78);
        float trace=ga((.49*d.w+.52*j.z+.37*v.x+.31*cell.w)*9.);
        float wick=plates*(.25+1.61*trace)*(.22+rust);
        float rim=exp(-abs(b-.983-.013*cell.w-.011*d.x)*31.);
        sum+=vec3(1.72,.302,.097)*(.008+.152*wick+.386*rim)*visible*(1.-storm);
        sum+=solder*rim*(.12+.141*plates)*(1.-storm);
    }
    float f0=ga((rho-wall)*27.);
    sum+=solder*.032*heat;
    vec3 c=mix(solder,vec3(.148,.61,1.77),blast);
    float halo=exp(-abs((b-rad)/rad)*2.13);
    sum=mix(sum,iron0*vec3(.694,.435,.247)*mix(vec3(1.),vec3(.91,1.38,3.52),blast),float(hard));
    sum+=c*(.38*halo+.083*exp(-b/(1.89*rad))+.033*a*exp(-b*11.));
    sum=pressure(ro,rd,sum,wave,b,mid);
    sum=trail(ro,rd,sum,sec);
    sum+=vec3(.689,1.,1.54)*flash*(.022+7.1*exp(-17.04*b));
    return sum;
}
void main(){
    vec3 ro=(eye-birth)/17.5;
    vec3 rd=rayAt(uv);
    vec3 sky=outer(ro,rd);
    float mid=-dot(ro,rd);
    float b=length(cross(ro,rd));
    vec3 c=t<119.3?deck(ro,rd,sky):sky;
    vec3 p=ro+rd*mid;
    // The transparent upper layers remain on the very same limb.
    // A single depth plane approaches the core through them, so no edge
    // wipes from one image to the next.
    float depth=ease(117.31,121.89);
    vec3 surface=ro+rd*(mid-sqrt(max(.0,1.-b*b)));
    vec4 flux=turb(surface*.76+vec3(.0,.0,.014*t));
    float z=sqrt(max(.0,1.-b*b));
    float reveal=depth*(1.44+.35*z+.184*flux.w)-.34*(1.-z);
    float amount=S(.082,1.01,reveal);
    if(t>121.88)amount=max(amount,ease(121.88,122.51));
    if(amount<1.)c=skin(ro,rd,b,c);
    if(amount>.0){
        vec3 inner=exposed(ro,rd,sky,b,mid);
        float ghost=.84*amount+.16*sqrt(amount);
        float pass=mix(1.,.04,depth);
        float mesh=thin(surface.z*17.,.024,.038)+thin(atan(surface.x,surface.y)*8.276,.024,.04);
        float near=ga((z-pass)*8.)*(1.-S(.92,1.04,b));
        c=mix(c,inner,ghost);
        c+=arctic*mesh*(.035+.211*near)*4.*depth*(1.-depth)*(1.-S(.981,1.005,b));
    }
    frag=vec4(max(c,vec3(.0)),1.);
}
