# Replace AI-garbled products in the 5-product tree with the real product photos (real labels).
import sys
from PIL import Image, ImageFilter
C='../09-holiday-concepts/cutouts/'
base=Image.open('images/flatlay-tree-5.png').convert('RGBA')
uv=Image.open(C+'uv.png'); w,h=uv.size; uv=uv.crop((0,0,w,int(h*0.952))); uv=uv.crop(uv.getbbox())
P={'serum':Image.open(C+'serum.png'),'cream':Image.open(C+'cream.png'),'essence':Image.open(C+'essence.png'),'uv':uv}
# (key, centre x, centre y, height, rotation deg)  — tuned against the edited image
SPOTS=[('serum',441,427,300,0),('cream',471,655,128,0)]
out=base.copy()
for k,cx,cy,hh,rot in SPOTS:
    im=P[k]; s=hh/im.height; im=im.resize((max(1,int(im.width*s)),hh),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',im.size,(25,0,8,0)); sh.putalpha(im.split()[3].point(lambda v:int(v*.45)).filter(ImageFilter.GaussianBlur(10)))
    out.alpha_composite(sh,(cx-im.width//2+6,cy-im.height//2+12)); out.alpha_composite(im,(cx-im.width//2,cy-im.height//2))
out.convert('RGB').save('images/flatlay-tree-5-fixed.png')
