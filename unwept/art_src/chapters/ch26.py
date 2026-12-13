"""Chapter 26: Checkmate In The Dark. One function per script panel."""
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
    g = G(reuse("tom26", (), lambda: _tomorrow(1)), x, ground, s, op=op, rot=rot)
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



def plain(h, seed, hz=.45, d=.15, col="#0a0614"):
    return loc_cinders(W, h, seed=seed, horizon=hz) + dim(h, d, col)


def wails(places):
    return repeat(wail(1.0), places)


def wrow(n, x0, x1, y, s, seed=1, flip=False):
    rnd = random.Random(seed)
    return wails([(x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-3, 3), y + rnd.uniform(-2, 2), s, flip) for i in range(n)])


def units(n, x0, x1, y, hh=.5, seed=1, col="#1a1220", rows=1):
    rnd = random.Random(seed)
    pl = []
    for i in range(n):
        r = i % rows
        pl.append((x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-4, 4), y + r * 14 + rnd.uniform(-3, 3), hh))
    return sil(pl, col, 300)


def trail(x0, y0, x1, y1, bend=40, col="#c9a5ff", op=.6, sw=3):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - bend
    return P(f"M {x0},{y0} Q {mx},{my} {x1},{y1}", stroke=col, sw=sw, op=op, flt="glow")


def gflame(h, x=400, base=.62, top=.12, w=80, op=.8):
    return gold_flame(x, h * base, h * top, w, op) + R(0, 0, W, h, GOLDC, op=.07)


def helm_bell(h, x, ground, s):
    return bellwether(x, ground, s, True)


# ---------------------------------------------------------------- P1
def p1():
    h = 560
    g = plain(h, 1, .5, .1, "#3a1a08") + R(0, 0, W, h, GOLDC, op=.06)
    g += units(41, 40, 360, h * .8, .42, 1, "#150e1c", 2)
    g += wrow(12, 430, 780, h * .62, .2, 2) + wrow(10, 440, 770, h * .7, .26, 3)
    g += tom(620, h * .6, .2) + gold_flame(400, h * .62, h * .22, 60, .8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 38)])


# ---------------------------------------------------------------- P2
def p2():
    h = 580
    g = mood_bg("dusk", h, seed=2) + rglow(560, 250, 300, "#8a5cff", .25)
    s, z = shot_close(JK, h, dict(JH, eyes="half", brow="flat", mouth="flat"), DU, side=1)
    g += s
    g += hud(24, 330, 400, ["RULE 2: One beat, one order.", "NOT IN THE RULES: when an order ends."], "#c9a5ff", 22)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 3, 42), (4, 18, 42)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = plain(h, 3, .46, .2)
    g += wrow(9, 30, 370, h * .6, .22, 4) + wrow(9, 430, 780, h * .6, .22, 5)
    g += tom(400, h * .8, .34) + bellwether(640, h * .72, .4)
    g += gold_flame(400, h * .86, h * .5, 50, .5)
    g += T(400, h * .9, "Left wing, hold.  Right wing, advance.", 30, "#ffd56b", anchor="middle", font="VT323", op=.9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, (4, 3, 46), (4, 26, 46)], drop=())


# ---------------------------------------------------------------- P4
def p4():
    h = 520
    g = plain(h, 4, .42, .25)
    g += units(14, 40, 420, h * .72, .55, 6, "#150e1c", 2)
    for i in range(6):
        g += trail(90 + i * 60, h * .66, 150 + i * 70, h * .5, 30, "#c9a5ff", .5, 2.5)
    g += wrow(12, 450, 780, h * .5, .22, 7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P5
def p5():
    h = 460
    g = mood_bg("dusk", h, seed=5) + dim(h, .1)
    g += R(40, 120, 720, 260, "#2a2018", stroke="#0a0604", sw=4, rx=6) + R(60, 140, 680, 220, "#4a3a28", rx=4, op=.7)
    s, z = shot_hand(h, "fist", x=420, y=h * .22, s=3.0, ang=-8, lit=DU)
    g += s + rglow(520, 300, 120, "#c9a5ff", .4) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P6
def p6():
    h = 760
    g = plain(h, 6, .3, .3)
    g += R(0, h * .3, W, h * .7, "#16101a", op=.5)
    # Tomorrow's drilled block: a rigid grid
    pl = [(450 + c * 52, h * .46 + r * 52, .2) for r in range(4) for c in range(6)]
    g += wails(pl)
    # Jonah's army: a flowing swarm with trails
    rnd = random.Random(6)
    for i in range(12):
        y = h * .62 + rnd.uniform(-60, 90)
        g += trail(30, y, 330 + rnd.uniform(0, 140), y - 90 - rnd.uniform(0, 140), 60, "#c9a5ff", .35, 2)
    g += units(30, 30, 380, h * .84, .5, 8, "#150e1c", 4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 12, 50)])


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = mood_bg("fire", h, seed=7) + rglow(520, 280, 300, "#ff7a1a", .35)
    g += G(_tbust(), 540, 290, 1.15) + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 8, 36)])


