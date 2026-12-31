"""Estimate the added front's occlusion, measured in linear light before lens effects."""
import numpy as np
import moderngl as gl
from shot.front import Front
ctx=gl.create_standalone_context(require=410)
size=1920,1080
fr=Front(ctx,gl,size)
dst=ctx.simple_framebuffer(size,dtype='f2')
rows=[]
for t in [3.4,3.66,3.83,4.,4.1667,4.33,4.46,4.7,4.9,5.,5.2,5.4,5.6,5.8,6.,6.25,6.6,6.87]:
    dst.use()
    dst.clear(0.,0.,0.,0.)
    fr.draw(dst,float(t))
    a=np.frombuffer(dst.read(components=4,dtype='f2'),np.float16).reshape(1080,1920,4)[:,:,3].astype('f4')
    center=a[360:720,640:1280]
    # Alpha is premultiplied over clear. It measures the new layer only.
    rows.append([t,a.mean(),center.mean(),np.mean(a>.9),np.mean(a<.02)])
v=np.array(rows)
print("seconds mean_alpha center_alpha share_above_.9 share_below_.02")
np.savetxt('checks/density.tsv',v,delimiter='\t',fmt='%.4f',header='seconds mean_alpha center_alpha share_above_.9 share_below_.02')
print(np.round(v,3))
