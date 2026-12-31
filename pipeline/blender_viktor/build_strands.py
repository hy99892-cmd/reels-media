import bpy, math, random, sys, os
from mathutils import Vector, Euler
random.seed(7)
D = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

# ---------- materials ----------
def mat(name, col, rough=.6, metal=0, emis=None, estr=0, bump=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emis:
        b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = estr
    if bump == 'knit':
        tc = nt.nodes.new('ShaderNodeTexCoord'); w = nt.nodes.new('ShaderNodeTexWave')
        w.wave_type = 'BANDS'; w.bands_direction = 'X'; w.inputs['Scale'].default_value = 60
        w.inputs['Distortion'].default_value = 2; w.inputs['Detail'].default_value = 3
        w2 = nt.nodes.new('ShaderNodeTexWave'); w2.bands_direction = 'Z'; w2.inputs['Scale'].default_value = 120
        mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY'
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55
        nt.links.new(tc.outputs['Object'], w.inputs['Vector']); nt.links.new(tc.outputs['Object'], w2.inputs['Vector'])
        nt.links.new(w.outputs['Fac'], mx.inputs[0]); nt.links.new(w2.outputs['Fac'], mx.inputs[1])
        nt.links.new(mx.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
        # subtle colour variation
        cr = nt.nodes.new('ShaderNodeMixRGB'); cr.inputs['Color1'].default_value = (*col, 1)
        cr.inputs['Color2'].default_value = (col[0] * 2.2, col[1] * 2.2, col[2] * 2.6, 1)
        nt.links.new(mx.outputs[0], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    return m

COAT = mat('coat', (.012, .012, .016), .85, bump='knit')
PANTS = mat('pants', (.01, .01, .012), .7)
BOOT = mat('boot', (.004, .004, .005), .25, .2)
SKIN = mat('skin', (.78, .55, .40), .55)
HAIR = mat('hair', (.01, .011, .016), .3)
HAIR.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .45
HAIR.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value = .25
SILVER = mat('silver', (.85, .87, .9), .18, 1)
PIPE = mat('pipe', (.85, .92, 1), .3, emis=(.6, .8, 1), estr=4)
BAND = mat('band', (.02, .12, .7), .4, emis=(.05, .25, 1), estr=.6)
CIG = mat('cig', (.95, .94, .9), .6); FILT = mat('filt', (.95, .94, .9), .6)
EMBER = mat('ember', (1, .3, .05), .5, emis=(1, .35, .05), estr=30)

def obj_add(o, parent=None):
    if parent: o.parent = parent
    return o

def box(name, size, loc, m, parent=None, bev=.08, seg=4, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bev:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bev; md.segments = seg; md.limit_method = 'NONE'
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if parent:
        mw = o.matrix_world.copy(); o.parent = parent; o.matrix_world = mw
    return o

def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); S.collection.objects.link(o); o.location = loc
    if parent:
        o.parent = parent; o.location = Vector(loc) - parent.matrix_world.translation
    bpy.context.view_layer.update()
    return o

# ---------- rig (simple hierarchy) ----------
ROOT = empty('ROOT', (0, 0, 0))
HIP = empty('HIP', (0, 0, 2.05), ROOT)
CHEST = empty('CHEST', (0, 0, 2.1), HIP)
NECK = empty('NECK', (0, 0, 4.1), CHEST)
SHL = empty('SHL', (-1.3, 0, 3.95), CHEST); SHR = empty('SHR', (1.3, 0, 3.95), CHEST)
LGL = empty('LGL', (-.52, 0, 2.0), HIP); LGR = empty('LGR', (.52, 0, 2.0), HIP)
KNL = empty('KNL', (-.52, 0, 1.0), LGL); KNR = empty('KNR', (.52, 0, 1.0), LGR)

# torso (broad shoulders, tapered waist)
box('torso', (2.1, 1.05, 2.05), (0, 0, 3.08), COAT, CHEST, bev=.22)
bpy.ops.object.mode_set(mode='OBJECT')
t = bpy.data.objects['torso']
for v in t.data.vertices:  # taper toward waist
    if v.co.z < 0: v.co.x *= .86
# shoulder rolls
# arms (upper+lower), hands in pockets
for s, P in ((-1, SHL), (1, SHR)):
    box(f'uarm{s}', (.9, 1.0, 1.55), (s * 1.42, 0, 3.38), COAT, P, bev=.3, seg=8)
    EL = empty(f'EL{s}', (s * 1.42, 0, 2.7), P)
    box(f'larm{s}', (.78, .86, 1.0), (s * 1.42, 0, 2.2), COAT, EL, bev=.18, seg=5)
    box(f'cuff{s}', (.86, .94, .16), (s * 1.42, 0, 1.78), COAT, EL, bev=.05)
    if s == -1:
        box('armband', (.96, 1.06, .24), (s * 1.42, 0, 3.2), BAND, P, bev=.05)
# pocket slits
for s in (-1, 1):
    box(f'pocket{s}', (.55, .1, .14), (s * .82, -.53, 1.95), PANTS, HIP, bev=.03, rot=(0, s * .5, 0))
# collar: tall ring hugging the neck, open at front, no higher than chin
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.62, depth=.78, location=(0, .02, 4.38))
col = bpy.context.object; col.name = 'collar'
import bmesh
bm = bmesh.new(); bm.from_mesh(col.data)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if abs(f.calc_center_median().z) > .3 or (f.calc_center_median().y < -.45 and abs(f.calc_center_median().x) < .2)], context='FACES')
bm.to_mesh(col.data); bm.free()
for v in col.data.vertices:  # flare outwards at top, lean back slightly
    k = (v.co.z + .39) / .78
    v.co.x *= 1 + .18 * k; v.co.y = v.co.y * (1 + .14 * k) + .05 * k
