# ep03.py - Episode 3 "Et si tu affrontais le plus grand athlete du monde dans 10 epreuves ?" (8 min, 16:9).
# Plan: tools/EP03_PLAN.md. Each shot file shots2\eNN.py is a stub:  import ep03; ep03.run(NN)
# Lot 1 = intro + sprint (e01-e20, 0:00-1:15).  Run like any shot:  ... --python shots2\e04.py -- still - preview
# World layout: field/grass around the origin; track back straight y 6..9 along +X (x -40..30).
# Hero = jersey style (#10), faces -Y at rot 0; rot +90 deg faces +X, -90 faces -X.  Same for the rival.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import sky as SKY, stadium as ST, hero as H, rival as R, props as P, people as PPL
import a_util as A

# Timeline driven by the French voiceover (out/ep03_vo_sentences.json): (shot, start s, end s) in edit order.
TIMELINE = [("e03", 0.00, 5.69), ("e02", 5.69, 12.84), ("e01", 12.84, 17.01), ("e07", 17.01, 23.75),
            ("e21", 23.75, 30.52), ("e22", 30.52, 36.12), ("e04", 36.12, 38.42), ("e05", 38.42, 40.86),
            ("e06", 40.86, 44.05), ("e08", 44.05, 48.11), ("e09", 48.11, 54.70), ("e24", 54.70, 62.83),
            ("e25", 62.83, 69.48), ("e10", 69.48, 74.64), ("e11", 74.64, 76.60), ("e12", 76.60, 80.95),
            ("e26", 80.95, 89.06), ("e13", 89.06, 91.95), ("e14", 91.95, 96.59), ("e15", 96.59, 99.66),
            ("e17", 99.66, 102.60), ("e19", 102.60, 104.26)]
SPARE = {"e16": 5.0, "e18": 5.0, "e20": 4.0}          # written for lot 1, kept for later lots
# Lot 2 (1:44-3:27): weightlifting, javelin, locker room, pull-ups.  Shots f01..f18 are defined in ep03_lot2.py.
TIMELINE2 = [("f01", 104.26, 111.69), ("f02", 111.69, 118.27), ("f03", 118.27, 125.79), ("f04", 125.79, 131.78),
             ("f05", 131.78, 133.49), ("f06", 133.49, 138.50), ("f07", 138.50, 144.82), ("f08", 144.82, 149.19),
             ("f09", 149.19, 151.00), ("f10", 151.00, 153.44), ("f11", 153.44, 159.26), ("f12", 159.26, 169.44),
             ("f13", 169.44, 177.38), ("f14", 177.38, 185.96), ("f15", 185.96, 194.36), ("f16", 194.36, 200.49),
             ("f17", 200.49, 205.39), ("f18", 205.39, 206.98)]
# Lot 3 (3:27-5:26): high jump, arm wrestling, endurance in the rain, shot put, hurdles.  Shots g01..g24 (ep03_lot3.py).
TIMELINE3 = [("g01", 206.98, 213.67), ("g02", 213.67, 217.88), ("g03", 217.88, 222.90), ("g04", 222.90, 224.58),
             ("g05", 224.58, 226.67), ("g06", 226.67, 231.90), ("g07", 231.90, 239.48), ("g08", 239.48, 245.38),
             ("g09", 245.38, 249.75), ("g10", 249.75, 255.50), ("g11", 255.50, 264.51), ("g12", 264.51, 273.27),
             ("g13", 273.27, 278.76), ("g14", 278.76, 284.05), ("g15", 284.05, 285.83), ("g16", 285.83, 292.71),
             ("g17", 292.71, 296.09), ("g18", 296.09, 303.27), ("g19", 303.27, 305.23), ("g20", 305.23, 310.48),
             ("g21", 310.48, 314.93), ("g22", 314.93, 321.26), ("g23", 321.26, 323.06), ("g24", 323.06, 326.48)]
