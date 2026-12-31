 if(depth<2.2){
    vec3 u=local*4.3+mat.xyz*54.;
    float w=1.-S(.27,2.2,depth);
    float r=fb(u+V(u*.74)*.72);
    vec3 j=u*vec3(2.,3.,2.)+vec3(r)*.7;
    float streak=fb(j*4.+V(j*3.));
    float dotty=fb(j*16.+.22*V(j*14.));
    float grain=fb(j*60.);
    float edge=abs(fb(u*1.4+.51*V(u*.68))-.532);
    float vein=.91*ga(edge*161.)+.3*ga(edge*47.);
    float pits=S(.60,.76,dotty+.22*(streak-.47));
    float glints=pow(max(.0,dotty+.188*grain),7.)*(.12+.88*streak);
    vec3 crystal=c*max(.22,(r*1.54+.13)*(streak*1.85+.17)*(.37+1.3*dotty)*(.42+1.13*grain))*(1.-pits*.77);
    vec3 body=vec3(.31,.218,.152)*exp(-edge*9.)*max(0.,streak*2.-.56);
    body+=vec3(.83,.86,1.24)*vein*(.06+.94*glints);
    body+=vec3(2.6,1.64,.716)*glints*(.22+2.*pits);
    c=mix(c,crystal+body*w,w);
 }

