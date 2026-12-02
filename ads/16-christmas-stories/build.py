# Kabogera Christmas Stories (1080x1920). Reuses scenes from ads/14 and ads/15 + real product cut-outs. python3 build.py && node render.cjs
F = '../../brand/fonts/'
CSS = f'''@font-face{{font-family:Script;src:url("{F}GreatVibes-normal-400.woff2")}}
@font-face{{font-family:Cinzel;src:url("{F}CinzelDecorative-normal-700.woff2")}}
@font-face{{font-family:Retro;src:url("{F}Gloock-normal-400.woff2")}}
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-800.woff2");font-weight:800}}
@font-face{{font-family:Didone;src:url("{F}PlayfairDisplay-latin.woff2");font-weight:400 900}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1920px;overflow:hidden}} .ab{{position:absolute}}
.gold{{background:linear-gradient(180deg,#fff4d8 0%,#f3d58f 45%,#c99a4b 78%,#f6dfa6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 12px rgba(0,0,0,.35))}}
.cap{{font:600 22px Mont;letter-spacing:.3em;text-transform:uppercase}}
.cta{{position:absolute;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:14px;padding:22px 44px;border-radius:60px;font:800 34px Mont;white-space:nowrap;box-shadow:0 16px 34px -14px rgba(0,0,0,.55)}}
.brand{{position:absolute;left:0;right:0;top:230px;display:flex;justify-content:center;align-items:center;gap:14px}} .brand img{{width:84px;height:84px}} .brand span{{font:800 30px Mont;letter-spacing:.22em}}
'''
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
CUT = '../09-holiday-concepts/cutouts/'
brand = lambda col='#fff': f'<div class="brand"><img src="{LOGO}"><span style="color:{col}">KABOGERA</span></div>'
def scene(img, fill, top=150):
    """Scene image (3:4) full width, blurred copy behind to fill the 9:16 frame, soft fades top and bottom."""
    return (f'<div class="ab" style="inset:-60px;background:url({img}) center/cover;filter:blur(40px) brightness(.7)"></div>'
            f'<div class="ab" style="inset:0;background:{fill};opacity:.85"></div>'
            f'<img class="ab" src="{img}" style="left:0;top:{top}px;width:1080px;height:1440px;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 260px,#000 1100px,transparent 1440px)">')
def page(name, body, bg):
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera Christmas story</title><style>{CSS}</style></head><body><div class="post" id="post" style="background:{bg}">{body}</div></body></html>')
I14, I15 = '../14-christmas-classic/images/', '../15-christmas-original/images/'

# 1 · Merry Christmas (sleigh, red)
page('01-merry-christmas.html', scene(I14 + 'sleigh-clean.png', '#5a0612', 180) + brand() + f'''
<div class="ab" style="left:0;right:0;top:350px;text-align:center;font:700 34px Cinzel;letter-spacing:.2em;color:#f6dfa6">WISHES YOU</div>
<div class="ab gold" style="left:0;right:0;top:390px;text-align:center;font:400 220px/1 Script">Merry</div>
<div class="ab gold" style="left:0;right:0;top:590px;text-align:center;font:700 126px/1 Cinzel">CHRISTMAS</div>
<img class="ab" src="../14-christmas-classic/cutouts/sleigh-clean.png" style="left:0;top:225px;width:1080px;height:1350px">
<div class="cta" style="top:1590px;background:#f3d58f;color:#5a0612">🎁 Gift the glow · Message us</div>''', '#5a0612')

# 2 · Ho.. Ho.. Glow! (Santa, purple)
page('02-ho-ho-glow.html', scene(I14 + 'santa-sled-filled.png', '#2c0f45', 200) + brand() + f'''
<div class="ab" style="left:70px;top:380px;font:400 170px/.92 Retro;color:#fbf1df;text-shadow:0 6px 20px rgba(0,0,0,.3)">Ho..<br><span style="margin-left:70px">Ho..</span><br>Glow!</div>
<div class="ab" style="left:76px;top:900px;font:600 32px Mont;color:#fbf1df">✦ <b style="font-weight:800;color:#f3d58f">The Perfect Series, gift-boxed</b> ✦</div>
<div class="cta" style="top:1600px;background:#f3d58f;color:#2c0f45">💬 Message us to order</div>''', '#2c0f45')

