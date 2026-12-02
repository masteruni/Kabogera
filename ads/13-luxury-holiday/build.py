# Kabogera holiday, luxury minimal: one product, generous space, quiet palette, one serif + one tracked sans.
# python3 build.py && node render.cjs
F = '../../brand/fonts/'
C = 'cut/'
CSS = f'''@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Sans;src:url("{F}DMSans-latin.woff2");font-weight:100 1000}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1350px;overflow:hidden}} .ab{{position:absolute}}
.cap{{font:500 15px Sans;letter-spacing:.32em;text-transform:uppercase}}
.hl{{font:400 76px/1.02 Inst;letter-spacing:-.01em}}
.sub{{font:400 19px/1.6 Sans;letter-spacing:.04em}}
.prod{{position:absolute;filter:drop-shadow(0 28px 26px rgba(30,12,36,.22)) drop-shadow(0 6px 6px rgba(30,12,36,.12))}}
.floor{{position:absolute;border-radius:50%;filter:blur(18px)}}
'''
PAL = {'ivory': ('#f5f1ea', '#2b1530', '#b8955a', 'radial-gradient(ellipse 70% 55% at 50% 52%, #fbf8f3 0%, #f2ece3 70%, #ebe3d7 100%)'),
       'champ': ('#e9dfcf', '#2b1530', '#9c7a43', 'radial-gradient(ellipse 70% 55% at 50% 52%, #f3ebde 0%, #e6dac6 70%, #ddcfb7 100%)'),
       'aub':   ('#24112a', '#f3ead9', '#c9a86a', 'radial-gradient(ellipse 65% 50% at 50% 50%, #3a1c42 0%, #24112a 65%, #180b1c 100%)')}
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
def page(name, pal, body):
    bg, ink, gold, grad = PAL[pal]
    frame = f'<div class="ab" style="inset:36px;border:1px solid {gold};opacity:.45"></div>'
    head = f'<div class="ab cap" style="left:0;right:0;top:78px;text-align:center;color:{ink};opacity:.8">Kabogera Beauty <span style="letter-spacing:0">美</span></div>'
    foot = f'<div class="ab cap" style="left:0;right:0;bottom:74px;text-align:center;color:{ink};opacity:.55;font-size:13px">The Holiday Edit · 2026</div>'
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera luxury holiday</title><style>{CSS}</style></head><body><div class="post" id="post" style="background:{grad}">{frame}{head}{body.replace("INK", ink).replace("GOLD", gold)}{foot}</div></body></html>')
def prod(k, cx, bottom, h=None, w=None, rot=0):
    from PIL import Image
    iw, ih = Image.open(C + k + '.png').size; s = (h / ih) if h else (w / iw); W, H = iw * s, ih * s
    return (f'<div class="floor" style="left:{cx-W*0.55:.0f}px;top:{bottom-14:.0f}px;width:{W*1.1:.0f}px;height:34px;background:rgba(30,12,36,.28)"></div>'
            f'<img class="prod" src="{C}{k}.png" style="left:{cx-W/2:.0f}px;top:{bottom-H:.0f}px;width:{W:.0f}px;height:{H:.0f}px;transform:rotate({rot}deg)">')
STAR = lambda x, y, s, col: f'<svg class="ab" style="left:{x-s}px;top:{y-s}px" width="{2*s}" height="{2*s}" viewBox="-10 -10 20 20"><path d="M0-10C.6-2 2-.6 10 0 2 .6.6 2 0 10-.6 2-2 .6-10 0-2-.6-.6-2 0-10Z" fill="{col}"/></svg>'

# 01 · Ultimate Serum: a single gold thread, hung like an ornament
page('01-serum-ornament.html', 'ivory', f'''
<div class="ab" style="left:539px;top:118px;width:2px;height:222px;background:linear-gradient(180deg,GOLD,#d9bf8c)"></div>
{prod('serum', 540, 900, h=560)}
<div class="ab hl" style="left:0;right:0;top:960px;text-align:center;color:INK">The <i>ornament</i><br>worth gifting.</div>
<div class="ab sub" style="left:0;right:0;top:1150px;text-align:center;color:INK;opacity:.75">Ultimate Serum · 15 mL · Triple brightening + collagen renewal</div>''')

# 02 · Night Cream: silent night on aubergine
page('02-night-cream.html', 'aub', f'''
{STAR(540, 230, 16, '#c9a86a')}
<div class="ab hl" style="left:0;right:0;top:290px;text-align:center;color:INK">Silent night,<br><i>glowing skin.</i></div>
{prod('cream', 540, 1040, w=500)}
<div class="ab sub" style="left:0;right:0;top:1110px;text-align:center;color:INK;opacity:.7">Renew &amp; Resurfacing Night Cream · 10 g<br>Cares for skin overnight</div>''')

# 03 · Gift set: the gift of glow on champagne
page('03-gift-set.html', 'champ', f'''
<div class="ab hl" style="left:0;right:0;top:170px;text-align:center;color:INK">The gift<br>of <i>glow.</i></div>
{prod('set', 540, 1090, h=640)}
<div class="ab sub" style="left:0;right:0;top:1140px;text-align:center;color:INK;opacity:.75">Perfect Skin Essentials Set · Message us to order</div>''')

# 04 · UV Gel: understated SPF reminder
page('04-uv-gel.html', 'ivory', f'''
<div class="ab" style="left:110px;top:220px;width:400px;color:INK"><div class="cap" style="color:GOLD">Step 04 · Protect</div>
 <div class="hl" style="margin-top:28px">The sun<br>doesn't take<br>a <i>holiday.</i></div>
 <div style="width:60px;height:1px;background:GOLD;margin:44px 0 30px"></div>
 <div class="sub" style="opacity:.75">Illuminating UV Gel<br>SPF 50 · Lightweight gel<br>Every morning, every season</div></div>
{prod('uv', 780, 1160, h=860, rot=6)}''')

# 05 · The Perfect Series: five essentials, quiet line-up
page('05-perfect-series.html', 'champ', f'''
<div class="ab hl" style="left:0;right:0;top:200px;text-align:center;color:INK">Five essentials.<br><i>One ritual.</i></div>
<div class="ab cap" style="left:0;right:0;top:400px;text-align:center;color:GOLD">Cleanse · Exfoliate · Treat · Protect · Renew</div>
{prod('soap', 200, 1000, h=230)}{prod('essence', 360, 1000, h=330)}{prod('serum', 525, 1000, h=300)}{prod('uv', 680, 1000, h=360)}{prod('cream', 860, 1000, w=260)}
<div class="ab" style="left:150px;right:150px;top:1004px;height:1px;background:GOLD;opacity:.5"></div>
<div class="ab sub" style="left:0;right:0;top:1090px;text-align:center;color:INK;opacity:.75">The Perfect Series · Formulated in Japan</div>''')

# 06 · Multi Action Essence: merry & bright, one star
page('06-essence.html', 'aub', f'''
{prod('essence', 540, 980, h=640)}
{STAR(690, 360, 22, '#c9a86a')}{STAR(380, 520, 10, '#c9a86a')}
<div class="ab hl" style="left:0;right:0;top:1040px;text-align:center;color:INK">Merry <i>&amp;</i> bright.</div>
<div class="ab sub" style="left:0;right:0;top:1150px;text-align:center;color:INK;opacity:.7">Multi Action Essence · 60 mL · With 5% glycolic acid</div>''')
print('ok')
