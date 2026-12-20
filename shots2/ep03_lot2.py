# ep03_lot2.py - Episode 3, lot 2 (1:44-3:27): weightlifting, javelin, locker room, pull-ups.  Shots f01..f18.
# Timings: ep03.TIMELINE2 (French VO "Yves").  Stubs: shots2\fNN.py ->  import ep03; ep03.run("fNN")
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep03 import *
import sets2 as S2, props2 as P2

BOARD = (-5.0, 3.5, 25.0, 1.6)


def board_shot(tag, text):
    S = setup(tag, scoreboard=BOARD)
    ST.set_scoreboard(text)
    shoot(lambda u, f: Vector((-3.6, -3.4, 1.2)).lerp(Vector((-3.9, -2.4, 1.3)), ease(u)) + shake(f, 0.004),
          lambda u, f: Vector((-5.0, 3.5, 3.4)), 30.0)


def barbell(loc, plates=6, radius=0.30, name="Prop_Barbell"):
    return P.build_barbell(location=loc, rotation=(0, 0, 0), plates=plates, plate_radius=radius, name=name)


def bend_barbell(root, keys):
    """keys = [(frame, angle_deg)]: ends droop downward (SimpleDeform bend around the bar's Y axis)."""
    org = bpy.data.objects.new(root.name + "_BendOrigin", None)
    bpy.context.scene.collection.objects.link(org)
    org.location = root.matrix_world.translation
    org.rotation_euler = (math.radians(90), 0, 0)          # deform Z axis = world Y
    for ob in root.children_recursive:
        if ob.type != "MESH":
            continue
        m = ob.modifiers.new("Bend", "SIMPLE_DEFORM")
        m.deform_method, m.origin, m.deform_axis = "BEND", org, "Z"
        ob.modifiers.move(ob.modifiers.find("Bend"), 0)
        for f, a in keys:
            m.angle = math.radians(a)
            ob.keyframe_insert('modifiers["Bend"].angle', frame=f)


def hero_grip_bar(h, plates=6):
    """hero bent over a barbell on the ground, hands on the bar."""
    H.pose_preset(h, "bent_over")
    H.key_pose(h, 1)
    g = H.grip_point(h)
    return barbell((g.x, g.y, g.z), plates=plates)


# ---------------------------------------------------------------- weightlifting
def f01():   # "Deuxieme epreuve... l'halterophilie. Record 267 kg": the giant barbell, Bruno behind, hero beside
    S = setup("f01")
    barbell((0.0, 0.0, 0.30))
    d = rival((0.0, 0.75), 0.0, "smirk"); R.pose_stand(d["rig"])
    h = hero((1.7, 0.1), math.radians(-25), "one_eye_half")
    S2.build_aframe_sign(loc=(-1.9, 0.4, 0.0), rot_z=math.radians(20), lines=("RECORD:", "267 KG"))
    shoot(lambda u, f: Vector((0.6, -5.2, 0.4)).lerp(Vector((0.5, -3.9, 0.5)), ease(u)),
          lambda u, f: Vector((0.2, 0.2, 0.95)), 24.0, fstop=5.6, focus=lambda u, f: 4.2)


def f02():   # Bruno presses it overhead like nothing, then yawns
    S = setup("f02")
    d = rival((0.0, 0.0), 0.0, "grin")
    bar = barbell((0, 0, 0), plates=6)
    rig = d["rig"]
    F0, F1, FY = 70, 104, 122
    for f in range(1, S.n24 + 1):
        t = max(0.0, min(1.0, (f - F0) / float(F1 - F0)))
        loc, rot = R.pose_overhead_press(rig, t)
        if f >= FY:                                             # yawn: head back
            hb = rig.pose.bones["head"]; hb.rotation_mode = "XYZ"
            hb.rotation_euler = (math.radians(-14 * ease((f - FY) / 12.0)), 0, 0)
        R.key_pose(rig, f)
        bar.location, bar.rotation_euler = loc, rot
        bar.keyframe_insert("location", frame=f); bar.keyframe_insert("rotation_euler", frame=f)
    R.set_expression(d, "grin", frame=1); R.set_expression(d, "smirk", frame=FY)
    shoot(lambda u, f: Vector((0.8, -3.6, 0.4)).lerp(Vector((0.6, -3.0, 0.5)), ease(u)),
          lambda u, f: Vector((0.0, 0.0, lerp(1.6, 2.3, ease((f - 60) / 50.0)))), 22.0, fstop=5.6,
          focus=lambda u, f: 3.2)


