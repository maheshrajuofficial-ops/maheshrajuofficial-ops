"""Chapter 32: Council Of The Unlikely. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, crowd, lake, tom, unwept, JH, CALM, BLANK, FLAT, SOFT,
                           WORRY, WIDE, HARD, SMIRK, GOLDC, VIO, WHITE, ribbon)
from chapters.ch30 import J, JE, knot
from chapters.ch31 import steam, rock_edge, count, bubbles, jag
import random

VI = VIOL
JK, JF = "wren_tunic", "wren_exile"
GL = "#ffd56b"
E_N = dict(eyes="normal", mouth="flat", brow="flat")
E_S = dict(eyes="normal", mouth="frown", brow="soft")
E_W = dict(eyes="normal", mouth="frown", brow="worried")
E_G = dict(eyes="wide", mouth="open", brow="worried")
E_SM = dict(eyes="normal", mouth="smile", brow="soft")
E_SMK = dict(eyes="normal", mouth="smirk", brow="soft")
E_SH = dict(eyes="normal", mouth="open", brow="angry")
E_HL = dict(eyes="half", mouth="flat", brow="flat")
LT = dict(dusk=VI)


def lt(mood):
    return light_for(mood) or VI


def smoke(x, y, n=4, seed=1, op=.35):
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        g += E(x + rnd.uniform(-16, 40) + i * 8, y - i * 30, 22 + i * 8, 14 + i * 5, "#c8c0d0", op=op - i * .06, flt="blur8")
    return g


def banners(h, seed=1, n=6, ly=.0):
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        x = 60 + i * (W - 120) / (n - 1) + rnd.uniform(-10, 10)
        ln = h * rnd.uniform(.3, .42)
        col = rnd.choice(["#6a645e", "#5a4e48", "#7a746c"])
        g += P(f"M {x - 22:.0f},0 L {x + 22:.0f},0 L {x + 22:.0f},{ln:.0f} L {x:.0f},{ln - 18:.0f} L {x - 22:.0f},{ln:.0f} Z", col, stroke="#1a1410", sw=2, op=.85)
        g += R(x - 22, 0, 44, 8, "#2a2018") + P(f"M {x:.0f},14 L {x:.0f},{ln - 30:.0f}", stroke="#b8a888", sw=2, op=.4)
    return g


def hall(h, seed=1, mood="dusk", crowd_n=14, crowd_y=.9, tint=.1, bn=True):
    """The council granary hall: beams, fires, banners of old Vigil cloth, a crowd of silhouettes."""
    H = 560 if h <= 560 else (700 if h <= 700 else 800)
    cid = uid("hc")
    base = reuse("hallbg", (H, seed % 2), lambda: loc_granary(W, H, seed=seed % 2 + 1, fires=3))
    g = f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{W}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})"><g transform="translate(0,{h - H})">{base}</g></g>'
    if bn:
        g += banners(h, seed)
    if crowd_n:
        g += crowd(crowd_n, 20, W - 20, h * crowd_y, .62, seed=seed, col="#0e0810", rows=2)
    if mood in ("violet",):
        g += rglow(400, h * .5, 400, "#8a5cff", .18)
    if tint:
        g += dim(h, tint)
    return g


def table(h, y=.82, col="#2a1c14", w=W):
    return R(0, h * y, w, h * (1 - y) + 4, col) + R(0, h * y, w, 5, "#7a5a3a", op=.8) + R(0, h * y + 5, w, 3, "#000", op=.4)


def seven_seats(h, y):
    g = ""
    for i in range(7):
        x = 70 + i * 110
        g += R(x - 24, y - 70, 48, 70, "#1c120c", stroke="#4a3220", sw=2, rx=6)
    return g


def pane(h, jag_n=0):
    return ""


def wall(x0, x1, ybase, rows=5, seed=1, col="#3a3640", hi="#6a6670"):
    rnd = random.Random(seed)
    g = ""
    bh = 34
    for r in range(rows):
        x = x0 - rnd.uniform(0, 40)
        y = ybase - (r + 1) * bh
        while x < x1:
            w = rnd.uniform(60, 110)
            g += P(f"M {x:.0f},{y + bh:.0f} L {x + 4:.0f},{y + 4:.0f} L {x + w * .5:.0f},{y:.0f} L {x + w - 4:.0f},{y + 5:.0f} L {x + w:.0f},{y + bh:.0f} Z",
                   col, stroke="#0c0a10", sw=2)
            g += P(f"M {x + 6:.0f},{y + 6:.0f} L {x + w * .5:.0f},{y + 2:.0f}", stroke=hi, sw=2, op=.5)
            x += w + 2
    return g


def boulder(x, y, r=60, col="#46424c"):
    return P(f"M {x - r:.0f},{y + r * .5:.0f} L {x - r * .8:.0f},{y - r * .4:.0f} L {x - r * .2:.0f},{y - r * .8:.0f} L {x + r * .6:.0f},{y - r * .6:.0f} L {x + r:.0f},{y + r * .1:.0f} L {x + r * .7:.0f},{y + r * .6:.0f} Z",
             col, stroke="#0c0a10", sw=3) + P(f"M {x - r * .6:.0f},{y - r * .3:.0f} L {x:.0f},{y - r * .7:.0f}", stroke="#8a8694", sw=3, op=.5)


def crane(x, gy, hh=340, lift=0.0):
    """Wooden pulley crane with a rope, a hook, and a boulder hanging at height `lift` (0..1)."""
    g = P(f"M {x},{gy} L {x},{gy - hh}", stroke="#2a1c14", sw=16) + P(f"M {x},{gy - hh} L {x + 150},{gy - hh + 20}", stroke="#2a1c14", sw=12)
    g += P(f"M {x},{gy - hh * .45} L {x + 120},{gy - hh + 24}", stroke="#2a1c14", sw=7)
    g += E(x + 150, gy - hh + 20, 12, 12, "#4a3a2a", stroke="#9a7a4a", sw=3)
    by = gy - 60 - lift * 150
    g += P(f"M {x + 150},{gy - hh + 30} L {x + 150},{by - 50}", stroke="#8a7a5a", sw=3)
    g += boulder(x + 150, by, 52)
    return g


def count(x, y, size=60, op=1.0, glow=True):
    g = T(x, y, "FINAL TALLY — 7 DAYS", size, GL, font="VT323", anchor="middle", op=op, flt="glow" if glow else None)
    return rglow(x, y - size * .3, size * 5, GL, .22 * op) + g


def pt(*a, **k):
    return panel(*a, **k)


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = lake(h, 321, "dawn", .55)
    g += P(f"M 0,{h * .3} L 250,{h * .18} L 330,{h * .62} L 280,{h * .95} L 0,{h * .95} Z", "#1a1220") + P(f"M 330,{h * .62} L 280,{h * .95}", stroke="#d8a080", sw=3, op=.5)
    g += R(0, h * .88, W, h * .12, "#120c10")
    g += crane(430, h * .9, 360, .5)
    g += sil([(60, h * .96, .5), (130, h * .965, .5), (200, h * .955, .5), (700, h * .965, .5), (770, h * .96, .5)], "#1c1218")
    g += shadow(520, h * .9, 60, .5)
    g += fig("wren_tunic", "wren_exile", 540, h * .94, .45, JE(dict(eyes="normal", brow="flat")), rim="#9a7bff", lit=VI)
    g += hd("moth", 540, h * .94 - 965 * .45 - 55, .26, E_SM, VI, body=True)
    g += fig("mags", "mags", 680, h * .95, .42, E_SM, rim="#ffc8a0", lit=DAWN)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40), (3, 22, 30), (63, 3, 34), (3, 40, 30)])


# ---------------------------------------------------------------- P2
def p2():
    h = 560
    g = lake(h, 322, "dusk", .5) + R(0, h * .88, W, h * .12, "#120c10")
    g += P(f"M 0,{h * .1} L 200,{h * .05} L 260,{h * .88} L 0,{h * .88} Z", "#140e18")
    g += wall(10, 560, h * .9, 4, 2)
    g += rglow(600, h * .3, 240, "#c87a6a", .25)
    s, zone = shot_bust(JK, h, JE(dict(eyes="normal", brow="flat")), VI, side=1, s=1.5)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="left", at=[(3, 4, 40), (3, 22, 40)])


# ---------------------------------------------------------------- P3
def p3():
    h = 700
    g = loc_sewer_tunnel(W, h, seed=323) + dim(h, .1)
    g += rain(W, h, n=70, color="#b8c8e6", op=.3, seed=3)
    s, zone = shot_two("otto", "fennick", h, dict(E_G, wet=True), dict(E_W, wet=True), VI, swap=False)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(4, 3, 62)])


# ---------------------------------------------------------------- P4
def p4():
    h = 520
    g = hall(h, 324, tint=.35, crowd_n=0)
    s, zone = shot_close("vesk", h, E_N, lt("dusk"), side=-1)
    g += s + smoke(300, h * .5, 5, 4) + vignette(W, h, .6)
    return pt(h, g, zone="right", at=[(52, 10, 42)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = hall(h, 325, "violet", 16, .94, tint=.1)
    ty = h * .8
    g += seven_seats(h, ty - 20)
    g += table(h, .8)
    g += fig("vesk", "vesk", 400, h * .8, .5, E_N, rim="#9a7bff", lit=VI)
    g += table(h, .8)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(4, 3, 46), (50, 3, 46)])


# ---------------------------------------------------------------- P6
def p6():
    h = 520
    g = hall(h, 326, "violet", 0, tint=.2)
    g += crowd(9, 30, 770, h * .96, 1.2, 6, "#0a060c", rows=2)
    g += sil([(120, h * .82, .6), (680, h * .84, .6)], "#2a1a4a")
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    g = hall(h, 327, "dusk", 8, .72, tint=.15)
    g += tom(700, h * .72, .36)
    ty = h * .8
    g += table(h, .83)
    cast = [("vesk", 120, E_N), ("otto", 255, E_SM), ("dorian", 400, E_N), ("iona", 540, E_S), ("june", 650, E_SM)]
    out = ""
    for k, x, e in cast:
        out += hd(k, x, h * .74, .55, e, VI)
    g += out + table(h, .83) + vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P8
def p8():
    h = 480
    g = hall(h, 328, "dusk", 0, tint=.4) + table(h, .55)
    s, zone = shot_hand(h, "fist", x=400, y=h * .08, s=3.0, ang=0, lit=VI)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P9
def p9():
    h = 760
    g = hall(h, 329, "dusk", 10, .93, tint=.3) + table(h, .86)
    s, zone = shot_hero(JK, JF, h, JE(dict(eyes="normal", brow="flat")), VI, x=230)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="right", at=[(48, 6, 46), (48, 22, 46)])


# ---------------------------------------------------------------- P10
def p10():
    h = 700
    g = hall(h, 330, "dusk", 12, .96, tint=.45)
    s, zone = shot_close(JK, h, JE(dict(eyes="normal", brow="flat")), VI, side=-1)
    g += s + vignette(W, h, .65)
    return pt(h, g, zone=zone, at=[(50, 5, 46), (50, 40, 46)])


# ---------------------------------------------------------------- P11
def p11():
    h = 700
    g = hall(h, 331, "violet", 0, tint=.25)
    g += hd("x_citizen_m", 90, h * .3, .6, E_G, VI) + hd("x_elder", 700, h * .26, .6, E_G, VI) + hd("x_citizen_f", 200, h * .12, .5, dict(E_G, sweat=True), VI)
    g += crowd(9, 20, W - 20, h * .55, .8, 11, "#0e0810", rows=2)
    s, zone = shot_two(JK, "june", h, JE(dict(eyes="normal", brow="soft")), dict(eyes="normal", mouth="flat", brow="soft"), VI)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 560
    g = hall(h, 332, "dusk", 0, tint=.4)
    s, zone = shot_bust("vesk", h, E_HL, VI, side=1, s=1.6)
    g += s + smoke(520, h * .45, 5, 12) + vignette(W, h, .6)
    return pt(h, g, zone="left")


# ---------------------------------------------------------------- P13
def p13():
    h = 480
    g = hall(h, 333, "fire", 0, tint=.3) + rglow(400, h * .8, 400, "#ff7a1a", .2)
    g += tom(690, h + 330, .5)
    g += hd("iona", 150, h * .68, .85, dict(eyes="normal", mouth="grit", brow="worried"), VI)
    g += hd("dorian", 410, h * .7, .85, dict(eyes="normal", mouth="flat", brow="sharp"), VI)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(2, 3, 28), (36, 3, 30), (66, 3, 32)])


# ---------------------------------------------------------------- P14
def p14():
    h = 700
    g = hall(h, 334, "dusk", 10, .95, tint=.2)
    g += R(300, h * .8, 100, 12, "#2a1c14") + R(310, h * .8, 8, 100, "#2a1c14") + R(382, h * .8, 8, 100, "#2a1c14")
    g += hd("otto", 350, h * .55, 1.3, E_SH, VI)
    g += G(R(-26, -34, 52, 38, "#7a3a2a", stroke="#1a0c08", sw=3) + R(-20, -30, 6, 30, "#d8c8a8"), 480, h * .3, 1.5, rot=-12)
    g += crowd(8, 20, W - 20, h * .97, .8, 14, "#0a060c", rows=2) + vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(52, 4, 44), (52, 20, 44)])


def rhand(x, y, s=1.4, side=1, ang=180, pose="open", lit=None, skin="#e9e3ec", arm=None, sleeve="#262a3a"):
    """Hand insert; a sleeved forearm runs off the panel opposite the fingers (arm=0 hides it)."""
    from cast import kit
    arm = 1600 / s if arm is None else arm
    def mk():
        L = kit.norm_lit(lit)
        sk = kit.skin_tones(skin, L)
        return kit.hand(0, 0, pose=pose, side=side, s=s, ang=ang, col=skin, sk=sk, L=L, arm=arm, sleeve=sleeve)
    return f'<g transform="translate({x},{y})">' + reuse("rh32", (pose, side, s, ang, skin, str(lit), arm, sleeve), mk) + '</g>'


def clipg(h, c):
    cid = uid("cg")
    return f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{W}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{c}</g>'


def page(x, y, w, hh, rot=0, lines=6, seed=1):
    rnd = random.Random(seed)
    g = R(0, 0, w, hh, "#d8ccb0", stroke="#3a2a1a", sw=3) + R(0, 0, 10, hh, "#a89878", op=.6)
    for i in range(lines):
        y0 = 20 + i * (hh - 36) / lines
        g += P(f"M 22,{y0:.0f} l {rnd.uniform(w * .4, w - 40):.0f},{rnd.uniform(-2, 2):.0f}", stroke="#3a2a1a", sw=2.4, op=.7)
    return G(g, x, y, 1, rot=rot)


def crown(x, y, s=1.0):
    """Braided ashcap-bread crown studded with glowing lampcaps; (x, y) = base centre."""
    g = E(0, 0, 150, 26, "#8a2a3a", stroke="#3a0c18", sw=3) + E(0, -8, 140, 20, "#a8384a")
    g += P("M -110,-8 Q -100,-90 -60,-70 L -30,-120 L 0,-76 L 30,-120 L 60,-70 Q 100,-90 110,-8 Z", "#7a6a58", stroke="#2a2018", sw=4)
    for i in range(7):
        xx = -96 + i * 32
        g += P(f"M {xx},-14 q 16,-30 32,0", stroke="#a89878", sw=4, op=.8)
    for xx, yy in ((-60, -70), (0, -78), (60, -70), (-100, -22), (100, -22), (-30, -118), (30, -118)):
        g += E(xx, yy, 7, 6, "#bffcff", flt="glow", op=.95) + rglow(xx, yy, 28, "#7fe8ff", .4)
    return G(g, x, y, s)


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = hall(h, 335, "dusk", 0, tint=.4) + table(h, .35, "#2a1c14")
    g += R(0, h * .35, W, h * .65, "#241812") + rglow(400, h * .6, 420, "#ffb35a", .22)
    g += page(150, 120, 400, 330, -6, 9, 15) + page(420, 210, 300, 330, 7, 7, 16)
    g += P("M 190,170 q 50,-16 120,2", stroke="#7a2a2a", sw=5, op=.8) + P("M 195,176 q 60,-10 110,4", stroke="#7a2a2a", sw=3, op=.6)
    g += G(R(0, 0, 150, 12, "#5a3a22") + E(150, 6, 6, 6, "#2a1a10"), 480, 470, 1, rot=-28)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top", at=None)


# ---------------------------------------------------------------- P16
def p16():
    h = 480
    g = hall(h, 336, "dusk", 0, tint=.5)
    s, zone = shot_eyes(JK, h, JE(dict(eyes="wide", brow="worried")), VI)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone=zone)


# ---------------------------------------------------------------- P17
def p17():
    h = 620
    g = hall(h, 337, "dusk", 0, tint=.2)
    g += crowd(10, 20, W - 20, h * .6, 1.0, 17, "#0e0810", rows=2)
    for k, x, y, sc, e in (("x_citizen_m", 110, .66, .85, E_S), ("x_citizen_f", 330, .72, .95, E_SM), ("x_elder", 560, .68, .9, E_S), ("x_student_m", 720, .78, .8, E_W)):
        g += hd(k, x, h * y, sc, e, VI)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(4, 3, 50), (46, 3, 50)])


# ---------------------------------------------------------------- P18
def p18():
    h = 600
    g = hall(h, 338, "dusk", 0, tint=.35) + table(h, .9)
    g += hd("otto", 160, h * .72, .8, E_S, VI) + hd(JK, 430, h * .73, .8, JE(dict(eyes="half", brow="soft")), VI) + hd("june", 690, h * .76, .72, dict(eyes="half", mouth="smile", brow="soft"), VI)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(4, 3, 40), (50, 3, 44), (46, 26, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 480
    g = hall(h, 339, "white", 0, tint=0) + R(0, 0, W, h, "#e8ecff", op=.35) + rglow(400, h * .4, 400, "#ffffff", .5)
    g += hd("mags", 220, h * .62, .8, E_SM, VI) + hd(JK, 600, h * .66, .8, JE(dict(eyes="half", brow="flat")), VI)
    g += crown(400, h * .98, .9) + vignette(W, h, .4)
    return pt(h, g, zone="top", at=[(3, 3, 36), (60, 3, 36), (3, 24, 36)])


# ---------------------------------------------------------------- P20
def p20():
    h = 560
    g = hall(h, 340, "dusk", 0, tint=.45) + table(h, .62)
    g += crown(400, h * .86, 1.9) + vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P21
def p21():
    h = 560
    g = hall(h, 341, "dusk", 0, tint=.4)
    s, zone = shot_close(JK, h, JE(dict(eyes="half", brow="flat")), VI, side=1)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone=zone)


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = hall(h, 342, "dusk", 12, .97, tint=.25)
    g += fig("vesk", "vesk", 560, h * .96, .62, E_N, rim="#9a7bff", lit=VI)
    g += smoke(540, h * .26, 4, 22) + vignette(W, h, .55)
    return pt(h, g, zone="left", at=[(3, 5, 44), (3, 25, 44)])


# ---------------------------------------------------------------- P23
def p23():
    h = 720
    g = hall(h, 343, "dusk", 0, tint=.25, bn=True)
    g += crowd(14, 20, W - 20, h * .96, 1.3, 23, "#0a060c", rows=2)
    for i, (x, y, s, sd) in enumerate(((90, 560, 1.5, 1), (200, 500, 1.7, -1), (300, 590, 1.4, 1), (410, 520, 1.6, -1), (500, 600, 1.4, 1), (600, 480, 1.7, -1), (710, 560, 1.5, 1))):
        g += rhand(x, y, s, sd, 180, "open", VI, arm=700, sleeve="#3a2a30")
    g += tom(120, h * .98, .55) + R(0, 0, 0, 0, "#000")
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = hall(h, 344, "dusk", 8, .86, tint=.35)
    g += hd("kit", 280, h * .56, 1.15, dict(eyes="dead", mouth="flat", brow="flat"), VI)
    g += rhand(520, h * .5, 1.3, -1, 176, "open", VI, arm=700, sleeve="#5a4a50")
    g += hd("moth", 560, h * .78, .72, dict(eyes="normal", mouth="smile", brow="soft"), VI)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P25
def p25():
    h = 520
    g = hall(h, 345, "dusk", 0, tint=.45)
    s, zone = shot_bust(JK, h, JE(dict(eyes="half", brow="soft")), VI, side=-1, s=1.5)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone=zone)


# ---------------------------------------------------------------- P26
def p26():
    h = 620
    g = hall(h, 346, "dusk", 0, tint=.35) + table(h, .84)
    g += hd(JK, 610, h * .66, .8, JE(dict(eyes="half", brow="worried")), VI)
    g += hd("otto", 250, h * .72, 1.15, dict(E_SM, look=(0, 4)), VI)
    g += page(70, h * .9, 200, 140, -5, 5, 26) + vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(4, 3, 55), (50, 3, 46), (4, 22, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 700
    g = hall(h, 347, "dusk", 0, tint=.3, bn=False)
    g += R(0, h * .18, W, 54, "#2a1a10", stroke="#0a0604", sw=3) + R(0, h * .18, W, 5, "#8a6a42", op=.7)
    g += R(260, h * .18 + 54, 280, h * .8, "#0a0606") + rglow(400, h * .7, 260, "#ffb35a", .3)
    g += R(250, h * .18 + 54, 14, h * .8, "#2a1a10") + R(536, h * .18 + 54, 14, h * .8, "#2a1a10")
    for i in range(8):
        g += P(f"M {330 + i * 18},{h * .18 + 18} l 6,14", stroke="#f0d8a0", sw=2, op=.5)
    g += shadow(400, h * .97, 90, .6) + fig("vesk", "vesk", 400, h * .97, .62, E_N, rim="#9a7bff", lit=VI)
    zone = "left"
    g += vignette(W, h, .55)
    return pt(h, g, zone="left", at=[(3, 4, 42)])


# ---------------------------------------------------------------- P28
def p28():
    h = 640
    g = vgrad(W, h, [(0, "#2a1a10"), (.5, "#3a2616"), (1, "#1a0e08")])
    rnd = random.Random(28)
    for i in range(30):
        y = rnd.uniform(0, h)
        g += P(f"M 0,{y:.0f} q 200,{rnd.uniform(-12, 12):.0f} 400,0 t 400,0", stroke="#120a06", sw=rnd.uniform(1, 3), op=.5)
    g += R(0, 0, W, 8, "#8a6a42", op=.6) + R(0, h - 10, W, 10, "#000", op=.5)
    g += rglow(400, h * .5, 360, "#ffb35a", .25) + vignette(W, h, .7)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P29
def p29():
    h = 700
    g = hall(h, 349, "violet", 0, tint=.1)
    g += crowd(12, 20, W - 20, h * .94, 1.2, 29, "#0a060c", rows=2)
    g += sil([(120, h * .9, .8), (690, h * .9, .8)], "#2a1a4a")
    for x, y, sc, ex in ((110, .5, .7, E_SM), (690, .46, .7, E_SM), (250, .72, .7, E_SM)):
        g += hd("x_citizen_f" if x < 300 else "x_citizen_m", x, h * y, sc, ex, VI)
    s, zone = shot_bust(JK, h, JE(dict(eyes="half", brow="soft", look=(0, -4))), VI, side=1, s=1.6)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 4, 42), (3, 20, 42)])


def notebooks(y, seed=1, n=4):
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        x = 60 + i * 190 + rnd.uniform(-20, 20)
        g += G(R(0, 0, 150, 100, rnd.choice(["#7a3a2a", "#3a4a5a", "#5a4a2a"]), stroke="#0a0604", sw=3) + R(10, 8, 8, 84, "#d8c8a8", op=.5), x, y + rnd.uniform(-10, 10), 1, rot=rnd.uniform(-12, 12))
    return g


def inset(x, y, w, h, content, frame="#0a0610"):
    cid = uid("in")
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})"><g transform="translate({x},{y})">{content}</g></g>' + R(x, y, w, h, "none", stroke=frame, sw=5))


def schematic(x, y, w, hh, glow=True):
    """Six stacked tiers of the Wick, THE HEART on top. (x, y) = top-left."""
    g = R(0, 0, w, hh, "#1c3a5a", stroke="#9ad0ff", sw=3) + R(0, 0, w, hh, "#0a1c30", op=.35)
    for i in range(0, int(w), 40):
        g += P(f"M {i},0 L {i},{hh}", stroke="#5a9ad8", sw=1, op=.3)
    for j in range(0, int(hh), 40):
        g += P(f"M 0,{j} L {w},{j}", stroke="#5a9ad8", sw=1, op=.3)
    tw = [.9, .8, .7, .6, .5, .34]
    th = (hh - 90) / 6
    for i in range(6):
        t = tw[i] * w
        yy = hh - 20 - (i + 1) * th
        g += R((w - t) / 2, yy, t, th - 6, "none", stroke="#d8f0ff", sw=3) + R((w - t) / 2 + 8, yy + 8, t - 16, th - 22, "#9ad0ff", op=.12)
        g += P(f"M {w / 2 - 10},{yy} l 0,{th - 6}", stroke="#d8f0ff", sw=1.5, op=.5)
    g += rglow(w / 2, 32, 50, "#ffd56b", .9) + E(w / 2, 36, 16, 16, "#ffe9a0", flt="glow")
    g += P(f"M {w / 2},{52} L {w / 2},{hh - 20}", stroke="#ffd56b", sw=2, op=.5)
    return G(g, x, y)


# ---------------------------------------------------------------- P30
def p30():
    h = 560
    g = hall(h, 350, "dusk", 0, tint=.4) + table(h, .76) + notebooks(h * .8, 30, 4)
    s, zone = shot_bust("otto", h, dict(eyes="normal", mouth="flat", brow="worried"), VI, side=1, s=1.5)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="left", at=[(3, 6, 44)])


# ---------------------------------------------------------------- P31
def p31():
    h = 600
    g = hall(h, 351, "dusk", 0, tint=.5) + R(0, 0, W, h, "#1a1410", op=.5) + rglow(400, h * .5, 420, "#ffb35a", .2)
    g += page(90, 90, 330, 420, -4, 11, 31)
    g += page(400, 120, 320, 400, 5, 10, 32)
    # map scribble: street grid and a city circle
    g += E(570, 320, 70, 50, "none", stroke="#7a2a2a", sw=4, op=.7) + P("M 440,230 L 700,250 M 450,300 L 690,420 M 520,200 L 600,480", stroke="#3a2a1a", sw=2.5, op=.6)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P32
def p32():
    h = 860
    g = mood_bg("warm", h, 352) + dim(h, .2)
    y0, iw, ih = 250, 390, 290
    a = loc_lanthorn_street(W, ih * 1.0, seed=3) if False else loc_lanthorn_street(iw, ih, seed=3)
    a += repeat(human_silhouette(220, "#241a2a"), [(60, ih * .92, .6), (150, ih * .9, .55), (230, ih * .94, .65), (320, ih * .91, .6)])
    b = loc_lanthorn_street(iw, ih, seed=4) + R(0, ih * .8, iw, ih * .2, "#14101a")
    b += P(f"M 130,{ih * .25} L 130,{ih * .8} M 260,{ih * .25} L 260,{ih * .8} M 120,{ih * .25} L 270,{ih * .25}", stroke="#4a3a2a", sw=7)
    b += P(f"M 170,{ih * .27} L 170,{ih * .6} M 220,{ih * .27} L 220,{ih * .6}", stroke="#8a7a6a", sw=2)
    b += R(165, ih * .6, 60, 8, "#4a3220") + hd("x_child", 195, ih * .5, .3, dict(eyes="normal", mouth="flat", brow="flat"), VI, body=True)
    c = loc_tinder_market(iw, ih, seed=5) + R(0, 0, iw, ih, "#0a0610", op=.35)
    c += repeat(human_silhouette(220, "#1a1220"), [(80, ih * .96, .6), (200, ih * .94, .55), (310, ih * .97, .65)])
    d = R(0, 0, iw, ih, "#241a14") + R(0, ih * .75, iw, ih * .25, "#120c08")
    d += R(60, ih * .38, 270, ih * .38, "#3a3a44", stroke="#0a0a10", sw=3) + R(90, ih * .26, 210, 40, "#2a2a32", stroke="#0a0a10", sw=3)
    d += E(195, ih * .57, 46, 46, "#1c1c24", stroke="#6a6a76", sw=4) + R(80, ih * .76, 230, 14, "#5a4a3a")
    d += P(f"M 90,{ih * .2} q 105,-30 210,0 l 0,30 l -210,0 Z", "#d8c8a8", stroke="#3a2a1a", sw=2, op=.8)
    d += rglow(195, ih * .5, 160, "#ffb35a", .12)
    g += inset(6, y0, iw, ih, a) + inset(404, y0, iw, ih, b) + inset(6, y0 + ih + 12, iw, ih, c) + inset(404, y0 + ih + 12, iw, ih, d)
    g += vignette(W, h, .35)
    return pt(h, g, zone="top", at=[(4, 3, 92)])


# ---------------------------------------------------------------- P33
def p33():
    h = 600
    g = hall(h, 353, "dusk", 0, tint=.5)
    s, zone = shot_close("otto", h, dict(eyes="normal", mouth="frown", brow="worried", welling=True), VI, side=1)
    g += s + vignette(W, h, .65)
    return pt(h, g, zone=zone, at=[(3, 8, 44)])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = loc_tinder_market(W, h, seed=354) + R(0, 0, W, h, "#4a3a28", op=.45)
    g += R(0, h * .78, W, h * .22, "#2a1c10") + R(0, h * .78, W, 6, "#8a6a42")
    g += R(430, h * .08, 300, 90, "#3a2616", stroke="#120a04", sw=4) + R(436, h * .08 + 6, 288, 78, "#d8c8a8", op=.9)
    g += T(580, h * .08 + 62, "ADAIR'S", 56, "#7a1a22", font="VT323", anchor="middle")
    g += hd("maren", 580, h * .5, 1.05, dict(eyes="half", mouth="smile", brow="soft", look=(0, -3)), VI)
    g += R(0, h * .84, W, h * .16, "#2a1c10") + R(0, h * .84, W, 5, "#8a6a42") + vignette(W, h, .55)
    return pt(h, g, zone="left", at=[(3, 5, 44), (3, 24, 44)])


# ---------------------------------------------------------------- P35
def p35():
    h = 600
    g = hall(h, 355, "dusk", 0, tint=.45) + table(h, .72)
    g += hd(JK, 220, h * .38, 1.9, JE(dict(eyes="normal", brow="flat")), VI)
    g += table(h, .72)
    g += rhand(560, h * .6, 1.8, 1, 90, "fist", VI, arm=500, sleeve="#5a5048")
    g += P(f"M 520,{h * .74} l 30,12 l -16,16 l 46,18 M 600,{h * .75} l -20,20 l 36,14", stroke="#0a0604", sw=3)
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P36
def p36():
    h = 480
    g = hall(h, 356, "dusk", 0, tint=.5)
    s, zone = shot_eyes(JK, h, JE(dict(eyes="normal", brow="angry", glow="#9a7bff")), VI)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone=zone)


# ---------------------------------------------------------------- P37
def p37():
    h = 760
    g = hall(h, 357, "violet", 10, .98, tint=.3) + jag(W, h, 560, 300, 12, "#e8d8ff", 37, 180, .3)
    s, zone = shot_hero(JK, JF, h, JE(dict(eyes="normal", brow="flat")), VI, x=570)
    g += dutch(s, h, -4) + vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(4, 8, 30)])


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = hall(h, 358, "dusk", 0, tint=.2) + table(h, .84)
    g += rglow(400, h * .85, 300, "#9a7bff", .2)
    for k, x, y, e in (("vesk", 130, .66, E_N), ("otto", 270, .68, E_G), ("iona", 410, .66, E_S), ("dorian", 550, .68, E_W), ("june", 680, .7, dict(eyes="wide", mouth="frown", brow="worried"))):
        g += hd(k, x, h * y, .55, e, VI)
    g += table(h, .84) + vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 700
    g = hall(h, 359, "white", 0, tint=0) + R(0, 0, W, h, "#e8ecff", op=.4) + table(h, .5, "#6a5a4a")
    g += schematic(250, 70, 300, 600)
    g += hd("june", 110, h * .8, .6, dict(eyes="normal", mouth="smile", brow="soft"), VI)
    g += T(400, 130, "THE HEART", 28, "#ffe9a0", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .35)
    return pt(h, g, zone="left", at=[(2, 40, 28)])


# ---------------------------------------------------------------- P40
def p40():
    h = 480
    g = hall(h, 360, "dusk", 0, tint=.45) + rglow(400, h * .9, 400, "#9ad0ff", .3)
    s, zone = shot_eyes(JK, h, JE(dict(eyes="wide", brow="soft")), VI)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone=zone)


# ---------------------------------------------------------------- P41
def p41():
    h = 760
    g = mood_bg("screen", h, 361)
    tiers = [("#2a8a4a", "#7aff9a"), ("#2a6a9a", "#7ad8ff"), ("#6a4a9a", "#c8a0ff"), ("#1a4a7a", "#5a9aff"), ("#7a5a2a", "#ffd56b"), ("#9a8a3a", "#fff0a0")]
    tw = [.9, .8, .7, .6, .5, .34]
    th = (h - 330) / 6
    rnd = random.Random(41)
    for i in range(6):
        t = tw[i] * 640
        x0 = (W - t) / 2
        yy = h - 40 - (i + 1) * th
        c, hi = tiers[i]
        for gx in range(int(t // 20)):
            for gy in range(int((th - 8) // 20)):
                if rnd.random() < .78:
                    g += R(x0 + gx * 20, yy + gy * 20, 18, 18, c if rnd.random() < .6 else hi, op=.75)
        g += R(x0, yy, t, th - 6, "none", stroke="#d8f0ff", sw=3, op=.9)
    g += rglow(400, h - 60 - 6 * th, 90, "#ffd56b", .8) + E(400, h - 70 - 6 * th, 14, 14, "#ffe9a0", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(4, 3, 60), (4, 17, 72)])


# ---------------------------------------------------------------- P42
def p42():
    h = 640
    g = hall(h, 362, "dusk", 0, tint=.35) + rglow(400, h * .8, 360, "#9ad0ff", .2)
    s, zone = shot_back(JK, h, rim="#9a7bff", x=400, s=1.7, cloth="#4a4440")
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P43
def p43():
    h = 560
    g = hall(h, 363, "dusk", 0, tint=.4) + table(h, .74)
    g += page(420, h * .76, 330, 150, 3, 4, 43) + P(f"M 450,{h * .83} l 100,-14 l 80,18", stroke="#7a2a2a", sw=3, op=.7)
    s, zone = shot_bust("iona", h, dict(eyes="normal", mouth="flat", brow="sharp", look=(2, 4)), VI, side=-1, s=1.5)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="right", at=[(52, 5, 44)])


def citymap(x, y, w, hh, rot=0):
    """Top-down paper map of Lanthorn: walled ring city, the Pale outside, the lake."""
    g = R(0, 0, w, hh, "#cdbd98", stroke="#3a2a1a", sw=4)
    cx, cy = w * .5, hh * .5
    g += E(cx, cy, w * .46, hh * .46, "#8a3a3a", op=.35) + E(cx, cy, w * .33, hh * .33, "#cdbd98", stroke="#3a2a1a", sw=6)
    g += E(cx, cy, w * .2, hh * .2, "none", stroke="#5a4a3a", sw=2, op=.7) + E(cx, cy, w * .08, hh * .08, "#ffd56b", stroke="#3a2a1a", sw=3)
    for a in range(0, 360, 45):
        r = math.radians(a)
        g += P(f"M {cx + math.cos(r) * w * .08:.0f},{cy + math.sin(r) * hh * .08:.0f} L {cx + math.cos(r) * w * .33:.0f},{cy + math.sin(r) * hh * .33:.0f}", stroke="#5a4a3a", sw=2, op=.6)
    g += E(w * .14, hh * .86, 60, 30, "#3a5a8a", op=.6)
    return G(g, x, y, 1, rot=rot)


# ---------------------------------------------------------------- P44
def p44():
    h = 760
    g = hall(h, 364, "dusk", 0, tint=.4) + table(h, .3, "#241812")
    g += R(0, h * .3, W, h * .7, "#241812") + rglow(400, h * .62, 420, "#ffb35a", .2)
    g += citymap(100, 300, 600, 420, 2)
    g += rhand(250, 400, 1.7, 1, 170, "fist", VI, arm=700, sleeve="#5a5048")
    g += P("M 150,590 q 20,-80 90,-170", stroke="#e9e3ec", sw=0, op=0)
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="top", at=[(5, 3, 62), (50, 19, 45), (5, 29, 55)])


# ---------------------------------------------------------------- P45
def p45():
    h = 700
    g = loc_trunk_pipe(W, h, seed=365) + dim(h, .3)
    g += hd("june", 250, h * .66, 1.2, dict(eyes="normal", mouth="smile", brow="sharp"), VI)
    g += hd("otto", 590, h * .76, .95, dict(E_G, sweat=True), VI)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(4, 3, 62), (62, 29, 36), (4, 38, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = hall(h, 366, "white", 0, tint=0) + R(0, 0, W, h, "#e8ecff", op=.4)
    g += schematic(40, h * .32, 260, h * .62)
    g += hd("dorian", 560, h * .66, 1.2, dict(eyes="normal", mouth="flat", brow="sharp"), VI)
    g += vignette(W, h, .35)
    return pt(h, clipg(h, g), zone="top", at=[(3, 3, 60), (3, 17, 60)])


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = hall(h, 367, "dusk", 0, tint=.4)
    s, zone = shot_two("dorian", JK, h, dict(eyes="normal", mouth="grit", brow="sharp"), JE(dict(eyes="normal", brow="soft")), VI, swap=True)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone=zone)


# ---------------------------------------------------------------- P48
def p48():
    h = 520
    g = hall(h, 368, "dusk", 0, tint=.3) + table(h, .86) + rglow(400, h * .8, 400, "#ffd56b", .15)
    for k, x, e in (("iona", 150, E_N), ("june", 290, E_N), ("dorian", 410, E_N)):
        g += fig(k, k, x, h * .86, .4, e, rim="#9a7bff", lit=VI)
    g += hd("june", 400, h * .7, .6, E_SM, VI) + hd("dorian", 120, h * .72, .6, E_N, VI)
    g += fig(JK, JF, 560, h * .86, .4, JE(dict(eyes="normal", brow="flat")), rim="#9a7bff", lit=VI)
    g += table(h, .86) + vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = hall(h, 369, "dusk", 0, tint=.45) + R(0, h * .88, W, h * .12, "#0c0806")
    g += shadow(300, h * .9, 80, .5) + shadow(480, h * .9, 60, .5)
    g += hd("kit", 280, h * .66, 1.2, dict(eyes="dead", mouth="flat", brow="flat"), VI)
    g += rhand(520, h * .72, 1.2, -1, 176, "open", VI, arm=700, sleeve="#5a4a50")
    g += hd("moth", 560, h * .84, .8, dict(eyes="normal", mouth="smile", brow="soft"), VI)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P50
def p50():
    h = 700
    g = lake(h, 370, "night", .5) + dim(h, .2)
    g += P(f"M 0,{h * .05} L 300,{h * .02} L 360,{h * .86} L 0,{h * .86} Z", "#0c0914") + R(0, h * .86, W, h * .14, "#100a10")
    s, zone = shot_back(JK, h, rim="#7a9cff", x=230, s=1.3, cloth="#3a3a4a")
    g += s + hd("vesk", 590, h * .82, .95, E_N, VI)
    g += smoke(560, h * .76, 4, 50, .25) + rock_edge(h, .96, 6) + vignette(W, h, .6)
    return pt(h, g, zone="top", at=[(30, 4, 66)])


# ---------------------------------------------------------------- P51
def p51():
    h = 640
    g = mood_bg("rain", h, 371) + loc_stillwater(W, h, seed=371, horizon=.7, time="night").replace("<svg", "<svg") * 0
    win = R(0, 0, 360, 190, "#0a1018", stroke="#8a7ad8", sw=3, rx=8, op=.9)
    win += T(180, 62, "STILLNESS — bound", 30, "#c9a5ff", font="VT323", anchor="middle", flt="glow")
    win += T(180, 108, "Strain: 96%", 32, "#ff7a8a", font="VT323", anchor="middle", flt="glow")
    win += R(30, 132, 300, 18, "#1a1428", stroke="#6a5aa8", sw=2) + R(32, 134, 288, 14, "#ff5a7a", op=.85)
    g += rglow(210, 260, 260, "#7a4aff", .25) + G(win, 30, 170)
    g += hd(JK, 610, h * .92, 1.15, JE(dict(eyes="half", brow="flat")), VI)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top", at=[(52, 4, 44), (52, 20, 44)])


# ---------------------------------------------------------------- P52
def p52():
    h = 600
    g = hall(h, 372, "dusk", 0, tint=.5) + rglow(400, h * .6, 400, "#6a5aff", .15)
    s, zone = shot_two(JK, "vesk", h, JE(dict(eyes="half", brow="soft", look=(-3, 3))), E_N, VI, swap=False)
    g += s + smoke(600, h * .6, 4, 52, .25) + vignette(W, h, .6)
    return pt(h, g, zone=zone, at=[(4, 3, 40), (56, 3, 40)])


# ---------------------------------------------------------------- P53
def p53():
    h = 600
    g = mood_bg("fire", h, 373) + loc_granary(W, h, seed=373, fires=2) + dim(h, .45)
    s, zone = shot_bust("vesk", h, dict(eyes="half", mouth="smirk", brow="soft"), VI, side=1, s=1.7)
    g += s + smoke(560, h * .5, 6, 53, .4) + smoke(640, h * .55, 5, 54, .3) + vignette(W, h, .6)
    return pt(h, g, zone="left", at=[(3, 6, 44)])


# ---------------------------------------------------------------- P54
def p54():
    h = 620
    g = lake(h, 374, "night", .5) + count(400, h * .1, 50) + dim(h, .1)
    g += hd(JK, 270, h * .62, .95, JE(dict(eyes="normal", brow="soft")), VI) + hd("june", 520, h * .66, .85, dict(eyes="normal", mouth="flat", brow="soft"), VI)
    g += rock_edge(h, .93, 7) + vignette(W, h, .55)
    return pt(h, g, zone="bottom", at=[(8, 72, 36), (56, 72, 36)])


# ---------------------------------------------------------------- P55
def p55():
    h = 640
    g = hall(h, 375, "dusk", 0, tint=.3) + rglow(400, h * .5, 400, "#ffb35a", .15)
    g += hd(JK, 470, h * .68, 1.15, JE(dict(eyes="half", brow="worried", mouth="flat")), VI)
    g += hd("june", 250, h * .76, 1.0, dict(eyes="closed", mouth="smile", brow="soft"), VI, rot=9)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 40), (58, 3, 40), (3, 19, 40), (58, 19, 40)])


# ---------------------------------------------------------------- P56
def p56():
    h = 700
    g = lake(h, 376, "night", .55) + count(400, h * .44, 54)
    g += P(f"M 120,{h * .66} L 120,{h * .52} L 400,{h * .46} L 680,{h * .52} L 680,{h * .66} Z", "#0a0710", stroke="#3a2a4a", sw=2)
    g += R(360, h * .56, 80, h * .1, "#ffb35a", op=.8) + rglow(400, h * .6, 200, "#ffb35a", .45)
    g += R(150, h * .5, 500, 14, "#2a1a10") + "".join(P(f"M {320 + i * 20},{h * .5 + 4} l 6,6", stroke="#ffd890", sw=2, op=.9, flt="glow") for i in range(8))
    g += rglow(400, h * .5, 300, "#ffb35a", .18) + steam(h, 56, .55, .8, 3, .15) + vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 40), (3, 14, 70), (3, 25, 70)])
