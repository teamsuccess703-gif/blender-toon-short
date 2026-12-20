# Short test - t02 (3.5-6.0 s): HERO trudges toward the camera with the 1000 LB cuffs, angry.
# Ground-level camera tracks backwards; every heavy step shakes the frame.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import sky as SKY, stadium as ST, hero as H

SHORT = [0.0, 3.5, 6.0, 10.0]
S = begin(2, cuts=SHORT, tag="t02")
SKY.build_sky()
ST.build_stadium(scoreboard=None, grass_center=(2.5, 1.0, 0.0), grass_radius=(2.0, 8.0))

HX, HY, SPD = 2.5, 4.0, 0.55
h = H.build_hero(location=(HX, HY, 0.0), rotation_z=0.0)
H.set_expression(h, "angry", frame=1)
H.fist(h, "L", 0.8, frame=1); H.fist(h, "R", 0.8, frame=1)
cyc = H.walk_cycle(h, 1, S.n24, speed=SPD, direction=(0, -1), heavy=True) or 26
H.set_blink(h, 0.0, frame=30); H.set_blink(h, 1.0, frame=32); H.set_blink(h, 0.0, frame=34)
step = max(4, int(round(cyc / 2.0)))


def hy(f):
    return HY - SPD * (f - 1) / 24.0


def pos(u, f):
    p = Vector((HX + 0.35, hy(f) - 2.3 + 0.5 * ease(u), 0.55))
    k = (f - 1) % step
    return p + shake(f, 0.022 * math.exp(-k / 2.5), seed=3.0)


cam = make_camera()
key_camera(cam, pos, lambda u, f: Vector((HX, hy(f), 1.05)), lambda u, f: 20.0, fstop=4.0,
           focus_fn=lambda u, f: (Vector((HX, hy(f), 0.9)) - pos(u, f)).length)
finish(cam, mood="sunny", mood_kw=dict(sun_dir=(0.4, 0.6, 0.7)))