def f03():   # hero grips the bar, Nadia whispers "respire"
    S = setup("f03")
    h = hero((0.0, 0.0), 0.0, "effort", postit=True)
    hero_grip_bar(h)
    n = PPL.build_person("coach", location=(1.0, 0.7, 0.0), rotation_z=math.radians(-140), hair="ponytail")
    PPL.pose(n, "stand", frame=1)
    breathe(h["rig"], "spine", 1, S.n24, amp=0.02, rate=5.0)
    shoot(lambda u, f: Vector((0.45, -2.8, 0.7)).lerp(Vector((0.4, -2.4, 0.75)), ease(u)),
          lambda u, f: Vector((0.3, 0.0, 1.0)), 28.0, fstop=4.0, focus=lambda u, f: 2.4)


def f04():   # he pulls... the bar bends - downward
    S = setup("f04")
    h = hero((0.0, 0.0), 0.0, "strained", postit=True)
    bar = hero_grip_bar(h)
    bend_barbell(bar, [(1, 0.0), (12, 0.0), (60, -40.0)])
    rt = h["root"]
    for f in range(1, S.n24 + 1, 2):
        rt.location.z = 0.02 * ease((f - 12) / 30.0) + 0.006 * math.sin(f * 1.7)
        rt.keyframe_insert("location", frame=f)
    H.set_expression(h, "strained", frame=1); H.set_expression(h, "surprised", frame=70)
    shoot(lambda u, f: Vector((0.25, -3.3, 0.5)) + (shake(f, 0.02 * math.exp(-(f - 60) / 6.0)) if f >= 60 else Vector()),
          lambda u, f: Vector((0.0, 0.0, 0.6)), 28.0, fstop=5.6, focus=lambda u, f: 3.2)


def f05():
    board_shot("f05", "TOI 0 - 2 COLOSSE")


# ---------------------------------------------------------------- javelin
def f06():   # standing javelin throw, side view
    S = setup("f06")
    h = hero((0.0, -1.0), D90, "effort", postit=True)
    rig = h["rig"]
    jav = P2.build_javelin(location=(0, 0, 1.5), rotation=(0, 0, 0), length=2.2)
    REL = 66
    poses = [(1, (-0.2, 0, -1.0), (0.3, 0, -1.0)), (30, (-0.75, 0, 0.6), (-0.6, 0, 0.75)),
             (56, (-0.9, 0, 0.35), (-0.7, 0, 0.6)), (REL, (0.6, 0, 0.8), (0.9, 0, 0.4)),
             (REL + 10, (0.95, 0, -0.2), (0.9, 0, -0.4))]
    for f, ua, fa in poses:
        H.aim_bone(rig, "upper_arm.R", Vector(ua), frame=f)
        H.aim_bone(rig, "forearm.R", Vector(fa), frame=f)
        H.aim_bone(rig, "upper_arm.L", Vector((0.8, 0, 0.1)) if f >= 30 else Vector((0.1, 0, -1)), frame=f)
    H.fist(h, "R", 1.0, frame=1)
    sc = bpy.context.scene
    p0 = None
    for f in range(1, S.n24 + 1):
        if f <= REL:
            sc.frame_set(f)
            g = H.grip_point(h, "R")
            jav.location = g
            jav.rotation_euler = (0, math.radians(-12), 0)
            p0 = g.copy()
        else:
            t = (f - REL) / 24.0
            v = Vector((15.0, 0.0, 6.5))
            jav.location = p0 + v * t + Vector((0, 0, -4.9 * t * t))
            vz = v.z - 9.8 * t
            jav.rotation_euler = (0, -math.atan2(vz, v.x), 0)
        jav.keyframe_insert("location", frame=f); jav.keyframe_insert("rotation_euler", frame=f)
    rt = h["root"]
    for f, z in ((1, 0.0), (REL - 6, 0.0), (REL, 0.06), (REL + 8, 0.0)):    # small hop on the throw
        rt.location.z = z; rt.keyframe_insert("location", frame=f)
    shoot(lambda u, f: Vector((0.8 + 4.0 * ease((f - REL) / 50.0), -5.6, 1.2)),
          lambda u, f: Vector((1.2 + 6.0 * ease((f - REL) / 50.0), -1.0, 1.5)), 26.0)


