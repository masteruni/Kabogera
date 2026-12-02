# Kabogera classic Christmas set (reference: festive commercial posts). python3 build.py && node render.cjs
F = '../../brand/fonts/'
CSS = f'''@font-face{{font-family:Script;src:url("{F}GreatVibes-normal-400.woff2")}}
@font-face{{font-family:Cinzel;src:url("{F}CinzelDecorative-normal-700.woff2")}}
@font-face{{font-family:Retro;src:url("{F}Gloock-normal-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-800.woff2");font-weight:800}}
@font-face{{font-family:Didone;src:url("{F}PlayfairDisplay-latin.woff2");font-weight:400 900}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1350px;overflow:hidden}} .ab{{position:absolute}} .bg{{position:absolute;inset:0;width:1080px;height:1350px}}
.gold{{background:linear-gradient(180deg,#fff4d8 0%,#f3d58f 45%,#c99a4b 75%,#f6dfa6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 10px rgba(0,0,0,.35))}}
.brand{{display:flex;align-items:center;justify-content:center;gap:14px}} .brand img{{width:86px;height:86px}} .brand span{{font:800 30px Mont;letter-spacing:.22em}}
'''
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
brand = lambda top, col='#fff': f'<div class="ab brand" style="left:0;right:0;top:{top}px"><img src="{LOGO}"><span style="color:{col}">KABOGERA</span></div>'
def page(name, img, body):
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera Christmas</title><style>{CSS}</style></head><body><div class="post" id="post"><img class="bg" src="full/{img}.png">{body}</div></body></html>')
sparkle = lambda x, y, s: f'<svg class="ab" style="left:{x-s}px;top:{y-s}px" width="{2*s}" height="{2*s}" viewBox="-10 -10 20 20"><path d="M0-10C.6-2 2-.6 10 0 2 .6.6 2 0 10-.6 2-2 .6-10 0-2-.6-.6-2 0-10Z" fill="#fff3d0"/></svg>'

# 01 · Sleigh (red) — "Kabogera wishes you Merry Christmas"
page('01-merry-christmas-sleigh.html', 'sleigh-clean', f'''
<div class="ab" style="inset:0;background:radial-gradient(ellipse 80% 40% at 50% 18%,rgba(60,0,10,.35),transparent 70%)"></div>
{brand(46)}
<div class="ab" style="left:0;right:0;top:148px;text-align:center;font:700 30px Cinzel;letter-spacing:.2em;color:#f6dfa6">WISHES YOU</div>
<div class="ab gold" style="left:0;right:0;top:186px;text-align:center;font:400 200px/1 Script">Merry</div>
<div class="ab gold" style="left:0;right:0;top:372px;text-align:center;font:700 118px/1 Cinzel;letter-spacing:.02em">CHRISTMAS</div>
<img class="bg" src="cutouts/sleigh-clean.png">
<div class="ab" style="left:0;right:0;bottom:0;height:170px;background:linear-gradient(0deg,rgba(70,0,12,.85),rgba(70,0,12,0))"></div>
{sparkle(180,300,18)}{sparkle(910,250,14)}{sparkle(850,480,10)}{sparkle(240,520,9)}
<div class="ab" style="left:0;right:0;bottom:44px;text-align:center;font:800 40px Mont;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.45)"><span style="color:#f6dfa6">Gift the glow</span> · Message us to order</div>''')

# 02 · Santa (purple) — "Ho.. Ho.. Glow!"
page('02-ho-ho-glow.html', 'santa-sled-filled', f'''
{brand(46)}
<div class="ab" style="left:70px;top:170px;font:400 168px/.92 Retro;color:#fbf1df;text-shadow:0 6px 20px rgba(0,0,0,.3)">Ho..<br><span style="margin-left:70px">Ho..</span><br>Glow!</div>
<svg class="ab" style="left:80px;top:690px" width="560" height="40"><path d="M5 30 Q 280 0 555 12" stroke="#e9c27a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>
<div class="ab" style="left:84px;top:745px;font:600 28px Mont;color:#fbf1df">✦ <span style="font-weight:800;color:#f3d58f">The Perfect Series, gift-boxed</span> ✦</div>
<div class="ab" style="left:84px;top:792px;font:600 23px Mont;color:#e6d6f2">Santa's favorite delivery this Pasko</div>
<div class="ab" style="left:0;right:0;bottom:44px;text-align:center;font:800 34px Mont;color:#fbf1df">Message us to order · GCash · GoTyme · Maya</div>''')

# 03 · Hat & scarf (lavender dusk) — "Cozy Nights"
page('03-cozy-nights.html', 'hat-scarf', f'''
<div class="ab" style="inset:0;background:linear-gradient(180deg,rgba(40,20,70,.45),rgba(40,20,70,0) 42%)"></div>
<div class="ab" style="left:0;right:0;top:80px;display:flex;justify-content:center;align-items:center;gap:16px"><img src="{LOGO}" style="width:76px;height:76px"><span style="font:700 40px Cinzel;color:#fff;letter-spacing:.08em">KABOGERA CHRISTMAS</span></div>
<div class="ab" style="left:0;right:0;top:170px;text-align:center;font:800 190px/1 Mont;letter-spacing:-.03em;color:#fff;text-shadow:0 8px 30px rgba(30,10,60,.45)">Cozy Nights</div>
<div class="ab" style="left:0;right:0;bottom:44px;text-align:center;font:600 30px Mont;color:#3a1656;background:rgba(255,255,255,.78);padding:18px 0">Renew &amp; Resurfacing Night Cream · cares for skin overnight</div>''')

# 04 · Flat-lay tree (red) — "Merry Christmas! Gift your skin some extra glow."
page('04-merry-christmas-tree.html', 'flatlay-tree-5', f'''
{brand(40)}
<div class="ab gold" style="left:0;right:0;top:124px;text-align:center;font:italic 700 90px/1 Didone;letter-spacing:-.01em">MERRY CHRISTMAS!</div>
<div class="ab" style="left:0;right:0;top:232px;text-align:center;font:600 32px Mont;color:#fff">This Christmas, wrap your skin in a little extra glow.</div>
<div class="ab" style="left:0;right:0;bottom:46px;text-align:center;font:600 30px Mont;color:#fff">Five essentials, one beautiful ritual. Message us to order <b style="font-weight:800">Kabogera</b>.</div>''')
print('ok')
