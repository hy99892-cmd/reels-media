import bpy, math, sys, os
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=D + '/viktor.blend')
S = bpy.context.scene; O = bpy.data.objects
FPS = 24; S.render.fps = FPS
DUR = float(os.environ.get('DUR', 6)); NF = int(DUR * FPS)
S.frame_start, S.frame_end = 1, NF
S.eevee.taa_render_samples = int(os.environ.get('SAMP', 8))
S.render.resolution_percentage = int(os.environ.get('PCT', 50))
ROOT, HIP, CHEST, HEADP = O['ROOT'], O['HIP'], O['CHEST'], O['HEADP']
LGL, LGR, KNL, KNR, SHL, SHR = O['LGL'], O['LGR'], O['KNL'], O['KNR'], O['SHL'], O['SHR']
CAM = S.camera
step = 1.1  # seconds per step (slow, heavy walk)
speed = 1.55  # units per second
def aim(loc, tgt):
    CAM.location = loc; CAM.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
for f in range(1, NF + 1):
    t = (f - 1) / FPS; ph = t / step * math.pi  # one step per pi
    sw = math.sin(ph)
    y = 6 - speed * t  # walks toward the camera (-y)
    ROOT.location = (0, y, 0)
    HIP.location.z = 2.05 + .06 * abs(math.cos(ph)) - .03
    HIP.rotation_euler = (0, 0, .05 * sw)
    CHEST.rotation_euler = (math.radians(-3), .02 * sw, -.08 * sw)
    LGL.rotation_euler = (.42 * sw, 0, 0); LGR.rotation_euler = (-.42 * sw, 0, 0)
    KNL.rotation_euler = (-max(0, -math.sin(ph + .9)) * .7, 0, 0); KNR.rotation_euler = (-max(0, math.sin(ph + .9)) * .7, 0, 0)
    SHL.rotation_euler = (math.radians(6) - .04 * sw, math.radians(-5), 0); SHR.rotation_euler = (math.radians(6) + .04 * sw, math.radians(5), 0)
    HEADP.rotation_euler = (math.radians(-6), 0, math.radians(-6) + .03 * sw)
    for o in (ROOT, HIP, CHEST, LGL, LGR, KNL, KNR, SHL, SHR, HEADP):
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    # camera: low angle, slowly pulling back while orbiting a little
    cz = 1.6 + .6 * t / DUR
    aim((2.2 - 3.5 * t / DUR, y - 12.5 + .5 * t, cz), (0, y, 3.6 - .3 * t / DUR))
    CAM.keyframe_insert('location', frame=f); CAM.keyframe_insert('rotation_euler', frame=f)
CAM.data.lens = 36
# move floor/backdrop are static; fine
S.render.image_settings.file_format = 'PNG'
S.render.filepath = D + '/frames/f_'
if 'one' in sys.argv:
    S.frame_set(int(NF / 2)); S.render.filepath = D + '/frames/test.png'; bpy.ops.render.render(write_still=True)
else:
    a = int(os.environ.get('A', 1)); b = int(os.environ.get('B', NF))
    S.frame_start, S.frame_end = a, b
    bpy.ops.render.render(animation=True)
