# Kabogera "designer" holiday set: AI photography used as raw material inside graphic-design layouts.
# python3 build.py && node render.cjs
import math, random
F = '../../brand/fonts/'
CSS = f'''@font-face{{font-family:Anton;src:url("{F}Anton-normal-400.woff2")}}
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Hand;src:url("{F}Caveat-normal-700.woff2");font-weight:400 700}}
@font-face{{font-family:Mono;src:url("{F}SpaceMono-normal-400.woff2")}}
@font-face{{font-family:Mono;font-weight:700;src:url("{F}SpaceMono-normal-700.woff2")}}
@font-face{{font-family:Sans;src:url("{F}DMSans-latin.woff2");font-weight:100 1000}}
@font-face{{font-family:Didone;src:url("{F}PlayfairDisplay-latin.woff2");font-weight:400 900}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1350px;overflow:hidden}} .ab{{position:absolute}}
.grain{{position:absolute;inset:0;background:url(assets/grain.png);mix-blend-mode:overlay;opacity:.16;pointer-events:none;z-index:50}}
.mono{{font-family:Mono;text-transform:uppercase;letter-spacing:.06em}}
'''
H10 = '../10-holiday-key-visuals/'
def page(name, body, bg='#fff'):
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera designer holiday</title><style>{CSS}</style></head><body><div class="post" id="post" style="background:{bg}">{body}<div class="grain"></div></div></body></html>')
def barcode(x, y, w=230, h=86, seed=4, col='#1a0f22'):
    r = random.Random(seed); bars, cx = '', 0
    while cx < w - 6:
        bw = r.choice([2, 2, 3, 4, 6]); bars += f'<rect x="{cx}" y="0" width="{bw}" height="{h}" fill="{col}"/>'; cx += bw + r.choice([2, 3, 4])
    return f'<svg class="ab" style="left:{x}px;top:{y}px;background:#fff;padding:10px 12px 6px" width="{w+24}" height="{h+40}"><g transform="translate(12 10)">{bars}</g><text x="{(w+24)/2}" y="{h+32}" font-family="Mono" font-size="14" text-anchor="middle" fill="{col}">9 771234 567012 12</text></svg>'
def torn(w, h, seed, jag=10):
    r = random.Random(seed); pts = []
    for i in range(0, w + 1, 18): pts.append(f'{i/w*100:.2f}% {r.uniform(0,jag)/h*100:.2f}%')
    for i in range(0, h + 1, 18): pts.append(f'{100-r.uniform(0,jag)/w*100:.2f}% {i/h*100:.2f}%')
    for i in range(w, -1, -18): pts.append(f'{i/w*100:.2f}% {100-r.uniform(0,jag)/h*100:.2f}%')
    for i in range(h, -1, -18): pts.append(f'{r.uniform(0,jag)/w*100:.2f}% {i/h*100:.2f}%')
    return 'polygon(' + ','.join(pts) + ')'
