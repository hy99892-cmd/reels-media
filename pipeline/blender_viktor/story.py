"""AURA test reel: Viktor walks down a dark street, bystanders bow, his aura flares."""
import bpy, math, os, random
from mathutils import Vector
random.seed(3)
D = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=D + '/viktor.blend')
S = bpy.context.scene; O = bpy.data.objects
FPS = int(os.environ.get('FPS', 15)); DUR = float(os.environ.get('DUR', 16)); NF = int(DUR * FPS)
S.render.fps = FPS; S.frame_start, S.frame_end = 1, NF
S.eevee.taa_render_samples = int(os.environ.get('SAMP', 6))
S.render.resolution_percentage = int(os.environ.get('PCT', 50))
for o in O:
    if o.type == 'LIGHT' and o.data.type == 'POINT': o.data.use_shadow = False
try:
    S.eevee.shadow_ray_count = 1; S.eevee.shadow_step_count = 2; S.eevee.use_raytracing = False
except Exception as e: print('eev', e)
ROOT, HIP, CHEST, HEADP = O['ROOT'], O['HIP'], O['CHEST'], O['HEADP']
LGL, LGR, KNL, KNR, SHL, SHR = O['LGL'], O['LGR'], O['KNL'], O['KNR'], O['SHL'], O['SHR']
CAM = S.camera

def mat(name, col, rough=.6, emis=None, estr=0, alpha=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = estr
    if alpha is not None: b.inputs['Alpha'].default_value = alpha
    return m

# ---------- set: wet dark street with lamp posts ----------
fl = O.get('Plane')
for o in list(O):
    if o.type == 'MESH' and o.name.startswith('Plane') and o.dimensions.x > 50:
        o.data.materials.clear(); o.data.materials.append(mat('wet', (.006, .008, .014), .12))
STONE = mat('stone', (.02, .022, .03), .7)
for s in (-1, 1):
    bpy.ops.mesh.primitive_cube_add(location=(s * 9, -5, 6)); w = bpy.context.object; w.scale = (2, 40, 6); w.data.materials.append(STONE)
    for k in range(6):  # lit windows
        bpy.ops.mesh.primitive_plane_add(size=1, location=(s * 6.98, 8 - k * 6, 4 + (k % 2) * 3), rotation=(math.pi / 2, 0, math.pi / 2))
        win = bpy.context.object; win.scale = (1.2, 1.6, 1); win.data.materials.append(mat('win', (.1, .1, .1), .5, (1, .7, .4), 3 if k % 3 else 0))
LAMPM = mat('lampglow', (1, 1, 1), .3, (.6, .8, 1), 25)
for y in (8, 0, -8, -16):
    for s in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.08, depth=7, location=(s * 5.2, y, 3.5)); bpy.context.object.data.materials.append(STONE)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.28, location=(s * 5.2, y, 7.1)); bpy.context.object.data.materials.append(LAMPM)
# studio rim/key lights follow Viktor, softer
for o in list(O):
    if o.type == 'LIGHT' and o.data.type == 'AREA':
        mw = o.matrix_world.copy(); o.parent = ROOT; o.matrix_world = mw; o.data.energy *= .55
# drop the studio backdrop glow (scene now has a street)
for o in list(O):
    if o.type == 'MESH' and o.location.y > 11 and o.dimensions.x > 20: o.hide_render = True

# ---------- bystanders: blocky NPCs in grey that bow as he passes ----------
NPCM = [mat('npc%d' % i, c, .9) for i, c in enumerate([(.025, .025, .03), (.035, .03, .028), (.02, .022, .03), (.03, .03, .03)])]
SKN = mat('npcskin', (.25, .18, .14), .7)
NPCS = []
for k, y in enumerate([7, 3.5, 0, -3.5, -7]):
    for s in (-1, 1):
        x = s * (2.9 + random.uniform(-.2, .3))
        piv = bpy.data.objects.new('npc', None); S.collection.objects.link(piv); piv.location = (x, y + random.uniform(-.4, .4), 2.0)
        m = random.choice(NPCM); parts = []
        for (sz, loc, mm) in [((1.8, .9, 2), (0, 0, 1.05), m), ((1, 1, 1), (0, 0, 2.6), SKN), ((.75, .8, 2), (-.5, 0, -1.0), m), ((.75, .8, 2), (.5, 0, -1.0), m),
                              ((.7, .8, 1.9), (-1.25, 0, 1.0), m), ((.7, .8, 1.9), (1.25, 0, 1.0), m)]:
            bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0)); p = bpy.context.object; p.scale = (sz[0] / 2, sz[1] / 2, sz[2] / 2)
            bv = p.modifiers.new('b', 'BEVEL'); bv.width = .1; bv.segments = 3; p.data.materials.append(mm)
            p.parent = piv; p.location = loc
        piv.rotation_euler = (0, 0, -s * math.pi / 2)  # face the street
        NPCS.append(piv)

