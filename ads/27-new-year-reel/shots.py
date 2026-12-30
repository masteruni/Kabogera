# New Year countdown reel, 3D shots (Blender Cycles).   python3 shots.py <shot> [--frames a b | --still t ...] [--res 720] [--spp 8]
import sys, os, math, time; HERE = os.path.dirname(os.path.abspath(__file__)); ARGV = sys.argv[1:]
os.environ['DIGITS'] = HERE+'/digits.ttf'; sys.path[:0] = [HERE+'/../26-new-year-premium', HERE+'/../22-christmas-3d']; sys.argv = ['x', '.', '100', '1']
import bpy, numpy as np; from mathutils import Vector; from klib import *; import sets; HERE = os.path.dirname(os.path.abspath(__file__)); from sets import P, cyc, box, fluted, soft
FPS = 24; DUR = dict(intro=2.0, n5=1.0, n4=1.0, n3=1.0, n2=1.0, n1=1.0, midnight=4.0, end=5.0)
def dig(t, h, m, x=0, y=0, z=0):   # gold numeral whose pivot is the middle of its foot
    c = bpy.data.curves.new('d'+t, 'FONT'); c.body = t; c.font = bpy.data.fonts.load(os.environ['DIGITS'], check_existing=True); c.extrude = .02; c.bevel_depth = .006; c.bevel_resolution = 4; c.resolution_u = 20; o = link(bpy.data.objects.new('d', c)); bpy.context.view_layer.update()
    b = [Vector(q) for q in o.bound_box]; x0, x1 = min(q.x for q in b), max(q.x for q in b); z0, z1 = min(q.y for q in b), max(q.y for q in b); s = h/(z1-z0); e = empty('dig'); o.parent = e; o.scale = (s, s, s); o.rotation_euler = (math.pi/2, 0, 0); o.location = (-(x0+x1)/2*s, 0, -z0*s); c.materials.append(m); e.location = (x, y, z); return e
def cam0(fov=18): c = camera(fov, 8); c.data.dof.use_dof = False; c.data.clip_end = 1000; return c
def aim(c, vh, cz, el=5, az=0, cx=0): d = vh/2/math.tan(c.data.angle/2); E, A = math.radians(el), math.radians(az); look(c, (cx+d*math.cos(E)*math.sin(A), -d*math.cos(E)*math.cos(A), cz+d*math.sin(E)), (cx, 0, cz))
champ = lambda: mat('champ', '#f2bd84', .17, metal=1)
def daygold(): return mat('daygold', '#ffc56e', .2, metal=1)
def card(z=14, e=5200, y=-46, x=0, col='#fff0d2'):   # warm reflector in front, lights the numeral face
    L = soft(x, y, z, (0, 6, 13), e, col, 34, 26); L.visible_diffuse = False; return L
def gloss(col='#200a33', r=.16): bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, .01)); bpy.context.object.data.materials.append(mat('gloss', col, r, coat=.6))
def night():
    world('#0a0312', '#1a0830', .35); cyc(mat('bg', '#3a1157', .7), 14, 3); gloss(); L = [soft(-20, -22, 26, (0, 0, 6), 9000, '#fff3e4', 12, 20), soft(24, -8, 16, (0, 0, 6), 5200, '#e6d0ff', 5, 22), soft(0, -34, 5, (0, 0, 6), 4200, '#fff0e0', 24, 6)]
    h = light('SPOT', (0, -16, 34), (0, 14, 12), 46000, '#c987ff'); h.data.spot_blend = 1; return L, h
settle = lambda t, d=.55: 1-outc(prog(t, 0, d))   # 1 -> 0
def intro():
    L, h = night(); g = champ(); D = [dig(c, 9.4, g, x) for c, x in zip('2026', (-7.6, -2.4, 2.6, 7.7))]; c = cam0()
    def pose(t):
        aim(c, lerp(43, 38.5, ios(t/2.0)), 7.6, 4, lerp(-9, 3, ios(t/2)))
        for i, o in enumerate(D): o.rotation_euler.z = settle(t-.06*i, .9)*-.9
        k = prog(t, 1.45, 2.0); D[3].rotation_euler.z += k*k*2.6; D[1].rotation_euler.z += k*k*2.6
    return pose
def hero(n, fn, setup_, s, gold=champ, dh=23, y=6, z=0, pz=0, py=-2, px=0, side=1, rz=0, vh=43, cz=13.6, el=5, spin=1.2):   # big gold number, product in front
    extra = setup_(); N = dig(n, dh, gold(), 0, y, z); p = P(fn, px, py, pz, s, rz); c = cam0()
    def pose(t):
        k = outc(prog(t, 0, .45)); N.rotation_euler.z = side*(1-k)*1.75; N.location.z = z-(1-k)*3; p.rotation_euler.z = rz+side*(1-outc(prog(t, .02, .62)))*-spin; p.location.z = pz+(1-outc(prog(t, .0, .36)))*5
        aim(c, vh+3.4*(1-k)-1.3*t, cz, el, side*(-5*(1-k)-2.4+3*t))
        if extra: extra(t)
    return pose
