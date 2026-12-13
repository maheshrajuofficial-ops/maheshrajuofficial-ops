"""Chapter 29: The Pyre Legion. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast.tomorrow import tomorrow as _tomorrow
import random

VI = VIOL
JK, JF = "wren_tunic", "wren_exile"
JH = dict(hl=False, mouth="flat")
CALM = dict(JH, eyes="half", brow="soft")
BLANK = dict(JH, eyes="normal", brow="flat")
FLAT = dict(eyes="normal", mouth="flat", brow="flat")
SOFT = dict(eyes="normal", mouth="frown", brow="soft")
WORRY = dict(eyes="normal", mouth="frown", brow="worried")
WIDE = dict(eyes="wide", mouth="open", brow="worried")
HARD = dict(eyes="normal", mouth="grit", brow="angry")
SMIRK = dict(eyes="normal", mouth="smirk", brow="soft")
GOLDC = "#ffd56b"
VIO = "#9a7bff"
WHITE = "#ece6d6"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def _canon(key, expr):
    e = expr or {}
    if key in (JK, "jonah"):
        return dict(JH, **{k: v for k, v in e.items() if k in ("eyes", "brow", "look", "welling", "tears")}) if e else BLANK
    return expr


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, _canon(key, expr), rim=_rim(lit), lit=lit)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .12, "#000", op=op, flt="blur6")


def sil(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def crowd(n, x0, x1, y, hh=.5, seed=1, col="#150e1c", rows=1):
    rnd = random.Random(seed)
    pl = [(x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-4, 4), y + (i % rows) * 14 + rnd.uniform(-3, 3), hh) for i in range(n)]
    return sil(pl, col, 300)


def lake(h, seed, time="dusk", hz=.52):
    return loc_stillwater(W, h, seed=seed, horizon=hz, time=time)


def plain(h, seed, hz=.5, sky="#2a1f2e"):
    return loc_cinders(W, h, seed=seed, horizon=hz, sky=sky)


def tom(x, ground, s, flip=False, op=None):
    g = G(reuse("tom29", (), lambda: _tomorrow(1)), x, ground, s, op=op)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def MK(s, x, feet, op=None):
    from cast.hush_forms import maelstrom_knight
    return G(reuse("mk29", (), lambda: maelstrom_knight(1)), x, feet - 965 * s, s, op=op)


def unwept(places):
    """places: (x, ground, s). Hush figures, one stored drawing."""
    return repeat(G(reuse("hu29", (), lambda: hush()), 0, -965, 1), places)


def ribbon(x, y, ln=120, ang=-90, col="#b48cff", sw=5, op=.9):
    r = math.radians(ang)
    ex, ey = x + ln * math.cos(r), y + ln * math.sin(r)
    mx, my = (x + ex) / 2 + ln * .25 * math.sin(r), (y + ey) / 2 - ln * .25 * math.cos(r)
    return P(f"M {x:.0f},{y:.0f} Q {mx:.0f},{my:.0f} {ex:.0f},{ey:.0f}", stroke=col, sw=sw, op=op, flt="glow")


def legion_unit(lance=True):
    """One Pyre Legion soldier: white plate, blank visor, violet tank on the back, siphon-lance. Feet at 0, 300 tall."""
    g = E(-26, -190, 15, 36, "#7a4aff", op=.9, flt="glow", stroke="#2a1a5a", sw=2)
    g += human_silhouette(300, WHITE)
    g += R(-20, -296, 40, 30, "#fbf8ee", rx=10, stroke="#b8a060", sw=2)
    g += R(-24, -218, 48, 8, "#d8b858", op=.9) + P("M -4,-250 l 4,-22 l 4,22 z", "#d8b858")
    if lance:
        g += P("M 36,-6 L 44,-345", stroke="#c8b070", sw=4)
        g += P("M 44,-345 l -8,-30 l 18,0 z", "#8fd0ff", stroke="#e8f8ff", sw=1.5, flt="glow")
        g += P("M 42,-320 Q 60,-250 -22,-200", stroke="#9a7bff", sw=2.5, op=.9)
    return g


def legion(places, lance=True):
    return repeat(G(reuse("lg29", (lance,), lambda: legion_unit(lance)), 0, 0, 1), places)


def trebuchet(x, gy, s=1.0, cock=0.0, col="#4a3020"):
    """Wooden trebuchet with counterweight and gear wheels; cock rotates the arm (deg)."""
    g = P("M -90,0 L -10,-220 M 90,0 L 10,-220 M -70,0 L 70,0", stroke=col, sw=14)
    g += P("M -40,-110 L 40,-110", stroke=col, sw=8)
    arm = P("M -120,-30 L 150,-30", stroke="#5a3e28", sw=12) + R(-150, -30, 50, 60, "#2a2630", stroke="#0a0810", sw=3) + P("M 150,-30 q 20,40 4,70", stroke="#2a1a10", sw=3)
    g += G(arm, 0, -220, 1, rot=cock)
    for gx in (-60, 60):
        g += E(gx, -26, 26, 26, "#3a2a22", stroke="#8a6a3a", sw=4) + P(f"M {gx - 26},-26 L {gx + 26},-26 M {gx},-52 L {gx},0", stroke="#8a6a3a", sw=3)
    return G(g, x, gy, s)


def mirror_tower(x, gy, s=1.0, flash=True):
    g = P("M -26,0 L -8,-330 M 26,0 L 8,-330 M -20,-90 L 20,-90 M -15,-190 L 15,-190 M -10,-270 L 10,-270", stroke="#3a3038", sw=7)
    g += E(0, -345, 40, 46, "#d8a850", stroke="#6a4a18", sw=4) + E(-8, -355, 22, 28, "#fff0b8", op=.8)
    if flash:
        g += rglow(0, -345, 120, "#fff0c0", .8) + P("M 0,-345 L 330,-420 M 0,-345 L 300,-300", stroke="#fff0c0", sw=3, op=.6, flt="glow")
    return G(g, x, gy, s)


def paper(x, y, w, h, rot=0, col="#e8dcc0"):
    g = R(-w / 2, -h / 2, w, h, col, stroke="#8a7a58", sw=2)
    g += P(f"M {-w / 2},{-h * .1} L {w / 2},{-h * .1} M 0,{-h / 2} L 0,{h / 2}", stroke="#b8a880", sw=1.5, op=.7)
    return G(g, x, y, 1, rot=rot)


def standard(x, gy, s=1.0):
    pole = P("M 0,0 L 0,-520", stroke="#c8a850", sw=8)
    rel = P("M -34,-520 L 34,-520 L 44,-600 L 0,-660 L -44,-600 Z", "#d8b858", stroke="#7a5a18", sw=3, op=.95)
    rel += P("M -26,-526 L 26,-526 L 34,-600 L 0,-646 L -34,-600 Z", "#fff6d8", op=.35)
    knot = rglow(0, -590, 110, "#fff0b0", .95) + E(0, -588, 24, 24, "#fffbe8", flt="glow")
    return G(pole + rel + knot, x, gy, s)


def sparks(x0, y0, w, h, n=30, col="#ffd890", seed=3):
    return particles(x0, y0, w, h, n=n, color=col, rmax=2.2, seed=seed)


# ---------------------------------------------------------------- P1
def p1():
    h = 600
    g = lake(h, 1, "night", .5) + dim(h, .3, "#050812")
    g += P(f"M 0,{h * .55} Q 140,{h * .5} 290,{h * .58} L 300,{h} L 0,{h} Z", "#17101a")
    g += P(f"M 20,{h} L 40,{h * .62} Q 130,{h * .5} 240,{h * .64} L 270,{h} Z", "#030206", stroke="#2a1c26", sw=5)
    g += P(f"M 5,{h * .9} q 30,-40 70,-20 q 40,-30 90,-10 q 50,-20 90,20 L 270,{h} L 0,{h} Z", "#241a1c")
    g += shadow(520, h * .98, 150) + hd("fennick", 540, h * .56, 1.5, dict(eyes="wide", mouth="open", brow="worried"), VI)
    g += P(f"M 330,{h * .96} q 80,-60 200,-40 q 90,-10 140,40 L 700,{h} L 330,{h} Z", "#2a2022")
    g += E(470, h * .91, 70, 16, "#3a2c2a") + E(640, h * .93, 60, 14, "#3a2c2a")
    g += paper(640, h * .84, 70, 54, 12) + particles(300, h * .5, 500, h * .45, n=14, color="#8a7ab8", rmax=1.5, seed=4)
    g += vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(3, 3, 42), (3, 24, 42)])


# ---------------------------------------------------------------- P2
def p2():
    h = 640
    g = mood_bg("dusk", h, seed=2) + dim(h, .45, "#0c0814")
    g += rglow(560, h * .6, 330, "#ffb060", .5)
    g += hd(JK, 250, h * .62, 1.7, CALM, VI)
    g += paper(560, h * .6, 250, 330, 6) + R(446, h * .47, 220, 4, "#2a1a10", op=.7) + R(446, h * .56, 190, 4, "#2a1a10", op=.6)
    g += R(446, h * .65, 200, 4, "#2a1a10", op=.6) + P(f"M 450,{h * .74} q 40,-14 80,0 t 90,-6", stroke="#161012", sw=4)
    g += E(560, h * .98, 120, 30, "#000", op=.4, flt="blur14") + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 3, 66)])


# ---------------------------------------------------------------- P3
def p3():
    h = 560
    g = mood_bg("dusk", h, seed=3) + dim(h, .5, "#0c0814") + rglow(400, h * .4, 380, "#ffb060", .45)
    g += paper(400, h * .4, 640, 360, -3)
    g += P(f"M 480,{h * .22} C 380,{h * .2} 380,{h * .38} 440,{h * .4} C 500,{h * .43} 480,{h * .58} 350,{h * .56}", stroke="#14100c", sw=22)
    g += P(f"M 570,{h * .55} q 14,6 24,0", stroke="#14100c", sw=10)
    g += vignette(W, h, .65)
    return panel(h, g, zone="bottom", at=[(8, 74, 50), (8, 86, 80)])


# ---------------------------------------------------------------- P4
def p4():
    h = 760
    g = mood_bg("dusk", h, seed=4) + dim(h, .4, "#0c0814") + rglow(300, h * .7, 360, "#ffb060", .3)
    s, z = shot_two(JK, "dorian", h, CALM, dict(eyes="normal", mouth="grit", brow="worried"), VI, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 48), (3, 14, 48)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = loc_wickworks(W, h, seed=5)
    g += trebuchet(560, h * .8, .9, -22) + trebuchet(150, h * .66, .55, 8)
    g += crowd(5, 330, 760, h * .94, .5, 5, "#1a1018", 1)
    g += shadow(250, h * .96, 80) + F("june", "june", 250, h * .97, .62, VI, dict(eyes="normal", mouth="open", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 44), (3, 14, 46)])


# ---------------------------------------------------------------- P6
def p6():
    h = 700
    g = lake(h, 6, "dusk", .5) + dim(h, .15)
    g += mirror_tower(150, h * .62, .8) + mirror_tower(660, h * .6, .6, True) + mirror_tower(430, h * .56, .42, False)
    g += shadow(220, h * .97, 70) + F("june", "june", 220, h * .98, .48, VI, SMIRK)
    g += shadow(560, h * .97, 60) + F("kit", "kit", 560, h * .98, .46, VI, dict(eyes="normal", mouth="open", brow="worried"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 38), (58, 2, 38), (3, 15, 38)])


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    g = loc_war_room(W, h, seed=7) + dim(h, .3, "#0c0814")
    g += P(f"M 60,{h * .74} L 740,{h * .74} L 800,{h} L 0,{h} Z", "#2a2a30", stroke="#12121a", sw=4)
    for i in range(7):
        g += P(f"M {120 + i * 90},{h * .78} q 30,{20 + i * 5} {-30 + i * 14},{50 + i * 6}", stroke="#8a8a98", sw=2.5, op=.7)
    g += P(f"M 200,{h * .8} L 600,{h * .86}", stroke="#c8b070", sw=3, op=.8) + P(f"M 300,{h * .84} l 30,-18 l 30,18", stroke="#d8d0b0", sw=3)
    s, z = shot_bust("dorian", h, dict(eyes="normal", mouth="flat", brow="soft"), VI, side=1, s=1.55)
    g += s.replace("", "") + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 44), (3, 24, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 620
    g = loc_training_yard(W, h, seed=8) + dim(h, .15)
    for r in range(2):
        for i in range(7):
            x = 330 + i * 62 + r * 28
            y = h * (.76 + r * .12)
            g += sil([(x, y, .5 + r * .08)], "#1a1424", 300) + E(x + 20, y - 90 - r * 10, 26, 26, "#6a7a8a", stroke="#2a3040", sw=3)
    g += shadow(190, h * .97, 80) + F("iona", "iona", 190, h * .98, .66, VI, HARD)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(50, 3, 46)])


# ---------------------------------------------------------------- P9
def p9():
    h = 700
    g = lake(h, 9, "dusk", .46) + dim(h, .3, "#1a0a3a") + mist(0, h * .5, W, 200, n=7, color="#8a6ab0", op=.25, seed=9)
    rows = [(80 + i * 105 + (r % 2) * 50, h * (.74 + r * .06), .24 + r * .05) for r in range(3) for i in range(7)]
    g += unwept(rows)
    g += shadow(400, h * .98, 130) + tom(400, h * 1.12, .62)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 44), (3, 14, 46)])


# ---------------------------------------------------------------- P10
def p10():
    h = 780
    g = loc_granary(W, h, seed=10, fires=1) + dim(h, .35)
    s, z = shot_two("vesk", "moth", h, dict(eyes="normal", mouth="grit", brow="angry"), dict(eyes="normal", mouth="grit", brow="angry"), VI, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 38), (58, 2, 38), (3, 12, 38), (58, 12, 38)])


def wall(h, y0, col="#2a2430"):
    g = P(f"M -10,{y0} L {W + 10},{y0} L {W + 10},{h} L -10,{h} Z", col, stroke="#0a0810", sw=4)
    for i in range(9):
        g += R(i * 100 - 20, y0 - 26, 60, 28, col, stroke="#0a0810", sw=3)
    for j in range(3):
        g += P(f"M 0,{y0 + 40 + j * 50} L {W},{y0 + 40 + j * 50}", stroke="#14101a", sw=3, op=.7)
    return g


# ---------------------------------------------------------------- P11
def p11():
    h = 700
    g = lake(h, 11, "night", .46) + mist(0, h * .45, W, 160, n=6, color="#6a6ab0", op=.2, seed=11)
    g += crowd(14, 40, 760, h * .8, .5, 11, "#0c0814", 2)
    g += crowd(9, 100, 700, h * .9, .75, 12, "#0a0610", 1)
    g += unwept([(120, h * .76, .25), (680, h * .76, .27)])
    s, z = shot_back(JK, h, rim="#9a7bff", x=400, s=1.3)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 620
    g = lake(h, 12, "night", .5) + dim(h, .35)
    s, z = shot_close(JK, h, dict(eyes="normal", brow="soft"), VI, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P13
def p13():
    h = 480
    g = lake(h, 13, "night", .4) + dim(h, .5, "#0a0614")
    for x, k, e in ((150, "x_elder", WORRY), (400, "iona", HARD), (650, "x_citizen_f", SOFT)):
        g += hd(k, x, h * .62, 1.05, e, VI)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = lake(h, 14, "night", .48) + mist(0, h * .5, W, 220, n=9, color="#9a9ad0", op=.3, seed=14)
    g += sil([(560 + i * 50, h * (.66 + i * .01), .3 - i * .02) for i in range(4)], "#1a1424", 300)
    g += crowd(10, 40, 520, h * .93, .8, 15, "#0a0610", 1)
    g += shadow(640, h * .98, 70) + F(JK, JF, 660, h * .99, .52, VI, CALM, flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 60)])


# ---------------------------------------------------------------- P15
def p15():
    h = 520
    g = plain(h, 15, .5, "#8a5a62") + dim(h, .1, "#3a2030")
    g += R(0, h * .46, W, 8, "#fff0c8", op=.8, flt="blur4")
    g += repeat(legion_unit(False), [(40 + i * 14, h * .5 + (i % 2), .07) for i in range(52)])
    g += rglow(400, h * .48, 400, "#ffe0a0", .3) + vignette(W, h, .45)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P16
def p16():
    h = 1200
    g = plain(h, 16, .36, "#5a3a52") + mood_bg("violet", h, seed=16).replace("", "") if False else plain(h, 16, .36, "#5a3a52")
    g += rglow(400, h * .4, 500, "#c0a0ff", .25)
    pl = []
    rows = 9
    for r in range(rows):
        t = r / (rows - 1)
        y = h * (.46 + .5 * t ** 1.4)
        sc = .16 + 1.0 * t ** 1.4
        n = 1 + r
        gap = 62 * sc * 1.2
        for i in range(n):
            pl.append((400 + (i - (n - 1) / 2) * gap, y, sc))
    pl.sort(key=lambda p: p[1])
    g += legion(pl)
    g += standard(400, h * .66, .75)
    g += mist(0, h * .5, W, 200, n=6, color="#a88ad8", op=.18, seed=16) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P17
def p17():
    h = 700
    g = plain(h, 17, .6, "#6a5a42") + dim(h, .15, "#2a1a08") + rglow(400, h * .4, 420, "#ffe8a0", .45)
    g += legion([(160, h * .86, 1.0, True), (640, h * .9, 1.1)])
    g += standard(400, h * 1.0, .95)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P18
def p18():
    h = 780
    g = plain(h, 18, .5, "#4a3a4a") + dim(h, .25, "#10081a")
    g += legion([(560, h * .72, .45), (680, h * .74, .45), (470, h * .7, .4)])
    s, z = shot_hero("halloran", "halloran", h, dict(eyes="normal", mouth="flat", brow="flat"), VI, x=250)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(48, 4, 46)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = plain(h, 19, .46, "#4a3a4a")
    g += P(f"M 0,{h * .7} L {W},{h * .66} L {W},{h * .74} L 0,{h * .78} Z", "#0c0810", stroke="#3a2a20", sw=3)
    pl = [(60 + i * 36, h * .62 + (i % 3) * 5, .24) for i in range(20)]
    g += legion(pl)
    g += shadow(400, h * .66, 40) + F("halloran", "halloran", 400, h * .68, .34, VI, FLAT)
    g += standard(600, h * .64, .3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 58), (4, 18, 58)])


# ---------------------------------------------------------------- P20
def p20():
    h = 700
    g = lake(h, 20, "night", .44) + dim(h, .2, "#0a0614")
    g += wall(h, h * .8)
    g += legion([(40 + i * 28, h * .5, .16) for i in range(28)])
    g += rglow(400, h * .5, 360, "#7a5aff", .3) + MK(.4, 300, h * .84)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(56, 6, 40)])


def lance_h(x0, y0, x1, y1, w=6):
    """A siphon-lance drawn as a straight shaft with a blue glass head at (x1, y1)."""
    a = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 + 40 * math.cos(a), y1 + 40 * math.sin(a)
    g = P(f"M {x0:.0f},{y0:.0f} L {x1:.0f},{y1:.0f}", stroke="#c8b070", sw=w)
    g += P(f"M {x1:.0f},{y1:.0f} L {hx:.0f},{hy:.0f}", stroke="#cfeaff", sw=w * 1.6, flt="glow")
    g += P(f"M {x0 + (x1 - x0) * .3:.0f},{y0 + (y1 - y0) * .3:.0f} q 20,60 -60,90", stroke="#9a7bff", sw=3)
    return g


# ---------------------------------------------------------------- P21
def p21():
    h = 640
    g = plain(h, 21, .45, "#4a3a4a") + dim(h, .25, "#10081a")
    g += legion([(120 + i * 70, h * .6 + (i % 2) * 8, .3) for i in range(9)])
    s, z = shot_bust("halloran", h, dict(eyes="half", mouth="flat", brow="flat"), VI, side=-1, s=1.45)
    g += s + lance_h(80, h * .95, 420, h * .62, 7) + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 6, 40), (54, 40, 40)])


# ---------------------------------------------------------------- P22
def p22():
    h = 680
    g = lake(h, 22, "dusk", .5) + dim(h, .15)
    g += mirror_tower(560, h * .84, 1.0) + rglow(560, h * .3, 300, "#fff0c0", .6)
    g += shadow(260, h * .98, 90) + F("june", "june", 260, h * .99, .7, VI, dict(eyes="normal", mouth="open", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 40), (3, 16, 50)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = mood_bg("violet", h, seed=23) + plain(h, 23, .62, "#3a1a5a").replace("", "") if False else plain(h, 23, .62, "#3a1a6a")
    g += rglow(400, h * .3, 500, "#9a6aff", .3)
    for x, y, s, c in ((150, h * .86, .8, -30), (400, h * .8, .6, -30), (650, h * .86, .8, -30)):
        g += trebuchet(x, y, s, c)
    for i, (x, y) in enumerate(((250, .3), (420, .2), (600, .28), (330, .4), (520, .38))):
        g += E(x, h * y, 20, 20, "#4a3a44", stroke="#14101a", sw=3) + P(f"M {x - 120},{h * (y + .25)} Q {x - 60},{h * (y - .02)} {x},{h * y}", stroke="#c8b0ff", sw=3, op=.4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P24
def p24():
    h = 660
    g = plain(h, 24, .46, "#4a3a4a") + dim(h, .2, "#10081a")
    g += legion([(70 + i * 62, h * .74 + (i % 3) * 14, .42) for i in range(12)])
    g += G(legion_unit(False), 300, h * .72, .42, rot=70) + G(legion_unit(False), 430, h * .7, .42, rot=-80) + G(legion_unit(False), 520, h * .66, .4, rot=110)
    g += E(400, h * .66, 60, 60, "#5a4a50", stroke="#14101a", sw=4) + rglow(400, h * .66, 220, "#ffe0a0", .6)
    g += particles(200, h * .4, 400, h * .4, n=40, color="#e8d8c0", rmax=3, seed=24)
    g += shot_impact(h, 400, h * .66)[0]
    g += shadow(110, h * .27, 50) + F("dorian", "dorian", 110, h * .3, .24, VI, HARD)
    g += R(0, h * .28, 220, h * .1, "#2a2430", stroke="#0a0810", sw=3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 52)])


# ---------------------------------------------------------------- P25
def p25():
    h = 640
    g = lake(h, 25, "dusk", .45) + dim(h, .2)
    g += P(f"M 0,{h * .72} L {W},{h * .7} L {W},{h * .78} L 0,{h * .8} Z", "#0c0810", stroke="#3a2a20", sw=3)
    g += legion([(40 + i * 56, h * .56, .3) for i in range(14)])
    g += sil([(100 + i * 90, h * .94, .55) for i in range(8)], "#14101c", 300)
    g += shadow(520, h * .97, 80) + F("iona", "iona", 520, h * .98, .62, VI, dict(eyes="normal", mouth="open", brow="angry"))
    for i in range(7):
        g += E(180 + i * 70, h * (.6 + (i % 3) * .05), 6, 6, "#ffe8a0", flt="glow") + P(f"M {120 + i * 70},{h * .85} Q {150 + i * 70},{h * .5} {180 + i * 70},{h * .6}", stroke="#ffe8a0", sw=2, op=.4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 36), (62, 2, 34)])


# ---------------------------------------------------------------- P26
def p26():
    h = 680
    g = plain(h, 26, .46, "#3a2a5a") + mood_bg("violet", h, seed=26).replace("", "") if False else plain(h, 26, .46, "#3a2a5a")
    g += legion([(420 + i * 60, h * .66 + (i % 2) * 16, .38) for i in range(6)])
    g += unwept([(120 + i * 70, h * (.82 + (i % 2) * .05), .3) for i in range(5)])
    g += tom(210, h * 1.15, .6)
    g += mist(0, h * .6, W, 160, n=6, color="#9a7ad8", op=.25, seed=26) + shot_impact(h, 470, h * .6)[0].replace("", "")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 2, 44)])


# ---------------------------------------------------------------- P27
def p27():
    h = 700
    g = lake(h, 27, "dusk", .46) + dim(h, .3, "#10081a")
    g += shadow(520, h * .95, 90) + F("x_vigil", "x_vigil", 520, h * .96, .62, VI, dict(eyes="wide", mouth="open", brow="worried"))
    g += legion([(170, h * 1.02, 1.5)], lance=False)
    g += lance_h(230, h * .62, 500, h * .56, 8)
    g += ribbon(500, h * .56, 200, -150, "#d0a8ff", 7) + ribbon(500, h * .56, 150, -120, "#b48cff", 4)
    g += rglow(500, h * .56, 90, "#c8a0ff", .8) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 60)])


# ---------------------------------------------------------------- P28
def p28():
    h = 520
    g = lake(h, 28, "dusk", .5) + dim(h, .45, "#10081a")
    s, z = shot_eyes("x_vigil", h, dict(eyes="normal", mouth="flat", brow="flat"), VI)
    g += s + particles(0, 0, W, h, n=12, color="#b48cff", rmax=1.6, seed=28) + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P29
def p29():
    h = 660
    g = plain(h, 29, .45, "#3a2a4a") + dim(h, .25, "#10081a")
    g += unwept([(300, h * .96, .62)])
    for i in range(9):
        g += ribbon(300 + (i - 4) * 18, h * (.7 - (i % 3) * .06), 220, -70 - i * 6 + (30 if i > 4 else 0), "#c8a0ff", 5)
    g += ribbon(300, h * .6, 420, -10, "#d8b8ff", 6)
    g += standard(660, h * .72, .55) + rglow(660, h * .3, 240, "#fff0b0", .6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P30
def p30():
    h = 700
    g = loc_granary(W, h, seed=30, fires=3) + dim(h, .2, "#200808")
    s, z = shot_bust("kit", h, dict(eyes="wide", mouth="open", brow="worried"), FIRE, side=-1, s=1.6)
    g += s + lance_h(790, h * .5, 400, h * .68, 8) + ribbon(380, h * .68, 260, -60, "#d8a8ff", 9)
    g += rglow(380, h * .68, 100, "#d0a8ff", .8) + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(56, 6, 40)])


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = loc_granary(W, h, seed=31, fires=2) + dim(h, .45, "#10081a")
    s, z = shot_close("kit", h, dict(eyes="normal", mouth="open", brow="flat"), VI, side=0)
    g += s + particles(0, 0, W, h, n=12, color="#b48cff", rmax=1.6, seed=31) + vignette(W, h, .65)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P32
def p32():
    h = 560
    g = plain(h, 32, .45, "#3a2a4a") + dim(h, .4, "#10081a")
    s, z = shot_eyes("dorian", h, dict(eyes="normal", mouth="flat", brow="flat"), VI)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P33
def p33():
    h = 640
    g = plain(h, 33, .5, "#3a2a4a") + dim(h, .3, "#10081a")
    g += legion([(120, h * 1.0, 1.4)])
    s, z = shot_bust("dorian", h, dict(eyes="normal", mouth="flat", brow="soft"), VI, side=1, s=1.5)
    g += s + P(f"M 330,{h * .6} L 470,{h * .62}", stroke="#cfeaff", sw=10, flt="glow") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 30)])


# ---------------------------------------------------------------- P34
def p34():
    h = 680
    g = plain(h, 34, .5, "#4a3a4a") + dim(h, .3, "#10081a")
    g += legion([(620, h * 1.0, 1.1)])
    s, z = shot_close("dorian", h, dict(eyes="normal", mouth="smirk", brow="soft"), VI, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 44), (52, 24, 44)])


# ---------------------------------------------------------------- P35
def p35():
    h = 760
    g = plain(h, 35, .46, "#5a2a1a") + dim(h, .15, "#200808") + rglow(300, h * .6, 420, "#ff8a2a", .5)
    g += legion([(80 + i * 62, h * .66 + (i % 3) * 12, .5) for i in range(11)])
    for i in range(6):
        g += ribbon(150 + i * 100, h * .5, 160, -80 + i * 10, "#c8a0ff", 5)
    g += shadow(300, h * .98, 110) + F("dorian", "dorian", 300, h * 1.0, .85, FIRE, dict(eyes="normal", mouth="open", brow="angry"))
    g += P(f"M 380,{h * .5} Q 500,{h * .3} 640,{h * .2}", stroke="#ff9a30", sw=30, op=.5, flt="blur14") + sparks(0, h * .2, W, h * .6, 36, "#ffb050", 35)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 2, 48)])


# ---------------------------------------------------------------- P36
def p36():
    h = 640
    g = lake(h, 36, "dusk", .46) + dim(h, .2)
    g += sil([(80 + i * 70, h * (.8 + (i % 2) * .05), .6) for i in range(10)], "#14101c", 300)
    g += legion([(60 + i * 100, h * .56, .28) for i in range(8)])
    g += shadow(270, h * .98, 90) + F("iona", "iona", 270, h * .99, .7, VI, dict(eyes="normal", mouth="open", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(50, 3, 40)])


# ---------------------------------------------------------------- P37
def p37():
    h = 760
    g = loc_granary(W, h, seed=37, fires=2) + dim(h, .15)
    g += legion([(40 + i * 70, h * .52, .26) for i in range(12)])
    g += R(250, h * .35, 300, h * .5, "#1a1210", stroke="#3a2a1c", sw=6)
    g += shadow(400, h * .98, 110) + F("brannoch", "brannoch", 400, h * 1.0, .8, GOLD, dict(eyes="normal", mouth="grit", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P38
def p38():
    h = 640
    g = loc_granary(W, h, seed=38, fires=3) + dim(h, .3, "#10081a")
    g += legion([(60 + i * 70, h * .6, .4, i % 2 == 0) for i in range(6)])
    g += G(legion_unit(False), 600, h * .7, .5, rot=-60) + G(legion_unit(False), 680, h * .66, .45, rot=70)
    s, z = shot_hero("brannoch", "brannoch", h, dict(eyes="normal", mouth="open", brow="angry"), VI, x=330)
    g += s + P(f"M 450,{h * .4} Q 600,{h * .3} 720,{h * .5}", stroke="#b48cff", sw=22, op=.6, flt="blur6")
    g += shot_impact(h, 560, h * .5)[0] + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_granary(W, h, seed=39, fires=2) + dim(h, .35, "#10081a")
    s, z = shot_bust("brannoch", h, dict(eyes="wide", mouth="open", brow="worried"), VI, side=-1, s=1.5)
    g += s + lance_h(790, h * .56, 230, h * .6, 9) + ribbon(230, h * .6, 160, -50, "#c8a0ff", 6)
    g += F("halloran", "halloran", 700, h * 1.05, .75, VI, FLAT, flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P40
def p40():
    h = 700
    g = loc_granary(W, h, seed=40, fires=1) + dim(h, .4, "#10081a")
    g += R(0, h * .5, W, h * .5, "#1a1210", op=.6)
    s, z = shot_close("brannoch", h, dict(eyes="half", mouth="smile", brow="soft"), VI, side=1)
    g += s + ribbon(520, h * .8, 160, -60, "#c8a0ff", 4, .6) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(3, 4, 44), (3, 22, 44)])


# ---------------------------------------------------------------- P41
def p41():
    h = 480
    g = loc_granary(W, h, seed=41, fires=1) + dim(h, .5, "#10081a")
    s, z = shot_hand(h, "open", x=330, y=h * .35, s=2.6, ang=-20, lit=VI)
    g += s + R(440, h * .76, 200, 18, "#5a5a6a", stroke="#14101c", sw=3) + R(600, h * .6, 130, 90, "#3a3a48", stroke="#14101c", sw=3)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def deepwarden_mask(cx, cy, s=1.0, glow=1.0):
    """The Deepwarden's whale-like white skull mask with violet eye-slits."""
    g = P("M -150,-40 Q -170,-190 0,-230 Q 170,-190 150,-40 Q 140,60 90,120 Q 40,190 0,200 Q -40,190 -90,120 Q -140,60 -150,-40 Z", "#e8e4ee", stroke="#2a2438", sw=6)
    g += P("M -120,-60 Q -130,-170 0,-205 Q 60,-190 100,-140", stroke="#fff", sw=8, op=.6)
    g += P("M -100,-30 L -30,-6 L -36,24 L -104,10 Z M 100,-30 L 30,-6 L 36,24 L 104,10 Z", "#b48cff", stroke="#5a3ab0", sw=3, flt="glow")
    g += P("M -20,50 Q 0,110 20,50 M -60,100 L 60,100 M -40,130 L 40,130 M -20,160 L 20,160", stroke="#8a8498", sw=5)
    g += P("M 0,-200 L 0,-80", stroke="#bab4c8", sw=4)
    return G(g, cx, cy, s)


