# label textures from the real product photos: colour (x3), alpha = label outline, and a gold-foil mask (gold print reflects like metal)
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
C='../09-holiday-concepts/cutouts/'
L={'essence':((22,268,302,990),(98,80)),'serum':((20,574,342,1032),(100,100)),'uv':((80,118,238,930),(66,8)),'cream':((18,250,764,494),(24,24))}
from scipy import ndimage as nd
def outline(im):   # trace the dark purple label itself, fill the print inside it, trim the edge a little
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(3))).astype(float); d=(a.mean(2)<118)
    d=nd.binary_closing(np.pad(d,60),iterations=20); lab,n=nd.label(d); k=np.argmax(nd.sum(d,lab,range(1,n+1)))+1
    d=nd.binary_fill_holes(lab==k); d=nd.binary_opening(d,iterations=30); d=nd.binary_erosion(d,iterations=5)[60:-60,60:-60]
    return Image.fromarray((np.clip((nd.gaussian_filter(d.astype(float),5)-.5)*4+.5,0,1)*255).astype(np.uint8))
def save(name,im,m):
    a=np.asarray(im).astype(float); gold=np.clip((a[...,0]-a[...,2]-10)/40,0,1)*np.clip((a[...,0]-80)/60,0,1)
    im=im.copy(); im.putalpha(m); im.save(f'tex/{name}.png'); Image.fromarray((gold*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)).save(f'tex/{name}-gold.png')
SHAPE={'essence':((5,6,275,716),(98,84)),'serum':((8,9,314,450),(100,104)),'cream':((5,8,741,238),(26,26))}   # smooth outline inside the crop, corner radii
def smooth(n,im,traced):
    (x0,y0,x1,y1),(rt,rb)=SHAPE[n]; k=3; m=Image.new('L',(im.width*2,im.height*2),0); d=ImageDraw.Draw(m); k*=2; ym=(y0+y1)//2
    d.rounded_rectangle((x0*k,y0*k,x1*k,ym*k),rt*k,fill=255,corners=(True,True,False,False)); d.rounded_rectangle((x0*k,ym*k-2,x1*k,y1*k),rb*k,fill=255,corners=(False,False,True,True))
    m=m.resize(im.size,Image.LANCZOS); a=np.asarray(im); ok=nd.binary_erosion(np.asarray(traced)>200,iterations=4)
    e=np.ones(ok.shape,bool); e[33:-33,30:-30]=False; ok&=~(e&nd.binary_dilation(a.mean(2)>88,iterations=8))
    idx=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True); f=a[tuple(idx)]; f=np.where(ok[...,None],a,np.asarray(Image.fromarray(f).filter(ImageFilter.GaussianBlur(4))))
    f=f.astype(float)
    if n=='essence':   # the photo has a nick in the lower-left border: mirror the clean right border over it
        H,W=f.shape[:2]; X,Y=np.meshgrid(np.arange(W),np.arange(H)); w=(np.clip((150-X)/50,0,1)*np.clip((Y-.72*H)/40,0,1))[...,None]; f=f*(1-w)+f[:,::-1]*w
    return Image.fromarray(f.astype(np.uint8)),m
if __name__=='__main__':
    for n,(b,(rt,rb)) in L.items():
        im=Image.open(C+n+'.png').convert('RGB').crop(b); w,h=im.size
        big=im.resize((w*3,h*3),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2)); t=outline(big); save(n,*(smooth(n,big,t) if n in SHAPE else (big,t)))
    im=Image.open(C+'soap.png').convert('RGB').crop((12,14,588,734)); w,h=im.size
    save('soap',im.resize((w*3,h*3),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2)),Image.new('L',(w*3,h*3),255))
