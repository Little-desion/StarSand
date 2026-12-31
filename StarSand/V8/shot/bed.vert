#version 410 core
in vec3 location,norm;
in vec2 coord;
in vec4 hub,seed;
flat out vec4 mat;
out vec2 st;
out vec3 normal,world,local;
out float depth;
out vec3 sm;
uniform mat3 view;
uniform vec3 eye;
uniform float t,focus,fl;
uniform bool solar,shell,flying,chip,lee;
flat out vec2 kinetic;
//TRAJECTORY
const vec3 dir=vec3(.398,.376,1.);
mat2 R(float a){float b=sin(a),c=cos(a);return mat2(c,b,-b,c);}
vec3 lightSpace(vec3 a){
 vec3 L=normalize(dir);
 vec3 right=normalize(cross(vec3(0.,1.,0.),L));
 vec3 up=cross(L,right);
 a.z+=68.*(1.-smoothstep(8.6,11.36,t));
 return vec3(dot(right,a),dot(up,a),-dot(L,a))*vec3(.0321,.0478,.008);
}
void main(){
 kinetic=vec2(0.);mat=seed;local=location;st=coord;
 if(shell){ world=location; normal=norm; }
 else{
    float u=seed.x*6.2831853;
    float v=seed.y*6.2831853;
    vec3 scale=vec3(.88+.41*seed.z,.56+.49*seed.x,1.097);
    vec3 x=location*scale;
    normal=norm/scale;
    x.xy=R(v*1.73)*x.xy;normal.xy=R(v*1.73)*normal.xy;
    x.xz=R(u)*x.xz;normal.xz=R(u)*normal.xz;
    vec3 p=hub.xyz;
    if(flying){
        float energy,alt,spin;
        float fineTime=lee? t+.127+.398*seed.x:t;
        p=travel(fineTime,hub,seed,energy,alt,spin);
        if(lee){
            // Brief lateral wake as the smaller grains follow the main front.
            p.x+=min(1.,alt*.3)*.66*sin(14.*seed.x+.84*t);
            p.y-=1.72*smoothstep(7.473,7.885,t);
            x*=smoothstep(5.146,5.568,t)*(1.-smoothstep(7.432,7.895,t));
            spin*=1.32;
        }
        kinetic=vec2(energy,alt);
        if(chip){
            float n=frand(seed.x*41.+seed.z*1.34),k=frand(seed.z*73.+seed.w*15.);
            float impact=6.796+.017*(hub.x+2.)+.006*(hub.z+74.)+.094*sin(hub.z*.31+.25*hub.x)+.82*(n-.43)+.88*pow(k,5.);
            float j=frand(19.*seed.y+.791+float(gl_InstanceID));
            float c=frand(197.*seed.x+9.+j);
            float u=max(0.,t-impact);
            vec3 contact=travel(impact,hub,seed,energy,alt,spin);
            float duration=.264+.421*j;
            float high=12.31*u*(duration-u);
            if(high<.0||t<impact)high=-1.8;
            vec2 away=vec2(.11+.215*c,.0)+vec2(cos(6.28*c),sin(6.28*c))*.131;
            contact.xz+=away+u*vec2(1.2+3.26*c,2.7*(seed.z-.54));
            p=contact+vec3(.0,high-.067,.0);
            spin=u*19.83;
            kinetic=vec2(.03*max(.0,high),max(.0,high)*3.);
            x*=.136+.193*c;
        }
        x.xy=R(spin)*x.xy;normal.xy=R(spin)*normal.xy;
        x.xz=R(spin*.63)*x.xz;normal.xz=R(spin*.63)*normal.xz;
    }
    if(t>18. && !flying && hub.x> -19. && hub.x<31. && hub.z> -8. && hub.z<45.){
        float g=frand(seed.z*24.137+seed.y*3.);
        float wave=frand(seed.w*99.+seed.x);
        float trigger=18.27+.079*(hub.x+2.)+.011*hub.z+.16*sin(hub.z*.81+hub.x*.21)+.75*wave;
        float a=max(0.,t-trigger);
        float light=1.-smoothstep(.10,.243,hub.w);
        float run=frand(seed.z*128.+seed.w*1.8);
        float lift=smoothstep(.84,1.09,g+light*.26)*smoothstep(.0,.74,length(hub.xz-vec2(-.43,.43))-1.)*smoothstep(17.986,18.68,t);
        lift*=smoothstep(-3.7,-.64,hub.z);
        float h=(.41+.91*run)*lift;
        if(lift>.0001){
           float jump=a*(.44-a)*10.87;
           float second=max(.0,a-.44);
           float push=max(.0,a-.24);
           float wind=1.4+.49*run+2.12*seed.w;
           float speed=wind*(.7+1.34*h);
           p.x+=lift*(2.1*a+speed*(.82*push+.37*push*push));
           p.z+=lift*(1.76*seed.x*a+2.1*push*push);
           p.y+=h*max(0.,jump)+h*second*(.4+wind*1.27+1.74*second)+h*.47*sin(push*8.);
           float spin=a*(.37+seed.z)*8.9;
           x.xy=R(spin)*x.xy;normal.xy=R(spin)*normal.xy;
           x.xz=R(spin*.47)*x.xz;normal.xz=R(spin*.47)*normal.xz;
           kinetic=vec2(.0,max(.0,p.y-hub.y));
           float vdist=(view*(p-eye)).z; x*=mix(1.,smoothstep(.44,4.42,vdist),smoothstep(.2,1.21,p.y-hub.y));
        }
    }
    world=p+x*hub.w;
 }
 sm=lightSpace(world);
 vec3 v=view*(world-eye);
 depth=v.z;
 gl_Position=solar?vec4(sm,1.):vec4(v.xy*vec2(1.125,2.)*fl,v.z*.99998-.21,v.z);
}



