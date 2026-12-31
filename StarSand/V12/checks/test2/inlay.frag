#version 410 core
in vec2 coord;
flat in vec4 mineral,params;
flat in vec2 place;
out vec4 frag;
void main(){
    float t=params.x;
    float q=length(coord);
    if(q>1.8)discard;
    float x=params.z;
    float fo=fract(mineral.b*74.);
    float lim=mix(.0,1.,smoothstep(.14,.74,t));
    float facets=max(abs(coord.x),max(abs(.61*coord.x+.807*coord.y),abs(-.47*coord.x+.89*coord.y)));
    q=mix(q,facets,.71*lim);
    float radius=1.-.14*t;
    float s=.91-.87*t;
    float shape=1.-smoothstep(radius-s,radius+s,q);
    vec3 gold=vec3(1.51,.756,.283);
    vec3 pale=vec3(.574,.797,1.37);
    vec3 hue=mix(pale,gold,smoothstep(.34,.63,mineral.x));
    float shadow=smoothstep(.22,.67,mineral.y);
    float orientation=sin(.78*params.w+9.*place.x+4.7*place.y+mineral.z*37.);
    float spec=pow(max(0.,orientation),17.)*shadow;
    float split=step(coord.y-.543*coord.x,.201);
    float grade=mix(.29+.6*mineral.y,.35+split*.52,t);
    float inner=exp(-9.*abs(q-.72))*lim;
    vec3 c=hue*(.016+shadow*(.13+.54*grade+1.13*inner)+spec*(.38+5.3*mineral.w));
    c+=vec3(1.,.87,.667)*pow(mineral.a,7.)*(1.+1.28*inner);
    float energy=min(1.,1.57*t*t+.23*t);
    float fog=exp(-.52*x);
    float alpha=shape*energy*.91*fog*params.y;
    c=c*alpha+hue*(.008+.364*spec)*energy*params.y*exp(-q*q*1.99);
    frag=vec4(c,alpha);
}

