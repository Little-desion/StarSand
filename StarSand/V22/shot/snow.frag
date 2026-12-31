#version 410 core
in vec2 st;
flat in vec4 shape,shade,properties;
out vec4 frag;
void main(){
    vec2 f=mat2(properties.x,-properties.y,properties.y,properties.x)*st;
    float d=shape.x*(1.-.46*shape.z);
    float r=max(abs(f.x),abs(f.y)*.866025+abs(f.x)*.5);
    float face=.21*sin(7.84*f.x+shade.z*12.7+sin(f.y*4.))+.067*sin(f.y*18.+14.*shade.w);
    float w=mix(.39,.055,d);
    float alpha=shape.y*(1.-smoothstep(.791-w,.80+w,r+d*face));
    if(alpha<.001)discard;
    float phi=atan(f.y,f.x);
    float light=shade.x+d*(.19*cos(3.*phi+shade.w*4.)-.136*sign(f.x)+.138*f.y);
    float top=smoothstep(.348,.831,light);
    vec3 sky=mix(vec3(.022,.061,.127),vec3(.87,1.31,1.73),top);
    sky*=.59+.61*shade.z;
    sky+=vec3(1.53,1.41,1.23)*smoothstep(.931,1.21,light);
    vec3 salt=mix(vec3(.035,.017,.006),vec3(.51,.231,.087),shade.w*shade.w)*(.71+.73*light);
    vec3 surface=mix(sky,salt,shade.y);
    frag=vec4(surface*alpha,alpha);
}

