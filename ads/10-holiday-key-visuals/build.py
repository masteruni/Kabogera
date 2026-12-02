# Kabogera holiday key visuals (OpenArt Seedream 5 Pro heroes + editorial type). python3 build.py && node render.cjs
CSS = '''@font-face { font-family: Serif; src: url("../../brand/fonts/PlayfairDisplay-latin.woff2"); font-weight: 400 900; }
@font-face { font-family: Sans; src: url("../../brand/fonts/DMSans-latin.woff2"); font-weight: 100 1000; }
*{box-sizing:border-box;margin:0;padding:0} html,body{background:#111}
.post{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Sans,sans-serif}
.bg,.fg{position:absolute;inset:0;width:1080px;height:1350px} .ab{position:absolute}
.ghost{position:absolute;left:-20px;right:-20px;font:900 220px/.86 Sans;letter-spacing:-9px;white-space:nowrap;text-transform:uppercase}
.ey{font:italic 400 30px Sans} .nm{font:800 116px/.9 Sans;letter-spacing:-4.5px}
.spec{font:italic 400 32px/1.5 Sans} .spec b{font-weight:700}
.kb h4{font:italic 800 27px Sans;margin-bottom:14px} .kb p{font:italic 400 24px/1.4 Sans;margin-bottom:16px;max-width:360px}
.pill{position:absolute;display:flex;align-items:center;gap:16px;padding:16px 26px 16px 18px;border-radius:22px;font:500 23px/1.25 Sans}
.pill .ic{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:21px;flex:none}
.pill .bar{width:2px;height:44px;opacity:.6}
.arrow{display:flex;align-items:center;gap:16px;font:500 27px Sans;letter-spacing:1.5px;margin-top:14px} .arrow i{display:inline-block;width:86px;height:2px;position:relative;flex:none} .arrow i:after{content:"";position:absolute;right:-1px;top:-5px;border:6px solid transparent;border-left:9px solid currentColor;border-right:0}
.foot{position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:flex-end;font:italic 400 22px/1.3 Sans} .foot b{font:italic 800 23px Sans;letter-spacing:.5px}
.vert{position:absolute;writing-mode:vertical-rl;font:500 21px Sans;letter-spacing:5px}
'''
def page(name, img, under, over):
    open(name, 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera holiday key visual</title><style>{CSS}</style></head><body>
<div class="post" id="post"><img class="bg" src="full/{img}.png">{under}<img class="fg" src="cutouts/{img}.png">{over}</div></body></html>''')
ghost = lambda words, col, op, top=40: f'<div class="ghost" style="top:{top}px;color:{col};opacity:{op}">' + ''.join(f'<div>{w}</div>' for w in words) + '</div>'
def pill(x, y, ic, txt, bgc, fg, tx, icbg):
    return f'<div class="pill" style="left:{x}px;top:{y}px;background:{bgc}"><div class="ic" style="background:{icbg};color:{fg}">{ic}</div><div class="bar" style="background:{fg}"></div><div style="color:{tx}">{txt}</div></div>'
GOLD = 'background:linear-gradient(180deg,#fff3d6,#f3d58f 55%,#b8904a);-webkit-background-clip:text;color:transparent'

# 01 · Serum ornament — reference 1 (ghost rows, left column, numbered benefits)
page('01-serum-ornament.html', 'serum-ornament', ghost(['KABOGERA', 'SERUM', 'KABOGERA', 'SERUM', 'KABOGERA', 'SERUM'], '#8a4fb0', .16), f'''
<div class="ab ey" style="left:70px;top:110px;color:#e9d6f5">The ornament worth gifting</div>
<div class="ab nm" style="left:66px;top:162px;{GOLD}">Ultimate<br>Serum</div>
<div class="ab spec" style="left:70px;top:405px;color:#efe3f7">Volume <b>15 mL</b><br>Step <b>03 · Treat</b></div>
<div class="ab kb" style="left:70px;top:760px;color:#efe3f7"><h4 style="color:#f3d58f">Key Benefits</h4>
 <p>01 Triple brightening + collagen renewal.</p><p>02 Boosts the look of radiance.</p><p>03 Supports smoother-looking skin.</p></div>
<div class="foot" style="color:#e9d6f5"><div>Kabogera Beauty 美 · <b style="color:#f3d58f;font-size:20px">HOLIDAY EDIT</b><br>Perfect Ultimate Serum</div></div>''')

# 02 · UV Gel candy cane — reference 2 (centred spaced title, big word, floating pills, shop button)
page('02-uvgel-candycane.html', 'uvgel-candycane', '<div class="ab" style="left:0;right:0;top:170px;text-align:center;font:900 300px/1 Sans;letter-spacing:-12px;color:#5a2c80;opacity:.9">SPF 50</div>', f'''
<div class="ab" style="left:0;right:0;top:92px;text-align:center;color:#5a2c80;font:500 34px Sans;letter-spacing:20px">SWEET PROTECTION</div>
{pill(56, 640, "☀", "Illuminating<br>UV Gel", "rgba(59,26,88,.88)", "#f3d58f", "#fff3dc", "rgba(243,213,143,.18)")}
{pill(56, 820, "◇", "Lightweight<br>gel feel", "rgba(59,26,88,.88)", "#f3d58f", "#fff3dc", "rgba(243,213,143,.18)")}
{pill(700, 760, "✦", "Every morning,<br>even on holidays", "rgba(59,26,88,.88)", "#f3d58f", "#fff3dc", "rgba(243,213,143,.18)")}
<div class="ab" style="left:60px;top:1200px;display:flex;align-items:center;gap:16px;padding:14px 26px 14px 16px;border-radius:18px;background:#3b1a58;color:#fff3dc">
 <div style="font:22px Sans">💬</div><div><div style="font:800 25px Sans;letter-spacing:.5px">MESSAGE US</div><div style="font:500 17px Sans">to order · GCash · GoTyme · Maya</div></div></div>
<div class="ab" style="right:62px;top:1232px;text-align:right;color:#3b1a58;font:italic 500 22px/1.35 Sans">Sun's out, even at Christmas.<br><b style="font-style:normal;letter-spacing:3px;font-size:18px">KABOGERA BEAUTY 美</b></div>''')

