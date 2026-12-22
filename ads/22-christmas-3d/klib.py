# Kabogera 3D kit for Blender (bpy): products modelled from the photos (1 unit = 100 photo px), Christmas props, lights.
import bpy, bmesh, math, os, numpy as np
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); TAU = math.tau
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4) for v in c) + (1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils; addon_utils.enable('cycles', default_set=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; MATS.clear(); return s
MATS = {}
def mat(name, col='#ffffff', rough=.4, metal=0, coat=0, trans=0, sss=0, emit=0, ior=1.45, bump=0, bscale=40, sheen=0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); I = b.inputs; c = lin(col)
    I['Base Color'].default_value = c; I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .05
    I['Transmission Weight'].default_value = trans; I['IOR'].default_value = ior; I['Sheen Weight'].default_value = sheen
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.5, .35, .5); I['Subsurface Scale'].default_value = .4
    if emit: I['Emission Color'].default_value = c; I['Emission Strength'].default_value = emit
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 6; k = nt.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value = bump; k.inputs['Distance'].default_value = .05
        tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs[0], k.inputs['Height']); nt.links.new(k.outputs[0], I['Normal'])
    MATS[name] = m; return m
def label_mat(n, rough=.34, alpha=True):
    if 'L'+n in MATS: return MATS['L'+n]
    m = bpy.data.materials.new('L'+n); m.use_nodes = True; nt = m.node_tree; b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED')
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{HERE}/tex/{n}.png'); t.extension = 'EXTEND'; g = nt.nodes.new('ShaderNodeTexImage'); g.image = bpy.data.images.load(f'{HERE}/tex/{n}-gold.png'); g.image.colorspace_settings.name = 'Non-Color'; g.extension = 'EXTEND'
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = .55
    nt.links.new(g.outputs[0], mul.inputs[0]); nt.links.new(mul.outputs[0], mx.inputs[0]); nt.links.new(t.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = lin('#f2c373'); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    nt.links.new(mul.outputs[0], b.inputs['Metallic']); b.inputs['Roughness'].default_value = rough
    if alpha: nt.links.new(t.outputs[1], b.inputs['Alpha'])
    MATS['L'+n] = m; return m
def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o); o.parent = parent; return o
def empty(name, parent=None): return link(bpy.data.objects.new(name, None), parent)
def mesh(name, v, f, m, parent=None, smooth=True, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    if uv is not None:
        l = me.uv_layers.new(); idx = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', idx); l.data.foreach_set('uv', np.asarray(uv)[idx].ravel())
    me.update(); return link(bpy.data.objects.new(name, me), parent)
def round_path(pts, r=.06, n=5):   # (radius, z) profile with rounded corners; a point may carry its own radius
    out = []; P = [(p[0], p[1], p[2] if len(p) > 2 else r) for p in pts]
    for i, (x, z, rr) in enumerate(P):
        if i in (0, len(P)-1) or rr == 0: out.append((x, z)); continue
        p = Vector((x, z)); a = Vector(P[i-1][:2])-p; b = Vector(P[i+1][:2])-p; q = min(rr, a.length*.48, b.length*.48); a = p+a.normalized()*q; b = p+b.normalized()*q
        for k in range(n+1): t = k/n; w = a*(1-t)**2+p*2*t*(1-t)+b*t*t; out.append((w.x, w.y))
    return out
def lathe(name, pts, m, parent=None, seg=72, r=.06):
    P = round_path(pts, r); v = []; f = []
    for x, z in P:
        for k in range(seg): a = k/seg*TAU; v.append((x*math.cos(a), x*math.sin(a), z))
    for i in range(len(P)-1):
        for k in range(seg): j = (k+1) % seg; f.append((i*seg+k, i*seg+j, (i+1)*seg+j, (i+1)*seg+k))
    o = mesh(name, v, f, m, parent); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def label(n, surf, x0, x1, z0, z1, parent, nx=60, nz=40):   # front-projected label patch lying on y = -surf(x,z)
    v = []; uv = []; f = []
    for i in range(nz+1):
        for j in range(nx+1): u, w = j/nx, i/nz; x = x0+(x1-x0)*u; z = z0+(z1-z0)*w; v.append((x, -surf(x, z)-.012, z)); uv.append((u, w))
    for i in range(nz):
        for j in range(nx): a = i*(nx+1)+j; f.append((a, a+1, a+nx+2, a+nx+1))
    return mesh('label-'+n, v, f, label_mat(n), parent, uv=uv)
cyl = lambda R: (lambda x, z: math.sqrt(max(R*R-x*x, 0)))
def lilac(): return mat('lilac', '#b99be0', .28, coat=.6)
def gold(): return mat('gold', '#f0b95c', .16, metal=1)
def essence(parent=None):
    e = empty('essence', parent); R = 1.56
    lathe('es-body', [(0, 0), (R, 0, .3), (R, 8.6, .12), (1.3, 8.66), (0, 8.66)], lilac(), e); lathe('es-cap', [(0, 8.62), (1.36, 8.62, .03), (1.36, 10.7, .16), (0, 10.7)], lilac(), e)
    label('essence', cyl(R), -1.40, 1.40, .78, 8.0, e); return e
def serum(parent=None):
    e = empty('serum', parent); R = 1.71
    lathe('se-body', [(0, 0), (R, 0, .35), (R, 4.75, .75), (1.12, 5.55, .3), (1.12, 6.1), (0, 6.1)], mat('milk', '#f6e3ea', .16, coat=1), e)
    lathe('se-collar', [(0, 6.05), (1.22, 6.05, .04), (1.22, 7.95, .09), (0, 7.95)], gold(), e); lathe('se-bulb', [(.95, 7.9), (.92, 8.2, .1), (.72, 8.45, .15), (.68, 9.6, .5), (.5, 10.3, .4), (0, 10.4)], mat('rubber', '#f7f2f5', .38, sss=0), e)
    label('serum', cyl(R), -1.61, 1.61, .18, 4.76, e); return e
def cream(parent=None):
    e = empty('cream', parent); R = 3.8
    lathe('cr-body', [(0, 0), (3.3, 0, .25), (R, .75, .7), (R, 3.72, .1), (3.5, 3.76), (0, 3.76)], lilac(), e); lathe('cr-lid', [(0, 3.78), (3.86, 3.78, .05), (3.86, 5.75, .22), (0, 5.75)], lilac(), e)
    label('cream', cyl(R), -3.73, 3.73, 1.0, 3.44, e, nx=110); return e
def soap(parent=None):
    e = empty('soap', parent); w, h, d = 5.76, 7.2, 2.5; bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.parent = e; o.scale = (w, d, h); o.location = (0, 0, h/2)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); b = o.modifiers.new('b', 'BEVEL'); b.width = .2; b.segments = 5
    uv = o.data.uv_layers[0]   # front and back carry the wrapper; the sides stretch the marbled edge of the print around the corner
    for p in o.data.polygons:
        for li in p.loop_indices:
            c = o.data.vertices[o.data.loops[li].vertex_index].co; n = p.normal; u, v = c.x/w+.5, c.z/h+.5
            if n.y > .5: u = 1-u
            if abs(n.x) > .5: u = (.0+.2*(c.y/d+.5)) if n.x < 0 else (.8+.2*(c.y/d+.5))
            if abs(n.z) > .5: v = (.9+.1*(c.y/d+.5)) if n.z > 0 else .1*(c.y/d+.5)
            uv.data[li].uv = (u, v)
    o.data.materials.append(label_mat('soap', .22, False)); o.data.polygons.foreach_set('use_smooth', [True]*6); return e