# ---------------------------------------------------------------- P8
def p8():
    h = 440
    g = plain(h, 8, .3, .45)
    s, z = shot_eyes(JK, h, dict(JH, eyes="half", brow="sharp", mouth="smirk"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P9
def p9():
    h = 560
    g = plain(h, 9, .42, .1)
    g += wrow(11, 380, 790, h * .52, .22, 9, True) + wrow(11, 360, 790, h * .62, .26, 10)
    g += tom(620, h * .5, .26)
    pole = P(f"M 210,{h * .64} L 262,{h * .38}", stroke="#4a3a2a", sw=6)
    g += F("x_student_m", "x_student_m", 220, h * .96, .5, DU, dict(eyes="wide", mouth="open", brow="angry"), False)
    g += pole + speed_lines(120, h * .7, 360, h * .5, n=24, r0=60, color="#fff", op=.2, seed=9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P10
def p10():
    h = 640
    g = plain(h, 10, .4, .25)
    g += bellwether(120, h * .78, .55) + tom(570, h * .9, .44)
    g += wrow(6, 20, 340, h * .6, .24, 11)
    g += gold_flame(400, h * .9, h * .55, 40, .4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(64, 18, 28), (4, 3, 46)])


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = plain(h, 11, .42, .2) + gflame(h, 400, .8, .3, 60, .5)
    g += wrow(12, 300, 600, h * .62, .26, 12) + units(1, 90, 91, h * .72, .45, 1)
    g += repeat(wail(1.0), [(250 - i * 40, h * .7 + i * 3, .28, True) for i in range(6)])
    g += F("x_student_m", "x_student_m", 130, h * .86, .4, DU, dict(eyes="wide", mouth="open", brow="angry")) + gold_flame(135, h * .86, h * .4, 40, .7)
    g += R(620, h * .86, 170, 20, "#2a2030", op=.8) + units(5, 640, 780, h * .9, .38, 3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P12
def p12():
    h = 520
    g = mood_bg("dusk", h, seed=12) + dim(h, .1)
    s, z = shot_bust(JK, h, dict(JH, eyes="half", brow="soft", mouth="flat"), DU, side=-1, s=1.3)
    g += s + hud(330, 280, 440, ["Cost: 1 unit.", "Enemy displaced: 12 units."], "#ff9a6a", 26)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(40, 3, 54), (40, 17, 54)])


# ---------------------------------------------------------------- P13
def p13():
    h = 480
    g = plain(h, 13, .36, .25)
    g += wrow(5, 20, 230, h * .55, .2, 13) + wrow(5, 570, 780, h * .55, .2, 14) + wrow(4, 280, 520, h * .45, .16, 15)
    g += gflame(h, 400, .85, .5, 40, .4)
    g += units(1, 130, 131, h * .8, .35, 1) + units(1, 690, 691, h * .8, .35, 2) + units(1, 350, 351, h * .86, .38, 2)
    g += T(130, h * .7, "Reinforce!", 26, "#ffd56b", anchor="middle", font="VT323") + T(670, h * .7, "Reinforce!", 26, "#ffd56b", anchor="middle", font="VT323")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 44)])


# ---------------------------------------------------------------- P14
def p14():
    h = 560
    g = plain(h, 14, .34, .25, "#3a2a08")
    g += R(0, h * .72, W, h * .28, "#241c28", op=.8)
    xs = [(120, "kit", .45), (240, "brannoch", .47), (350, "x_student_f", .42), (470, "mags", .42), (580, "fennick", .43), (700, "x_student_m", .42)]
    for x, k, s in xs:
        g += F(k, k, x, h * .97, s, GO, dict(eyes="normal", mouth="open", brow="soft"), x > 400)
    g += particles(0, 0, W, h, n=16, color=GOLDC, rmax=2.5, seed=14) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 42)])


