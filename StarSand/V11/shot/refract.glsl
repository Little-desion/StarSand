 if(travel>.01){
    float ti=travel;
    float flash=(1.-S(16.54,19.13,ti));
    float drop=S(51.,55.,ti);
    float cold=S(54.,58.,ti)*(1.-S(62.1,64.12,ti));
    float night=S(20.4,21.47,ti)*(1.-S(28.5,29.6,ti));
    float dawn=S(31.,34.,ti)*(1.-S(39.78,41.12,ti));
    float rim=pow(1.-sat(dot(n0,-I)),2.23);
    vec3 light=normalize(vec3(-.43-.51*sin(ti),.31+.36*cos(ti),.86));
    float match=pow(sat(dot(n0,light)),1.52);
    float fire=S(24.,29.,ti)*(1.-S(30.91,33.56,ti))+S(63.31,70.8,ti);
    vec3 a=(local+mat.xyz*54.1)*5.4;
    float r=fb(a+.46*V(a*3.2));
    float mineral=fb(a*vec3(6.3,10.,5.8)+1.42*V(a*4.18));
    float lit=sat(dot(n0,normalize(vec3(.18,-1.,.4))));
    float bottom=pow(sat(.5-.52*local.y),2.67);
    float tiny=fb(a*16.5);
    float line=ga(76.*(r-.56));
    float shine=pow(sat(dot(normalize(n0+.23*V(a*14.)),normalize(light-I))),76.);
    vec3 salt=(.62+1.09*tiny)*(.49+.99*mineral)*(.32+r)*c;
    salt+=vec3(.51,.456,.38)*line*(.28+.72*mineral)*(.13+.24*tiny);
    c=mix(c,salt,.93);
    c*=1.-.84*night-.73*cold-.35*fire-.18*dawn;
    c*=1.-.18*S(49.98,52.3,ti);
    vec3 ray=mix(vec3(1.72,.786,.206),vec3(.65,.77,1.24),dawn+cold);
    c+=ray*(.11+.42*mineral+.37*tiny)*(rim*.62+1.83*match+.85*shine);
    c+=vec3(1.23,.74,.24)*flash*(.74+.84*r+.44*tiny);
    c+=vec3(.43,.627,1.)*(cold+.71*night)*(.057*sat(n0.y)+.26*sat(-n0.x))*rim;
    vec3 emb=vec3(2.14,.529,.06);
    c+=fire*(.11+mineral)*emb*(.04+.52*bottom+.24*lit+.33*rim);
    float inner=S(68.,71.89,ti)+S(26.58,29.91,ti)*(1.-S(30.45,32.2,ti));
    c+=emb*inner*(line*.62+1.7*(1.-S(.41,.73,r+.11*n0.y))+.26*rim);
 }