def s5():   # moonlit
    w = mat('plaster', '#5b4b86', .85, bump=.12, bscale=1.2); world('#3a2170', '#2c1658', .5); cyc(w, 12, .8); d = bpy.data.lights.new('s', 'SUN'); d.energy = 5; d.color = lin('#ece4ff')[:3]; d.angle = .012; o = link(bpy.data.objects.new('s', d)); Lv = Vector((13, -40, 15)); o.rotation_euler = (-Lv).to_track_quat('-Z', 'Y').to_euler(); n = Lv.normalized(); u = n.cross(Vector((0, 0, 1))).normalized(); v = u.cross(n); q = Vector((0, 12, 17))+n*62; N = 96
    mesh('moon', [tuple(q+(u*math.cos(k/N*TAU)+v*math.sin(k/N*TAU))*r) for r in (9.6, 46) for k in range(N)], [(k, (k+1) % N, N+(k+1) % N, N+k) for k in range(N)], mat('blk', '#000000', 1), None, False).visible_camera = False
    soft(12, -34, 16, (0, 0, 7), 9500, '#f0e6ff', 12); soft(-20, -16, 20, (0, 0, 12), 5000, '#ffdcb8', 6, 16)
def s4():   # sun behind frosted glass
    world('#cfd6f6', '#e9d6e6', .55); cyc(mat('bg', '#bcc4ee', .9), 26, 10); bpy.ops.mesh.primitive_cylinder_add(radius=9.4, depth=.3, vertices=160, location=(0, 14, 17), rotation=(math.pi/2, 0, 0)); S = bpy.context.object; S.data.materials.append(mat('sun', '#ffae3d', .5, emit=2.3))
    box(26, .5, 12.5, (0, 10.5, 6.25), mat('frost', '#f4f2ff', .32, trans=1, ior=1.18), .2); soft(-22, -26, 28, (0, 0, 8), 9500, '#fff7ec', 10); soft(26, -14, 14, (0, 0, 8), 3600, '#dfe4ff', 8, 20); card(16, 13000)
    def f(t): S.location.z = lerp(9, 18, outc(prog(t, 0, .7)))
    return f
def s3(): night()
def s2():   # lilac studio with fluted columns
    m = mat('stone', '#d9c6ee', .55, bump=.04, bscale=3); world('#d9c8f2', '#c0a6e2', .32); cyc(mat('bg', '#c9b1e6', .8), 18, 9); fluted(4, 3.4, m, (0, -2, 0)); fluted(2.6, 13, m, (-9, 5, 0)); fluted(2.6, 8, m, (9, 5, 0)); soft(-34, -20, 30, (0, 0, 9), 21000, '#fff0dc', 7); soft(20, -40, 18, (0, 0, 9), 3600, '#eadbff', 24); card(16, 13000)
def s1():   # moving water
    world('#e9d9f4', '#cfb4e4', .5); cyc(mat('bg', '#d9bfe8', .9), 40, 16); n = 420; g = np.linspace(-36, 36, n); X, Y = np.meshgrid(g, g); r = np.hypot(X, Y+2); v = np.stack([X, Y, X*0], -1).reshape(-1, 3); W = mesh('water', v.tolist(), [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(n-1) for j in range(n-1)], mat('milk2', '#c9a6e6', .06, coat=1))
    soft(-26, -16, 30, (0, 0, 8), 12500, '#fff4e6', 9); soft(24, 6, 18, (0, 0, 8), 6000, '#f1d9ff', 4, 22); soft(0, 34, 30, (0, 0, 0), 9000, '#ffffff', 40, 6); card(16, 13000)
    def f(t): v[:, 2] = (.45+.3*np.sin(r*1.7-t*9)*np.exp(-r/12)*np.clip((r-2.4)/2, 0, 1)*np.clip((8+t*38-r)/5, 0, 1)).ravel(); W.data.vertices.foreach_set('co', v.ravel().astype(np.float32)); W.data.update()
    return f
class Confetti:   # gold flecks thrown up at t0, then drifting down
    def __init__(s, n, t0, seed=1, spread=9, up=(17, 34), y=(-6, 7), z0=2, drift=False):
        R = np.random.default_rng(seed); s.t0, s.drift, s.o = t0, drift, []; ms = [champ(), mat('cl', '#c9a9ee', .25, metal=.6), mat('cw', '#fff4e6', .3), champ()]; me = {}
        for i in range(n):
            k = i % 4
            if k not in me: q = mesh('cf', [(-.5, 0, -.3), (.5, 0, -.3), (.5, .06, .3), (-.5, .06, .3)], [(0, 1, 2, 3)], ms[k], None, False); me[k] = q.data
            else: q = link(bpy.data.objects.new('cf', me[k]))
            q.scale = [R.uniform(.28, .62)]*3; s.o.append((q, R.uniform(-1, 1), R.uniform(*y), R.uniform(*up), R.uniform(0, 6, 3), R.uniform(-7, 7, 3), R.uniform(0, 1)))
        s.spread, s.z0 = spread, z0
    def pose(s, t):
        u = t-s.t0
        for q, x, y, v, a, w, k in s.o:
            q.hide_render = u <= 0
            if u <= 0: continue
            if s.drift: q.location = (x*12+.7*math.sin(u*1.6+k*9), y, 34-((k*36+u*(2.6+1.6*k)) % 36))
            else: d = (1-math.exp(-2.6*u))/2.6; q.location = (x*s.spread*(.35+1.5*d*1.9), y, max(.05, s.z0+v*d*1.55-2.9*max(0, u-.25)**1.25))
            q.rotation_euler = tuple(a+w*u*.55)
