#version 410 core
in vec3 pos;
in vec3 texPos;
in float strength;
out vec4 frag;
uniform vec2 focus;
uniform sampler3D dust;
uniform float t;
void main(){
 vec3 n=normalize(cross(dFdx(pos),dFdy(pos)));
 vec3 view=normalize(-pos);
 if(dot(n,view)<0.)n=-n;
 vec3 grain=texture(dust,texPos*.016).rgb-.5;
 vec3 fine=texture(dust,texPos*.12).rgb-.5;
 vec3 rough=normalize(n+.62*grain+.42*fine);
 vec3 light=normalize(vec3(focus-pos.xy/pos.z,.27));
 float k=max(0.,dot(rough,light));
 float rock=.62+grain.b*.47+fine.g*.36;
 float vs=pow(max(0.,1.-abs(dot(n,view))),3.);
 vec3 c=vec3(.0016,.003,.008)*rock+vec3(.013,.041,.1)*max(0.,dot(rough,normalize(vec3(.22,.46,-.1))))*rock;
 c+=vec3(.91,.245,.034)*k*rock*(.68+.56*vs);
 c+=vec3(2.1,1.14,.49)*pow(k,6.)*(.49+.84*vs);
 c*=.24+.77*strength;
 frag=vec4(c,strength);
}