def uvgel(parent=None):   # stands on its nozzle like the product photo (nozzle down)
    e = empty('uv', parent); H = 12.6; top, bot = H-.62, 2.95; m = mat('tube', '#fbf7fb', .26, coat=.5)
    A = lambda z: .93+(1.5-.93)*max(0, min(1, (z-bot)/(top-bot)))**1.15; B = lambda z: .93+(.1-.93)*max(0, min(1, (z-bot)/(top-bot)))**1.3
    v = []; f = []; S = 72; zs = [bot-.12]+[bot+(top-bot)*i/40 for i in range(41)]+[top+.03, H]
    for i, z in enumerate(zs):
        a, b = (A(z), B(z)) if z <= top else (1.55, .11)
        if i == 0: a, b = .8, .8
        for k in range(S): t = k/S*TAU; v.append((a*math.cos(t), b*math.sin(t), z))
    for i in range(len(zs)-1):
        for k in range(S): j = (k+1) % S; f.append((i*S+k, i*S+j, (i+1)*S+j, (i+1)*S+k))
    f.append(tuple(range(S))[::-1]); f.append(tuple((len(zs)-1)*S+k for k in range(S))); mesh('uv-body', v, f, m, e)
    for i in range(30): # crimp ridges
        x = -1.45+i*.1; bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, H-.3)); o = bpy.context.object; o.scale = (.045, .27, .5); o.parent = e; o.data.materials.append(m)
    lathe('uv-noz', [(0, 0), (.17, 0, .05), (.3, 1.75, .3), (.62, 2.05, .1), (.66, 2.86, .05), (0, 2.86)], m, e)
    label('uv', lambda x, z: B(z)*math.sqrt(max(1-(x/A(z))**2, 0)), -.79, .79, 3.4, 11.5, e, nx=40, nz=90); return e
