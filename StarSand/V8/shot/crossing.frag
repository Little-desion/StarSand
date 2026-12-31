//BANK
uniform sampler2D rocks;
void main(){
 vec2 p=fixuv(uv);
 vec3 rd=cameraRay(uv);
 vec4 grains=textureLod(rocks,uv,.0);
 vec4 land=textureLod(src,uv,0.);
 vec2 epic=mix(vec2(-.059,-.022),vec2(.108,.04),ease(1.51,5.97));
 float bed=land.a;
 float air=dot(rd,normalize(sun));
 float beam=length(rd-sun);
 float angle=sin(.5*t-2.7);
 vec2 a=p-epic;
 vec3 nova=textureLod(aux,uv,0.).rgb;
 float r=length(a);
 float d=dot(a,vec2(-.76,.65));
 float clock=t-4.81;
 vec3 pos=vec3(a/(.451+.27*clock)+vec2(-.49,.311)*clock,.32*clock);
 float wind=fb(pos*2.6+.6*V(pos*4.3));
 float gas=fb(pos*vec3(6.9,13.9,9.1)+wind*3.);
 float cloud=(.42*wind+.58*gas);
 float passage=ease(3.83,5.072);
 float glimmer=ga((t-5.32)*2.);
 float drift=S(4.617,5.63,t+.48*d+.45*(cloud-.48));
 float forest=exp(-max(0.,t-4.03)*1.71);
 vec3 c=nova*mix(1.,.049,passage);
 c*=mix(vec3(1.),vec3(.68,.758,1.14),passage);
 c+=vec3(1.64,.68,.31)*(.14*exp(-r*6.7)+4.67*ga(r*29.))*passage;
 c+=vec3(.006,.012,.025)*passage;
 vec3 back=vec3(.00092,.0034,.0091)+vec3(.033,.017,.009)*pow(1.87*cloud,2.7)*(.38+.29*glimmer);
 back+=vec3(.21,.138,.069)*(.36+.6*gas)*exp(-beam*4.);
 c=mix(c,back,drift);
 float tau=S(5.37,6.18,t+.23*d+.59*(cloud-.51));
 float haze=ga((t-5.667)*1.751);
 vec3 rays=vec3(1.22,.57,.149)*(.012/(.008+beam*beam)+4.5*ga(beam*31.));
 vec3 copper=vec3(1.48,.576,.106);
 vec3 soot=copper*pow(max(.0,1.81*cloud),4.1)*(.097+.99*exp(-beam*7.3));
 c=mix(c,land.rgb,tau);
 c+=haze*(.316*soot+.694*rays);
 float z=focus*bed/max(.0001,mix(bed,focus,tau));
 float sandHaze=ga((t-6.35)*.92)*S(.35,1.6,cloud*1.47)*.51;
 c+=vec3(.923,.47,.21)*sandHaze*(.1+.58*exp(-beam*7.));
 if(grains.a<3500. && (grains.a<bed || tau<.999)){
    float enter=S(3.18,3.7,t)*S(2.19,4.42,grains.a);
    float front=ease(5.112,5.326)*(1.-ease(7.99,8.45))*(1.-S(.322,.56,grains.w/focus));
    enter*=1.-front;
    if(grains.a>bed)enter*=1.-S(0.,.53,tau);
    float mist=sat((grains.a-4.)/43.);
    float opacity=mix(1.-mist*.673,1.,ease(5.73,6.81));
    c=mix(c,grains.rgb+mist*.31*(haze*soot+vec3(.12,.072,.046)),enter*opacity);
    z=mix(z,grains.a,S(.0,.55,enter));

 }
 if(t>18.13){
    float time=t+.26*(cloud-.49)+.41*p.y-.11*p.x;
    float dr=S(19.73,21.54,time);
    float crest=S(20.38,22.01,time);
    float sky=S(25.,60.,bed);
    float heat=ga((t-20.48)*1.52);
    float rock=1.-smoothstep(2.,16.,bed);
    float tau=max(sky*dr,crest*(1.-rock));
    tau=max(tau,S(21.54,22.311,t));
    float w=S(18.94,20.776,t);
    float light=S(19.625,21.42,t);
    c*=mix(vec3(1.),vec3(.14,.196,.314),w*(1.-sky));
    c+=vec3(1.14,.545,.191)*heat*(.11*sky+.053*cloud+exp(-beam*4.)*.226);
    float backlight=.078/(.016+beam*beam*3.7);
    c+=heat*vec3(.78,.376,.095)*backlight*(.24+.87*cloud);
    vec3 disc=textureLod(aux,uv,2.26*(1.-crest)).rgb;
    c=mix(c,disc,tau);
    z=mix(z,focus,S(.0,.87,tau));
 }
 frag=vec4(c,max(.012,z));
}



