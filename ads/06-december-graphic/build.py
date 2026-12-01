# Generates the six December graphic posts (flat vector, brand purple + gold). python3 build.py && node render.cjs
import math
GOLD, GOLDHI, PLUM, VIOLET, MAUVE, LILAC, CREAM, INK = '#c9a45c', '#f3d58f', '#281139', '#482466', '#76508e', '#efe7f6', '#faf8f5', '#302637'
LOGO = '../../brand/assets/kabogera-logo-cutout-512.png'
DEFS = f'''<defs>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3d6"/><stop offset=".55" stop-color="{GOLDHI}"/><stop offset="1" stop-color="#b8904a"/></linearGradient>
<linearGradient id="goldH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8904a"/><stop offset=".5" stop-color="{GOLDHI}"/><stop offset="1" stop-color="#b8904a"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9e2ef"/><stop offset=".35" stop-color="#ffffff"/><stop offset="1" stop-color="#ddd3e6"/></linearGradient>
<linearGradient id="lil" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b79ad6"/><stop offset=".4" stop-color="#d9c6ef"/><stop offset="1" stop-color="#a988cc"/></linearGradient>
<radialGradient id="plumR" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#4b2270"/><stop offset=".6" stop-color="{PLUM}"/><stop offset="1" stop-color="#150a20"/></radialGradient>
<pattern id="marble" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="40" height="40" fill="#fff"/><rect width="13" height="40" fill="#8a62b8"/><rect x="13" width="5" height="40" fill="#c7b0e3"/></pattern>
<symbol id="star4" viewBox="-10 -10 20 20"><path d="M0-10L2.6-2.6 10 0 2.6 2.6 0 10-2.6 2.6-10 0-2.6-2.6Z" fill="url(#gold)"/></symbol>
<symbol id="lbl" viewBox="0 0 40 60"><rect x="1" y="1" width="38" height="58" rx="10" fill="{VIOLET}" stroke="{GOLD}" stroke-width="1.6"/><text x="20" y="27" font-family="Serif" font-weight="600" font-size="14" fill="{GOLDHI}" text-anchor="middle">KB</text><rect x="9" y="34" width="22" height="2" fill="{GOLDHI}" opacity=".8"/><rect x="11" y="40" width="18" height="2" fill="{GOLDHI}" opacity=".6"/></symbol>
<symbol id="soap" viewBox="0 0 160 120"><rect x="4" y="4" width="152" height="112" rx="16" fill="url(#marble)"/><rect x="58" y="4" width="44" height="112" fill="{VIOLET}"/><rect x="58" y="4" width="3" height="112" fill="{GOLDHI}"/><rect x="99" y="4" width="3" height="112" fill="{GOLDHI}"/><circle cx="80" cy="44" r="11" fill="none" stroke="{GOLDHI}" stroke-width="2.4"/><text x="80" y="49" font-family="Serif" font-weight="600" font-size="12" fill="{GOLDHI}" text-anchor="middle">KB</text><rect x="66" y="66" width="28" height="3" fill="{GOLDHI}" opacity=".8"/><rect x="69" y="74" width="22" height="3" fill="{GOLDHI}" opacity=".6"/><rect x="4" y="4" width="152" height="112" rx="16" fill="none" stroke="#5a3a7a" stroke-opacity=".25" stroke-width="2"/></symbol>
<symbol id="serum" viewBox="0 0 80 190"><rect x="26" y="0" width="28" height="50" rx="13" fill="#fdfcff" stroke="#d8cfe3" stroke-width="2"/><rect x="20" y="46" width="40" height="26" rx="4" fill="url(#goldH)"/><path d="M14 80q0-8 10-8h32q10 0 10 8v96q0 12-12 12H26q-12 0-12-12Z" fill="url(#glass)" stroke="#d8cfe3" stroke-width="2"/><use href="#lbl" x="20" y="100" width="40" height="62"/></symbol>
<symbol id="tube" viewBox="0 0 70 240"><rect x="6" y="0" width="58" height="16" rx="2" fill="#fff" stroke="#d8cfe3" stroke-width="2"/><path d="M6 14h58l-8 170q-1 10-11 10H25q-10 0-11-10Z" fill="url(#glass)" stroke="#d8cfe3" stroke-width="2"/><path d="M25 194h20l-4 40q-1 6-6 6t-6-6Z" fill="#fff" stroke="#d8cfe3" stroke-width="2"/><rect x="16" y="34" width="38" height="132" rx="12" fill="{VIOLET}" stroke="{GOLD}" stroke-width="1.6"/><text x="35" y="60" font-family="Serif" font-weight="600" font-size="13" fill="{GOLDHI}" text-anchor="middle">KB</text><circle cx="35" cy="140" r="10" fill="none" stroke="{GOLDHI}" stroke-width="2"/><text x="35" y="144" font-family="Sans" font-weight="700" font-size="9" fill="{GOLDHI}" text-anchor="middle">50</text><rect x="31" y="72" width="3" height="52" fill="{GOLDHI}" opacity=".7"/><rect x="37" y="76" width="3" height="44" fill="{GOLDHI}" opacity=".5"/></symbol>
<symbol id="jar" viewBox="0 0 170 120"><rect x="12" y="0" width="146" height="34" rx="12" fill="url(#lil)"/><rect x="6" y="30" width="158" height="86" rx="18" fill="url(#lil)"/><rect x="18" y="50" width="134" height="46" rx="8" fill="{VIOLET}" stroke="{GOLD}" stroke-width="1.6"/><circle cx="42" cy="73" r="11" fill="none" stroke="{GOLDHI}" stroke-width="2"/><text x="42" y="77" font-family="Serif" font-weight="600" font-size="10" fill="{GOLDHI}" text-anchor="middle">KB</text><rect x="62" y="64" width="72" height="3" fill="{GOLDHI}" opacity=".8"/><rect x="62" y="72" width="60" height="3" fill="{GOLDHI}" opacity=".6"/><rect x="62" y="80" width="66" height="3" fill="{GOLDHI}" opacity=".6"/></symbol>
<symbol id="essence" viewBox="0 0 90 200"><rect x="22" y="0" width="46" height="46" rx="10" fill="url(#lil)"/><path d="M8 58q0-14 14-14h46q14 0 14 14v128q0 14-14 14H22q-14 0-14-14Z" fill="url(#lil)"/><use href="#lbl" x="18" y="78" width="54" height="96"/></symbol>
</defs>'''
STARS = lambda seed, n, op, area=(0,0,1080,1350): ''.join(f'<use href="#star4" x="{area[0]+(math.sin(i*91.7+seed)*43758.5%1+1)%1*area[2]-9:.0f}" y="{area[1]+(math.sin(i*12.9+seed)*15731.7%1+1)%1*area[3]-9:.0f}" width="{10+((i*7)%4)*6}" height="{10+((i*7)%4)*6}" opacity="{op}"/>' for i in range(n))
def page(name, body, bg):
    open(name, 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Kabogera December graphic</title><style>
@font-face {{ font-family: Serif; src: url("../../brand/fonts/PlayfairDisplay-latin.woff2"); font-weight: 400 900; }}
@font-face {{ font-family: Sans; src: url("../../brand/fonts/DMSans-latin.woff2"); font-weight: 100 1000; }}
html,body{{margin:0;background:#111}} .post{{width:1080px;height:1350px;position:relative;overflow:hidden}} svg{{display:block}}
</style></head><body><div class="post" id="post"><svg width="1080" height="1350" viewBox="0 0 1080 1350">{DEFS}{bg}{body}</svg></div></body></html>''')
T = lambda x, y, s, txt, fill=VIOLET, w=600, fam='Serif', anchor='middle', ls=-0.02, extra='': f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{s*ls:.1f}" {extra}>{txt}</text>'
EY = lambda x, y, txt, fill=GOLD, s=22, anchor='middle': T(x, y, s, txt, fill, 500, 'Sans', anchor, 0.28)
FOOT = lambda dark=True: (f'<rect x="0" y="1240" width="1080" height="110" fill="{PLUM if dark else PLUM}"/><image href="{LOGO}" x="330" y="1246" width="98" height="98"/><rect x="450" y="1268" width="1" height="54" fill="{GOLDHI}" opacity=".4"/>' + EY(475, 1302, 'GLOW BEYOND PERFECT · MESSAGE US TO ORDER', GOLDHI, 16, 'start'))
CREAMBG = f'<rect width="1080" height="1350" fill="{CREAM}"/><circle cx="540" cy="560" r="620" fill="{LILAC}" opacity=".7"/>'
PLUMBG = '<rect width="1080" height="1350" fill="url(#plumR)"/>'

# 01 · Give the gift of glow: big flat gift box, lid lifting, sparkles out
gift = f'''{EY(540,150,'DECEMBER · THE GIFT OF GLOW', GOLDHI)}{T(540,262,104,'Give the gift',"url(#gold)")}{T(540,372,104,'of glow.',"url(#gold)")}
<g transform="translate(540 860)">
 <ellipse cx="0" cy="270" rx="330" ry="34" fill="#000" opacity=".25"/>
 <rect x="-270" y="-60" width="540" height="330" rx="18" fill="{VIOLET}"/><rect x="-270" y="-60" width="540" height="330" rx="18" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".6"/>
 <rect x="-40" y="-60" width="80" height="330" fill="url(#goldH)"/><rect x="-270" y="70" width="540" height="70" fill="url(#goldH)" opacity=".95"/>
 <g transform="translate(0 -110) rotate(-8)"><rect x="-300" y="-40" width="600" height="96" rx="16" fill="#5a2c80"/><rect x="-40" y="-40" width="80" height="96" fill="url(#goldH)"/>
  <path d="M0-40C-60-150-200-150-170-70-150-20-60-30 0-40ZM0-40C60-150 200-150 170-70 150-20 60-30 0-40Z" fill="url(#gold)" stroke="#b8904a" stroke-width="3"/><circle cx="0" cy="-42" r="26" fill="url(#gold)" stroke="#b8904a" stroke-width="3"/></g>
 <g opacity=".95"><path d="M-30-170L-120-380M0-175L0-420M30-170L120-380M-60-160L-240-300M60-160L240-300" stroke="url(#gold)" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 18"/></g>
 <use href="#star4" x="-150" y="-430" width="44" height="44"/><use href="#star4" x="110" y="-460" width="56" height="56"/><use href="#star4" x="-300" y="-330" width="30" height="30"/><use href="#star4" x="260" y="-340" width="36" height="36"/>
</g>
{T(540,1190,32,'Perfect Skin Essentials Set',"#f3e9ff",500,'Sans','middle',0)}'''
page('01-gift-of-glow.html', gift + FOOT(), PLUMBG + STARS(3, 26, .35, (0, 0, 1080, 1200)))

# 02 · Gift guide: 2x2 cards with product illustrations
cards = [('soap', 'FOR THE FRESH-START FRIEND', 'Perfect Bar Soap', 160, 120), ('serum', 'FOR THE GLOW-GETTER', 'Ultimate Serum', 80, 190),
         ('tube', 'FOR THE ALWAYS-OUTDOORS TITA', 'UV Gel SPF 50', 70, 240), ('jar', 'FOR THE ONE WHO NEEDS REST', 'Night Cream', 170, 120)]
g = f'{EY(540,120,"KABOGERA GIFT GUIDE")}{T(540,210,78,"A gift for every glow.","url(#ink)")}'
g = g.replace('url(#ink)', VIOLET)
for i, (sym, ey, nm, w, h) in enumerate(cards):
    cx, cy = 290 + (i % 2) * 500, 280 + (i // 2) * 470
    sc = min(220 / w, 210 / h)
    g += f'<rect x="{cx-225}" y="{cy}" width="450" height="440" rx="34" fill="#fff" stroke="{GOLD}" stroke-opacity=".45" stroke-width="2"/>'
    g += f'<circle cx="{cx}" cy="{cy+175}" r="125" fill="{LILAC}"/>' + STARS(i * 9 + 1, 4, .8, (cx - 190, cy + 30, 380, 260))
    g += f'<use href="#{sym}" x="{cx-w*sc/2:.0f}" y="{cy+175-h*sc/2:.0f}" width="{w*sc:.0f}" height="{h*sc:.0f}"/>'
    g += f'<text x="{cx-200}" y="{cy+62}" font-family="Serif" font-weight="600" font-size="34" fill="{GOLD}">0{i+1}</text>'
    g += EY(cx, cy + 360, ey, GOLD, 16) + T(cx, cy + 404, 36, nm)
page('02-gift-guide.html', g + FOOT(), CREAMBG + STARS(5, 14, .5))

# 03 · Party season: ornaments hanging on gold strings + serum and tube
orn = ''
for i, (x, L, r, col) in enumerate([(170, 260, 70, VIOLET), (330, 150, 54, '#b79ad6'), (760, 190, 62, '#b79ad6'), (920, 300, 78, VIOLET), (560, 90, 40, GOLD)]):
    orn += f'<line x1="{x}" y1="0" x2="{x}" y2="{L}" stroke="{GOLD}" stroke-width="2"/><rect x="{x-14}" y="{L-6}" width="28" height="20" rx="4" fill="url(#goldH)"/><circle cx="{x}" cy="{L+14+r}" r="{r}" fill="{col}"/><path d="M{x-r} {L+14+r}q{r} {r*0.5} {2*r} 0" stroke="{GOLDHI}" stroke-width="3" fill="none" opacity=".8"/><circle cx="{x-r*0.4}" cy="{L+14+r*0.6}" r="{r*0.18}" fill="#fff" opacity=".45"/>'
party = orn + f'''{EY(540,560,'PARTY SEASON', GOLDHI)}{T(540,670,108,'Party season.',"url(#gold)")}{T(540,782,108,'Glow on.',"url(#gold)")}
<ellipse cx="540" cy="1196" rx="240" ry="22" fill="#000" opacity=".3"/>
<use href="#serum" x="388" y="850" width="148" height="351"/><use href="#tube" x="585" y="830" width="102" height="350" transform="rotate(8 636 1005)"/>
{T(250,1000,28,'Ultimate Serum',"#f3e9ff",500,'Sans','middle',0)}{T(250,1038,20,'for radiance',GOLDHI,400,'Sans','middle',0.05)}
{T(860,1000,28,'UV Gel SPF 50',"#f3e9ff",500,'Sans','middle',0)}{T(860,1038,20,'for daytime parties',GOLDHI,400,'Sans','middle',0.05)}'''
conf = ''.join(f'<rect x="{(math.sin(i*3.7)*4375.5%1+1)%1*1080:.0f}" y="{(math.sin(i*9.1)*1573.7%1+1)%1*1200:.0f}" width="{8+i%3*4}" height="{16+i%4*4}" rx="3" fill="{[GOLDHI,"#d8c3ee","#ffffff",GOLD][i%4]}" opacity=".55" transform="rotate({i*37%180} {(math.sin(i*3.7)*4375.5%1+1)%1*1080:.0f} {(math.sin(i*9.1)*1573.7%1+1)%1*1200:.0f})"/>' for i in range(60))
page('03-party-season.html', party + FOOT(), PLUMBG + conf)

# 04 · Balikbayan box: kraft box with open flaps, products peeking out, dotted flight path
bb = f'''{EY(540,120,'UUWI KA BA NGAYONG PASKO?')}{T(540,222,92,'Isama sa')}{T(540,324,92,'balikbayan box.')}
<path d="M140 560 Q 540 330 940 520" fill="none" stroke="{MAUVE}" stroke-width="4" stroke-dasharray="4 16" stroke-linecap="round"/>
<g transform="translate(940 520) rotate(18)"><path d="M-40 0L40-4 52 0 40 4Z M-6-2L-18-34-6-34 14-2Z M-6 2L-18 34-6 34 14 2Z M-36-2L-44-16-38-16-28-2Z M-36 2L-44 16-38 16-28 2Z" fill="{VIOLET}"/></g>
<circle cx="140" cy="560" r="12" fill="{GOLD}"/>
<g transform="translate(540 830)">
 <ellipse cx="0" cy="300" rx="340" ry="30" fill="{VIOLET}" opacity=".15"/>
 <use href="#essence" x="-210" y="-300" width="110" height="244"/><use href="#serum" x="-90" y="-280" width="100" height="238"/><use href="#tube" x="30" y="-330" width="76" height="260" transform="rotate(10 68 -200)"/><use href="#jar" x="110" y="-170" width="150" height="106"/>
 <path d="M-300-80L-380-170 -60-170 0-80Z" fill="#c9a26b"/><path d="M300-80L380-170 60-170 0-80Z" fill="#c9a26b"/>
 <rect x="-300" y="-80" width="600" height="380" rx="6" fill="#d8b47c"/><rect x="-300" y="-80" width="600" height="380" rx="6" fill="none" stroke="#a8844f" stroke-width="3"/>
 <rect x="-300" y="-80" width="600" height="40" fill="#c9a26b"/><rect x="-60" y="-80" width="120" height="380" fill="#b98f55" opacity=".45"/>
 <use href="#soap" x="-250" y="-130" width="180" height="135" transform="rotate(-10 -160 -62)"/>
 <rect x="-210" y="120" width="420" height="110" rx="10" fill="#fff" opacity=".92"/>
 {T(0,165,24,'PERFECT SERIES',VIOLET,600,'Sans','middle',0.25)}{T(0,205,22,'Handle with love 💜',MAUVE,400,'Sans','middle',0.02)}
</g>
{T(540,1196,22,'SHOPS · MAIN · NCR · SOUTHERN LEYTE · HONG KONG',VIOLET,500,'Sans','middle',0.2)}'''
page('04-balikbayan-box.html', bb + FOOT(), CREAMBG + STARS(11, 10, .5, (0, 380, 1080, 760)))

# 05 · Salamat: big vector parol with tails
cx, cy, R, RR, TL = 540, 620, 240, 310, 250
pts = [(cx + math.cos(-math.pi/2 + i*math.pi/5) * (R if i % 2 == 0 else R*0.45), cy + math.sin(-math.pi/2 + i*math.pi/5) * (R if i % 2 == 0 else R*0.45)) for i in range(10)]
panels = ''.join(f'<path d="M{cx} {cy}L{pts[i][0]:.1f} {pts[i][1]:.1f}L{pts[(i+1)%10][0]:.1f} {pts[(i+1)%10][1]:.1f}Z" fill="{"#c9a9e6" if i%2 else "#efdcff"}" opacity=".9" stroke="{GOLDHI}" stroke-width="1.5" stroke-opacity=".6"/>' for i in range(10))
starpath = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'
tails = ''
for j, (x, y) in enumerate([pts[5], pts[7]]):
    d = 'M' + ' L'.join(f'{x + (1 if j else -1)*30*u + math.sin(u*5+j)*18*u:.1f} {y + u*TL:.1f}' for u in [k/30 for k in range(31)])
    tails += f'<path d="{d}" stroke="{GOLDHI}" stroke-width="3" fill="none"/>' + ''.join(f'<use href="#star4" x="{x + (1 if j else -1)*30*u + math.sin(u*5+j)*18*u - 14:.0f}" y="{y + u*TL - 14:.0f}" width="28" height="28"/>' for u in [0.25, 0.5, 0.75, 0.97])
sal = f'''<circle cx="{cx}" cy="{cy}" r="520" fill="#ffe2a0" opacity=".12"/><circle cx="{cx}" cy="{cy}" r="400" fill="#ffe2a0" opacity=".12"/>
{tails}{panels}<path d="{starpath}" fill="none" stroke="{GOLDHI}" stroke-width="6" stroke-linejoin="round"/><circle cx="{cx}" cy="{cy}" r="{RR}" fill="none" stroke="{GOLDHI}" stroke-width="6"/>
<circle cx="{cx}" cy="{cy}" r="60" fill="#fffaf0" opacity=".85"/><circle cx="{cx}" cy="{cy}" r="110" fill="#fff3d0" opacity=".25"/>
{EY(540,140,'MALIGAYANG PASKO', GOLDHI)}{T(540,1120,96,'Salamat, Kabogeras.',"url(#gold)")}{T(540,1182,26,'Thank you for a beautiful year with us. 💜',"#eadff2",400,'Sans','middle',0)}'''
page('05-salamat.html', sal + FOOT(), PLUMBG + STARS(21, 30, .35))

# 06 · New Year: typographic 2027 with firework rays + ritual icon row
def burst(x, y, r, n=18):
    return ''.join(f'<line x1="{x+math.cos(a)*r*0.45:.0f}" y1="{y+math.sin(a)*r*0.45:.0f}" x2="{x+math.cos(a)*r:.0f}" y2="{y+math.sin(a)*r:.0f}" stroke="{[GOLDHI,"#d8c3ee","#ffffff"][i%3]}" stroke-width="4" stroke-linecap="round"/><circle cx="{x+math.cos(a)*r:.0f}" cy="{y+math.sin(a)*r:.0f}" r="5" fill="{GOLDHI}"/>' for i, a in enumerate([k*2*math.pi/n for k in range(n)]))
icons = [('soap', 160, 120, 'Cleanse'), ('essence', 90, 200, 'Exfoliate'), ('serum', 80, 190, 'Treat'), ('tube', 70, 240, 'Protect'), ('jar', 170, 120, 'Renew')]
row = ''
for i, (s, w, h, lab) in enumerate(icons):
    x = 108 + i * 216; sc = min(150 / w, 170 / h)
    row += f'<circle cx="{x}" cy="1010" r="92" fill="#ffffff" opacity=".07" stroke="{GOLD}" stroke-opacity=".5" stroke-width="2"/><use href="#{s}" x="{x-w*sc/2:.0f}" y="{1010-h*sc/2:.0f}" width="{w*sc:.0f}" height="{h*sc:.0f}"/>'
    row += EY(x, 1148, f'0{i+1}', GOLD, 16) + T(x, 1186, 28, lab, "#f3e9ff", 600, 'Serif', 'middle', 0)
ny = burst(190, 250, 130) + burst(890, 210, 150) + burst(975, 820, 70, 14) + burst(105, 800, 64, 14) + f'''{EY(540,330,'HAPPY NEW YEAR', GOLDHI, 26)}{T(540,600,300,'2027',"url(#gold)",600,'Serif','middle',-0.03)}
{T(540,770,62,'Same ritual, new year.',"#fff3dc",500)}{row}'''
page('06-new-year.html', ny + FOOT(), PLUMBG + STARS(33, 24, .3))
print('ok')
