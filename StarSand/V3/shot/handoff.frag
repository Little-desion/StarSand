// Keep the stellar core pinned to the sun as the expanding cloud uncovers the coast.
uniform vec2 focus;
void main(){
 vec2 p=fixuv(uv)-focus;
 vec3 space=textureLod(src,uv,0.).rgb;
 vec3 beach=textureLod(aux,uv,0.).rgb;
 float k=ease(5.31,7.79);
 float radius=length(p*vec2(.78,1.17));
 float l=length(p);
 vec2 d=p/(l+.008);
 float ray=fb(vec3(d*5.,1.1*radius-.61*t));
 float wisp=fb(vec3(4.8*p+vec2(.0,2.),t*.15)+.39*V(vec3(p*7.2,t*.2)));
 float h=1.20*k-.68*radius+.095-.043*abs(p.y)+.21*(ray-.52)+.25*(wisp-.5)+.098*exp(-abs(p.y+.045)*9.);
 float reveal=S(-.15,.58,h)*ease(5.31,6.52);
 reveal+=.226*ease(5.51,6.78)*(1.-reveal);
 float mask=mix(reveal,1.,ease(6.78,7.75));
 float residue=max(.0,dot(space,vec3(.25,.61,.14))-.092);
 float fig=mask-.22*ga((mask-.54)*3.4)*S(.02,1.7,residue);
 vec3 c=space*pow(1.-sat(fig),1.26)+beach*pow(sat(fig),1.68);
 float mid=ga((t-6.17)*2.01);
 c+=vec3(1.,.57,.21)*(.046+.103*ray)*exp(-abs(p.y)*4.36)*mid;
 c+=vec3(1.22,.72,.29)*(.061*exp(-7.2*radius)+.077*ga(134.*p.y)*exp(-3.*radius))*mid;
 frag=vec4(c,1.);
}
