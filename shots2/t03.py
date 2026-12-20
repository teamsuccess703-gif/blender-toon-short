# Short test - t03 (6.0-10.0 s): HERO stops and flexes (double biceps), cuffs shine; the STRONGMAN behind,
# still holding his barbell, loses his grin. Low orbiting camera, punch-in + shake on the flex.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import sky as SKY, stadium as ST, hero as H, rival as R, props as P
import a_util as A

SHORT = [0.0, 3.5, 6.0, 10.0]
S = begin(3, cuts=SHORT, tag="t03")
SKY.build_sky()
ST.build_stadium(scoreboard=None, grass_center=(1.5, 1.0, 0.0), grass_radius=(2.0, 8.0))

HX, HY = 1.5, 0.0
h = H.build_hero(location=(HX, HY, 0.0), rotation_z=0.0)
FL = 22                                   # flex hits (24-fps frame)
H.pose_preset(h, "rest"); H.key_pose(h, 1); H.key_pose(h, FL - 8)
H.pose_preset(h, "flex"); H.key_pose(h, FL); H.key_pose(h, S.n24)
H.fist(h, "L", 0.3, frame=FL - 8); H.fist(h, "R", 0.3, frame=FL - 8)
H.fist(h, "L", 1.0, frame=FL); H.fist(h, "R", 1.0, frame=FL)
H.set_expression(h, "neutral", frame=1)
H.set_expression(h, "angry", frame=FL - 4)
H.set_blink(h, 0.0, frame=60); H.set_blink(h, 1.0, frame=62); H.set_blink(h, 0.0, frame=64)

# strongman in the background, barbell at the chest: grin -> smirk (impressed) after the flex
d = R.build_rival(location=(-1.6, 5.5, 0.0), rotation_z=math.radians(-20))
A.gold_wraps(d)
R.set_expression(d, "grin", frame=1)
R.set_expression(d, "smirk", frame=FL + 14)
c, r = R.pose_hold_barbell(d["rig"], height=1.50)
P.build_barbell(location=c, rotation=r, plates=4, plate_radius=0.25)


def pos(u, f):
    a = math.radians(lerp(-28.0, 22.0, ease(u)))
    dist = lerp(3.6, 2.7, ease_out(max(0.0, (f - FL + 2) / 10.0)))
    p = Vector((HX + math.sin(a) * dist, HY - math.cos(a) * dist, 0.42))
    if f >= FL:
        p += shake(f, 0.04 * math.exp(-(f - FL) / 4.0), seed=7.0)
    return p


cam = make_camera()
key_camera(cam, pos, lambda u, f: Vector((HX - 0.6, HY + 1.0, 1.55)), lambda u, f: 22.0, fstop=4.0,
           focus_fn=lambda u, f: (Vector((HX, HY, 1.2)) - pos(u, f)).length)
finish(cam, mood="sunny", mood_kw=dict(sun_dir=(-0.3, 0.7, 0.65)), comp=dict(rays=0.4, glow=0.25))
