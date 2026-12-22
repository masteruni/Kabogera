import sys, os
from PIL import Image, ImageDraw   # grid.py out.jpg cellwidth columns files...
out, w, n, *fs = sys.argv[1:]; w, n = int(w), int(n); h = w*16//9; s = Image.new('RGB', ((w+6)*min(n, len(fs)), (h+6)*-(-len(fs)//n)))
for i, f in enumerate(fs): s.paste(Image.open(f).convert('RGB').resize((w, h), Image.LANCZOS), (i%n*(w+6), i//n*(h+6))); ImageDraw.Draw(s).text((i%n*(w+6)+5, i//n*(h+6)+4), os.path.basename(f)[:-4], fill='white')
s.save(out, quality=90)
