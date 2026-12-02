# Kabogera "MORE ___" Christmas Stories (campaign style: flat colour, playful prop, big white condensed type). python3 build.py && node render.cjs
F = '../../brand/fonts/'
CSS = f'''@font-face{{font-family:Anton;src:url("{F}Anton-normal-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1920px;overflow:hidden}} .ab{{position:absolute}}
.t{{position:absolute;font:400 150px/.92 Anton;color:#fff;letter-spacing:.005em;text-transform:uppercase}}
.v{{writing-mode:vertical-rl;transform:rotate(180deg)}}
.logo{{position:absolute;left:70px;bottom:270px;display:flex;align-items:center;gap:12px}} .logo img{{width:64px;height:64px}} .logo span{{font:600 26px Mont;letter-spacing:.18em;color:#fff}}
.logo,.cta{{text-shadow:0 2px 10px rgba(0,0,0,.45)}} .cta{{position:absolute;right:70px;bottom:286px;font:600 24px Mont;letter-spacing:.12em;color:#fff;text-transform:uppercase;opacity:.9}}
'''
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
def page(name, img, body):
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera MORE</title><style>{CSS}</style></head><body><div class="post" id="post"><img class="ab" src="full/{img}.png" style="inset:0;width:1080px;height:1920px">{body}'
                          f'<div class="logo"><img src="{LOGO}"><span>KABOGERA</span></div><div class="cta">Message us to order →</div></div></body></html>')
page('01-more-glow.html', 'glow', '<div class="t" style="right:70px;top:250px;text-align:right;font-size:170px">More<br>glow</div>')
page('02-more-cheer.html', 'cheer', '<div class="t v" style="left:70px;top:330px;font-size:190px">More</div><div class="t v" style="right:70px;top:330px;font-size:190px;transform:none">Cheer</div>')
page('03-more-together.html', 'together', '<div class="t" style="left:70px;top:1210px">More<br>together</div>')
page('04-more-sparkle.html', 'sparkle', '<div class="t" style="left:70px;top:1210px">More<br>sparkle</div>')
page('05-more-fresh.html', 'fresh', '<div class="t" style="left:70px;top:250px">More<br>fresh</div>')
page('06-more-spf.html', 'spf', '<div class="t v" style="left:70px;top:420px;font-size:200px">More</div><div class="t v" style="right:70px;top:420px;font-size:200px;transform:none">SPF</div>')
page('07-more-smooth.html', 'smooth', '<div class="t v" style="right:80px;top:560px;font-size:180px;transform:none">More smooth</div>')
print('ok')
