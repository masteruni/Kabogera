# Studio sets for the premium New Year statics (Blender Cycles).   python3 sets.py <out dir> <scale %> <samples> <set ...>
import sys, os, math, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../22-christmas-3d'))
import bpy, numpy as np; from mathutils import Vector; import klib as K; from klib import *
out, pct, spp, todo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
FONT = os.environ.get('DIGITS', '')   # Instrument Serif as .ttf (converted from brand/fonts)
def P(fn, x=0, y=0, z=0, s=1, rz=0, ry=0, rx=0): e = fn(); e.location = (x, y, z); e.scale = (s, s, s); e.rotation_euler = (rx, ry, rz); return e
def cam(vh, cz, el=5, az=0, fov=18):
    c = camera(fov, 8); c.data.dof.use_dof = False; d = vh/2/math.tan(math.radians(fov/2)); E, A = math.radians(el), math.radians(az); look(c, (d*math.cos(E)*math.sin(A), -d*math.cos(E)*math.cos(A), cz+d*math.sin(E)), (0, 0, cz)); c.data.clip_end = 1000; return c
def cyc(m, y=16, r=12, w=160, h=90):   # seamless backdrop
    p = [(-140, 0)]+[(y-r+r*math.sin(a), r-r*math.cos(a)) for a in np.linspace(0, math.pi/2, 24)]+[(y, h)]; v = []; f = []
    for a, z in p: v += [(-w, a, z), (w, a, z)]
    for i in range(len(p)-1): f.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    return mesh('cyc', v, f, m)
def box(sx, sy, sz, loc, m, bev=.08):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4; return o
def fluted(R, h, m, loc, n=28, dep=.055):   # column with soft vertical flutes and a plain rim
    seg = n*12; prof = [(0, 0, 0), (R, 0, 0), (R, .32, 0), (R, .5, 1), (R, h-.5, 1), (R, h-.32, 0), (R, h-.05, 0), (R-.05, h, 0), (0, h, 0)]; v = []; f = []
    for r, z, k in prof:
        for i in range(seg): a = i/seg*TAU; q = r*(1-(k*dep+.012*k)*(.5-.5*math.cos(a*n))**.7) if r else 0; v.append((q*math.cos(a), q*math.sin(a), z))
    for i in range(len(prof)-1):
        for j in range(seg): q = (j+1) % seg; f.append((i*seg+j, i*seg+q, (i+1)*seg+q, (i+1)*seg+j))
    o = mesh('col', v, f, m); o.location = loc; o.data.polygons.foreach_set('use_smooth', [True]*len(f)); s = o.modifiers.new('e', 'EDGE_SPLIT'); s.split_angle = math.radians(50); return o
def panel(holes, w, z0, z1, m, y=0, depth=2.5):   # wall with arched openings, holes = (x, z, width, height)
    c = bpy.data.curves.new('panel', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = depth/2; c.bevel_depth = .07; c.bevel_resolution = 4
    def sp(pts): s = c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u = True; [setattr(s.points[i], 'co', (x, z, 0, 1)) for i, (x, z) in enumerate(pts)]
    sp([(-w, z0), (w, z0), (w, z1), (-w, z1)])
    for x, z, a, h in holes: r = a/2; sp([(x-r, z), (x+r, z)]+[(x+r*math.cos(t), z+h-r+r*math.sin(t)) for t in np.linspace(0, math.pi, 64)])
    o = link(bpy.data.objects.new('panel', c)); o.rotation_euler = (math.pi/2, 0, 0); o.location = (0, y, 0); c.materials.append(m); return o
def digit(t, x, h, m):
    c = bpy.data.curves.new('d'+t, 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.extrude = .02; c.bevel_depth = .006; c.bevel_resolution = 5; c.resolution_u = 24; o = link(bpy.data.objects.new('d', c)); bpy.context.view_layer.update()
    b = [Vector(q) for q in o.bound_box]; x0, x1 = min(q.x for q in b), max(q.x for q in b); z0, z1 = min(q.y for q in b), max(q.y for q in b); s = h/(z1-z0); o.scale = (s, s, s); o.rotation_euler = (math.pi/2, 0, 0); o.location = (x-(x0+x1)/2*s, 0, -z0*s); c.materials.append(m); return (x1-x0)*s
def soft(x, y, z, t, p, col='#ffffff', a=14, b=None): return light('AREA', (x, y, z), t, p, col, a, b)
def year():
    world('#0a0312', '#1a0830', .35); cyc(mat('bg', '#3a1157', .7), 14, 3); f = mat('gloss', '#200a33', .16, coat=.6); bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, .01)); bpy.context.object.data.materials.append(f)
    g = mat('champ', '#f2bd84', .17, metal=1); h = 13.4; [digit(t, x, h, g) for t, x in (('2', -9.5), ('2', 3.1), ('7', 9.7))]; P(serum, -3.2, -.2, 0, 1.29)
    soft(-20, -22, 26, (0, 0, 6), 9000, '#fff3e4', 12, 20); soft(24, -8, 16, (0, 0, 6), 5200, '#e6d0ff', 5, 22); soft(0, -34, 5, (0, 0, 6), 4200, '#fff0e0', 24, 6); light('SPOT', (0, -16, 34), (0, 14, 10), 42000, '#c987ff').data.spot_blend = 1; cam(36, 10.6, 4)