# ---------------------------------------------------------------- P15
def p15():
    h = 620
    g = plain(h, 15, .42, .2)
    g += wrow(6, 20, 220, h * .55, .22, 16) + wrow(6, 580, 780, h * .55, .22, 17)
    g += tom(400, h * .9, .42) + bellwether(520, h * .82, .4)
    g += R(0, h * .9, W, h * .1, "#0e0a12", op=.8) + gold_flame(250, h * .9, h * .5, 50, .5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 14, 40)])


# ---------------------------------------------------------------- P16
def p16():
    h = 480
    g = plain(h, 16, .35, .3)
    s, z = shot_hand(h, "open", x=250, y=h * .2, s=2.8, ang=10, lit=DU)
    g += s + F("kit", "kit", 600, h * .98, .42, VI, dict(eyes="normal", mouth="grit", brow="angry"), True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P17
def p17():
    h = 600
    g = plain(h, 17, .3, .3)
    s, z = shot_two("kit", JK, h, dict(eyes="normal", mouth="smile", brow="sharp"), dict(JH, eyes="half", brow="soft", mouth="smirk"), DU, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (60, 3, 36)])


# ---------------------------------------------------------------- P18
def p18():
    h = 680
    g = plain(h, 18, .4, .15, "#3a1a08") + R(0, 0, W, h, GOLDC, op=.08)
    pl = [(80 + i * 110, h * (.62 + (i % 3) * .06), .5) for i in range(7)]
    g += units(10, 20, 780, h * .8, .5, 18)
    g += wrow(7, 40, 760, h * .56, .24, 18)
    for x in (110, 260, 420, 580, 700, 190, 640):
        g += gold_flame(x, h * (.55 + (x % 3) * .05), h * .15, 40, .8)
    g += particles(0, 0, W, h, n=40, color=GOLDC, rmax=3, seed=18) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, (4, 3, 42)])


# ---------------------------------------------------------------- P19
def p19():
    h = 720
    g = plain(h, 19, .4, .2)
    g += wrow(10, 20, 780, h * .6, .26, 19) + wrow(8, 40, 760, h * .7, .32, 20)
    g += F("brannoch", "brannoch", 400, h * .72, .55, DU, dict(eyes="half", mouth="smile", brow="soft"))
    g += R(250, h * .68, 300, 40, "#2a1c16", stroke="#0a0604", sw=3) + E(300, h * .76, 28, 28, "#1a100c", stroke="#5a3a28", sw=4) + E(500, h * .76, 28, 28, "#1a100c", stroke="#5a3a28", sw=4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = plain(h, 20, .4, .2, "#3a1a08") + R(0, 0, W, h, GOLDC, op=.1)
    g += R(250, h * .6, 300, 40, "#2a1c16", stroke="#0a0604", sw=3) + E(300, h * .68, 28, 28, "#1a100c", stroke="#5a3a28", sw=4) + E(500, h * .68, 28, 28, "#1a100c", stroke="#5a3a28", sw=4)
    g += gold_flame(400, h * .62, h * .12, 90, .9) + particles(300, 0, 200, h * .7, n=24, color=GOLDC, rmax=3, seed=20)
    g += wrow(6, 60, 740, h * .52, .2, 21) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, (4, 3, 36)])


# ---------------------------------------------------------------- P21
def p21():
    h = 640
    g = plain(h, 21, .4, .2, "#3a1a08")
    g += repeat(dirge(1.0), [(560, h * .66, .42)]) + wrow(5, 60, 340, h * .58, .22, 22)
    g += F("kit", "kit", 220, h * .98, .55, FI, dict(eyes="normal", mouth="open", brow="angry"))
    g += P(f"M 290,{h * .62} L 520,{h * .5}", stroke="#c9a5ff", sw=4, flt="glow") + E(520, h * .5, 10, 10, "#c9a5ff", flt="glow")
    g += gold_flame(220, h * .98, h * .3, 70, .5) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 42), (60, 8, 30), None])


# ---------------------------------------------------------------- P22
def p22():
    h = 620
    g = mood_bg("fire", h, seed=22) + rglow(520, 280, 300, "#ff7a1a", .35)
    g += G(_tbust(), 520, 290, 1.1) + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 6, 38), (3, 30, 38)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = plain(h, 23, .38, .3)
    g += wrow(8, 40, 760, h * .45, .2, 23)
    g += R(0, h * .84, W, 16, "#3a2a1e")
    g += F(JK, JF, 560, h * .96, .55, DU, BLANK, True) + F("fennick", "fennick", 250, h * .96, .55, DU, dict(eyes="pin", mouth="frown", brow="worried"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 34), (60, 3, 34), (4, 20, 34)])