PRODUCTS = dict(soap=soap, essence=essence, serum=serum, uv=uvgel, cream=cream)
# ---------- props ----------
def sphere(r, loc, m, parent=None, seg=40, name='ball'):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg//2, location=loc); o = bpy.context.object; o.name = name; o.parent = parent; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); return o
def bauble(r, loc, m, parent=None):
    e = empty('bauble', parent); e.location = loc; sphere(r, (0, 0, 0), m, e, 56); lathe('bcap', [(0, r*.96), (r*.22, r*.96, .01), (r*.22, r*1.14, .02), (0, r*1.14)], gold(), e, 24)
    bpy.ops.mesh.primitive_torus_add(major_radius=r*.1, minor_radius=r*.022, location=(0, 0, r*1.23), rotation=(math.pi/2, 0, 0)); o = bpy.context.object; o.parent = e; o.data.materials.append(gold()); return e
def ribbon(pts, width, m, parent=None, thick=.03, wdir=None):   # strip along a 3D path, width along wdir (or per point)
    v = []; f = []
    for i, p in enumerate(pts): w = Vector(wdir[i] if isinstance(wdir, list) else (wdir or (0, 1, 0))).normalized()*width/2; p = Vector(p); v += [p-w, p+w]
    for i in range(len(pts)-1): f.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    o = mesh('ribbon', v, f, m, parent); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = thick; return o
def bow(size, m, parent=None):   # full bow made of teardrop loops standing up from the knot
    e = empty('bow', parent)
    for ring, (n, tilt, L) in enumerate([(6, 22, 1), (5, 48, .85), (3, 74, .62)]):
        for k in range(n):
            P = []; a = (k+.5*ring)/n*TAU; T = math.radians(tilt)
            for i in range(25): t = i/24*TAU; x = (1-math.cos(t))*.5*L; y = math.sin(t)*.3*L*(.35+.65*math.sin(t/2)); P.append((x*math.cos(T)-y*math.sin(T), 0, x*math.sin(T)+y*math.cos(T)))
            r = Matrix.Rotation(a, 3, 'Z'); ribbon([(r@Vector(p))*size for p in P], size*.34, m, e, size*.015, tuple(r@Vector((0, 1, 0))))
    sphere(size*.16, (0, 0, size*.1), m, e, 24); return e
def giftbox(w, h, m, rib, parent=None, top=True):   # returns (root, lid)
    e = empty('gift', parent); t = .06*w
    def cube(sx, sy, sz, loc, mm, p, bev=.05):
        bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.parent = p; o.data.materials.append(mm); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; return o
    for s in (-1, 1): cube(t, w, h, (s*(w/2-t/2), 0, h/2), m, e); cube(w, t, h, (0, s*(w/2-t/2), h/2), m, e)
    cube(w*.98, w*.98, t, (0, 0, t/2), m, e)
    for s in (-1, 1): cube(w*.17, .05, h, (0, s*(w/2+.02), h/2), rib, e, .015); cube(.05, w*.17, h, (s*(w/2+.02), 0, h/2), rib, e, .015)
    lid = empty('lid', e); lid.location = (0, 0, h); W = w*1.07; hh = h*.22; cube(W, W, hh, (0, 0, hh/2-.02), m, lid, .07); cube(w*.17, W+.09, hh+.05, (0, 0, hh/2), rib, lid, .02); cube(W+.09, w*.17, hh+.05, (0, 0, hh/2), rib, lid, .02)
    if top: b = bow(w*.42, rib, lid); b.location = (0, 0, hh)
    return e, lid