def deepwarden(x, gy, s=1.0):
    """Thirty-metre colossus of black tide and obsidian plate. Feet at gy, about 1250 tall at s=1."""
    g = ""
    # legs of tide
    g += P("M -170,0 Q -190,-250 -120,-420 L 120,-420 Q 190,-250 170,0 Z", "#0a0816", stroke="#2a1c4a", sw=4)
    for i in range(4):
        g += P(f"M {-150 + i * 100},0 Q {-130 + i * 90},-200 {-110 + i * 80},-400", stroke="#4a3a9a", sw=3, op=.5)
    # torso
    g += P("M -260,-420 Q -300,-700 -210,-900 L 210,-900 Q 300,-700 260,-420 Z", "#0c0a1a", stroke="#3a2a6a", sw=5)
    # obsidian plates
    for sx in (-1, 1):
        g += P(f"M {sx * 200},-880 Q {sx * 360},-900 {sx * 380},-780 Q {sx * 330},-700 {sx * 240},-720 Z", "#1a1a2e", stroke="#7a6ad0", sw=4)
        g += P(f"M {sx * 210},-860 Q {sx * 330},-870 {sx * 350},-790", stroke="#cfc8ff", sw=3, op=.5)
        g += P(f"M {sx * 260},-720 Q {sx * 340},-500 {sx * 330},-300 Q {sx * 300},-180 {sx * 330},-40", "#0a0816", stroke="#2a1c4a", sw=3)
    # ribs and constellations
    for i in range(5):
        g += P(f"M -170,{-780 + i * 70} Q 0,{-730 + i * 70} 170,{-780 + i * 70}", stroke="#2a2250", sw=10)
    rnd = random.Random(7)
    pts = [(rnd.uniform(-170, 170), rnd.uniform(-800, -500)) for _ in range(14)]
    g += P("M " + " L ".join(f"{a:.0f},{b:.0f}" for a, b in sorted(pts)), stroke="#b48cff", sw=2, op=.8, flt="glow")
    for a, b in pts:
        g += E(a, b, 5, 5, "#e8d8ff", flt="glow")
    # tendrils
    for i in range(7):
        sx = -1 if i % 2 else 1
        g += P(f"M {sx * (60 + i * 22)},-900 C {sx * (180 + i * 30)},-1000 {sx * (120 + i * 40)},-1150 {sx * (240 + i * 20)},-1220", stroke="#3a2a7a", sw=14 - i, op=.8)
    g += deepwarden_mask(0, -1010, .72)
    return G(g, x, gy, s)