def f07():   # the javelin plants itself in the scoreboard, right on "TOI"
    S = setup("f07", scoreboard=BOARD)
    ST.set_scoreboard("TOI 0 - 2 COLOSSE")
    bpy.context.view_layer.update()
    root = bpy.data.objects["Env_Scoreboard"]
    M = root.matrix_world
    hit = M @ Vector((-0.42, -0.08, 2.05))
    jav = P2.build_javelin(location=(0, 0, 0), rotation=(0, 0, 0), length=2.2)
    d = (M.to_3x3() @ Vector((0.15, 1.0, -0.12))).normalized()        # flying into the panel
    q = Vector((1, 0, 0)).rotation_difference(d)
    HIT = 30
    for f in range(1, S.n24 + 1):
        if f <= HIT:
            jav.location = hit - d * (1.1 + 0.55 * (HIT - f))
            jav.rotation_mode = "QUATERNION"; jav.rotation_quaternion = q
        else:
            wob = math.radians(9) * math.exp(-(f - HIT) / 8.0) * math.sin((f - HIT) * 1.9)
            jav.location = hit - d * 1.0
            jav.rotation_quaternion = q @ Quaternion((0, 0, 1), wob)
        jav.keyframe_insert("location", frame=f); jav.keyframe_insert("rotation_quaternion", frame=f)
    shoot(lambda u, f: Vector((-3.4, -3.2, 1.3)) + (shake(f, 0.03 * math.exp(-(f - HIT) / 5.0)) if f >= HIT else Vector()),
          lambda u, f: Vector((-5.0, 3.5, 3.3)), 30.0)


def f08():   # Nadia can't look: "Leo... serieusement ?"
    S = setup("f08")
    n = PPL.build_person("coach", location=(0.0, 0.0, 0.0), rotation_z=0.0, hair="ponytail", expression="squint")
    PPL.pose(n, "stand", frame=1); PPL.pose(n, "arm_up", side="R", frame=14)
    shoot(lambda u, f: Vector((0.25, -2.0, 1.6)).lerp(Vector((0.2, -1.7, 1.62)), ease(u)),
          lambda u, f: Vector((0.0, 0.0, 1.55)), 38.0, fstop=2.8, focus=lambda u, f: 1.8)


def f09():
    board_shot("f09", "TOI 0 - 3 COLOSSE")


def f10():   # Bruno walks away without a look; the hero watches him go
    S = setup("f10")
    d = rival((0.6, 0.0), math.radians(180))
    R.walk_cycle(d, 1, S.n24, speed=1.15, direction=(0, 1))
    h = hero((-0.6, -1.8), math.radians(180), "tired", postit=True)
    shoot(lambda u, f: Vector((0.2, -4.0, 1.0)), lambda u, f: Vector((0.5, 3.0, 1.3)), 26.0, fstop=4.0,
          focus=lambda u, f: 2.0)


# ---------------------------------------------------------------- locker room
def locker_room():
    A.flat_box("Env_LockerFloor", (0, 0, -0.01), (12.0, 10.0, 0.02), "#c4cad6", outline=0.0)
    A.flat_box("Env_LockerWall", (0, 2.2, 1.75), (12.0, 0.2, 3.5), "#e9e1cf", outline=0.02)
    A.flat_box("Env_LockerWallL", (-3.6, 0, 1.75), (0.2, 6.0, 3.5), "#e3dac7", outline=0.02)
    for k in range(9):
        x = -3.0 + k * 0.72
        A.flat_box("Env_Locker%d" % k, (x, 1.85, 0.98), (0.68, 0.45, 1.95), "#2f55c0" if k % 3 else "#2a4aa8",
                   outline=0.015)
        A.flat_box("Env_LockerVent%d" % k, (x, 1.62, 1.6), (0.36, 0.01, 0.12), "#1e3478", outline=0.0)
    A.flat_box("Env_Mirror", (2.9, 2.08, 1.55), (1.2, 0.03, 0.9), "#bfe3f2", outline=0.02)
    S2.build_bench(loc=(0.0, 0.6, 0.0), rot_z=0.0, length=3.0, bottles=2)
    lamp = bpy.data.objects.new("Env_LockerLight", bpy.data.lights.new("Env_LockerLight", "AREA"))
    lamp.data.energy, lamp.data.size = 900.0, 4.0
    lamp.location = (0.5, -1.0, 3.3)
    bpy.context.scene.collection.objects.link(lamp)


