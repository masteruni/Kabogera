import sys, glob, os
from PIL import Image, ImageDraw
out, w, *fs = sys.argv[1:]; w = int(w); ims = [Image.open(f).convert('RGB') for f in fs]; h = w*16//9; s = Image.new('RGB', ((w+8)*len(ims), h+18), 'black')
for i, (f, im) in enumerate(zip(fs, ims)): s.paste(im.resize((w, h)), (i*(w+8), 18)); ImageDraw.Draw(s).text((i*(w+8)+4, 3), os.path.basename(f), fill='white')
s.save(out, quality=90)