# ---------------------------------------------------------------- P24
def p24():
    h = 440
    g = plain(h, 24, .3, .4)
    s, z = shot_eyes("fennick", h, dict(eyes="pin", mouth="frown", brow="worried", sweat=True), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = plain(h, 25, .42, .2, "#3a1a08") + R(0, 0, W, h, GOLDC, op=.07)
    g += repeat(wail(1.0), [(560, h * .74, .5)])
    g += F("fennick", "fennick", 240, h * .98, .5, FI, dict(eyes="closed", mouth="open", brow="worried"))
    g += gold_flame(250, h * .9, h * .25, 70, .5) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40), None])


# ---------------------------------------------------------------- P26
def p26():
    h = 520
    g = plain(h, 26, .5, .3)
    g += units(40, 20, 780, h * .9, .22, 26, "#150e1c", 2)
    g += wrow(10, 30, 330, h * .5, .18, 27) + wrow(10, 480, 780, h * .5, .18, 28) + tom(400, h * .5, .16)
    g += F(JK, JF, 400, h * .98, .4, DU, BLANK) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 700
    g = plain(h, 27, .35, .3) + R(0, 0, W, h, GOLDC, op=.08)
    g += tom(480, h * 1.04, .64) + gold_flame(180, h * .9, h * .2, 90, .9)
    g += P(f"M 330,{h * .45} L 330,{h * .85}", stroke="#8a8a9a", sw=5, op=.9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 36), (3, 22, 36)])


# ---------------------------------------------------------------- P28
def p28():
    h = 560
    g = mood_bg("fire", h, seed=28) + gold_flame(400, h * .9, h * .1, 160, 1.0)
    g += particles(0, 0, W, h, n=40, color=GOLDC, rmax=3, seed=28) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(14, 4, 72)])


# ---------------------------------------------------------------- P29
def p29():
    h = 560
    g = mood_bg("dusk", h, seed=29) + rglow(400, 260, 280, "#8a4aff", .5)
    g += G(_tbust(), 400, 260, 1.0) + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(10, 72, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 560
    g = mood_bg("sepia", h, seed=30)
    g += R(0, h * .75, W, h * .25, "#2a2016")
    g += F(JK, JF, 230, h * .86, .5, GO, BLANK) + G(crumb(1), 262, h * .86 - 965 * .5 * .74, .3)
    g += G(_tbust(), 560, 190, .55)
    g += P(f"M 270,{h * .3} Q 380,{h * .1} 500,{h * .26}", stroke="#d8b878", sw=3, op=.7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30)])


# ---------------------------------------------------------------- P31
def p31():
    h = 440
    g = mood_bg("violet", h, seed=31) + rglow(400, 230, 260, "#8a4aff", .5)
    g += R(150, 40, 500, 400, "#14101c", stroke="#3a3048", sw=6, rx=40) + R(190, 90, 420, 330, "#06030c")
    g += rglow(400, 250, 160, "#8a4aff", .6) + E(350, 230, 8, 14, "#fff", flt="glow") + E(450, 230, 8, 14, "#fff", flt="glow")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 6, 24)])


# ---------------------------------------------------------------- P32
def p32():
    h = 620
    g = plain(h, 32, .35, .25)
    g += R(0, h * .8, W, h * .2, "#1a1218")
    g += units(8, 40, 340, h * .8, .4, 32) + F("otto", "otto", 480, h * .97, .6, DU, dict(eyes="wide", mouth="open", brow="worried"))
    g += R(380, h * .3, 70, 52, "#d8cfae", rx=4, stroke="#3a2c20", sw=3, extra='transform="rotate(-12 415 360)"')
    g += F("mags", "mags", 680, h * .97, .5, DU, None, True) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 52)])


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = plain(h, 33, .3, .4)
    s, z = shot_close(JK, h, dict(JH, eyes="half", brow="flat", mouth="flat"), DU, side=-1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 6, 42), (54, 24, 42)])


# ---------------------------------------------------------------- P34
def p34():
    h = 700
    g = plain(h, 34, .35, .3)
    g += tom(400, h * 1.06, .66) + gold_flame(660, h * .9, h * .3, 70, .8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(10, 3, 54)])


