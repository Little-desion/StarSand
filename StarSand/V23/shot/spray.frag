uniform float fl,focus;
uniform mat3 view;
uniform vec3 eye;
void main(){
    vec2 screen=fixuv(uv);
    vec3 rd=normalize(transpose(view)*vec3(screen,fl));
    vec4 ridge=textureLod(src,uv,0.);
    float cross=ease(37.84,39.67);
    vec3 base=ridge.rgb;
    float distanceHere=min(5.1,ridge.a);
    if(t>37.82){
        // Distant radiance of the mountain is shared with the sand pass. The
        // foreground snow throws a shadow and cuts its own path through haze.
        vec4 grains=textureLod(aux,uv,0.);
        float field=1.-S(1.18,3.65,grains.a/max(1.,focus));
        float layer=mix(cross,ease(37.88,39.04),field);
        base=mix(base,textureLod(tex,uv,0.).rgb,layer);
        float taper=mix(1.,mix(.28,1.,S(.6,2.6,grains.a/max(1.,focus))),field*cross);
        distanceHere=mix(distanceHere,5.1*taper,cross);
    }
    float start=ease(33.27,36.76);
    float last=1.-ease(39.93,41.86);
    float longIce=1.-ease(38.44,39.98);
    float salt=ease(38.99,41.43);
    float upwind=ease(34.8,38.95);
    float enter=ease(36.50,39.34);
    float theta=t-38.7;
    vec3 air=vec3(0.);
    float windDepth=.0;float windMist=.0;
    float down=smoothstep(37.84,39.91,t);
    float burst=.92*ga((t-38.12)/.65)+1.23*ga((t-39.96)/.588);
    float charge=burst*ease(35.73,37.47)*(1.-ease(40.44,41.72));
    float trans=1.;
    float jitter=.13+.72*h(gl_FragCoord.xy+vec2(.71,3.04)*floor(30.*t));
    // Coarse snow rises on the advancing edge of the crest and splits into
    // fine powder as it reaches the lee. Ribbons drift along the same wind
    // as the individually projected flecks. Never integrate below the surface.
    float ds=distanceHere/35.;
    float sunward=ga((screen.x-.326)*1.49)*ga((screen.y-.32)*2.7);
    for(int i=0;i<35;i++){
        float dist=ds*(float(i)+jitter);
        vec3 p=eye+rd*dist;
        vec3 q=vec3(dot(p.xz,vec2(.763,-.646)),p.y-8.73,dot(p.xz,vec2(.646,.763)));
        float lee=sat(.27+q.x*.76);
        float crest=q.y+abs(q.z)*.357-.073*q.z-.11*lee;
        float cloud=q.y-.22+.246*abs(q.z-.54)-.108*sin(1.66*q.x-1.17*theta+1.41*q.z);
        vec3 scale=vec3(1.72,5.43,3.77);
        vec3 u=vec3(q.x-(.88+.119*q.y)*theta,crest-.037*theta,q.z+.137*theta)*scale;
        vec3 warp=.91*V(u*.685)+.57*V(u*1.54)+.172*V(u*5.26);
        float w=N(u*1.13+.91*warp);
        float billow=N(u*2.95+warp*2.86);
        float curls=N(u*8.37+warp*5.36);
        float fiber=N(u*vec3(5.1,18.,19.)+12.8*warp);
        float bands=S(.271,.86,.47*w+.27*billow+.19*curls+.074*fiber);
        float line=crest+.066*warp.y+.034*(billow-.52);
        float width=.093+.196*lee+.061*upwind;
        float stream=ga(line/width)*S(-.504,-.074,q.x)*ga((q.x-.41)*.903)*ga(q.z*.813);
        float blow=ga((cloud+.154*warp.y)/(.24+.324*enter))*ga(.53*(q.z-.77))*ga((q.x-.395)*.63);
        float spray=ga((q.y+.233+.204*(q.z-1.)+.213*warp.y)/.857)*ga(.434*(q.z-1.34))*ga(.467*q.x);
        float density=start*longIce*stream*(.12+4.15*bands*bands);
        density+=upwind*blow*(.045+.22*upwind+.84*bands*bands)*last;
        density+=enter*spray*(.053+.24*bands+.134*billow)*last;
        density*=(.38+.66*curls+.23*fiber)*(.32+1.28*bands)*(.93+.94*enter);
        density*=mix(1.,.414+.48*S(.68,2.6,textureLod(aux,uv,0.).a/max(.1,focus)),cross);
        float fold=ga((q.y-.12+.359*q.z+.286*q.x+.21*warp.z+.172*warp.x+.119*billow)/(.336+.175*down));
        float sheet=ga((q.y+.14+.11*q.z+.179*q.x+sin(1.3*q.x-2.6*theta)*.27+.169*warp.x)/.368);
        float cloudCover=(.05+.43*billow+.65*bands*bands+.41*fiber)*(.42*sheet+.70*fold);
        windDepth+=ds*cloudCover*charge*(.76+.51*curls);
        windMist+=ds*cloudCover*charge*(.879+.919*warp.y+.142*warp.z);
        float alpha=1.-exp(-ds*density*(1.-.53*enter));
        float occlusion=1.-.43*bands-.16*billow;
        vec3 overcast=mix(vec3(.143,.178,.228),vec3(.487,.524,.601),sat(.51+.34*q.y+.24*w));
        vec3 side=mix(vec3(.829,.713,.584),vec3(.707,.431,.247),salt);
        float bank=S(.063,.923,.41*w+.331*billow+.19*curls+.076*fiber);
        float over=ease(36.5,38.94)*(1.-ease(39.745,41.36));
        vec3 lit=mix(overcast,side,sat(.044+.183*lee+.446*sunward+.184*salt+.053*warp.x));
        vec3 shadow=mix(vec3(.088,.115,.159),vec3(.467,.462,.458),sat(.104+1.54*sunward-.233*bank+.24*warp.y+.21*curls));
        vec3 grey=mix(lit,shadow,over*.817);
        grey*=.46+.615*occlusion+.121*fiber+.068*curls;
        air+=trans*alpha*grey;
        trans*=1.-alpha;
        if(trans<.006)break;
    }
    vec3 color=base*trans+air;
    float coast=ease(39.4,40.97);
    float pass=ease(34.74,38.64)*(1.-ease(39.75,41.82));
    float edge=screen.y+.13-.32*screen.x+.042*sin(7.5*screen.x-2.46*t);
    // The luminous opening moves with the physical pitch of the camera.
    // Its rays break against the lower terrain and emerge with the sea reflection.
    vec3 ray=view*normalize(vec3(.977,-.043,.851));
    vec2 opening=fl*ray.xy/max(.28,ray.z);
    vec2 shift=mix(vec2(.426,.36),opening,.57*ease(35.32,38.81));
    shift=mix(shift,vec2(.175,.379),ease(39.1,41.47));
    vec2 loc=screen-shift;
    float fogPatch=fb(rd*vec3(5.4,8.4,5.4)+vec3(-.77*t,.193*t,.23*t));
    float crack=loc.y-.23*loc.x+.158*(fogPatch-.51);
    float openingLight=ga(2.36*loc.x)*ga(2.73*crack);
    float geometry=S(.48,2.73,ridge.a);
    float suncone=openingLight*(.51+.52*geometry)*(.745+.464*fogPatch);
    float strand=ga(crack*7.91)*ga(2.69*loc.x);
    float bars=fb(vec3(rd*vec3(12.,27.,8.)+vec3(.413*t,-.21*t,.11*t)));
    float beams=ga(3.2*loc.x)*ga((crack+.14)*2.91)*(.47+.683*bars);
    float c=dot(color,vec3(.28,.59,.13));
    float mask=clamp(.004+.495*suncone+.051*edge+.214*sunward+.13*beams+.325*(c-.46),0.,1.);
    float toneRange=pow(max(.0,c/.49),1.76);
    vec3 twilight=mix(vec3(.015,.143,.292),vec3(.153,.214,.318),coast);
    vec3 hue=mix(twilight,mix(vec3(1.96,1.19,.758),vec3(2.39,1.236,.414),coast),mask);
    vec3 shaped=color*hue*(.197+.735*toneRange)+vec3(.006,.014,.033)*(1.-mask);
    vec3 light=mix(vec3(2.36,1.97,1.58),vec3(1.62,.799,.313),coast);
    shaped+=light*pow(suncone,2.74)*(.054+1.17*min(1.,c))*(.68+.96*strand);
    shaped+=vec3(.966,.607,.317)*(.23*strand+.136*beams)*geometry;
    shaped*=.82+.21*min(1.,trans)+.07*bars;
    vec3 current=mix(color,shaped,pass);
    float barrier=1.-exp(-windDepth*.813);
    float litWind=clamp(.039+.440*suncone+.209*mask+.285*windMist/(windDepth+.005),.0,1.);
    vec3 mist=mix(vec3(.012,.056,.143),vec3(.377,.729,1.19),litWind*litWind);
    mist=mix(mist,vec3(.256,.115,.042)*(.36+.913*litWind),coast*.95);
    mist+=light*(1.36*strand+.371*suncone)*(.6+.96*litWind);
    current=mix(current,mist,.748*barrier);
    frag=vec4(current,1.);
}