# Lot 4 (5:26-end): the 400 m final at sunset, the fall, the hand, the photo-finish, the ending.  h01..h24 (ep03_lot4.py).
TIMELINE4 = [("h01", 326.48, 331.95), ("h02", 331.95, 334.21), ("h03", 334.21, 340.68), ("h04", 340.68, 344.64),
             ("h05", 344.64, 347.40), ("h06", 347.40, 352.27), ("h07", 352.27, 356.77), ("h08", 356.77, 362.95),
             ("h09", 362.95, 365.07), ("h10", 365.07, 367.98), ("h11", 367.98, 371.27), ("h12", 371.27, 375.52),
             ("h13", 375.52, 379.03), ("h14", 379.03, 381.62), ("h15", 381.62, 385.79), ("h16", 385.79, 391.67),
             ("h17", 391.67, 393.46), ("h18", 393.46, 399.41), ("h19", 399.41, 405.28), ("h20", 405.28, 413.55),
             ("h21", 413.55, 417.16), ("h22", 417.16, 424.55), ("h23", 424.55, 430.70), ("h24", 430.70, 436.00)]
EP_T = {k: (a, b) for k, a, b in TIMELINE + TIMELINE2 + TIMELINE3 + TIMELINE4}
D90 = math.radians(90)
LANE_H, LANE_R, START_X = 7.0, 8.1, -30.0


# ---------------------------------------------------------------- building blocks
def setup(n, grass=(0.0, -1.0), scoreboard=None, variant=None, crowd=None):
    tag = n if isinstance(n, str) else "e%02d" % n
    t0, t1 = EP_T.get(tag, (0.0, SPARE.get(tag, 4.0)))
    S = begin(1, cuts=[t0, t1], tag=tag)
    if variant == "indoor":
        return S
    SKY.build_sky()
    kw = dict(scoreboard=scoreboard, grass_center=(grass[0], grass[1], 0.0), grass_radius=(2.0, 8.0))
    if variant:
        kw = dict(detail=0.0, variant=variant, scoreboard=scoreboard)
    if crowd:
        kw["crowd"] = crowd
    ST.build_stadium(**kw)
    return S


def hero(loc, rot=0.0, expr="angry", postit=False):
    h = H.build_hero(location=(loc[0], loc[1], 0.0), rotation_z=rot, style="jersey", number="10", cuffs=False)
    H.set_expression(h, expr, frame=1)
    if postit:
        add_postit(h, appear=postit if isinstance(postit, int) and not isinstance(postit, bool) else None)
    return h


def add_postit(h, appear=None):
    """Nadia's yellow post-it 'Le torse. Pas les cheveux.' on the jersey (planted detail), riding the chest."""
    import bmesh
    jer = h["clothes"]["tank"]
    rig = h["rig"]
    bpy.context.view_layer.update()
    inv = h["root"].matrix_world.inverted()
    # build in the hero's rest space (root at its location: work in world, root rotation applied)
    M = h["root"].matrix_world
    o_loc, d_loc = Vector((0.085, -1.0, 0.95)), Vector((0, 1.0, 0))
    hit, loc, nrm, idx = jer.ray_cast(o_loc, d_loc)
    y = loc.y - 0.012 if hit else -0.2
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=6, y_segments=6, size=0.038)
    me = bpy.data.meshes.new("Hero_PostIt")
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("Hero_PostIt", me)
    h["collection"].objects.link(ob)
    mat = T.toon("Hero_PostIt", "#ffe45c", rim=False)
    ink = bpy.data.materials.get("Hero_FaceInk")
    T.finish(ob, "Hero_PostIt", mat, M @ Vector((0.085, y, 0.95)), (math.radians(90), math.radians(-6), h["root"].rotation_euler.z),
             0.0025, True, 0, None)
    sw = ob.modifiers.new("Wrap", "SHRINKWRAP")
    sw.target, sw.wrap_method, sw.wrap_mode, sw.offset = jer, "NEAREST_SURFACEPOINT", "OUTSIDE_SURFACE", 0.004
    ob.modifiers.move(ob.modifiers.find("Wrap"), 0)
    for k, (dz, w) in enumerate(((0.012, 0.05), (-0.006, 0.04), (-0.022, 0.045))):     # scribbled lines
        ln = bpy.data.objects.new("Hero_PostItLine%d" % k, bpy.data.meshes.new("pl"))
        bm = bmesh.new()
        bmesh.ops.create_grid(bm, x_segments=4, y_segments=1, size=0.5)
        bmesh.ops.scale(bm, vec=(w, 0.004, 1), verts=bm.verts)
        bm.to_mesh(ln.data); bm.free()
        h["collection"].objects.link(ln)
        ln.data.materials.append(ink)
        ln.parent = ob
        ln.location = (-0.004, dz, 0.0012)
        ln.visible_shadow = False
    bone_parent_keep(ob, rig, "chest")
    if appear:
        for o in [ob] + list(ob.children):
            o.hide_render = True; o.keyframe_insert("hide_render", frame=1)
            o.hide_render = False; o.keyframe_insert("hide_render", frame=appear)
    return ob


