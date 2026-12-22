# Kabogera Christmas 3D reel. python3 shots.py <shot> [--still t1 t2 ..] [--res W] [--spp N] [--frames a b]   -> frames/<shot>/NNNN.jpg
import sys, os, time; from klib import *
FPS = 24; DUR = dict(box=3.6, soap=1.75, essence=1.75, serum=1.75, uv=1.75, cream=1.75, final=6.6)
def keylights(k=1, warm='#fff0dd', rim='#a97bff'):
    light('AREA', (-10, -14, 15), (0, 0, 5), 5200*k, warm, 8, 11); light('AREA', (14, 5, 11), (0, 0, 5), 4200*k, rim, 6, 10); light('AREA', (-13, 9, 9), (0, 0, 5), 2600*k, '#ff9fcf', 5, 9)
def box():
    world('#0d0419', '#4a2380', .7); snow(90, .55, 3, flat=9); keylights(.95); m = mat('wrap', '#4c1d80', .3, coat=.7); rib = mat('rib', '#f0b95c', .22, metal=1)
    g, lid = giftbox(8, 6.6, m, rib); g.rotation_euler.z = .42; tree(19, 6.2, (-10, 17, 0), seed=1, lights=90, balls=22); tree(15, 5, (10.5, 14, 0), seed=2, lights=70, balls=18); tree(12, 4.2, (2.5, 24, 0), seed=3, lights=60, balls=12, star=False)
    bokeh(46, 34, (3, 26), (-18, 18), 2, .2); glow = light('POINT', (0, 0, 4.5), None, 0, '#ffc063', 1.6); ps = {n: f() for n, f in PRODUCTS.items()}
    bauble(1.2, (-6.6, -2.6, 1.15), mat('bG', '#f0b95c', .14, metal=1)); bauble(.95, (6.4, -1.4, .9), mat('bR', '#a3122f', .14, metal=.5, coat=1)); bauble(.75, (5.0, -3.6, .7), mat('bL', '#c9a9ee', .15, metal=.5, coat=1))
    tgt = dict(essence=(-2.7, 0, 11.4, -.14), uv=(3.0, .4, 10.8, .17), serum=(.1, -1.3, 9.6, 0), soap=(-4.0, -1.6, 6.9, -.18), cream=(3.9, -1.7, 7.1, .13)); order = ['uv', 'essence', 'cream', 'soap', 'serum']
    rng = np.random.default_rng(5); st = [star3d(rng.uniform(.12, .34), (0, 0, 0), mat('conf', '#ffc968', .2, metal=1, emit=.5), None, 4, .3) for _ in range(70)]; sv = [(rng.uniform(0, TAU), rng.uniform(1.5, 7.5), rng.uniform(10, 21), rng.uniform(-6, 6)) for _ in st]
    fl = Flakes(170, ((-13, 13), (-14, 14), (-1, 24)), .07, 1, 2.6); cam = camera(34, 1.6); T0 = 1.35
    def pose(t):
        fl.pose(t); w = prog(t, .7, 1.3); g.rotation_euler.z = .42+.05*math.sin(w*26)*w*(t < T0); g.scale = (1, 1, 1-.05*w*(t < T0)+.04*math.sin(prog(t, T0, T0+.4)*math.pi)); k = prog(t, T0, T0+1.5)
        lid.location = (6.5*k*k, 5*k, 6.6+27*outc(k)); lid.rotation_euler = (k*2.4, k*1.6, k*2); glow.data.energy = 5200*outc(prog(t, T0-.35, T0+.25))*(1-.45*prog(t, 2.2, 3.4))
        for i, n in enumerate(order):
            x, y, z, r = tgt[n]; a = T0+.1+i*.1; q = outback(prog(t, a, a+.95), 1.1); s = .74*lerp(.35, 1, outc(prog(t, a-.05, a+.6))); o = ps[n]; o.hide_render = t < a-.05; o.scale = [s*(.74 if n == 'cream' else .95 if n != 'uv' else .82)]*3
            o.location = (x*q, y*q, lerp(1.2, z, q)+.14*math.sin(t*2.4+i*1.7)); o.rotation_euler = (0, r*q, (1-outc(prog(t, a, a+1.2)))*(3.6 if i % 2 else -3.6))
        for o, (a, vr, vz, sp) in zip(st, sv): u = max(0, t-T0-.02); o.hide_render = u <= 0; o.location = (math.cos(a)*vr*u, math.sin(a)*vr*u, 6+vz*u-8*u*u); o.rotation_euler = (sp*u, sp*.7*u, a)
        c = ios(prog(t, 0, 1.4)); d = ios(prog(t, 1.35, 2.7)); look(cam, (lerp(-5, 0, c), lerp(-46, -37, c)-5*d, lerp(6.5, 7.5, c)+3*d), (0, 0, lerp(7.2, 7.0, c)+4.0*d), (0, -3, 6))
    return pose
