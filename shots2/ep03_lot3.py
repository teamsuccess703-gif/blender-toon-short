# ep03_lot3.py - Episode 3, lot 3 (3:27-5:26): high jump, arm wrestling, endurance in the rain, shot put, hurdles.
# Shots g01..g24, timings in ep03.TIMELINE3.  Stubs: shots2\gNN.py ->  import ep03; ep03.run("gNN")
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep03 import *
import sets2 as S2, props2 as P2

BOARD = (-5.0, 3.5, 25.0, 1.6)


def board_shot(tag, text, mood="sunny"):
    S = setup(tag, scoreboard=BOARD)
    ST.set_scoreboard(text)
    shoot(lambda u, f: Vector((-3.6, -3.4, 1.2)).lerp(Vector((-3.9, -2.4, 1.3)), ease(u)) + shake(f, 0.004),
          lambda u, f: Vector((-5.0, 3.5, 3.4)), 30.0, mood=mood)


def key_root(obj, f, loc=None, rot=None):
    if loc is not None:
        obj.location = loc; obj.keyframe_insert("location", frame=f)
    if rot is not None:
        obj.rotation_euler = rot; obj.keyframe_insert("rotation_euler", frame=f)


def sphere(name, loc, r, color):
    m = T.toon(name + "_M", color, rim=True, hi=True)
    return T.prim("sphere", name, m, loc=loc, size=(r, r, r), outline=0.004)


# ---------------------------------------------------------------- high jump
HJ_X, HJ_Z = 0.0, 1.55


def hj_set():
    for sy in (-1.6, 1.6):
        A.flat_box("Env_HJPost%+.0f" % sy, (HJ_X, sy, 1.0), (0.06, 0.06, 2.0), "#e9e6dc", outline=0.008)
    bar = A.flat_box("Env_HJBar", (HJ_X, 0.0, HJ_Z), (0.04, 3.2, 0.04), "#f2b134", outline=0.005)
    A.flat_box("Env_HJMat", (HJ_X + 1.3, 0.0, 0.22), (2.4, 3.4, 0.44), "#2f55c0", outline=0.02)
    return bar


def jump_path(f, f_take, f_land, x0, x_take, x_land, speed, peak):
    """x/z of a run-up + jump: run at `speed` to x_take (frame f_take), parabola to x_land (frame f_land)."""
    if f <= f_take:
        return x_take - speed * (f_take - f) / 24.0, 0.0
    if f <= f_land:
        k = (f - f_take) / float(f_land - f_take)
        return lerp(x_take, x_land, k), peak * 4 * k * (1 - k) + 0.44 * k * k
    return x_land, 0.44


def g01():   # the high-jump bar, record sign, both athletes waiting
    S = setup("g01")
    hj_set()
    S2.build_aframe_sign(loc=(-2.2, 2.2, 0.0), rot_z=math.radians(10), lines=("RECORD:", "2,45 M"))
    d = rival((-3.2, -0.8), D90, "smirk"); R.pose_stand(d["rig"])
    h = hero((-3.4, -2.0), D90, "angry", postit=True)
    shoot(lambda u, f: Vector((2.6, -5.6, 0.5)).lerp(Vector((2.0, -4.8, 0.6)), ease(u)),
          lambda u, f: Vector((-0.8, 0.0, 1.3)), 22.0, fstop=5.6, focus=lambda u, f: 5.0)