def bone_parent_keep(ob, rig, bone):
    H.bone_parent(ob, rig, bone)


def rival(loc, rot=0.0, expr="grin"):
    d = R.build_rival(location=(loc[0], loc[1], 0.0), rotation_z=rot)
    A.gold_wraps(d)
    R.set_expression(d, expr)
    return d


RUN_H = dict(heavy=False, duty=0.36, lift=0.09, lean=14.0, arm_swing=40.0, arm_lag=0.04, elbow=75.0, elbow_extra=20.0,
             hip_twist=7.0, chest_twist=9.0, head_comp=0.8)
RUN_R = dict(duty=0.38, lift=0.12, lean=12.0, arm_swing=36.0, arm_lag=0.04, elbow=70.0, elbow_extra=18.0,
             hip_twist=6.0, chest_twist=8.0, head_comp=0.8)


def run_hero(h, f0, f1, speed=4.5, direction=(1, 0), stride=None):
    return H.walk_cycle(h, f0, f1, speed=speed, direction=direction, stride=stride or 1.45, **RUN_H)


def run_rival(d, f0, f1, speed=4.5, direction=(1, 0), stride=None):
    return R.walk_cycle(d, f0, f1, speed=speed, direction=direction, stride=stride or 2.2, **RUN_R)


def breathe(rig, bone, f0, f1, amp=0.03, rate=6.0, step=2):
    for f in range(f0, f1 + 1, step):
        pb = rig.pose.bones[bone]
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion((1, 0, 0), amp * math.sin(f / rate))
        pb.keyframe_insert("rotation_quaternion", frame=f)


def head_of(obj_rig, bone="head"):
    bpy.context.view_layer.update()
    return obj_rig.matrix_world @ obj_rig.pose.bones[bone].head


def flat_line(name, x, y0, y1, w=0.08):
    A.flat_box(name, (x, (y0 + y1) / 2, 0.03), (w, y1 - y0, 0.012), "#f4f2ea", outline=0.0)


def shoot(pos, tgt, lens, fstop=None, focus=None, roll=None, mood="sunny", comp=None, mood_kw=None,
          reflections=False):
    cam = make_camera()
    lf = lens if callable(lens) else (lambda u, f, L=lens: L)
    key_camera(cam, pos, tgt, lf, fstop=fstop, focus_fn=focus, roll_fn=roll)
    finish(cam, mood=mood, comp=comp, mood_kw=mood_kw, reflections=reflections)


# ---------------------------------------------------------------- shots
def e01():   # 0-4 aerial of the packed stadium, slow descending push
    S = setup(1, variant="aerial")
    shoot(lambda u, f: Vector((-48, -78, 34)).lerp(Vector((-38, -66, 24)), ease(u)),
          lambda u, f: Vector((0, -19, 0)).lerp(Vector((-4, -6, 2)), ease(u)), lambda u, f: lerp(22, 26, u),
          comp=dict(haze=0.3, haze_start=40.0, haze_end=260.0))


