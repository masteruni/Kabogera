# Kabogera key-visual posters: bg photo + giant ghost type + product cutout on top + editorial type. python3 build.py && node render.cjs
CSS = '''@font-face { font-family: Serif; src: url("../../brand/fonts/PlayfairDisplay-latin.woff2"); font-weight: 400 900; }
@font-face { font-family: Sans; src: url("../../brand/fonts/DMSans-latin.woff2"); font-weight: 100 1000; }
*{box-sizing:border-box;margin:0;padding:0} html,body{background:#111}
.post{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Sans,sans-serif}
.bg,.fg{position:absolute;inset:0;width:1080px;height:1350px}
.ghost{position:absolute;left:-20px;right:-20px;font:900 230px/.86 Sans;letter-spacing:-10px;white-space:nowrap;text-transform:uppercase}
.ab{position:absolute}
.ey{font:italic 400 30px Sans;letter-spacing:.2px}
.nm{font:800 112px/.92 Sans;letter-spacing:-4.5px}
.spec{font:italic 400 32px/1.5 Sans} .spec b{font-weight:700}
.kb h4{font:italic 800 28px Sans;margin-bottom:16px} .kb p{font:italic 400 24px/1.4 Sans;margin-bottom:18px;max-width:390px}
.pill{position:absolute;display:flex;align-items:center;gap:16px;padding:16px 24px 16px 18px;border-radius:22px;font:500 23px/1.25 Sans;backdrop-filter:blur(10px)}
.pill .ic{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px;flex:none}
.pill .bar{width:2px;height:44px;opacity:.6}
.foot{position:absolute;left:70px;right:70px;bottom:52px;display:flex;justify-content:space-between;align-items:flex-end;font:italic 400 22px/1.3 Sans}
.foot b{font:italic 800 24px Sans;letter-spacing:.5px}
.arrow{display:flex;align-items:center;gap:16px;font:500 30px Sans;letter-spacing:1.5px;margin-top:14px} .arrow i{display:inline-block;width:90px;height:2px;position:relative} .arrow i:after{content:"";position:absolute;right:-1px;top:-5px;border:6px solid transparent;border-left:9px solid currentColor;border-right:0}
.vert{position:absolute;transform:rotate(-90deg);transform-origin:right top;font:500 22px Sans;letter-spacing:4px}
.logo{position:absolute;width:150px;height:150px}
'''
def page(name, bg, ghost, gcol, gop, body):
    gl = ''.join(f'<div>{g}</div>' for g in ghost)
    open(name, 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera key visual</title><style>{CSS}</style></head><body>
<div class="post" id="post"><img class="bg" src="images/{bg}.png"><div class="ghost" style="top:40px;color:{gcol};opacity:{gop}">{gl}</div>
<img class="fg" src="cutouts/{bg}.png">{body}</div></body></html>''')
LOGO = '<img class="logo" src="../../brand/assets/kabogera-logo-cutout-512.png" style="{}">'
def pill(x, y, ic, txt, bgc, fg, icbg, w=None):
    return f'<div class="pill" style="left:{x}px;top:{y}px;background:{bgc};color:{fg};{f"width:{w}px;" if w else ""}"><div class="ic" style="background:{icbg};color:{fg}">{ic}</div><div class="bar" style="background:{fg}"></div><div>{txt}</div></div>'

# 01 · Ultimate Serum (plum)
page('01-ultimate-serum.html', 'serum-ribbon', ['KABOGERA', 'SERUM', 'KABOGERA', 'SERUM', 'KABOGERA', 'SERUM'], '#8a4fb0', .16, f'''
<div class="ab ey" style="left:70px;top:120px;color:#e9d6f5">Triple brightening + collagen renewal</div>
<div class="ab nm" style="left:66px;top:175px;color:#f3d58f">Ultimate<br>Serum</div>
<div class="ab spec" style="left:70px;top:420px;color:#efe3f7">Volume <b>15 mL</b><br>Step <b>03 · Treat</b></div>
{pill(60, 640, "✦", "Boosts the look<br>of radiance", "rgba(40,17,57,.72)", "#f3d58f", "rgba(243,213,143,.15)")}
{pill(60, 820, "◐", "Helps even out the<br>look of skin tone", "rgba(40,17,57,.72)", "#f3d58f", "rgba(243,213,143,.15)")}
{pill(60, 1000, "◇", "Supports smoother-<br>looking skin", "rgba(40,17,57,.72)", "#f3d58f", "rgba(243,213,143,.15)")}
<div class="foot" style="color:#e9d6f5"><div>Kabogera Beauty 美<br>Perfect Ultimate Serum · Formulated in Japan</div><b style="color:#f3d58f">WRAP IT. GIFT IT.</b></div>''')

# 02 · UV Gel SPF 50 (sky) — arrow routine like the Rojukiss reference
page('02-uv-gel-spf50.html', 'uvgel-santa', ['SPF 50', 'SPF 50', 'SPF 50', 'SPF 50', 'SPF 50', 'SPF 50'], '#ffffff', .18, f'''
<div class="ab" style="left:72px;top:140px;color:#3b1a58;font:600 24px Sans;letter-spacing:6px">KABOGERA BEAUTY 美</div>
<div class="ab" style="left:70px;top:230px;color:#3b1a58;font:800 76px/.98 Sans;letter-spacing:-2.5px">Sun doesn't<br>take a holiday.</div>
<div class="ab ey" style="left:72px;top:420px;color:#3b1a58">Illuminating UV Gel · daily <b>SPF 50</b></div>
<div class="ab" style="left:72px;top:610px;color:#2c1242"><div style="font:600 34px Sans;letter-spacing:2px">MORNING:</div>
 <div class="arrow"><i style="background:#2c1242"></i>CLEANSE</div><div class="arrow"><i style="background:#2c1242"></i>SERUM</div><div class="arrow"><i style="background:#2c1242"></i>SPF 50</div></div>
<div class="vert" style="right:58px;top:880px;color:#fff">#GLOWBEYONDPERFECT</div>
<div class="foot" style="color:#2c1242"><div>Lightweight gel feel<br>The last step of every morning</div><b>KABOGERA BEAUTY 美</b></div>''')

# 03 · Bar Soap (lilac) — key ingredients list like the Babor reference
page('03-bar-soap.html', 'soap-rope', ['PERFECT', 'BAR SOAP', 'PERFECT', 'BAR SOAP', 'PERFECT', 'BAR SOAP'], '#ffffff', .22, f'''
<div class="ab ey" style="left:70px;top:110px;color:#3b1a58">Step 01 · Cleanse</div>
<div class="ab nm" style="left:66px;top:160px;color:#2c1242">Bar<br>Soap</div>
<div class="ab spec" style="left:70px;top:400px;color:#2c1242">Size <b>75 g · 150 g</b><br>For <b>daily cleansing</b></div>
<div class="ab kb" style="left:70px;top:560px;color:#2c1242;width:300px"><h4>Key Ingredients</h4>
 <p>01 Niacinamide: supports a more even-looking skin tone.</p><p>02 Glycolic acid: an exfoliating AHA.</p><p>03 Glutathione: an antioxidant ingredient.</p></div>
<div class="foot" style="color:#2c1242;justify-content:flex-end;text-align:right"><div>Kabogera Beauty 美 Perfect Bar Soap<br><b>TIED WITH LOVE</b></div></div>''')

# 04 · Night Cream (night sky)
page('04-night-cream.html', 'cream-moon', ['GOOD', 'NIGHT', 'GOOD', 'NIGHT', 'GOOD', 'NIGHT'], '#9d86e0', .14, f'''
<div class="ab ey" style="left:70px;top:110px;color:#e3d8ff">Step 05 · Renew</div>
<div class="ab nm" style="left:66px;top:160px;color:#f3d58f">Night<br>Cream</div>
<div class="ab spec" style="left:70px;top:400px;color:#e3d8ff">Size <b>10 g</b><br>Renew &amp; Resurfacing</div>
<div class="ab kb" style="left:70px;top:1010px;color:#efe8ff"><h4 style="color:#f3d58f">Key Benefits</h4>
 <p>01 Cares for skin overnight.</p><p>02 Helps skin look smoother and renewed.</p></div>
<div class="foot" style="color:#e3d8ff"><div>Silent night,<br>glowing skin.</div><b style="color:#f3d58f">KABOGERA BEAUTY 美</b></div>''')

# 05 · Multi Action Essence (blush) — floating pills like the serum reference
page('05-multi-action-essence.html', 'essence-tree', ['', '', 'TOP OF', 'THE LIST', 'TOP OF', 'THE LIST'], '#b48fd0', .16, f'''
<div class="ab" style="left:0;right:0;top:66px;text-align:center;color:#5a2c80;font:500 34px Sans;letter-spacing:16px">MULTI ACTION</div>
<div class="ab" style="left:0;right:0;top:100px;text-align:center;color:#482466;font:900 150px/1 Sans;letter-spacing:-6px">ESSENCE</div>
{pill(70, 560, "✦", "Exfoliates dull<br>surface skin", "rgba(72,36,102,.92)", "#fff3dc", "rgba(243,213,143,.25)")}
{pill(70, 760, "AHA", "With 5%<br>glycolic acid", "rgba(72,36,102,.92)", "#fff3dc", "rgba(243,213,143,.25)").replace('font-size:22px','font-size:15px;font-weight:700')}
{pill(70, 960, "◇", "Preps skin<br>for serum", "rgba(72,36,102,.92)", "#fff3dc", "rgba(243,213,143,.25)")}
<div class="ab" style="left:828px;top:1120px;padding:12px 22px;border-radius:16px;background:rgba(72,36,102,.92);color:#fff3dc;font:600 34px Sans">60mL</div>
<div class="foot" style="color:#482466"><div>Top of our Christmas list.<br>Follow the label for how often to use.</div><b>KABOGERA BEAUTY 美</b></div>''')
print('ok')
