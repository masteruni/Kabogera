# Premium New Year statics, 1080x1350.   sets.py renders art/*.png, then: python3 build.py && node render.cjs
F, A = '../../brand/fonts/', '../../brand/assets/'
CSS = f'''@font-face{{font-family:Ser;src:url("{F}InstrumentSerif-normal-400.woff2")}}@font-face{{font-family:Ser;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2")}}
*{{box-sizing:border-box;margin:0;padding:0}}.post{{position:relative;width:1080px;height:1350px;overflow:hidden;text-align:center}}.post>*{{position:absolute}}.a{{left:0;top:0;width:1080px;height:1350px;object-fit:cover}}
.h{{left:0;right:0;font:400 138px/.96 Ser;letter-spacing:-.022em;white-space:nowrap}}.s{{font:600 23px/1.5 Mont;letter-spacing:.02em}}.n{{width:240px;font:600 22px/1.3 Mont;letter-spacing:.02em}}.n i{{font:italic 400 36px/1 Ser;margin-right:9px;letter-spacing:0}}
.f{{left:64px;right:64px;bottom:44px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;font:600 21px Mont;letter-spacing:.02em}}.f :first-child{{text-align:left}}.f :last-child{{text-align:right}}.f img{{width:60px;height:60px;border-radius:50%;background:#fff;padding:3px}}'''
foot = lambda r='Message us to order', c='': f'<div class="f" style="{c}"><span>Kabogera Beauty 美</span><img src="{A}kabogera-logo-cutout-512.png"><span>{r}</span></div>'
def page(n, art, ink, body): open(n+'.html', 'w').write(f'<!doctype html><html lang="tl"><meta charset="utf-8"><title>{n}</title><style>{CSS}</style><body><div class="post" id="post" style="color:{ink}">{art}{body}</div></body></html>')
im = lambda k: f'<img class="a" src="art/{k}.png">'; P = '#35104f'; I = '#fff8f0'; G = '#f6cf9b'
step = lambda x, y, n, t: f'<div class="n" style="left:{x-120:.0f}px;top:{y}px"><i>{n}</i>{t}</div>'; T = ('Cleanse', 'Exfoliate', 'Treat', 'Protect', 'Renew')
page('01-bagong-taon', im('year'), I, f'<div class="h" style="top:120px;font-size:158px">Bagong taon,<br><i style="color:{G}">bagong glow.</i></div>'+foot('Happy New Year'))
page('02-isang-glow', im('steps'), P, '<div class="h" style="top:82px">Limang hakbang,<br><i>isang glow.</i></div>'+''.join(step(540+x*37.6, 1150, i+1, t) for i, (x, t) in enumerate(zip((-10.8, -5.4, 0, 5.4, 10.9), T)))+foot())
page('03-kahit-maulap', im('spf'), '#2a1a5e', '<div class="h" style="top:82px;font-size:132px">Kahit maulap,<br><i>mag-SPF.</i></div>'+foot())
page('04-umaga-gabi', '<img class="a" style="width:540px" src="art/am.png"><img class="a" style="left:540px;width:540px" src="art/pm.png">', P, f'<div class="h" style="top:86px;right:540px">Umaga</div><div class="h" style="top:86px;left:540px;color:{I}"><i>Gabi</i></div><div class="s" style="top:240px;left:0;width:540px">Huling step: UV Gel SPF 50</div><div class="s" style="top:240px;left:540px;width:540px;color:{I}">Huling step: Night Cream</div>'+foot(f'<b style="color:{I};font-weight:600">Message us to order</b>'))
page('05-aling-step', im('niches'), I, '<div class="h" style="top:64px;font-size:118px">Aling step ang<br><i>lagi mong ini-skip?</i></div>'+''.join(step(540+x*32.7, y, i+1, t) for i, ((x, y), t) in enumerate(zip(((-8.2, 768), (0, 768), (8.2, 768), (-5.6, 1192), (5.6, 1192)), T)))+foot('I-comment ang number'))
page('06-reset-na', im('water'), P, '<div class="h" style="top:104px;font-size:146px">Tapos na ang party.<br><i>Reset na.</i></div>'+foot())
