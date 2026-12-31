#version 410 core
in vec2 coord;
flat in vec4 mineral,params;
flat in vec2 place;
out vec4 frag;
void main(){
    float t=params.x;
    vec2 xy=coord;
    xy+=t*vec2(.103*cos(3.17*coord.y+34.2*mineral.x)+.033*cos(coord.x*12.1),.083*sin(4.83*coord.x+24.9*mineral.z));
    float q=length(xy);
    if(q>1.8)discard;
    float x=params.z;
    float fo=fract(mineral.b*74.);
    float lim=mix(.0,1.,smoothstep(.14,.74,t));
    float facets=max(abs(coord.x),max(abs(.61*coord.x+.807*coord.y),abs(-.47*coord.x+.89*coord.y)));
    q=mix(q,facets,.26*lim);
    float radius=1.-.14*t;
    float s=.98-.91*t;
    float shape=1.-smoothstep(radius-s,radius+s,q);
    vec3 gold=vec3(1.51,.756,.283);
    vec3 pale=vec3(.498,.641,.861);
    vec3 hue=mix(pale,gold,smoothstep(.34,.63,mineral.x));
    float shadow=smoothstep(.22,.67,mineral.y);
    float orientation=sin(.78*params.w+9.*place.x+4.7*place.y+mineral.z*37.);
    float spec=pow(max(0.,orientation),17.)*shadow;
    float split=step(coord.y-.543*coord.x,.201);
    float grade=mix(.29+.6*mineral.y,.35+split*.52,t);
    float inner=exp(-8.*abs(q-.72))*lim*(.34+.44*split);
    vec3 c=hue*(.017+shadow*(.094+.38*grade+.43*inner)+spec*(.19+4.9*mineral.w));
    c+=vec3(1.,.87,.667)*pow(mineral.a,7.)*(.68+.51*inner);
    c*=.51+.45*grade+.057*cos(xy.y*8.+spec*41.)+.11*fo;
    float energy=min(1.,1.57*t*t+.23*t);
    float fog=exp(-.52*x);
    float alpha=shape*energy*.91*fog*params.y;
    c=c*alpha+hue*(.008+.364*spec)*energy*params.y*exp(-q*q*1.99);
    frag=vec4(c,alpha);
}