# ---------- aura: billboard glow + rising sparks + blue lights ----------
def glow_mat():
    m = bpy.data.materials.new('aura'); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type == 'BSDF_PRINCIPLED': nt.nodes.remove(n)
    tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2, 2, 1); mp.inputs['Location'].default_value = (-1, -1, 0)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 6
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY'
    pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.4
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (.12, .4, 1, 1)
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader')
    val = nt.nodes.new('ShaderNodeValue'); val.name = 'AURA_STR'; val.outputs[0].default_value = 0
    m2 = nt.nodes.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
    nt.links.new(tc.outputs['UV'], nz.inputs['Vector'])
    nt.links.new(gr.outputs['Fac'], pw.inputs[0]); nt.links.new(pw.outputs[0], mx.inputs[0]); nt.links.new(nz.outputs['Fac'], mx.inputs[1])
    nt.links.new(mx.outputs[0], m2.inputs[0]); nt.links.new(val.outputs[0], m2.inputs[1])
    nt.links.new(m2.outputs[0], mix.inputs['Fac']); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    em.inputs['Strength'].default_value = 5
    nt.links.new(mix.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    m.surface_render_method = 'BLENDED'
    return m
AM = glow_mat(); AV = AM.node_tree.nodes['AURA_STR'].outputs[0]
bpy.ops.mesh.primitive_plane_add(size=1); AUR = bpy.context.object; AUR.scale = (6.5, 9, 1); AUR.data.materials.append(AM)
tc = AUR.constraints.new('TRACK_TO'); tc.target = CAM; tc.track_axis = 'TRACK_Z'; tc.up_axis = 'UP_Y'
SPARKM = mat('spark', (.5, .8, 1), .3, (.4, .75, 1), 40)
SPARKS = []
for i in range(28):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.035, segments=8, ring_count=6); sp = bpy.context.object; sp.data.materials.append(SPARKM)
    SPARKS.append((sp, random.uniform(0, 6.28), random.uniform(1.4, 2.4), random.uniform(.6, 1.4), random.uniform(0, 1)))
AL = []
for s in (-1, 1):
    bpy.ops.object.light_add(type='POINT'); l = bpy.context.object; l.data.color = (.3, .6, 1); l.data.shadow_soft_size = 1; l.data.use_shadow = False; AL.append((l, s))

# ---------- animation ----------
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def aim(loc, tgt):
    CAM.location = loc; CAM.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