def wave(x0, x1, y, amp=120, col="#0a0816", seed=1, crest="#9a7bff"):
    rnd = random.Random(seed)
    d = f"M {x0},{y + 300} L {x0},{y}"
    n = 8
    for i in range(n):
        xa = x0 + (x1 - x0) * (i + .5) / n
        xb = x0 + (x1 - x0) * (i + 1) / n
        d += f" Q {xa:.0f},{y - amp * rnd.uniform(.5, 1.3):.0f} {xb:.0f},{y:.0f}"
    d += f" L {x1},{y + 300} Z"
    return P(d, col, stroke=crest, sw=4)


# ---------------------------------------------------------------- P42
def p42():
    h = 700
    g = plain(h, 42, .42, "#2a1a4a") + dim(h, .4, "#05030c")
    g += R(0, h * .6, W, 90, "#2a1a10", op=.4)
    g += MK(.6, 400, h * 1.02) + rglow(400, h * .2, 220, "#8a5aff", .4) + vignette(W, h, .65)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = loc_granary(W, h, seed=43, fires=2) + dim(h, .4, "#05030c")
    g += MK(.34, 120, h * .86, op=.3) + MK(.34, 260, h * .86, op=.5)
    g += MK(.48, 520, h * .98)
    g += shot_impact(h, 520, h * .5, "#b48cff")[0] + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P44