sol = col.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .12
sub = col.modifiers.new('sub', 'SUBSURF'); sub.levels = 2
col.data.materials.append(COAT); bpy.ops.object.shade_smooth()
mw = col.matrix_world.copy(); col.parent = CHEST; col.matrix_world = mw
# collar edge piping
# front placket piping + double-breasted silver buttons + belt
for s in (-1, 1):
    box(f'pipe{s}', (.035, .035, 2.0), (s * .12, -.535, 3.05), PIPE, CHEST, bev=0)
for i in range(4):
    for s in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=.075, depth=.05, location=(s * .42, -.545, 3.75 - i * .38), rotation=(math.pi / 2, 0, 0))
        b = bpy.context.object; b.data.materials.append(SILVER); bpy.ops.object.shade_smooth()
        mw = b.matrix_world.copy(); b.parent = CHEST; b.matrix_world = mw
box('belt', (2.06, 1.1, .2), (0, 0, 2.18), BOOT, CHEST, bev=.04)
box('buckle', (.3, .06, .2), (0, -.56, 2.18), SILVER, CHEST, bev=.02)
# long coat skirt: two panels following the legs
for s, L in ((-1, LGL), (1, LGR)):
    box(f'skirtF{s}', (1.0, .14, 1.55), (s * .52, -.5, 1.4), COAT, L, bev=.05)
    box(f'skirtS{s}', (.14, 1.0, 1.55), (s * 1.0, 0, 1.4), COAT, L, bev=.05)
    box(f'skirtB{s}', (1.0, .14, 1.55), (s * .52, .5, 1.4), COAT, L, bev=.05)
    box(f'thigh{s}', (.9, .9, 1.0), (s * .52, 0, 1.5), PANTS, L, bev=.15)
    box(f'shin{s}', (.86, .86, 1.0), (s * .52, 0, .55), PANTS, KNL if s == -1 else KNR, bev=.15)
    box(f'boot{s}', (.92, 1.12, .42), (s * .52, -.08, .2), BOOT, KNL if s == -1 else KNR, bev=.12)

