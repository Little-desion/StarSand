from pathlib import Path
p=Path('camera.py');s=p.read_text().replace('.795*(h**3','.710*(h**3').replace('1.085*h-.1272','h-.1136')
s=s.replace("exec(Path('slipstream.py').read_text())","exec(Path('slipstream.py').read_text())\nif starttime<48.9 and endtime>40.:exec(Path('groundwind.py').read_text())")
s=s.replace("    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'","""    if 40.003<t<48.75:
        drift=spray(t)
        for b,va,n,row in breezes:b.write(np.ascontiguousarray(drift[row],'f4'))
        batches=batches+breezes
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'""")
p.write_text(s)
p=Path('slipstream.py')
s=p.read_text().replace('.192,.413','.184,.411').replace('.223,.662','.208,.653').replace('.266,.863','.255,.883').replace('.280,1.028','.292,1.073').replace('.291,1.149','.327,1.223').replace('.325,1.207','.339,1.263').replace('.352,1.191','.317,1.211').replace('.353,1.131','.286,1.128').replace("-.019,-.146","-.058,-.138").replace('3.53,3.04','3.63,4.28')
p.write_text(s)
p=Path('bench.py');s=p.read_text().replace('[48.,3.04],[48.43,4.26]','[48.,4.28],[48.43,5.39]').replace(',.001,.108,',',-.057,.096,').replace(',.001,.021,',',-.019,.016,');p.write_text(s)

