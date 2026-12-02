# Kabogera "designer" holiday set 2. python3 build.py && node render.cjs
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
.grain{{position:absolute;inset:0;background:url(../11-designer-holiday/assets/grain.png);mix-blend-mode:overlay;opacity:.16;pointer-events:none;z-index:50}}
.mono{{font-family:Mono;text-transform:uppercase;letter-spacing:.06em}}
.sh{{filter:drop-shadow(0 14px 16px rgba(40,10,60,.35))}}
'''
I = {'serumO': '../10-holiday-key-visuals/full/serum-ornament.png', 'uvC': '../10-holiday-key-visuals/full/uvgel-candycane.png', 'soapI': '../10-holiday-key-visuals/full/soap-ice.png',
     'creamS': '../10-holiday-key-visuals/full/cream-stocking.png', 'essS': '../10-holiday-key-visuals/full/essence-sleigh.png', 'set': '../10-holiday-key-visuals/full/set-baubles-clean.png',
     'serumR': '../07-key-visuals/images/serum-ribbon.png', 'uvS': '../07-key-visuals/images/uvgel-santa.png', 'creamM': '../07-key-visuals/images/cream-moon.png', 'essT': '../07-key-visuals/images/essence-tree.png',
     'serumSp': '../08-key-visuals-2/images/serum-splash.png', 'uvB': '../08-key-visuals-2/images/uvgel-beach.png', 'soapSt': '../08-key-visuals-2/images/soap-stones.png',
     'box': '../04-december/images-natural/balikbayan-box.png', 'parol': '../04-december/images-natural/parol-window.png'}
S = lambda k: f'../11-designer-holiday/assets/sticker-{k}.png'
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
def page(name, body, bg):
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera designer holiday 2</title><style>{CSS}</style></head><body><div class="post" id="post" style="background:{bg}">{body}<div class="grain"></div></div></body></html>')
def barcode(w=300, h=80, seed=4, col='#1a0f22', vertical=False):
    r = random.Random(seed); bars, cx = '', 0
    while cx < w - 6:
        bw = r.choice([2, 2, 3, 4, 6]); bars += f'<rect x="{cx}" y="0" width="{bw}" height="{h}" fill="{col}"/>'; cx += bw + r.choice([2, 3, 4])
    return f'<svg width="{w}" height="{h}">{bars}</svg>' if not vertical else f'<svg width="{h}" height="{w}"><g transform="rotate(90 0 0) translate(0 -{h})">{bars}</g></svg>'
def star5(cx, cy, R, fill, rot=0, inner=.45):
    p = ' '.join(f'{cx+math.cos(math.radians(-90+i*36+rot))*(R if i%2==0 else R*inner):.1f},{cy+math.sin(math.radians(-90+i*36+rot))*(R if i%2==0 else R*inner):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{fill}"/>'

# ── 07 · Vintage postcard, image-filled letters ────────────────────────────
fills = ['serumO', 'creamS', 'essS', 'soapI', 'set']
pasko = ''.join(f'<span style="display:inline-block;background:url({I[k]}) center/cover;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:4px #2a0f45;filter:saturate(1.3) brightness(1.15)">{ch}</span>' for ch, k in zip('PASKO', fills))
stamp_holes = ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#f1e6d2"/>' for x in range(0, 281, 20) for y in (0, 340)) + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#f1e6d2"/>' for y in range(0, 341, 20) for x in (0, 280))
page('07-postcard-pasko.html', f'''
<div class="ab" style="inset:26px;border:2px dashed rgba(42,15,69,.35);border-radius:6px"></div>
<div class="ab" style="left:70px;top:70px;font:700 78px Hand;color:#8a4fb0;transform:rotate(-6deg)">Greetings from</div>
<div class="ab" style="left:56px;top:162px;font:400 360px/1 Anton;letter-spacing:-2px;color:#f3d58f">PASKO</div><div class="ab" style="left:44px;top:150px;font:400 360px/1 Anton;letter-spacing:-2px">{pasko}</div>
<div class="ab" style="left:70px;top:560px;background:#2a0f45;color:#f3d58f;padding:12px 30px;font:400 34px Anton;letter-spacing:6px;transform:rotate(-2deg)">KABOGERA BEAUTY 美 · DECEMBER 2026</div>
<div class="ab" style="left:540px;top:690px;width:2px;height:560px;background:rgba(42,15,69,.35)"></div>
<div class="ab" style="left:80px;top:720px;width:420px;font:700 44px/1.25 Hand;color:#2a0f45">Wishing you a glowing Christmas & a fresh start to 2027! Don't forget your SPF ♡<br><br>— the Kabogera family</div>
<svg class="ab" style="left:700px;top:700px;transform:rotate(4deg)" width="280" height="340" class="sh"><rect width="280" height="340" fill="#fff"/><rect x="18" y="18" width="244" height="304" fill="#e9dcf5"/>{stamp_holes}
 <image href="{S('serum')}" x="80" y="40" width="120" height="250"/><text x="30" y="310" font-family="Anton" font-size="36" fill="#2a0f45">KB 25</text><text x="252" y="310" text-anchor="end" font-family="Mono" font-size="14" fill="#2a0f45">PILIPINAS</text></svg>