def soapshot():
    world('#1a0a2e', '#7a4bb8', .8); keylights(1.15); snow(70, .5, 5, flat=7, fn=lambda X, Y, Z: Z+.75*np.exp(-((np.hypot(X/1.25, Y+.2)-3.6)/1.5)**2)+rng_n(X, Y)); p = soap()
    for x, y, h, r in [(-5.3, 4.5, 9.2, .16), (6.3, 5.5, 7.6, -.3)]: c = cane(h); c.location = (x, y, -.4); c.rotation_euler = (0, r, .3 if x < 0 else 2.7)
    for i, (x, y, z, r) in enumerate([(-6.6, 1.6, .5, 2.6), (7.0, 1.0, .5, .4), (-7.6, 3.4, 1.4, 2.2), (7.8, 3.2, 1.3, 1.0)]): o = link(bpy.data.objects.new('b', fir_branch(1., i))); o.location = (x, y, z); o.scale = [6.2]*3; o.rotation_euler = (.4, -.12, r)
    bauble(1.35, (-4.9, -1.0, 1.15), mat('bG', '#f0b95c', .14, metal=1)); bauble(1.0, (4.9, -1.5, .85), mat('bP', '#5a2391', .12, metal=.6, coat=1)); bokeh(34, 26, (2, 26), (-14, 14), 4, .22)
    rng = np.random.default_rng(2); fk = [sphere(rng.uniform(.018, .075), (0, 0, 0), mat('snowb', '#ffffff', .8), None, 8) for _ in range(260)]; vv = [(rng.uniform(0, TAU), rng.uniform(1.5, 10), rng.uniform(2, 12)) for _ in fk]; fl = Flakes(130, ((-10, 10), (-12, 10), (-1, 18)), .06, 2, 2.4); cam = camera(30, 1.8)
    def pose(t):
        fl.pose(t); T = .34; z = 9*(1-prog(t, 0, T)**2) if t < T else .34*math.sin(prog(t, T, T+.3)*math.pi); k = outc(prog(t, T, T+.5)); p.location = (0, 0, z-.3); p.rotation_euler = (-.05*k, lerp(.3, .07, prog(t, 0, T+.2)), lerp(-.9, -.24, outc(prog(t, 0, 1.1)))+.1*prog(t, 0, 1.75))
        for o, (a, vr, vz) in zip(fk, vv): u = t-T; o.hide_render = u <= 0; o.location = (math.cos(a)*(2.6+vr*u), math.sin(a)*(1.5+vr*u*.8), .1+vz*u-13*u*u)
        look(cam, (lerp(-3, 1.2, ios(t/1.75)), -30+2*t/1.75, 6.8), (0, 0, 5.7), (0, -1.4, 4))
    return pose