def e02():   # 4-8 the strongman walks in toward a low camera, grinning
    S = setup(2)
    d = rival((0.0, 4.0), 0.0)
    R.walk_cycle(d, 1, S.n24, speed=1.15, direction=(0, -1))
    ry = lambda f: 4.0 - 1.15 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((0.7, ry(f) - 3.6 + 0.6 * u, 0.32)) + shake(f, 0.006),
          lambda u, f: Vector((0.0, ry(f), 1.75)), 20.0, fstop=4.0,
          focus=lambda u, f: 3.4)


def e03():   # 8-11 the hero walks in (from behind, low); the strongman waits ahead, looking huge
    S = setup(3)
    d = rival((2.4, -1.0), -D90)
    R.pose_stand(d["rig"])
    h = hero((-6.0, -1.0), D90)
    H.walk_cycle(h, 1, S.n24, speed=0.95, direction=(1, 0), heavy=False)
    hx = lambda f: -6.0 + 0.95 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((hx(f) - 3.2, -1.6, 0.75)),
          lambda u, f: Vector((hx(f) + 4.0, -0.9, 1.3)), 24.0, fstop=5.6, focus=lambda u, f: 3.3)


def e04():   # 11-15 face-off in profile: tiny hero vs giant, low dolly
    S = setup(4)
    h = hero((0.0, -1.0), D90)
    d = rival((1.35, -1.0), -D90)
    R.pose_stand(d["rig"])
    H.fist(h, "L", 0.9, frame=1); H.fist(h, "R", 0.9, frame=1)
    breathe(h["rig"], "chest", 1, S.n24)
    shoot(lambda u, f: Vector((0.62, -4.6, 0.55)).lerp(Vector((0.62, -3.7, 0.7)), ease(u)),
          lambda u, f: Vector((0.62, -1.0, 1.45)), 26.0, fstop=4.0, focus=lambda u, f: 3.2)


def e05():   # 15-18 strongman close-up from the hero's eye line, grinning down
    S = setup(5)
    h = hero((0.0, -1.0), D90)
    d = rival((1.35, -1.0), -D90)
    R.pose_stand(d["rig"])
    hd = head_of(d["rig"])
    shoot(lambda u, f: Vector((0.25, -1.25, 1.35)).lerp(Vector((0.4, -1.2, 1.42)), ease(u)),
          lambda u, f: hd + Vector((0, 0, -0.05)), 32.0, fstop=2.8, focus=lambda u, f: 1.3)


def e06():   # 18-21 hero close-up from above (strongman's POV), angry, blinks
    S = setup(6)
    h = hero((0.0, -1.0), D90)
    H.set_blink(h, 0.0, frame=30); H.set_blink(h, 1.0, frame=32); H.set_blink(h, 0.0, frame=34)
    H.set_expression(h, "angry", frame=1)
    d = rival((1.35, -1.0), -D90)
    R.pose_stand(d["rig"])
    shoot(lambda u, f: Vector((0.95, -1.18, 2.05)).lerp(Vector((0.85, -1.12, 1.98)), ease(u)),
          lambda u, f: Vector((0.0, -1.0, 1.42)), 35.0, fstop=2.8, focus=lambda u, f: 1.05)


def e07():   # 21-26 scoreboard "10 EPREUVES", low push-in
    S = setup(7, scoreboard=(-5.0, 3.5, 25.0, 1.6))
    ST.set_scoreboard("10 EPREUVES")
    shoot(lambda u, f: Vector((-3.0, -6.5, 0.9)).lerp(Vector((-3.6, -3.0, 1.2)), ease(u)),
          lambda u, f: Vector((-5.0, 3.5, 3.4)), 28.0)


def e08():   # 26-30 both walk off toward the track, wide from behind
    S = setup(8)
    h = hero((-0.6, -1.0), math.radians(180))
    d = rival((0.9, -1.0), math.radians(180))
    H.walk_cycle(h, 1, S.n24, speed=1.0, direction=(0, 1), heavy=False)
    R.walk_cycle(d, 1, S.n24, speed=1.0, direction=(0, 1))
    shoot(lambda u, f: Vector((0.2, -6.5, 1.1)).lerp(Vector((0.2, -5.2, 1.3)), ease(u)),
          lambda u, f: Vector((0.2, 3.0, 1.3)), 24.0)