<svg class="ab" style="left:560px;top:930px;transform:rotate(-12deg)" width="300" height="300"><defs><path id="pm" d="M150,150 m-110,0 a110,110 0 1,1 220,0 a110,110 0 1,1 -220,0"/></defs>
 <circle cx="150" cy="150" r="130" fill="none" stroke="#8a4fb0" stroke-width="4" opacity=".75"/><circle cx="150" cy="150" r="88" fill="none" stroke="#8a4fb0" stroke-width="3" opacity=".75"/>
 <text font-family="Mono" font-size="20" letter-spacing="6" fill="#8a4fb0" opacity=".85"><textPath href="#pm">MANILA · KABOGERA POST · MANILA · </textPath></text>
 <text x="150" y="140" text-anchor="middle" font-family="Anton" font-size="40" fill="#8a4fb0" opacity=".85">DEC 25</text><text x="150" y="182" text-anchor="middle" font-family="Mono" font-size="22" fill="#8a4fb0" opacity=".85">2026</text></svg>
<div class="ab" style="left:600px;top:1110px;width:400px">{''.join(f'<div style="height:2px;background:rgba(42,15,69,.35);margin-top:44px"></div>' for _ in range(3))}</div>
<div class="ab" style="left:610px;top:1110px;font:700 40px Hand;color:#2a0f45">To: you, Kabogera ♡</div>
<div class="ab mono" style="left:70px;bottom:48px;color:#2a0f45;font-size:14px">Post card · Perfect Series · Message us to order</div>''', '#f1e6d2')

# ── 08 · Gift receipt ──────────────────────────────────────────────────────
items = [('Perfect Bar Soap', '75 g'), ('Multi Action Essence', '60 mL'), ('Ultimate Serum', '15 mL'), ('Illuminating UV Gel', 'SPF 50'), ('Night Cream', '10 g')]
rows = ''.join(f'<div style="display:flex;justify-content:space-between"><span>1x {n}</span><span>♡</span></div><div style="opacity:.6;margin:0 0 12px 46px">{d}</div>' for n, d in items)
zig = 'polygon(0 0,100% 0,100% 97%,' + ','.join(f'{100-i*2.5:.1f}% {100 if i%2 else 97}%' for i in range(41)) + ')'
page('08-gift-receipt.html', f'''
<div class="ab" style="right:60px;top:60px;text-align:right;font:400 96px/.92 Inst;color:#2a0f45">Proof of<br><i style="color:#8a4fb0">pagmamahal.</i></div>
<div class="ab mono" style="right:64px;top:280px;color:#482466;font-size:15px">Gift receipt included, of course.</div>
<div class="ab sh" style="left:80px;top:340px;transform:rotate(-4deg)"><div style="width:520px;background:#fffdf8;padding:44px 40px 70px;clip-path:{zig};font:400 22px/1.45 Mono;color:#2a0f45;text-transform:uppercase">
 <div style="text-align:center;font:400 46px Anton;letter-spacing:2px">KABOGERA</div><div style="text-align:center">Beauty 美 · Gift receipt</div><div style="text-align:center;opacity:.7">12/25/2026 · 21:00 · Till 01</div>
 <div style="margin:18px 0;border-top:2px dashed #2a0f45"></div>{rows}<div style="margin:6px 0 14px;border-top:2px dashed #2a0f45"></div>
 <div style="display:flex;justify-content:space-between;font-weight:700;font-size:30px"><span>Total</span><span>Glow</span></div>
 <div style="margin-top:10px;opacity:.75">Paid via GCash · GoTyme · Maya<br>No COD</div><div style="margin:18px 0;border-top:2px dashed #2a0f45"></div>
 <div style="text-align:center">*** Thank you, Kabogera! ***</div><div style="display:flex;justify-content:center;margin-top:16px">{barcode(360, 70)}</div></div></div>