# 03 · Soap on ice — reference 3 (minimal, uppercase title, arrow list, vertical hashtag)
page('03-soap-ice.html', 'soap-ice', '', f'''
<div class="ab" style="left:70px;top:64px;color:#1f2a5c;font:700 24px Sans;letter-spacing:8px">KABOGERA BEAUTY 美</div>
<div class="ab" style="left:70px;top:112px;color:#1f2a5c;font:500 76px/1 Sans;letter-spacing:1px">STAY FRESH</div>
<div class="ab" style="left:72px;top:196px;color:#1f2a5c;font:400 30px Sans;letter-spacing:3px">THIS HOLIDAY SEASON</div>
<div class="ab" style="left:56px;top:1150px;color:#1f2a5c;background:rgba(255,255,255,.55);padding:18px 26px;border-radius:18px;backdrop-filter:blur(6px)"><div style="font:600 26px Sans;letter-spacing:2px">PERFECT BAR SOAP WITH:</div>
 <div style="display:flex;gap:26px"><div class="arrow" style="font-size:23px"><i style="background:#1f2a5c;width:44px"></i>NIACINAMIDE</div><div class="arrow" style="font-size:23px"><i style="background:#1f2a5c;width:44px"></i>GLYCOLIC ACID</div><div class="arrow" style="font-size:23px"><i style="background:#1f2a5c;width:44px"></i>GLUTATHIONE</div></div></div>
<div class="vert" style="right:56px;top:860px;color:#fff">#FRESHFORPASKO</div>
<div class="ab" style="left:60px;bottom:36px;color:#1f2a5c;font:italic 400 19px Sans">75 g · 150 g · From our product label</div>''')

