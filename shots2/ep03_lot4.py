# ep03_lot4.py - Episode 3, lot 4 (5:26-end): the 400 m final at sunset on the wet track, Bruno slips, the hand,
# running together, the photo-finish (torso, not hair), 5-4, handshake, Nadia keeps the post-it.  Shots h01..h24.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep03 import *
from ep03_lot3 import board_shot, key_root, wet, sphere
import sets2 as S2

FIN = 20.0          # finish line x
SUN = dict(mood="sunset", reflections=True)


def track_set(grass=(0.0, 3.0), line=True):
    wet(-45.0, 45.0)
    if line:
        flat_line("Env_FinishLine", FIN, 6.0, 9.0, w=0.14)


def runner_pair(n24, xh0, xr0, vh, vr, h_expr="effort", rival_expr="grin", move=True):
    h = hero((xh0, LANE_H), D90, h_expr, postit=True)
    d = rival((xr0, LANE_R), D90, rival_expr)
    if vh:
        H.walk_cycle(h, 1, n24, speed=vh, direction=(1, 0), stride=1.45, move_root=move, **RUN_H)
    if vr:
        R.walk_cycle(d, 1, n24, speed=vr, direction=(1, 0), stride=2.2, move_root=move, **RUN_R)
    return h, d


def lean(h, f, amount, fwd=Vector((1, 0, 0))):
    """torso dip forward (photo-finish lean)."""
    H.aim_bone(h["rig"], "chest", (fwd * amount + Vector((0, 0, 1)) * (1 - amount)).normalized(), frame=f)


def h01():   # "Il reste une epreuve... le quatre cents metres. Le soleil se couche." low wide sunset
    S = setup("h01", grass=(-20.0, 3.0))
    track_set(line=False)
    flat_line("Env_StartLine", -20.0, 6.0, 9.0)
    h = hero((-20.6, LANE_H), D90, "angry", postit=True)
    d = rival((-20.6, LANE_R), D90, "smirk"); R.pose_stand(d["rig"])
    shoot(lambda u, f: Vector((-10.0, 4.6, 0.35)).lerp(Vector((-12.5, 5.0, 0.45)), ease(u)),
          lambda u, f: Vector((-20.5, 7.6, 1.2)), 24.0, **SUN)


def h02():   # the track is still wet: puddle at their feet, reflections
    S = setup("h02", grass=(-20.0, 3.0))
    track_set(line=False)
    S2.build_wet_track((-23.0, -18.0, 6.3, 8.8), 0.9, seed=8, axis="x", puddle_scale=2.5)
    h = hero((-20.6, LANE_H), D90, "angry", postit=True)
    d = rival((-20.6, LANE_R), D90, "smirk"); R.pose_stand(d["rig"])
    shoot(lambda u, f: Vector((-19.0, 6.4, 0.12)), lambda u, f: Vector((-20.6, 7.6, 0.5)), 26.0, fstop=2.8,
          focus=lambda u, f: 2.0, **SUN)


def h03():   # Nadia taps the post-it: "Le torse, Leo. Pas les cheveux."
    S = setup("h03", grass=(-20.0, 3.0))
    track_set(line=False)
    h = hero((-20.6, LANE_H), D90, "angry", postit=True)
    n = PPL.build_person("coach", location=(-19.9, LANE_H - 0.2, 0.0), rotation_z=-D90 + 0.3, hair="ponytail")
    PPL.pose(n, "stand", frame=1)
    H.set_look(h, 1.0, frame=1)
    shoot(lambda u, f: Vector((-19.3, LANE_H - 2.2, 1.3)).lerp(Vector((-19.4, LANE_H - 1.9, 1.32)), ease(u)),
          lambda u, f: Vector((-20.25, LANE_H, 1.2)), 32.0, fstop=2.8, focus=lambda u, f: 2.2, **SUN)


def h04():   # "Le depart claque. Bruno part fort." side tracking, Bruno pulls ahead
    S = setup("h04", grass=(-16.0, 3.0))
    track_set(line=False)
    h, d = runner_pair(S.n24, -20.6, -20.6, 4.3, 4.9)
    x = lambda f: -20.6 + 4.6 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f) + 0.8, 2.4, 1.1)) + shake(f, 0.008), lambda u, f: Vector((x(f) + 1.0, 7.6, 1.1)),
          26.0, **SUN)


