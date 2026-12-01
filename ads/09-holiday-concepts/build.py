# Kabogera holiday concepts drawn in code around real product cut-outs. python3 build.py && node render.cjs
import math
from PIL import Image
SZ = {k: Image.open(f'cutouts/{k}.png').size for k in ['soap', 'essence', 'serum', 'uv', 'cream', 'set']}
def prod(k, cx, bottom, h=None, w=None, extra=''):  # place a cut-out by its bottom-centre
    iw, ih = SZ[k]; s = (h / ih) if h else (w / iw); W, H = iw * s, ih * s
    return f'<image href="cutouts/{k}.png" x="{cx-W/2:.0f}" y="{bottom-H:.0f}" width="{W:.0f}" height="{H:.0f}" {extra}/>'
STAR = lambda x, y, s, op=1, col='url(#gold)': f'<path transform="translate({x:.0f} {y:.0f}) scale({s/20:.2f})" d="M0-10L2.6-2.6 10 0 2.6 2.6 0 10-2.6 2.6-10 0-2.6-2.6Z" fill="{col}" opacity="{op}"/>'
R = lambda i, k, seed=0: (math.sin(i * k + seed) * 43758.5453 % 1 + 1) % 1
DEFS = '''<defs><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3d6"/><stop offset=".55" stop-color="#f3d58f"/><stop offset="1" stop-color="#b8904a"/></linearGradient>
<linearGradient id="goldH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a87d3e"/><stop offset=".5" stop-color="#f3d58f"/><stop offset="1" stop-color="#a87d3e"/></linearGradient>
<radialGradient id="plum" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#4b2270"/><stop offset=".6" stop-color="#281139"/><stop offset="1" stop-color="#150a20"/></radialGradient>
<radialGradient id="globeIn" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#e9dcff"/><stop offset=".6" stop-color="#b9a0e6"/><stop offset="1" stop-color="#7d5bb8"/></radialGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#1a0726" flood-opacity=".45"/></filter>
<clipPath id="globeClip"><circle cx="540" cy="660" r="360"/></clipPath></defs>'''
def page(name, svg):
    open(name, 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera holiday concept</title><style>
@font-face {{ font-family: Serif; src: url("../../brand/fonts/PlayfairDisplay-latin.woff2"); font-weight: 400 900; }}
@font-face {{ font-family: Sans; src: url("../../brand/fonts/DMSans-latin.woff2"); font-weight: 100 1000; }}
html,body{{margin:0;background:#111}} .post{{width:1080px;height:1350px;overflow:hidden}} svg{{display:block}}</style></head><body>
<div class="post" id="post"><svg width="1080" height="1350" viewBox="0 0 1080 1350">{DEFS}{svg}</svg></div></body></html>''')
T = lambda x, y, s, t, fill='#482466', w=600, fam='Serif', anchor='middle', ls=-0.02, st='': f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{s*ls:.1f}" {st}>{t}</text>'
EY = lambda x, y, t, fill='#c9a45c', s=22, anchor='middle': T(x, y, s, t, fill, 500, 'Sans', anchor, 0.3)

# 1 · Snow globe
snow_in = ''.join(f'<circle cx="{180+R(i,12.9)*720:.0f}" cy="{300+R(i,78.2)*700:.0f}" r="{2+R(i,37.7)*5:.1f}" fill="#fff" opacity="{.5+R(i,5.1)*.5:.2f}"/>' for i in range(110))
snow_out = ''.join(f'<circle cx="{R(i,3.3,1)*1080:.0f}" cy="{R(i,9.9,1)*1350:.0f}" r="{1+R(i,4.4,1)*3:.1f}" fill="#fff" opacity="{.15+R(i,6.6,1)*.35:.2f}"/>' for i in range(120))
trees = ''.join(f'<path d="M{x} {y}l{-s*.5} {s} h{s} z M{x} {y+s*.45}l{-s*.6} {s*.9} h{s*1.2} z" fill="#5e3f8f" opacity=".85"/>' for x, y, s in [(300, 800, 90), (360, 830, 60), (770, 790, 100), (720, 840, 56), (830, 850, 50)])
globe = f'''<rect width="1080" height="1350" fill="url(#plum)"/>{snow_out}
{EY(540,108,'MALIGAYANG PASKO','#f3d58f')}{T(540,200,84,'Shake up your glow.','url(#gold)')}
<g clip-path="url(#globeClip)"><rect x="180" y="300" width="720" height="720" fill="url(#globeIn)"/>{trees}
<ellipse cx="540" cy="975" rx="420" ry="120" fill="#fbf8ff"/><ellipse cx="540" cy="930" rx="300" ry="40" fill="#fff"/>
{prod('serum', 540, 955, h=470, extra='filter="url(#sh)"')}{snow_in}</g>
<circle cx="540" cy="660" r="360" fill="url(#glass)"/><circle cx="540" cy="660" r="360" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="5"/>
<path d="M300 470 A300 300 0 0 1 470 330" stroke="#fff" stroke-opacity=".7" stroke-width="10" stroke-linecap="round" fill="none"/>
<path d="M300 990 L780 990 L850 1130 L230 1130 Z" fill="url(#goldH)"/><rect x="250" y="1040" width="580" height="56" fill="#281139"/>
{T(540,1078,26,'KABOGERA BEAUTY 美','#f3d58f',600,'Sans','middle',0.3)}
{T(540,1200,30,'Ultimate Serum · 15 mL','#f3e9ff',600,'Sans','middle',0)}{T(540,1244,23,'Triple brightening + collagen renewal','#d9c8ea',400,'Sans','middle',0.01)}
{T(540,1305,18,'MESSAGE US TO ORDER','#f3d58f',600,'Sans','middle',0.3)}'''
page('01-snow-globe.html', globe)

# 2 · The Perfect Tree
tri = '<path d="M540 250 L930 1060 L150 1060 Z" fill="#3f8a63" opacity=".0"/>'
gar = ''.join(f'<path d="M{a} {y} Q 540 {y+70} {b} {y+10}" stroke="url(#goldH)" stroke-width="7" fill="none" stroke-linecap="round"/>' for a, b, y in [(430, 650, 520), (330, 760, 760), (230, 860, 1000)])
orns = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.35}" cy="{y-r*.35}" r="{r*.25}" fill="#fff" opacity=".5"/>' for x, y, r, c in [(330, 600, 18, '#8a62b8'), (760, 640, 16, '#f3d58f'), (250, 870, 20, '#f3d58f'), (840, 900, 18, '#8a62b8'), (540, 960, 14, '#8a62b8')])
tree = f'''<rect width="1080" height="1350" fill="#faf6fc"/><circle cx="540" cy="720" r="520" fill="#efe5f8"/>
{''.join(STAR(R(i,12.9,4)*1080, 330+R(i,78.2,4)*900, 10+R(i,37.7,4)*16, .6) for i in range(22))}
{EY(540,96,'THE PERFECT SERIES')}{T(540,178,78,'The Perfect Tree.')}
<path d="M540 290 L700 590 L380 590 Z" fill="#cbb2e8"/><path d="M540 470 L820 850 L260 850 Z" fill="#bea0e0"/><path d="M540 700 L930 1090 L150 1090 Z" fill="#b392db"/>
{gar}{orns}
{STAR(540, 300, 110)}
{prod('serum', 540, 560, h=230, extra='filter="url(#sh)"')}
{prod('essence', 430, 820, h=250, extra='filter="url(#sh)"')}{prod('uv', 650, 820, h=270, extra='filter="url(#sh)"')}
{prod('soap', 360, 1075, h=230, extra='filter="url(#sh)"')}{prod('cream', 720, 1075, w=290, extra='filter="url(#sh)"')}
<rect x="490" y="1090" width="100" height="44" rx="6" fill="#8a5a2c"/><rect x="470" y="1086" width="140" height="16" rx="4" fill="url(#goldH)"/>
{T(540,1196,30,'Five essentials. One beautiful ritual.','#3f2f4b',500,'Sans','middle',0)}
<rect x="0" y="1240" width="1080" height="110" fill="#281139"/>{T(540,1303,18,'GLOW BEYOND PERFECT · MESSAGE US TO ORDER','#f3d58f',600,'Sans','middle',0.3)}'''
page('02-perfect-tree.html', tree)

# 3 · Advent countdown (4 x 3 doors, five opened)
cells, opened = '', {1: 'soap', 4: 'serum', 6: 'uv', 9: 'essence', 11: 'cream'}
days = [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
for i, d in enumerate(days):
    x, y = 90 + (i % 3) * 310, 330 + (i // 3) * 220
    cells += f'<rect x="{x}" y="{y}" width="280" height="200" rx="18" fill="#3b1a58" stroke="#f3d58f" stroke-opacity=".5" stroke-width="2"/>'
    if i in opened:
        k = opened[i]; cells += f'<rect x="{x+8}" y="{y+8}" width="264" height="184" rx="12" fill="#efe5f8"/>'
        cells += prod(k, x + 140, y + 186, h=170) if k not in ('soap', 'cream') else prod(k, x + 140, y + 182, w=190 if k == 'cream' else 140)
        cells += f'<path d="M{x+8} {y+8} L{x-40} {y+30} L{x-40} {y+178} L{x+8} {y+192} Z" fill="#5a2c80" stroke="#f3d58f" stroke-opacity=".6" stroke-width="2"/>'
        cells += f'<rect x="{x+190}" y="{y+16}" width="70" height="38" rx="10" fill="#281139"/>' + T(x + 225, y + 44, 24, str(d), '#f3d58f', 700, 'Sans', 'middle', 0)
    else:
        cells += T(x + 140, y + 128, 84, str(d), 'url(#gold)', 600) + STAR(x + 248, y + 34, 16, .8) + f'<circle cx="{x+250}" cy="{y+100}" r="6" fill="#f3d58f"/>'
adv = f'''<rect width="1080" height="1350" fill="url(#plum)"/>{snow_out}
{EY(540,110,'DECEMBER 13 – 24','#f3d58f')}{T(540,200,86,'Countdown to Pasko.','url(#gold)')}{T(540,262,26,'Five essentials worth unwrapping.','#e3d6ec',400,'Sans','middle',0)}
{cells}
<rect x="0" y="1240" width="1080" height="110" fill="#1a0b26"/><image href="../../brand/assets/kabogera-logo-cutout-512.png" x="330" y="1246" width="98" height="98"/>
<rect x="450" y="1268" width="1" height="54" fill="#f3d58f" opacity=".4"/>{EY(475,1302,'GLOW BEYOND PERFECT · MESSAGE US TO ORDER','#f3d58f',16,'start')}'''
page('03-advent-countdown.html', adv)
print('ok')
