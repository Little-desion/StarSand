from pathlib import Path
def patch(f,*changes):
 s=Path('../V22/'+f).read_text()
 for a,b in changes:
    assert a in s,a
    s=s.replace(a,b)
 Path(f).write_text(s)
patch('shot/clock.glsl',
 ('float parcel(float u){','float parcel(float u){\n    float s=max(.0,u-146.);u=min(u,146.);'),
 ('+outflow;','+outflow+.1277*s+.0243*(sqrt(1.+s*s)-1.)+.012*pow(max(.0,s-1.),1.29);'),
 ('+.028*sin(r*13.47-.61*(u-134.))','+.028*sin(r*13.47-.61*(u-134.))*(1.-S(143.01,146.94,u))'))
patch('shot/strand.vert',
 ('float age=max(.0,u-136.41-vary.y*4.45);','float age=max(.0,u-136.41-vary.y*4.45);'),
 ('v.xz=rot(a)*v.xz;',"""v.y+=.006*S(145.,150.,u);
    v.xz=rot(a)*v.xz;"""),
 ('if(gain<.002)return;','''#if CASE==1
    gain*=1.-S(142.,145.72,t);
#elif CASE==2
    gain*=(1.-.61*S(143.1,149.,t))*(1.-S(159.07,165.46,t));
#else
    gain*=1.-S(142.,144.16,t);
#endif
    if(gain<.002)return;'''))
patch('splinters.py',('if family==0 and','if family in (1,3) and startT>145.74:continue\n        if family==0 and'),('if (fam==0','if fam in (1,3) and t>145.74:continue\n            if (fam==0'))

