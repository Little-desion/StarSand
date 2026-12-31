from pathlib import Path
s=Path('glide.py').read_text()
s=s[:s.index('def draw(t):')]+Path('film.py').read_text().replace('#CARRY',Path('carry.py').read_text()).replace('#RUSH',Path('rush.py').read_text() if Path('FULL').exists() else 'def samples(f,n):return min(n,4) if f<366 or f>537 else n').replace('#ENTRY',Path('interior.py').read_text()).replace('#LAND',Path('land.py').read_text())+'\n'+s[s.index('if arg.snap:'):]
s=s.replace("default=255","default=2220").replace("'-crf','15'","'-crf','14'").replace("if arg.aa>1:","if arg.aa>1 and (3.46<=f/30.<37.79 or 37.8<f/30.<68. or 68.<f/30.<73.5):")
s=s.replace('for sub in range(arg.aa):','count=samples(f,arg.aa)\n            for sub in range(count):'.replace('\\\n','\n')).replace('(sub+.5)/arg.aa','(sub+.5)/count').replace('(sm/arg.aa+','(sm/count+')
Path('cine.py').write_text(s)








