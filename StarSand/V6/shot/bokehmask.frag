uniform float focus;
void main(){
 vec4 grain=textureLod(src,uv,.0);
 float z=textureLod(aux,uv,.0).a;
 float m=ease(5.112,5.326)*(1.-ease(7.99,8.45))*(1.-S(.322,.56,grain.w/focus));
 float alpha=(.72+.28*ease(5.68,6.59))*S(2.96,5.44,grain.a)*m*(1.-S(-.016,.008,grain.a-z));
 frag=vec4(grain.rgb*alpha,alpha);
}

