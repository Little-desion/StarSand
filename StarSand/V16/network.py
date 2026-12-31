from copper import follow,geometry
from boxmesh import shape
strip=[fs('bank.glsl'),fs('stage.glsl')]
plats=common+ramp+''.join(strip)
tracks=ctx.program(vertex_shader=fs("track.vert"),fragment_shader=plats+fs('track.frag'))
mapDepth=ctx.program(vertex_shader=fs('track.vert'),fragment_shader='#version 410 core\nvoid main(){}')
groundCopper=square(''.join(strip)+fs('path.frag'))
floorImage=sheet((w//2,H//2),depth=True)
shadow=ctx.depth_texture([2456 if w>1102 else 1492]*2);shadow.compare_func=''
shadow.repeat_x=shadow.repeat_y=False
shadebuffer=ctx.framebuffer(depth_attachment=shadow)
rows=[]
for unit,data in enumerate(geometry()):
    vert,ind=shape(unit)
    normals=ctx.buffer(vert)
    placement=ctx.buffer(data)
    idx=ctx.buffer(ind)
    sub=[(normals,'3f 3f','loc','axis'),(placement,'3f 3f 4f 1f /i','hub','extent','feature','phase')]
    cams=[ctx.vertex_array(q,sub,idx,skip_errors=True) for q in [tracks,mapDepth]]
    rows.append([cams,len(data)])
def optic(p,t,sun,f,num,settings):
    f.use()
    uniform(p,dust=dust,field=field,occ=shadow if num!=2 else field,passId=num,t=t,shift=tuple(sun),res=size,**settings)
    for i,(vas,count) in enumerate(rows):
       p['unit'].value=i
       vas[int(num==2)].render(gl.TRIANGLES,instances=count)
def wires(t,sub):
    settings=project(follow(t),sub,H)
    eye=settings['eye']
    sh=np.array([eye[0],.0,eye[2]+7.71])
    ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
    shadebuffer.clear(depth=1.)
    optic(mapDepth,t,sh,shadebuffer,2,settings)
    floorImage.clear(depth=1.)
    if t<110.6:optic(tracks,t,sh,floorImage,1,settings)
    mip(floorImage)
    scene.use();scene.clear(depth=1.)
    ctx.disable(gl.DEPTH_TEST)
    groundCopper(t,settings,shift=tuple(sh),occ=shadow,floorImage=floorImage)
    ctx.enable(gl.DEPTH_TEST)
    optic(tracks,t,sh,scene,0,settings)
    ctx.disable(gl.DEPTH_TEST)
    return settings['focus'],.014+ease(94.,95.77,t)*.0038-.012*ease(96.,99.2,t)+.003*ease(100.,101.44,t)-.0053*ease(102.,105.,t)