# 04 · Night cream stocking — reference 1 variant (ghost, gold headline, benefits)
page('04-cream-stocking.html', 'cream-stocking', ghost(['STOCKING', 'STUFFER', 'STOCKING', 'STUFFER', 'STOCKING', 'STUFFER'], '#b07ad0', .12), f'''
<div class="ab ey" style="left:70px;top:110px;color:#f0dcc8">For the one who deserves rest</div>
<div class="ab nm" style="left:66px;top:162px;{GOLD}">Stocking<br>stuffer.</div>
<div class="ab spec" style="left:70px;top:405px;color:#f0dcc8">Night Cream · <b>10 g</b><br>Step <b>05 · Renew</b></div>
<div class="ab kb" style="left:70px;top:900px;color:#f3e6da"><h4 style="color:#f3d58f">Key Benefits</h4>
 <p>01 Cares for skin overnight.</p><p>02 Helps skin look smoother and renewed.</p></div>
<div class="foot" style="color:#f0dcc8"><div>Kabogera Beauty 美<br>Renew &amp; Resurfacing Night Cream</div><b style="color:#f3d58f">SILENT NIGHT, GLOWING SKIN</b></div>''')

# 05 · Essence sleigh — reference 3 (night sky, arrow list, vertical hashtag)
page('05-essence-sleigh.html', 'essence-sleigh', '', f'''
<div class="ab" style="left:70px;top:90px;color:#f3d58f;font:700 26px Sans;letter-spacing:8px">KABOGERA BEAUTY 美</div>
<div class="ab" style="left:70px;top:150px;color:#ffffff;font:500 80px/1 Sans;letter-spacing:1px">ON ITS WAY</div>
<div class="ab" style="left:72px;top:240px;color:#e3dcff;font:400 34px Sans;letter-spacing:3px">MULTI ACTION ESSENCE</div>
<div class="ab" style="left:70px;top:1040px;color:#fff"><div style="font:600 30px Sans;letter-spacing:2px">60 mL OF:</div>
 <div class="arrow"><i style="background:#fff"></i>5% GLYCOLIC ACID (AHA)</div><div class="arrow"><i style="background:#fff"></i>SMOOTHER-LOOKING SKIN</div><div class="arrow"><i style="background:#fff"></i>SERUM-READY</div></div>
<div class="vert" style="right:56px;top:880px;color:#f3d58f">#SLEIGHTHEGLOW</div>''')

# 06 · Gift set on baubles — reference 2 variant (big left headline, pills, gold button)
page('06-set-baubles.html', 'set-baubles-clean', '', f'''
<div class="ab" style="left:70px;top:430px;color:#5a2c80;font:500 22px Sans;letter-spacing:8px">MALIGAYANG PASKO</div>
<div class="ab" style="left:66px;top:470px;color:#3b1a58;font:800 100px/.94 Sans;letter-spacing:-4px">Special<br>delivery.</div>
<div class="ab" style="left:70px;top:690px;color:#3b1a58;font:italic 400 30px Sans">Perfect Skin Essentials Set</div>
{pill(60, 1000, "🎁", "Wrapped and<br>ready to give", "rgba(59,26,88,.9)", "#f3d58f", "#fff3dc", "rgba(243,213,143,.18)")}
<div class="ab" style="left:60px;top:1200px;display:flex;align-items:center;gap:16px;padding:14px 26px 14px 16px;border-radius:18px;background:#f3d58f;color:#2a0f45">
 <div style="font:22px Sans">💬</div><div><div style="font:800 25px Sans;letter-spacing:.5px">MESSAGE US</div><div style="font:500 17px Sans">to order before Christmas</div></div></div>
<div class="ab" style="right:62px;top:1232px;text-align:right;color:#3b1a58;font:italic 500 22px/1.35 Sans">Glow, delivered.<br><b style="font-style:normal;letter-spacing:3px;font-size:18px">KABOGERA BEAUTY 美</b></div>''')
print('ok')