def snow(size=60, amp=.5, seed=1, res=260, flat=6, parent=None, fn=None):
    rng = np.random.default_rng(seed); g = np.linspace(-size/2, size/2, res); X, Y = np.meshgrid(g, g); Z = np.zeros_like(X)
    for k in range(1, 9): f = .10*k**1.25; a, b, c = rng.uniform(0, TAU, 3); Z += np.sin(X*f*math.cos(a)+Y*f*math.sin(a)+b)*np.cos(Y*f*math.cos(a)*.8-X*f*.6+c)*amp/k
    Z *= np.clip((np.hypot(X, Y)-flat*.5)/flat, .0, 1.4); Z += rng.normal(0, .006, Z.shape)
    if fn: Z = fn(X, Y, Z)
    v = np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(); f = [(i*res+j, i*res+j+1, (i+1)*res+j+1, (i+1)*res+j) for i in range(res-1) for j in range(res-1)]
    return mesh('snow', v, f, mat('snow', '#f3eefb', .75, bump=.5, bscale=6, sheen=.3), parent)
def fir_branch(L=1.0, seed=0, frost=.5):
    key = f'fir{seed}{L}'
    if key in bpy.data.meshes: return bpy.data.meshes[key]
    rng = np.random.default_rng(seed); v = []; f = []
    def needles(p0, p1, n, ln):
        d = (p1-p0).normalized(); u = d.orthogonal().normalized(); w = d.cross(u)
        for i in range(n):
            t = (i+rng.random())/n; p = p0.lerp(p1, t); a = rng.random()*TAU; o = u*math.cos(a)+w*math.sin(a); q = p+(o*.85+d*.75).normalized()*ln*rng.uniform(.75, 1.1)*(1-.25*t); s = d.cross(o)*.011; b = len(v); v.extend([p-s, p+s, q]); f.append((b, b+1, b+2))
        b = len(v); s = u*.012; v.extend([p0-s, p0+s, p1]); f.append((b, b+1, b+2))
    O = Vector((0, 0, 0)); E = Vector((L, 0, 0)); needles(O, E, int(170*L), .13)
    for i in range(int(9*L)):
        t = .18+.75*i/(9*L); s = 1 if i % 2 else -1; p = O.lerp(E, t); q = p+Vector((.32, s*.42*rng.uniform(.8, 1.15), rng.uniform(-.08, .05)))*(1.15-t)*L; needles(p, q, int(75*(1.15-t)*L)+12, .12)
    me = bpy.data.meshes.new(key); me.from_pydata(v, [], f)
    if 'fir' not in MATS:
        m = mat('fir', '#1c4a35', .55); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); g = nt.nodes.new('ShaderNodeObjectInfo'); r = nt.nodes.new('ShaderNodeTexCoord'); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5
        rp = nt.nodes.new('ShaderNodeMapRange'); rp.inputs[1].default_value = .48; rp.inputs[2].default_value = .72; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = lin('#1c4a35'); mx.inputs[7].default_value = lin('#e9e2f6')
        nt.links.new(r.outputs['Object'], no.inputs[0]); nt.links.new(no.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    me.materials.append(MATS['fir']); return me
def tree(H, R, loc=(0, 0, 0), parent=None, seed=0, lights=70, balls=26, star=True, ls=24):
    e = empty('tree', parent); e.location = loc; rng = np.random.default_rng(seed); n = int(26*H/3+70); lm = mat('fairy', '#ffc56b', emit=ls); tips = []
    bm = [mat('bG', '#f0b95c', .14, metal=1), mat('bP', '#5a2391', .12, metal=.6, coat=1), mat('bL', '#c9a9ee', .15, metal=.5, coat=1), mat('bR', '#a3122f', .14, metal=.5, coat=1)]
    lathe('trunk', [(0, 0), (R*.07, 0), (.02, H*.97), (0, H*.97)], mat('bark', '#3a2620', .9), e, 12)
    for i in range(n*2):
        t = (i+.5)/(n*2); z = H*(.06+.92*t); r = R*(1-t)**.92+.1; a = i*2.39996+rng.uniform(-.2, .2); o = link(bpy.data.objects.new('br', fir_branch(1.0, i % 5)), e); s = r*rng.uniform(.88, 1.08); o.scale = (s, s*.95, s*.9)
        dr = .32-.75*t+rng.uniform(-.08, .08); o.rotation_euler = Euler((rng.uniform(-.3, .3), dr, a)); o.location = (0, 0, z); tips.append((z-math.sin(dr)*s*.9, r*math.cos(dr)*.95, a))
    for i in range(lights): z, r, a = tips[int(rng.integers(len(tips)))]; q = rng.uniform(.72, 1.0); sphere(.045*H/6, (r*q*math.cos(a), r*q*math.sin(a), z+.04), lm, e, 10, 'fl')
    for i in range(balls): z, r, a = tips[int((i+.5)/balls*len(tips)*.93)]; s = H*.026*rng.uniform(.8, 1.35); bauble(s, (r*.97*math.cos(a), r*.97*math.sin(a), z-s*1.1), bm[i % 4], e)
    if star: star3d(H*.075, (0, 0, H*1.05), mat('starE', '#ffcf7a', .25, metal=.7, emit=1.6), e)
    return e
def star3d(R, loc, m, parent=None, pts=5, inner=.42, depth=.32):
    v = [(0, -R*depth, 0), (0, R*depth, 0)]; n = pts*2
    for i in range(n): a = math.pi/2+i*math.pi/pts; r = R if i % 2 == 0 else R*inner; v.append((r*math.cos(a), 0, r*math.sin(a)))
    f = []
    for i in range(n): a, b = 2+i, 2+(i+1) % n; f += [(0, b, a), (1, a, b)]
    o = mesh('star', v, f, m, parent, smooth=False); o.location = loc; return o
def light(kind, loc, target, power, col='#ffffff', size=2, size_y=None, parent=None):
    d = bpy.data.lights.new('l', kind); d.energy = power; d.color = lin(col)[:3]
    if kind == 'AREA': d.shape = 'RECTANGLE'; d.size = size; d.size_y = size_y or size
    if kind == 'POINT': d.shadow_soft_size = size
    o = link(bpy.data.objects.new('l', d), parent); o.location = loc
    if target is not None: o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
def world(top='#120722', bot='#5a2f86', strength=.5):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; bg = next(n for n in nt.nodes if n.type == 'BACKGROUND'); tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); r = nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position = .0; r.color_ramp.elements[0].color = lin(bot); r.color_ramp.elements[1].position = .55; r.color_ramp.elements[1].color = lin(top)
    nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs[2], r.inputs[0]); nt.links.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = strength
