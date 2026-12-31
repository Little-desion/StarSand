#version 410 core
uniform float t,H;
in vec4 a,b;
out vec2 st;
flat out vec4 data;
flat out vec4 tone;
void main(){
    float time=t-39.46;
    float wind=smoothstep(37.56,39.53,t)*(1.-smoothstep(39.53,41.533,t));
    float z=a.z+1.17-1.13*time;
    if(z<.063||z>3.74||wind<.001){gl_Position=vec4(4.,4.,0.,1.);return;}
    float j=a.x*2.+a.z*3.14;
    float x=a.x+(.363+.124*b.x+.071*sin(j))*time+.068*sin(.96*time+j);
    float y=a.y-.058*a.x-.083*sin(1.98*x+3.46*a.z)+.24*sin(a.x+time*.86+.74*a.z)-(.13+.106*b.y)*time-.082*time*time;
    float lens=1.092;
    vec2 c=vec2(x,y)*lens/z;
    float radius=.614*a.w*lens/z;
    float focus=1.746-.869*smoothstep(37.34,39.33,t)+.72*smoothstep(39.76,41.87,t);
    float blur=(.00538+.004*smoothstep(39.5,40.8,t))*abs(1./focus-1./z)+.72/H+.0037*smoothstep(39.8,40.71,t);
    float sharp=radius/(blur+radius);
    float width=radius+blur;
    vec2 k=vec2(2*(gl_VertexID&1)-1,2*(gl_VertexID>>1)-1);
    float angle=b.w*31.43+t*(b.x-.5)*3.309;
    vec2 u=k*vec2(1.+sharp*.24,1.-.33*sharp*b.y);
    vec2 proj=mat2(cos(angle),sin(angle),-sin(angle),cos(angle))*u;
    float strength=wind*(.361-.139*smoothstep(38.,39.5,t))*smoothstep(.09,.38,z)*(1.-smoothstep(1.75,3.725,z));
    float earth=smoothstep(39.81,41.36,t+.58*(b.z-.52));
    st=1.9*k;
    data=vec4(strength,sharp,b.x,b.z);
    tone=vec4(earth,b.w,sin(angle),cos(angle));
    gl_Position=vec4((c+proj*width*1.9)*vec2(1.125,2.),0.,1.);
}