def p44():
    h = 720
    g = loc_granary(W, h, seed=44, fires=2) + dim(h, .2, "#05030c")
    g += G(F("halloran", "halloran", 0, 0, .55, VI, WIDE), 650, h * .5, 1, rot=35)
    g += P(f"M 600,{h * .3} L 760,{h * .16} M 640,{h * .4} L 780,{h * .38}", stroke="#cfeaff", sw=8, flt="glow")
    g += MK(.52, 230, h * 1.0)
    g += shot_impact(h, 480, h * .45, "#ffffff")[0] + E(480, h * .45, 130, 130, "#fff", op=.55, flt="blur14") + vignette(W, h, .4)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P45
def p45():
    h = 700
    g = lake(h, 45, "dusk", .45) + dim(h, .25, "#10081a")
    g += legion([(40 + i * 48, h * (.56 + (i % 3) * .05), .3 + (i % 3) * .06) for i in range(16)])
    g += MK(.5, 500, h * 1.0) + ribbon(560, h * .6, 150, -60, "#c8a0ff", 6) + rglow(560, h * .62, 60, "#d8b8ff", .8)
    g += ribbon(150, h * .3, 60, -90, "#ffb050", 4, .5) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 50)])


# ---------------------------------------------------------------- P46
def p46():
    h = 720
    g = loc_stillwater(W, h, seed=46, time="dusk") + dim(h, .3, "#200808") + rglow(400, h * .6, 500, "#ff6a20", .4)
    g += F("kit", "kit", 130, h * .92, .38, VI, FLAT) + F("brannoch", "brannoch", 690, h * .9, .38, VI, FLAT)
    g += unwept([(260, h * .86, .18), (330, h * .85, .15)])
    g += rain(W, h, n=60, color="#ffb070", op=.2, seed=4) + MK(.55, 400, h * 1.05)
    g += sparks(0, 0, W, h, 40, "#ffb050", 46) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 36), (3, 14, 38)])


