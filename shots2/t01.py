# Short test "Et si tu portais 1000 livres ?" - t01 (0.0-3.5 s): STRONGMAN grins and presses the barbell
# overhead. Low ground camera pushes in, small shake at lock-out. Vertical 1080x1920 (TOON_RES).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import sky as SKY, stadium as ST, rival as R, props as P
import a_util as A

SHORT = [0.0, 3.5, 6.0, 10.0]
S = begin(1, cuts=SHORT, tag="t01")
SKY.build_sky()
ST.build_stadium(scoreboard=None, grass_center=(0.0, -2.0, 0.0), grass_radius=(2.0, 8.0))

d = R.build_rival(location=(0.0, 0.0, 0.0), rotation_z=math.radians(8))
A.gold_wraps(d)
R.set_expression(d, "grin")
bar = P.build_barbell(location=(0, 0, 0), plates=4, plate_radius=0.25)
rig = d["rig"]
F0, F1 = 18, 58                      # press starts / locks out (24-fps frames)
for f in range(1, S.n24 + 1):
    t = (f - F0) / float(F1 - F0)
    t = max(0.0, min(1.0, t)) + 0.015 * math.sin(f / 3.0) * (1 if f > F1 else 0)   # slight hold tremble
    loc, rot = R.pose_overhead_press(rig, max(0.0, min(1.0, t)))
    R.key_pose(rig, f)
    bar.location, bar.rotation_euler = loc, rot
    bar.keyframe_insert("location", frame=f); bar.keyframe_insert("rotation_euler", frame=f)


def pos(u, f):
    p = Vector((0.9, -4.6, 0.35)).lerp(Vector((0.55, -3.1, 0.45)), ease(u))
    if f > F1:
        p += shake(f, 0.03 * math.exp(-(f - F1) / 5.0))
    return p


def tgt(u, f):
    return Vector((0.0, 0.0, 1.55)).lerp(Vector((0.0, 0.0, 2.05)), ease(u))


cam = make_camera()
key_camera(cam, pos, tgt, lambda u, f: 22.0, fstop=5.6,
           focus_fn=lambda u, f: (Vector((0, 0, 1.6)) - pos(u, f)).length)
finish(cam, mood="sunny", mood_kw=dict(sun_dir=(-0.4, 0.6, 0.7)), comp=dict(rays=0.45))
