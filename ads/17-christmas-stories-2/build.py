# Kabogera Christmas Stories, set 2 (new scenes). python3 build.py && node render.cjs
F = '../../brand/fonts/'
CSS = f'''@font-face{{font-family:Script;src:url("{F}GreatVibes-normal-400.woff2")}}
@font-face{{font-family:Retro;src:url("{F}Gloock-normal-400.woff2")}}
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-800.woff2");font-weight:800}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1920px;overflow:hidden}} .ab{{position:absolute}} .bg{{position:absolute;inset:0;width:1080px;height:1920px}}
.gold{{background:linear-gradient(180deg,#fff4d8 0%,#f3d58f 45%,#c99a4b 78%,#f6dfa6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 12px rgba(0,0,0,.4))}}
.cap{{font:600 22px Mont;letter-spacing:.3em;text-transform:uppercase}}
.cta{{position:absolute;left:50%;top:1610px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;padding:22px 44px;border-radius:60px;font:800 34px Mont;white-space:nowrap;box-shadow:0 16px 34px -14px rgba(0,0,0,.55)}}
.brand{{position:absolute;left:0;right:0;top:220px;display:flex;justify-content:center;align-items:center;gap:14px}} .brand img{{width:80px;height:80px}} .brand span{{font:800 28px Mont;letter-spacing:.22em;color:#fff}}
.sub{{position:absolute;left:0;right:0;text-align:center;font:600 30px Mont;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.6)}}
'''
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
def page(name, img, tint, body, cta, ctabg='#f3d58f', ctafg='#2a0f45'):
    shade = (f'<div class="ab" style="left:0;right:0;top:0;height:820px;background:linear-gradient(180deg,{tint} 0%,{tint}cc 35%,transparent 100%)"></div>'
             f'<div class="ab" style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,{tint} 0%,{tint}aa 40%,transparent 100%)"></div>')
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera story</title><style>{CSS}</style></head><body><div class="post" id="post"><img class="bg" src="full/{img}.png">{shade}'
                          f'<div class="brand"><img src="{LOGO}"><span>KABOGERA</span></div>{body}<div class="cta" style="background:{ctabg};color:{ctafg}">{cta}</div></div></body></html>')

page('01-ilang-tulog.html', 'gift-stack', '#1e0f0a', '''
<div class="ab cap" style="left:0;right:0;top:320px;text-align:center;color:#f3d58f">Christmas countdown</div>
<div class="ab" style="left:0;right:0;top:356px;text-align:center;font:400 108px/1 Retro;color:#fbf1df">Ilang tulog<br><span class="gold">na lang?</span></div>
<div class="sub" style="top:1520px">Top of the list: Ultimate Serum ✨</div>''', '💬 Message us to order')

page('02-christmas-morning.html', 'tree-morning', '#1c1430', '''
<div class="ab" style="left:0;right:0;top:330px;text-align:center;font:400 120px/1 Inst;color:#fbf1df">Christmas<br><i class="gold" style="padding-right:10px">morning glow.</i></div>
<div class="sub" style="top:1520px">The Perfect Series · five essentials, one ritual</div>''', '🎄 Message us to order')

page('03-gingerbread.html', 'gingerbread', '#2a1608', '''
<div class="ab" style="left:0;right:0;top:318px;text-align:center;font:800 98px/1 Mont;letter-spacing:-.03em;color:#fbf1df">Sweet season,</div>
<div class="ab gold" style="left:0;right:0;top:412px;text-align:center;font:italic 400 108px/1 Inst">smooth skin.</div>
<div class="sub" style="top:1520px">Multi Action Essence · with 5% glycolic acid</div>''', '🍪 Message us to order')

page('04-snow-or-sun.html', 'snow-globe', '#120f38', '''
<div class="ab cap" style="left:0;right:0;top:340px;text-align:center;color:#c9c0ff">Illuminating UV Gel · SPF 50</div>
<div class="ab" style="left:0;right:0;top:380px;text-align:center;font:400 132px/1 Retro;color:#fff">Snow or sun,</div>
<div class="ab gold" style="left:0;right:0;top:520px;text-align:center;font:400 150px/1 Retro">SPF on.</div>
<div class="sub" style="top:1520px">Lightweight gel · every morning, even on holidays</div>''', '☀️ Message us to order', '#fff', '#120f38')

page('05-mistletoe.html', 'mistletoe-clean', '#3a0614', '''
<div class="ab" style="left:70px;top:340px;font:400 108px/1 Script;color:#fbf1df;text-shadow:0 4px 16px rgba(0,0,0,.5)">Meet me</div>
<div class="ab" style="left:70px;top:450px;font:400 76px/1.02 Inst;color:#fbf1df;text-shadow:0 4px 16px rgba(0,0,0,.5)">under the<br><i class="gold">mistletoe.</i></div>
<div class="sub" style="top:1520px">Perfect Bar Soap · a fresh start, every day</div>''', '💌 Message us to order')

page('06-simbang-gabi.html', 'simbang-gabi', '#141a3a', '''
<div class="ab cap" style="left:0;right:0;top:340px;text-align:center;color:#ffd9a0">Simbang Gabi 2026</div>
<div class="ab" style="left:0;right:0;top:380px;text-align:center;font:400 124px/1 Inst;color:#fff">Simbang Gabi,</div>
<div class="ab gold" style="left:0;right:0;top:500px;text-align:center;font:italic 400 140px/1 Inst">simbang glow.</div>
<div class="sub" style="top:665px">Early mornings, fresh skin ✨</div>''', '⛪ Kumpletuhin ang 9 days!', '#fff', '#141a3a')

page('07-see-you-2027.html', 'new-year', '#160a2e', '''
<div class="ab cap" style="left:0;right:0;top:340px;text-align:center;color:#e6d6f2">Happy New Year</div>
<div class="ab" style="left:0;right:0;top:380px;text-align:center;font:400 124px/1 Inst;color:#fff">See you in</div>
<div class="ab gold" style="left:0;right:0;top:500px;text-align:center;font:400 190px/1 Retro">2027.</div>
<div class="sub" style="top:715px">Night Cream · renew overnight, start the year glowing</div>''', '🎆 Message us to order')
print('ok')
