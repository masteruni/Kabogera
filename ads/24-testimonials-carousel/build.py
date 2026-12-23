# Kabogera testimonials carousel, 1080x1350.   python3 build.py && node render.cjs
# A customer slide is a DRAFT until customers.json has weeks, quote and consent (date of the written OK) and both photos exist:
#   photos/<id>-before.jpg  photos/<id>-after.jpg      Photos are only cropped, never retouched or recoloured.
import re, json, os, glob, html
from PIL import Image, ImageStat, ImageOps
F, A, C = '../../brand/fonts/', '../../brand/assets/', '../09-holiday-concepts/cutouts/'
CSS = f'''@font-face{{font-family:Anton;src:url("{F}Anton-normal-400.woff2")}}@font-face{{font-family:Inst;font-style:italic;src:url("{F}InstrumentSerif-italic-400.woff2")}}
@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-600.woff2");font-weight:600}}@font-face{{font-family:Mont;src:url("{F}Montserrat-normal-800.woff2");font-weight:800}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{background:#111}}.post{{position:relative;width:1080px;height:1350px;overflow:hidden;--ink:#3f1a68;--bg:#cdb2f0}}.post.d{{--ink:#fff;--bg:#43196f}}.post{{background:var(--bg);color:var(--ink)}}
.ab{{position:absolute}}.h{{font:400 200px/.94 Anton;text-transform:uppercase}}.h i,.i{{font-family:Inst;font-style:italic;font-weight:400;text-transform:none}}.m{{font:600 27px/1.45 Mont;letter-spacing:.02em}}.b{{font-weight:800}}
.foot{{position:absolute;left:60px;right:60px;bottom:46px;display:flex;align-items:center;justify-content:space-between;font:600 21px Mont;letter-spacing:.04em}}.logo{{display:flex;align-items:center;gap:13px;font-weight:800;letter-spacing:.13em}}.logo img{{width:56px;height:56px;border-radius:50%;background:#fff;padding:3px}}
.ph{{position:absolute;top:0;height:760px;overflow:hidden}}.ph img.p{{width:100%;height:100%;object-fit:cover}}.tag{{position:absolute;left:28px;top:var(--tt,28px);font:800 25px Mont;letter-spacing:.08em;background:#fff;color:#3f1a68;padding:13px 21px;border-radius:40px}}.tag.g{{background:#f6d487}}
.bub{{position:absolute;left:60px;right:60px;top:690px;background:#fff;color:#3f1a68;border-radius:52px;padding:46px 56px 50px;min-height:270px;display:flex;align-items:center;box-shadow:0 18px 50px rgba(40,10,80,.28)}}.bub:before{{content:"";position:absolute;right:190px;top:-46px;border:solid transparent;border-width:0 0 48px 64px;border-bottom-color:#fff}}
.dr{{position:absolute;z-index:9;white-space:nowrap;left:0;right:0;top:0;background:#c3123a;color:#fff;font:800 20px Mont;letter-spacing:.02em;padding:14px 20px;text-align:center}}'''
esc = html.escape
emo = lambda s: re.sub(r'([\U0001F300-\U0001FAFF]+)', r'<span style="font-size:.72em;font-style:normal">\1</span>', s)
foot = lambda r: f'<div class="foot"><span class="logo"><img src="{A}kabogera-logo-cutout-512.png">KABOGERA BEAUTY 美</span><span>{r}</span></div>'
def page(n, body, cls='', bg=''): open(n+'.html', 'w').write(f'<!doctype html><html lang="tl"><meta charset="utf-8"><title>{n}</title><style>{CSS}</style><body><div class="post {cls}" id="post" style="{bg}">{body}</div></body></html>')
for f in glob.glob('0*.html')+glob.glob('drafts/*.png')+glob.glob('final/*.png'): os.remove(f)
# 1 cover: the headline changes colour where it crosses the before/after line
head = '<div class="ab h" style="left:60px;top:84px;white-space:nowrap;font-size:206px">Sila na ang<br><i style="font-size:1.12em;line-height:.86;letter-spacing:-.02em">magsasalita</i></div>'
page('01-cover', f'''<div class="ab" style="inset:0;color:#3f1a68">{head}</div><div class="ab" style="inset:0;background:#43196f;color:#fff;clip-path:inset(0 0 0 540px)">{head.replace('<i style="','<i style="color:#f6d487;')}</div>
<div class="ab" style="right:58px;top:478px;font-size:84px">✨</div><img class="ab" src="art/bubble-dots.png" style="left:52px;top:470px;width:976px;filter:drop-shadow(0 34px 40px rgba(30,5,60,.38))"><div class="ab" style="inset:0;color:#3f1a68;clip-path:inset(0 540px 0 0)">{foot('')}</div>
<div class="ab m b" style="right:60px;bottom:58px;color:#fff;font-size:25px">Real customers. Swipe →</div>''', 'c')
def slot(cid, k, label, n):
    p = next((x for e in ('jpg', 'jpeg', 'png', 'webp') if os.path.exists(x := f'photos/{cid}-{k}.{e}')), None); L = 'left:0;width:538px' if k == 'before' else 'left:542px;width:538px'
    inner = f'<img class="p" src="{p}">' if p else f'''<svg width="538" height="760" viewBox="0 0 538 760" style="background:{'#e7daf8' if k=='before' else '#f3ebfd'}"><g fill="none" stroke="#8a63bd" stroke-width="3" stroke-dasharray="11 10"><ellipse cx="269" cy="352" rx="140" ry="186"/><path d="M50 760c18-140 130-176 219-176s201 36 219 176"/><path d="M70 300h398" stroke-width="2" opacity=".55"/></g><text x="269" y="372" text-anchor="middle" font-family="Mont" font-weight="800" font-size="27" fill="#5b2f92">{'BEFORE' if k=='before' else 'AFTER'} PHOTO</text></svg>'''
    return p, f'<div class="ph" style="{L}">{inner}<span class="tag {"g" if k=="after" else ""}">{label}</span></div>'