def h05():   # "Toi, tu restes dans sa foulee" behind the hero, low tracking
    S = setup("h05", grass=(-6.0, 3.0))
    track_set(line=False)
    h, d = runner_pair(S.n24, -10.0, -8.8, 4.6, 4.6)
    x = lambda f: -10.0 + 4.6 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f) - 2.6, LANE_H - 0.5, 0.6)), lambda u, f: Vector((x(f) + 3.0, 7.7, 1.2)), 24.0,
          **SUN)


def h06():   # the last bend: front low, both straining
    S = setup("h06", grass=(0.0, 3.0))
    track_set(line=False)
    h, d = runner_pair(S.n24, -6.0, -5.4, 4.6, 4.6)
    x = lambda f: -6.0 + 4.6 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f) + 6.0, 7.6, 0.45)) + shake(f, 0.012), lambda u, f: Vector((x(f) + 0.3, 7.6, 1.2)),
          22.0, fstop=4.0, focus=lambda u, f: 5.8, **SUN)


def h07():   # hero close-up: lungs burning, every step weighs a tonne
    S = setup("h07", grass=(4.0, 3.0))
    track_set(line=False)
    h, d = runner_pair(S.n24, 0.0, 0.7, 4.4, 4.4, h_expr="exhausted")
    H.set_expression(h, "exhausted", frame=1); H.set_expression(h, "effort", frame=70)
    x = lambda f: 4.4 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f) + 2.2, LANE_H - 0.7, 1.35)), lambda u, f: Vector((x(f), LANE_H, 1.38)), 34.0,
          fstop=2.8, focus=lambda u, f: 2.3, **SUN)


def h08():   # "Et puis... il glisse sur une flaque." Bruno slips and crashes down (slow motion)
    S = setup("h08", grass=(6.0, 3.0))
    track_set(line=False)
    S2.build_wet_track((5.0, 11.0, 7.4, 8.9), 0.95, seed=12, axis="x", puddle_scale=2.0)
    d = rival((4.0, LANE_R), D90, "grin")
    SLIP, DOWN = 22, 60
    R.walk_cycle(d, 1, SLIP, speed=1.8, direction=(1, 0), stride=2.2, move_root=False, **RUN_R)
    rt = d["root"]
    for f in range(1, S.n24 + 1):
        if f <= SLIP:
            x, z, a = 4.0 + 1.8 * (f - 1) / 24.0, 0.0, 0.0
        else:
            k = ease((f - SLIP) / float(DOWN - SLIP))
            x = 4.0 + 1.8 * (SLIP - 1) / 24.0 + 1.6 * k
            z = 0.12 * math.sin(math.pi * min(1.0, k * 1.3))
            a = math.radians(-82) * k                     # feet fly forward: falls on his back
        key_root(rt, f, (x, LANE_R, z), (a, 0, D90))
    R.set_expression(d, "grin", frame=1); R.set_expression(d, "smirk", frame=SLIP)
    h = hero((1.5, LANE_H), D90, "effort", postit=True)
    H.walk_cycle(h, 1, S.n24, speed=1.6, direction=(1, 0), stride=1.45, **RUN_H)
    shoot(lambda u, f: Vector((6.6, 4.0, 0.5)) + (shake(f, 0.03 * math.exp(-(f - DOWN) / 5)) if f >= DOWN else Vector()),
          lambda u, f: Vector((6.4, LANE_R, 0.9)), 28.0, **SUN)


def bruno_down(x=7.6):
    """Bruno on his back on the wet track, holding his ankle."""
    d = rival((x, LANE_R), D90, "smirk")
    R.pose_stand(d["rig"])
    rt = d["root"]
    rt.location = (x, LANE_R, 0.25); rt.rotation_euler = (math.radians(-80), 0, D90)
    for s in ("L", "R"):
        H.aim_bone(d["rig"], "upper_arm." + s, Vector((0.6, 0, -0.5)))
        H.aim_bone(d["rig"], "forearm." + s, Vector((0.9, 0, -0.2)))
    H.aim_bone(d["rig"], "thigh.R", Vector((0.9, 0, 0.45)))
    R.key_pose(d["rig"], 1)
    return d