# ---- sprint (0:30-1:15) on the back straight, running +X
def _runners_start(postit=True):
    h = hero((START_X, LANE_H), D90, "angry", postit=postit)
    d = rival((START_X, LANE_R), D90)
    R.pose_stand(d["rig"])
    return h, d


def e09():   # 30-34 the start line: both ready, judge with the flag, wide low from the front
    S = setup(9, grass=(-26.0, 3.0))
    flat_line("Env_StartLine", START_X + 0.5, 6.0, 9.0)
    h, d = _runners_start(postit=False)
    breathe(h["rig"], "chest", 1, S.n24, amp=0.04, rate=4.0)
    j = PPL.build_person("judge", location=(START_X + 1.5, 4.9, 0.0), rotation_z=math.radians(150))
    PPL.pose(j, "stand", frame=1)
    shoot(lambda u, f: Vector((START_X + 6.0, 4.2, 0.7)).lerp(Vector((START_X + 5.0, 4.6, 0.8)), ease(u)),
          lambda u, f: Vector((START_X, 7.4, 1.3)), 24.0, fstop=5.6, focus=lambda u, f: 6.0)


def e10():   # 34-37 hero ECU: sweat, focus
    S = setup(10, grass=(-26.0, 3.0))
    h, d = _runners_start()
    H.set_expression(h, "effort", frame=1)
    breathe(h["rig"], "chest", 1, S.n24, amp=0.03, rate=3.0)
    shoot(lambda u, f: Vector((START_X + 1.25, LANE_H - 0.2, 1.42)).lerp(Vector((START_X + 1.05, LANE_H - 0.15, 1.42)), ease(u)),
          lambda u, f: Vector((START_X, LANE_H, 1.42)), 35.0, fstop=2.0, focus=lambda u, f: 1.1)


def e11():   # 37-39 the judge raises the flag
    S = setup(11, grass=(-26.0, 3.0))
    j = PPL.build_person("judge", location=(START_X + 1.5, 4.9, 0.0), rotation_z=math.radians(150))
    PPL.pose(j, "stand", frame=1); PPL.pose(j, "stand", frame=10); PPL.pose(j, "flag_up", frame=20)
    shoot(lambda u, f: Vector((START_X + 4.6, 2.4, 0.8)), lambda u, f: Vector((START_X + 1.5, 4.9, 1.6)),
          lambda u, f: lerp(24.0, 27.0, u), fstop=4.0, focus=lambda u, f: 4.0)


def e12():   # 39-42 false start: the hero bolts alone, the strongman doesn't move
    S = setup(12, grass=(-26.0, 3.0))
    h, d = _runners_start()
    H.set_expression(h, "effort", frame=1)
    run_hero(h, 1, S.n24, speed=4.5)
    hx = lambda f: START_X + 4.5 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((hx(f) - 1.0, 2.6, 1.0)), lambda u, f: Vector((hx(f) + 0.6, LANE_H, 1.0)), 26.0)


def e13():   # 42-45 the strongman laughs at him (head bobs)
    S = setup(13, grass=(-26.0, 3.0))
    d = rival((START_X, LANE_R), D90)
    R.pose_stand(d["rig"])
    rig = d["rig"]
    for f in range(1, S.n24 + 1, 2):
        rig.pose.bones["chest"].rotation_mode = "XYZ"
        rig.pose.bones["chest"].rotation_euler = (math.radians(-6 + 4 * math.sin(f / 1.6)), 0, 0)
        rig.pose.bones["chest"].keyframe_insert("rotation_euler", frame=f)
    hd = head_of(rig)
    shoot(lambda u, f: Vector((START_X + 2.3, LANE_R - 0.5, 1.5)).lerp(Vector((START_X + 2.0, LANE_R - 0.45, 1.55)), ease(u)),
          lambda u, f: hd + Vector((0, 0, 0.0)), 28.0, fstop=2.8, focus=lambda u, f: 1.9)


