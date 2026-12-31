#version 410 core
uniform sampler3D dust;
uniform float t;
in vec3 n,world,local;
in float depth;
flat in vec4 params;
out vec4 frag;
void main(){
    vec3 grain=textureLod(dust,(local*2.39+params.xyz*112.)/128.,0.).xyz-.5;
    vec3 normal=normalize(n+.27*grain);
    vec3 key=normalize(vec3(-.43,.61,.68));
    float sun=max(.0,dot(key,normal));
    float rim=pow(1.-abs(normal.z),2.);
    float sel=params.x*.81+.12*grain.x+.19*params.z;
    vec3 cool=mix(vec3(.016,.014,.014),vec3(.343,.337,.325),smoothstep(.0,.483,sel));
    vec3 amber=mix(vec3(.286,.116,.033),vec3(.72,.462,.234),params.w);
    vec3 albedo=mix(cool,amber,smoothstep(.512,.649,sel));
    vec3 light=vec3(1.84,.97,.41)*(.275+sun*1.682+rim*.274)+vec3(.11,.151,.237)*(.31+max(0.,normal.y));
    float s=pow(max(0.,dot(normal,normalize(vec3(-.49,.68,-.41)))),14.);
    float ambient=smoothstep(.0,.29,world.y-.584);
    vec3 body=albedo*(.74+.34*grain.x)*light;
    float trans=smoothstep(.093,.739,sel);
    body+=vec3(1.32,.679,.25)*(.07+.51*rim+.21*sun)*trans*(.42+.72*params.y);
    body+=vec3(2.31,1.51,.767)*s*params.y;
    body*=.62+.379*ambient+.26*params.z;
    body*=1.-.42*smoothstep(5.,16.,depth);
    body*=mix(vec3(.524,.641,.81),vec3(.73,.77,.863),smoothstep(48.,54.,t));
    frag=vec4(body,depth);
}