def hero_sit(h):
    H.pose_preset(h, "bent_over")
    rig = h["rig"]
    fwd = Vector((-math.sin(h["root"].rotation_euler.z), -math.cos(h["root"].rotation_euler.z), 0))
    for s in ("L", "R"):
        H.aim_bone(rig, "thigh." + s, fwd + Vector((0, 0, 0.05)))
        H.aim_bone(rig, "shin." + s, Vector((0, 0, -1)) + fwd * 0.15)
    h["root"].location.z = 0.13
    H.key_pose(h, 1)


def f11():   # alone in the locker room, staring at the floor
    S = setup("f11", variant="indoor")
    locker_room()
    h = hero((0.0, 0.45), 0.0, "tired", postit=True)
    hero_sit(h)
    breathe(h["rig"], "chest", 1, S.n24, amp=0.025, rate=7.0)
    shoot(lambda u, f: Vector((0.35, -2.7, 1.05)).lerp(Vector((0.25, -2.1, 1.1)), ease(u)),
          lambda u, f: Vector((0.0, 0.5, 1.05)), 32.0, fstop=4.0, focus=lambda u, f: 2.4, mood=None,
          comp=dict(rays=0.0, glow=0.0, haze=0.0))


def f12():   # Nadia: "Tu sais pourquoi je t'ai choisi ?" - the hero looks up, determined again
    S = setup("f12", variant="indoor")
    locker_room()
    h = hero((0.0, 0.45), 0.0, "tired", postit=True)
    hero_sit(h)
    H.set_expression(h, "tired", frame=1); H.set_expression(h, "angry", frame=122)
    H.set_look(h, 0.0, frame=1); H.set_look(h, 1.0, frame=40)
    n = PPL.build_person("coach", location=(0.95, 0.1, 0.0), rotation_z=math.radians(-75), hair="ponytail")
    PPL.pose(n, "stand", frame=1)
    shoot(lambda u, f: Vector((0.7, -3.3, 1.25)).lerp(Vector((0.55, -2.8, 1.25)), ease(u)),
          lambda u, f: Vector((0.45, 0.4, 1.15)), 30.0, fstop=4.0, focus=lambda u, f: 3.2, mood=None,
          comp=dict(rays=0.0, glow=0.0, haze=0.0))


# ---------------------------------------------------------------- pull-ups
def pullup_set(hero_lift=None, rival_hang=True, rival_x=0.95):
    """hero hangs from a bar at x=-0.95, the strongman from another at x=+0.95 (both face -Y)."""
    h = hero((-0.95, 0.0), 0.0, "angry", postit=True)
    c = H.pose_preset(h, "pullup", lift=0.0)
    hb = c.copy()
    out = {"h": h, "hbar": hb}
    A.flat_box("Env_BarH", (hb.x, hb.y, hb.z), (1.3, 0.05, 0.05), "#c9ccd8", outline=0.006)
    for sx in (-0.65, 0.65):
        A.flat_box("Env_PostH%+.0f" % sx, (hb.x + sx, hb.y, hb.z / 2), (0.08, 0.08, hb.z), "#2f55c0", outline=0.01)
    if hero_lift:
        for f, v in hero_lift:
            H.pose_preset(h, "pullup", frame=f, lift=v)
    if rival_hang:
        d = rival((rival_x, 0.0), 0.0, "smirk")
        loc, rot = R.pose_overhead_press(d["rig"], 1.0)
        R.key_pose(d["rig"], 1)
        A.flat_box("Env_BarR", tuple(loc), (1.6, 0.06, 0.06), "#c9ccd8", outline=0.006)
        for sx in (-0.8, 0.8):
            A.flat_box("Env_PostR%+.0f" % sx, (loc.x + sx, loc.y, loc.z / 2), (0.09, 0.09, loc.z), "#2f55c0", outline=0.01)
        out.update(d=d, rbar=loc)
    return out


