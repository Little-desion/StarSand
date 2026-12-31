#version 410 core
in vec2 stone;
flat in vec4 nature;
flat in float distanceZ;
uniform float time;
out vec4 frag;
void main(){
    vec2 p=stone;
    float k=nature.z;
    p+=vec2(.076*cos(p.y*6.8+k*8.),.104*sin(4.*p.x+6.28*nature.w));
    float rr=dot(p,p);
    if(rr>1.)discard;
    float root=sqrt(1.-rr);
    vec3 n=vec3(p,root);
    float texture0=.64+.21*cos(16.2*p.y+11.7*p.x+21.*k)*cos(9.*p.x-.3);
    float rim=.48*(1.-root)+.52*max(0.,dot(n,vec3(.41,.65,-.23)));
    vec3 sand=mix(vec3(.031,.024,.025),vec3(.4,.202,.077),smoothstep(.11,.96,nature.w));
    sand=mix(sand,vec3(.304,.253,.216),smoothstep(.71,.82,k));
    sand*=texture0*(.767+.534*n.y);
    sand+=vec3(.90,.407,.119)*(.341+.71*k)*rim;
    float knot=nature.x;
    float blue=smoothstep(.075,.32,nature.y+.11*(nature.w-.5));
    float heat=.15+1.07*knot*knot;
    float cool=smoothstep(4.22,5.77,time+.19*k-.26*knot);
    vec3 fire=mix(vec3(1.39,.462,.103),vec3(.29,.56,1.15),blue);
    float a=(.043+rim*1.26+texture0*.47)*(.046+.54*k*k+2.78*pow(nature.w,11.44));
    float lum=heat*heat*a*(1.-cool);
    vec3 c=sand*(.21+.79*cool)+fire*lum+vec3(1.22,1.06,.84)*lum*lum*.44;
    frag=vec4(c,distanceZ);
}