# ---------------------------------------------------------------- P47
def p47():
    h = 780
    g = lake(h, 47, "dusk", .4) + dim(h, .3, "#10081a")
    g += MK(.62, 280, h * 1.1) + rglow(280, h * .1, 300, "#8a5aff", .4)
    g += repeat(legion_unit(False), [(500 + i * 40, h * .9, .35) for i in range(6)]).replace("", "")
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 4, 42), (54, 28, 42)])


# ---------------------------------------------------------------- P48
def p48():
    h = 560
    g = lake(h, 48, "dusk", .45) + dim(h, .4, "#10081a")
    g += crowd(12, 30, 770, h * .9, .8, 48, "#0a0610", 2)
    g += MK(.3, 400, h * .75, op=.9) + vignette(W, h, .6)
    return panel(h, g, zone="top")


def cell(x, y, w, h, inner, col="#0c0814"):
    cid = uid("cl")
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{R(x, y, w, h, col)}{inner}</g>' + R(x, y, w, h, "none", stroke="#05030a", sw=6))


# ---------------------------------------------------------------- P49
def p49():
    h = 760
    g = R(0, 0, W, h, "#05030a")
    g += cell(0, 0, 400, 340, lake(340, 1, "dusk", .4) + hd("x_elder", 200, 220, 1.2, HARD, VI))
    g += cell(400, 0, 400, 340, lake(340, 2, "dusk", .4) + hd("iona", 600, 220, 1.2, HARD, VI))
    g += cell(0, 340, 270, 420, loc_granary(270, 420, seed=3, fires=1) + hd("moth", 135, 280, 1.1, dict(eyes="normal", mouth="grit", brow="angry"), VI))
    g += cell(270, 340, 260, 420, mood_bg("dusk", 420, seed=4) + hd("june", 400, 560, 1.2, HARD, VI) + E(470, 450, 40, 40, "#d8a850", stroke="#6a4a18", sw=4))
    g += cell(530, 340, 270, 420, lake(420, 5, "dusk", .5) + tom(665, 840, .5))
    g += vignette(W, h, .35)
    return panel(h, g, zone="top", at=[(3, 2, 46)] if False else None)