def g02():   # Bruno runs, jumps... and takes the bar with his belly
    S = setup("g02")
    bar = hj_set()
    d = rival((-8.0, 0.0), D90, "grin")
    R.walk_cycle(d, 1, 44, speed=4.5, direction=(1, 0), stride=2.2, move_root=False, **RUN_R)
    R.pose_stand(d["rig"]); R.key_pose(d["rig"], 52)
    rt = d["root"]
    for f in range(1, S.n24 + 1):
        x, z = jump_path(f, 44, 60, -8.0, -1.3, 1.4, 4.5, 0.55)
        tilt = math.radians(70) * ease((f - 48) / 12.0)
        key_root(rt, f, (x, 0.0, z), (tilt, 0, D90))       # pitch forward (local X)
    BF = 50
    key_root(bar, 1, rot=(0, 0, 0)); key_root(bar, BF, loc=(HJ_X, 0.0, HJ_Z), rot=(0, 0, 0))
    key_root(bar, BF + 8, loc=(HJ_X + 0.9, 0.0, 0.47), rot=(0, 0, math.radians(14)))
    shoot(lambda u, f: Vector((-0.6, -5.4, 1.0)) + (shake(f, 0.02 * math.exp(-(f - BF) / 5)) if f >= BF else Vector()),
          lambda u, f: Vector((lerp(-3.0, 0.6, ease(u * 1.4)), 0.0, 1.2)), 26.0)


def g03():   # the hero clears it, Fosbury-style, by a hair
    S = setup("g03")
    hj_set()
    h = hero((-6.5, 0.0), D90, "effort", postit=True)
    H.walk_cycle(h, 1, 40, speed=4.5, direction=(1, 0), stride=1.45, move_root=False, **RUN_H)
    rt = h["root"]
    for f in range(1, S.n24 + 1):
        x, z = jump_path(f, 40, 62, -6.5, -0.9, 1.3, 4.5, HJ_Z - 0.05)
        back = math.radians(-95) * ease((f - 42) / 14.0)
        key_root(rt, f, (x, 0.0, z), (back, 0, D90))       # lie back over the bar
    H.set_expression(h, "effort", frame=1); H.set_expression(h, "surprised", frame=52)
    shoot(lambda u, f: Vector((0.4, -4.0, 1.5)), lambda u, f: Vector((lerp(-2.0, 0.6, ease(u * 1.5)), 0.0, 1.3)),
          lambda u, f: lerp(26.0, 30.0, u), fstop=4.0, focus=lambda u, f: 4.0)


def g04():
    board_shot("g04", "TOI 2 - 3 COLOSSE")


def g05():   # Bruno isn't smiling anymore
    S = setup("g05")
    d = rival((0.0, 0.0), 0.0, "smirk"); R.pose_stand(d["rig"])
    rig = d["rig"]
    hd = head_of(rig)
    for name in ("Rival_Brow.L", "Rival_Brow.R"):            # brows pulled down a little
        b = bpy.data.objects.get(name)
        if b:
            b.location.z -= 0.012; b.keyframe_insert("location", frame=1)
    shoot(lambda u, f: Vector((0.25, -1.9, 2.0)).lerp(Vector((0.2, -1.55, 2.0)), ease(u)),
          lambda u, f: hd + Vector((0, 0, -0.05)), 38.0, fstop=2.8, focus=lambda u, f: 1.7)


# ---------------------------------------------------------------- arm wrestling
def armwrestle(n24, pin_from=None, pin_to=None, final=80.0):
    """table at the origin, hero (x<0) vs Bruno (x>0), right hands clasped. The clasp swings toward the hero's
    side (-Y) from frame pin_from to pin_to (degrees `final`); before that it trembles around upright."""
    TZ = 1.0                                                   # tall table; the hero stands on a crate
    A.flat_box("Env_ArmTable", (0.0, 0.0, TZ / 2), (0.8, 0.6, TZ), "#a3643f", outline=0.015)
    A.flat_box("Env_ArmCrate", (-0.62, 0.0, 0.17), (0.6, 0.6, 0.34), "#c98a4b", outline=0.015)
    h = hero((-0.62, 0.0), D90, "effort", postit=True)
    h["root"].location.z = 0.34
    d = rival((0.72, 0.0), -D90, "grin")
    R.pose_stand(d["rig"]); R.pose_chest_tilt(d["rig"], 40)
    bpy.context.view_layer.update()
    he, re_ = Vector((-0.16, -0.10, TZ + 0.02)), Vector((0.22, 0.10, TZ + 0.02))
    piv = Vector((0.03, 0.0, TZ + 0.02))
    for f in range(1, n24 + 1, 2):
        if pin_from and f >= pin_from:
            th = math.radians(final) * ease((f - pin_from) / float(max(1, pin_to - pin_from)))
        else:
            th = math.radians(4.0 * math.sin(f * 0.9))
        C = piv + Vector((0, -math.sin(th), math.cos(th))) * 0.28
        H.aim_bone(h["rig"], "upper_arm.R", he - head_of(h["rig"], "upper_arm.R"), frame=f)
        H.aim_bone(h["rig"], "forearm.R", C - he, frame=f)
        H.aim_bone(d["rig"], "upper_arm.R", re_ - head_of(d["rig"], "upper_arm.R"), frame=f)
        H.aim_bone(d["rig"], "forearm.R", C - re_, frame=f)
    H.fist(h, "R", 1.0, frame=1)
    return h, d


