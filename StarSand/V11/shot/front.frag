#version 410 core
in vec2 uv;
flat in vec4 spec;
flat in vec4 matter;
flat in vec4 heat;
out vec4 frag;
void main(){
    vec2 p=uv;
    float d2=dot(p,p);
    if(d2>1.78)discard;
    float angle=spec.y;
    float jitter=spec.w*6.28;
    float d=sqrt(d2);
    float edge=spec.z;
    float a=atan(p.y,p.x+.000001);
    float w=1.+.078*cos(3.*a+jitter)+.095*cos(4.*a-jitter)+.047*cos(7.*a+jitter);
    d*=mix(w,1.,min(1.,edge));
    float alpha=(1.-smoothstep(.967-edge,1.+.34*edge,d))*spec.x;
    if(alpha<.001)discard;
    float n=sqrt(max(.0,1.-d*d));
    float side=dot(p,vec2(sin(angle),cos(angle)));
    float facet=.5+.5*sin(4.2*p.x+2.*p.y+jitter+sin(5.*p.y-3.5*p.x+angle));
    float rim=pow(clamp(1.-n,0.,1.),1.24)*(.78+.46*facet+.52*side);
    vec3 final=matter.rgb*(.707+.52*side+.37*facet)+heat.rgb*(.32+.27*facet+.42*side+.79*rim);
    final+=vec3(1.46,.866,.43)*matter.a*(.581*rim+.067*max(.0,side));
    frag=vec4(max(vec3(0.),final)*alpha,alpha);
}