def rng_n(X, Y): return np.random.default_rng(9).normal(0, .015, X.shape)
def essenceshot():
    world('#150726', '#56298c', .8); keylights(1.05); fl = mat('floor', '#3a1566', .12, coat=1); bpy.ops.mesh.primitive_plane_add(size=120); bpy.context.object.data.materials.append(fl); p = essence()
    ms = [mat('bG', '#f0b95c', .14, metal=1), mat('bP', '#5a2391', .12, metal=.6, coat=1), mat('bL', '#c9a9ee', .15, metal=.5, coat=1), mat('bR', '#a3122f', .14, metal=.5, coat=1), mat('bGm', '#f0b95c', .42, metal=1)]
    for x, y, r, m in [(-4.3, -.6, 1.7, 0), (4.4, .4, 2.1, 1), (-5.6, 4.5, 2.7, 3), (3.1, -2.8, .95, 2), (6.2, 5.5, 2.6, 4), (-2.7, -3.0, .75, 1)]: b = bauble(r, (x, y, r), ms[m]); b.rotation_euler = (.5, .6*(-1 if x > 0 else 1), x)
    hang = []
    for i, (x, y, z, r, m) in enumerate([(-5.4, 2.2, 10.6, 1.25, 2), (5.3, 1.2, 11.4, 1.35, 0), (-2.9, 5.5, 14.3, 1.0, 4), (6.1, 5, 9.4, 1.1, 3), (-7, 5.5, 8.6, 1.2, 1)]):
        e = empty('h'); e.location = (x, y, 24); bauble(r, (0, 0, z-24), ms[m], e); sweep([(0, 0, 0), (0, 0, z-24+r*1.3)], .02, gold(), e, 6); hang.append((e, i))
    bokeh(50, 26, (1, 28), (-15, 15), 6, .24); f = Flakes(70, ((-9, 9), (-10, 10), (0, 19)), .045, 3, 1.6); cam = camera(32, 1.8)
    def pose(t):
        f.pose(t); p.location.z = 0; p.rotation_euler.z = lerp(-1.5, .12, outc(prog(t, 0, 1.15)))-.1*prog(t, .6, 1.75)
        for e, i in hang: e.rotation_euler = (.04*math.sin(t*2+i), .07*math.sin(t*2.6+i*1.3), 0)
        look(cam, (lerp(3.5, -.6, ios(t/1.75)), lerp(-30.5, -29, t/1.75), lerp(5.6, 7, t/1.75)), (0, 0, 7.1), (0, -1.5, 5))
    return pose
def serumshot():
    world('#14062a', '#5b2f97', .8); keylights(1.0); fl = mat('floor', '#4b2480', .16, coat=1); bpy.ops.mesh.primitive_plane_add(size=120); bpy.context.object.data.materials.append(fl)
    G = empty('globe'); lathe('gb', [(0, 0), (6.4, 0, .15), (6.4, .55, .15), (5.7, .8, .1), (5.3, 2.2, .4), (5.5, 2.7, .1), (0, 2.7)], mat('base', '#46187a', .2, coat=1), G); lathe('gr', [(5.35, 2.35), (5.75, 2.4, .1), (5.75, 2.85, .1), (5.2, 2.9)], gold(), G); lathe('gr2', [(6.0, .66), (6.5, .5, .08), (6.5, .2, .08), (6.0, .1)], gold(), G)
    C = 8.7; sphere(7.6, (0, 0, C), thin_glass(), G, 96, 'glass').visible_shadow = False; s = lathe('sn', [(5.1, 2.5), (5.0, 3.2, .8), (3.2, 3.75, 1), (0, 3.9)], mat('snow', '#f3eefb', .75, bump=.5, bscale=6), G)
    p = serum(G); p.location = (0, -.3, 3.55); p.scale = [.92]*3
    for x, y, h, sd in [(-3.7, 1.4, 5.4, 1), (3.8, 1.0, 4.6, 2), (2.2, 3.2, 6.6, 3), (-1.9, 3.6, 7.2, 4)]: tree(h, h*.33, (x, y, 3.0), G, sd, 26, 6, False, 14)
    rng = np.random.default_rng(3); fk = [sphere(rng.uniform(.045, .1), (0, 0, 0), mat('flk', '#ffffff', .5, emit=.6), G, 8) for _ in range(150)]; q = rng.uniform(0, 1, (150, 4)); bokeh(44, 26, (2, 26), (-14, 14), 8, .24); f = Flakes(60, ((-9, 9), (-12, -8.5), (0, 19)), .035, 3, 1.6); cam = camera(32, 2.2)
    def pose(t):
        f.pose(t); G.rotation_euler.z = lerp(-.55, .05, outc(prog(t, 0, 1.5)))
        for o, (a, b, c, d) in zip(fk, q): R = 7.0*b**.4; th = a*TAU+t*(1.6+c)*(1-.3*t/1.75); ph = math.acos(clamp(1-2*((c+t*(.10+.10*d)) % 1), -1, 1)); o.location = (R*math.sin(ph)*math.cos(th), R*math.sin(ph)*math.sin(th), C+R*math.cos(ph)); o.hide_render = o.location.z < 3.9 or (abs(o.location.x) < 2.6 and o.location.y < .3 and o.location.z < 14.5)
        look(cam, (lerp(-2.2, .6, ios(t/1.75)), lerp(-34, -30.5, ios(t/1.75)), 9.8), (0, 0, 9.4), (0, -1.9, 7))
    return pose
