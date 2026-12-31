from pathlib import Path
f=Path('shot/comet.glsl')
if not Path("studies/early.glsl").exists():Path("studies/early.glsl").write_text(f.read_text())
s=Path("studies/early.glsl").read_text()
s=s.replace("milky*(.37+1.3*belt+chi)","milky*(.17+.83*belt+.63*chi)")
s=s.replace(".024+.004*cool+.012*flee",".023-.005*cool+.004*flee")
s=s.replace(".436+.207*knot+.382*cool+.081*slow",".321+.178*knot+.019*cool+.043*slow")
s=s.replace("vec2(-.536,.69)","vec2(-.276,.782)").replace("1.14)*1.37","1.16)*1.55")
s=s.replace("float main0=length(uv+.36*w.xy+.213*m.xy+.093*h0.yz);","""vec2 tug=.271*w.xy+.146*m.xy+.073*h0.yz;
        float main0=length((uv+tug)*vec2(1.19,.963));""")
s=s.replace("float other=length(uv+vec2(-.276,.782)+.146*w.xz+.129*m.wz);","""vec2 sibling=uv+vec2(-.276,.782)+.143*w.xz+.097*m.wz;
        sibling+=vec2(.359*sin(1.6*x-.242*dt),.183*sin(.817*x-.41*dt));
        float other=length(sibling);""")
s=s.replace("ga(other*2.81)*(.19+.94*branch)","ga(other*4.38)*(.29+.94*branch)")
s=s.replace("float pressure=1.+2.86*ga","float pressure=1.+2.13*ga")
s=s.replace("c+=tr*fire*veil*pressure*(1.13-.61*cool+.12*flee);","""float edging=ga((main0-rad)*17.)*(.11+1.53*lace)*exp(-.37*slow)*S(-1.18,.23,x);
        fire*=vec3(.662,.421,.104);
        fire+=edging*vec3(2.09,.492,.024);
        fire+=vec3(.573,1.12,1.826)*double0*(.97+.92*lace);
        fire+=milk*(ga(main0*8.)*knot+.231*double0)*2.2;
        fire*=1.-.62*S(147.92,152.44,t);
        c+=tr*fire*veil*pressure*(.736-.16*cool-.211*flee);""")
s=s.replace("(.81+.24*cool)","(1.71+.89*cool)")
s=s.replace("float boost=ga((t-145.054)*1.27);","float boost=ga((t-145.174)*2.66);")
s=s.replace("float breach=S(.012,.213+advance*.116","float breach=S(.023,.219+advance*.167")
s=s.replace("float coat=mix(1.,breach,advance);","float coat=mix(1.,breach,advance)*(.581+.42*boost);")
s=s.replace("vec3 glow=carbon(clamp(.461+.53*u.z+.35*f.y+.86*density,.134,3.6));","""vec3 glow=carbon(clamp(.298+.441*u.z+.316*f.y+.48*density,.094,2.6));
        glow*=vec3(.717,.408,.098);""")
s=s.replace("(.19+boost*.931+.47*radius)","(.047+boost*.981+.49*radius)").replace("(.06+.63*boost)","(.151+.46*boost)")
s=s.replace("c+=tr*wire*glow*factor*coat;","""float channel=ga(length((p.yz-endp.yz)*vec2(.84,1.))*11.);
        float rolling=ga((.78*a.w+.533*u.z+.46*f.a+.213*k.x)*8.37);
        glow*=.306+.96*rolling+.881*edge;
        glow*=1.-.86*channel;
        c+=tr*wire*glow*factor*coat*(.51+1.42*boost);""")
f.write_text(s)