def bokeh(n, y, zr, xr, seed=0, r=.12, strength=14):   # out-of-focus fairy lights far behind
    rng = np.random.default_rng(seed); ms = [mat('bk0', '#ffc46b', emit=strength), mat('bk1', '#ff9ad5', emit=strength*.5), mat('bk2', '#b78bff', emit=strength*.7), mat('bk3', '#ffe6bd', emit=strength)]
    return [sphere(r*rng.uniform(.6, 1.3), (rng.uniform(*xr), y+rng.uniform(-3, 3), rng.uniform(*zr)), ms[int(rng.choice([0, 0, 1, 2, 3]))], None, 10, 'bk') for _ in range(n)]
class Flakes:   # falling snow, posed per time
    def __init__(s, n, box, r=.04, seed=0, speed=1.2, clear=3.4):
        s.clear = clear
        s.rng = np.random.default_rng(seed); s.b = box; s.p = s.rng.uniform(0, 1, (n, 3)); s.k = s.rng.uniform(.6, 1.3, n); s.sp = speed; m = mat('flake', '#ffffff', .6, emit=.35); me = None; s.o = []
        for i in range(n):
            if me is None: q = sphere(1, (0, 0, 0), m, None, 16, 'flake'); me = q.data
            else: q = link(bpy.data.objects.new('flake', me))
            q.scale = [r*s.k[i]]*3; s.o.append(q)
    def pose(s, t):
        (x0, x1), (y0, y1), (z0, z1) = s.b
        for i, o in enumerate(s.o):
            u = s.p[i]; z = (u[2]-t*s.sp*s.k[i]/(z1-z0)) % 1; o.location = (x0+u[0]*(x1-x0)+.35*math.sin(t*1.3*s.k[i]+u[1]*9), y0+u[1]*(y1-y0)+.25*math.cos(t*1.1+u[0]*9), z0+z*(z1-z0)); o.hide_render = abs(o.location.x) < s.clear and o.location.y < .5   # keep labels clean
