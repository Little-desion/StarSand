//BANK
uniform float hand;uniform sampler2D topoSky;
void main(){
    vec4 a=textureLod(src,uv,0.);
    vec3 rd=cameraRay(uv);
    if(a.a>90.){
        if(hand>37.82 && hand<41.88){
            vec3 hills=textureLod(topoSky,uv,0.).rgb;
            float change=S(38.17,39.27,hand);
            hills=mix(hills,vec3(.009,.043,.083)+vec3(.043,.084,.167)*min(hills,vec3(.99)),change);
            float f=S(39.62,41.72,hand);
            if(hand<39.35){frag=vec4(hills,74.);return;}
        }
        float under=rd.y+.245*rd.x;
        float dep=-(eye.y+.25*eye.x+.14)/min(-.0001,under);
        if(under<-.024 && dep>0. && dep<16. && (hand<39. || hand>41.52))a=vec4(.042,.026,.017,dep);
        else {
            vec3 d=normalize(vec3(rd.x,rd.y+.055*rd.x+.022,rd.z));
            float edge=d.y;
            vec3 sky=horizon(d);
            if(edge<-.001){
                float q=fb2(vec2(d.x*11.,d.y*113.));
                float glare=ga((d.x-.159)*7.);
                vec3 sea=mix(vec3(.072,.092,.145),vec3(.626,.399,.244),q*q);
                sea+=glare*(.5+2.*q)*vec3(.771,.348,.077);
                sky=mix(sky,sea,S(.001,.021,-edge));
            }
            if(hand>37.82&&hand<41.92){
                vec3 hills=textureLod(topoSky,uv,0.).rgb;
            float change=S(38.17,39.27,hand);
            hills=mix(hills,vec3(.009,.043,.083)+vec3(.043,.084,.167)*min(hills,vec3(.99)),change);
                sky=mix(hills,sky,S(39.76,41.486,hand));
            }
            a=vec4(sky,80.);
        }
    }
    if(a.a<58.){
       float scale=fl/max(.3,a.a);
       float headstart=h(floor(gl_FragCoord.xy*.7))*6.28;
       float depth=a.a;
       float sum=0.;
       for(int i=0;i<31;i++){
           float weight=(float(i)+.5)/31.;
           float angle=headstart+float(i)*2.399963;
           float offs=.041+.42*weight;
           vec2 dp=vec2(cos(angle)*.5625,sin(angle))*offs*scale;
           vec4 q=textureLod(src,uv+dp,0.);
           float diff=depth-q.a;
           float ao=S(.07,.68,diff/offs)*(1.-S(.29,.79,diff));
           sum+=ao;
       }
       a.rgb*=exp(-1.87*sum/31.);
    }
    frag=a;
}