# ---------------------------------------------------------------- P50
def p50():
    h = 740
    g = lake(h, 50, "dusk", .4) + dim(h, .3, "#1a0a3a")
    g += unwept([(40 + i * 90 + (r % 2) * 45, h * (.72 + r * .09), .3 + r * .06) for r in range(3) for i in range(9)])
    g += MK(.55, 400, h * 1.05) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 2, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 520
    g = mood_bg("dusk", h, seed=51) + dim(h, .3, "#10081a")
    for r in (80, 160, 240, 320):
        g += E(400, h * .75, r * 1.6, r * .4, "none", stroke="#9a7bff", sw=2, op=.5 - r / 800)
    g += rglow(400, h * .75, 300, "#8a5aff", .5) + particles(0, 0, W, h, n=40, color="#c8a8ff", rmax=2.4, seed=51)
    g += MK(.3, 400, h * .98, op=.9) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P52
def p52():
    h = 600
    g = lake(h, 52, "night", .45) + dim(h, .3, "#05030c")
    g += P(f"M 0,{h * .6} q 200,-24 400,0 t 400,0", stroke="#9a7bff", sw=3, op=.6) + rglow(400, h * .6, 400, "#6a4aff", .4)
    g += MK(.4, 400, h * .98) + particles(0, 0, W, h, n=30, color="#a888ff", rmax=2, seed=52) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P53