def camera(fov=32, fstop=2.8):
    d = bpy.data.cameras.new('cam'); d.sensor_fit = 'VERTICAL'; d.angle = math.radians(fov); o = link(bpy.data.objects.new('cam', d)); bpy.context.scene.camera = o; d.dof.use_dof = True; d.dof.aperture_fstop = fstop; return o
def look(cam, pos, tgt, focus=None, roll=0):
    cam.location = pos; q = (Vector(tgt)-Vector(pos)).to_track_quat('-Z', 'Y'); cam.rotation_euler = (q.to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler(); cam.data.dof.focus_distance = (Vector(focus or tgt)-Vector(pos)).length
def setup(w=1080, h=1920, samples=48):
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = w, h; s.render.resolution_percentage = 100; c = s.cycles; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 4; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 2; c.denoising_quality = 'FAST'; c.transparent_max_bounces = 8; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.use_fast_gi = False; s.render.use_persistent_data = True
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 96
clamp = lambda v, a=0., b=1.: max(a, min(b, v)); prog = lambda t, a, b: clamp((t-a)/(b-a)); outc = lambda k: 1-(1-clamp(k))**3; ios = lambda k: .5-.5*math.cos(math.pi*clamp(k)); lerp = lambda a, b, k: a+(b-a)*k
def outback(k, s=1.4): k = clamp(k); return 1+(s+1)*(k-1)**3+s*(k-1)**2

# ---------- bigger props ----------
def thin_glass(name='thin', tint='#ffffff'):   # clear shell without refraction or shadow: cheap and clean
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); t = nt.nodes.new('ShaderNodeBsdfTransparent'); g = nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .03
    f = nt.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .22; x = nt.nodes.new('ShaderNodeMixShader'); k = nt.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .3; nt.links.new(f.outputs['Fresnel'], k.inputs[0]); nt.links.new(k.outputs[0], x.inputs[0]); nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(g.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0]); MATS[name] = m; return m
def sweep(path, rad, m, parent=None, seg=20, m2=None, twist=0, wide=.5):   # tube along a path; m2 = second stripe colour, twist = turns per unit length
    v = []; f = []; mi = []; P = [Vector(p) for p in path]; up = Vector((0, 1, 0)); L = 0
    for i, p in enumerate(P):
        d = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); a = d.cross(up).normalized(); b = d.cross(a); L += (p-P[i-1]).length if i else 0; R = rad(i/(len(P)-1)) if callable(rad) else rad; tw = L*twist*TAU
        for k in range(seg): t = k/seg*TAU+tw; v.append(p+a*R*math.cos(t)+b*R*math.sin(t))
    for i in range(len(P)-1):
        for k in range(seg): j = (k+1) % seg; f.append((i*seg+k, i*seg+j, (i+1)*seg+j, (i+1)*seg+k)); mi.append(1 if m2 and (k/seg*2 % 1) < wide else 0)
    f.append(tuple(range(seg))); mi.append(0); f.append(tuple((len(P)-1)*seg+k for k in range(seg))); mi.append(0)
    o = mesh('sweep', v, f, m, parent)
    if m2: o.data.materials.append(m2); o.data.polygons.foreach_set('material_index', mi)
    return o