def g06():   # "Sixieme epreuve... le bras de fer. Sa main avale la tienne." wide profile
    S = setup("g06")
    h, d = armwrestle(S.n24)
    shoot(lambda u, f: Vector((0.2, -3.4, 1.1)).lerp(Vector((0.15, -2.7, 1.15)), ease(u)),
          lambda u, f: Vector((0.15, 0.0, 1.1)), 26.0, fstop=4.0, focus=lambda u, f: 3.0)


def g07():   # hero close-up: arm trembling, face going red
    S = setup("g07")
    h, d = armwrestle(S.n24)
    H.set_expression(h, "effort", frame=1)
    try:
        H.set_blush(h, 0.3, frame=1); H.set_blush(h, 1.0, frame=S.n24)
    except Exception:
        pass
    shoot(lambda u, f: Vector((-0.05, -1.35, 1.45)) + shake(f, 0.006),
          lambda u, f: Vector((-0.62, 0.0, 1.38)), 34.0, fstop=2.8, focus=lambda u, f: 1.4)


def g08():   # Bruno grits his teeth: "Desole, petit. Pas cette fois."
    S = setup("g08")
    h, d = armwrestle(S.n24)
    hd = head_of(d["rig"])
    shoot(lambda u, f: Vector((0.1, -1.5, 1.85)).lerp(Vector((0.15, -1.3, 1.85)), ease(u)),
          lambda u, f: hd + Vector((0, 0, -0.08)), 36.0, fstop=2.8, focus=lambda u, f: 1.6)


def g09():   # the hero's wrist hits the table
    S = setup("g09")
    PIN = 34
    h, d = armwrestle(S.n24, pin_from=20, pin_to=PIN)
    H.set_expression(h, "effort", frame=1); H.set_expression(h, "surprised", frame=PIN)
    shoot(lambda u, f: Vector((0.9, -2.0, 1.4)) + (shake(f, 0.03 * math.exp(-(f - PIN) / 4)) if f >= PIN else Vector()),
          lambda u, f: Vector((0.05, -0.1, 0.95)), 30.0, fstop=4.0, focus=lambda u, f: 2.2)


def g10():   # it hurts... but no giving up: tired -> determined
    S = setup("g10")
    h = hero((0.0, 0.0), 0.0, "tired", postit=True)
    H.fist(h, "R", 0.6, frame=1)
    H.set_expression(h, "tired", frame=1); H.set_expression(h, "angry", frame=88)
    breathe(h["rig"], "chest", 1, S.n24, amp=0.03, rate=5.0)
    shoot(lambda u, f: Vector((0.3, -3.0, 1.2)).lerp(Vector((0.2, -2.1, 1.3)), ease(u)),
          lambda u, f: Vector((0.0, 0.0, 1.2)), 32.0, fstop=4.0, focus=lambda u, f: 2.4)