# ---------------------------------------------------------------- P35
def p35():
    h = 520
    g = plain(h, 35, .3, .3)
    s, z = shot_hand(h, "fist", x=400, y=h * .08, s=3.4, ang=0, lit=FI)
    g += s + mist(0, h * .5, W, h * .4, n=6, color="#5a4a8a", op=.3, seed=35) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P36
def p36():
    h = 460
    g = mood_bg("dusk", h, seed=36)
    g += repeat(wail(1.0), [(250, h * .98, .6)]) + bellwether(580, h * .98, .55)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = plain(h, 37, .35, .3)
    g += bellwether(560, h * .94, .8) + wrow(7, 20, 330, h * .5, .2, 37)
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[None, (4, 3, 36), (4, 30, 36)])


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = mood_bg("dusk", h, seed=38) + rglow(400, 250, 260, "#8a4aff", .4)
    g += G(_tbust(), 400, 250, 1.0) + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(8, 74, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 900
    g = plain(h, 39, .3, .25, "#1a0a30") + rglow(400, h * .6, 400, "#8a5cff", .25)
    g += wrow(8, 30, 770, h * .36, .16, 39)
    g += trail(120, h * .36, 340, h * .72, 20, "#c9a5ff", .3, 2)
    g += tom(540, h * .92, .55) + repeat(wail(1.0), [(250, h * .92, .55)])
    g += P(f"M 300,{h * .5} L 330,{h * .25}", stroke="#cfd6e8", sw=6, flt="glow")
    g += mist(0, h * .6, W, h * .3, n=6, color="#5a4a8a", op=.3, seed=39) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P40
def p40():
    h = 560
    g = mood_bg("dusk", h, seed=40) + rglow(300, 280, 260, "#8a4aff", .3)
    g += repeat(wail(1.0), [(300, h * 1.0, .95)]) + P(f"M 440,{h * .8} L 520,{h * .1}", stroke="#cfd6e8", sw=7, flt="glow", op=.9)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 6, 40)])


# ---------------------------------------------------------------- P41
def p41():
    h = 680
    g = plain(h, 41, .3, .3)
    g += tom(400, h * .96, .46)
    g += repeat(wail(1.0), [(180, h * .9, .36), (260, h * .95, .4), (560, h * .95, .4, True), (650, h * .9, .36, True), (110, h * .96, .42)])
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (58, 3, 38)])


# ---------------------------------------------------------------- P42
def p42():
    h = 600
    g = mood_bg("fire", h, seed=42) + rglow(520, 260, 360, "#8a4aff", .45)
    g += G(_tbust(), 520, 280, 1.2) + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 6, 38), (3, 28, 38)])


# ---------------------------------------------------------------- P43
def p43():
    h = 720
    g = plain(h, 43, .38, .15, "#3a1a08") + R(0, 0, W, h, GOLDC, op=.08)
    g += tom(560, h * .66, .34) + gold_flame(400, h * .7, h * .3, 60, .6)
    g += R(0, h * .8, W, h * .2, "#120c10", op=.5)
    s, z = shot_back(JK, h, GOLDC, x=230, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 3, 48), (48, 16, 48)])


# ---------------------------------------------------------------- P44
def p44():
    h = 520
    g = plain(h, 44, .45, .25)
    g += wrow(10, 20, 780, h * .55, .18, 44) + tom(400, h * .55, .2)
    g += F(JK, JF, 400, h * .98, .32, DU, BLANK)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P45
def p45():
    h = 600
    g = plain(h, 45, .3, .3)
    g += tom(400, h * 1.0, .42) + repeat(wail(1.0), [(150, h * .94, .38), (240, h * .98, .4), (580, h * .98, .4, True), (670, h * .94, .38, True)])
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = mood_bg("dusk", h, seed=46) + rglow(560, 120, 200, "#8a4aff", .35)
    s, z = shot_close(JK, h, dict(JH, eyes="half", brow="worried", mouth="flat"), VI, side=-1, tilt=-6)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 8, 40)])


# ---------------------------------------------------------------- P47
def p47():
    h = 480
    g = plain(h, 47, .35, .35)
    g += G(_tbust(), 400, 210, .8) + R(0, 0, W, h, "#0a0614", op=.3)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[])


