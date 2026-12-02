# Simple versions: photo, small logo, one short headline, one quiet line at the bottom. python3 build_simple.py && node render.cjs (in simple/)
F = '../../../brand/fonts/'
CSS = f'''@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1920px;overflow:hidden}} .ab{{position:absolute}}
.hl{{position:absolute;left:0;right:0;top:330px;text-align:center;font:400 112px/1.02 Inst;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.45)}}
.ft{{position:absolute;left:0;right:0;top:1640px;text-align:center;font:600 24px Mont;letter-spacing:.28em;text-transform:uppercase;color:#fff;opacity:.9;text-shadow:0 2px 10px rgba(0,0,0,.5)}}
'''
LOGO = '../../../brand/assets/kabogera-logo-cutout-512.png'
items = [('01-ilang-tulog', 'gift-stack', '<span style="font-size:96px">Ilang tulog <i>na lang?</i></span>'),
         ('02-christmas-morning', 'tree-morning', 'Christmas<br><i>morning glow.</i>'),
         ('03-gingerbread', 'gingerbread', 'Sweet season,<br><i>smooth skin.</i>'),
         ('04-snow-or-sun', 'snow-globe', 'Snow or sun,<br><i>SPF on.</i>'),
         ('05-mistletoe', 'mistletoe-clean', '<span style="display:block;text-align:left;padding-left:70px">Under the<br><i>mistletoe.</i></span>'),
         ('06-simbang-gabi', 'simbang-gabi', 'Simbang Gabi,<br><i>simbang glow.</i>'),
         ('07-see-you-2027', 'new-year', 'See you<br><i>in 2027.</i>')]
for name, img, hl in items:
    open(f'simple/{name}.html', 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera story</title><style>{CSS}</style></head><body><div class="post" id="post">
<img class="ab" src="../full/{img}.png" style="inset:0;width:1080px;height:1920px">
<div class="ab" style="left:0;right:0;top:0;height:700px;background:linear-gradient(180deg,rgba(0,0,0,.45),transparent)"></div>
<div class="ab" style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,rgba(0,0,0,.4),transparent)"></div>
<div class="ab" style="left:490px;top:212px;width:100px;height:100px;border-radius:50%;background:rgba(40,15,60,.55);display:flex;align-items:center;justify-content:center"><img src="{LOGO}" style="width:88px;height:88px"></div>
<div class="hl">{hl}</div>
<div class="ft">Message us to order</div></div></body></html>''')
print('ok')