# ---------------------------------------------------------------- endurance in the rain
def rain(center, size=(14.0, 10.0, 7.0), n=1400, seed=3, n24=200):
    """falling streaks: a tiled block of thin quads that slides down and loops (Cycles F-modifier)."""
    import bmesh
    rng = random.Random(seed)
    bm = bmesh.new()
    sx, sy, sz = size
    for tile in (0, 1):
        for i in range(n):
            x, y = rng.uniform(-sx / 2, sx / 2), rng.uniform(-sy / 2, sy / 2)
            z = rng.uniform(0, sz) + tile * sz
            L = rng.uniform(0.25, 0.45)
            v = [bm.verts.new((x - 0.004, y, z)), bm.verts.new((x + 0.004, y, z)),
                 bm.verts.new((x + 0.004, y + 0.03, z + L)), bm.verts.new((x - 0.004, y + 0.03, z + L))]
            bm.faces.new(v)
    me = bpy.data.meshes.new("Env_Rain")
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("Env_Rain", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(S2.flatm("#e6edff", strength=1.0, name="Env_RainM"))
    ob.visible_shadow = False
    ob.location = (center[0], center[1], center[2] - sz)
    ob.keyframe_insert("location", index=2, frame=1)
    ob.location.z = center[2] - 2 * sz
    ob.keyframe_insert("location", index=2, frame=1 + int(sz / 9.0 * 24))       # ~9 m/s
    fc = None
    act = ob.animation_data.action
    try:
        fcs = act.fcurves
    except AttributeError:
        fcs = act.layers[0].strips[0].channelbags[0].fcurves
    for fc in fcs:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
        fc.modifiers.new("CYCLES")
    return ob


def wet(x0=-40.0, x1=40.0):
    S2.build_wet_track((x0, x1, 5.6, 9.4), 0.45, seed=3, axis="x", oval=True, rain=0.6)


def jog_pair(n24, x0, hero_speed=3.0, rival_speed=3.0, rival_walk_from=None):
    h = hero((x0, LANE_H), D90, "tired", postit=True)
    d = rival((x0 + 0.8, LANE_R), D90, "smirk")
    H.walk_cycle(h, 1, n24, speed=hero_speed, direction=(1, 0), stride=1.2, duty=0.45, lift=0.06, lean=10.0,
                 arm_swing=30.0, elbow=70.0, heavy=False)
    if rival_walk_from:
        R.walk_cycle(d, 1, n24, speed=rival_speed, direction=(1, 0))
    else:
        R.walk_cycle(d, 1, n24, speed=rival_speed, direction=(1, 0), stride=1.8, duty=0.45, lift=0.08,
                     arm_swing=26.0, elbow=65.0)
    return h, d


def g11():   # "Septieme epreuve, l'endurance. Et il commence a pleuvoir." wide side tracking in the rain
    S = setup("g11", grass=(-10.0, 3.0), variant=None)
    wet()
    h, d = jog_pair(S.n24, -18.0)
    x = lambda f: -18.0 + 3.0 * (f - 1) / 24.0
    rain((x(S.n24 // 2), 5.0, 0.0), size=(22.0, 9.0, 7.0), n24=S.n24)
    shoot(lambda u, f: Vector((x(f) + 0.5, 1.2, 1.4)), lambda u, f: Vector((x(f) + 0.8, 7.6, 1.2)), 26.0,
          mood="overcast", reflections=True)


def g12():   # sweat & heat: front tracking on Bruno, steaming, the hero at his side
    S = setup("g12", grass=(-10.0, 3.0))
    wet()
    h, d = jog_pair(S.n24, -12.0)
    x = lambda f: -12.0 + 3.0 * (f - 1) / 24.0
    rain((x(S.n24 // 2) + 3, 7.5, 0.0), size=(16.0, 8.0, 7.0), n24=S.n24)
    shoot(lambda u, f: Vector((x(f) + 4.2, LANE_R - 0.2, 1.5)), lambda u, f: Vector((x(f) + 0.8, 7.7, 1.5)), 30.0,
          fstop=4.0, focus=lambda u, f: 3.4, mood="overcast", reflections=True)


def g13():   # Bruno slows to a walk... the hero jogs past
    S = setup("g13", grass=(-4.0, 3.0))
    wet()
    h = hero((-6.0, LANE_H), D90, "tired", postit=True)
    H.walk_cycle(h, 1, S.n24, speed=3.0, direction=(1, 0), stride=1.2, duty=0.45, lift=0.06, lean=10.0,
                 arm_swing=30.0, elbow=70.0, heavy=False)
    d = rival((-1.5, LANE_R), D90, "smirk")
    R.walk_cycle(d, 1, S.n24, speed=0.8, direction=(1, 0), stride=0.9)
    rain((0.0, 6.0, 0.0), size=(16.0, 9.0, 7.0), n24=S.n24)
    shoot(lambda u, f: Vector((3.5, 4.3, 0.8)), lambda u, f: Vector((lerp(-1.0, 1.5, u), 7.6, 1.3)), 24.0,
          mood="overcast", reflections=True)


def g14():   # the hero keeps going: soaked, exhausted... but standing
    S = setup("g14", grass=(4.0, 3.0))
    wet()
    h = hero((0.0, LANE_H), D90, "exhausted", postit=True)
    H.walk_cycle(h, 1, S.n24, speed=2.6, direction=(1, 0), stride=1.15, duty=0.45, lift=0.05, lean=12.0,
                 arm_swing=26.0, elbow=70.0, heavy=False)
    H.set_expression(h, "exhausted", frame=1); H.set_expression(h, "effort", frame=60)
    x = lambda f: 2.6 * (f - 1) / 24.0
    rain((x(S.n24 // 2) + 2, 7.0, 0.0), size=(12.0, 8.0, 7.0), n24=S.n24)
    shoot(lambda u, f: Vector((x(f) + 2.6, LANE_H - 0.6, 1.25)), lambda u, f: Vector((x(f), LANE_H, 1.3)), 32.0,
          fstop=2.8, focus=lambda u, f: 2.7, mood="overcast", reflections=True)


def g15():
    board_shot("g15", "TOI 3 - 4 COLOSSE", mood="overcast")


# ---------------------------------------------------------------- shot put
def throw_put(person, rig, n24, rel, side_bone="upper_arm.R", fore="forearm.R", v=(11.0, 0.0, 7.0), grip=None,
              ball_r=0.065):
    """push-throw: hand at the neck, then the arm extends up-forward at `rel`; the ball follows the hand, then flies."""
    ball = sphere("Prop_Shot", (0, 0, 1.5), ball_r, "#4a4f63")
    poses = [(1, (0.2, 0, -0.2), (-0.3, 0, 0.9)), (rel - 8, (0.1, 0, -0.3), (-0.4, 0, 0.9)),
             (rel, (0.8, 0, 0.6), (0.85, 0, 0.5)), (rel + 10, (0.8, 0, 0.3), (0.9, 0, 0.1))]
    for f, ua, fa in poses:
        H.aim_bone(rig, side_bone, Vector(ua), frame=f)
        H.aim_bone(rig, fore, Vector(fa), frame=f)
    sc = bpy.context.scene
    p0 = None
    for f in range(1, n24 + 1):
        if f <= rel:
            sc.frame_set(f)
            pb = rig.pose.bones["hand.R"]
            p0 = rig.matrix_world @ pb.tail
            ball.location = p0
        else:
            t = (f - rel) / 24.0
            z = p0.z + v[2] * t - 4.9 * t * t
            if z < ball_r:
                z = ball_r
            ball.location = (p0.x + v[0] * t * (1 if z > ball_r else 0.999), p0.y, z)
        ball.keyframe_insert("location", frame=f)
    return ball


def put_circle(x):
    A.flat_box("Env_PutPad", (x, 0.0, 0.01), (2.2, 2.2, 0.02), "#b8bcc8", outline=0.0)
    A.flat_box("Env_PutBoard", (x + 1.15, 0.0, 0.06), (0.12, 1.2, 0.12), "#f4f2ea", outline=0.008)


def g16():   # "Huitieme epreuve, le lancer de poids. Record 23,56 m. Bruno lance."
    S = setup("g16")
    put_circle(0.0)
    S2.build_aframe_sign(loc=(-2.0, 2.0, 0.0), rot_z=math.radians(15), lines=("RECORD:", "23,56 M"))
    d = rival((0.0, 0.0), D90, "grin")
    R.pose_stand(d["rig"]); R.key_pose(d["rig"], 1)
    throw_put(d, d["rig"], S.n24, rel=120)
    shoot(lambda u, f: Vector((1.4, -4.6, 1.1)) if f < 118 else Vector((1.4, -4.6, 1.1)) + Vector((3.0, 0, 0.6)) * ease((f - 118) / 30.0),
          lambda u, f: Vector((0.3, 0.0, 1.5)) if f < 118 else Vector((0.3, 0.0, 1.5)).lerp(Vector((8.0, 0.0, 3.0)), ease((f - 118) / 30.0)),
          24.0)


def g17():   # "Tu lances." the hero's throw, low front-side
    S = setup("g17")
    put_circle(0.0)
    h = hero((0.0, 0.0), D90, "effort", postit=True)
    throw_put(h, h["rig"], S.n24, rel=46, v=(10.0, 0.0, 7.0))
    shoot(lambda u, f: Vector((2.6, -2.6, 0.6)), lambda u, f: Vector((0.6, 0.0, 1.2)) if f < 46 else
          Vector((0.6, 0.0, 1.2)).lerp(Vector((6.0, 0.0, 2.5)), ease((f - 46) / 20.0)), 24.0)


def g18():   # the judge unrolls the tape... reads it twice: a draw, to the centimetre
    S = setup("g18")
    for k, y in enumerate((0.0, 0.16)):
        sphere("Prop_Shot%d" % k, (12.0, y, 0.065), 0.065, "#4a4f63" if k == 0 else "#5a4a40")
    P2.build_tape_reel(location=(9.6, 0.08, 0.8), rotation=(0, 0, 0), tape_length=2.4)
    j = PPL.build_person("judge", location=(9.3, -0.4, 0.0), rotation_z=math.radians(70), flag=False, reel=True,
                         expression="squint")
    PPL.pose(j, "hold_reel", frame=1)
    shoot(lambda u, f: Vector((12.6, -1.1, 0.25)).lerp(Vector((12.5, -0.9, 0.3)), ease(u)),
          lambda u, f: Vector((lerp(12.0, 9.6, ease((u - 0.45) / 0.3)), 0.05, lerp(0.07, 1.4, ease((u - 0.45) / 0.3)))),
          28.0, fstop=2.8, focus=lambda u, f: lerp(1.2, 3.3, ease((u - 0.45) / 0.3)))


def g19():
    board_shot("g19", "EGALITE !")


# ---------------------------------------------------------------- hurdles (sunset)
HURDLES = [-6.0, -1.5, 3.0, 7.5, 12.0]


def hurdle(name, x, y, fall_frame=None):
    root = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(root)
    root.location = (x, y, 0.0)
    parts = [A.flat_box(name + "_Bar", (0, 0, 0.5), (0.08, 0.95, 0.12), "#f4f2ea", outline=0.008),
             A.flat_box(name + "_Stripe", (-0.042, 0, 0.5), (0.005, 0.3, 0.12), "#1a1830", outline=0.0),
             A.flat_box(name + "_PostL", (0, -0.45, 0.25), (0.04, 0.04, 0.5), "#c9ccd8", outline=0.006),
             A.flat_box(name + "_PostR", (0, 0.45, 0.25), (0.04, 0.04, 0.5), "#c9ccd8", outline=0.006),
             A.flat_box(name + "_Foot", (0.15, 0, 0.02), (0.35, 0.95, 0.04), "#c9ccd8", outline=0.006)]
    for p in parts:
        p.parent = root
    if fall_frame:
        key_root(root, 1, rot=(0, 0, 0)); key_root(root, fall_frame, rot=(0, 0, 0))
        key_root(root, fall_frame + 6, rot=(0, math.radians(88), 0))
    return root


def hurdle_run(n24, x0, speed=4.5, with_hero=True, with_rival=True, f_offset=0):
    out = {}
    xr = lambda f: x0 + 0.5 + speed * (f - 1 + f_offset) / 24.0
    xh = lambda f: x0 + speed * (f - 1 + f_offset) / 24.0
    for k, hx in enumerate(HURDLES):
        ff = int((hx - (x0 + 0.5)) / speed * 24 + 1 - f_offset) if with_rival else None
        hurdle("Env_HurdleR%d" % k, hx, LANE_R, fall_frame=ff if ff and 1 <= ff <= n24 else None)
        hurdle("Env_HurdleH%d" % k, hx, LANE_H)
    if with_rival:
        d = rival((x0 + 0.5, LANE_R), D90, "grin")
        R.walk_cycle(d, 1, n24, speed=speed, direction=(1, 0), stride=2.2, **RUN_R)
        out["d"] = d
    if with_hero:
        h = hero((x0, LANE_H), D90, "effort", postit=True)
        H.walk_cycle(h, 1, n24, speed=speed, direction=(1, 0), stride=1.45, move_root=False, **RUN_H)
        rt = h["root"]
        for f in range(1, n24 + 1):
            x = xh(f)
            z = 0.0
            for hx in HURDLES:
                k = (x - (hx - 0.9)) / 1.8
                if 0 <= k <= 1:
                    z = 0.62 * 4 * k * (1 - k)
            key_root(rt, f, (x, LANE_H, z), (0, 0, D90))
        out["h"] = h
    out["xh"], out["xr"] = xh, xr
    return out


def g20():   # "Neuvieme epreuve, les haies. Bruno fonce dedans comme un camion." side tracking, sunset
    S = setup("g20", grass=(0.0, 3.0))
    R_ = hurdle_run(S.n24, -10.0)
    x = R_["xh"]
    shoot(lambda u, f: Vector((x(f) + 0.6, 1.6, 1.2)), lambda u, f: Vector((x(f) + 1.0, 7.6, 0.9)), 26.0,
          mood="sunset")


def g21():   # clang, clang, clang: low front camera, the hurdles fly
    S = setup("g21", grass=(4.0, 3.0))
    R_ = hurdle_run(S.n24, -3.0, with_hero=False)
    shoot(lambda u, f: Vector((14.5, LANE_R - 0.9, 0.35)), lambda u, f: Vector((R_["xr"](f), LANE_R, 1.0)),
          lambda u, f: 30.0, mood="sunset", fstop=4.0, focus=lambda u, f: max(1.0, 14.5 - R_["xr"](f)))


def g22():   # "Qui a mis des barrieres partout ?" the hero hops, hops, hops
    S = setup("g22", grass=(0.0, 3.0))
    R_ = hurdle_run(S.n24, -9.0, f_offset=0)
    x = R_["xh"]
    shoot(lambda u, f: Vector((x(f) + 1.8, LANE_H - 2.4, 0.9)), lambda u, f: Vector((x(f) + 0.2, LANE_H, 0.9)), 30.0,
          fstop=4.0, focus=lambda u, f: 2.8, mood="sunset")


def g23():
    board_shot("g23", "TOI 4 - 4 COLOSSE", mood="sunset")


def g24():   # the whole stadium stands up (sunset crowd pan)
    S = setup("g24")
    shoot(lambda u, f: Vector((lerp(4.0, -6.0, ease(u)), 3.5, 1.0)) + shake(f, 0.012),
          lambda u, f: Vector((lerp(4.0, -8.0, ease(u)), 30.0, lerp(7.0, 10.0, u))), 28.0, mood="sunset")