def e14():   # 45-48 restart: both sprint, side tracking camera
    S = setup(14, grass=(-26.0, 3.0))
    h, d = _runners_start()
    H.set_expression(h, "effort", frame=1)
    run_hero(h, 1, S.n24, speed=4.5); run_rival(d, 1, S.n24, speed=4.6)
    x = lambda f: START_X + 0.6 + 4.55 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f), 2.4, 1.1)) + shake(f, 0.01), lambda u, f: Vector((x(f) + 0.4, 7.5, 1.1)), 28.0)


def e15():   # 48-53 low camera racing ahead of them, rival slightly in front
    S = setup(15, grass=(-6.0, 3.0))
    h = hero((-10.0, LANE_H), D90, "effort", postit=True)
    d = rival((-9.6, LANE_R), D90)
    run_hero(h, 1, S.n24, speed=4.5); run_rival(d, 1, S.n24, speed=4.55)
    x = lambda f: -10.0 + 4.5 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f) + 6.5 - 1.0 * ease(u), 7.5, 0.45)) + shake(f, 0.015),
          lambda u, f: Vector((x(f), 7.5, 1.2)), 22.0, fstop=4.0, focus=lambda u, f: 6.0)


def e16():   # 53-58 slow motion side close-up: hero's straining face, rival just ahead
    S = setup(16, grass=(0.0, 3.0))
    h = hero((0.0, LANE_H), D90, "effort")
    d = rival((0.5, LANE_R), D90)
    run_hero(h, 1, S.n24, speed=1.1, stride=1.45); run_rival(d, 1, S.n24, speed=1.1, stride=2.2)
    x = lambda f: 0.0 + 1.1 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f) + 2.2, LANE_H - 2.6, 1.3)), lambda u, f: Vector((x(f) + 0.2, LANE_H + 0.3, 1.4)),
          38.0, fstop=2.8, focus=lambda u, f: 3.2)


def e17():   # 58-62 photo finish: the rival's chest crosses first (high side view of the line)
    S = setup(17, grass=(20.0, 3.0))
    flat_line("Env_FinishLine", 20.0, 6.0, 9.0, w=0.12)
    h = hero((9.0, LANE_H), D90, "effort", postit=True)
    d = rival((9.5, LANE_R), D90)
    run_hero(h, 1, S.n24, speed=4.5); run_rival(d, 1, S.n24, speed=4.5)
    shoot(lambda u, f: Vector((21.5, 2.2, 3.4)), lambda u, f: Vector((19.6, 7.6, 0.8)),
          lambda u, f: lerp(30.0, 34.0, u), fstop=8.0)


def e18():   # 62-67 the hero, bent over, exhausted; breathing
    S = setup(18, grass=(28.0, 3.0))
    h = hero((30.0, LANE_H), D90, "exhausted")
    H.pose_preset(h, "bent_over")
    H.key_pose(h, 1)
    rt = h["root"]
    for f in range(1, S.n24 + 1, 2):
        rt.location.z = 0.012 * math.sin(f / 2.2)
        rt.keyframe_insert("location", frame=f)
    shoot(lambda u, f: Vector((32.6, 5.2, 0.9)).lerp(Vector((32.2, 5.5, 0.95)), ease(u)),
          lambda u, f: Vector((30.1, LANE_H, 0.85)), 28.0, fstop=4.0, focus=lambda u, f: 3.0)


def e19():   # 67-71 scoreboard 0 - 1
    S = setup(19, scoreboard=(-5.0, 3.5, 25.0, 1.6))
    ST.set_scoreboard("TOI 0 - 1 COLOSSE")
    shoot(lambda u, f: Vector((-3.6, -3.4, 1.2)).lerp(Vector((-3.9, -2.4, 1.3)), ease(u)) + shake(f, 0.004),
          lambda u, f: Vector((-5.0, 3.5, 3.4)), 30.0)


