// A stratum attached to the stone. Mineralisation and the refraction normal
// use coordinates on the mesh. They do not follow the screen or the camera.
vec3 surface(vec3 before,vec3 r,vec3 n,vec3 incident) {
    float a=S(11.14,12.24,closeup);
    float zoom=S(11.69,13.38,closeup);
    vec3 q=r+vec3(19.,1.,0.);
    vec3 ran=V(q*6.);
    vec3 chip=V(q*18.);
    vec3 chips=V(q*41.);
    float line=r.y-.365*r.x+.052*ran.x+.024*chip.x+.008*chips.y;
    float undulation=.029*sin(8.2*r.x+1.41)-.045*r.x*r.x+.013;
    float fracture=line+.055*ran.y+.045*chip.y+.016*chips.z+undulation;
    float plane=abs(fracture);
    vec3 k=vec3(r.x+.365*r.y,line,r.z*.58)*4.5+1.7;
    vec3 w=V(2.31*k);
    float bed=fb(k*vec3(1.2,6.68,2.1)+.86*w+.36*ran);
    float ground=fb(k*7.+w+.165*chips);
    float crust=fb(k*39.+1.07*V(k*9.));
    float frost=N(k*166.+.41*V(k*42.));
    float coarse=fb(k*vec3(2.31,1.88,2.27)+.45*w);
    float vein=abs(fb(k*vec3(2.56,6.51,1.21)+ran)-.503);
    float sand=fb(k*.9+V(k)+.09*ran);
    float mineral=sat(1.45*bed+.43*crust+.27*frost-.535);
    float shade=sat((ground-.238)*1.43);
    float shine=S(.48,.77,ground+.19*(crust-.45));
    float trim=S(.388,.657,coarse+.214*(frost-.31));
    float grey=S(.405,.645,sand+.18*ran.y);
    vec3 col=mix(vec3(.268,.137,.068),vec3(.217,.258,.303),grey);
    col=mix(col,vec3(.584,.543,.448),S(.428,.762,ground)*.71);
    col*=.43+1.2*mineral;
    col*=.19+.92*shade;
    vec3 facet=normalize(cross(dFdx(world),dFdy(world)));
    facet*=sign(dot(facet,n));
    vec3 nn=normalize(mix(n,facet,.54)+.32*chips+.26*V(k*28.)+.17*V(k*157.));
    vec3 light=normalize(vec3(.67,.67,.27));
    float lit=sat(dot(nn,light));
    vec3 hv=normalize(light-incident);
    float glint=sat(dot(nn,hv));
    float spec=pow(glint,6.)*.16+1.96*pow(glint,76.)+7.*pow(glint,344.);
    vec3 c=col*(vec3(.212,.259,.318)*(.79+.36*nn.y)+lit*vec3(1.74,.87,.331));
    float film=ga(16.*vein)+ga(89.*vein);
    c+=vec3(.374,.343,.296)*(.35+.66*mineral)*film*(.121+.364*shine);
    c+=vec3(1.58,.832,.336)*(spec+.2*shine)*(.15+.85*trim);
    c*=.393+.94*crust+.45*frost;
    c*=1.-.56*S(.673,.757,crust+.15*frost);
    c+=vec3(.058,.043,.035)*(.24+shade+ground);
    float fissure=plane-.033*(ground-.45)-.024*(frost-.46);
    float sorrel=ga(15.*fissure);
    float branch=abs(fracture-.112*sin(6.3*r.x+1.8)-.069*(bed-0.4));
    float oxide=(.3+.64*trim)*sorrel+.46*ga(14.*branch)*mineral;
    vec3 rust=mix(vec3(.189,.091,.045),vec3(.79,.468,.172),mineral);
    c=mix(c,rust*(.15+.81*shade)*(.13+.97*crust+.56*frost),.55*oxide);
    float edge=abs(fracture+.035*ran.x-.023*chips.z+.041*(ground-.41));
    float seams=.69*ga(edge*123.)+.35*ga(edge*38.)+.31*ga(branch*108.)*trim;
    float boulder=ga((plane-.105)*12.)*(.09+.3*glint);
    vec3 ore=vec3(.49,.578,.647)*(.066+.119*crust)+vec3(1.12,.586,.192)*(.13+.268*shine)*(.164+.76*mineral);
    c=mix(c,ore,.11+.286*ga(line*6.)*mineral);
    c+=vec3(.811,.412,.112)*seams*(.213+1.4*spec+.83*shine);
    c*=1.-.16*ga((edge-.03)*26.)*(1.-trim);
    c=mix(before,c,.127+.827*zoom);
    vec2 pos=gl_FragCoord.xy/port;
    vec2 dev=(.46*ran.xy+.21*chip.xy+.073*chips.xy)*.021;
    float band=line+.024*ran.z+.053*chip.x+.047*ground+.034*sin(11.*r.x)-.023;
    float flank=sat(.58+band*1.98);
    float etched=sat(.22+.47*trim+.23*mineral+.23*shine);
    float throat=max(0.,1.-abs(band)*3.);

    float opacity=.37*flank+.16*throat+.52*etched+.19*(crust-.39)+.19*(sand-.51);
    float path=max(0.,depth-.039);
    float extinction=1.31+.74*flank+.91*(.50-sand)+1.31*(1.-etched)+.38*ran.x;
    extinction*=1.-.59*ga(fissure*14.)*(.36+.67*mineral);
    float trans=exp(-max(.0,extinction)*pow(path*15.4,1.83));
    trans*=S(13.28,13.67,closeup);
    trans=mix(trans,1.,S(14.25,14.494,closeup));
    float blur=S(13.68,14.37,closeup);
    float lod=(1.07+1.08*(1.-mineral))*(1.-blur);
    vec3 behind=textureLod(inside,pos+dev*(1.-blur),lod).rgb;
    vec3 beam=behind*mix(vec3(1.27,1.01,.77),vec3(1.),blur);
    return mix(before,mix(c,beam,trans),a);
}