def h09():   # Bruno holding his ankle
    S = setup("h09", grass=(6.0, 3.0))
    track_set(line=False)
    d = bruno_down()
    hd = head_of(d["rig"])
    shoot(lambda u, f: (hd + Vector((0.9, -1.7, 0.6))).lerp(hd + Vector((0.8, -1.5, 0.55)), ease(u)),
          lambda u, f: hd + Vector((0.5, 0, -0.05)), 30.0, fstop=2.8, focus=lambda u, f: 1.9, **SUN)


def h10():   # "Devant toi, la ligne d'arrivee." behind the stopped hero, finish line ahead
    S = setup("h10", grass=(12.0, 3.0))
    track_set()
    h = hero((10.5, LANE_H), D90, "effort", postit=True)
    breathe(h["rig"], "chest", 1, S.n24, amp=0.04, rate=3.0)
    shoot(lambda u, f: Vector((8.0, LANE_H - 1.0, 1.65)).lerp(Vector((8.4, LANE_H - 1.0, 1.65)), ease(u)),
          lambda u, f: Vector((FIN, LANE_H, 0.6)), 26.0, fstop=5.6, focus=lambda u, f: 9.0, **SUN)


def h11():   # "Derriere toi, ton adversaire au sol." the hero looks back over his shoulder
    S = setup("h11", grass=(10.0, 3.0))
    track_set()
    h = hero((10.5, LANE_H), D90, "one_eye_half", postit=True)
    hb = h["rig"].pose.bones["head"]
    hb.rotation_mode = "XYZ"
    H.set_look(h, -1.0, frame=24)
    for f, a in ((1, 0), (14, 0), (30, 35)):
        hb.rotation_euler = (0, 0, math.radians(a)); hb.keyframe_insert("rotation_euler", frame=f)
    d = bruno_down()
    shoot(lambda u, f: Vector((12.6, LANE_H - 1.0, 1.3)), lambda u, f: Vector((9.6, LANE_H + 0.2, 1.0)), 30.0,
          fstop=4.0, focus=lambda u, f: 2.3, **SUN)


def h12():   # the choice: extreme close-up on the eyes
    S = setup("h12", grass=(10.0, 3.0))
    track_set()
    h = hero((10.5, LANE_H), D90, "one_eye_half", postit=True)
    try:
        H.set_eye_detail(h, True, iris="stadium")
    except Exception:
        pass
    H.set_expression(h, "one_eye_half", frame=1); H.set_expression(h, "angry", frame=70)
    shoot(lambda u, f: Vector((11.25, LANE_H - 0.05, 1.42)).lerp(Vector((11.15, LANE_H - 0.04, 1.42)), ease(u)),
          lambda u, f: Vector((10.5, LANE_H, 1.42)), 40.0, fstop=2.0, focus=lambda u, f: 0.7, **SUN)


def h13():   # "Tu t'arretes. Tu lui tends la main." the hero walks back and reaches down
    S = setup("h13", grass=(8.0, 3.0))
    track_set()
    d = bruno_down()
    h = hero((10.2, LANE_H + 0.3), -D90, "neutral", postit=True)
    H.walk_cycle(h, 1, 40, speed=0.9, direction=(-1, 0), heavy=False)
    for f in (44, 60):
        H.aim_bone(h["rig"], "upper_arm.R", Vector((-0.6, 0.5, -0.4)), frame=f)
        H.aim_bone(h["rig"], "forearm.R", Vector((-0.7, 0.6, -0.3)), frame=f)
    shoot(lambda u, f: Vector((8.8, 4.4, 1.2)), lambda u, f: Vector((8.9, LANE_H + 0.4, 0.7)), 26.0, **SUN)