def p53():
    h = 900
    g = lake(h, 53, "night", .62) + dim(h, .25, "#05030c")
    g += P(f"M 220,{h * .66} Q 260,{h * .3} 330,-20 L 480,-20 Q 540,{h * .3} 590,{h * .66} Z", "#0a0816", stroke="#9a7bff", sw=4, op=.95)
    for i in range(7):
        g += P(f"M {300 + i * 30},{h * .64} Q {290 + i * 36},{h * .3} {350 + i * 20},0", stroke="#6a5ad0", sw=3, op=.6)
    g += MK(.45, 400, h * 1.0) + rglow(400, h * .4, 300, "#9a7bff", .5) + particles(0, 0, W, h, n=40, color="#c8a8ff", rmax=2.4, seed=53)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P54
def p54():
    h = 1280
    g = lake(h, 54, "night", .66) + dim(h, .15, "#05030c") + rglow(400, h * .35, 500, "#6a4aff", .35)
    g += deepwarden(400, h * 1.0, .98) + mist(0, h * .85, W, 260, n=8, color="#6a5ab0", op=.3, seed=54)
    g += unwept([]) + sil([(60 + i * 60, h * .96, .35) for i in range(12)], "#06040a", 300)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P55
def p55():
    h = 620
    g = mood_bg("dusk", h, seed=55) + dim(h, .5, "#05030c")
    g += deepwarden_mask(400, h * .52, 1.55) + particles(0, 0, W, h, n=24, color="#c8a8ff", rmax=2, seed=55)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P56