def uvshot():
    world('#1b0a2c', '#7d3f8f', .8); keylights(.9, '#fff2e0', '#ffb06b'); P = parol(6.6); P.location = (0, 6, 7.6); p = uvgel(); snow(70, .5, 8, flat=8); light('POINT', (0, 3.2, 7.6), None, 900, '#ffc873', 1.5)
    ms = [mat('st', '#ffc968', .2, metal=1, emit=.6)]; rng = np.random.default_rng(8); S = [(star3d(rng.uniform(.14, .32), (0, 0, 0), ms[0], None, 4, .28), rng.uniform(0, TAU), rng.uniform(4.2, 8.5), rng.uniform(-3, 1), rng.uniform(-3, 3)) for _ in range(26)]
    for i, (x, y, r) in enumerate([(-7.5, 3, -.35), (7.5, 3, 3.5), (-8, 5.5, .2), (8, 5.5, 2.9)]): o = link(bpy.data.objects.new('b', fir_branch(1., i))); o.location = (x*1.05, y, 15.4+.4*i); o.scale = [6.5]*3; o.rotation_euler = (.3, .35, r)
    bokeh(40, 27, (1, 26), (-15, 15), 9, .22); f = Flakes(120, ((-10, 10), (-12, 9), (-1, 19)), .05, 4, 2); cam = camera(32, 2.0)
    def pose(t):
        f.pose(t); k = outback(prog(t, 0, .8), 1.2); p.location = (0, -1.2, lerp(-9, 1.5, k)+.12*math.sin(t*3)); p.rotation_euler = (0, .06*math.sin(t*2), lerp(2.6, -.12, outc(prog(t, 0, 1.05)))+.14*prog(t, .7, 1.75)); P.rotation_euler.y = .16*(t-.8)
        for o, a, r, y, sp in S: th = a+t*.7; q = r*lerp(.4, 1, outc(prog(t, .1, .9))); o.location = (q*math.cos(th), y, 7.6+q*math.sin(th)); o.rotation_euler = (0, sp*t, 0)
        look(cam, (lerp(2.4, -.8, ios(t/1.75)), -37+1.5*t/1.75, 8), (0, 0, 8.7), (0, -2, 8))
    return pose
def creamshot():
    world('#0c0520', '#3d2380', .75); keylights(.95, '#f3e6ff', '#8f7bff'); snow(80, .6, 11, flat=9, fn=lambda X, Y, Z: Z+.5*np.exp(-((np.hypot(X, Y)-5)/1.6)**2)); p = cream(); h = santahat(2.75); moon = sphere(6.2, (3.6, 46, 12.6), mat('moon', '#ffd690', emit=.95), None, 48)
    tree(15, 4.8, (-9.5, 17, -.3), seed=5, lights=70, balls=12); tree(11, 3.8, (9.8, 14, -.3), seed=6, lights=50, balls=10); bokeh(26, 30, (2, 12), (-16, 16), 12, .2); bauble(1.1, (-5.6, -1.6, 1.0), mat('bG', '#f0b95c', .14, metal=1)); bauble(.85, (5.4, -2.2, .75), mat('bR', '#a3122f', .14, metal=.5, coat=1))
    f = Flakes(190, ((-11, 11), (-13, 14), (-1, 21)), .06, 6, 2.0); cam = camera(32, 1.8)
    def pose(t):
        f.pose(t); T = .5; u = prog(t, .05, T); q = math.sin(prog(t, T, T+.35)*math.pi); sq = 1-.10*q; p.scale = (1+.04*q, 1+.04*q, sq); p.location.z = -.2; p.rotation_euler.z = lerp(-.45, .05, outc(prog(t, 0, 1.3))); h.location = (.25, 0, lerp(17, 5.9*sq-.1, u*u)); h.scale = (1+.09*q, 1+.09*q, 1-.2*q+.06*math.sin(prog(t, T+.35, T+.7)*math.pi)); h.rotation_euler = (0, lerp(-.5, .07, u), lerp(-1, -.25, outc(prog(t, 0, 1.2))))
        look(cam, (lerp(2.6, -.6, ios(t/1.75)), lerp(-30.5, -28.5, t/1.75), 7.2), (0, 0, 7.2), (0, -3.6, 3))
    return pose
