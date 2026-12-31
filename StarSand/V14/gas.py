def photo(name):
    im=cv2.imread("../V12/assets/"+name,-1)
    hdr=im.dtype==np.float32
    if im.shape[2]==4: im=im[:,:,:3]
    if hdr:im=np.minimum(270.,im).astype('f2')
    obj=ctx.texture((im.shape[1],im.shape[0]),3,np.ascontiguousarray(im[::-1,:,::-1]),dtype='f2' if hdr else 'f1')
    obj.build_mipmaps();obj.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    return obj



sun=photo("sun171.jpg");sun2=photo("sun304.jpg")
def volume():
    side=320
    cache=Path("../V12/assets/ejecta.bin")
    if not cache.exists():
        grid=sheet((side*16,side*(side//16)),fmt="f1")
        prep=Shader("plasma")
        prep(grid,0.,side=float(side))
        data=np.frombuffer(grid.read(components=4,alignment=1),np.uint8).reshape(side//16,side,16,side,4)
        data.transpose(0,2,1,3,4).copy().tofile(cache)
        grid.release()
    obj=ctx.texture3d((side,side,side),4,cache.read_bytes())
    obj.repeat_x=obj.repeat_y=obj.repeat_z=False
    return obj
nebula=volume()
casa=photo('casa.png')
nova=Shader("death")
plasma=sheet()
plasmaSmall=sheet((min(w,1728),min(H,972)))
plasmaIx=-1
def samples(f,n):
    if f>223:return min(n,4)
    if n<9:return n
    if f<111:return 5
    if f<121:return min(12,n)
    if f<163:return n
    if f<192:return min(n,19)
    if f<208:return min(n,10)
    return 4
def radiance(t):
    global plasmaIx,mag,video
    i=int(round(t*30))
    if video is not None:
        video.release();video=None
    if i>=157 and plasmaIx>=0:
        for tex in [sun,sun2,nebula,casa]:tex.release()
        plasmaIx=-7
    if i!=plasmaIx and i<157:
        mag=plasma if t<3.78 else plasmaSmall
        nova(mag,i/30.,src=sun,corona=sun2,gasData=nebula,infrared=casa)
        mip(mag)
        plasmaIx=i
    if i<157:return mag
    return plasma