# 3 · This or that? (poll story, real products)
page('03-this-or-that.html', brand() + f'''
<div class="ab" style="inset:0;background:radial-gradient(ellipse 80% 55% at 50% 52%,#4b2270,#281139 65%,#150a20)"></div>
{brand()}
<div class="ab" style="left:0;right:0;top:370px;text-align:center;font:italic 400 130px/1 Inst;color:#fbf1df">This <span class="gold">or</span> that?</div>
<div class="ab" style="left:0;right:0;top:530px;text-align:center;font:600 34px Mont;color:#e6d6f2">Which one goes on your Christmas list?</div>
<div class="ab" style="left:110px;top:680px;width:380px;height:620px;border-radius:40px;background:rgba(255,255,255,.07);border:2px solid rgba(243,213,143,.4)"></div>
<div class="ab" style="left:590px;top:680px;width:380px;height:620px;border-radius:40px;background:rgba(255,255,255,.07);border:2px solid rgba(243,213,143,.4)"></div>
<img class="ab" src="{CUT}serum.png" style="left:210px;top:720px;height:450px;filter:drop-shadow(0 24px 22px rgba(0,0,0,.5))">
<img class="ab" src="{CUT}cream.png" style="left:615px;top:900px;width:330px;filter:drop-shadow(0 24px 22px rgba(0,0,0,.5))">
<div class="ab" style="left:110px;top:1210px;width:380px;text-align:center;font:800 32px Mont;color:#f3d58f">Ultimate Serum</div>
<div class="ab" style="left:590px;top:1210px;width:380px;text-align:center;font:800 32px Mont;color:#f3d58f">Night Cream</div>
<div class="ab" style="left:480px;top:940px;width:120px;height:120px;border-radius:50%;background:#f3d58f;color:#281139;display:flex;align-items:center;justify-content:center;font:400 54px Retro">vs</div>''', '#281139')

# 4 · Cozy Nights (night cream in the snow village)
page('04-cozy-nights.html', scene(I14 + 'hat-scarf.png', '#3d2b63', 240) + f'''
<div class="ab" style="left:0;right:0;top:230px;display:flex;justify-content:center;align-items:center;gap:14px"><img src="{LOGO}" style="width:80px;height:80px"><span style="font:700 40px Cinzel;color:#fff;letter-spacing:.08em">KABOGERA CHRISTMAS</span></div>
<div class="ab" style="left:0;right:0;top:340px;text-align:center;font:800 190px/1 Mont;letter-spacing:-.03em;color:#fff;text-shadow:0 8px 30px rgba(30,10,60,.45)">Cozy<br>Nights</div>
<div class="ab" style="left:0;right:0;top:1540px;text-align:center;font:600 34px Mont;color:#fff">Renew &amp; Resurfacing Night Cream<br><span style="opacity:.8;font-size:28px">cares for skin overnight</span></div>''', '#3d2b63')

# 5 · Full table. Full glow. (Noche Buena)
page('05-noche-buena.html', scene(I15 + 'noche-buena.png', '#4a0610', 320) + brand() + f'''
<div class="ab cap" style="left:0;right:0;top:350px;text-align:center;color:#f3d58f">Noche Buena 2026</div>
<div class="ab" style="left:0;right:0;top:395px;text-align:center;font:800 120px/1 Mont;letter-spacing:-.03em;color:#fbf1df">Full table.</div>
<div class="ab gold" style="left:0;right:0;top:510px;text-align:center;font:italic 400 140px/1 Inst">Full glow.</div>
<div class="cta" style="top:1600px;background:#fbf1df;color:#4a0610">🎄 Maligayang Noche Buena!</div>''', '#4a0610')

# 6 · The best gift is inside. (ornament)
page('06-best-gift-inside.html', scene(I15 + 'ornament-box-clean.png', '#5a0612', 260) + brand() + f'''
<div class="ab cap" style="left:0;right:0;top:360px;text-align:center;color:#f6dfa6">The Holiday Edit</div>
<div class="ab" style="left:0;right:0;top:400px;text-align:center;font:400 120px/1.02 Inst;color:#fbf1df">The best gift<br>is <i class="gold" style="padding-right:8px">inside.</i></div>
<div class="ab" style="left:0;right:0;top:1520px;text-align:center;font:600 30px Mont;color:#fbf1df">Renew &amp; Resurfacing Night Cream · 10 g</div>
<div class="cta" style="top:1590px;background:#f3d58f;color:#5a0612">💬 Message us to order</div>''', '#5a0612')

# 7 · How to order (flat-lay tree)
step = lambda n, t, d: f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:26px"><div style="width:74px;height:74px;border-radius:50%;background:#f3d58f;color:#5a0612;display:flex;align-items:center;justify-content:center;font:400 44px Retro;flex:none">{n}</div><div><div style="font:800 36px Mont;color:#fbf1df">{t}</div><div style="font:600 25px Mont;color:rgba(251,241,223,.8)">{d}</div></div></div>'
page('07-how-to-order.html', f'''
<div class="ab" style="inset:-60px;background:url(../14-christmas-classic/images/flatlay-tree-5-fixed.png) center/cover;filter:blur(40px) brightness(.6)"></div>
<div class="ab" style="inset:0;background:#5a0612;opacity:.6"></div>
<img class="ab" src="../14-christmas-classic/images/flatlay-tree-5-fixed.png" style="left:140px;top:330px;width:800px;height:1066px;object-fit:cover;object-position:50% 70%;border-radius:36px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)">
{brand()}
<div class="ab gold" style="left:0;right:0;top:350px;text-align:center;font:italic 700 92px/1 Didone">How to order</div>
<div class="ab" style="left:110px;right:110px;top:1260px;padding:44px 50px 20px;border-radius:36px;background:rgba(40,4,10,.85);border:1px solid rgba(243,213,143,.45)">
 {step(1, "Message our page", "Tell us which essentials you want")}
 {step(2, "Pay securely", "GCash · GoTyme · Maya (no COD)")}
 {step(3, "Unwrap your glow", "Main · NCR · Southern Leyte · Hong Kong")}
</div>''', '#5a0612')
print('ok')
