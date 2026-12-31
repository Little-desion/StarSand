def photo(name):
    im=cv2.imread("assets/"+name,-1)
    hdr=im.dtype==np.float32
    if hdr:im=np.minimum(270.,im).astype('f2')
    obj=ctx.texture((im.shape[1],im.shape[0]),3,np.ascontiguousarray(im[::-1,:,::-1]),dtype='f2' if hdr else 'f1')
    obj.build_mipmaps();obj.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    return obj
from shot.burst import Blast
from src.network import s
blast=Blast(ctx)
sun=photo("sun171.jpg");sun2=photo("sun304.jpg")
nova=Shader("death")
post=Shader("post");bloom=Shader('bloom')
A=sheet(); B=sheet(); C=sheet(depth=True); D=sheet(); G=sheet((w//2,H//2)); Y=sheet(fmt='f1')
def draw(t):
    target=(-.061+.083*s(0.,6.,t),.041+.116*s(3.41,7.,t))
    if t<8:
        nova(A,t,src=sun,corona=sun2,focus=target)
        blast.jet(t,A,target)
    layer=A
    mip(layer);bloom(G,t,src=layer);mip(G)
    post(Y,t,src=layer,soft=G)
    return np.frombuffer(Y.read(components=3,alignment=1),np.uint8).reshape(H,w,3)
