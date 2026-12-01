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

# ---------- holiday versions (drawn overlays, no extra image generation) ----------
import math
STAR = lambda x, y, s, op=1, col='#f3d58f': f'<path transform="translate({x} {y}) scale({s/20})" d="M0-10L2.6-2.6 10 0 2.6 2.6 0 10-2.6 2.6-10 0-2.6-2.6Z" fill="{col}" opacity="{op}"/>'
def sprinkle(seed, n, area, op=.8, cols=('#f3d58f', '#ffffff'), avoid=None):
    out = ''
    for i in range(n):
        r1, r2, r3 = [(math.sin(i * k + seed) * 43758.5453 % 1 + 1) % 1 for k in (12.9, 78.2, 37.7)]
        x, y = area[0] + r1 * area[2], area[1] + r2 * area[3]
        if avoid and avoid[0] < x < avoid[2] and avoid[1] < y < avoid[3]: continue
        out += STAR(x, y, 10 + r3 * 22, op * (0.5 + r3 / 2), cols[i % len(cols)]) if i % 3 else f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{2+r3*4:.1f}" fill="#fff" opacity="{op*0.7:.2f}"/>'
    return out
SVG = lambda inner: f'<svg class="ab" style="left:0;top:0" width="1080" height="1350" viewBox="0 0 1080 1350">{inner}</svg>'
def ornament(x, L, r, col):
    return (f'<line x1="{x}" y1="0" x2="{x}" y2="{L}" stroke="#f3d58f" stroke-width="2"/><rect x="{x-12}" y="{L-4}" width="24" height="18" rx="4" fill="#f3d58f"/>'
            f'<circle cx="{x}" cy="{L+14+r}" r="{r}" fill="{col}"/><path d="M{x-r} {L+14+r}q{r} {r*.5} {2*r} 0" stroke="#f3d58f" stroke-width="3" fill="none"/><circle cx="{x-r*.4}" cy="{L+14+r*.55}" r="{r*.2}" fill="#fff" opacity=".5"/>')
def garland(y0, sag, n=14):
    pts = [(i * 1080 / (n - 1), y0 + sag * math.sin(math.pi * i / (n - 1))) for i in range(n)]
    d = 'M' + ' Q'.join(f'{(pts[i][0]+pts[i+1][0])/2 if i else pts[0][0]:.0f} {pts[i][1]+ (sag*.25 if i else 0):.0f} {pts[i+1][0]:.0f} {pts[i+1][1]:.0f}' for i in range(n - 1)) if False else 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    bulbs = ''.join(f'<g transform="translate({x:.0f} {y:.0f})"><rect x="-5" y="0" width="10" height="10" rx="2" fill="#5a3a20"/><ellipse cx="0" cy="24" rx="11" ry="17" fill="{["#f3d58f","#b98ae0","#ffffff","#e8a7d8"][i%4]}"/><ellipse cx="0" cy="24" rx="26" ry="30" fill="{["#f3d58f","#b98ae0","#ffffff","#e8a7d8"][i%4]}" opacity=".18"/></g>' for i, (x, y) in enumerate(pts) if 0 < i < n - 1)
    return f'<path d="{d}" stroke="#3b2a1a" stroke-width="3" fill="none"/>' + bulbs
def parol(cx, cy, R):
    pts = [(cx + math.cos(-math.pi/2 + i*math.pi/5) * (R if i % 2 == 0 else R*.45), cy + math.sin(-math.pi/2 + i*math.pi/5) * (R if i % 2 == 0 else R*.45)) for i in range(10)]
    pan = ''.join(f'<path d="M{cx} {cy}L{pts[i][0]:.1f} {pts[i][1]:.1f}L{pts[(i+1)%10][0]:.1f} {pts[(i+1)%10][1]:.1f}Z" fill="{"#c9a9e6" if i%2 else "#f4e6ff"}"/>' for i in range(10))
    tails = ''.join(f'<path d="M{pts[k][0]:.0f} {pts[k][1]:.0f} q{s*10} {R*.6} {s*4} {R*1.2}" stroke="#f3d58f" stroke-width="3" fill="none"/>' + STAR(pts[k][0] + s*6, pts[k][1] + R*1.2, 18) for k, s in ((5, -1), (7, 1)))
    return f'<line x1="{cx}" y1="0" x2="{cx}" y2="{cy-R*1.08}" stroke="#3b2a1a" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{R*1.5}" fill="#fff2c8" opacity=".35"/>{tails}{pan}<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f'Z" fill="none" stroke="#f3d58f" stroke-width="4" stroke-linejoin="round"/><circle cx="{cx}" cy="{cy}" r="{R*1.08}" fill="none" stroke="#f3d58f" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{R*.22}" fill="#fffaf0"/>'
def burst(x, y, r, n=16):
    return ''.join(f'<line x1="{x+math.cos(a)*r*.4:.0f}" y1="{y+math.sin(a)*r*.4:.0f}" x2="{x+math.cos(a)*r:.0f}" y2="{y+math.sin(a)*r:.0f}" stroke="{["#c9a45c","#8a62b8"][i%2]}" stroke-width="3.5" stroke-linecap="round"/><circle cx="{x+math.cos(a)*r:.0f}" cy="{y+math.sin(a)*r:.0f}" r="4.5" fill="#c9a45c"/>' for i, a in enumerate(k*2*math.pi/n for k in range(n)))

