# Kabogera key visuals, set 2: each poster has its own layout. python3 build.py && node render.cjs
CSS = '''@font-face { font-family: Serif; src: url("../../brand/fonts/PlayfairDisplay-latin.woff2"); font-weight: 400 900; }
@font-face { font-family: Sans; src: url("../../brand/fonts/DMSans-latin.woff2"); font-weight: 100 1000; }
*{box-sizing:border-box;margin:0;padding:0} html,body{background:#111}
.post{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Sans,sans-serif}
.bg,.fg{position:absolute;inset:0;width:1080px;height:1350px} .ab{position:absolute}
.pill{position:absolute;display:flex;align-items:center;gap:16px;padding:16px 26px 16px 18px;border-radius:22px;font:500 23px/1.25 Sans}
.pill .ic{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px;flex:none}
.pill .bar{width:2px;height:44px;opacity:.6}
.chip{display:inline-block;padding:10px 20px;border-radius:40px;font:500 20px Sans;margin-right:10px}
'''
def page(name, bg, under, over):
    open(name, 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera key visual</title><style>{CSS}</style></head><body>
<div class="post" id="post"><img class="bg" src="images/{bg}.png">{under}<img class="fg" src="cutouts/{bg}.png">{over}</div></body></html>''')
def pill(x, y, ic, txt, bgc='rgba(30,10,52,.78)', fg='#f3d58f', icbg='rgba(243,213,143,.16)'):
    return f'<div class="pill" style="left:{x}px;top:{y}px;background:{bgc};color:{fg}"><div class="ic" style="background:{icbg}">{ic}</div><div class="bar" style="background:{fg}"></div><div style="color:#f3e9ff">{txt}</div></div>'
LOGO = lambda st: f'<img class="ab" src="../../brand/assets/kabogera-logo-cutout-512.png" style="{st}">'

# A · Serum splash: centred "Radiance SERUM" like the Lumira reference; giant SERUM sits behind the bottle
page('01-serum-splash.html', 'serum-splash',
 '<div class="ab" style="left:0;right:0;top:250px;text-align:center;font:900 330px/1 Sans;letter-spacing:-14px;color:#f3d58f;opacity:.95">SERUM</div>',
 f'''<div class="ab" style="left:0;right:0;top:118px;text-align:center;color:#f3e9ff;font:400 58px Serif;letter-spacing:22px">Ultimate</div>
{pill(54, 690, "✦", "Boosts the look<br>of radiance")}{pill(700, 780, "◐", "Triple brightening<br>+ collagen renewal")}
<div class="ab" style="left:820px;top:1060px;padding:12px 24px;border-radius:16px;background:rgba(30,10,52,.78);color:#f3d58f;font:600 36px Sans">15<span style="font-size:24px">ML</span></div>
<div class="ab" style="left:60px;top:1210px;display:flex;align-items:center;gap:16px;padding:14px 26px 14px 16px;border-radius:18px;background:#f3d58f;color:#2a0f45">
 <div style="font:22px Sans">💬</div><div><div style="font:800 26px Sans;letter-spacing:.5px">MESSAGE US</div><div style="font:500 17px Sans">to order · GCash · GoTyme · Maya</div></div></div>
<div class="ab" style="right:64px;top:1236px;text-align:right;color:#fff;font:italic 500 22px/1.35 Sans;text-shadow:0 2px 12px rgba(20,0,40,.9)">Radiance in every drop.<br><b style="font-style:normal;letter-spacing:3px;font-size:18px">KABOGERA BEAUTY 美</b></div>''')

# B · UV Gel beach: big left headline, giant outlined SPF 50 behind the umbrella, vertical product name
page('02-uv-gel-beach.html', 'uvgel-beach',
 '<div class="ab" style="left:0;right:0;top:470px;text-align:center;font:900 300px/1 Sans;letter-spacing:-10px;color:transparent;-webkit-text-stroke:3px rgba(72,36,102,.35)">SPF50</div>',
 f'''{LOGO("left:64px;top:56px;width:110px;height:110px;filter:drop-shadow(0 4px 10px rgba(0,0,0,.15))").replace('kabogera-logo-cutout-512.png','kabogera-purple-icon-512.png').replace('style="','style="border-radius:50%;')}
<div class="ab" style="left:70px;top:190px;color:#3b1a58;font:800 104px/.95 Sans;letter-spacing:-4px">Your daily<br>shade.</div>
<div class="ab" style="left:72px;top:418px;color:#5a2c80;font:italic 400 30px Sans">Illuminating UV Gel · <b>SPF 50</b></div>
<div class="ab" style="right:56px;top:70px;writing-mode:vertical-rl;color:#5a2c80;font:600 20px Sans;letter-spacing:8px;white-space:nowrap">PERFECT ILLUMINATING UV GEL · SPF 50</div>
<div class="ab" style="left:60px;bottom:52px"><span class="chip" style="background:#3b1a58;color:#fff3dc">☀ SPF 50</span><span class="chip" style="background:#3b1a58;color:#fff3dc">Lightweight gel</span><span class="chip" style="background:#3b1a58;color:#fff3dc">Every morning</span></div>''')

# C · Soap stones: quiet zen layout, serif headline, faint FRESH behind the stack, ingredient chips
page('03-soap-stones.html', 'soap-stones',
 '<div class="ab" style="left:0;right:0;top:470px;text-align:center;font:900 330px/1 Sans;letter-spacing:-12px;color:#ffffff;opacity:.55">FRESH</div>',
 f'''<div class="ab" style="left:0;right:0;top:86px;text-align:center;color:#8a6fa0;font:500 22px Sans;letter-spacing:10px">STEP 01 · CLEANSE</div>
<div class="ab" style="left:0;right:0;top:128px;text-align:center;color:#3b1a58;font:400 120px/1 Serif;letter-spacing:-3px">Start fresh.</div>
<div class="ab" style="left:0;right:0;top:272px;text-align:center;color:#5c4a68;font:400 27px Sans">Perfect Bar Soap · 75 g &amp; 150 g</div>
<div class="ab" style="left:60px;top:1000px;width:330px;color:#3b1a58"><div style="font:italic 800 24px Sans;margin-bottom:12px">With</div>
 <div style="font:400 24px/1.65 Sans">Niacinamide<br>Glycolic acid (AHA)<br>Glutathione<br>Bearberry · Licorice · Papaya</div></div>
<div class="ab" style="left:60px;bottom:52px;color:#5c4a68;font:italic 400 19px Sans">From our product label. Patch test first.</div>
<div class="ab" style="right:56px;top:620px;text-align:right;color:#3b1a58;font:italic 400 22px/1.4 Sans;width:190px">A refreshing start<br>to every routine.<br><b style="font-style:normal;font-size:18px;letter-spacing:3px">KABOGERA BEAUTY 美</b></div>''')
print('ok')