def p56():
    h = 760
    g = lake(h, 56, "night", .5) + dim(h, .1, "#1a0a3a") + rglow(400, h * .4, 500, "#8a5aff", .4)
    g += unwept([(60 + i * 90, h * .9, .35) for i in range(9)])
    g += wave(0, W, h * .62, 110, "#0a0816", 3) + wave(0, W, h * .76, 90, "#120a2a", 4)
    g += deepwarden(400, h * 1.1, .5) + P(f"M 520,{h * .2} q 100,-60 180,-20 q 20,40 -10,90 q -60,20 -170,0 Z", "#0c0a1a", stroke="#9a7bff", sw=3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P57
def p57():
    h = 760
    g = plain(h, 57, .46, "#3a2a5a") + dim(h, .2, "#10081a")
    g += legion([(80 + i * 70, h * (.62 + (i % 3) * .04), .45) for i in range(10)])
    g += G(legion_unit(), 350, h * .7, .5, rot=60) + G(legion_unit(), 560, h * .68, .5, rot=-70)
    g += wave(-40, 500, h * .5, 200, "#0a0816", 5)
    for i in range(12):
        g += ribbon(80 + i * 60, h * (.6 + (i % 4) * .03), 190, -80 + (i % 5) * 12, "#d0a8ff", 6)
    g += rglow(420, h * .6, 260, "#c8a0ff", .45) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P58
def p58():
    h = 760
    g = plain(h, 58, .5, "#6a5a42") + dim(h, .3, "#1a0e08") + rglow(400, h * .5, 400, "#ffe8a0", .5)
    g += legion([(180, h * .98, .9, True)], lance=False)
    g += standard(400, h * .98, 1.0)
    for i in range(4):
        x = 330 + i * 26
        g += P(f"M {x},{h * .26} Q {x - 30},{h * .42} {x + 10},{h * .52} Q {x + 20},{h * .56} {x + 14},{h * .6}", stroke="#0a0816", sw=26, op=.98)
        g += P(f"M {x - 6},{h * .28} Q {x - 34},{h * .42} {x + 4},{h * .52}", stroke="#9a7bff", sw=3, op=.8)
    g += P(f"M 300,{h * .1} L 470,{h * .1} L 480,{h * .3} L 310,{h * .3} Z", "#0a0816")
    g += E(405, h * .6, 130, 130, "#fffbe0", op=.45, flt="blur30") + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(3, 2, 20)])


# ---------------------------------------------------------------- P59
def p59():
    h = 480
    g = plain(h, 59, .5, "#8a5a62") + rglow(400, h * .5, 500, "#ffe0a0", .45)
    g += repeat(legion_unit(False), [(380 + i * 34, h * (.56 + (i % 3) * .03), .2) for i in range(14)])
    g += shadow(190, h * .85, 40) + F("halloran", "halloran", 190, h * .86, .27, DAWN, dict(eyes="half", mouth="flat", brow="flat"))
    g += P(f"M 0,{h * .78} Q 200,{h * .7} 400,{h * .76} T 800,{h * .74} L 800,{h} L 0,{h} Z", "#2a2230", op=.55)
    g += mist(0, h * .5, W, 120, n=6, color="#d8a890", op=.3, seed=59) + vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(40, 3, 40)])


# ---------------------------------------------------------------- P60
def p60():
    h = 760
    g = loc_granary(W, h, seed=60, fires=3) + dim(h, .15, "#200808") + rglow(400, h * .5, 500, "#ff8a40", .3)
    g += F("kit", "kit", 650, h * .78, .45, FIRE, FLAT)
    g += hd("brannoch", 520, h * .86, 1.0, dict(eyes="half", mouth="smile", brow="soft"), FIRE, rot=70)
    g += hd(JK, 250, h * .62, 1.4, dict(eyes="normal", brow="soft", welling=True), FIRE)
    g += standard(120, h * .98, .5).replace("", "")
    g += mist(0, h * .7, W, 200, n=7, color="#7a6a8a", op=.25, seed=60) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 40), (52, 12, 42), (3, 22, 40)])
