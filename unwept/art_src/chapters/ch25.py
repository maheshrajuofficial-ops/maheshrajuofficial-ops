"""Chapter 25: Siege Of Lanterns. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast.tomorrow import tomorrow as _tomorrow, tomorrow_bust as _tbust
import random

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
GL = dict(GOLD)
CALM = dict(JH, eyes="half", brow="soft")
BLANK = dict(JH, eyes="normal", brow="flat")
WORRY = dict(eyes="normal", mouth="frown", brow="worried")
JK, JF = "wren_tunic", "wren_exile"
GOLDC = "#ffd56b"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def _canon(key, expr):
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
    g = lake(h, seed, time, hz)
    for x, s in ((90, 1.0), (150, .8), (700, .9)):
        y = h * .93
        g += R(x - 22 * s, y - 50 * s, 44 * s, 50 * s, "#2a2230", rx=4, stroke="#0a0810", sw=2) + R(x - 22 * s, y - 38 * s, 44 * s, 4, "#6a5a78", op=.6)
    return g


def tom(x, ground, s, flip=False, rot=0, op=None):
    g = G(reuse("tom25", (), lambda: _tomorrow(1)), x, ground, s, op=op, rot=rot)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def murm(places):
    return repeat(murmur(1.0), places)


def sil(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def banner(x, y, s=1, col="#2f5a40", lean=0):
    return G(P("M 0,0 L 0,-150", stroke="#1a1410", sw=4) + P("M 2,-148 l 44,10 l -10,22 l 12,24 l -46,-8 Z", col, stroke="#0a1a10", sw=2), x, y, s, rot=lean)


def gold_flame(x, ybase, ytop, w=90, op=1.0):
    g = rglow(x, (ybase + ytop) / 2, w * 3, GOLDC, .35 * op)
    g += P(f"M {x - w / 2},{ybase} Q {x - w * .7},{(ybase + ytop) * .55} {x - w * .1},{ytop + 40} Q {x},{ytop - 30} {x + w * .15},{ytop + 30} Q {x + w * .7},{(ybase + ytop) * .55} {x + w / 2},{ybase} Z", "#ffcf4a", op=.85 * op, flt="glow")
    g += P(f"M {x - w * .22},{ybase} Q {x - w * .3},{(ybase + ytop) * .6} {x},{ytop + 80} Q {x + w * .3},{(ybase + ytop) * .6} {x + w * .22},{ybase} Z", "#fff4c8", op=.9 * op)
    return g


def hud(x, y, w, lines, col="#c9a5ff", size=24, title=None):
    n = len(lines)
    hh = 24 + n * (size + 4)
    g = R(0, 0, w, hh, "#0a0612", op=.85, stroke=col, sw=2.5, rx=5) + R(4, 4, w - 8, hh - 8, "none", stroke=col, sw=1, op=.4)
    for i, ln in enumerate(lines):
        g += T(14, 12 + size + i * (size + 4), ln, size, "#fff" if i == 0 else col, font="VT323")
    return rglow(x + w / 2, y + hh / 2, w * .7, col, .18) + G(g, x, y)


def trench(hy):
    g = R(0, hy, W, 26, "#0a0608") + R(0, hy - 4, W, 6, "#3a2a1e")
    for i in range(11):
        x = 800 * (i + .5) / 11
        g += P(f"M {x - 7:.0f},{hy:.0f} L {x:.0f},{hy - 70:.0f} L {x + 7:.0f},{hy:.0f} Z", "#2a1c14", stroke="#0a0604", sw=1.5)
    return g


def army(rows, x0, x1, y0, y1, s0, s1, seed=1, banners=True):
    """Ranks of Wracks receding: row 0 far (y0, s0) to the last row near (y1, s1)."""
    rnd = random.Random(seed)
    pl = []
    for r in range(rows):
        t = r / max(1, rows - 1)
        y = y0 + (y1 - y0) * t
        s = s0 + (s1 - s0) * t
        n = int(10 + 14 * (1 - t))
        for i in range(n):
            x = x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-6, 6)
            pl.append((x, y + rnd.uniform(-3, 3), s, rnd.random() < .5))
    g = murm(pl)
    if banners:
        for k in range(7):
            t = rnd.random()
            g += banner(rnd.uniform(x0, x1), y0 + (y1 - y0) * t, .5 + t * .6, lean=rnd.uniform(-6, 6))
    return g


def bellwether(x, ground, s=1.0, drum=True):
    body = G(human_silhouette(300, "#1c1620"), 0, 0, 1)
    robe = P("M -52,-250 L 52,-250 L 84,0 L -84,0 Z", "#1c1620", stroke="#0a0610", sw=2) + P("M -60,0 l 8,22 l 14,-20 l 10,26 l 16,-22 l 14,24 l 14,-26 l 12,22 l 14,-20 l 10,18", "#1c1620", stroke="#0a0610", sw=1.5)
    bell = P("M -46,-292 Q -46,-390 0,-400 Q 46,-390 46,-292 L 62,-276 L -62,-276 Z", "#a8723a", stroke="#3a2210", sw=3) + P("M -30,-370 Q -32,-320 -40,-292", stroke="#e8b878", sw=5, op=.7) + E(0, -270, 12, 12, "#2a1608") + R(-4, -410, 8, 14, "#6a4020")
    dr = (E(0, -150, 56, 56, "#3a2418", stroke="#0a0604", sw=3) + E(0, -150, 46, 46, "#8a6a4a", stroke="#2a1608", sw=2) + P("M -50,-168 L 50,-132 M 50,-168 L -50,-132", stroke="#2a1608", sw=3)) if drum else ""
    return G(robe + bell + dr + rglow(0, -300, 120, "#c9a5ff", .2), x, ground, s)


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = lake(h, 1, "dawn", hz=.5) + dim(h, .08, "#3a1a10")
    g += R(0, h * .72, W, h * .28, "#1a1214") + R(430, h * .22, 300, h * .56, "#2a1a14", stroke="#0a0604", sw=4) + R(450, h * .3, 260, h * .48, "#0a0604") + R(425, h * .2, 310, 14, "#4a3224")
    g += shadow(400, h * .93, 330)
    g += F("otto", "otto", 520, h * .92, .5, DA, dict(eyes="normal", mouth="open", brow="soft"))
    g += F("x_student_f", "x_student_f", 625, h * .92, .47, DA, None, True)
    g += F("mags", "mags", 330, h * .93, .5, DA, None)
    g += F("fennick", "fennick", 180, h * .95, .5, DA, None) + R(110, h * .82, 80, 50, "#d8c8a0", rx=3, stroke="#3a2a1a", sw=2, extra='transform="rotate(-8 150 520)"')
    g += F(JK, JF, 85, h * .98, .45, DA, BLANK)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 2, 36), (58, 3, 38)])


# ---------------------------------------------------------------- P2
def p2():
    h = 520
    g = loc_spill(W, h, seed=2) + dim(h, .2)
    for i in range(5):
        g += E(400, h * .66, 90 + i * 90, 14 + i * 7, "none", stroke="#c9a5ff", sw=3 - i * .4, op=.55 - i * .09)
    g += rglow(400, h * .66, 260, "#8a5cff", .4) + particles(0, 0, W, h, n=40, color="#c9a5ff", rmax=2.6, seed=2)
    g += mist(0, h * .55, W, h * .3, n=7, color="#5a4a8a", op=.3, seed=2) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 6, 40)])


# ---------------------------------------------------------------- P3
def p3():
    h = 480
    g = lake(h, 3, "night", hz=.45) + dim(h, .15)
    for i in range(6):
        g += E(220 + i * 70, h * .72 + (i % 3) * 20, 40 + i * 14, 8 + i * 2, "none", stroke="#a9b8ff", sw=2, op=.5 - i * .05)
    for x in (140, 330, 560):
        g += P(f"M {x},{h * .5} q 3,-6 6,0", stroke="#a9b8ff", sw=2, op=.5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(8, 10, 52)])


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = vgrad(W, h, [(0, "#0c0a16"), (.5, "#2a1c3a"), (1, "#7a4a5a")]) + rglow(400, h * .8, 500, "#c87a6a", .3)
    g += windmill(560, h * 1.3, 3.4, rot=18, col="#0e0818")
    g += R(470, h * .44, 190, 24, "#1a1220", stroke="#0a0610", sw=2)
    g += sil([(570, h * .44, .5)], "#0a0610", 300)
    g += P(f"M 556,{h * .44 - 150} l -10,-14 M 584,{h * .44 - 150} l 10,-14", stroke="#0a0610", sw=4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 8, 40)])


# ---------------------------------------------------------------- P5
def p5():
    h = 1200
    g = lake(h, 5, "dusk", hz=.34) + dim(h, .1)
    g += army(9, 20, 780, h * .42, h * .84, .3, .7, seed=5)
    g += tom(400, h * .97, .78)
    g += bellwether(640, h * .72, .55) + bellwether(150, h * .66, .42, False)
    g += mist(0, h * .45, W, h * .25, n=8, color="#5a4a8a", op=.25, seed=5)
    g += particles(0, 0, W, h, n=40, color="#c9a5ff", rmax=2.4, seed=5) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 2, 46), (4, 9, 52)])


# ---------------------------------------------------------------- P6
def p6():
    h = 700
    g = town(h, 6, .42) + dim(h, .3)
    for x, y, s in ((120, h * .78, .24), (190, h * .8, .22), (260, h * .79, .22)):
        g += F("x_child", "x_child", x, y, s, VI, None)
    g += F("mags", "mags", 330, h * .82, .4, VI, None) + F("fennick", "fennick", 80, h * .83, .38, VI, None, True)
    g += F("otto", "otto", 420, h * .98, .62, VI, dict(eyes="wide", mouth="open", brow="worried"))
    g += F("kit", "kit", 650, h * .98, .62, VI, dict(eyes="wide", mouth="open", brow="angry"), True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 2, 34), (62, 15, 30)])


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    g = lake(h, 7, "dusk", hz=.4) + dim(h, .15, "#2a0a04") + rglow(500, h * .5, 400, "#ff7a1a", .35)
    g += army(4, 20, 780, h * .5, h * .62, .3, .38, seed=7, banners=False)
    g += trench(h * .9)
    g += tom(540, h * .9, .62)
    g += R(0, h * .9, W, h * .1, "#0a0608") + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 6, 40)])


# ---------------------------------------------------------------- P8
def p8():
    h = 700
    g = lake(h, 8, "dusk", hz=.4) + dim(h, .2)
    g += army(4, 20, 780, h * .45, h * .55, .26, .32, seed=8, banners=False)
    g += trench(h * .72) + tom(560, h * .72, .56)
    g += R(0, h * .72, W, h * .28, "#120c10")
    s, z = shot_back(JK, h, DU["rim"] if DU else "#b48cff", x=230, s=1.6)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 62)])


# ---------------------------------------------------------------- P9
def p9():
    h = 560
    g = lake(h, 9, "dusk", hz=.4) + dim(h, .3)
    g += army(7, 10, 790, h * .45, h * .78, .22, .42, seed=9)
    s, z = shot_wide(JK, JF, h, BLANK, VI, x=400, s=.32, ground=h * .98)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P10
def p10():
    h = 620
    g = mood_bg("lake", h, seed=10) + dim(h, .2)
    g += rglow(400, 250, 300, "#8a4aff", .5) + G(_tbust(), 400, 270, 1.15) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P11
def p11():
    h = 560
    g = lake(h, 11, "dusk", hz=.4) + dim(h, .45)
    g += army(5, 10, 790, h * .45, h * .6, .2, .27, seed=11, banners=False) + dim(h, .3)
    s, z = shot_close(JK, h, dict(JH, eyes="normal", brow="flat", mouth="flat"), VI, side=-1)
    g += s + hud(430, 300, 340, ["ENEMY: ♪4,000.", "ALLIES: 213", "(combat-capable: 40)"], "#ff6a6a", 28) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 4, 44), (52, 20, 44)])


# ---------------------------------------------------------------- P12
def p12():
    h = 680
    g = loc_granary(W, h, seed=12, fires=2) + dim(h, .15)
    xs = [(110, "vesk", .5), (230, "kit", .46), (340, "brannoch", .54), (450, "otto", .46), (555, "fennick", .46), (655, "mags", .46), (740, "x_student_f", .44)]
    for x, k, s in xs:
        g += F(k, k, x, h * .84, s, GO, None, x > 400)
    g += R(40, h * .66, 720, 28, "#3a2418", stroke="#0a0604", sw=3) + R(60, h * .69, 680, h * .31, "#241410") + R(40, h * .66, 720, 4, "#8a6038", op=.7)
    g += rglow(400, h * .62, 220, "#ffb060", .3) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 42), (54, 2, 40)])


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = loc_granary(W, h, seed=13, fires=1) + dim(h, .35)
    s, z = shot_close("otto", h, dict(eyes="pin", mouth="open", brow="worried", sweat=True), DU, side=1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 6, 40), (4, 45, 40)])


# ---------------------------------------------------------------- P14
def p14():
    h = 560
    g = loc_granary(W, h, seed=14, fires=2) + dim(h, .3)
    s, z = shot_two("fennick", "vesk", h, dict(eyes="half", mouth="flat", brow="worried"), dict(eyes="half", mouth="flat", brow="flat"), GO)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 520
    g = loc_granary(W, h, seed=15, fires=1) + dim(h, .5)
    s, z = shot_hand(h, "fist", x=400, y=h * .12, s=3.4, ang=0, lit=GO)
    g += R(0, h * .72, W, h * .28, "#3a2418") + s + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P16
def p16():
    h = 640
    g = mood_bg("sepia", h, seed=16)
    s, z = shot_close(JK, h, dict(JH, eyes="normal", brow="sharp", mouth="grit"), GO, side=-1)
    pg = R(0, 0, 250, 300, "#d8cfae", rx=6, stroke="#3a2c20", sw=6) + "".join(R(22, 70 + i * 24, 206, 2, "#8a7a5a", op=.6) for i in range(8))
    pg += T(125, 48, "ARTICLE ZERO", 34, "#2a1c10", anchor="middle") + rglow(125, 150, 120, GOLDC, .35)
    g += s + G(pg, 500, 270, 1, rot=5) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 2, 40)])


# ---------------------------------------------------------------- P17
def p17():
    h = 720
    g = lake(h, 17, "dusk", hz=.4) + dim(h, .25)
    g += army(6, 10, 790, h * .42, h * .62, .2, .3, seed=17)
    g += trench(h * .74) + R(250, h * .7, 300, 20, "#4a3020", stroke="#0a0604", sw=3)
    g += tom(560, h * .7, .52) + R(0, h * .78, W, h * .22, "#100a10")
    g += G(back_head(JK, VIOL["rim"]), 330, h - 250 * .7, .7) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P18
def p18():
    h = 560
    g = mood_bg("dusk", h, seed=18) + dim(h, .2)
    s, z = shot_hand(h, "open", x=330, y=h * .35, s=3.0, ang=10, lit=DU)
    g += s + rglow(330, h * .62, 160, GOLDC, .8) + E(330, h * .62, 14, 14, "#fff4c8", flt="glow") + particles(220, h * .45, 220, 200, n=14, color=GOLDC, rmax=3, seed=18)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(56, 6, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 700
    g = lake(h, 19, "dusk", hz=.4) + dim(h, .2)
    g += army(5, 10, 790, h * .45, h * .62, .22, .3, seed=19, banners=False)
    g += trench(h * .78) + tom(630, h * .78, .55)
    g += R(0, h * .8, W, h * .2, "#100a10") + gold_flame(400, h * .8, h * .18, 110)
    g += G(back_head(JK, GOLDC), 140, h - 250 * .75, .75) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P20
def p20():
    h = 700
    g = mood_bg("fire", h, seed=20) + rglow(400, 300, 300, "#ff7a1a", .35)
    g += G(_tbust(), 400, 300, 1.1) + rglow(400, 260, 160, "#ff9a4a", .35) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P21
def p21():
    h = 720
    g = lake(h, 21, "dusk", hz=.4) + dim(h, .35) + R(0, h * .85, W, h * .15, "#0a0608")
    g += rglow(520, h * .5, 420, GOLDC, .5) + tom(520, h * .88, .68)
    g += R(0, 0, W, h, GOLDC, op=.14) + gold_flame(520, h * .88, h * .1, 120, .55)
    g += G(back_head(JK, GOLDC), 150, h - 250 * .7, .7) + vignette(W, h, .45)
    return panel(h, g, zone="left", at=[(4, 4, 36)])


# ---------------------------------------------------------------- P22
def p22():
    h = 520
    g = mood_bg("gold", h, seed=22) + rglow(400, h * .5, 360, GOLDC, .35)
    g += E(400, h * .5, 200, 200, "none", stroke=GOLDC, sw=3, op=.5) + E(400, h * .5, 170, 170, "none", stroke=GOLDC, sw=1.5, op=.4)
    g += T(400, h * .55, "0", 260, GOLDC, anchor="middle", font="Caveat", op=.18) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P23
def p23():
    h = 700
    g = lake(h, 23, "dusk", hz=.4) + dim(h, .3) + R(0, h * .86, W, h * .14, "#0a0608")
    g += rglow(400, h * .5, 300, GOLDC, .25) + tom(250, h * .9, .74, rot=-5)
    g += F(JK, JF, 640, h * .94, .55, GL, BLANK, True) + gold_flame(430, h * .9, h * .5, 60, .7) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 14, 40), (56, 3, 40)])


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = lake(h, 24, "dusk", hz=.4) + dim(h, .25)
    g += R(0, h * .78, W, h * .22, "#1a1214") + trench(h * .78)
    g += F("otto", "otto", 430, h * .98, .75, DU, dict(eyes="wide", mouth="open", brow="worried"))
    g += R(300, h * .6, 110, 80, "#d8cfae", rx=4, stroke="#3a2c20", sw=3, extra='transform="rotate(-14 350 640)"')
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(2, 4, 36)])


# ---------------------------------------------------------------- P25
def p25():
    h = 560
    g = lake(h, 25, "dusk", hz=.4) + dim(h, .3)
    g += army(6, 10, 790, h * .4, h * .8, .25, .55, seed=25) + R(0, 0, W, h, GOLDC, op=.1)
    g += gold_flame(400, h * .6, h * .1, 70, .6) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P26
def p26():
    h = 760
    g = lake(h, 26, "dusk", hz=.3) + dim(h, .35) + R(0, h * .9, W, h * .1, "#0a0608")
    g += rglow(500, h * .5, 400, GOLDC, .25) + tom(540, h * 1.08, .95)
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 4, 42), (3, 18, 42)])


# ---------------------------------------------------------------- P27
def p27():
    h = 460
    g = mood_bg("dusk", h, seed=27) + dim(h, .2)
    s, z = shot_eyes(JK, h, dict(JH, eyes="half", brow="soft"), GL)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P28
def p28():
    h = 760
    g = lake(h, 28, "dusk", hz=.4) + dim(h, .3) + R(0, h * .88, W, h * .12, "#0a0608")
    g += tom(250, h * .9, .75)
    for i in range(6):
        g += P(f"M {430 + i * 6},{h * (.3 + i * .05)} L {770 - i * 20},{h * (.3 + i * .05)}", stroke=GOLDC, sw=4, op=.55, flt="glow")
    g += rglow(600, h * .45, 300, GOLDC, .3) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(40, 4, 56), (4, 4, 30)])


def roster(x, y, w, lines, col=GOLDC, size=26):
    return hud(x, y, w, lines, col, size)


# ---------------------------------------------------------------- P29
def p29():
    h = 700
    g = mood_bg("dusk", h, seed=29) + rglow(600, 350, 300, GOLDC, .25)
    s, z = shot_close(JK, h, dict(JH, eyes="half", brow="sharp", mouth="flat"), GL, side=1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 40), (3, 24, 40), (3, 52, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 600
    g = lake(h, 30, "dusk", hz=.4) + dim(h, .3)
    g += army(5, 10, 790, h * .42, h * .58, .2, .28, seed=30, banners=False)
    g += trench(h * .72) + R(250, h * .68, 300, 20, "#4a3020", stroke="#0a0604", sw=3) + R(0, h * .76, W, h * .24, "#100a10")
    g += G(back_head(JK, VIOL["rim"]), 520, h - 250 * .6, .6) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = loc_granary(W, h, seed=31, fires=2) + dim(h, .3)
    s, z = shot_two("otto", JK, h, dict(eyes="wide", mouth="open", brow="worried"), BLANK, GO, swap=True)
    g += s + roster(420, 20, 360, ["LAKEGUARD   — 40", "VOLUNTEERS  — 55", "ORDER OF THE HUSH — 4", "UNIT 47: OTTO"], GOLDC, 24)
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 66, 36), (60, 66, 36), (4, 84, 36)])


# ---------------------------------------------------------------- P32
def p32():
    h = 620
    g = town(h, 32, .45) + dim(h, .3)
    s, z = shot_two("vesk", "moth", h, dict(eyes="half", mouth="flat", brow="flat"), dict(eyes="normal", mouth="flat", brow="worried"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 68, 40), (56, 80, 38)])


# ---------------------------------------------------------------- P33
def p33():
    h = 640
    g = mood_bg("violet", h, seed=33) + rglow(400, 300, 300, GOLDC, .15)
    g += roster(120, 24, 560, ["UNIT 100: CRUMB (Wrackling)"], GOLDC, 40)
    g += shadow(400, h * .78, 160) + G(crumb(1, False, "happy"), 400, h * .78, 3.2)
    g += F("kit", "kit", 120, h * .98, .42, VI, None) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(40, 56, 34), (4, 76, 36), (62, 56, 26)])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = lake(h, 34, "dusk", hz=.4) + dim(h, .35)
    g += army(5, 10, 790, h * .45, h * .8, .3, .6, seed=34)
    g += roster(150, 30, 500, ["TOMORROW — 100:", "chosen soldiers."], "#c9a5ff", 34) + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(10, 74, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 1150
    g = loc_cinders(W, h, seed=35, horizon=.42) + dim(h, .1)
    g += army(4, 400, 790, h * .5, h * .6, .2, .26, seed=35, banners=False)
    g += sil([(60 + i * 26 + (i % 3) * 10, h * (.66 + (i % 3) * .02), .35) for i in range(10)], "#1a1220", 300)
    g += gold_flame(400, h * .68, h * .06, 150) + mist(0, h * .55, W, h * .2, n=6, color="#8a7a8a", op=.2, seed=35)
    g += tom(600, h * .74, .5) + F(JK, JF, 200, h * .76, .26, GL, BLANK)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 44)])


# ---------------------------------------------------------------- P36
def p36():
    h = 600
    g = loc_cinders(W, h, seed=36, horizon=.4) + dim(h, .25)
    blk = [(430 + c * 52, h * (.55 + r * .06), .3 + r * .03) for r in range(3) for c in range(7)]
    g += murm(blk)
    rnd = random.Random(36)
    g += sil([(60 + rnd.uniform(0, 260), h * rnd.uniform(.62, .78), rnd.uniform(.3, .4)) for _ in range(14)], "#1a1220", 300)
    g += F("otto", "otto", 150, h * .98, .5, DU, dict(eyes="wide", mouth="open", brow="worried"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P37
def p37():
    h = 800
    g = loc_cinders(W, h, seed=37, horizon=.45) + dim(h, .45) + rglow(400, h * .4, 400, "#8a5cff", .25)
    g += bellwether(400, h * .96, 1.45) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P38
def p38():
    h = 720
    g = loc_cinders(W, h, seed=38, horizon=.4) + dim(h, .25)
    g += gold_flame(400, h * .7, h * .05, 120, .8) + tom(600, h * .92, .62)
    g += F(JK, JF, 200, h * .96, .62, GL, BLANK) + G(crumb(1), 232, h * .96 - 965 * .62 * .74 + 20, .34)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 2, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 700
    g = loc_cinders(W, h, seed=39, horizon=.4) + dim(h, .3)
    g += gold_flame(400, h * .6, h * .05, 90, .6) + tom(520, h * .92, .66, rot=-9)
    g += F(JK, JF, 260, h * .96, .62, GL, BLANK) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(2, 3, 30)])


# ---------------------------------------------------------------- P40
def p40():
    h = 440
    g = mood_bg("dusk", h, seed=40) + rglow(560, 200, 300, "#8a4aff", .4)
    g += G(_tbust(), 560, 200, .75)
    g += hd(JK, 50, 420, 1.1, BLANK, GL)
    g += E(214, 330, 3.5, 5, "#fff") + E(228, 330, 3.5, 5, "#fff") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P41
def p41():
    h = 640
    g = loc_cinders(W, h, seed=41, horizon=.4) + dim(h, .3)
    g += gold_flame(400, h * .62, h * .08, 80, .7)
    g += tom(660, h * .84, .4, flip=True)
    g += G(back_head(JK, GOLDC), 160, h - 250 * .65, .65) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P42
def p42():
    h = 760
    g = loc_cinders(W, h, seed=42, horizon=.4) + dim(h, .35)
    g += army(5, 10, 790, h * .45, h * .6, .25, .32, seed=42)
    g += bellwether(200, h * .98, 1.0) + P(f"M 330,{h * .6} l 40,40", stroke="#a8723a", sw=0)
    g += E(200, h * .8, 120, 120, "none", stroke="#c9a5ff", sw=3, op=.3) + tom(620, h * .86, .55)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 40), (52, 12, 40), (60, 40, 30)])


def shielded(places):
    sh = R(-26, -190, 52, 90, "#3a3a4a", rx=8, stroke="#0a0a14", sw=3) + R(-3, -190, 6, 90, "#2f5a40")
    return repeat(murmur(1.0) + sh, places)


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = loc_cinders(W, h, seed=43, horizon=.35) + dim(h, .3)
    pl = []
    for r in range(4):
        for c in range(9):
            t = r / 3
            pl.append((90 + c * (80 + t * 8) - t * 20, h * (.52 + t * .3), .3 + t * .25))
    g += shielded(pl) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 2, 30)])


# ---------------------------------------------------------------- P44
def p44():
    h = 620
    g = loc_cinders(W, h, seed=44, horizon=.4) + dim(h, .3)
    rnd = random.Random(44)
    g += sil([(60 + (i % 7) * 70 + rnd.uniform(-10, 10), h * (.7 + (i // 7) * .1), .5) for i in range(14)], "#1a1220", 300)
    for i in range(6):
        g += P(f"M {120 + i * 80},{h * .62} Q {300 + i * 60},{h * .3} {460 + i * 50},{h * .5}", stroke="#c9a5ff", sw=3, op=.5, flt="glow") + E(460 + i * 50, h * .5, 7, 7, "#f0e4ff", flt="glow")
    g += murm([(560 + (i % 4) * 60, h * .5, .3) for i in range(4)]) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P45
def p45():
    h = 680
    g = loc_cinders(W, h, seed=45, horizon=.4) + dim(h, .25)
    g += shielded([(160, h * .86, .62), (300, h * .88, .62), (600, h * .86, .62), (720, h * .86, .62)])
    g += gold_flame(450, h * .88, h * .12, 110) + G(murmur(1.0), 450, h * .48, .45, rot=15)
    g += P(f"M 120,{h * .45} L 330,{h * .6}", stroke="#c9a5ff", sw=5, op=.7, flt="glow") + E(330, h * .6, 22, 22, "#f0e4ff", op=.8, flt="glow")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(8, 4, 40), (60, 4, 34)])


# ---------------------------------------------------------------- P46
def p46():
    h = 560
    g = loc_cinders(W, h, seed=46, horizon=.45) + dim(h, .25)
    g += rglow(400, h * .8, 220, "#8a5cff", .25)
    s, z = shot_wide(JK, JF, h, CALM, VI, x=400, s=.4, ground=h * .96)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 720
    g = loc_cinders(W, h, seed=47, horizon=.3) + dim(h, .25)
    g += sil([(380 + i % 4 * 20, h * (.78 + (i // 4) * .03), .28) for i in range(10)], "#1a1220", 300)
    pl = []
    for i in range(9):
        a = i / 8
        pl.append((120 - 40 * a + 200 * a, h * (.38 + .24 * a), .2 + .13 * a))
        pl.append((680 + 40 * a - 200 * a, h * (.38 + .24 * a), .2 + .13 * a))
    g += shielded(pl) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P48
def p48():
    h = 560
    g = loc_cinders(W, h, seed=48, horizon=.35) + dim(h, .3)
    s, z = shot_two("kit", "brannoch", h, dict(eyes="wide", mouth="grit", brow="worried"), dict(eyes="wide", mouth="flat", brow="angry"), VI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P49
def p49():
    h = 760
    g = loc_cinders(W, h, seed=49, horizon=.35) + dim(h, .3)
    rnd = random.Random(49)
    g += shielded([(60 + i * 110, h * .55 + (i % 2) * 20, .32) for i in range(7)])
    g += sil([(100 + rnd.uniform(0, 600), h * rnd.uniform(.66, .9), .4) for _ in range(16)], "#1a1220", 300)
    for x, yb, yt, w in ((150, .85, .35, 60), (300, .7, .3, 70), (450, .9, .4, 60), (580, .75, .25, 80), (700, .86, .45, 55), (230, .6, .3, 40)):
        g += gold_flame(x, h * yb, h * yt, w)
    g += R(0, 0, W, h, GOLDC, op=.06) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(8, 3, 40)])


# ---------------------------------------------------------------- P50
def p50():
    h = 800
    g = loc_cinders(W, h, seed=50, horizon=.35) + dim(h, .25)
    g += gold_flame(420, h * .95, h * .3, 120) + rglow(420, h * .4, 300, GOLDC, .3)
    g += G(F("otto", "otto", 0, 0, .5, FI, dict(eyes="wide", mouth="open", brow="worried")), 440, h * .72, 1, rot=-14)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 40)])


# ---------------------------------------------------------------- P51
def p51():
    h = 600
    g = loc_cinders(W, h, seed=51, horizon=.4) + dim(h, .3)
    s, z = shot_two("vesk", "otto", h, dict(eyes="half", mouth="flat", brow="flat"), dict(eyes="normal", mouth="frown", brow="worried"), DU, swap=True)
    g += s + R(0, h * .88, W, 24, "#3a2418") + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 76, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 820
    cells = []
    c1 = loc_cinders(W, h, seed=52, horizon=.35) + F("brannoch", "brannoch", 430, h * .5, .5, VI, dict(eyes="wide", mouth="grit", brow="angry"))
    c1 += R(120, h * .34, 200, 80, "#3a281c", stroke="#0a0604", sw=3) + shielded([(620, h * .5, .35)])
    c2 = loc_cinders(W, h, seed=53, horizon=.35) + F("kit", "kit", 300, h * .98, .6, VI, dict(eyes="normal", mouth="grit", brow="angry")) + P(f"M 400,{h * .65} L 700,{h * .8}", stroke="#c9a5ff", sw=4, flt="glow")
    c3 = loc_cinders(W, h, seed=54, horizon=.3) + shielded([(130 + i * 90, h * (.62 + (i % 2) * .08), .5) for i in range(8)])
    def clip(content, pts):
        cid = uid("cp")
        return f'<defs><clipPath id="{cid}"><polygon points="{pts}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'
    g = R(0, 0, W, h, "#000")
    g += clip(c1, f"0,0 800,0 800,{h * .3} 0,{h * .38}") + clip(c2, f"0,{h * .39} 800,{h * .31} 800,{h * .66} 0,{h * .7}") + clip(c3, f"0,{h * .71} 800,{h * .67} 800,{h} 0,{h}")
    for a, b in ((.34, .3), (.7, .66)):
        g += P(f"M 0,{h * a} L 800,{h * b}", stroke=GOLDC, sw=3, op=.6)
    return panel(h, g + vignette(W, h, .4), zone="split", at=[(20, 91, 60)])


# ---------------------------------------------------------------- P53
def p53():
    h = 640
    g = loc_cinders(W, h, seed=55, horizon=.3) + dim(h, .3)
    rnd = random.Random(53)
    g += sil([(40 + i * 40 + rnd.uniform(-6, 6), h * (.55 + (i % 3) * .05), .5) for i in range(19)], "#1a1220", 300)
    g += R(0, h * .72, W, h * .28, "#16101a") + R(0, h * .72, W, 6, "#3a2a2a")
    g += F("mags", "mags", 220, h * .98, .52, DU, None) + F("fennick", "fennick", 600, h * .98, .52, DU, None, True)
    g += R(290, h * .84, 60, 30, "#c89a58", rx=14, stroke="#5a3a1a", sw=2) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 2, 34), (4, 14, 30)])


# ---------------------------------------------------------------- P54
def p54():
    h = 640
    g = loc_cinders(W, h, seed=56, horizon=.4) + dim(h, .25)
    g += shielded([(90 + i * 100, h * .5, .3) for i in range(7)])
    s, z = shot_bust(JK, h, dict(JH, eyes="half", brow="soft", mouth="flat"), VI, side=1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[])


# ---------------------------------------------------------------- P55
def p55():
    h = 660
    g = mood_bg("screen", h, seed=57) + dim(h, .1, "#02040a")
    g += hd(JK, 640, 120, .8, CALM, MON)
    rnd = random.Random(55)
    cells = ""
    for r in range(8):
        for c in range(14):
            v = rnd.random()
            cells += R(40 + c * 50, 220 + r * 40, 46, 36, "#ff3a3a" if (r == 3 and 3 < c < 12) else ("#3a5a9a" if v < .6 else "#9a7a3a"), op=.9 if (r == 3 and 3 < c < 12) else v * .6)
    g += R(26, 206, 748, 340, "#06101c", op=.8, stroke="#6ab8ff", sw=2) + cells
    g += T(400, 590, "PATTERN: flank threat = reinforcement within 1 beat", 28, "#ff6a6a", anchor="middle") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P56
def p56():
    h = 520
    g = loc_cinders(W, h, seed=58, horizon=.5) + dim(h, .55)
    s, z = shot_eyes(JK, h, dict(JH, eyes="half", brow="soft", mouth="flat"), VI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z)
