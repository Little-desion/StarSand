# Shared observatory space. A tangential travel past the running sand,
# through the glass wall and along the brass uprights towards the lens.
pivot=np.array([8.7,0.,27.306])
route2=knots([
[48.9,-.939,1.115,-1.231,.199,.457,-.028,1.37],
[50.,-.781,.978,-.96,.237,.432,-.047,1.34],
[50.74,-.508,.855,-.824,.19,.342,-.053,1.295],
[51.32,-.262,.823,-.786,.131,.223,-.044,1.24],
[51.95,-.019,.939,-.916,.064,.047,-.008,1.219],
[52.47,.43,1.311,-1.414,-.122,-.214,.049,1.142],
[53.18,1.417,1.918,-2.696,-.254,-.451,.098,1.056],
[53.87,2.436,2.68,-4.79,-.29,-.462,.082,.994],
[54.73,3.632,3.616,-8.141,-.191,-.373,.031,.923],
[55.63,4.649,4.488,-12.856,-.092,-.214,-.025,.895],
[56.57,5.82,5.321,-16.54,-.011,-.091,-.047,.939],
[57.34,6.934,5.634,-17.255,.012,.068,-.031,1.],
[58.06,7.914,5.47,-16.262,.006,.211,.01,1.065],
[59.11,8.631,4.522,-12.324,-.064,.368,.051,1.207],
[60.25,8.68,3.749,-7.16,-.207,.559,.093,1.341],
[61.14,9.914,4.176,-2.182,-.284,.711,.126,1.41],
[61.88,11.41,4.682,1.079,-.294,.784,.112,1.362],
[62.64,12.91,5.366,2.922,-.323,.871,.071,1.28],
[63.6,14.57,6.121,4.17,-.34,.889,.032,1.19],
[64.6,15.54,6.65,5.13,-.35,.91,.0,1.1]])
def lensview(t):
    d=basis(t,route2)
    d["eye"]=tuple(pivot+np.array(d["eye"]))
    return d
def photo(name):
    im=cv2.imread("assets/"+name,-1)
    obj=ctx.texture((im.shape[1],im.shape[0]),3,np.ascontiguousarray(im[::-1,:,::-1]),dtype='f1')
    obj.build_mipmaps();obj.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    return obj
if starttime<63.16:
    crystal=Shader("hour")
    from shot.tide import eroded
    seeds=ctx.program(vertex_shader=Path('shot/rill.vert').read_text(),fragment_shader=Path('shot/rill.frag').read_text())
    rand=np.random.default_rng(2126)
    flows=[]
    for count,subdiv,moving in [(43000,16,1),(36600,11,0),(4840,27,2)]:
        for j in range(5):
            vert,ind=eroded(subdiv,rand,1.42)
            data=rand.uniform(size=(count//5,8))
            data[:,7]=moving
            if moving==0:
                data[:,0]**=.769
            vao=ctx.vertex_array(seeds,[(ctx.buffer(vert),'3f 3f','pos','norm'),(ctx.buffer(data.astype('f')),'4f 4f /i','p','m')],ctx.buffer(ind))
            flows.append((vao,len(data),moving))
    shell=photo('sand_02_diff_2k.jpg')
    facet=photo('sand_02_nor_gl_2k.jpg')
    optics=Shader('focal')
    if starttime<51.66:
        tide=Shader('water')
if endtime>54.:
    moon=cv2.imread('assets/lroc_color_16bit_srgb_4k.tif',-1).astype('f')/65535.
    satmap=ctx.texture((4096,2048),3,np.ascontiguousarray(moon[::-1,:,::-1]).astype('f2'),dtype='f2')
    del moon
    satmap.build_mipmaps()
    zmap=cv2.imread('assets/ldem_16.tif',-1)
    dem=ctx.texture((5760,2880),1,np.ascontiguousarray(zmap[::-1]),dtype='f4')
    dem.build_mipmaps()
    scope=Shader('telescope')
# Two optical axes take over from one another inside the actual glass.
luna=knots([
[60.,.041,.023,.217,.56],
[61.,-.023,.041,.251,.68],
[61.85,-.085,.019,.298,.84],
[62.62,-.104,-.027,.345,.99],
[63.34,-.087,-.096,.428,1.073],
[63.94,-.043,-.238,.574,1.162],
[64.56,.021,-.618,.888,1.282],
[65.23,.108,-1.232,1.438,1.433],
[66.14,.252,-2.111,2.309,1.579],
[67.3,.41,-3.353,3.541,1.613],
[68.41,.64,-4.58,4.783,1.64]])
if endtime>64.11:
    exec(Path('quench.py').read_text())
def glass(t):
    d=lensview(min(63.,t))
    if t<51.66:beach(t)
    if t>49.42 and t<63.16:
        Q.clear(depth=1.)
        crystal(Q,t,grainMap=shell,nrm=facet,skyMap=sky,**d)
        if t<58.79:
            Q.use();ctx.enable(gl.DEPTH_TEST);ctx.depth_func='<'
            for k,value in dict(**d,t=t,H=float(H)).items():
                if k in seeds:seeds[k].value=value
            dust.use(0);seeds['dust'].value=0
            for vao,n0,category in flows:
                if category==0 and t>53.3:continue
                vao.render(gl.TRIANGLES,instances=n0)
            ctx.disable(gl.DEPTH_TEST)
        mip(Q)
        optics(D,t,src=Q)
    if t<51.66:
        mip(B);mip(D)
        tide(R,t,src=B,tex=D)
        return R
    if t<=54.:return D
    if t<64.11:
        p=luna(max(t,60.))
        scope(R,t,src=D,aux=Q,skyMap=sky,satMap=satmap,relief=dem,moonPose=tuple(p[:3]),phaseAngle=p[3],**d)
    if t<64.11:return R
    return smelt(t)