def cane(h, parent=None):
    r = h*.17; P = [(0, 0, h*.8*i/30) for i in range(31)]+[(r-r*math.cos(a), 0, h*.8+r*math.sin(a)) for a in np.linspace(.12, math.pi*1.05, 26)]
    return sweep(P, h*.05, mat('cw', '#fbf6fb', .15, coat=1), parent, 32, mat('cr', '#b0122f', .15, coat=1), 1.6/h, .5)
def fuzz(fn, n, ln, m, parent=None, seed=0):   # short fur strands on a surface; fn(rng) -> (point, normal)
    rng = np.random.default_rng(seed); v = []; f = []
    for i in range(n): p, q = fn(rng); q = (q+Vector(rng.normal(0, .45, 3))).normalized(); s = q.orthogonal().normalized()*ln*.09; b = len(v); v.extend([p-s, p+s, p+q*ln*rng.uniform(.6, 1.1)]); f.append((b, b+1, b+2))
    return mesh('fuzz', v, f, m, parent)
def santahat(R, parent=None):
    e = empty('hat', parent); red = mat('felt', '#8c0a1e', .85, sheen=.15, bump=.25, bscale=30); fur = mat('fur', '#ffffff', .9, sheen=.4); r = R*.24
    N = 40; path = []; 
    for i in range(N+1): t = i/N; b = max(0, t-.42)/.58; path.append((R*1.15*b**1.5, 0, R*1.75*(t-.42*b*b)*1.0))
    sweep(path, lambda t: R*(1-t)**.85*.98+R*.05, red, e, 48)
    v = Vector(path[-1]); pr = R*.27; sphere(pr*.8, v, fur, e, 24)
    def ps(rng): d = Vector(rng.normal(0, 1, 3)).normalized(); return v+d*pr*.75, d
    fuzz(ps, 5000, R*.12, fur, e, 1); bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=64, minor_segments=20); o = bpy.context.object; o.parent = e; o.data.materials.append(fur); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
    def tr(rng): a, b = rng.uniform(0, TAU, 2); d = Vector((math.cos(a)*math.cos(b), math.sin(a)*math.cos(b), math.sin(b))); return Vector((math.cos(a)*R, math.sin(a)*R, 0))+d*r*.92, d
    fuzz(tr, 26000, R*.1, fur, e, 2); return e
def parol(R, parent=None):   # Filipino star lantern: glowing capiz-like panels, gold frame, ring and tassels
    e = empty('parol', parent); g = gold(); cols = [mat('p0', '#ffae35', .5, emit=1.5), mat('p1', '#7a2fd6', .5, emit=1.6)]; v = [Vector((0, -R*.3, 0)), Vector((0, R*.3, 0))]
    for i in range(10): a = math.pi/2+i*math.pi/5; r = R if i % 2 == 0 else R*.42; v.append(Vector((r*math.cos(a), 0, r*math.sin(a))))
    for i in range(10):
        a, b = 2+i, 2+(i+1) % 10; mesh('pan', [v[0], v[a], v[b], v[1]], [(0, 2, 1), (3, 1, 2)], cols[i % 2], e, False)
        sweep([v[a], v[b]], R*.016, g, e, 8); sweep([v[0], v[a]], R*.013, g, e, 8)
    bpy.ops.mesh.primitive_torus_add(major_radius=R*1.06, minor_radius=R*.028, major_segments=96, rotation=(math.pi/2, 0, 0)); o = bpy.context.object; o.parent = e; o.data.materials.append(g)
    for i in range(30): a = i/30*TAU; sphere(R*.035, (R*1.06*math.cos(a), -R*.03, R*1.06*math.sin(a)), mat('pb', '#ffe2a6', emit=9), e, 10)
    for s in (-1, 1):
        c = Vector((s*R*.62, 0, -R*1.02)); sphere(R*.07, c, g, e, 16)
        for k in range(16): a = k/16*TAU; sweep([c, c+Vector((math.cos(a)*R*.09, math.sin(a)*R*.09, -R*.35)), c+Vector((math.cos(a)*R*.11, math.sin(a)*R*.11, -R*.7))], R*.012, cols[k % 2], e, 6)
    return e
