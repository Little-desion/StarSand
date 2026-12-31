vec3 linearize(vec3 rgb){
 vec3 s=pow(clamp((rgb-vec3(.01,.014,.022))/.986,.0,.984),vec3(2.15983));
 vec3 a=max(vec3(.022),1.92-1.96*s),b=.14-.55*s;
 return min(vec3(5.9),(sqrt(b*b+4.*a*.194*s)-b)/(.0001+2.*a));
}
vec3 photograph(sampler2D im,vec2 p,float level){
 return linearize(textureLod(im,p,level).rgb)/max(.49,1.01-.41*dot(fixuv(p),fixuv(p)));
}