# ---------------------------------------------------------------- P48
def p48():
    h = 440
    g = mood_bg("screen", h, seed=48)
    s, z = shot_hand(h, "open", x=400, y=h * .22, s=2.4, ang=0, lit=MON)
    g += s + rglow(400, 240, 180, "#6ab8ff", .3) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = mood_bg("violet", h, seed=49) + rglow(400, 300, 340, "#8a4aff", .5)
    g += G(_tbust(), 400, 300, 1.2) + R(0, 0, W, h, "#0a0614", op=.25)
    g += hd("x_vigil", 400, 270, .34, dict(eyes="normal", mouth="frown", brow="worried"), VI) + R(150, 200, 500, 140, "#6a3aff", op=.12)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P50
def p50():
    h = 580
    g = mood_bg("dusk", h, seed=50) + rglow(560, 200, 260, "#8a4aff", .35)
    s, z = shot_bust(JK, h, dict(JH, eyes="half", brow="soft", mouth="flat"), VI, side=-1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 5, 44), (52, 26, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 560
    g = plain(h, 51, .38, .3)
    g += tom(560, h * 1.0, .4) + R(0, h * .86, W, h * .14, "#120c10", op=.5)
    g += F(JK, JF, 230, h * .98, .5, DU, dict(JH, eyes="half", brow="soft", mouth="flat")) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P52
def p52():
    h = 600
    g = mood_bg("violet", h, seed=52)
    s, z = shot_close(JK, h, dict(JH, eyes="half", brow="soft", mouth="smile"), VI, side=0)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 620
    g = mood_bg("fire", h, seed=53) + rglow(400, 430, 300, "#8a4aff", .25)
    g += G(_tbust(), 400, 250, 1.0) + R(0, 0, W, h, "#0a0614", op=.35) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[None, (8, 62, 40), (8, 78, 40)])


# ---------------------------------------------------------------- P54
def p54():
    h = 520
    g = plain(h, 54, .3, .4)
    g += repeat(wail(1.0), [(100 + i * 100, h * .5, .2) for i in range(7)])
    s, z = shot_eyes(JK, h, dict(JH, eyes="closed", brow="soft", mouth="flat"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P55
def p55():
    h = 720
    g = plain(h, 55, .38, .2, "#1a0a30") + rglow(400, h * .6, 400, "#8a5cff", .25)
    g += wrow(9, 20, 780, h * .5, .18, 55) + wrow(8, 40, 760, h * .6, .24, 56)
    g += tom(400, h * 1.0, .5) + R(0, h * .86, W, h * .14, "#120c10", op=.6)
    g += mist(0, h * .7, W, h * .3, n=6, color="#5a4a8a", op=.3, seed=55) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P56
def p56():
    h = 700
    g = plain(h, 56, .4, .1, "#3a1a08") + R(0, 0, W, h, GOLDC, op=.12)
    g += gold_flame(400, h * .75, h * .05, 220, 1.0) + particles(0, 0, W, h, n=50, color=GOLDC, rmax=3.4, seed=56)
    g += units(1, 120, 121, h * .92, .35) + tom(640, h * .85, .3, op=.9)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(14, 3, 72), None])


# ---------------------------------------------------------------- P57
def p57():
    h = 700
    g = plain(h, 57, .4, .1, "#3a1a08") + R(0, 0, W, h, GOLDC, op=.1)
    g += tom(420, h * .9, .3) + F(JK, JF, 520, h * .98, .5, GL, BLANK) + G(crumb(1, False, "happy"), 552, h * .98 - 965 * .5 * .74 + 20, .3)
    xs = [(90, "otto", .5), (200, "kit", .48), (300, "brannoch", .5), (690, "vesk", .5)]
    for x, k, s in xs:
        g += F(k, k, x, h * .98, s, GL, dict(eyes="normal", mouth="smile", brow="soft") if k != "vesk" else None, x > 400)
    g += particles(0, 0, W, h, n=40, color=GOLDC, rmax=3, seed=57) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P58
def p58():
    h = 1000
    g = plain(h, 58, .4, .05, "#3a2a10") + R(0, 0, W, h, GOLDC, op=.1)
    g += tom(250, h * .96, .6, rot=0) + F(JK, JF, 620, h * .98, .55, GL, BLANK, True)
    g += mist(0, h * .8, W, h * .2, n=5, color="#b89a68", op=.2, seed=58) + vignette(W, h, .5)
    return panel(h, g, zone="split", at=None)
