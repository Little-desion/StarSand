//BANK
uniform float advance,flight;
void main(){
    vec4 a=textureLod(src,uv,0.);
    vec3 rd=cameraRay(uv);
    vec2 u=fixuv(uv);
    float edgeNoise=fb(vec3(u*3.72,flight*.58)+.57*V(vec3(u*8.,.174*flight)));
    float opening=flight+.143*u.x+.143*u.y+.28*(edgeNoise-.49);
    float travel=S(4.52,5.66,opening);
    vec3 gas=textureLod(aux,uv,S(3.7,4.9,flight)*3.).rgb;
    if(a.a>800.){
        if(flight<4.13){frag=vec4(gas,advance+85.);return;}
        float under=rd.y+.245*rd.x;
        float dep=-(eye.y+.25*eye.x+.14)/min(-.0001,under);
        if(under<-.024 && dep>0. && dep<16. && flight>5.4)a=vec4(.042,.026,.017,dep);
        else {
            vec3 d=normalize(vec3(rd.x,rd.y+.055*rd.x+.022,rd.z));
            float tracking=1.-S(4.15,7.49,flight);
            d=normalize(d+vec3(.13,.058,0.)*tracking);
            float edge=d.y;
            vec3 sky=horizon(d);
            if(edge<-.001){
                float q=fb2(vec2(d.x*11.,d.y*113.));
                float glare=ga((d.x-.159)*7.);
                vec3 sea=mix(vec3(.072,.092,.145),vec3(.626,.399,.244),q*q);
                sea+=glare*(.5+2.*q)*vec3(.771,.348,.077);
                sky=mix(sky,sea,S(.001,.021,-edge));
            }
            a=vec4(sky*travel+gas*(1.-travel),advance+80.);
        }
    }
    else if(flight<5.225){
        float z=a.a;
        float optical=max(.0,z-48.)*.0042*(1.-S(3.77,4.44,flight));
        float front=(1.-S(3.45,3.91,flight))+.07*(1.-S(3.86,4.6,flight));
        float path=clamp(1.-exp(-optical)+front,0.,1.);
        a.rgb=mix(a.rgb,gas,path);
        a.rgb+=S(3.47,3.82,flight)*gas*(.33+.36*S(.08,.68,length(u)))*(1.-S(4.02,5.06,flight));
    }
    if(a.a<22.){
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
    // Cool knots on the trailing side, warm rim at the advancing edge.
    float day=S(3.68,4.11,flight)*(1.-S(5.14,5.85,flight));
    float facing=S(-.42,.62,u.x-.51*u.y);
    vec3 side=mix(vec3(.71,.807,1.08),vec3(1.249,.954,.72),facing);
    a.rgb*=mix(vec3(1.),side,day);
    float adapt=1.-.09*ga((flight-4.39)*4.6)+.117*ga((flight-4.995)*4.38);
    a.rgb*=adapt;
    frag=a;
}




