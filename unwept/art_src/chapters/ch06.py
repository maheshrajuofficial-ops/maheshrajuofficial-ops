"""Chapter 6: Article Zero. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
from chapters.ch05 import crowd, glass_window

JH = dict(hl=False, mouth="flat")
DU, FI, GO, VI = None, light_for("fire"), light_for("warm"), light_for("violet")
import chapter_kit as _ck
_FEXPR = dict(dorian=dict(brow="angry", mouth="grit"), wren=dict(hl=False, mouth="flat"), jonah=dict(hl=False, mouth="flat"),
              otto=dict(brow="worried", eyes="wide", mouth="o"), iona=dict(brow="flat", mouth="flat"), solenne=dict(brow="flat", mouth="flat"))


def fig(key, fkey, x, ground, s, expr=None, rim="#9a7bff", lit=None):
    """figure with a canonical look per character (keeps the page small: every distinct look is stored once)"""
    if key == "jonah":
        key = "wren"
    ex = _FEXPR.get(key, expr)
    lt = lit if lit is VI else (FI if lit is FI else GO)
    return _ck.fig(key, fkey, x, ground, s, ex, rim=lt["rim"], lit=lt)


WC = "wren"  # Jonah in the Lanternhall coat, black gloves


def flame(x, y, s=1, col="#ffb347", core="#fff3c0", glow=True):
    """a tall flame, origin at its base centre (works for gold Stakefire and orange sword fire)"""
    g = ""
    if glow:
        g += C(0, -150, 150, col, op=.3, flt="blur30")
    g += P("M -60 0 Q -86 -90 -34 -170 Q -44 -120 -10 -214 Q 4 -270 26 -300 Q 24 -220 58 -170 Q 96 -90 60 0 Z", col, flt="glow", op=.95)
    g += P("M -34 0 Q -50 -70 -14 -130 Q -8 -100 6 -170 Q 14 -130 38 -100 Q 52 -50 34 0 Z", core, op=.95)
    return G(g, x, y, s)


def sparks(x, y, w, h, n=30, col="#ffd56b", seed=1, op=.9):
    return particles(x, y, w, h, n=n, color=col, rmax=2.8, seed=seed, op=op)


def table_top(y, h, col="#5a3a22", n=0):
    g = R(-10, y, W + 20, h - y + 10, col, stroke="#2a1a10", sw=3) + R(-10, y, W + 20, 8, "#d8a870", op=.45)
    g += R(-10, y + 8, W + 20, 26, "#000", op=.25)
    return g


def apple(x, y, r=26, bite=False):
    g = E(x + 3, y + r * .95, r * .9, r * .18, "#000", op=.35, flt="blur6")
    g += P(f"M {x} {y - r * .7} Q {x - r * 1.25} {y - r * 1.0} {x - r * 1.0} {y + r * .1} Q {x - r * .8} {y + r * 1.1} {x - r * .1} {y + r * .95} Q {x} {y + r * .9} {x + r * .1} {y + r * .95} Q {x + r * .8} {y + r * 1.1} {x + r * 1.0} {y + r * .1} Q {x + r * 1.25} {y - r * 1.0} {x} {y - r * .7} Z", "#b81f2a", stroke="#5a0a14", sw=2.5)
    g += P(f"M {x - r * .6} {y - r * .3} Q {x - r * .7} {y + r * .3} {x - r * .35} {y + r * .6}", stroke="#ff8a8a", sw=3, op=.6)
    g += P(f"M {x} {y - r * .7} Q {x + 3} {y - r * 1.2} {x + r * .25} {y - r * 1.4}", stroke="#3a2410", sw=3)
    g += P(f"M {x + 3} {y - r * 1.0} Q {x + r * .6} {y - r * 1.5} {x + r * .9} {y - r * 1.05} Q {x + r * .5} {y - r * .85} {x + 3} {y - r * 1.0} Z", "#3a8a3a")
    if bite:
        g += C(x + r * .95, y - r * .1, r * .55, "#f4e4b0", stroke="#d8c890", sw=2)
    return g


def book(x, y, w, h_, col="#3a1c1c", rot=0):
    g = R(0, 0, w, h_, col, stroke="#150a0a", sw=3, rx=4) + R(10, 0, 8, h_, "#150a0a", op=.55)
    g += R(w * .12, h_ * .2, w * .72, h_ * .12, "#c89a4a", op=.8) + R(w * .12, h_ * .42, w * .5, h_ * .06, "#c89a4a", op=.6)
    g += R(w - 6, 6, 6, h_ - 12, "#e8dcc0", op=.8)
    return G(g, x, y, 1, rot=rot)


def page(x, y, w, h_, col="#e8dcc0", rot=0, old=False):
    g = R(0, 0, w, h_, col, stroke="#8a7a5a", sw=3, rx=3)
    g += R(0, 0, w, h_, "#6a4a1a", op=.12 if old else .04)
    if old:
        g += P(f"M 0 {h_ * .7} Q {w * .2} {h_ * .62} {w * .3} {h_} L 0 {h_} Z", "#7a5a2a", op=.25)
    return G(g, x, y, 1, rot=rot)


# ---------------------------------------------------------------- P1
def p1():
    h = 700
    g = loc_dining_hall(W, h, seed=1, hy=.46)
    g += table_top(h * .78, h, "#6a4428")
    # two figures standing behind the table: only chest-up is visible
    g += E(300, h * .8, 120, 12, "#000", op=.4, flt="blur6")
    g += fig("jonah", "wren", 280, h * 1.0, .56, dict(hl=False, mouth="flat", look=(3, 2)), rim="#ffcf7a", lit=GO)
    g += fig("otto", "otto", 560, h * 1.0, .56, dict(eyes="normal", mouth="smile", blush=True, brow="soft"), rim="#ffcf7a", lit=GO)
    g += R(-10, h * .78, W + 20, h * .22 + 10, "#5a3a22", stroke="#2a1a10", sw=3) + R(-10, h * .78, W + 20, 8, "#d8a870", op=.45)
    g += R(180, h * .82, 190, 14, "#c8b898", rx=3, op=.9) + E(235, h * .8, 22, 12, "#c89a58") + apple(318, h * .8, 15)
    g += R(480, h * .82, 190, 14, "#c8b898", rx=3, op=.9) + E(570, h * .8, 36, 8, "#8a5a3a")
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 3, 30), (46, 4, 50)])


# ---------------------------------------------------------------- P2
def p2():
    h = 620
    g = loc_dining_hall(W, h, seed=2, hy=.44, students=False)
    g += R(0, 0, W, h, "#0a0614", op=.45)
    sil = human_silhouette(300, "#0a0812")
    g += repeat(sil, [(130, h * .98, 1.2, False), (690, h * .98, 1.15, True)])
    s, _ = shot_bust("dorian", h, dict(eyes="half", mouth="smirk", brow="sharp"), None, side=1, s=1.7)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 6, 42), (50, 74, 46)])


# ---------------------------------------------------------------- P3
def p3():
    h = 560
    g = loc_dining_hall(W, h, seed=3, hy=.4, students=False) + R(0, 0, W, h, "#0a0614", op=.5)
    g += table_top(h * .62, h)
    # soup bowl jumping
    g += E(560, h * .66, 90, 12, "#000", op=.4, flt="blur6")
    g += P("M 480 330 Q 480 400 560 404 Q 640 400 640 330 Z", "#d8d0c0", stroke="#6a5a4a", sw=3)
    g += E(560, 330, 80, 14, "#b87a3a") + E(560, 328, 70, 10, "#d89a50", op=.8)
    for i, (dx, dy, r_) in enumerate(((-70, -60, 7), (-30, -110, 6), (20, -90, 8), (70, -50, 6), (50, -130, 5), (-50, -25, 5))):
        g += C(560 + dx, 330 + dy, r_, "#d89a50", op=.9)
    s, _ = shot_hand(h, "open", x=250, y=h * .45, s=3.0, ang=-20, skin="#e9d9d0", lit=DU)
    g += s + speed_lines(250, h * .78, W, h, n=40, r0=140, color="#ffffff", op=.3, seed=3) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 26), (30, 4, 58), (30, 20, 62)])


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = loc_dining_hall(W, h, seed=4, hy=.46, students=False) + R(0, 0, W, h, "#0a0614", op=.6)
    s, z = shot_close("dorian", h, dict(eyes="half", mouth="smirk", brow="sharp", look=(2, 2)), None, side=-1, tilt=-6)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 6, 44), (52, 38, 44)])


# ---------------------------------------------------------------- P5
def p5():
    h = 500
    g = mood_bg("violet", h, seed=5) + rglow(400, h * .4, 340, "#8a5cff", .25)
    s, _ = shot_eyes("wren", h, dict(hl=False, mouth="flat"), VI)
    g += s
    for i in range(5):
        g += P(f"M {60 + i * 30} 464 L {60 + i * 30} 480", stroke="#9a6bff", sw=3, op=.6)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P6
def p6():
    h = 720
    g = loc_dining_hall(W, h, seed=6, hy=.44, students=False) + R(0, 0, W, h, "#0a0614", op=.5)
    s, _ = shot_hero("dorian", "dorian", h, dict(eyes="normal", mouth="smirk", brow="sharp"), light_for("fire"), x=560)
    g += s
    g += rglow(420, 330, 150, "#ffd56b", .45) + sparks(340, 250, 160, 160, 26, seed=6)
    g += P("M 380 300 L 400 270 L 420 300 L 400 330 Z", "#fff3c0", flt="glow") + speed_lines(400, 300, W, h, n=18, r0=40, color="#ffe29a", op=.5, seed=6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 36), (3, 50, 30)])


# ---------------------------------------------------------------- P7
def p7():
    h = 760
    g = loc_dining_hall(W, h, seed=7, hy=.46)
    g += R(0, 0, W, h, "#1a0a04", op=.35)
    g += table_top(h * .72, h)
    g += E(400, h * .74, 280, 20, "#000", op=.35, flt="blur14")
    g += rglow(400, h * .36, 360, "#ffcf6a", .55)
    g += flame(400, h * .7, 2.0, col="#f2b844", core="#fff6d0")
    s = human_silhouette(300, "#0a0812")
    g += repeat(s, [(70, h * 1.0, 1.25, False), (200, h * 1.02, 1.5, True), (610, h * 1.02, 1.5, False), (740, h * 1.0, 1.25, True), (330, h * 1.05, 1.7, False), (500, h * 1.05, 1.7, True)])
    g += sparks(250, 120, 300, 400, 40, seed=7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 46)])


# ---------------------------------------------------------------- P8
def p8():
    h = 520
    g = loc_dining_hall(W, h, seed=8, hy=.44, students=False) + R(0, 0, W, h, "#0a0614", op=.55)
    s, _ = shot_bust("wren", h, dict(hl=False, mouth="flat", look=(-3, -3), eyes="normal"), GO, side=1, s=1.5)
    g += s + rglow(210, 130, 200, "#ffcf6a", .35) + flame(130, h * .5, .55, col="#f2b844", core="#fff6d0") + sparks(40, 60, 220, 200, 14, seed=8)
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=None)


# ---------------------------------------------------------------- P9
def p9():
    h = 600
    g = loc_dining_hall(W, h, seed=9, hy=.44, students=False) + R(0, 0, W, h, "#0a0614", op=.5)
    s, _ = shot_two("otto", "wren", h, dict(eyes="pin", mouth="o", brow="worried", sweat=True), dict(hl=False, mouth="flat"), GO, swap=False)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 52), (50, 18, 46)])


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = loc_dining_hall(W, h, seed=10, hy=.44, students=False) + R(0, 0, W, h, "#0a0614", op=.5)
    g += hd("dorian", 580, 290, 1.25, dict(eyes="wide", mouth="o", brow="worried"), GO)
    s, _ = shot_back("wren", h, rim="#ffcf6a", x=210, s=1.9)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 4, 44), (52, 62, 40)])


def hall_dim(h, seed, hy=.44, students=False, op=.5):
    return loc_dining_hall(W, h, seed=seed, hy=hy, students=students) + R(0, 0, W, h, "#0a0614", op=op)


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = hall_dim(h, 11, op=.45) + table_top(h * .72, h)
    s, _ = shot_bust("otto", h, dict(eyes="pin", mouth="grit", brow="worried", sweat=True), GO, side=-1, s=1.5)
    g += s + rglow(500, 420, 240, "#ffcf6a", .25)
    g += book(430, 360, 270, 190, "#3a1c1c", rot=-8)
    g += R(445, 398, 210, 22, "#c89a4a", op=.0)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 62)])


# ---------------------------------------------------------------- P12
def p12():
    h = 640
    g = hall_dim(h, 12, op=.5)
    s, _ = shot_bust("wren", h, dict(hl=False, mouth="flat", eyes="half", look=(0, 5)), GO, side=1, s=1.45)
    g += s
    # pages flicking
    for i in range(7):
        a = -40 + i * 12
        g += G(R(0, -140, 190, 140, "#e8dcc0", stroke="#8a7a5a", sw=2, op=.85 - i * .08), 460, 560, 1, rot=a)
    g += speed_lines(460, 560, W, h, n=30, r0=120, color="#fff0c0", op=.25, seed=12)
    g += R(0, 560, W, 90, "#0a0614", op=.7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 82, 30), (3, 6, 40), (3, 22, 40)])


# ---------------------------------------------------------------- P13
def p13():
    h = 640
    g = hall_dim(h, 13, op=.65)
    g += page(70, 60, 660, 380, "#e8dcc0")
    g += R(110, 100, 580, 8, "#3a2a1a", op=.5)
    for i, ln in enumerate(("S3. The challenged party names their claim", "and writes the rules of the contest.")):
        g += R(100, 126 + i * 40 - 6, 600, 36, "#ffe14a", op=.55 if i < 2 else 0) + T(110, 150 + i * 40, ln, 28, "#2a1a10", font="Inter")
    for i, ln in enumerate(("S7. The Tally enforces each rule AS WRITTEN.", "Intent is not considered.")):
        g += R(100, 266 + i * 40 - 6, 600, 36, "#ffe14a", op=.55) + T(110, 290 + i * 40, ln, 28, "#2a1a10", font="Inter")
    for k in (0, 1):
        for j in range(3):
            g += R(110, 190 + k * 120 + j * 12, 560 - j * 80, 3, "#5a4a3a", op=.4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 480
    g = hall_dim(h, 14, op=.5)
    s, _ = shot_eyes("dorian", h, dict(brow="angry", eyes="normal", mouth="grit"), None)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 620
    g = vgrad(W, h, [(0, "#1a1208"), (1, "#0a0604")]) + rglow(400, 320, 400, "#ffcf6a", .18)
    g += page(90, 70, 620, 480, "#cdb98a", rot=-1.5, old=True)
    g += G(T(0, 0, "ARTICLE ZERO.", 46, "#4a2a10", font="Inter", weight="bold", anchor="middle") +
           T(0, 60, "No Stakefire offered by the Unlit", 30, "#4a2a10", font="Inter", anchor="middle") +
           T(0, 100, "may be refused.", 30, "#4a2a10", font="Inter", anchor="middle"), 400, 250, 1, rot=-1.5)
    g += R(160, 318, 480, 5, "#ffd56b", op=.6, flt="glow")
    for j in range(5):
        g += R(150, 430 + j * 20, 500 - j * 60, 3, "#6a5a3a", op=.25)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P16
def p16():
    h = 600
    g = vgrad(W, h, [(0, "#1a1208"), (1, "#0a0604")]) + rglow(400, 300, 380, "#ffcf6a", .18)
    g += page(60, 100, 680, 360, "#cdb98a", old=True)
    g += T(400, 250, "ARTICLE ZERO.", 40, "#4a2a10", font="Inter", weight="bold", anchor="middle")
    g += T(400, 310, "No Stakefire offered by the Unlit may be refused.", 26, "#4a2a10", font="Inter", anchor="middle")
    g += R(110, 322, 580, 6, "#ffd56b", op=.6, flt="glow")
    s, _ = shot_hand(h, "relaxed", x=715, y=520, s=2.3, ang=180, glove=True, skin="#1c1822", lit=GO)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 76, 42), (50, 76, 46)])


# ---------------------------------------------------------------- P17
def p17():
    h = 480
    g = mood_bg("warm", h, seed=17)
    s, _ = shot_eyes("wren", h, dict(hl=False, mouth="flat", look=(1, 4), eyes="half"), GO)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P18
def p18():
    h = 620
    g = hall_dim(h, 18, op=.5) + table_top(h * .78, h)
    s, _ = shot_two("wren", "otto", h, dict(hl=False, mouth="flat"), dict(eyes="wide", mouth="open", brow="worried"), GO)
    g += s + book(300, 470, 220, 150, "#3a1c1c", rot=-4) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, (30, 3, 40), (52, 20, 42)])


# ---------------------------------------------------------------- P19
def p19():
    h = 560
    g = hall_dim(h, 19, op=.55)
    s, _ = shot_close("otto", h, dict(eyes="wide", mouth="open", brow="worried", sweat=True), GO, side=1)
    g += speed_lines(560, 280, W, h, n=70, r0=230, color="#ffffff", op=.3, seed=19)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 6, 36)])


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = loc_dining_hall(W, h, seed=20, hy=.44) + R(0, 0, W, h, "#0a0614", op=.35)
    g += rglow(400, 120, 300, "#ffcf6a", .35) + flame(400, 260, .5, col="#f2b844", core="#fff6d0")
    g += table_top(h * .76, h)
    g += fig("dorian", "dorian", 250, h * 1.08, .52, dict(eyes="wide", mouth="open", brow="worried"), rim="#ffcf7a", lit=GO)
    g += fig("otto", "otto", 560, h * 1.08, .52, dict(eyes="wide", mouth="o", brow="worried", sweat=True), rim="#ffcf7a", lit=GO)
    g += R(-10, h * .76, W + 20, h * .24 + 10, "#5a3a22", stroke="#2a1a10", sw=3) + R(-10, h * .76, W + 20, 8, "#d8a870", op=.45)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 30), (60, 3, 34)])


def rune_ring(x, y, r, col="#ffd56b", op=.6, n=12):
    g = C(x, y, r, "none", stroke=col, sw=3, op=op) + C(x, y, r * .8, "none", stroke=col, sw=1.5, op=op)
    for i in range(n):
        a = i * math.tau / n
        g += P(f"M {x + math.cos(a) * r * .8:.0f} {y + math.sin(a) * r * .8:.0f} L {x + math.cos(a) * r:.0f} {y + math.sin(a) * r:.0f}", stroke=col, sw=2, op=op)
    return g


# ---------------------------------------------------------------- P21
def p21():
    h = 600
    g = mood_bg("gold", h, seed=21) + rglow(400, 300, 360, "#ffd56b", .45)
    g += rune_ring(400, 300, 220, op=.5) + rune_ring(400, 300, 140, op=.4, n=8)
    g += speed_lines(400, 300, W, h, n=60, r0=240, color="#ffe29a", op=.35, seed=21)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split")


# ---------------------------------------------------------------- P22
def p22():
    h = 720
    g = hall_dim(h, 22, op=.55)
    s, _ = shot_hand(h, "relaxed", x=240, y=h * .48, s=2.8, ang=60, glove=True, skin="#1c1822", lit=GO)
    # gold trail of strokes behind the fingertip
    tr = ""
    for i in range(5):
        tr += P(f"M {330 + i * 70} {430 - i * 14} q 20 -50 40 0 t 40 -10", stroke="#ffd56b", sw=5, op=.8 - i * .12, flt="glow")
    g += tr + s + sparks(300, 300, 400, 200, 24, seed=22) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(40, 4, 56), (6, 80, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = hall_dim(h, 23, op=.55) + rglow(400, 250, 320, "#ffcf6a", .25)
    s, _ = shot_close("dorian", h, dict(eyes="closed", mouth="open", brow="sharp"), GO, side=0, tilt=-10)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(10, 2, 80)])


# ---------------------------------------------------------------- P24
def p24():
    h = 540
    g = hall_dim(h, 24, op=.45) + table_top(h * .62, h)
    g += R(150, h * .66, 500, 50, "#3a3a48", rx=6, stroke="#1a1a24", sw=3, op=.9)
    g += apple(400, 360, 46)
    g += rglow(400, 330, 200, "#ffcf6a", .25) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(52, 72, 40)])


# ---------------------------------------------------------------- P25
def p25():
    h = 640
    g = loc_corridor(W, h, seed=25) + R(0, 0, W, h, "#0a0614", op=.3)
    s, _ = shot_two("otto", "wren", h, dict(eyes="pin", mouth="open", brow="worried", sweat=True), dict(hl=False, mouth="flat", eyes="half"), GO)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 54), (54, 18, 40)])


# ---------------------------------------------------------------- P26
def p26():
    h = 760
    g = loc_corridor(W, h, seed=26, hy=.5) + R(0, 0, W, h, "#10062a", op=.45)
    g += R(40, 60, 280, h * .76, "#08040f", op=.55, rx=6)
    g += E(400, h * .93, 90, 12, "#000", op=.5, flt="blur6")
    g += fig("wren", "wren", 470, h * .95, .62, dict(hl=False, mouth="flat", eyes="half", look=(-3, 0)), rim="#9a6bff", lit=light_for("violet"))
    g += rglow(400, 320, 260, "#8a5cff", .2) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 44), (3, 24, 40), (3, 40, 40), (3, 56, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 700
    g = loc_ring(W, h, seed=27)
    g += fig("iona", "iona", 112, h * .56, .26, dict(brow="flat", mouth="flat"), rim="#ffcf7a", lit=GO)
    g += fig("solenne", "solenne", 650, h * .30, .2, dict(brow="flat", mouth="flat"), rim="#ffcf7a", lit=GO)
    g += R(14, h * .5, 190, 12, "#1a1220", stroke="#4a3a58", sw=3)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 3, 36), (50, 4, 46)])


# ---------------------------------------------------------------- P28
def p28():
    h = 1100
    g = loc_ring(W, h, seed=28, horizon=.74)
    g += rglow(400, 330, 420, "#ffcf6a", .45) + flame(400, 520, 2.4, col="#f2b844", core="#fff6d0")
    g += sparks(150, 60, 500, 500, 50, seed=28)
    w1, _ = sys_window(40, 600, 270, ["DORIAN ASHGRAVE", "THRUM"], kind="screen", size=26)
    g += w1 + R(60, 690, 230, 20, "#6fb8ff", rx=4, flt="glow") + T(250, 712, "100%", 18, "#fff", anchor="end")
    w2, _ = sys_window(490, 600, 270, ["WREN CALLOWAY", "UNLIT"], kind="under", size=26)
    g += w2
    g += fig("dorian", "dorian", 220, h * .96, .3, dict(brow="sharp"), rim="#ffcf7a", lit=GO)
    g += fig("wren", "wren", 590, h * .96, .3, dict(hl=False, mouth="flat"), rim="#ffcf7a", lit=GO)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P29
def p29():
    h = 760
    g = loc_ring(W, h, seed=29) + R(0, 0, W, h, "#1a0a04", op=.3)
    s, _ = shot_hero("dorian", "dorian", h, dict(eyes="normal", mouth="grit", brow="sharp"), FI, x=520)
    g += s
    bl = P("M -14 0 L 14 0 L 18 -520 L 0 -560 L -18 -520 Z", "#c8c8d8", stroke="#3a3a4a", sw=3) + R(-60, 0, 120, 16, "#c89a4a", rx=4) + R(-8, 16, 16, 90, "#3a1c1c")
    g += G(bl, 150, 700, 1, rot=8) + flame(110, 190, 1.5, col="#ff7a1a", core="#ffd36a") + sparks(40, 60, 300, 400, 40, "#ffb35a", seed=29)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 24), (3, 16, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 640
    g = loc_ring(W, h, seed=30)
    g += shot_wide("wren", "wren", h, dict(hl=False, mouth="smirk", brow="flat"), GO, x=470, s=.62, ground=h * .98)[0]
    g += apple(150, 560, 62, bite=True) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 24), (30, 4, 34)])


def flip_svg(svg, x):
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{svg}</g>'


def ring_bg(h, seed, horizon=.56, dim=0.0):
    g = loc_ring(W, h, seed=seed, horizon=horizon)
    return g + (R(0, 0, W, h, "#1a0a04", op=dim) if dim else "")


# ---------------------------------------------------------------- P31
def p31():
    h = 560
    g = loc_ring(W, h, seed=31, horizon=.7) + R(0, 0, W, h, "#0a0614", op=.4)
    g += R(0, h * .72, W, h * .28, "#1a1220") + R(0, h * .72, W, 10, "#c89a4a", op=.6)
    s, _ = shot_bust("iona", h, dict(brow="flat", mouth="flat", eyes="normal"), GO, side=-1, s=1.6)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 10, 38)])


# ---------------------------------------------------------------- P32
def p32():
    h = 760
    g = loc_ring(W, h, seed=32, horizon=.6)
    sh, _ = shot_hero("dorian", "dorian", h, dict(eyes="normal", mouth="grit", brow="angry"), FI, x=300)
    g += dutch(sh, h, -7)
    arc = P("M 480 60 Q 760 160 560 620", stroke="#ffb35a", sw=44, op=.9, flt="glow") + P("M 480 60 Q 760 160 560 620", stroke="#fff3c0", sw=14)
    g += arc + sparks(400, 100, 380, 500, 40, "#ffb35a", seed=32)
    g += speed_lines(560, 520, W, h, n=60, r0=150, color="#ffd89a", op=.4, seed=32)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(3, 3, 34), (52, 3, 40)])


# ---------------------------------------------------------------- P33
def p33():
    h = 640
    g = loc_ring(W, h, seed=33)
    y = h * .88
    g += P(f"M 60 {y} L 420 {y - 60} L 760 {y + 20}", stroke="#ff7a1a", sw=30, op=.85, flt="glow")
    g += P(f"M 60 {y} L 420 {y - 60} L 760 {y + 20}", stroke="#ffd36a", sw=9)
    for i in range(9):
        g += flame(110 + i * 80, y - 8 - (i % 3) * 16, .35, col="#ff7a1a", core="#ffd36a", glow=False)
    g += E(300, h * .8, 70, 9, "#000", op=.5, flt="blur6")
    g += fig("wren", "wren", 300, h * .84, .5, dict(hl=False, mouth="smirk", brow="flat", eyes="half"), rim="#ffb35a", lit=FI)
    g += mist(-100, h * .5, W + 200, 300, n=10, color="#8a7a80", op=.3, seed=33) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 4, 42)])


# ---------------------------------------------------------------- P34
def p34():
    h = 860
    g = loc_ring(W, h, seed=34) + R(0, 0, W, h, "#06101a", op=.4)
    g += fig("dorian", "dorian", 560, h * 1.0, .82, dict(eyes="normal", mouth="grit", brow="angry"), rim="#6fb8ff", lit=light_for("white"))
    for (x, y, w_, hh) in ((470, 150, 180, 190), (590, 740, 150, 110), (520, 330, 170, 120)):
        g += R(x, y, w_, hh, "none", stroke="#6fb8ff", sw=3, op=.8, flt="glow")
        g += P(f"M {x} {y + 22} L {x} {y} L {x + 22} {y} M {x + w_ - 22} {y + hh} L {x + w_} {y + hh} L {x + w_} {y + hh - 22}", stroke="#fff", sw=4)
    g += P("M 470 280 L 380 330", stroke="#6fb8ff", sw=3) + P("M 590 760 L 380 640", stroke="#6fb8ff", sw=3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 36), (3, 20, 36), (3, 36, 36), (3, 56, 36), (3, 72, 36)])


# ---------------------------------------------------------------- P35
def p35():
    h = 1250
    g = loc_ring(W, h, seed=35)
    rows = [(.2, "#ffb35a", "M 120 {y} Q 420 {y2} 700 {y}"), (.5, "#ff7a1a", "M 110 {y2} Q 400 {y} 720 {y3}"), (.82, "#ffd36a", "M 100 {y} Q 420 {y3} 720 {y2}")]
    for i, (t, c, pth) in enumerate(rows):
        y = h * t
        g += R(0, y - 150, W, 300, "#0a0614", op=.15) if i != 1 else ""
        d = pth.format(y=y, y2=y - 120, y3=y + 90)
        g += P(d, stroke=c, sw=40, op=.8, flt="glow") + P(d, stroke="#fff3c0", sw=10)
        g += fig("dorian", "dorian", 170 + i * 60, y + 170, .34, dict(eyes="normal", mouth="grit", brow="angry"), rim="#ffb35a", lit=FI)
        gj = fig("wren", "wren", 590 - i * 50, y + 170, .34, dict(hl=False, mouth="flat", eyes="half"), rim="#ffb35a", lit=FI)
        g += f'<g opacity=".3" transform="translate(-60,0)">{gj}</g><g opacity=".5" transform="translate(-30,0)">{gj}</g>' + gj
        g += apple(700 - i * 40, y + 190, 16, bite=True)
        g += mist(-100, y + 120, W + 200, 100, n=4, color="#8a7a80", op=.2, seed=35 + i)
    g += sparks(0, 0, W, h, 40, "#ffb35a", seed=35)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(10, 2, 80)])


# ---------------------------------------------------------------- P36
def p36():
    h = 560
    g = loc_ring(W, h, seed=36, horizon=.8) + R(0, 0, W, h, "#0a0614", op=.35)
    g += repeat(human_silhouette(300, "#0e0a16"), [(80, h * 1.0, 1.0, False), (700, h * 1.0, 1.0, True), (400, h * 1.02, .9, False)])
    s, _ = shot_two("x_student_m", "x_student_f", h, dict(mouth="flat", eyes="normal"), dict(mouth="o", eyes="wide"), None)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 46), (50, 18, 46)])


# ---------------------------------------------------------------- P37
def p37():
    h = 440
    g = loc_ring(W, h, seed=37, horizon=.72) + R(0, 0, W, h, "#0a0614", op=.4)
    g += R(0, h * .74, W, h * .26, "#1a1220") + R(0, h * .74, W, 8, "#c89a4a", op=.6)
    s, _ = shot_bust("iona", h, dict(eyes="half", mouth="flat", brow="sharp"), GO, side=1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 8, 46)])


# ---------------------------------------------------------------- P38
def p38():
    h = 620
    g = loc_ring(W, h, seed=38) + R(0, 0, W, h, "#1a0a04", op=.3)
    s, _ = shot_two("dorian", "wren", h, dict(eyes="pin", mouth="grit", brow="angry", sweat=True), dict(hl=False, mouth="flat", eyes="half"), FI)
    g += s
    w1, _ = sys_window(40, 520, 250, ["THRUM"], kind="screen", size=22)
    g += w1 + R(56, 544, 150, 12, "#6fb8ff", rx=3) + R(206, 544, 70, 12, "#1a2a4a", rx=3) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 40), (50, 18, 46)])


# ---------------------------------------------------------------- P39
def p39():
    h = 560
    g = loc_ring(W, h, seed=39) + R(0, 0, W, h, "#1a0a04", op=.35)
    s, _ = shot_close("dorian", h, dict(eyes="wide", mouth="o", brow="angry", sweat=True), FI, side=0, tilt=4)
    g += s
    for i in range(16):
        a = i * math.tau / 16
        g += P(f"M {400 + math.cos(a) * 380:.0f} {280 + math.sin(a) * 300:.0f} L {400 + math.cos(a) * 250:.0f} {280 + math.sin(a) * 200:.0f}", stroke="#ffd89a", sw=2, op=.35)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P40
def p40():
    h = 1100
    g = loc_ring(W, h, seed=40, horizon=.5)
    cy = h * .68
    for i, (rx, op) in enumerate(((560, .5), (420, .6), (290, .75), (170, .9))):
        g += E(400, cy, rx, rx * .34, "none", stroke="#ff7a1a", sw=60 - i * 10, op=op * .7, flt="blur6")
        g += E(400, cy, rx, rx * .34, "none", stroke="#ffd36a", sw=14, op=op)
    for i in range(18):
        a = i * math.tau / 18
        g += flame(400 + math.cos(a) * 420, cy + math.sin(a) * 140, .55, col="#ff7a1a", core="#ffd36a", glow=False)
    g += rglow(400, cy, 480, "#ff7a1a", .35)
    g += fig("dorian", "dorian", 400, cy + 40, .3, dict(eyes="closed", mouth="open", brow="angry"), rim="#ffb35a", lit=FI)
    g += repeat(human_silhouette(300, "#0e0a16"), [(60 + i * 90, h * .5 + (i % 2) * 30, .55, i % 2 == 0) for i in range(9)])
    g += sparks(0, 200, W, 800, 60, "#ffb35a", seed=40)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P41
def p41():
    h = 720
    g = loc_ring(W, h, seed=41, horizon=.5) + R(0, 0, W, h, "#1a0a04", op=.3)
    cy = h * .72
    for i in range(10):
        a = i * math.tau / 10
        g += flame(400 + math.cos(a) * 340, cy + math.sin(a) * 110 - 40, .9, col="#ff7a1a", core="#ffd36a", glow=False)
    g += rglow(400, cy - 150, 300, "#ffb35a", .35)
    g += E(400, cy + 14, 240, 22, "#000", op=.4, flt="blur6")
    g += fig("dorian", "dorian", 330, cy, .48, dict(eyes="wide", mouth="o", brow="worried"), rim="#ffb35a", lit=FI)
    g += fig("wren", "wren", 470, cy, .48, dict(hl=False, mouth="flat", eyes="half"), rim="#ffb35a", lit=FI)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(2, 60, 30), (2, 76, 30)])


# ---------------------------------------------------------------- P42
def p42():
    h = 600
    g = loc_ring(W, h, seed=42) + R(0, 0, W, h, "#1a0a04", op=.5) + rglow(400, 250, 300, "#ffb35a", .35)
    g += hd("dorian", 230, 230, 1.45, dict(eyes="wide", mouth="o", brow="worried", sweat=True), FI)
    g += hd("wren", 570, 230, 1.45, dict(hl=False, mouth="flat"), FI, flip=True)
    g += R(0, 440, W, 160, "#0a0614", op=.55)
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(50, 76, 40)])


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = loc_ring(W, h, seed=43) + R(0, 0, W, h, "#1a0a04", op=.3)
    for i in range(7):
        g += flame(80 + i * 110, h * .9, .5, col="#ff7a1a", core="#ffd36a", glow=False)
    g += E(400, h * .93, 80, 10, "#000", op=.5, flt="blur6")
    g += fig("dorian", "dorian", 400, h * .95, .6, dict(eyes="pin", mouth="open", brow="worried", sweat=True), rim="#ffb35a", lit=FI)
    w1, _ = sys_window(500, 40, 260, ["THRUM  22%"], kind="screen", size=22)
    g += w1 + R(516, 76, 40, 12, "#6fb8ff", rx=3) + R(556, 76, 170, 12, "#1a2a4a", rx=3)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(3, 4, 46)])


# ---------------------------------------------------------------- P44
def p44():
    h = 560
    g = loc_ring(W, h, seed=44) + R(0, 0, W, h, "#1a0a04", op=.4)
    s, _ = shot_bust("wren", h, dict(hl=False, mouth="smirk", brow="flat", eyes="half"), FI, side=-1, s=1.6)
    g += s + apple(660, 440, 54, bite=True) + P("M 640 420 Q 660 450 690 440", "#d8c890", sw=0)
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(52, 6, 42)])


# ---------------------------------------------------------------- P45
def p45():
    h = 760
    g = loc_ring(W, h, seed=45) + R(0, 0, W, h, "#2a0404", op=.45)
    g += rglow(400, 200, 380, "#ff3a2a", .45)
    g += flame(560, 330, 1.6, col="#ff5a1a", core="#fff3c0")
    sh, _ = shot_hero("dorian", "dorian", h, dict(eyes="wide", mouth="open", brow="angry", sweat=True), FI, x=400)
    g += dutch(sh, h, 5)
    g += sparks(100, 0, 600, 500, 50, "#ff9a4a", seed=45)
    w1, _ = sys_window(500, 560, 270, ["WARNING:", "OVERDRAW"], kind="under", size=28)
    g += w1.replace("#9a6bff", "#ff3a2a").replace("#8a5cff", "#ff2a1a") + speed_lines(400, 300, W, h, n=50, r0=200, color="#ffb08a", op=.3, seed=45)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(3, 3, 40), (55, 3, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 520
    g = loc_ring(W, h, seed=46, horizon=.72) + R(0, 0, W, h, "#0a0614", op=.35)
    g += R(0, h * .66, W, h * .34, "#1a1220") + R(0, h * .66, W, 10, "#c89a4a", op=.6)
    g += fig("iona", "iona", 480, h * 1.15, .55, dict(eyes="wide", mouth="open", brow="worried"), rim="#ffcf7a", lit=GO)
    g += repeat(fig("x_instructor", "x_instructor", 0, 0, .5, dict(eyes="wide", mouth="o"), rim="#ffcf7a", lit=GO), [(150, h * 1.15), (320, h * 1.15), (680, h * 1.15, 1, True)])
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P47
def p47():
    h = 640
    g = loc_ring(W, h, seed=47) + R(0, 0, W, h, "#0a0614", op=.45)
    y = h * .78
    bl = P("M -14 0 L 14 0 L 18 -480 L 0 -520 L -18 -480 Z", "#b8b8c8", stroke="#3a3a4a", sw=3) + R(-60, 0, 120, 16, "#c89a4a", rx=4) + R(-8, 16, 16, 80, "#3a1c1c")
    g += G(bl, 400, y, 1, rot=86)
    g += mist(250, y - 140, 300, 140, n=8, color="#8a7a80", op=.35, seed=47) + flame(150, y + 10, .4, col="#ff7a1a", core="#ffd36a")
    g += E(400, y + 20, 280, 14, "#000", op=.4, flt="blur6")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P48
def p48():
    h = 680
    g = loc_ring(W, h, seed=48) + R(0, 0, W, h, "#0a0614", op=.35)
    g += rglow(400, 200, 400, "#ffcf6a", .5) + flame(400, 380, 1.5, col="#f2b844", core="#fff6d0") + sparks(150, 50, 500, 300, 40, seed=48)
    g += fig("wren", "wren", 400, h * .98, .45, dict(hl=False, mouth="flat"), rim="#ffcf7a", lit=GO)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 50), (30, 12, 60)])


# ---------------------------------------------------------------- P49
def p49():
    h = 460
    g = loc_ring(W, h, seed=49, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.3)
    g += shot_wide("wren", "wren", h, dict(hl=False, mouth="flat"), GO, x=400, s=.3, ground=h * .88)[0]
    g += mist(-100, h * .4, W + 200, 200, n=6, color="#c8a8b0", op=.15, seed=49)
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P50
def p50():
    h = 620
    g = mood_bg("gold", h, seed=50) + rglow(400, 330, 360, "#ffd56b", .45)
    g += rune_ring(400, 330, 230, op=.6) + rune_ring(400, 330, 160, op=.5, n=8)
    g += P("M 300 330 L 360 330 M 440 330 L 500 330 M 400 230 L 400 290 M 400 370 L 400 430", stroke="#ffd56b", sw=5, op=.8, flt="glow")
    g += sparks(150, 120, 500, 420, 40, seed=50)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P51
def p51():
    h = 560
    g = loc_ring(W, h, seed=51) + R(0, 0, W, h, "#0a0614", op=.45)
    s, _ = shot_close("otto", h, dict(eyes="wide", mouth="tiny", brow="worried", welling=True, tears=True, blush=True), GO, side=0)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P52
def p52():
    h = 520
    g = loc_ring(W, h, seed=52, horizon=.6) + R(0, 0, W, h, "#0a0614", op=.2)
    g += fig("wren", "wren", 160, h * .96, .46, dict(hl=False, mouth="smirk", brow="flat"), rim="#ffcf7a", lit=GO)
    g += P("M 200 190 Q 440 20 640 380", stroke="#ffd56b", sw=3, op=.55)
    for i in range(1, 6):
        t = i / 6
        x = (1 - t) ** 2 * 200 + 2 * t * (1 - t) * 440 + t * t * 640
        y = (1 - t) ** 2 * 190 + 2 * t * (1 - t) * 20 + t * t * 380
        g += C(x, y, 5, "#ffd56b", op=.4)
    g += apple(500, 120, 14, bite=True)
    g += R(620, 390, 54, 70, "#2a2a36", stroke="#0a0a14", sw=3, rx=4) + R(614, 384, 66, 10, "#4a4a5a", rx=3)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(4, 3, 20), (60, 4, 36)])


# ---------------------------------------------------------------- P53
def p53():
    h = 700
    g = loc_ring(W, h, seed=53, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.2)
    g += rglow(400, 300, 400, "#ffcf6a", .25)
    sil = human_silhouette(300, "#0e0a16")
    places = [(40 + i * 62, h * (.78 + (i % 3) * .07), .9 + (i % 3) * .1, i % 2 == 0) for i in range(13)]
    g += repeat(sil, places)
    g += repeat(human_silhouette(300, "#2a1018"), [(250, h * .93, .8, False), (330, h * .93, .8, True)])
    g += sparks(0, 0, W, 400, 60, "#ffd56b", seed=53)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(3, 3, 60)])


# ---------------------------------------------------------------- P54
def p54():
    h = 620
    g = loc_ring(W, h, seed=54, horizon=.7) + R(0, 0, W, h, "#0a0614", op=.55)
    g += R(0, h * .75, W, h * .25, "#3a3a46") + R(0, h * .75, W, 8, "#1a1a24")
    s, _ = shot_close("dorian", h, dict(eyes="half", mouth="grit", brow="angry", sweat=True), FI, side=-1, tilt=18)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 6, 44), (52, 30, 44)])


# ---------------------------------------------------------------- P55
def p55():
    h = 640
    g = loc_academy_bridge(W, h, seed=55) + R(0, 0, W, h, "#0a0614", op=.3)
    s, _ = shot_two("otto", "wren", h, dict(eyes="welling", mouth="open", brow="worried", tears=True, blush=True), dict(hl=False, mouth="flat"), light_for("dawn") or DAWN)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 46), (54, 18, 42)])


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = loc_academy_bridge(W, h, seed=56) + R(0, 0, W, h, "#1a0a3a", op=.45)
    g += E(560, h * .9, 60, 8, "#000", op=.5, flt="blur6")
    g += fig("otto", "otto", 600, h * .86, .32, dict(eyes="closed", mouth="tiny", blush=True, welling=True), rim="#b48cff", lit=VI)
    s, _ = shot_back("wren", h, rim="#b48cff", x=210, s=1.7)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 60), (30, 20, 60)])


# ---------------------------------------------------------------- P57
def p57():
    h = 680
    g = loc_records_room(W, h, seed=57) + R(0, 0, W, h, "#0a0614", op=.2)
    g += rglow(280, 330, 300, "#ffcf6a", .35)
    g += R(60, 468, 240, 50, "#2a1c14") + R(90, 440, 70, 40, "#4a3a28", stroke="#1a1208", sw=2)
    g += P("M 160 450 L 400 280 L 400 420 Z", "#ffe29a", op=.25) + C(130, 440, 14, "#ffe29a", flt="glow")
    s, _ = shot_bust("solenne", h, dict(eyes="half", mouth="flat", brow="flat"), GO, side=1, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 4, 40)])


# ---------------------------------------------------------------- P58
def p58():
    h = 600
    g = loc_records_room(W, h, seed=58) + R(0, 0, W, h, "#0a0614", op=.5) + rglow(400, 330, 280, "#ffcf6a", .3)
    cx, cy = 400, 350
    g += C(cx, cy, 130, "#2a2018", stroke="#c89a4a", sw=6) + C(cx, cy, 100, "#14100a", stroke="#8a6a2a", sw=3)
    for i in range(24):
        a = i * math.tau / 24
        g += P(f"M {cx + math.cos(a) * 100:.0f} {cy + math.sin(a) * 100:.0f} L {cx + math.cos(a) * 118:.0f} {cy + math.sin(a) * 118:.0f}", stroke="#ffe29a", sw=2)
    g += P(f"M {cx} {cy} L {cx + 60} {cy - 80}", stroke="#ffd56b", sw=6, flt="glow")
    s, _ = shot_hand(h, "relaxed", x=520, y=180, s=2.2, ang=-30, skin="#e9d9d0", lit=GO)
    g += s
    g += R(540, 500, 220, 56, "#06080a", stroke="#ffcf6a", sw=2, rx=6) + T(650, 538, "FRAME 2,114", 32, "#ffe29a", anchor="middle", flt="glow")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 24)])


# ---------------------------------------------------------------- P59
def p59():
    h = 640
    g = vgrad(W, h, [(0, "#1a1204"), (1, "#0a0802")]) + rglow(400, 320, 420, "#ffcf6a", .3)
    inner = fig("dorian", "dorian", 250, h * 1.0, .62, dict(eyes="normal", mouth="grit", brow="angry"), rim="#ffe29a", lit=GO)
    inner += fig("wren", "wren", 560, h * 1.0, .62, dict(hl=False, mouth="flat"), rim="#ffe29a", lit=GO)
    g += f'<g opacity=".62">{inner}</g>' + R(0, 0, W, h, "#ffb830", op=.18)
    for y in range(0, h, 6):
        g += R(0, y, W, 2, "#000", op=.18)
    g += C(215, 250, 46, "none", stroke="#ffe29a", sw=4, flt="glow") + C(520, h * .96, 50, "none", stroke="#ffe29a", sw=4, flt="glow")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 50), (4, 15, 50)])


# ---------------------------------------------------------------- P60
def p60():
    h = 620
    g = loc_records_room(W, h, seed=60) + R(0, 0, W, h, "#0a0614", op=.4)
    g += rglow(150, 250, 220, "#ffcf6a", .3)
    g += repeat(fig("wren", "wren", 0, 0, .4, dict(hl=False, mouth="flat"), rim="#ffe29a", lit=GO), [(120, 400)]).replace('<use ', '<use opacity=".3" ')
    s, _ = shot_close("solenne", h, dict(eyes="normal", mouth="tiny", brow="soft", look=(-4, 1)), GO, side=1)
    g += s
    g += G(R(0, 0, 220, 140, "#e8dcc0", stroke="#8a7a5a", sw=3, rx=3) + "".join(T(14, 30 + i * 30, t, 22, "#2a1a10", font="Inter") for i, t in enumerate(("60.00 x5", "11 frames", "No attacks", "Pyrebloom: center"))), 40, 440, 1, rot=-4)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 44)])