# A · Serum splash → holiday sparkle
page('01-serum-splash-holiday.html', 'serum-splash',
 '<div class="ab" style="left:0;right:0;top:250px;text-align:center;font:900 330px/1 Sans;letter-spacing:-14px;color:#f3d58f;opacity:.95">SERUM</div>',
 SVG(ornament(110, 70, 46, '#b98ae0') + ornament(220, 30, 34, '#f3d58f') + ornament(880, 40, 40, '#f3d58f') + ornament(985, 90, 52, '#b98ae0') + sprinkle(7, 90, (0, 0, 1080, 1350), .75, avoid=(380, 200, 880, 1260))) + f'''
<div class="ab" style="left:0;right:0;top:92px;text-align:center;color:#f3d58f;font:500 22px Sans;letter-spacing:10px">THIS CHRISTMAS</div>
<div class="ab" style="left:0;right:0;top:128px;text-align:center;color:#f3e9ff;font:400 58px Serif;letter-spacing:22px">Ultimate</div>
<div class="ab" style="right:-120px;top:40px;width:420px;transform:rotate(38deg);background:#f3d58f;color:#2a0f45;text-align:center;font:800 22px Sans;letter-spacing:5px;padding:12px 0;box-shadow:0 8px 20px rgba(0,0,0,.25)">HOLIDAY GLOW</div>
{pill(54, 690, "✦", "Boosts the look<br>of radiance")}{pill(700, 780, "◐", "Triple brightening<br>+ collagen renewal")}
<div class="ab" style="left:820px;top:1060px;padding:12px 24px;border-radius:16px;background:rgba(30,10,52,.78);color:#f3d58f;font:600 36px Sans">15<span style="font-size:24px">ML</span></div>
<div class="ab" style="left:60px;top:1210px;display:flex;align-items:center;gap:16px;padding:14px 26px 14px 16px;border-radius:18px;background:#f3d58f;color:#2a0f45">
 <div style="font:22px Sans">🎁</div><div><div style="font:800 26px Sans;letter-spacing:.5px">GIFT THE GLOW</div><div style="font:500 17px Sans">Message us to order</div></div></div>
<div class="ab" style="right:64px;top:1236px;text-align:right;color:#fff;font:italic 500 22px/1.35 Sans;text-shadow:0 2px 12px rgba(20,0,40,.9)">Make it sparkle this Pasko.<br><b style="font-style:normal;letter-spacing:3px;font-size:18px">KABOGERA BEAUTY 美</b></div>''')

# B · UV Gel beach → Pasko sa beach
page('02-uv-gel-beach-holiday.html', 'uvgel-beach',
 '<div class="ab" style="left:0;right:0;top:470px;text-align:center;font:900 300px/1 Sans;letter-spacing:-10px;color:transparent;-webkit-text-stroke:3px rgba(72,36,102,.35)">SPF50</div>',
 SVG(garland(18, 70) + parol(880, 520, 62) + sprinkle(3, 18, (0, 140, 1080, 360), .55, ('#ffffff', '#f3d58f'))) + f'''
<div class="ab" style="left:70px;top:170px;color:#5a2c80;font:500 22px Sans;letter-spacing:8px">MALIGAYANG PASKO</div>
<div class="ab" style="left:66px;top:206px;color:#3b1a58;font:800 100px/.95 Sans;letter-spacing:-4px">Pasko sa beach?<br><span style="color:#8a4fb0">SPF pa rin.</span></div>
<div class="ab" style="left:72px;top:428px;color:#5a2c80;font:italic 400 28px Sans">Illuminating UV Gel · <b>SPF 50</b></div>
<div class="ab" style="left:60px;bottom:52px"><span class="chip" style="background:#3b1a58;color:#fff3dc">☀ SPF 50</span><span class="chip" style="background:#3b1a58;color:#fff3dc">Beach-trip ready</span><span class="chip" style="background:#3b1a58;color:#fff3dc">Lightweight gel</span></div>''')

# C · Soap stones → Start 2027 fresh
page('03-soap-stones-holiday.html', 'soap-stones',
 '<div class="ab" style="left:0;right:0;top:470px;text-align:center;font:900 340px/1 Sans;letter-spacing:-14px;color:#ffffff;opacity:.6">2027</div>',
 SVG(burst(150, 560, 90) + burst(950, 470, 110) + burst(980, 760, 60, 12) + sprinkle(11, 60, (0, 330, 1080, 700), .7, ('#c9a45c', '#8a62b8', '#ffffff'))) + f'''
<div class="ab" style="left:0;right:0;top:86px;text-align:center;color:#8a6fa0;font:500 22px Sans;letter-spacing:10px">HAPPY NEW YEAR</div>
<div class="ab" style="left:0;right:0;top:128px;text-align:center;color:#3b1a58;font:400 112px/1 Serif;letter-spacing:-3px">Start 2027 fresh.</div>
<div class="ab" style="left:0;right:0;top:268px;text-align:center;color:#5c4a68;font:400 27px Sans">Perfect Bar Soap · Step 01 of your ritual</div>
<div class="ab" style="left:60px;top:1000px;width:330px;color:#3b1a58"><div style="font:italic 800 24px Sans;margin-bottom:12px">With</div>
 <div style="font:400 24px/1.65 Sans">Niacinamide<br>Glycolic acid (AHA)<br>Glutathione<br>Bearberry · Licorice · Papaya</div></div>
<div class="ab" style="left:60px;bottom:52px;color:#5c4a68;font:italic 400 19px Sans">From our product label. Patch test first.</div>
<div class="ab" style="right:56px;top:640px;text-align:right;color:#3b1a58;font:italic 400 22px/1.4 Sans;width:190px">New year,<br>same ritual.<br><b style="font-style:normal;font-size:18px;letter-spacing:3px">KABOGERA BEAUTY 美</b></div>''')
print('holiday ok')
