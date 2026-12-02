# Kabogera Christmas: original concepts (inspired by festive commercial posts, not copied). python3 build.py && node render.cjs
F = '../../brand/fonts/'
CSS = f'''@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Retro;src:url("{F}Gloock-normal-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-800.woff2");font-weight:800}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1350px;overflow:hidden}} .ab{{position:absolute}} .bg{{position:absolute;inset:0;width:1080px;height:1350px}}
.gold{{background:linear-gradient(180deg,#fff4d8 0%,#f3d58f 45%,#c99a4b 78%,#f6dfa6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 12px rgba(0,0,0,.35))}}
.cap{{font:600 17px Mont;letter-spacing:.3em;text-transform:uppercase}}
.bar{{position:absolute;left:70px;right:70px;bottom:46px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(243,213,143,.55);padding-top:18px}}
'''
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
def page(name, img, body, ink='#fbf1df'):
    bar = f'<div class="bar"><div style="display:flex;align-items:center;gap:12px"><img src="{LOGO}" style="width:64px;height:64px"><span class="cap" style="color:{ink}">Kabogera Beauty 美</span></div><span class="cap" style="color:#f3d58f">Message us to order</span></div>'
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera Christmas</title><style>{CSS}</style></head><body><div class="post" id="post"><img class="bg" src="full/{img}.png"><div class="ab" style="left:0;right:0;bottom:0;height:200px;background:linear-gradient(0deg,rgba(20,6,26,.75),rgba(20,6,26,0))"></div>{body}{bar}</div></body></html>')

# 01 · Parol — "Maligayang PASKO" with a spaced, engraved feel
page('01-maligayang-pasko.html', 'parol', '''
<div class="ab cap" style="left:0;right:0;top:58px;text-align:center;color:#e8d6f5">From the Kabogera family</div>
<div class="ab" style="left:0;right:0;top:92px;text-align:center;font:italic 400 96px/1 Inst;color:#fbf1df">Maligayang</div>
<div class="ab gold" style="left:0;right:0;top:178px;text-align:center;font:400 170px/1 Retro;letter-spacing:.12em;padding-left:.12em">PASKO</div>''')

# 02 · Noche Buena — bold, playful Taglish
page('02-noche-buena.html', 'noche-buena', '''
<div class="ab" style="left:0;right:0;top:0;height:330px;background:linear-gradient(180deg,rgba(60,4,14,.7),rgba(60,4,14,0))"></div>
<div class="ab cap" style="left:0;right:0;top:56px;text-align:center;color:#f3d58f">Noche Buena 2026</div>
<div class="ab" style="left:0;right:0;top:92px;text-align:center;font:800 108px/1 Mont;letter-spacing:-.03em;color:#fbf1df">Full table.</div>
<div class="ab gold" style="left:0;right:0;top:196px;text-align:center;font:italic 400 124px/1 Inst">Full glow.</div>''')

# 03 · Ornament jewel box — quiet luxury line
page('03-best-gift-inside.html', 'ornament-box-clean', '''
<div class="ab cap" style="left:0;right:0;top:92px;text-align:center;color:#f6dfa6">The Holiday Edit</div>
<div class="ab" style="left:0;right:0;top:132px;text-align:center;font:400 104px/1.02 Inst;color:#fbf1df">The best gift<br>is <i class="gold" style="padding-right:8px">inside.</i></div>
<div class="ab" style="left:0;right:0;top:1150px;text-align:center;font:600 24px Mont;color:#fbf1df;letter-spacing:.03em">Renew &amp; Resurfacing Night Cream · 10 g</div>''')

# 04 · Unwrapping — big two-weight headline, left aligned
page('04-unwrap-your-glow.html', 'unwrapping', '''
<div class="ab" style="left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(25,8,40,.65),rgba(25,8,40,0))"></div>
<div class="ab cap" style="right:70px;top:66px;text-align:right;color:#e8d6f5">Perfect Skin Essentials Set</div>
<div class="ab" style="right:66px;top:98px;text-align:right;font:800 118px/.92 Mont;letter-spacing:-.04em;color:#fbf1df">Unwrap</div>
<div class="ab gold" style="right:70px;top:200px;text-align:right;font:italic 400 112px/1 Inst">your glow.</div>''')
print('ok')