<img class="ab sh" src="{S('serum')}" style="left:640px;top:520px;width:250px;transform:rotate(14deg)">
<img class="ab sh" src="{S('cream')}" style="left:600px;top:960px;width:380px;transform:rotate(-8deg)">
<div class="ab" style="left:660px;top:420px;font:700 42px Hand;color:#8a4fb0;transform:rotate(-5deg)">tita-approved ✓</div>
<div class="ab mono" style="right:60px;bottom:40px;color:#2a0f45;font-size:14px">Message us to order</div>''', '#e6dcf2')

# ── 09 · Boarding pass ─────────────────────────────────────────────────────
f = lambda k, v, w='': f'<div style="{w}"><div class="mono" style="font-size:13px;opacity:.6">{k}</div><div style="font:400 34px Anton;letter-spacing:1px">{v}</div></div>'
page('09-boarding-pass.html', f'''
<img class="ab" src="{I['box']}" style="left:0;top:0;width:1080px;height:700px;object-fit:cover;object-position:50% 45%">
<div class="ab" style="left:0;top:0;width:1080px;height:700px;background:linear-gradient(180deg,rgba(42,15,69,.55),rgba(42,15,69,.05) 45%,rgba(42,15,69,.6))"></div>
<div class="ab" style="left:60px;top:60px;color:#fff;font:400 92px/.95 Inst">Bringing the<br><i style="color:#f3d58f">glow home.</i></div>
<div class="ab sh" style="left:60px;top:600px;width:960px;height:520px;background:#fbf6ee;border-radius:28px;color:#2a0f45;display:flex">
 <div style="flex:1;padding:34px 40px;position:relative">
  <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:400 30px Anton;letter-spacing:3px">KABOGERA AIR</div><div class="mono" style="font-size:15px">Boarding pass · Economy of love</div></div>
  <div style="display:flex;align-items:center;gap:30px;margin:26px 0 20px"><div style="font:400 120px/1 Anton">YOU</div><div style="font:400 60px Sans;color:#8a4fb0">✈</div><div style="font:400 120px/1 Anton">HOME</div></div>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px 10px">{f("Passenger","KABOGERA")}{f("Flight","KB 1225")}{f("Date","25 DEC")}{f("Gate","PASKO")}{f("Seat","1A")}{f("Boarding","ANYTIME")}{f("Carry-on","PERFECT SERIES","grid-column:span 2")}</div>
 </div>
 <div style="width:2px;margin:24px 0;background:repeating-linear-gradient(180deg,#2a0f45 0 10px,transparent 10px 20px);opacity:.5"></div>
 <div style="width:230px;padding:34px 26px;display:flex;flex-direction:column;align-items:center;gap:16px"><div class="mono" style="font-size:13px">Stub · KB1225</div>{barcode(190, 150, 9, '#2a0f45', True)}<div style="font:400 44px Anton">1A</div></div>