# ---------- head: semi-round (rounded cube) ----------
HEADP = empty('HEADP', (0, 0, 4.15), NECK)
box('neck', (.55, .55, .4), (0, .02, 4.25), SKIN, HEADP, bev=.1)
hd = box('head', (1.18, 1.1, 1.18), (0, 0, 4.85), SKIN, HEADP, bev=.36, seg=8)
# face decal
bpy.ops.mesh.primitive_plane_add(size=1.06, location=(0, -.553, 4.83), rotation=(math.pi / 2, 0, 0))
fp = bpy.context.object; fp.name = 'face'
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=24); bpy.ops.object.mode_set(mode='OBJECT')
sw = fp.modifiers.new('sw', 'SHRINKWRAP'); sw.target = hd; sw.offset = .006; sw.wrap_method = 'PROJECT'; sw.use_project_y = True; sw.use_negative_direction = True; sw.use_positive_direction = True
fm = bpy.data.materials.new('face'); fm.use_nodes = True; nt = fm.node_tree
bs = nt.nodes['Principled BSDF']; tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(D + '/face.png')
nt.links.new(tex.outputs['Color'], bs.inputs['Base Color']); nt.links.new(tex.outputs['Alpha'], bs.inputs['Alpha'])
nt.links.new(tex.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = .25
bs.inputs['Roughness'].default_value = .5

fp.data.materials.append(fm); mw = fp.matrix_world.copy(); fp.parent = HEADP; fp.matrix_world = mw

# ---------- hair: clumped anime locks (flat, tapered, curved) ----------
prof = bpy.data.curves.new('prof', 'CURVE'); prof.dimensions = '2D'
sp = prof.splines.new('BEZIER'); sp.bezier_points.add(3); sp.use_cyclic_u = True
for p, (x, y) in zip(sp.bezier_points, [(1, 0), (0, .32), (-1, 0), (0, -.32)]):
    p.co = (x, y, 0); p.handle_left_type = p.handle_right_type = 'AUTO'
PROF = bpy.data.objects.new('PROF', prof); S.collection.objects.link(PROF); PROF.hide_render = True; PROF.hide_viewport = True
HC = Vector((0, 0, 4.88))

def lock(pts, w, tilt=0, name='lock'):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_mode = 'OBJECT'; cu.bevel_object = PROF; cu.use_fill_caps = True; cu.resolution_u = 10
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    n = len(pts)
    for i, (p, bp) in enumerate(zip(pts, s.bezier_points)):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
        t = i / (n - 1); bp.radius = w * (1 - t) ** .9 + .001; bp.tilt = tilt
    o = bpy.data.objects.new(name, cu); S.collection.objects.link(o); o.data.materials.append(HAIR)
    o.parent = HEADP; o.matrix_parent_inverse = HEADP.matrix_world.inverted()
    return o

def sph(theta, phi, r=.72):  # theta: around (0=front/-y), phi: from top
    return HC + Vector((math.sin(theta) * math.sin(phi) * r * 1.0, -math.cos(theta) * math.sin(phi) * r * .95, math.cos(phi) * r * 1.02))

R = random.uniform
import bmesh
HEADC = Vector((0, 0, 4.85)); HH = Vector((.59, .55, .59)); HR = .36
def hsdf(p):
    q = p - HEADC; q = Vector((abs(q.x) - (HH.x - HR), abs(q.y) - (HH.y - HR), abs(q.z) - (HH.z - HR)))
    return Vector((max(q.x, 0), max(q.y, 0), max(q.z, 0))).length + min(max(q.x, q.y, q.z), 0) - HR
def surf(d):
    d = Vector(d).normalized(); t = 0.0
    while t < 2 and hsdf(HC + d * t) < 0: t += .004
    return t
# ---- base shell under the curls (no gaps), smooth hem ----
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=56, radius=1, location=HC)
shell = bpy.context.object; shell.name = 'hairshell'
bm = bmesh.new(); bm.from_mesh(shell.data); dead = []
for v in bm.verts:
    d = v.co.copy(); th = math.atan2(d.x, -d.y); a = abs(th) / math.pi
    hem = .62 - .3 * (a / .55) if a < .55 else max(-.6, .32 - (a - .55) * 3.2)
    if d.z < hem: dead.append(v); continue
    v.co = d * (surf(d) + .006)
bmesh.ops.delete(bm, geom=dead, context='VERTS'); bm.to_mesh(shell.data); bm.free()
shell.modifiers.new('sol', 'SOLIDIFY').thickness = .06; shell.modifiers.new('sub', 'SUBSURF').levels = 1
shell.data.materials.append(mat('shell', (.003, .003, .004), .5)); bpy.ops.object.shade_smooth()
mw = shell.matrix_world.copy(); shell.parent = HEADP; shell.matrix_world = mw

# round, chunky profile
for p, (x, y) in zip(sp.bezier_points, [(1, 0), (0, .33), (-1, 0), (0, -.33)]):
    p.co = (x, y, 0)