def steps():
    m = mat('stone', '#d9c6ee', .55, bump=.04, bscale=3); world('#d9c8f2', '#c0a6e2', .32); cyc(mat('bg', '#c9b1e6', .8), 13, 9)
    X = [-10.8, -5.4, 0, 5.4, 10.9]; H = [2.2, 4, 5.8, 7.6, 9.4]; F = [soap, essence, serum, uvgel, cream]; S = [.74, .86, .88, .88, .62]
    for x, h, fn, s in zip(X, H, F, S): fluted(2.5, h, m, (x, 0, 0)); P(fn, x, 0, h, s, .0)
    soft(-34, -20, 30, (0, 0, 7), 19000, '#fff0dc', 7); soft(20, -40, 18, (0, 0, 7), 3200, '#eadbff', 24); cam(36, 11.6, 6)
def spf():
    world('#cfd6f6', '#e9d6e6', .55); cyc(mat('bg', '#bcc4ee', .9), 22, 10); bpy.ops.mesh.primitive_cylinder_add(radius=7, depth=.3, vertices=160, location=(2.6, 9, 13.4), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(mat('sun', '#ffae3d', .5, emit=2.6))
    gl = mat('frost', '#f4f2ff', .32, trans=1, ior=1.18); box(17, .5, 15.5, (5.2, 3.2, 7.75), gl, .2); box(11, .5, 10.5, (-6.4, .9, 5.25), gl, .2); st = mat('stone', '#eceafb', .5, bump=.03, bscale=3); lathe('pd', [(0, 0), (4.4, 0, .1), (4.4, 1.7, .16), (0, 1.7)], st, None, 160).location = (0, -4, 0); P(uvgel, 0, -4, 1.7, 1.12, .0)
    soft(-22, -26, 28, (0, 0, 8), 9000, '#fff7ec', 10); soft(26, -14, 14, (0, 0, 8), 2600, '#dfe4ff', 8, 20); cam(36, 12.4, 4)
def room(day):
    w = mat('plaster', '#f8ecd6' if day else '#5b4b86', .85, bump=.12, bscale=1.2); cyc(w, 7, .8); st = mat('stone', '#fbf3e4' if day else '#75629f', .6, bump=.05, bscale=3); box(9.4, 6, 3.2, (0, -1, 1.6), st, .1)
    world('#fff1dc' if day else '#3a2170', '#fbe6c8' if day else '#2c1658', .62 if day else .55)
    if day: P(uvgel, -.3, -1.6, 3.2, 1.12, .12)
    else: P(cream, 0, -1.4, 3.2, 1.05, -.1)
    d = bpy.data.lights.new('sun', 'SUN'); d.energy = 4.6 if day else 8.5; d.color = lin('#ffe6bd' if day else '#ece4ff')[:3]; d.angle = math.radians(.7); o = link(bpy.data.objects.new('sun', d)); L = Vector((-26, -30, 25) if day else (13, -40, 17)); o.location = L; o.rotation_euler = (-L).to_track_quat('-Z', 'Y').to_euler()
    n = L.normalized(); u = n.cross(Vector((0, 0, 1))).normalized(); v = u.cross(n); c = Vector((0, 6.5, 11 if day else 13.6))+n*60; b = mat('blk', '#000000', 1)   # window in front of the sun
    def bar(a0, a1, b0, b1): mesh('bar', [tuple(c+u*a+v*q) for a, q in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], [(0, 1, 2, 3)], b, None, False).visible_camera = False
    if day:
        W, H = 5.4, 8; bar(-34, -W, -34, 34); bar(W, 34, -34, 34); bar(-W, W, H, 34); bar(-W, W, -34, -H-3); bar(-.22, .22, -34, 34); [bar(-W, W, q-.22, q+.22) for q in (-5.6, -.9, 3.8)]
    else:   # round moon window
        N = 96; R = 5.3; ring = [c+(u*math.cos(k/N*TAU)+v*math.sin(k/N*TAU))*r for r in (R, 36) for k in range(N)]; mesh('moon', [tuple(q) for q in ring], [(k, (k+1) % N, N+(k+1) % N, N+k) for k in range(N)], b, None, False).visible_camera = False
    soft(-9 if day else 10, -34, 14, (0, 0, 6), 1800 if day else 8200, '#fff6ea' if day else '#eadfff', 12); cam(36, 12.2, 5)
def niches():
    w = mat('wall', '#6a35a3', .6, bump=.04, bscale=2); world('#3a1c66', '#2a1050', .5); G = [(-8.2, 13.2, 6.6, 11.4), (0, 13.2, 6.6, 11.4), (8.2, 13.2, 6.6, 11.4), (-5.6, .2, 9.6, 11), (5.6, .2, 9.6, 11)]; panel(G, 40, -30, 60, w, 0, 4.4); box(90, .4, 100, (0, 2.6, 15), mat('back', '#7a4db8', .7), .01)
    for (x, z, a, h), fn, s, y in zip(G, (soap, essence, serum, uvgel, cream), (.92, .9, .9, .82, 1.04), (0,)*5): P(fn, x, .1, z+.05, s); l = soft(x, -.2, z+h-.5, (x, .4, z), 900 if h < 11.2 else 720, '#ffdfb0', a*.45, 1.2)
    soft(-26, -34, 34, (0, 0, 12), 9000, '#fff1e0', 10); soft(26, -30, 6, (0, 0, 12), 2000, '#d8c0ff', 14); soft(0, -70, 20, (0, 0, 11), 15000, '#fff4ea', 16); cam(42, 15.64, 0)
def water():
    world('#e9d9f4', '#cfb4e4', .5); cyc(mat('bg', '#d9bfe8', .9), 40, 16); n = 700; g = np.linspace(-45, 45, n); X, Y = np.meshgrid(g, g); r = np.hypot(X, Y); Z = .2*np.sin(r*2.1-1.2)*np.exp(-r/11)*np.clip((r-3)/2, 0, 1); q = np.hypot(X+9, Y+9); Z += .06*np.sin(q*3.2)*np.exp(-q/3.2)
    v = np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(); f = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(n-1) for j in range(n-1)]; mesh('water', v, f, mat('milk2', '#c9a6e6', .06, coat=1)); P(soap, 0, 0, -.35, 1.72, .32, 0, 0)
    soft(-26, -16, 30, (0, 0, 6), 12000, '#fff4e6', 9); soft(24, 6, 18, (0, 0, 5), 6000, '#f1d9ff', 4, 22); soft(0, 34, 26, (0, 0, 0), 9000, '#ffffff', 40, 6); cam(36, 11.6, 13)
SETS = dict(year=year, steps=steps, spf=spf, am=lambda: room(True), pm=lambda: room(False), niches=niches, water=water)
for k in todo:
    t = time.time(); s = reset(); setup(540 if k in ('am', 'pm') else 1080, 1350, spp); s.render.resolution_percentage = pct; s.render.image_settings.file_format = 'PNG'; c = s.cycles; c.max_bounces = 8; c.diffuse_bounces = 3; c.glossy_bounces = 4; c.transmission_bounces = 8; c.denoising_quality = 'HIGH'; c.adaptive_threshold = .02; c.sample_clamp_indirect = 6
    s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; SETS[k](); s.render.filepath = os.path.abspath(f'{out}/{k}.png'); bpy.ops.render.render(write_still=True); print('DONE', k, round(time.time()-t), flush=True)
