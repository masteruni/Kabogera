# Instagram-native look: full photo, IG-style text blocks (white highlight boxes), native-looking stickers.
# python3 build_ig.py && node ig/render.cjs
F = '../../../brand/fonts/'
CSS = f'''@font-face{{font-family:Sans;src:url("{F}DMSans-latin.woff2");font-weight:100 1000}}
@font-face{{font-family:Hand;src:url("{F}Caveat-normal-700.woff2");font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Sans}} .ab{{position:absolute}}
.txt{{position:absolute;left:0;right:0;text-align:center;line-height:1.55}}
.txt span{{background:#fff;color:#1a1a1a;font:700 56px Sans;padding:6px 22px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.small span{{font:600 40px Sans}}
.dark span{{background:#2a0f45;color:#fff}}
.sticker{{position:absolute;left:50%;transform:translateX(-50%);background:#fff;border-radius:28px;box-shadow:0 10px 30px rgba(0,0,0,.25);font-family:Sans}}
.link{{display:flex;align-items:center;gap:14px;padding:20px 34px;font:700 36px Sans;color:#3b6ef5;border-radius:22px}}
.mention{{position:absolute;font:700 36px Sans;color:#fff;background:linear-gradient(90deg,#a34bd6,#e24d8f);padding:10px 22px;border-radius:14px}}
'''
def page(name, img, body):
    open(f'ig/{name}.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>story</title><style>{CSS}</style></head><body><div class="post" id="post"><img class="ab" src="../full/{img}.png" style="inset:0;width:1080px;height:1920px">{body}</div></body></html>')
poll = lambda q, a, b: f'''<div class="sticker" style="top:1560px;width:640px;padding:0 0 28px"><div style="background:linear-gradient(90deg,#8a4fd6,#e24d8f);color:#fff;font:700 34px Sans;text-align:center;padding:22px;border-radius:28px 28px 0 0">{q}</div>
<div style="display:flex;gap:16px;padding:24px 24px 0"><div style="flex:1;text-align:center;padding:22px 0;border-radius:18px;background:#f2f2f2;font:700 34px Sans;color:#222">{a}</div><div style="flex:1;text-align:center;padding:22px 0;border-radius:18px;background:#f2f2f2;font:700 34px Sans;color:#222">{b}</div></div></div>'''
link = lambda top, t='Message us to order': f'<div class="sticker link" style="top:{top}px">🔗 {t.upper()}</div>'

page('01-ilang-tulog', 'gift-stack', '''<div class="txt" style="top:300px"><span>ilang tulog na lang? 🎄</span></div>
<div class="ab" style="left:0;right:0;top:1560px;text-align:center"><div style="display:inline-block;background:#fff;border-radius:24px;padding:22px 34px;box-shadow:0 10px 30px rgba(0,0,0,.25)"><div style="font:700 26px Sans;color:#8a4fd6;letter-spacing:.1em">CHRISTMAS COUNTDOWN</div><div style="font:800 64px Sans;color:#222">Christmas 🎄</div><div style="font:600 24px Sans;color:#888">Dec 25 · Tap to remind me</div></div></div>''')
page('02-christmas-morning', 'tree-morning', '''<div class="txt" style="top:320px"><span>christmas morning essentials ✨</span></div>
<div class="txt small" style="top:430px"><span>all 5 🤍</span></div>''' + link(1600))
page('03-gingerbread', 'gingerbread', '''<div class="ab" style="left:90px;top:330px;font:700 96px Hand;color:#fff;transform:rotate(-6deg);text-shadow:0 4px 14px rgba(0,0,0,.5)">sweet season 🍪</div>''' + poll('Which do you prefer?', '🍪 Cookies', '🍫 Cake'))
page('04-snow-or-sun', 'snow-globe', '''<div class="txt" style="top:330px"><span>snow or sun,</span><br><span>SPF pa rin ☀️</span></div>''' + link(1560, 'Shop UV Gel'))
page('05-mistletoe', 'mistletoe-clean', '''<div class="txt dark" style="top:1540px"><span>fresh start, every day 🧼</span></div>
<div class="mention" style="left:340px;top:1660px">@kabogerabeautyofficial</div>''')
page('06-simbang-gabi', 'simbang-gabi', '''<div class="txt" style="top:320px"><span>simbang gabi day 1 ⛪</span></div>
<div class="ab" style="left:120px;top:470px;background:#fff;border-radius:16px;padding:12px 24px;font:700 34px Sans;color:#c13584;box-shadow:0 8px 20px rgba(0,0,0,.2)">📍 PHILIPPINES</div>
<div class="ab" style="right:110px;top:1600px;font:700 70px Hand;color:#fff;transform:rotate(-5deg);text-shadow:0 3px 12px rgba(0,0,0,.6)">9 days, let's go! ✨</div>''')
page('07-see-you-2027', 'new-year', '''<div class="txt" style="top:330px"><span>see you in 2027 🎆</span></div>''' + poll('New year goal?', '✨ Glow up', '😴 More sleep'))
print('ok')