def wavy(ctrl, w, wave=.07, freq=2.2, curl=None, ph=0, prof=(1, 1.1, 1, .8, .5, 0)):
    """ctrl: list of (direction, lift). Points pushed to radius .8+lift; a sideways wave gives the curls."""
    base = [HC + Vector(d).normalized() * (surf(d) + l) for d, l in ctrl]
    # resample along the polyline
    pts = []
    M = 9
    for k in range(M):
        t = k / (M - 1) * (len(base) - 1); i = min(int(t), len(base) - 2); f = t - i
        pts.append(base[i].lerp(base[i + 1], f))
    out = []
    for k, p in enumerate(pts):
        t = k / (M - 1)
        tan = (pts[min(k + 1, M - 1)] - pts[max(k - 1, 0)]).normalized()
        rad = (p - HC).normalized(); side = tan.cross(rad).normalized()
        amp = wave * math.sin(math.pi * t) ** .5
        out.append(p + side * amp * math.sin(ph + t * freq * 2 * math.pi) + rad * amp * .5 * math.cos(ph + t * freq * 2 * math.pi))
    if curl:  # flick the end outward/upward into a curl
        d0 = (out[-1] - out[-2]).normalized(); outv = Vector(curl).normalized()
        e = out[-1]
        out += [e + d0 * .07 + outv * .05, e + d0 * .09 + outv * .13]
    cu = bpy.data.curves.new('curl', 'CURVE'); cu.dimensions = '3D'
    cu.bevel_mode = 'OBJECT'; cu.bevel_object = PROF; cu.use_fill_caps = True; cu.resolution_u = 8
    s2 = cu.splines.new('BEZIER'); s2.bezier_points.add(len(out) - 1); n = len(out)
    for i, (pp, bp) in enumerate(zip(out, s2.bezier_points)):
        bp.co = pp; bp.handle_left_type = bp.handle_right_type = 'AUTO'
        kk = i / (n - 1) * (len(prof) - 1); j = min(int(kk), len(prof) - 2); f = kk - j
        bp.radius = w * (prof[j] * (1 - f) + prof[j + 1] * f) + .003
    o = bpy.data.objects.new('curl', cu); S.collection.objects.link(o); o.data.materials.append(HAIR)
    o.parent = HEADP; o.matrix_parent_inverse = HEADP.matrix_world.inverted()

# ===== professional strand hair: Blender hair curves + procedural hair node assets =====
def catmull(pts, n):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    segs = len(pts) - 1
    for k in range(n):
        t = k / (n - 1) * segs; i = min(int(t), segs - 1); f = t - i
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        out.append(.5 * ((2 * p1) + (-p0 + p2) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (-p0 + 3 * p1 - 3 * p2 + p3) * f ** 3))
    return out
def onhead(d, lift):
    d = Vector(d); return HC + d.normalized() * (surf(d) + lift)
def top_path(u, lift, start):
    sx = u * .72
    ctrl = [((sx * .85, -1, .66), .012), ((sx * .9, -.5, 1), .035 + lift), ((sx * 1.0, .3, 1), .04 + lift),
            ((sx * 1.1, 1, .3), .04 + lift), ((sx * 1.25, 1, -.4), .06 + lift), ((sx * 1.4, .9, -1.0), .18 + lift), ((sx * 1.55, .75, -1.32), .28 + lift)]
    pts = [onhead(d, l) for d, l in ctrl]
    if start > 0:  # root further back on the scalp (natural hairline density)
        pts[0] = pts[0].lerp(pts[1], start)
    return pts
def side_path(sgn, v, lift):
    yy = -.45 + v * .5
    ctrl = [((sgn * .7, yy - .05, .72), .012), ((sgn * 1, yy + .25, .3), .035 + lift), ((sgn * 1, yy + .6, -.35), .06 + lift), ((sgn * .9, yy + .8, -1.05), .2 + lift)]
    return [onhead(d, l) for d, l in ctrl]
NPT = 22
strands = []
for k in range(int(os.environ.get('NHAIR', 4200))):
    u = R(-1, 1); lift = R(0, .06) * (1 - .4 * abs(u)); start = R(0, .3) ** 2
    strands.append(catmull(top_path(u, lift, start), NPT))
