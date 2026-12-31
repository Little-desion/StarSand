from copper import follow,geometry
from boxmesh import shape
strip=[fs('bank.glsl'),fs('stage.glsl')]
plats=common+ramp+''.join(strip)+fs('alloy.glsl')
tracks=ctx.program(vertex_shader=fs("track.vert"),fragment_shader=plats+fs('track.frag'))
mapDepth=ctx.program(vertex_shader=fs('track.vert'),fragment_shader='#version 410 core\nvoid main(){}')
groundCopper=square(''.join(strip)+fs('path.frag'))
floorImage=sheet((w//2,H//2),depth=True)
shadow=ctx.depth_texture([2456 if w>1102 else 1492]*2);shadow.compare_func=''
shadow.repeat_x=shadow.repeat_y=False
shadebuffer=ctx.framebuffer(depth_attachment=shadow)
rows=[]
# Bin immutable geometry by its time on screen. The lift reveals neighbouring rows at 106s.
for unit,pieces in enumerate(geometry()):
    vert,ind=shape(unit)
    normals=ctx.buffer(vert);idx=ctx.buffer(ind)
    m=pieces[:,6]<10
    x=np.abs(pieces[:,0])
    z=pieces[:,2]
    group=np.where(m,np.where(z<24.,0,1),np.where(x<4.25,2,np.where(x<16,3,4)))
    for g in range(5):
        data=np.ascontiguousarray(pieces[group==g])
        if len(data)==0:continue
        print('batch',unit,g,len(data),len(data)*len(ind)//3) if arg.part=='show' else None
        placement=ctx.buffer(data)
        sub=[(normals,'3f 3f','loc','axis'),(placement,'3f 3f 4f 1f /i','hub','extent','feature','phase')]
        cams=[ctx.vertex_array(q,sub,idx,skip_errors=True) for q in [tracks,mapDepth]]
        rows.append([cams,len(data),unit,g])
def optic(p,t,sun,f,num,settings):
    f.use()
    uniform(p,dust=dust,field=field,occ=shadow if num!=2 else field,passId=num,t=t,shift=tuple(sun),res=size,**settings)
    for vas,count,i,group in rows:
       # All transitions occur outside the camera and the floor reflection.
       if group>=2 and t<96.15:continue
       if group==0 and t>105.15:continue
       if group==1 and t>106.43:continue
       if group==4 and t<102.11:continue
       if num==1 and group==4:continue
       if num==2 and group==4:continue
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
    return settings['focus'],.006419+.0013*ease(94.,95.77,t)-.00484*ease(95.31,98.4,t)+.00052*ease(100.,101.44,t)-.001464*ease(102.,104.54,t)+.001247*ease(106.24,107.16,t)-.001007*ease(108.1,109.9,t)