def midnight():
    L, h = night(); g = champ(); H = 9.4; A = dig('2', H, g, -7.6); B = dig('2', H, g, 2.6); S7 = dig('7', H, g, 7.7); p = P(serum, -2.5, -.2, 0, .905); C = Confetti(230, .02, 3); C2 = Confetti(60, .3, 8, drift=True, y=(-4, 9)); c = cam0(); e0 = [l.data.energy for l in L]; h0 = h.data.energy
    def pose(t):
        k = outc(prog(t, 0, .9)); p.rotation_euler.z = (1-k)*-6.0; S7.rotation_euler.z = (1-k)*4.4; p.location.z = .9*math.sin(math.pi*min(1, prog(t, 0, .55))); fl = 1+2.2*math.exp(-t*3.4)
        for l, e in zip(L, e0): l.data.energy = e*(.4+.6*fl)
        h.data.energy = h0*(1.2+1.5*math.exp(-t*2)); aim(c, lerp(33.5, 38.8, outc(prog(t, 0, 1.0)))-1.6*prog(t, 1, 4), lerp(6.2, 7.8, outc(prog(t, 0, 1))), 4, lerp(-6, 2.5, ios(t/4))); C.pose(t); C2.pose(t)
    return pose
def end():
    L, h = night(); g = champ(); bpy.ops.mesh.primitive_torus_add(major_radius=8.4, minor_radius=.17, major_segments=160, minor_segments=20, location=(0, 6.5, 9.6), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(g); bpy.context.object.data.polygons.foreach_set('use_smooth', [True]*len(bpy.context.object.data.polygons))
    pl = [(essence, -3.05, 1.6, .98, .06), (uvgel, 3.0, 1.6, .98, -.06), (serum, 0, -.6, 1.0, 0), (soap, -6.75, -2.6, .84, .14), (cream, 6.75, -2.6, .8, -.14)]; O = [(P(f, x, y, 0, s, r), x, y, r) for f, x, y, s, r in pl]; C = Confetti(70, -9, 12, drift=True, y=(-3, 9)); c = cam0()
    def pose(t):
        aim(c, lerp(43, 40, outc(prog(t, 0, 1.4)))-1.4*t/5, 9.0, 5, lerp(5, -2, ios(t/5))); C.pose(t)
        for i, (o, x, y, r) in enumerate(O): k = outc(prog(t, .05*i, .05*i+.9)); o.rotation_euler.z = r+(1-k)*(1.3 if i % 2 else -1.3); o.location.z = 0
    return pose
SHOTS = dict(intro=intro, n5=lambda: hero('5', cream, s5, 1.32, side=-1, spin=.9), n4=lambda: hero('4', uvgel, s4, 1.12, daygold, y=5), n3=lambda: hero('3', serum, s3, 1.24, side=-1, y=4), n2=lambda: hero('2', essence, s2, 1.04, daygold, pz=3.4, y=5), n1=lambda: hero('1', soap, s1, 1.42, daygold, side=-1, y=5, z=-.3, pz=-.05, rz=.16, el=11), midnight=midnight, end=end)
if __name__ == '__main__':
    A = ARGV; n = A[0]; g = lambda k, d: type(d)(A[A.index(k)+1]) if k in A else d; W = g('--res', 720); reset(); setup(W, W*16//9, g('--spp', 8)); s = bpy.context.scene; s.cycles.transmission_bounces = 4; s.cycles.max_bounces = 5; s.cycles.glossy_bounces = 3; s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; pose = SHOTS[n]()
    def go(t, fp, seed=0): pose(t); s.cycles.seed = seed; s.render.filepath = fp; q = time.time(); bpy.ops.render.render(write_still=True); print('F', n, round(t, 2), round(time.time()-q, 1), flush=True)
    if '--still' in A:
        for t in map(float, A[A.index('--still')+1:]): go(t, f'{g("--out", "/tmp/claude-0/s/480850764285/scratchpad/nyr")}/{n}-{t:.2f}.jpg')
    else:
        N = round(DUR[n]*FPS); a, b = (int(A[A.index('--frames')+1]), int(A[A.index('--frames')+2])) if '--frames' in A else (0, N); d = f'{HERE}/frames/{n}'; os.makedirs(d, exist_ok=True)
        for f in range(a, min(b, N)):
            fp = f'{d}/{f:04d}.jpg'
            if not os.path.exists(fp): go(f/FPS, fp[:-4]+'.part.jpg', f); os.rename(fp[:-4]+'.part.jpg', fp)