def final():
    world('#0c0419', '#4d2585', .75); keylights(1.25); snow(110, .55, 21, flat=15); T = tree(16.5, 5.6, (0, 12, -.2), seed=9, lights=170, balls=44, ls=26)
    tree(17, 5.4, (-12.5, 22, 0), seed=1, lights=60, balls=0, star=False); tree(15, 5, (13, 21, 0), seed=2, lights=60, balls=0, star=False); bokeh(40, 42, (2, 30), (-24, 24), 14, .22)
    pl = dict(essence=(-3.3, 2.4, .95, .08), uv=(3.3, 2.4, .9, -.08), serum=(0, -1.3, 1, 0), soap=(-5.0, -2.6, .8, .2), cream=(5.0, -2.9, .76, -.12)); ps = {}
    for n, (x, y, s, r) in pl.items(): o = PRODUCTS[n](); o.location = (x, y, 3.42 if n in ('essence', 'uv') else -.1); o.scale = [s]*3; o.rotation_euler.z = r; ps[n] = o
    rib = mat('rib', '#f0b95c', .22, metal=1); wr = [mat('wrap', '#4c1d80', .3, coat=.7), mat('wrapR', '#96142f', .3, coat=.6), mat('wrapL', '#cbb3e8', .35, coat=.5)]
    for x, y, w, h, r, m in [(-8.4, 5.4, 4.6, 4.4, .3, 1), (8.4, 5.2, 4.8, 4.8, -.35, 2)]: g, _ = giftbox(w, h, wr[m], rib); g.location = (x, y, -.3); g.rotation_euler.z = r
    for x, r, m in [(-3.5, .12, 0), (3.5, -.1, 1)]: g, _ = giftbox(5.2, 3.0, wr[m], rib, None, False); g.location = (x, 2.6, -.2); g.rotation_euler.z = r
    for x, y, r, m in [(-8.6, -1.9, 1.05, 'bG'), (9.0, -1.0, 1.15, 'bP'), (-1.9, -4.5, .6, 'bR'), (1.75, -4.7, .5, 'bG'), (6.9, -4.6, .55, 'bL'), (-7.3, -4.9, .5, 'bP')]: bauble(r, (x, y, r-.12), MATS[m]).rotation_euler = (.6, .4, x)
    light('POINT', (0, 5, 9), None, 2200, '#ffc46b', 2); f = Flakes(260, ((-15, 15), (-17, 20), (-1, 31)), .075, 7, 2.4, 7.6); cam = camera(36, 3.2)
    def pose(t):
        f.pose(t); k = ios(prog(t, 0, 2.7)); d = t/5.65; look(cam, (lerp(-5.5, 0, k), lerp(-22, -54, k)-1.5*d, lerp(4.6, 10, k)), (0, lerp(-1, 0, k), lerp(6, 7.2, k)), (0, -2.6, 5))
        for i, (n, o) in enumerate(ps.items()): j = outc(prog(t, .1+i*.08, 1.5+i*.08)); o.rotation_euler.z = pl[n][3]+(1-j)*(.9 if i % 2 else -.9)
    return pose
SHOTS = dict(box=box, soap=soapshot, essence=essenceshot, serum=serumshot, uv=uvshot, cream=creamshot, final=final)
if __name__ == '__main__':
    A = sys.argv[1:]; n = A[0]; g = lambda k, d: type(d)(A[A.index(k)+1]) if k in A else d; W = g('--res', 720); reset(); setup(W, W*16//9, g('--spp', 8)); pose = SHOTS[n](); s = bpy.context.scene
    for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'   # hundreds of fairy lights: visible glow only, no light sampling (2x faster)
    if '--still' in A:
        for t in [float(x) for x in A[A.index('--still')+1:]]: pose(t); s.render.filepath = f'{g("--out", "/tmp/claude-0/s/480850764285/scratchpad/stills")}/{n}-{t:.2f}.jpg'; q = time.time(); bpy.ops.render.render(write_still=True); print('STILL', n, t, round(time.time()-q, 1), 's', flush=True)
    else:
        N = round(DUR[n]*FPS); a, b = (int(A[A.index('--frames')+1]), int(A[A.index('--frames')+2])) if '--frames' in A else (0, N); d = g('--out', HERE+'/frames')+'/'+n; os.makedirs(d, exist_ok=True)
        for f in range(a, min(b, N)):
            fp = f'{d}/{f:04d}.jpg'
            if os.path.exists(fp): continue
            pose(f/FPS); s.cycles.seed = f; s.render.filepath = fp; q = time.time(); bpy.ops.render.render(write_still=True); print('F', n, f, round(time.time()-q, 1), flush=True)