def reps(n24, period, start=1, top=1.0):
    """pull-up lift keys: smooth up/down cycles of `period` frames."""
    out = []
    f = start
    while f <= n24:
        out.append((f, 0.05)); out.append((f + int(period * 0.45), top))
        f += period
    return [(f, v) for f, v in out if f <= n24]


def f13():   # "Et c'est la que tout change. Quatrieme epreuve... les tractions": both hang, low wide
    S = setup("f13")
    P_ = pullup_set(hero_lift=[(1, 0.0), (S.n24, 0.0)])
    shoot(lambda u, f: Vector((0.0, -5.2, 0.35)).lerp(Vector((0.0, -4.4, 0.45)), ease(u)),
          lambda u, f: Vector((0.0, 0.0, 1.9)), 22.0, fstop=5.6, focus=lambda u, f: 4.6)


def f14():   # square-cube law: the hero starts his reps, slow orbit
    S = setup("f14")
    P_ = pullup_set(hero_lift=reps(S.n24, 34, start=10))
    def pos(u, f):
        a = math.radians(lerp(-28.0, 18.0, ease(u)))
        return Vector((math.sin(a) * 4.6, -math.cos(a) * 4.6, 1.4))
    shoot(pos, lambda u, f: Vector((0.0, 0.0, 1.7)), 26.0, fstop=5.6, focus=lambda u, f: 4.6)


def f15():   # "Bruno doit soulever 180 kilos. Toi ? Soixante." - pan from the straining giant to the hero
    S = setup("f15")
    P_ = pullup_set(hero_lift=reps(S.n24, 30, start=1))
    rh = head_of(P_["d"]["rig"])
    hb = P_["hbar"]
    def tgt(u, f):
        k = ease((u - 0.55) / 0.2)
        return (rh + Vector((0, 0, -0.1))).lerp(hb + Vector((0, 0, -0.3)), k)
    shoot(lambda u, f: Vector((lerp(1.6, -0.4, ease((u - 0.5) / 0.3)), -2.6, 1.9)), tgt, 30.0, fstop=4.0,
          focus=lambda u, f: 2.6)


def f16():   # hero close-up: heart at ~190 bpm, sweat, fast reps
    S = setup("f16")
    P_ = pullup_set(hero_lift=reps(S.n24, 22, start=1), rival_hang=False)
    h = P_["h"]
    H.set_expression(h, "effort", frame=1)
    hb = P_["hbar"]
    shoot(lambda u, f: Vector((hb.x + 0.55, -1.45, hb.z - 0.15)), lambda u, f: hb + Vector((0, 0, -0.35)), 32.0,
          fstop=2.8, focus=lambda u, f: 1.5)


def f17():   # "Bruno s'arrete a douze. Toi... trente et un": counter board, Bruno wiping his forehead
    S = setup("f17")
    P_ = pullup_set(hero_lift=reps(S.n24, 22, start=1), rival_hang=False)
    S2.build_stopwatch_board(loc=(1.0, -1.2, 0.0), rot_z=math.radians(-15), text="31")
    d = rival((2.3, 0.4), math.radians(-20), "smirk")
    for f in range(1, S.n24 + 1, 2):
        R.pose_wipe_forehead(d["rig"], t=min(1.0, (f - 1) / 30.0))
        R.key_pose(d["rig"], f)
    shoot(lambda u, f: Vector((0.9, -4.6, 1.3)).lerp(Vector((0.8, -4.1, 1.35)), ease(u)),
          lambda u, f: Vector((0.4, -0.4, 1.6)), 24.0, fstop=5.6, focus=lambda u, f: 3.6)


def f18():
    board_shot("f18", "TOI 1 - 3 COLOSSE")