step, speed = 1.15, 1.45
T_STOP = 12.5
cig = [o for o in O if o.name.startswith('Sphere') and o.parent == HEADP and o.dimensions.x < .1]
for f in range(1, NF + 1):
    t = (f - 1) / FPS
    tw = min(t, T_STOP) + max(0, t - T_STOP) * 0  # walk time
    walking = t < T_STOP
    ph = tw / step * math.pi; sw = math.sin(ph) if walking else 0
    stopk = 1 - ease((t - T_STOP) / .6) if t > T_STOP else 1
    y = 11 - speed * tw
    ROOT.location = (0, y, 0)
    HIP.location.z = 2.05 + (.06 * abs(math.cos(ph)) - .03) * stopk
    HIP.rotation_euler = (0, 0, .05 * sw * stopk)
    CHEST.rotation_euler = (math.radians(-3), .02 * sw, -.08 * sw * stopk)
    LGL.rotation_euler = (.42 * sw * stopk, 0, 0); LGR.rotation_euler = (-.42 * sw * stopk, 0, 0)
    KNL.rotation_euler = (-max(0, -math.sin(ph + .9)) * .7 * stopk, 0, 0); KNR.rotation_euler = (-max(0, math.sin(ph + .9)) * .7 * stopk, 0, 0)
    SHL.rotation_euler = (math.radians(6) - .04 * sw, math.radians(-5), 0); SHR.rotation_euler = (math.radians(6) + .04 * sw, math.radians(5), 0)
    look = -.25 * ease((t - 13.2) / .8) if t > 13 else 0  # final: head turns slightly to camera
    HEADP.rotation_euler = (math.radians(-7) + (.05 * ease((t - 13.2) / .8) if t > 13 else 0), 0, math.radians(-6) + .03 * sw + look)
    for o in (ROOT, HIP, CHEST, LGL, LGR, KNL, KNR, SHL, SHR, HEADP):
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    # bystanders bow when he comes close
    for n in NPCS:
        d = n.location.y - y
        k = ease((2.6 - abs(d)) / 1.6) if d > -1.5 else 1
        k = max(k, 1 if d > 1 and False else 0)
        if d < 0: k = 1  # once passed, keep the bow
        n.rotation_euler.x = 0
        n.rotation_euler.y = 0
        # bow forward toward the street: tilt around local x after facing
        n.rotation_euler = (0, 0, n.rotation_euler.z)
        n.delta_rotation_euler = (0, -0.45 * k * (1 if n.location.x < 0 else -1), 0)
        n.keyframe_insert('delta_rotation_euler', frame=f)
    # aura strength: low glow, swells in shot C, peak at the end
    a = .15 + .85 * ease((t - 8) / 3) + .3 * ease((t - 12.5) / 1)
    a *= 1 + .08 * math.sin(t * 9)
    AV.default_value = a; AV.keyframe_insert('default_value', frame=f)
    AUR.location = (0, y + 1.0, 3.4); AUR.keyframe_insert('location', frame=f)
    for l, s in AL:
        l.location = (s * 1.6, y + .6, 3.5); l.data.energy = 150 + 1800 * a
        l.keyframe_insert('location', frame=f); l.data.keyframe_insert('energy', frame=f)
    for sp, a0, r, v, off in SPARKS:
        h = ((t * v + off * 6) % 6)
        sp.location = (math.cos(a0 + t * .6) * r, y + math.sin(a0 + t * .6) * r * .6, .3 + h)
        sc = min(1, a * 1.3) * (1 - h / 6)
        sp.scale = (sc, sc, sc)
        sp.keyframe_insert('location', frame=f); sp.keyframe_insert('scale', frame=f)
    # ---- camera shots ----
    if t < 5:      # A: low front, slow pull back
        u = t / 5; aim((1.4 - .8 * u, y - 9.5 - 1.5 * u, 1.3), (0, y, 3.9)); CAM.data.lens = 34
    elif t < 8:    # B: face close-up tracking
        u = (t - 5) / 3; aim((.9 - .4 * u, y - 3.6, 5.0), (0, y, 4.85)); CAM.data.lens = 55
    elif t < 12.5: # C: orbit around him as the aura rises
        u = (t - 8) / 4.5; ang = -1.2 + 1.9 * u
        aim((math.sin(ang) * 7.5, y - math.cos(ang) * 7.5, 2.4 + .8 * u), (0, y, 3.6)); CAM.data.lens = 32
    else:          # D: hero shot, low and wide, slow push in
        u = (t - 12.5) / 3.5; aim((0, y - 11 + 2.2 * ease(u), 1.0), (0, y, 4.0)); CAM.data.lens = 30
    CAM.keyframe_insert('location', frame=f); CAM.keyframe_insert('rotation_euler', frame=f); CAM.data.keyframe_insert('lens', frame=f)

for o in list(O):
    if o.animation_data and o.animation_data.action:
        for fc in getattr(o.animation_data.action, 'fcurves', []):
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
S.render.image_settings.file_format = 'PNG'
S.render.filepath = D + '/sframes/f_'
import sys
if 'one' in sys.argv:
    for fr in [int(x) for x in os.environ.get('FRAMES', '30').split(',')]:
        S.frame_set(fr); S.render.filepath = D + f'/sframes/test_{fr:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    S.frame_start = int(os.environ.get('A', 1)); S.frame_end = int(os.environ.get('B', NF))
    bpy.ops.render.render(animation=True)
