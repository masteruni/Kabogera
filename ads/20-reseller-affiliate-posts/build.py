# Kabogera reseller & affiliate recruitment posts (1080x1350), campaign look from ads/18-19.
# python3 build.py && node render.cjs
F = '../../brand/fonts/'
A = '../../brand/assets/'
CSS = f'''@font-face{{font-family:Anton;src:url("{F}Anton-normal-400.woff2")}}
@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-800.woff2");font-weight:800}}
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#111}}
.post{{position:relative;width:1080px;height:1350px;overflow:hidden}} .ab{{position:absolute}}
.t{{position:absolute;font:400 130px/.92 Anton;color:#fff;text-transform:uppercase}}
.t i{{font:italic 400 1.08em/.9 Inst;text-transform:none;color:#f3d58f}}
.lil i{{color:#4a2370}}
.s{{position:absolute;font:600 25px/1.45 Mont;letter-spacing:.06em;color:#fff}}
.lil.s{{color:#4a2370}}
.foot{{position:absolute;left:60px;right:60px;bottom:48px;display:flex;align-items:center;justify-content:space-between}}
.foot .l{{display:flex;align-items:center;gap:12px}} .foot img{{width:62px;height:62px;background:#fff;border-radius:50%;padding:3px}}
.foot span{{font:600 23px Mont;letter-spacing:.18em;color:#fff}}
.pill{{font:800 22px Mont!important;letter-spacing:.14em!important;background:#fff;color:#4a2370!important;padding:16px 26px;border-radius:40px}}
.dark .pill{{background:#f3d58f}}
.fine{{position:absolute;left:60px;right:60px;font:600 17px/1.4 Mont;letter-spacing:.04em;opacity:.85}}
'''
def page(name, body, img=None, bg='#4a2370', foot_dark=False, dy=0):
    im = f'<img class="ab" src="full/{img}.png" style="left:0;top:{dy}px;width:1080px;height:1350px">' if img else ''
    sh = 'text-shadow:0 2px 10px rgba(0,0,0,.35)' if not foot_dark else ''
    foot = (f'<div class="foot {"dark" if not foot_dark else ""}"><div class="l" style="{sh}"><img src="{A}kabogera-logo-cutout-512.png">'
            f'<span>KABOGERA BEAUTY 美</span></div><span class="pill">MESSAGE US TO APPLY →</span></div>')
    open(name, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera post</title><style>{CSS}</style></head>'
                          f'<body><div class="post" id="post" style="background:{bg}">{im}{body}{foot}</div></body></html>')

FINE = 'Affiliates earn 10% commission on qualifying purchases made with their personal code. Approval and program terms apply.'

page('01-now-hiring.html', '''
<div class="s lil" style="left:60px;top:70px;font-weight:800;letter-spacing:.22em">RESELLERS &amp; AFFILIATES WANTED</div>
<div class="t lil" style="left:60px;top:120px;font-size:150px;color:#4a2370">Now hiring<br><i>glow-getters.</i></div>''', 'megaphone')

page('02-earn-10.html', f'''
<div class="t" style="left:60px;top:70px;font-size:250px;line-height:.85">Earn 10%</div>
<div class="t" style="left:66px;top:290px;font-size:120px"><i>while you glow.</i></div>
<div class="fine" style="top:415px;right:auto;width:560px;color:#fff">{FINE}</div>''', 'coins-pad')

page('03-no-stock.html', '''
<div class="t lil" style="left:60px;top:70px;font-size:112px;color:#4a2370">No stock.<br>No packing.<br><i>No shipping.</i></div>
<div class="s lil" style="right:60px;top:96px;width:330px;text-align:right">Just share your personal code.<br><b style="font-weight:800">Kabogera Affiliate Program</b></div>''', 'nostock')

page('04-boss-ganda.html', '''
<div class="t" style="left:0;right:0;top:70px;text-align:center;font-size:124px">Be your own<br><i>boss-ganda.</i></div>
<div class="s" style="left:0;right:0;top:330px;text-align:center">Become a Kabogera reseller. Message us for details.</div>''', 'boss-pad')

page('05-glow-shop.html', '''
<div class="t lil" style="left:60px;top:70px;font-size:140px;color:#4a2370">Open your<br>own <i>glow shop.</i></div>
<div class="s lil" style="left:64px;top:380px">Kabogera resellers wanted · Philippines &amp; abroad</div>''', 'shop')

# 06 family: real distributor portraits (approved) + "You?" circle
P = ['rein', 'icel', 'geneziel', 'arvin-jessa', 'you', 'coach-yeng', 'shaira', 'rowena', 'manilyn']
cells = ''
for i, p in enumerate(P):
    x, y = 150 + (i % 3) * 270, 420 + (i // 3) * 270
    if p == 'you':
        cells += (f'<div class="ab" style="left:{x}px;top:{y}px;width:240px;height:240px;border-radius:50%;border:4px dashed #f3d58f;'
                  f'display:flex;align-items:center;justify-content:center;font:italic 400 92px Inst;color:#f3d58f">You?</div>')
    else:
        cells += (f'<img class="ab" src="{A}distributor-{p}.jpeg" style="left:{x}px;top:{y}px;width:240px;height:240px;border-radius:50%;'
                  f'object-fit:cover;object-position:50% 25%;border:4px solid #cbb3e8">')
page('06-join-the-family.html', f'''
<div class="t" style="left:0;right:0;top:80px;text-align:center;font-size:130px">Join the<br><i>Kabogera family.</i></div>
{cells}''')

# 07 explainer: reseller vs affiliate
cut = '../09-holiday-concepts/cutouts/'
def col(x, bg, fg, title, rows, img):
    li = ''.join(f'<div style="margin-top:22px;display:flex;gap:14px"><span style="color:#d4a640">✦</span><span>{r}</span></div>' for r in rows)
    return (f'<div class="ab" style="left:{x}px;top:380px;width:465px;height:800px;border-radius:36px;background:{bg};color:{fg};padding:44px 40px">'
            f'<div style="font:400 84px/.95 Anton;text-transform:uppercase">{title}</div>'
            f'<div style="font:600 25px/1.4 Mont;margin-top:12px">{li}</div>'
            f'<img src="{cut}{img}.png" style="position:absolute;right:30px;bottom:30px;height:330px"></div>')
page('07-reseller-or-affiliate.html', '''
<div class="t" style="left:60px;top:80px;font-size:120px">Reseller or<br><i>affiliate?</i></div>
<div class="s" style="right:60px;top:250px;text-align:right">Two ways to<br>grow with us.</div>''' +
     col(60, '#cbb3e8', '#4a2370', 'Reseller', ['Buy &amp; sell the Perfect Series', 'Run your own glow shop', 'Philippines &amp; abroad', 'Message us for details'], 'set') +
     col(555, '#fff', '#4a2370', 'Affiliate', ['Share your personal code', 'Earn 10% on qualifying purchases', 'No inventory, packing or shipping', 'Approval &amp; terms apply'], 'serum'))
print('ok')