SET = [('essence', 206, 212, 0), ('uv', 214, 24, 0), ('serum', 178, 118, 0), ('soap', 118, 168, 1), ('cream', 88, 58, 1)]   # name, height, distance from the right, front row
def pic(k):
    sh = 'filter:drop-shadow(0 10px 14px rgba(40,10,80,.38))'
    return ''.join(f'<img class="ab" src="{C}{n}.png" style="right:{x+36}px;bottom:{128-10*fr}px;height:{h}px;{sh}">' for n, h, x, fr in SET) if k == 'set' else f'<img class="ab" src="{C}{k}.png" style="right:80px;bottom:126px;height:220px;{sh}">'
rows = json.load(open('customers.json'))
for i, c in enumerate(rows):
    w = c['weeks']; wt = f'{w} WEEK'+('S' if w != 1 else '') if w else '__ WEEKS'; b, B = slot(c['id'], 'before', 'BEFORE', i); a, Z = slot(c['id'], 'after', f'AFTER {wt}', i)
    miss = [x for x, ok in (('before photo', b), ('after photo', a), ('number of weeks', w), ('quote', c['quote']), ('written OK', c['consent'])) if not ok]; n = f"0{i+2}-{c['id']}"
    if a and b:   # same lighting? compare average brightness of the two photos
        la, lb = [ImageStat.Stat(ImageOps.exif_transpose(Image.open(x)).convert('L')).mean[0] for x in (a, b)]
        if abs(la-lb)/max(la, lb) > .12: print(f'! {n}: the two photos differ in brightness by {abs(la-lb)/max(la, lb):.0%}. Check that the lighting matches.')
    q = c['quote'] or 'Her own words go here'; fs = 84 if len(q) < 34 else 74 if len(q) < 46 else 66
    page(n, f'''{B}{Z}{'<style>.post{--tt:78px}</style><div class="dr">DRAFT, DO NOT POST. Missing: '+', '.join(miss)+'</div>' if miss else ''}<div class="bub"><div class="i" style="font-size:{fs}px;line-height:1.04">“{emo(esc(q))}”</div></div>
<div class="ab" style="left:60px;top:1008px;width:640px"><div class="h" style="font-size:92px;line-height:1.05">{esc(c['name'])}</div><div class="m" style="margin-top:4px;opacity:.85">{esc(c['role'])}</div><div class="m b" style="margin-top:12px;font-size:29px">{esc(c['product'])} · {wt.lower()}</div></div>
{pic(c['cutout'])}{foot('Results may vary.').replace('bottom:46px','')}''', 'd' if i % 2 else '')
    if miss: print(f'{n}: draft, missing '+', '.join(miss))
n = len(rows)+2
page(f'0{n}-your-turn', f'''<div class="ab h" style="left:60px;top:84px;font-size:168px;line-height:1.06;color:#fff">Ikaw,<br>ano’ng <i style="color:#f6d487">glow<br>story</i> mo?</div><img class="ab" src="art/bubble-heart.png" style="left:262px;top:536px;width:800px;filter:drop-shadow(0 34px 40px rgba(20,0,45,.45))">
<div class="ab m" style="left:60px;top:1130px;width:560px;color:#fff;font-size:29px">I-message kami. Tutulungan ka naming pumili sa Perfect Series.</div><div class="ab m b" style="right:60px;top:1136px;background:#f6d487;color:#3f1a68;padding:22px 34px;border-radius:50px;font-size:26px;letter-spacing:.06em">MESSAGE US →</div>{foot('Individual results may vary.')}''', 'd')