</div>
<img class="ab sh" src="{S('uv')}" style="left:880px;top:90px;width:130px;transform:rotate(22deg)">
<div class="ab mono" style="left:60px;top:1170px;width:960px;display:flex;justify-content:space-between;color:#2a0f45;font-size:15px"><span>Shops: Main · NCR · Southern Leyte · Hong Kong</span><span>Message us to order</span></div>
<div class="ab" style="left:60px;top:1230px;font:700 44px Hand;color:#8a4fb0">isama sa balikbayan box ♡</div>''', '#ece3f4')

# ── 10 · Photo-booth strips ────────────────────────────────────────────────
def strip(x, y, rot, keys, cap):
    cells = ''.join(f'<div style="width:262px;height:262px;margin-bottom:14px;background:url({I[k]}) {pos}/cover"></div>' for k, pos in keys)
    return f'<div class="ab sh" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);background:#fff;padding:20px 20px 10px">{cells}<div style="font:700 40px Hand;color:#2a0f45;text-align:center">{cap}</div></div>'
conf = ''.join(f'<div class="ab" style="left:{random.Random(i).randint(0,1060)}px;top:{random.Random(i+99).randint(0,1330)}px;width:{8+i%3*5}px;height:{18+i%4*4}px;background:{["#f3d58f","#b98ae0","#fff","#e8a7d8"][i%4]};transform:rotate({i*37%180}deg);opacity:.8"></div>' for i in range(70))
page('10-photo-booth.html', f'''{conf}
{strip(50, 130, -7, [('soapI', '55% 45%'), ('set', '70% 60%'), ('uvS', '62% 40%'), ('parol', '35% 50%')], "Pasko '26 ♡")}
{strip(340, 90, -2, [('serumO', '65% 45%'), ('creamS', '62% 45%'), ('essS', '62% 45%'), ('uvC', '60% 40%')], "with the fam ✨")}
<div class="ab" style="right:50px;top:110px;text-align:right;font:400 150px/.86 Anton;color:#f3d58f">SAY<br>GLOW!</div>
<div class="ab mono" style="right:54px;top:430px;text-align:right;color:#f3e9ff;font-size:15px;line-height:1.6">Photo booth · Perfect Series<br>Holiday edition 2026</div>
<div class="ab" style="right:50px;bottom:60px;text-align:right;color:#f3e9ff;font:italic 400 40px/1.1 Inst;width:330px">Five essentials,<br>one beautiful ritual.</div>''', '#2a0f45')

# ── 11 · Bento grid ────────────────────────────────────────────────────────
T = lambda x, y, w, h, inner, bg='#fff', extra='': f'<div class="ab" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:30px;overflow:hidden;background:{bg};{extra}">{inner}</div>'
img = lambda k, pos='50% 50%': f'<div style="position:absolute;inset:0;background:url({I[k]}) {pos}/cover"></div>'
lab = lambda t, c='#fff': f'<div class="mono" style="position:absolute;left:22px;bottom:18px;font-size:15px;color:{c};background:rgba(42,15,69,.55);padding:6px 12px;border-radius:20px">{t}</div>'
page('11-bento-kit.html', f'''
<div class="ab" style="left:56px;top:56px;font:400 96px/.95 Inst;color:#2a0f45">Holiday <i style="color:#8a4fb0">glow</i> kit</div>
<div class="ab mono" style="right:60px;top:92px;color:#2a0f45;font-size:15px;text-align:right">Kabogera Beauty 美<br>Perfect Series · 12/26</div>
{T(56, 210, 600, 640, img('serumSp', '50% 55%') + lab('Ultimate Serum · 15 mL'))}
{T(672, 210, 352, 310, '<div style="padding:28px;color:#f3d58f"><div style="font:400 170px/.9 Anton">05</div><div class="mono" style="font-size:17px;color:#f3e9ff">Essentials,<br>one ritual</div></div>', '#2a0f45')}
{T(672, 536, 352, 314, img('uvB', '45% 75%') + lab('SPF 50'))}
{T(56, 866, 352, 330, img('soapSt', '55% 45%') + lab('Bar Soap'))}
{T(424, 866, 232, 330, '<div style="padding:26px;color:#2a0f45"><div style="font:400 92px/1 Anton">5%</div><div class="mono" style="font-size:15px">Glycolic acid<br>in Multi Action<br>Essence</div></div>', '#f3d58f')}
{T(672, 866, 352, 330, f'<img src="{S("cream")}" style="position:absolute;left:30px;top:60px;width:290px;transform:rotate(-6deg)">' + '<div class="mono" style="position:absolute;left:24px;top:22px;font-size:15px;color:#2a0f45">Night Cream · 10 g</div>', '#e9dcf5')}
<div class="ab" style="left:56px;top:1222px;width:968px;height:78px;border-radius:40px;background:#2a0f45;color:#f3e9ff;display:flex;align-items:center;justify-content:space-between;padding:0 34px">
 <span style="font:400 30px Anton;letter-spacing:2px;color:#f3d58f">MESSAGE US TO ORDER →</span><span class="mono" style="font-size:15px">GCash · GoTyme · Maya · No COD</span></div>''', '#f6f0e8')

# ── 12 · Tear-off calendar ─────────────────────────────────────────────────
rings = ''.join(f'<div style="width:22px;height:46px;border-radius:12px;background:linear-gradient(90deg,#9a9a9a,#f2f2f2,#8a8a8a)"></div>' for _ in range(7))
page('12-calendar-24.html', f'''
<div class="ab sh" style="left:150px;top:180px;width:640px;height:820px;background:#fff;transform:rotate(3deg)"></div>
<div class="ab sh" style="left:130px;top:150px;width:640px;height:860px;background:#fffdf8;transform:rotate(-2deg)">
 <div style="height:120px;background:#2a0f45;display:flex;align-items:center;justify-content:center;position:relative"><div style="position:absolute;top:-26px;left:60px;right:60px;display:flex;justify-content:space-between">{rings}</div>
  <div style="font:400 64px Anton;letter-spacing:14px;color:#f3d58f">DECEMBER</div></div>
 <div style="text-align:center;font:400 470px/1 Anton;color:#2a0f45;margin-top:10px">24</div>
 <div style="text-align:center;font:italic 400 64px Inst;color:#8a4fb0;margin-top:-20px">Bisperas ng Pasko</div>
 <div class="mono" style="text-align:center;font-size:17px;color:#2a0f45;margin-top:20px">Huwebes · Noche Buena tonight</div>
</div>
<div class="ab sh" style="left:660px;top:830px;width:340px;height:360px;background:#f6dd8f;transform:rotate(6deg);padding:34px 30px;font:700 44px/1.25 Hand;color:#2a0f45">gifts for:<br>mama ✓<br>tita ✓<br>bestie ✓<br><u>me</u> ✓ ♡</div>
<div class="ab" style="left:780px;top:812px;width:120px;height:40px;background:rgba(236,220,180,.8);transform:rotate(-10deg)"></div>
<img class="ab sh" src="{S('soap')}" style="left:60px;top:960px;width:250px;transform:rotate(-12deg)">
<img class="ab sh" src="{S('essence')}" style="left:330px;top:980px;width:150px;transform:rotate(8deg)">
<div class="ab" style="left:60px;top:26px;font:400 50px Anton;color:#2a0f45;letter-spacing:2px">ILANG TULOG NA LANG?</div>
<div class="ab" style="right:60px;bottom:40px;text-align:right;color:#2a0f45;font:italic 400 48px/1.05 Inst">Wrap your list<br>with the Perfect Series.</div>
<div class="ab mono" style="left:60px;bottom:40px;color:#2a0f45;font-size:14px">Message us to order</div>''', '#e6dcf2')
print('ok')