def star5(cx, cy, R, fill, rot=0, inner=.45):
    p = ' '.join(f'{cx+math.cos(math.radians(-90+i*36+rot))*(R if i%2==0 else R*inner):.1f},{cy+math.sin(math.radians(-90+i*36+rot))*(R if i%2==0 else R*inner):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{fill}"/>'
def regmark(x, y, col):
    return f'<svg class="ab" style="left:{x-20}px;top:{y-20}px" width="40" height="40"><circle cx="20" cy="20" r="11" fill="none" stroke="{col}" stroke-width="1.6"/><line x1="0" y1="20" x2="40" y2="20" stroke="{col}" stroke-width="1.6"/><line x1="20" y1="0" x2="20" y2="40" stroke="{col}" stroke-width="1.6"/></svg>'

# ── 01 · KAVOGUE magazine cover ─────────────────────────────────────────────
page('01-kavogue-cover.html', f'''
<img class="ab" src="{H10}full/serum-ornament.png" style="inset:0;width:1080px;height:1350px">
<div class="ab" style="inset:0;background:linear-gradient(180deg,rgba(25,8,38,.55),rgba(25,8,38,0) 30%,rgba(25,8,38,0) 60%,rgba(25,8,38,.75))"></div>
<div class="ab" style="left:0;right:0;top:58px;text-align:center;font:900 214px/1 Didone;letter-spacing:-4px;color:#f6e7cf">KAVOGUE</div>
<img class="ab" src="{H10}cutouts/serum-ornament.png" style="inset:0;width:1080px;height:1350px">
<div class="ab mono" style="left:44px;right:44px;top:30px;display:flex;justify-content:space-between;color:#f6e7cf;text-shadow:0 2px 8px rgba(0,0,0,.6);font-size:17px"><span>Kabogera Beauty 美</span><span>December 2026</span><span>The Holiday Issue</span></div>

<div class="ab" style="left:48px;top:380px;width:400px;color:#f6e7cf">
  <div style="font:italic 400 70px/.95 Inst;color:#f3d58f">The ornament<br>worth gifting</div>
  <div class="mono" style="font-size:16px;margin-top:12px">Ultimate Serum · 15 mL</div>
  <div style="height:1px;background:#f6e7cf;opacity:.5;margin:34px 0 30px;width:220px"></div>
  <div style="font:400 50px/1 Anton;letter-spacing:.5px">5 STEPS,<br>ONE RITUAL</div>
  <div class="mono" style="font-size:16px;margin-top:10px">The Perfect Series guide</div>
  <div style="height:1px;background:#f6e7cf;opacity:.5;margin:34px 0 30px;width:220px"></div>
  <div style="font:400 46px/1.02 Inst">SPF on<br><i>Christmas Day?</i></div>
  <div class="mono" style="font-size:16px;margin-top:10px">Yes. The sun doesn't rest.</div>
</div>
<svg class="ab" style="left:790px;top:250px;transform:rotate(12deg)" width="210" height="210" viewBox="0 0 210 210">{star5(105,105,100,"#f3d58f",0,.78)}<text x="105" y="98" text-anchor="middle" font-family="Anton" font-size="30" fill="#2a0f45">HOLIDAY</text><text x="105" y="134" text-anchor="middle" font-family="Anton" font-size="30" fill="#2a0f45">EDIT</text></svg>
<div class="ab" style="left:48px;bottom:56px;color:#f6e7cf"><div style="font:italic 400 40px Inst">Stocking stuffers she'll actually use</div><div class="mono" style="font-size:16px;margin-top:6px">p. 24 · Message us to order</div></div>
{barcode(800, 1200)}''', '#2a0f45')

# ── 02 · Swiss grid · UV Gel ────────────────────────────────────────────────
grid = ''.join(f'<div class="ab" style="left:{60+i*80}px;top:0;bottom:0;width:1px;background:#482466;opacity:.12"></div>' for i in range(13))
page('02-swiss-spf.html', f'''{grid}
<div class="ab" style="left:-28px;top:40px;font:400 560px/.8 Anton;color:#482466;letter-spacing:-8px">SPF</div>
<div class="ab" style="left:60px;top:470px;font:400 560px/.8 Anton;color:transparent;-webkit-text-stroke:3px #482466;letter-spacing:-8px">50</div>
<div class="ab" style="left:540px;top:180px;width:480px;height:780px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(40,10,60,.55)"><img src="{H10}full/uvgel-candycane.png" style="width:1080px;height:1350px;margin-left:-330px;margin-top:-40px"></div>
<div class="ab mono" style="left:700px;top:132px;width:320px;display:flex;justify-content:space-between;color:#482466;font-size:16px"><span>Item 04 / Protect</span><span>Fig. 1</span></div>
<div class="ab mono" style="left:540px;top:980px;width:480px;color:#482466;font-size:16px;line-height:1.6;border-top:2px solid #482466;padding-top:12px">Perfect Illuminating UV Gel<br>SPF 50 — Lightweight gel<br>Every morning, every season</div>
<div class="ab" style="left:60px;top:1110px;font:400 80px/.95 Inst;color:#2a0f45">The sun doesn't take<br>a <i style="color:#9a6a1e">holiday.</i></div>
<div class="ab mono" style="right:60px;bottom:44px;color:#482466;font-size:14px">Kabogera Beauty 美 — 12/2026</div>''', '#ece3f4')

# ── 03 · Paper collage · Bar Soap ───────────────────────────────────────────
letters = ''.join(f'<span style="display:inline-block;padding:4px 14px 0;margin:0 4px 8px 0;background:{c};color:{t};transform:rotate({a}deg);font:400 {s}px/1 {f}">{ch}</span>'
    for ch, c, t, a, s, f in [('S', '#2a0f45', '#f6e7cf', -4, 120, 'Anton'), ('T', '#f3d58f', '#2a0f45', 3, 110, 'Didone'), ('A', '#fff', '#2a0f45', -2, 124, 'Anton'), ('Y', '#8a62b8', '#fff', 5, 112, 'Inst'),
                                 ('&nbsp;', 'transparent', '#000', 0, 60, 'Anton'), ('F', '#fff', '#2a0f45', 2, 118, 'Inst'), ('R', '#2a0f45', '#f3d58f', -5, 124, 'Anton'), ('E', '#f3d58f', '#2a0f45', 4, 110, 'Anton'), ('S', '#fff', '#8a62b8', -3, 120, 'Didone'), ('H', '#2a0f45', '#fff', 2, 124, 'Anton')])
page('03-collage-soap.html', f'''
<div class="ab" style="left:60px;top:300px;width:920px;height:860px;background:#2a0f45;clip-path:{torn(920,860,7,16)};transform:rotate(1.5deg)"></div>
<div class="ab" style="left:130px;top:350px;width:640px;height:760px;background:#fff;padding:18px;clip-path:{torn(640,760,11,12)};transform:rotate(-4deg)"><img src="{H10}full/soap-ice.png" style="width:604px;height:724px;object-fit:cover;object-position:60% 50%"></div>
<div class="ab" style="left:210px;top:330px;width:170px;height:46px;background:rgba(236,220,180,.75);transform:rotate(-14deg)"></div>
<div class="ab" style="left:600px;top:1060px;width:170px;height:46px;background:rgba(236,220,180,.75);transform:rotate(-8deg)"></div>
<img class="ab" src="assets/sticker-soap.png" style="left:640px;top:760px;width:340px;transform:rotate(10deg);filter:drop-shadow(0 16px 18px rgba(0,0,0,.35))">
<svg class="ab" style="left:0;top:0" width="1080" height="1350">{star5(880,360,64,"#f3d58f",8)}{star5(980,560,34,"#8a62b8",-6)}{star5(120,1200,48,"#f3d58f",14)}{star5(980,1250,26,"#fff",0)}
 <path d="M440 1240 C 520 1300, 640 1250, 700 1150" stroke="#2a0f45" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M684 1170 L702 1146 L712 1176" stroke="#2a0f45" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="ab" style="left:60px;top:60px;width:1000px;line-height:1">{letters}</div>
<div class="ab" style="left:90px;top:1210px;font:700 46px Hand;color:#2a0f45;transform:rotate(-3deg)">for the tita who has everything ♡</div>
<div class="ab mono" style="left:60px;top:1294px;color:#2a0f45;font-size:15px">Perfect Bar Soap · 75 g / 150 g · Niacinamide · Glycolic acid · Glutathione</div>''', '#efe6da')

# ── 04 · Riso print · Night Cream ───────────────────────────────────────────
page('04-riso-silent-night.html', f'''
{regmark(40,40,"#4e1e70")}{regmark(1040,40,"#4e1e70")}{regmark(40,1310,"#4e1e70")}{regmark(1040,1310,"#4e1e70")}
<div class="ab mono" style="left:80px;top:32px;color:#4e1e70;font-size:14px">Kabogera Beauty 美 · Riso edition · 2 inks: plum / gold</div>
<img class="ab" src="assets/riso-stocking.png" style="left:108px;top:250px;width:864px;height:864px">
<div class="ab" style="left:60px;top:70px;font:400 250px/1 Anton;color:#f0b246;mix-blend-mode:multiply;letter-spacing:4px">SILENT</div>
<div class="ab" style="left:66px;top:76px;font:400 250px/1 Anton;color:transparent;-webkit-text-stroke:2px #4e1e70;letter-spacing:4px">SILENT</div>
<div class="ab" style="right:60px;top:930px;font:400 250px/1 Anton;color:#4e1e70;mix-blend-mode:multiply;letter-spacing:4px">NIGHT</div>
<img class="ab" src="assets/sticker-cream.png" style="left:560px;top:560px;width:430px;transform:rotate(-7deg);filter:drop-shadow(0 14px 16px rgba(40,10,60,.4))">
<div class="ab" style="left:80px;top:1190px;font:italic 400 64px Inst;color:#4e1e70">glowing skin.</div>
<div class="ab mono" style="right:80px;top:1218px;text-align:right;color:#4e1e70;font-size:15px;line-height:1.6">Renew &amp; Resurfacing Night Cream<br>10 g — Step 05 — Cares for skin overnight</div>''', '#f4ece0')

# ── 05 · Interlocking type · Essence sleigh ─────────────────────────────────
page('05-merry-bright.html', f'''
<img class="ab" src="{H10}full/essence-sleigh.png" style="inset:0;width:1080px;height:1350px">
<div class="ab" style="inset:0;background:rgba(20,16,60,.25)"></div>
<div class="ab" style="left:-10px;right:-10px;top:150px;text-align:center;font:400 330px/1 Anton;color:#f6e7cf;letter-spacing:6px">MERRY</div>
<img class="ab" src="{H10}cutouts/essence-sleigh.png" style="inset:0;width:1080px;height:1350px">
<div class="ab" style="left:40px;top:980px;font:italic 400 210px/1 Inst;color:#f3d58f;text-shadow:0 6px 30px rgba(0,0,0,.35)">&amp; bright</div>
<div class="ab" style="inset:28px;border:1.5px solid rgba(246,231,207,.7)"></div>
<div class="ab mono" style="left:56px;top:48px;color:#f6e7cf;font-size:15px">No. 05 · Multi Action Essence · 60 mL</div>
<div class="ab mono" style="right:56px;top:48px;color:#f6e7cf;font-size:15px">Kabogera Beauty 美</div>
<div class="ab mono" style="right:56px;bottom:52px;text-align:right;color:#f6e7cf;font-size:15px;line-height:1.6">5% glycolic acid (AHA)<br>Smoother-looking skin, serum-ready</div>''', '#1c1850')

# ── 06 · Sticker sheet · gift guide ─────────────────────────────────────────
dots = ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#482466" opacity=".18"/>' for x in range(20, 1080, 40) for y in range(20, 1350, 40))
badge = '''<svg class="ab" style="left:{x}px;top:{y}px;transform:rotate({r}deg);filter:drop-shadow(0 10px 12px rgba(40,10,60,.3))" width="230" height="230" viewBox="0 0 230 230"><defs><path id="c{i}" d="M115,115 m-82,0 a82,82 0 1,1 164,0 a82,82 0 1,1 -164,0"/></defs>
<circle cx="115" cy="115" r="112" fill="#fff"/><circle cx="115" cy="115" r="104" fill="{bg}"/><text font-family="Mono" font-size="19" letter-spacing="5" fill="{fg}"><textPath href="#c{i}">{t}</textPath></text>
<text x="115" y="132" text-anchor="middle" font-family="Anton" font-size="{s}" fill="{fg}">{big}</text></svg>'''
page('06-sticker-sheet.html', f'''<svg class="ab" style="left:0;top:0" width="1080" height="1350">{dots}</svg>
<div class="ab" style="left:60px;top:56px;font:400 190px/.86 Anton;color:#2a0f45;text-shadow:7px 7px 0 #f3d58f">WRAP<br>IT UP.</div>
<div class="ab mono" style="left:66px;top:400px;color:#482466;font-size:16px">The Perfect Series sticker sheet · Dec 2026</div>
<img class="ab" src="assets/sticker-serum.png" style="left:640px;top:70px;width:220px;transform:rotate(12deg);filter:drop-shadow(0 12px 14px rgba(40,10,60,.35))">
<img class="ab" src="assets/sticker-soap.png" style="left:60px;top:470px;width:330px;transform:rotate(-9deg);filter:drop-shadow(0 12px 14px rgba(40,10,60,.35))">
<img class="ab" src="assets/sticker-uv.png" style="left:470px;top:440px;width:150px;transform:rotate(18deg);filter:drop-shadow(0 12px 14px rgba(40,10,60,.35))">
<img class="ab" src="assets/sticker-essence.png" style="left:700px;top:520px;width:200px;transform:rotate(-6deg);filter:drop-shadow(0 12px 14px rgba(40,10,60,.35))">
<img class="ab" src="assets/sticker-cream.png" style="left:180px;top:930px;width:420px;transform:rotate(5deg);filter:drop-shadow(0 12px 14px rgba(40,10,60,.35))">
{badge.format(x=820,y=260,r=-10,i=1,bg="#2a0f45",fg="#f3d58f",t="• WRAP IT • GIFT IT • GLOW IT ",big="GIFT IT",s=44)}
{badge.format(x=700,y=1000,r=8,i=2,bg="#f3d58f",fg="#2a0f45",t="• THE PERFECT SERIES • 5 STEPS ",big="5 ESSENTIALS",s=30)}
<div class="ab" style="left:640px;top:880px;background:#fff;border:3px solid #2a0f45;border-radius:26px;padding:14px 22px;font:700 34px Hand;color:#2a0f45;transform:rotate(-4deg);box-shadow:0 10px 14px rgba(40,10,60,.25)">one for every tita!</div>
<svg class="ab" style="left:0;top:0" width="1080" height="1350"><path d="M330 420 C 290 440, 260 470, 250 520" stroke="#2a0f45" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M238 504 L250 524 L266 508" stroke="#2a0f45" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="ab mono" style="left:60px;bottom:40px;right:60px;display:flex;justify-content:space-between;color:#2a0f45;font-size:15px;border-top:2px solid #2a0f45;padding-top:12px"><span>Message us to order</span><span>GCash · GoTyme · Maya</span><span>Kabogera Beauty 美</span></div>''', '#e9dff3')
print('ok')
