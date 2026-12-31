from scene import *
p,g,m=load()
x,y,z=m[:,:,:3].transpose(2,0,1)
h=y-level(x,z)
def sel():
 end=405;a=126
 ok=(abs(z[end])<6)&(abs(x[end])<12)&(g[:,3]>.156)&(g[:,3]<.227)&(abs(x[a])<12)&(abs(z[a])<6)&(h[end]>.21)&(g[:,7]>.155)
 for j in np.argsort((x[end]-x[a])*ok)[-20:]:
    print(j,np.round(g[j,[3,7]],2),x[120:354:30,j].round(1),z[120:354:30,j].round(1),h[120:354:30,j].round(1))
if __name__=='__main__':sel()