# center fill so the front reads as one smooth mass
for k in range(int(os.environ.get('NCENTER', 4000))):
    u = R(-.45, .45); lift = R(.04, .1)
    pts = top_path(u, lift, R(0, .25) ** 2)
    pts[1] = pts[1] + (pts[1] - HC).normalized() * R(.01, .04)
    strands.append(catmull(pts, NPT))
# extra volume at the upper-front corners of the head
for k in range(int(os.environ.get('NCORNER', 6000))):
    u = R(.35, 1.0) * (1 if R(0, 1) > .5 else -1); lift = R(.05, .13)
    pts = top_path(u, lift, R(0, .25) ** 2)
    pts[1] = pts[1] + (pts[1] - HC).normalized() * R(.02, .06)   # puff at the front
    strands.append(catmull(pts, NPT))
for sgn in (-1, 1):
    for k in range(int(os.environ.get('NSIDE', 900))):
        strands.append(catmull(side_path(sgn, R(0, 1), R(0, .04)), NPT))
hc = bpy.data.hair_curves.new('vk_hair'); hc.add_curves([NPT] * len(strands))
flat = [c for st in strands for p in st for c in (p.x, p.y, p.z)]
hc.position_data.foreach_set('vector', flat)
HOBJ = bpy.data.objects.new('vk_hair', hc); S.collection.objects.link(HOBJ)
HOBJ.parent = HEADP; HOBJ.matrix_parent_inverse = HEADP.matrix_world.inverted()
LIBP = os.path.join(os.path.dirname(bpy.__file__) if False else '', '')
import glob
LIB = glob.glob('/usr/local/lib/python3.13/*-packages/bpy/*/datafiles/assets/nodes/procedural_hair_node_assets.blend')[0]
NG = ['Clump Hair Curves', 'Frizz Hair Curves', 'Set Hair Curve Profile', 'Smooth Hair Curves', 'Hair Curves Noise']
with bpy.data.libraries.load(LIB) as (src, dst): dst.node_groups = NG
def hmod(name, **vals):
    m = HOBJ.modifiers.new(name, 'NODES'); m.node_group = bpy.data.node_groups[name]
    for it in m.node_group.interface.items_tree:
        if getattr(it, 'in_out', '') == 'INPUT' and it.name in vals: getattr(m.properties.inputs, it.identifier).value = vals[it.name]
hmod('Hair Curves Noise', Factor=1.0, Distance=.012, Scale=8.0)
hmod('Clump Hair Curves', Factor=.6, Shape=.5, **{'Tip Spread': .01, 'Guide Distance': .045, 'Distance Threshold': .06})
hmod('Frizz Hair Curves', Factor=.15, Distance=.006)
hmod('Smooth Hair Curves', Amount=.4, Iterations=3)
hmod('Set Hair Curve Profile', Radius=.011, Shape=.3)
HM = bpy.data.materials.new('hairpro'); HM.use_nodes = True; nt = HM.node_tree
for n in list(nt.nodes):
    if n.type == 'BSDF_PRINCIPLED': nt.nodes.remove(n)
hb = nt.nodes.new('ShaderNodeBsdfHairPrincipled')
try: hb.parametrization = 'COLOR'
except Exception: pass
hb.inputs['Color'].default_value = (.012, .012, .016, 1)
for k, v in (('Roughness', .25), ('Radial Roughness', .4), ('Coat', .1)):
    if k in hb.inputs: hb.inputs[k].default_value = v
nt.links.new(hb.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
hc.materials.append(HM)

# cigarette at mouth corner
CG = empty('CG', (.2, -.6, 4.55), HEADP)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=.028, depth=.42, location=(.26, -.72, 4.53), rotation=(math.radians(78), 0, math.radians(-28)))
c1 = bpy.context.object; c1.data.materials.append(CIG); mw = c1.matrix_world.copy(); c1.parent = HEADP; c1.matrix_world = mw
bpy.ops.mesh.primitive_uv_sphere_add(radius=.03, location=(.36, -.9, 4.49))
em = bpy.context.object; em.data.materials.append(EMBER); mw = em.matrix_world.copy(); em.parent = HEADP; em.matrix_world = mw
bpy.ops.object.light_add(type='POINT', location=(.4, -.98, 4.5)); el = bpy.context.object; el.data.energy = 6; el.data.color = (1, .45, .15)
mw = el.matrix_world.copy(); el.parent = HEADP; el.matrix_world = mw