def h14():   # Bruno looks up: "Pourquoi tu fais ca, petit ?"
    S = setup("h14", grass=(8.0, 3.0))
    track_set()
    d = bruno_down()
    hd = head_of(d["rig"])
    shoot(lambda u, f: hd + Vector((0.9, -0.9, 0.9)), lambda u, f: hd, 34.0, fstop=2.8, focus=lambda u, f: 1.5, **SUN)


def h15():   # low heroic angle on the hero, hand held out, sunset behind: "Parce que personne n'abandonne."
    S = setup("h15", grass=(8.0, 3.0))
    track_set()
    h = hero((8.9, LANE_H + 0.5), -D90 + 0.3, "angry", postit=True)
    H.aim_bone(h["rig"], "upper_arm.R", Vector((-0.6, 0.5, -0.4)), frame=1)
    H.aim_bone(h["rig"], "forearm.R", Vector((-0.7, 0.6, -0.3)), frame=1)
    shoot(lambda u, f: Vector((7.8, LANE_H + 0.9, 0.35)).lerp(Vector((7.9, LANE_H + 0.8, 0.4)), ease(u)),
          lambda u, f: Vector((8.9, LANE_H + 0.5, 1.45)), 24.0, fstop=2.8, focus=lambda u, f: 1.6, **SUN)


def h16():   # "Vous repartez... ensemble. Cote a cote." front wide, Bruno limping beside the hero
    S = setup("h16", grass=(12.0, 3.0))
    track_set()
    h, d = runner_pair(S.n24, 8.0, 8.0, 2.4, 2.4, h_expr="effort", rival_expr="smirk")
    x = lambda f: 8.0 + 2.4 * (f - 1) / 24.0
    shoot(lambda u, f: Vector((x(f) + 7.0, 7.6, 0.8)), lambda u, f: Vector((x(f), 7.6, 1.3)), 26.0, **SUN)


def h17():   # the stadium roars
    S = setup("h17")
    shoot(lambda u, f: Vector((lerp(-4.0, 4.0, ease(u)), 3.5, 1.1)) + shake(f, 0.015),
          lambda u, f: Vector((lerp(-6.0, 6.0, ease(u)), 30.0, 8.5)), 30.0, mood="sunset")


def h18():   # "A un metre de la ligne... tu jettes ton torse en avant." side at the line
    S = setup("h18", grass=(FIN, 3.0))
    track_set()
    v = 2.6
    h, d = runner_pair(S.n24, FIN - v * (S.n24 - 20) / 24.0, FIN - v * (S.n24 - 20) / 24.0 + 0.15, v, v)
    for f, a in ((1, 0.0), (S.n24 - 30, 0.0), (S.n24 - 18, 0.75), (S.n24, 0.8)):
        lean(h, f, a)
    xh = lambda f: FIN - v * (S.n24 - 20) / 24.0 + v * (f - 1) / 24.0
    shoot(lambda u, f: Vector((min(xh(f), FIN) + 0.4, 3.0, 1.1)), lambda u, f: Vector((min(xh(f), FIN) + 0.2, 7.6, 1.0)),
          30.0, **SUN)


def finish_pose(frozen=True):
    """both at the line: the hero's torso a hair ahead (photo-finish)."""
    h = hero((FIN - 0.08, LANE_H), D90, "effort", postit=True)
    H.walk_cycle(h, 1, 12, speed=2.6, direction=(1, 0), stride=1.45, move_root=False, **RUN_H)
    lean(h, 1, 0.8); lean(h, 400, 0.8)
    d = rival((FIN - 0.32, LANE_R), D90, "smirk")
    R.walk_cycle(d, 1, 12, speed=2.6, direction=(1, 0), stride=2.2, move_root=False, **RUN_R)
    return h, d


def h19():   # photo-finish: near-frozen slow motion exactly on the line axis, flash
    S = setup("h19", grass=(FIN, 3.0))
    track_set()
    h, d = finish_pose()
    shoot(lambda u, f: Vector((FIN, 2.6, 1.1)).lerp(Vector((FIN, 3.4, 1.1)), ease(u)),
          lambda u, f: Vector((FIN, 7.6, 1.0)), 30.0, **SUN)


