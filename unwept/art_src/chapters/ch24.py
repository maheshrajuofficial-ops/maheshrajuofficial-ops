"""Chapter 24: Roommate. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
import random

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
CALM = dict(JH, eyes="half", brow="soft")
BLANK = dict(JH, eyes="normal", brow="flat")
JK, JF = "wren_tunic", "wren_exile"
CREW = ("otto", "fennick", "mags", "x_student_f")


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def _canon(key, expr):
    """Collapse expression variants so each figure is stored once per light (keeps the page small)."""
    e = expr or {}
    if key == "otto":
        if e.get("eyes") == "closed":
            return dict(eyes="closed", mouth="open", brow="soft")
        if e.get("eyes") in ("wide", "pin"):
            return dict(eyes="wide", mouth="open", brow="worried")
        return dict(eyes="normal", mouth="frown", brow="worried")
    if key in ("fennick", "mags", "x_student_f", "x_child", "vesk", "kit", "moth", "brannoch"):
        return dict(eyes="normal", mouth="flat", brow="worried" if key != "vesk" else "flat")
    if key == JK:
        return BLANK
    return expr


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    expr = _canon(key, expr)
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .12, "#000", op=op, flt="blur6")


def lake(h, seed, time="dusk", hz=.52):
    return loc_stillwater(W, h, seed=seed, horizon=hz, time=time)


def town(h, seed, hz=.5, time="dusk"):
    """Stillwater shore: the lake location plus a few filter barrels and a fungus rack."""
    g = lake(h, seed, time, hz)
    for x, s in ((90, 1.0), (150, .8), (700, .9)):
        y = h * .93
        g += R(x - 22 * s, y - 50 * s, 44 * s, 50 * s, "#2a2230", rx=4, stroke="#0a0810", sw=2) + R(x - 22 * s, y - 38 * s, 44 * s, 4, "#6a5a78", op=.6)
    return g


def crew(h, gy, xs, s, lit, flip=False, ex=None):
    g = ""
    for k, x in zip(CREW, xs):
        g += F(k, k, x, gy, s, lit, ex or dict(eyes="normal", mouth="tiny", brow="worried"), flip)
    return g


def murm(places, rim=None):
    return repeat(murmur(1.0), places)


def stakes(y, n=8, x0=0, x1=800, s=1.0, col="#2a1c14"):
    g = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        g += P(f"M {x - 7 * s:.0f},{y:.0f} L {x:.0f},{y - 70 * s:.0f} L {x + 7 * s:.0f},{y:.0f} Z", col, stroke="#0a0604", sw=1.5)
        g += P(f"M {x:.0f},{y - 70 * s:.0f} L {x:.0f},{y:.0f}", stroke="#5a4030", sw=1.2, op=.6)
    return g


def trench(h, hy, seed=1):
    g = R(0, hy, W, 26, "#0a0608") + R(0, hy - 4, W, 6, "#3a2a1e") + stakes(hy, 11, s=1.0)
    return g


def stones(pairs, col="#c9a5ff"):
    g = ""
    for (x0, y0, x1, y1) in pairs:
        g += P(f"M {x0},{y0} L {x1},{y1}", stroke=col, sw=5, op=.5, flt="glow") + E(x1, y1, 6, 6, "#f0e4ff", flt="glow")
    return g


def sling(x, y, s=1, ang=0):
    return G(P("M 0,0 Q 30,-50 60,-10 M 0,0 Q 20,40 60,-10", stroke="#7a5a3a", sw=5) + E(60, -10, 14, 14, "#d8c0ff", flt="glow") + rglow(60, -10, 60, "#b48cff", .6), x, y, s, rot=ang)


def card(h, l1, l2, seed=1, sub=None):
    """Tutorial-style title card: the stage name in big pixel type."""
    g = mood_bg("void", h, seed=seed) + dim(h, .45, "#05030c")
    g += "".join(R(0, y, W, 2, "#8a7ad8", op=.1) for y in range(0, int(h), 6))
    g += R(40, 40, W - 80, h - 80, "none", stroke="#8ab8ff", sw=3, op=.7) + R(52, 52, W - 104, h - 104, "none", stroke="#8ab8ff", sw=1, op=.4)
    g += T(400, h * .4, l1, 46, "#8ab8ff", anchor="middle", ls=6) + T(400, h * .7, l2, 92, "#ffe08a", anchor="middle", ls=8, flt="glow")
    g += particles(0, 0, W, h, n=18, color="#8ab8ff", rmax=1.6, seed=seed)
    return g + vignette(W, h, .5)


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = loc_spill(W, h, seed=1) + dim(h, .25)
    g += mist(0, h * .55, W, h * .4, n=8, color="#5a4a8a", op=.3, seed=1)
    g += shadow(400, h * .9, 330)
    g += F("otto", "otto", 260, h * .92, .5, VI, dict(eyes="half", mouth="frown", brow="worried"))
    g += F("fennick", "fennick", 410, h * .9, .45, VI, dict(eyes="wide", mouth="tiny", brow="worried"))
    g += F("x_student_f", "x_student_f", 480, h * .9, .45, VI, dict(eyes="wide", mouth="tiny", brow="worried"), True)
    g += F("mags", "mags", 590, h * .92, .5, VI, dict(eyes="half", mouth="flat", brow="flat"), True)
    g += R(300, h * .62, 54, 36, "#3a3040", stroke="#0a0810", sw=2) + rglow(210, h * .36, 150, "#ffcf6a", .35) + bottle_lantern(150, h * .62, .7, lit=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 40), (4, 12, 42), (54, 24, 42)])


# ---------------------------------------------------------------- P2
def p2():
    h = 620
    g = lake(h, 2, "dusk", hz=.55) + dim(h, .15)
    g += trench(h, h * .78) + stakes(h * .82, 9, 20, 780, .9)
    g += F("otto", "otto", 300, h * .98, .5, VI, dict(eyes="wide", mouth="open", brow="worried"))
    g += F("fennick", "fennick", 560, h * .98, .46, VI, dict(eyes="wide", mouth="o", brow="worried"), True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (60, 3, 36)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = loc_spill(W, h, seed=3) + dim(h, .2)
    g += murm([(140, h * .66, .8), (260, h * .6, .6), (80, h * .58, .55, True), (330, h * .7, .9)])
    g += crew(h, h * .96, (480, 560, 640, 720), .34, VI, True, dict(eyes="pin", mouth="open", brow="worried"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 32), (46, 10, 46)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = loc_spill(W, h, seed=4) + dim(h, .3)
    g += trench(h, h * .84) + murm([(230, h * .62, .8), (410, h * .58, .6, True), (560, h * .64, .7)])
    g += stones([(780, h * .8, 560, h * .6), (790, h * .7, 420, h * .56), (760, h * .9, 250, h * .62), (770, h * .6, 600, h * .5), (700, h * .95, 320, h * .66)])
    g += particles(0, h * .3, W, h * .5, n=30, color="#c9a5ff", rmax=3, seed=4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(6, 6)])


# ---------------------------------------------------------------- P5
def p5():
    h = 720
    g = loc_spill(W, h, seed=5) + dim(h, .25) + trench(h, h * .8)
    g += F("brannoch", "brannoch", 640, h * .96, .56, VI, dict(eyes="wide", mouth="grit", brow="angry"), True)
    g += murm([(500, h * .86, .7, True)])
    s, z = shot_hero("kit", "kit", h, dict(eyes="normal", mouth="grit", brow="angry"), VI, x=230)
    g += s + sling(330, h * .45, 1.2) + shot_impact(h, 620, h * .6)[0] + vignette(W, h, .45)
    return panel(h, g, zone="right", at=[(48, 4, 46)])


# ---------------------------------------------------------------- P6
def p6():
    h = 680
    g = town(h, 6, .45) + dim(h, .25)
    g += crew(h, h * .98, (110, 230, 340, 440), .36, DU, False, dict(eyes="wide", mouth="tiny", brow="worried"))
    g += F("kit", "kit", 620, h * .98, .62, DU, dict(eyes="normal", mouth="flat", brow="sharp"), True) + sling(520, h * .5, 1.0, -20)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 2, 44), (4, 3, 40), (48, 22, 44)])


# ---------------------------------------------------------------- P7
def p7():
    h = 660
    g = town(h, 7, .5, "dusk")
    g += crew(h, h * .96, (130, 230, 330, 420), .4, VI, False, dict(eyes="wide", mouth="o", brow="worried"))
    g += F("vesk", "vesk", 640, h * .94, .5, DU, dict(eyes="normal", mouth="flat", brow="flat"), True)
    kids = [(560, h * .9, .22), (700, h * .93, .22)]
    for x, y, s in kids:
        g += F("x_child", "x_child", x, y, s, DU, None)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 3, 40), (50, 3, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    g = town(h, 8, .5) + dim(h, .3)
    s, z = shot_bust("otto", h, dict(eyes="normal", mouth="smirk", brow="sharp"), DU, side=-1, s=1.5)
    g += s + R(380, h * .62, 90, 60, "#1c1826", rx=4, stroke="#8a7ad8", sw=3) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 6, 46)])


# ---------------------------------------------------------------- P9
def p9():
    h = 600
    g = town(h, 9, .5) + dim(h, .35)
    s, z = shot_two("kit", "vesk", h, dict(eyes="half", mouth="flat", brow="soft"), dict(eyes="half", mouth="flat", brow="flat"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 44), (52, 2, 40), (4, 22, 44)])


# ---------------------------------------------------------------- P10
def p10():
    h = 460
    g = town(h, 10, .4) + dim(h, .35)
    s, z = shot_eyes("otto", h, dict(eyes="wide", mouth="o", brow="worried"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


def MK(s, x, feet, op=None):
    from cast.hush_forms import maelstrom_knight
    return G(reuse("mk", (), lambda: maelstrom_knight(1)), x, feet - 965 * s, s, op=op)


def guards(places, col="#2a1e3a"):
    return repeat(human_silhouette(220, col) + FA(-14, -221, 28, 30), places)


def stick(x, y, ang=-30, ln=150):
    return G(P(f"M 0,0 L 0,{-ln}", stroke="#5a4030", sw=7) + P(f"M 0,{-ln * .5:.0f} l 14,-22", stroke="#5a4030", sw=4), x, y, 1, rot=ang)


# ---------------------------------------------------------------- P11
def p11():
    h = 560
    g = town(h, 11, .4) + dim(h, .4)
    pg = R(120, 90, 560, 380, "#d8cfae", rx=8, stroke="#3a2c20", sw=6) + R(140, 110, 520, 340, "#e8dfc0", rx=4)
    pg += "".join(R(160, 140 + i * 36, 480, 2, "#8a7a5a", op=.5) for i in range(8))
    pg += T(400, 230, "Hush = 'Gamer'??", 48, "#2a1c10", font="Caveat", anchor="middle", rot=-3) + T(400, 300, "Cult??", 70, "#8a1c1c", font="Caveat", anchor="middle", rot=-4)
    pg += P("M 170,320 Q 400,350 640,320", stroke="#8a1c1c", sw=4)
    g += G(pg, 0, 0, 1, rot=-4)
    s, _ = shot_hand(h, "relaxed", x=640, y=h * .62, s=2.2, ang=-100, skin="#e9d4c4", lit=DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 70, 44)])


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = lake(h, 12, "dusk", hz=.45)
    g += guards([(120 + i * 70, h * .96, .38 + (i % 2) * .03) for i in range(8)])
    g += E(430, h * .6, 150, 12, "#8a7ad8", op=.3, flt="blur6") + MK(.42, 430, h * .6)
    g += mist(0, h * .5, W, h * .2, n=5, color="#5a4a8a", op=.25, seed=12) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36)])


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = town(h, 13, .4) + dim(h, .3)
    s, z = shot_close("otto", h, dict(eyes="pin", mouth="open", brow="worried", sweat=True), DU, side=-1)
    g += s + R(520, h * .78, 150, 90, "#1c1826", rx=6, stroke="#8a7ad8", sw=4, extra='transform="rotate(24 600 500)"')
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 6, 38), (52, 24, 40)])


# ---------------------------------------------------------------- P14
def p14():
    h = 680
    g = lake(h, 14, "dusk", hz=.5) + dim(h, .15)
    g += speed_lines(300, h * .5, W, h, n=60, r0=240, color="#c9a5ff", op=.25, seed=14)
    g += F("otto", "otto", 300, h * .95, .62, DU, dict(eyes="wide", mouth="open", brow="angry"))
    g += stick(380, h * .45, 25, 180)
    g += MK(.32, 640, h * .52) + F("mags", "mags", 90, h * .95, .45, DU, dict(eyes="wide", mouth="open", brow="worried"), True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 62), (4, 24, 30)])


# ---------------------------------------------------------------- P15
def p15():
    h = 700
    g = lake(h, 15, "night", hz=.5) + dim(h, .35, "#02030a")
    g += MK(.8, 560, h * .6) + rglow(560, h * .3, 200, "#6a5aff", .25)
    g += F("otto", "otto", 200, h * .97, .5, NI, dict(eyes="pin", mouth="o", brow="worried", sweat=True))
    g += stick(280, h * .5, 20, 160)
    g += "".join(P(f"M {110 + i * 40},{h * .5 - i * 3:.0f} l -8,-20", stroke="#cfe0ff", sw=3, op=.6) for i in range(5))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 4)])


# ---------------------------------------------------------------- P16
def p16():
    h = 700
    g = lake(h, 16, "dusk", hz=.5)
    g += E(400, h * .88, 120, 14, "#000", op=.5, flt="blur6")
    for i, (sc, op) in enumerate(((.56, .35), (.5, .5), (.42, .7))):
        g += MK(sc, 400 + i * 4, h * .9, op=op)
    g += vortex_lines(400, h * .9)
    g += particles(250, h * .2, 300, h * .6, n=40, color="#c9a5ff", rmax=2.5, seed=16) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 4)])


def vortex_lines(cx, base):
    g = ""
    for i in range(12):
        g += P(f"M {cx - 120 + i * 20},{base - 50 - i * 20:.0f} q 90,-14 {-(120 - i * 18)},-34", stroke="#8a8aff", sw=2, op=.45, flt="glow")
    return g


# ---------------------------------------------------------------- P17
def p17():
    h = 660
    g = town(h, 17, .45) + dim(h, .25)
    g += F("otto", "otto", 200, h * .97, .55, DU, dict(eyes="wide", mouth="open", brow="worried"))
    g += F(JK, JF, 540, h * .97, .6, DU, BLANK, True)
    g += E(470, h * .6, 34, 18, "#6a6458", stroke="#2a2418", sw=3) + P(f"M 450,{h * .6 - 4:.0f} q 20,-10 40,0", stroke="#3a3428", sw=2)
    g += stick(290, h * .55, 15, 150) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P18
def p18():
    return panel(400, card(400, "STAGE ONE:", "DENIAL.", 18), zone="top")


# ---------------------------------------------------------------- P19
def p19():
    h = 620
    g = town(h, 19, .4) + dim(h, .3)
    s, z = shot_bust("otto", h, dict(eyes="wide", mouth="smile", brow="worried", sweat=True), DU, side=1, s=1.6)
    g += s + stick(250, h * .98, 8, 300) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 6, 40), (4, 36, 42)])


# ---------------------------------------------------------------- P20
def p20():
    h = 620
    g = town(h, 20, .4) + dim(h, .35)
    s, z = shot_two("otto", JK, h, dict(eyes="normal", mouth="tiny", brow="worried"), BLANK, DU, swap=False)
    g += s + stick(340, h * .5, 60, 220) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 12), (4, 10, 42), (56, 2, 38)])


def bats(n, seed, x0=0, x1=800, y0=0, y1=300):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        x, y, s = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(.6, 1.4)
        g += G(P("M 0,0 Q -14,-14 -30,-4 Q -20,0 -14,6 Q -8,2 0,6 Q 8,2 14,6 Q 20,0 30,-4 Q 14,-14 0,0 Z", "#0a0612", stroke="#6a5aa8", sw=1), x, y, s, rot=rnd.uniform(-20, 20))
    return g


# ---------------------------------------------------------------- P21
def p21():
    return panel(400, card(400, "STAGE TWO:", "FAINTING.", 21), zone="top")


# ---------------------------------------------------------------- P22
def p22():
    h = 620
    g = town(h, 22, .4) + dim(h, .25)
    g += shadow(330, h * .93, 230)
    fo = F("otto", "otto", 0, 0, .55, DU, dict(eyes="closed", mouth="open", brow="soft"))
    g += G(fo, 520, h * .92, 1, rot=-72)
    g += F("mags", "mags", 700, h * .96, .55, DU, dict(eyes="half", mouth="smile", brow="flat"), True)
    g += R(660, h * .62, 40, 26, "#6a6458", rx=6) + F("fennick", "fennick", 110, h * .96, .45, DU, dict(eyes="wide", mouth="o", brow="worried"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (52, 3, 40)])


# ---------------------------------------------------------------- P23
def p23():
    return panel(400, card(400, "STAGE THREE:", "SCREAMING.", 23), zone="top")


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = town(h, 24, .4) + dim(h, .2)
    g += speed_lines(400, h * .6, W, h, n=70, r0=240, color="#ffe0a0", op=.3, seed=24)
    s, z = shot_bust("otto", h, dict(eyes="pin", mouth="open", brow="worried", tears=True), DU, side=0, s=1.9)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 92)])


# ---------------------------------------------------------------- P25
def p25():
    h = 640
    g = loc_spill(W, h, seed=25) + dim(h, .2)
    g += bats(14, 25, 0, 800, 20, h * .45)
    g += F("x_child", "x_child", 130, h * .95, .4, VI, dict(eyes="closed", mouth="grit"))
    g += F("x_child", "x_child", 220, h * .96, .36, VI, dict(eyes="closed", mouth="grit"), True)
    g += F("moth", "moth", 400, h * .96, .5, VI, dict(eyes="wide", mouth="smile", brow="soft"))
    g += F("vesk", "vesk", 620, h * .96, .55, VI, dict(eyes="half", mouth="flat"), True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 30), (30, 52, 34), (56, 10, 40)])


# ---------------------------------------------------------------- P26
def p26():
    return panel(400, card(400, "STAGE FOUR:", "THE THEORIES.", 26), zone="top")


# ---------------------------------------------------------------- P27
def p27():
    h = 680
    g = town(h, 27, .4) + dim(h, .3)
    s, z = shot_two("otto", JK, h, dict(eyes="wide", mouth="open", brow="angry", sweat=True), BLANK, DU, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 44), (4, 16, 40), (52, 2, 42)])


# ---------------------------------------------------------------- P28
def p28():
    h = 480
    g = town(h, 28, .4) + dim(h, .35)
    s, z = shot_eyes(JK, h, dict(BLANK, eyes="half"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = town(h, 29, .4) + dim(h, .3)
    g += F("otto", "otto", 230, h * .98, .6, DU, dict(eyes="wide", mouth="open", brow="angry"))
    g += F(JK, JF, 590, h * .98, .5, DU, BLANK, True) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 50), (54, 2, 40), (54, 15, 40)])


# ---------------------------------------------------------------- P30
def p30():
    return panel(400, card(400, "STAGE FIVE:", "SILENCE.", 30), zone="top")


def loaf(x, y, s=1):
    return G(E(0, 0, 50, 26, "#6a6458", stroke="#2a2418", sw=3) + P("M -30,-6 q 30,-14 60,0", stroke="#3a3428", sw=2) + E(-14, -8, 10, 5, "#8a8478", op=.5), x, y, s)


# ---------------------------------------------------------------- P31
def p31():
    h = 620
    g = lake(h, 31, "dusk", hz=.5) + dim(h, .2)
    g += windmill(120, h * .6, 2.2, rot=30, col="#0a0614") + shadow(400, h * .93, 300)
    g += F("otto", "otto", 260, h * .94, .55, DU, dict(eyes="normal", mouth="flat", brow="flat"))
    g += F(JK, JF, 540, h * .94, .55, DU, BLANK, True) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(60, 3, 30)])


# ---------------------------------------------------------------- P32
def p32():
    h = 620
    g = lake(h, 32, "night", hz=.4) + dim(h, .3, "#02030a") + rain(W, h, n=60, op=.2)
    s, z = shot_close("otto", h, dict(eyes="normal", mouth="frown", brow="worried", welling=True), RA, side=0)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P33
def p33():
    h = 440
    g = town(h, 33, .4) + dim(h, .45, "#02030a")
    s, _ = shot_hand(h, "fist", x=400, y=h * .15, s=2.6, ang=0, skin="#e9d4c4", lit=DU)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P34
def p34():
    h = 560
    g = lake(h, 34, "dusk", hz=.5) + dim(h, .3)
    s, z = shot_back(JK, h, rim=_rim(DU), x=400, s=1.5, cloth="#4a4048")
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P35
def p35():
    h = 760
    g = town(h, 35, .4) + dim(h, .35, "#02030a")
    s, z = shot_close("otto", h, dict(eyes="normal", mouth="sob", brow="worried", tears=True, welling=True), DU, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(5, 5, 42), (5, 45, 42)])


# ---------------------------------------------------------------- P36
def p36():
    h = 520
    g = lake(h, 36, "night", hz=.5) + dim(h, .35, "#02030a")
    g += shadow(400, h * .92, 260, .6)
    g += F("otto", "otto", 280, h * .94, .5, NI, dict(eyes="closed", mouth="frown", brow="worried", tears=True))
    g += F(JK, JF, 520, h * .94, .5, NI, BLANK, True) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P37
def p37():
    h = 520
    g = lake(h, 37, "night", hz=.4) + dim(h, .5, "#02030a")
    s, z = shot_eyes(JK, h, dict(BLANK, eyes="half", welling=True), NI)
    g += s + particles(0, 0, W, h * .5, n=14, color="#6a5aa8", rmax=2, seed=37, op=.4) + vignette(W, h, .55)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P38
def p38():
    h = 460
    g = town(h, 38, .3) + R(0, h * .72, W, h * .28, "#120c14") + dim(h, .3)
    s, _ = shot_hand(h, "open", x=300, y=h * .12, s=2.4, ang=0, skin="#c8bcc8", lit=DU)
    g += s + loaf(300, h * .8, 1.6) + shadow(300, h * .86, 90) + vignette(W, h, .5)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P39
def p39():
    h = 620
    g = lake(h, 39, "night", hz=.45) + dim(h, .3, "#02030a")
    s, z = shot_close(JK, h, dict(JH, eyes="half", brow="worried", mouth="frown", welling=True), NI, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 10, 36)])


# ---------------------------------------------------------------- P40
def p40():
    h = 600
    g = town(h, 40, .4) + dim(h, .4, "#02030a")
    s, z = shot_two("otto", JK, h, dict(eyes="normal", mouth="frown", brow="worried", welling=True), dict(BLANK, brow="worried"), NI, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top")


def pin(x, y, s=1):
    return G(E(0, 0, 22, 22, "#0a0a0c", stroke="#cfcfd8", sw=2) + R(-2, -14, 4, 16, "#f4f0ff", rx=2) + R(-9, 4, 18, 3, "#f4f0ff", rx=1.5), x, y, s)


# ---------------------------------------------------------------- P41
def p41():
    h = 600
    g = town(h, 41, .4) + dim(h, .5, "#02030a")
    s, _ = shot_hand(h, "fist", x=250, y=h * .1, s=3.0, ang=6, skin="#d8d0dc", lit=DU)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(48, 8, 46), (48, 40, 46)])


# ---------------------------------------------------------------- P42
def p42():
    h = 560
    g = town(h, 42, .4) + dim(h, .35, "#02030a")
    s, z = shot_bust("otto", h, dict(eyes="normal", mouth="frown", brow="worried", welling=True), NI, side=-1, s=1.6)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P43
def p43():
    h = 460
    g = mood_bg("dusk", h, seed=43) + dim(h, .3, "#05030c") + rglow(400, h * .5, 320, "#8a5cff", .3)
    g += particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=2, seed=43, op=.5) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P44
def p44():
    h = 460
    g = town(h, 44, .4) + dim(h, .4, "#02030a")
    s, z = shot_eyes("otto", h, dict(eyes="wide", mouth="tiny", brow="worried", welling=True), NI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P45
def p45():
    h = 760
    g = town(h, 45, .4) + dim(h, .3)
    g += hd(JK, 560, h * .42, 1.2, dict(JH, eyes="wide", brow="worried", mouth="tiny"), DU, flip=True)
    g += hd("otto", 340, h * .6, 2.2, dict(eyes="closed", mouth="sob", brow="worried", tears=True), DU)
    g += speed_lines(400, h * .6, W, h, n=40, r0=330, color="#ffe0a0", op=.2, seed=45) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 52), (62, 80, 34)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = town(h, 46, .4) + dim(h, .4, "#02030a")
    s, _ = shot_back("otto", h, rim=_rim(NI), x=400, s=1.7, cloth="#1c2038")
    g += s
    hs, _ = shot_hand(h, "open", x=290, y=h * .5, s=1.7, ang=-25, skin="#c8bcc8", lit=NI)
    g += hs + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 48)])


# ---------------------------------------------------------------- P47
def p47():
    h = 620
    g = town(h, 47, .4) + dim(h, .25)
    s, z = shot_bust("otto", h, dict(eyes="closed", mouth="smile", brow="worried", tears=True), DU, side=-1, s=1.55)
    g += s + F(JK, JF, 640, h * .98, .56, DU, BLANK, True) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 44), (56, 2, 38)])


# ---------------------------------------------------------------- P48
def p48():
    h = 560
    g = lake(h, 48, "dusk", hz=.45) + dim(h, .3)
    s, z = shot_close("otto", h, dict(eyes="normal", mouth="o", brow="soft", look=(2, -2)), DU, side=1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 6, 44), (3, 36, 44)])


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = mood_bg("sepia", h, seed=49) + dim(h, .15, "#2a1a08")
    s, z = shot_close(JK, h, dict(JH, eyes="half", brow="soft", mouth="smile", welling=True), GO, side=1)
    g += s
    inset = R(0, 0, 220, 170, "#3a2a18", stroke="#e8d8b0", sw=5) + hd("june", 110, 100, .5, dict(eyes="normal", mouth="smile"), GO)
    g += G(inset, 40, 40, 1, rot=-4) + vignette(W, h, .6)
    g += T(60, 250, '"Keep the lights on, June."', 26, "#e8d8b0", font="Caveat", rot=-4)
    return panel(h, g, zone="bottom", at=[(4, 62, 44), (4, 78, 44)])


# ---------------------------------------------------------------- P50
def p50():
    h = 720
    g = town(h, 50, .4) + dim(h, .25)
    g += F(JK, JF, 590, h * .96, .62, DU, dict(BLANK, brow="worried"), True)
    g += hd("otto", 230, h * .72, 1.5, dict(eyes="normal", mouth="grit", brow="angry"), DU)
    g += pin(160, h * .92, 1.4) + R(0, h * .95, W, 12, "#120c14", op=.6) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 40), (56, 2, 38), (4, 16, 44), (56, 18, 38), (4, 36, 30)])


# ---------------------------------------------------------------- P51
def p51():
    h = 600
    g = town(h, 51, .4) + dim(h, .3)
    g += hd("otto", 150, h * .74, .9, dict(eyes="normal", mouth="grit", brow="angry"), DU)
    g += hd("fennick", 310, h * .8, .85, dict(eyes="wide", mouth="tiny", brow="worried"), DU)
    g += hd("x_student_f", 470, h * .8, .85, dict(eyes="wide", mouth="tiny", brow="worried"), DU, flip=True)
    g += hd("mags", 650, h * .78, .9, dict(eyes="half", mouth="smile", brow="flat"), DU, flip=True)
    g += loaf(650, h * .96, .8) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 620
    g = town(h, 52, .4) + dim(h, .3)
    s, z = shot_bust(JK, h, dict(BLANK, eyes="half"), DU, side=1, s=1.6)
    g += s + pin(300, h * .85, 1.6)
    hs, _ = shot_hand(h, "open", x=250, y=h * .55, s=1.7, ang=160, skin="#e9d4c4", lit=DU)
    g += hs + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 40)])


# ---------------------------------------------------------------- P53
def p53():
    h = 480
    g = R(0, 0, W, h, "#2a2630") + "".join(R(0, y, W, 2, "#1a1620", op=.6) for y in range(0, h, 14))
    g += P(f"M 60,60 Q 160,40 260,70 L 250,200 L 70,210 Z", "#6a6a6a", stroke="#3a3a3a", sw=3) + P("M 80,90 L 240,100 M 80,140 L 235,150 M 90,180 L 235,185", stroke="#4a4a4a", sw=2, op=.7)
    g += pin(520, 250, 3.2) + rglow(520, 250, 160, "#8a7ad8", .25) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(4, 74, 50)])


# ---------------------------------------------------------------- P54
def p54():
    h = 720
    g = loc_granary(W, h, seed=54) + dim(h, .1, "#1a0a00") + rglow(400, h * .7, 300, "#ffb060", .3)
    g += R(60, h * .78, 680, 24, "#4a3220", stroke="#1a0c06", sw=3) + R(90, h * .8, 20, h * .15, "#2a1a10") + R(690, h * .8, 20, h * .15, "#2a1a10")
    g += "".join(R(120 + i * 140, h * .75, 90, 12, "#d8cfae", op=.9) for i in range(4))
    for k, x, y, s, f in (("kit", 120, .62, .8, 0), ("vesk", 250, .6, .8, 0), (JK, 400, .6, .85, 0), ("otto", 540, .62, .8, 1), ("fennick", 660, .66, .7, 1), ("mags", 200, .72, .66, 0), ("x_student_f", 600, .74, .66, 1)):
        g += hd(k, x, h * y, s, dict(eyes="normal", mouth="flat") if k != "otto" else dict(eyes="normal", mouth="smirk", brow="sharp"), GO, flip=bool(f))
    g += R(60, h * .78, 680, 24, "#4a3220", op=.9) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 46), (52, 2, 46)])


# ---------------------------------------------------------------- P55
def p55():
    h = 480
    g = loc_granary(W, h, seed=55) + dim(h, .35, "#1a0a00")
    g += R(60, h * .5, 680, h * .5, "#4a3220") + R(120, h * .56, 560, h * .36, "#d8cfae", op=.95)
    g += P(f"M 160,{h * .7:.0f} Q 300,{h * .6:.0f} 420,{h * .75:.0f} T 640,{h * .68:.0f}", stroke="#8a1c1c", sw=4) + "".join(E(200 + i * 110, h * .78, 8, 8, "#3a2c20") for i in range(4))
    s, _ = shot_hand(h, "relaxed", x=460, y=h * .05, s=2.0, ang=0, skin="#e9d4c4", lit=GO)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P56
def p56():
    h = 600
    g = loc_granary(W, h, seed=56) + dim(h, .3, "#1a0a00")
    s, z = shot_bust(JK, h, dict(BLANK, eyes="half", brow="soft"), GO, side=-1, s=1.6)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P57
def p57():
    h = 800
    g = town(h, 57, .4) + dim(h, .3)
    g += hd("otto", 240, h * .34, 1.6, dict(eyes="normal", mouth="smirk", brow="sharp"), VI)
    pg = R(0, 0, 300, 200, "#e8dfc0", stroke="#3a2c20", sw=6) + T(150, 80, "THE HUSH AND I", 34, "#2a1c10", font="Caveat", anchor="middle") + T(150, 130, "Volume One", 34, "#2a1c10", font="Caveat", anchor="middle")
    g += G(pg, 450, h * .26, 1, rot=-6) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P58
def p58():
    h = 760
    g = lake(h, 58, "night", hz=.45) + dim(h, .15, "#02030a")
    g += P(f"M 0,{h * .8:.0f} Q 300,{h * .74:.0f} 800,{h * .82:.0f} L 800,{h} L 0,{h} Z", "#120c14")
    g += G(back_head("jonah", rim=_rim(NI), cloth="#4a4048"), 510, h * .96 - 250 * 1.0, 1.0)
    g += G(back_head("otto", rim=_rim(NI), cloth="#1c2038"), 250, h * .96 - 250 * 1.0, 1.0)
    g += G(crumb(1), 380, h * .97, .6) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 2, 42), (4, 18, 40), (54, 6, 40), (54, 14, 40), (54, 22, 30)])