# ---------- world / lights ----------
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (.004, .008, .02, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1
def light(kind, loc, rot, energy, col, size=1):
    bpy.ops.object.light_add(type=kind, location=loc, rotation=rot); l = bpy.context.object
    l.data.energy = energy; l.data.color = col
    if kind == 'AREA': l.data.size = size
    return l
light('AREA', (-3, -6, 8), (math.radians(55), 0, math.radians(-25)), 900, (1, .93, .88), 4)
light('AREA', (5, 4, 6), (math.radians(-60), math.radians(40), 0), 2200, (.35, .6, 1), 3)
light('AREA', (-5, 4, 6), (math.radians(-60), math.radians(-40), 0), 2200, (.35, .6, 1), 3)
light('AREA', (0, 6, 3), (math.radians(-90), 0, 0), 900, (.3, .5, 1), 5)
# floor
bpy.ops.mesh.primitive_plane_add(size=60); fl = bpy.context.object
fl.data.materials.append(mat('floor', (.008, .01, .02), .45))
# backdrop glow
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 12, 8), rotation=(math.pi / 2, 0, 0)); bd = bpy.context.object
bm = bpy.data.materials.new('bd'); bm.use_nodes = True; nt = bm.node_tree
for n in list(nt.nodes):
    if n.type == 'BSDF_PRINCIPLED': nt.nodes.remove(n)
emn = nt.nodes.new('ShaderNodeEmission'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.12, .12, .12)
mp.inputs['Location'].default_value = (0, -.05, 0)
cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0, 0, 0, 1); cr.color_ramp.elements[1].color = (.12, .3, 1, 1)
nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
nt.links.new(gr.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], emn.inputs['Color'])
emn.inputs['Strength'].default_value = .6
nt.links.new(emn.outputs['Emission'], nt.nodes['Material Output'].inputs['Surface']); bd.data.materials.append(bm)

# ---------- render settings ----------
S.render.engine = os.environ.get('ENGINE', 'CYCLES')
S.cycles.samples = int(os.environ.get('SAMP', 48)); S.cycles.use_denoising = True
S.cycles.device = 'CPU'
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = 50
try:
    S.eevee.taa_render_samples = int(os.environ.get('SAMP', 32)); S.eevee.use_shadows = True
except Exception: pass
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy' if 'AgX - Punchy' in [i.identifier for i in S.view_settings.bl_rna.properties['look'].enum_items] else 'None'
# bloom via compositor glare
try:
    S.use_nodes = True; ct = S.node_tree
    rl = ct.nodes.get('Render Layers'); cp = ct.nodes.get('Composite')
    gl = ct.nodes.new('CompositorNodeGlare'); gl.glare_type = 'FOG_GLOW'
    ct.links.new(rl.outputs['Image'], gl.inputs['Image']); ct.links.new(gl.outputs['Image'], cp.inputs['Image'])
except Exception as e: print('noglare', e)

bpy.ops.object.camera_add(); CAM = bpy.context.object; S.camera = CAM; CAM.data.lens = 50
def aim(cam, loc, target):
    cam.location = loc; d = Vector(target) - Vector(loc); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def stand():
    SHL.rotation_euler = (math.radians(6), math.radians(-5), 0); SHR.rotation_euler = (math.radians(6), math.radians(5), 0)
    for s in (-1, 1): bpy.data.objects[f'EL{s}'].rotation_euler = (math.radians(-24), math.radians(12 * s), 0)
    HEADP.rotation_euler = (math.radians(-4), 0, math.radians(-6))
HEADP.scale = (1.14, 1.14, 1.14)
stand()
bpy.ops.wm.save_as_mainfile(filepath=D + '/viktor.blend')

if 'stills' in sys.argv:
    shots = {'front': ((0, -13, 3.4), (0, 0, 3.2), 40), '34': ((-7.5, -10, 4.2), (0, 0, 3.4), 45), 'face': ((1.3, -6.6, 5.4), (0, 0, 5.05), 58)}
    for k, (loc, tg, lens) in shots.items():
        if os.environ.get('SHOTS') and k not in os.environ['SHOTS']: continue
        aim(CAM, loc, tg); CAM.data.lens = lens; S.render.filepath = D + f'/s_{k}.png'; bpy.ops.render.render(write_still=True)
