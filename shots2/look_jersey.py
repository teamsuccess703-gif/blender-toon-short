# Look-dev turnaround of the new hero style (spiky hair, #10 jersey, shorts, high socks).
# Stills at 60-fps frames 5 (front), 30 (3/4), 55 (back):  ... --python shots2\look_jersey.py -- still 5,30,55 preview
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import sky as SKY, stadium as ST, hero as H

S = begin(1, cuts=[0.0, 1.0], tag="look_jersey")
SKY.build_sky()
ST.build_stadium(scoreboard=None, grass_center=(0.0, -1.0, 0.0), grass_radius=(1.0, 3.0))
h = H.build_hero(location=(0.0, 0.0, 0.0), rotation_z=0.0, style="jersey", number="10", cuffs=False)
H.set_expression(h, "angry", frame=1)
H.fist(h, "L", 0.7, frame=1); H.fist(h, "R", 0.7, frame=1)

VIEWS = [(0.0, 3.9), (-40.0, 3.9), (180.0, 3.9)]      # (azimuth deg around the hero, distance)


def view(f):
    return VIEWS[0] if f <= 8 else VIEWS[1] if f <= 16 else VIEWS[2]


def pos(u, f):
    a, d = view(f)
    a = math.radians(a)
    return Vector((math.sin(a) * d, -math.cos(a) * d, 1.05))


cam = make_camera()
key_camera(cam, pos, lambda u, f: Vector((0, 0, 1.0)), lambda u, f: 35.0)
for fc in (cam.animation_data.action.layers[0].strips[0].channelbags[0].fcurves
           if hasattr(cam.animation_data.action, "layers") else cam.animation_data.action.fcurves):
    for k in fc.keyframe_points:
        k.interpolation = "CONSTANT"
finish(cam, mood="sunny", mood_kw=dict(sun_dir=(-0.4, -0.6, 0.7)))
