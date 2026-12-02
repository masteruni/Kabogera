# Kabogera campaign Stories set 2: same look as ads/18, free headlines. python3 build.py && node render.cjs
F = '../../brand/fonts/'
CSS = f'''@font-face{{font-family:Anton;src:url("{F}Anton-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1920px;overflow:hidden}} .ab{{position:absolute}}
.t{{position:absolute;font:400 140px/.92 Anton;color:#fff;text-transform:uppercase}}
.t i{{font:italic 400 1.05em/.9 Inst;text-transform:none;color:#f3d58f}}
.lil i{{color:#4a2370}} .v{{writing-mode:vertical-rl;transform:rotate(180deg)}}
.logo{{position:absolute;left:70px;top:226px;display:flex;align-items:center;gap:12px}} .logo img{{width:64px;height:64px}} .logo span{{font:600 26px Mont;letter-spacing:.18em;color:#fff}}
.logo,.cta{{text-shadow:0 2px 10px rgba(0,0,0,.45)}} .cta{{position:absolute;right:70px;top:246px;font:600 24px Mont;letter-spacing:.12em;color:#fff;text-transform:uppercase;opacity:.9}}
'''
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
def page(name, img, body):
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera story</title><style>{CSS}</style></head><body><div class="post" id="post"><img class="ab" src="full/{img}.png" style="inset:0;width:1080px;height:1920px">{body}'
                          f'<div class="logo"><img src="{LOGO}"><span>KABOGERA</span></div><div class="cta">Message us to order →</div></div></body></html>')
page('01-unboxing-season.html', 'unboxing', '<div class="t lil" style="left:70px;top:350px">Unboxing<br><i>season.</i></div>')
page('02-tucked-in.html', 'tucked', '<div class="t" style="left:70px;top:350px;font-size:120px">Tucked in<br>for the<br><i>holidays.</i></div>')
page('03-disco-skincare.html', 'disco', '<div class="t" style="left:70px;top:350px;font-size:116px">Disco,<br>but make it<br><i>skincare.</i></div>')
page('04-snow-day.html', 'snow', '<div class="t lil" style="left:0;right:0;top:350px;text-align:center">Snow day,<br><i>glow day.</i></div>')
page('05-made-with-love.html', 'love', '<div class="t lil" style="left:0;right:0;top:1560px;text-align:center;font-size:130px">Made with <i>love.</i></div>')
page('06-party-proof.html', 'party', '<div class="t v" style="left:70px;top:420px;font-size:210px">Party proof</div>')
page('07-paskong-glowing.html', 'parol', '<div class="t lil" style="left:70px;top:430px;font-size:132px">Paskong<br><i>glowing.</i></div>')
print('ok')
