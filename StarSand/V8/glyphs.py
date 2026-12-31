from PIL import Image,ImageDraw,ImageFont
import cv2,numpy as np
letters="一粒沙的宇宙史"
im=Image.new("L",(4096,640),0)
face=ImageFont.truetype("../cache/NotoSerifCJKsc-Medium.otf",464)
pen=ImageDraw.Draw(im)
for i,ch in enumerate(letters):
    pen.text((2048+(i-3)*567,308),ch,fill=255,anchor='mm',font=face,stroke_width=5)
a=np.array(im)[::-1].copy()
binary=(a>127).astype('u1')
inside=cv2.distanceTransform(binary,cv2.DIST_L2,5)
outside=cv2.distanceTransform(1-binary,cv2.DIST_L2,5)
np.save('assets/glyphs.npy',(inside-outside+(a/255.-.5)*.277).astype('f2'))

