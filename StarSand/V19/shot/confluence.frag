uniform float metre,fl;
void main(){
    vec4 sand=textureLod(src,uv,0.);
    vec4 room=textureLod(tex,uv,0.);
    room.a=min(room.a*metre,80.);
    float coat=1.-S(53.,74.,sand.a);
    float sky=ease(48.35,49.51);
    float order=ease(49.68,51.44);
    float useRoom=mix(sky*(1.-coat),1.,order);
    frag=mix(sand,room,useRoom);
}
