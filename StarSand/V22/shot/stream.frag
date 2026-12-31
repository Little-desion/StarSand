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
    float blue=.76*smoothstep(.307,.81,nature.y+.38*(nature.w-.5))*(1.-smoothstep(4.36,5.18,time));
    float heat=.15+1.07*knot*knot;
    float cool=smoothstep(4.14,5.85,time+.19*k-.26*knot-.173*(nature.w-.32));
    vec3 fire=mix(vec3(1.55,.531,.136),vec3(.29,.56,1.15),blue);
    float a=(.043+rim*1.26+texture0*.47)*(.046+.54*k*k+2.78*pow(nature.w,11.44));
    float range1=smoothstep(.72,12.,distanceZ);
    float lum=mix(heat*heat,.43+.41*heat*heat,.67*smoothstep(4.16,4.68,time))*a*(1.-cool)*(.26+.74*range1);
    float flash=pow(k,7.1)*pow(nature.w,3.5)*(.52+6.7*knot*knot);
    lum+=(1.-cool)*flash*range1*(.57+1.4*texture0);
    lum*=1.14+.96*(1.-smoothstep(3.83,4.62,time));
    vec3 c=sand*(.055+.945*cool)+fire*lum+vec3(1.22,1.06,.84)*lum*lum*.44;
    c*=.62+.38*smoothstep(.49,5.,distanceZ);
    vec2 field=gl_FragCoord.xy;
    float glow=smoothstep(4.18,4.85,time)*(1.-smoothstep(4.96,5.74,time));
    c+=glow*vec3(.059,.026,.011)*(.3+.7*texture0);
    frag=vec4(min(c,vec3(9.)),distanceZ);
}