def e20():   # 71-75 the strongman's smug forehead wipe, low hero-height camera
    S = setup(20, grass=(28.0, 3.0))
    d = rival((31.0, LANE_R), -D90)
    for f in range(1, S.n24 + 1, 2):
        R.pose_wipe_forehead(d["rig"], t=min(1.0, (f - 1) / 40.0))
        R.key_pose(d["rig"], f)
    hd = head_of(d["rig"])
    shoot(lambda u, f: Vector((28.6, LANE_R - 1.9, 0.9)).lerp(Vector((28.9, LANE_R - 1.7, 1.0)), ease(u)),
          lambda u, f: hd + Vector((0, 0, -0.45)), 24.0, fstop=4.0, focus=lambda u, f: 3.0)


# ---- lot 1 additions (voiceover-driven timeline)
def e21():   # crowd chants "Bruno ! Bruno !": low pan across the packed stands
    S = setup(21)
    shoot(lambda u, f: Vector((lerp(-6.0, 4.0, ease(u)), 3.5, 1.2)) + shake(f, 0.01),
          lambda u, f: Vector((lerp(-10.0, 2.0, ease(u)), 30.0, 9.0)), 30.0)


def e22():   # nobody knows the hero: he looks left and right, sceptical; small push-in
    S = setup(22)
    h = hero((0.0, -1.0), 0.0, "one_eye_half")
    H.set_look(h, -1.0, frame=1); H.set_look(h, -1.0, frame=30); H.set_look(h, 1.0, frame=40)
    H.set_look(h, 1.0, frame=80); H.set_look(h, 0.0, frame=92)
    breathe(h["rig"], "chest", 1, S.n24)
    shoot(lambda u, f: Vector((0.25, -3.4, 1.3)).lerp(Vector((0.18, -2.6, 1.35)), ease(u)),
          lambda u, f: Vector((0.0, -1.0, 1.2)), 32.0, fstop=4.0, focus=lambda u, f: 2.0)


def e24():   # "Bruno's fibres, thick as cables": low tilt up the strongman's legs at the start line
    S = setup(24, grass=(-26.0, 3.0))
    h, d = _runners_start(postit=False)
    shoot(lambda u, f: Vector((START_X + 1.6, LANE_R - 1.3, 0.3)).lerp(Vector((START_X + 1.4, LANE_R - 1.2, 0.4)), ease(u)),
          lambda u, f: Vector((START_X, LANE_R, lerp(0.55, 1.6, ease(u)))), 24.0, fstop=4.0, focus=lambda u, f: 1.9)


def e25():   # coach Nadia sticks the post-it on the hero's jersey
    S = setup(25, grass=(-26.0, 3.0))
    h = hero((START_X, LANE_H), D90, "neutral", postit=60)
    n = PPL.build_person("coach", location=(START_X + 0.75, LANE_H - 0.15, 0.0), rotation_z=-D90 + 0.25,
                         hair="ponytail", headset=True)
    PPL.pose(n, "stand", frame=1)
    H.set_look(h, 1.0, frame=1)
    shoot(lambda u, f: Vector((START_X + 0.35, LANE_H - 2.7, 1.25)).lerp(Vector((START_X + 0.4, LANE_H - 2.3, 1.3)), ease(u)),
          lambda u, f: Vector((START_X + 0.4, LANE_H, 1.2)), 32.0, fstop=4.0, focus=lambda u, f: 2.5)


def e26():   # the reaction board flashes the false start
    S = setup(26, grass=(-26.0, 3.0))
    import sets2
    sets2.build_reaction_board(loc=(START_X + 3.0, 10.6, 0.0), rot_z=0.0, text="0.081", label="FAUX DEPART")
    shoot(lambda u, f: Vector((START_X + 2.2, 5.2, 1.5)).lerp(Vector((START_X + 2.6, 6.8, 2.0)), ease(u)),
          lambda u, f: Vector((START_X + 3.0, 10.6, 2.7)), 28.0)


def run(n):
    if isinstance(n, str) and n[0] in "fgh":
        mod = __import__({"f": "ep03_lot2", "g": "ep03_lot3", "h": "ep03_lot4"}[n[0]])
        return getattr(mod, n)()
    globals()["e%02d" % n]()