def h20():   # on the screen: the spikes cross first... but it's the torso: push from the hair to the chest
    S = setup("h20", grass=(FIN, 3.0))
    track_set()
    h, d = finish_pose()
    def tgt(u, f):
        k = ease((u - 0.55) / 0.25)
        return Vector((FIN + 0.1, LANE_H, 1.75)).lerp(Vector((FIN, LANE_H, 0.95)), k)
    shoot(lambda u, f: Vector((FIN, LANE_H - lerp(3.2, 1.6, ease(u)), lerp(1.6, 1.1, ease(u)))), tgt,
          lambda u, f: lerp(30.0, 40.0, u), **SUN)


def h21():
    board_shot("h21", "TOI 5 - 4 COLOSSE", mood="sunset")


def h22():   # Bruno laughs and crushes the hero's hand: "Petit... en fait, c'est toi le plus grand."
    S = setup("h22", grass=(FIN + 3, 3.0))
    track_set()
    h = hero((FIN + 2.6, LANE_H + 0.2), D90, "angry", postit=True)
    d = rival((FIN + 3.6, LANE_H + 0.35), -D90, "grin"); R.pose_stand(d["rig"])
    C = Vector((FIN + 3.05, LANE_H + 0.2, 1.0))
    H.aim_bone(h["rig"], "upper_arm.R", C - head_of(h["rig"], "upper_arm.R") + Vector((0, 0, -0.15)), frame=1)
    H.aim_bone(h["rig"], "forearm.R", C - head_of(h["rig"], "forearm.R"), frame=1)
    H.aim_bone(d["rig"], "upper_arm.R", C - head_of(d["rig"], "upper_arm.R") + Vector((0, 0, -0.2)), frame=1)
    H.aim_bone(d["rig"], "forearm.R", C - head_of(d["rig"], "forearm.R"), frame=1)
    H.set_expression(h, "surprised", frame=20); H.set_expression(h, "angry", frame=40)
    try:
        H.set_blush(h, 0.0, frame=1); H.set_blush(h, 0.8, frame=110)
    except Exception:
        pass
    shoot(lambda u, f: Vector((FIN + 3.0, LANE_H - 3.0, 0.7)).lerp(Vector((FIN + 3.0, LANE_H - 2.4, 0.8)), ease(u)),
          lambda u, f: Vector((FIN + 3.05, LANE_H + 0.3, 1.45)), 24.0, fstop=4.0, focus=lambda u, f: 2.8, **SUN)


def h23():   # Nadia peels the post-it off and pockets it
    S = setup("h23", grass=(FIN + 3, 3.0))
    track_set()
    h = hero((FIN + 2.6, LANE_H + 0.2), D90, "neutral", postit=True)
    po = bpy.data.objects.get("Hero_PostIt")
    for o in [po] + list(po.children):
        o.hide_render = False; o.keyframe_insert("hide_render", frame=1)
        o.hide_render = True; o.keyframe_insert("hide_render", frame=54)
    n = PPL.build_person("coach", location=(FIN + 3.4, LANE_H - 0.1, 0.0), rotation_z=-D90 + 0.4, hair="ponytail",
                         expression="smile")
    PPL.pose(n, "stand", frame=1)
    H.set_look(h, 1.0, frame=1)
    shoot(lambda u, f: Vector((FIN + 3.0, LANE_H - 2.6, 1.3)).lerp(Vector((FIN + 3.0, LANE_H - 2.1, 1.3)), ease(u)),
          lambda u, f: Vector((FIN + 3.0, LANE_H, 1.2)), 30.0, fstop=2.8, focus=lambda u, f: 2.3, **SUN)


def h24():   # "Abonne-toi pour plus de Et si..." pull out wide over the sunset stadium
    S = setup("h24", variant="aerial")
    shoot(lambda u, f: Vector((-30, -60, 18)).lerp(Vector((-48, -82, 36)), ease(u)),
          lambda u, f: Vector((0, -10, 2)).lerp(Vector((0, -19, 0)), ease(u)), lambda u, f: lerp(26, 22, u),
          mood="sunset", comp=dict(haze=0.3, haze_start=40.0, haze_end=260.0))
