"""Chapter 10: The Woman In The Red Scarf. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast import kit as _kit

JH = dict(hl=False, mouth="flat")
DU = None
VI, RA, FI, NI, MO = light_for("violet"), light_for("rain"), light_for("fire"), light_for("night"), light_for("screen")
GO, DA = light_for("warm"), light_for("dawn")


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .14, "#000", op=op, flt="blur6")


def candle(x, y, s=1, glow=True):
    g = R(x - 7 * s, y - 34 * s, 14 * s, 34 * s, "#e8dcc0", stroke="#0a0710", sw=1.5)
    g += P(f"M {x} {y - 36 * s} q {6 * s} {-14 * s} 0 {-26 * s} q {-6 * s} {12 * s} 0 {26 * s} Z", "#ffd56b", flt="glow")
    if glow:
        g = rglow(x, y - 40 * s, 230 * s, "#ffb040", .42) + g
    return g


def pin_icon(x, y, r, op=1):
    """the Order's pin: black disc, white finger over lips"""
    g = C(x, y, r, "#0a0810", stroke="#c9c0d8", sw=max(2, r * .06))
    g += P(f"M {x - r * .5} {y + r * .3} q {r * .25} {-r * .3} {r * .5} {-r * .1} q {r * .25} {-r * .2} {r * .5} {r * .1} q {-r * .5} {r * .45} {-r} 0 Z", "#e8e0f0")
    g += R(x - r * .09, y - r * .62, r * .18, r * .75, "#f4f0ff", rx=r * .09)
    return G(g, 0, 0, 1, op=op)


# ---------------------------------------------------------------- P1
def p1():
    h = 700
    fy = h * .72
    g = loc_dorm(W, h, seed=1, night=True) + dim(h, .35, "#050610")
    g += candle(400, fy + 70, 1.2)
    g += shadow(140, fy - 92, 70)
    g += F("otto", "otto", 140, fy - 92, .32, NI, dict(mouth="open", eyes="normal", brow="soft"))
    g += R(110, fy - 120, 70, 24, "#e8e0d0", rx=2, stroke="#0a0710", sw=2)  # notebook held
    g += hd("wren", 672, fy - 126, .5, dict(JH, eyes="half"), NI)
    g += hd("fennick", 300, h - 118, .68, dict(eyes="wide", mouth="tiny", brow="worried", sweat=True), NI)
    g += hd("mags", 500, h - 100, .68, dict(mouth="flat", eyes="half"), NI)
    g += rglow(400, fy + 30, 380, "#ffb040", .12) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 2, 30), (50, 12, 46)])


# ---------------------------------------------------------------- P2
def p2():
    h = 600
    g = loc_dorm(W, h, seed=2, night=True) + dim(h, .45, "#0a0610") + rglow(560, h * .4, 320, "#ffcf8a", .18)
    s, z = shot_bust("otto", h, dict(eyes="normal", mouth="smile", brow="soft"), DU, side=1, s=1.5)
    g += s
    px, py = 548, h - 255 * 1.5 + 200
    g += P(f"M {px} {py} L 250 {h - 140}", stroke="#c9c0d8", sw=2, op=.6)
    g += pin_icon(px, py, 15)
    g += rglow(190, h - 130, 130, "#ffcf8a", .25) + pin_icon(190, h - 130, 92)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 44), (3, 24, 40), (3, 40, 30)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = loc_dorm(W, h, seed=3, night=True) + dim(h, .35, "#0a0610") + candle(110, h * .78, 1.3)
    s, z = shot_close("fennick", h, dict(eyes="wide", mouth="tiny", brow="worried", sweat=True), NI, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(3, 3, 44), (3, 15, 40), (3, 27, 36), (3, 39, 44), (3, 54, 40)])


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = loc_dorm(W, h, seed=4, night=True) + dim(h, .3, "#1a0830") + rglow(500, h * .45, 360, "#8a5cff", .18)
    g += hd("otto", 600, 300, 1.25, dict(eyes="wide", mouth="open", brow="worried"), VI)
    # slate with crude hush drawings
    sl = R(0, 0, 440, 270, "#1c1a24", rx=10, stroke="#6a5a4a", sw=8)
    sl += R(10, 10, 420, 250, "#262430", rx=6)
    sl += G(hush(), 300, 30, .2)
    sl += P("M 60 160 q 50 -40 100 -20 t 60 30 M 80 190 q 40 20 90 0", stroke="#d8d0e8", sw=3, op=.7)
    sl += P("M 40 90 L 180 120 M 160 110 l 20 10 l -6 -22", stroke="#e8d890", sw=3)
    sl += T(24, 52, "THEORY #1: PROTECTOR?", 26, "#e8e0f0", font="VT323")
    sl += T(24, 236, "THEORY #2: EXILED WRACK PRINCE??", 24, "#e8e0f0", font="VT323")
    g += G(shadow(0, 0, 0), 0, 0) + G(sl, 40, 330, 1, rot=-4)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 44), (3, 13, 44), (3, 24, 44)])


# ---------------------------------------------------------------- P5
def p5():
    h = 400
    g = loc_dorm(W, h, seed=5, night=True) + dim(h, .5, "#050610")
    s, z = shot_close("wren", h, dict(JH, eyes="half", look=(0, 2)), NI, side=1)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = loc_dorm(W, h, seed=6, night=True) + dim(h, .35, "#0a0610") + rglow(500, h * .5, 320, "#ffcf8a", .1)
    s, z = shot_two("otto", "wren", h, dict(eyes="wide", mouth="open", brow="soft"), dict(JH, eyes="half"), NI, swap=False)
    g += s
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 44), (54, 14, 36)])


# ---------------------------------------------------------------- P7
def p7():
    h = 480
    g = loc_dorm(W, h, seed=7, night=True) + dim(h, .4, "#0a0610") + rglow(400, h * .35, 400, "#ffcf8a", .2)
    s, z = shot_eyes("otto", h, dict(eyes="normal", welling=True, mouth="smile", brow="soft", look=(2, 0)), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 62, 52), (56, 84, 40)])


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    fy = h * .72
    g = loc_dorm(W, h, seed=8, night=True) + dim(h, .4, "#050610")
    g += R(30, fy - 110, 150, 30, "#6a5a78", rx=8, stroke="#0a0710", sw=3)
    g += hd("wren", 100, fy - 76, .62, dict(JH, eyes="half", look=(0, -5)), NI, rot=-90, body=False)
    g += rglow(560, fy - 60, 300, "#ffcf8a", .2)
    g += hd("otto", 590, fy - 180, .75, dict(eyes="normal", mouth="smile", brow="soft", welling=True), DU)
    g += hd("fennick", 360, h - 90, .62, dict(eyes="wide", mouth="tiny", brow="worried"), NI)
    g += hd("mags", 700, h - 80, .62, dict(mouth="smirk", eyes="half"), NI)
    g += candle(520, h - 20, 1)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 2, 56), (3, 16, 56)])


# ---------------------------------------------------------------- P9
def p9():
    h = 720
    g = loc_dorm(W, h, seed=9, night=True) + dim(h, .3, "#0a0618")
    fy = h * .72
    g += R(550, fy - 100, 220, 14, "#3a3048")
    g += hd("otto", 690, fy - 96, .5, dict(eyes="closed", mouth="flat"), NI, rot=90, body=False)
    g += R(600, fy - 82, 70, 46, "#262430", stroke="#6a5a4a", sw=3)
    s, _ = shot_back("wren", h, rim="#b48cff", x=300, s=1.7)
    g += s
    g += knot(420, h - 470, 32, "#9a6cff", seed=4) + rglow(420, h - 470, 240, "#8a5cff", .35)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 36)])


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = mood_bg("lake", h, seed=10) + rglow(400, h * .5, 360, "#8a5cff", .35)
    s, z = shot_hand(h, "open", x=400, y=h * .88, s=3.4, ang=180, glove=True, skin="#14121c", lit=VI)
    g += s
    g += knot(400, h * .5, 70, "#9a6cff", seed=7)
    for i, (dx, dy) in enumerate([(-50, 30), (40, 50), (10, -60), (-30, -30)]):
        g += E(400 + dx, h * .5 + dy, 6, 9, "#05050c", op=.9, stroke="#6a7aff", sw=1)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def boat(x, y, s=1, rot=0, col="#e8dcc0"):
    """folded paper boat"""
    g = P("M -40,0 L 40,0 L 28,18 L -28,18 Z", col, stroke="#2a2018", sw=2)
    g += P("M -6,0 L 0,-34 L 30,0 Z", "#f4ecd8", stroke="#2a2018", sw=2) + P("M -6,0 L 0,-34 L -26,0 Z", "#cfc2a4", stroke="#2a2018", sw=2)
    return G(g, x, y, s, rot=rot)


def scarf_tail(x, y, s=1, rot=0):
    """end of the red knitted scarf (cloth, no body)"""
    g = P("M 0,0 C 20,30 -10,70 14,120 L 52,112 C 34,70 56,30 40,0 Z", "#c01e2a", stroke="#3a0a10", sw=2.5)
    for i in range(6):
        g += P(f"M {4 + i * 1} {i * 18 + 6} q 20 6 40 -2", stroke="#7a0e18", sw=1.5, op=.6)
    g += P("M 14,120 l -2,16 M 24,118 l 0,18 M 34,116 l 2,18 M 44,114 l 4,16", stroke="#c01e2a", sw=3)
    return G(g, x, y, s, rot=rot)


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = loc_dorm(W, h, seed=11, night=True) + dim(h, .55, "#0a0618") + rglow(400, h, 420, "#8a5cff", .4)
    s, z = shot_close("wren", h, dict(JH, eyes="half", look=(0, 4), glow="#b48cff"), VI, side=1)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = mood_bg("violet", h, seed=12) + rglow(260, h * .5, 300, "#8a5cff", .35)
    s, z = shot_hand(h, "open", x=250, y=h * .95, s=3.0, ang=170, skin="#c8b4e0", lit=VI)
    g += s + knot(250, h * .52, 58, "#9a6cff", seed=12)
    g += rglow(600, h * .62, 220, "#ffd56b", .3) + bottle_lantern(610, h * .9, 1.9, 0, True) + G(crumb(1.1, True, "worried"), 610, h * .74, 1)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 36), (4, 3, 30)])


# ---------------------------------------------------------------- P13
def p13():
    h = 560
    g = mood_bg("dusk", h, seed=13) + rglow(400, h * .6, 360, "#8a5cff", .4)
    s, z = shot_close("wren", h, dict(JH, eyes="half", mouth="open", brow="worried", glow="#b48cff"), VI, side=0)
    g += s + knot(420, 365, 36, "#9a6cff", seed=13) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 480
    g = vgrad(W, h, [(0, "#ffffff"), (.5, "#f4f0ff"), (1, "#ffffff")]) + rglow(400, h / 2, 420, "#ffffff", 1)
    g += speed_lines(400, h / 2, W, h, n=60, r0=60, color="#d8d0f0", op=.4, seed=14)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = loc_bakery(W, h, seed=15) + dim(h, .08, "#ffd9a0")
    g += hd("maren", 330, 350, 1.25, dict(eyes="normal", mouth="smile", brow="soft", look=(0, 3)), GO)
    g += E(330, h * .84 + 18, 150, 34, "#e8d2a8", stroke="#2a1a0e", sw=3) + E(330, h * .84 + 6, 120, 22, "#f2e2c0", op=.7)
    g += R(0, h * .84 + 20, W, h * .16, "#5a3e28") + R(0, h * .84 + 20, W, 6, "#e8d8b8", op=.6)
    g += particles(0, 0, W, h, n=30, color="#fff4d8", rmax=2, seed=15, op=.6) + vignette(W, h, .45)
    return panel(h, g, zone="right", at=[(54, 6, 36)])


# ---------------------------------------------------------------- P16
def p16():
    h = 640
    g = loc_bakery(W, h, seed=16, dawn=False) + dim(h, .3, "#1a0e06") + rglow(300, h * .4, 380, "#ffb060", .25)
    s, z = shot_two("maren", "x_child", h, dict(eyes="normal", mouth="smile", brow="soft"), dict(eyes="normal", mouth="o", brow="worried"), GO, swap=False)
    g += s
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 40), (54, 14, 40)])


# ---------------------------------------------------------------- P17
def p17():
    h = 620
    g = loc_bakery(W, h, seed=17) + dim(h, .2, "#ffd9a0")
    g += hd("x_child", 590, h - 170, 1.35, dict(eyes="closed", mouth="smile", blush=True), GO)
    g += P(f"M 480 {h - 120} C 540 {h - 60} 650 {h - 60} 720 {h - 110}", stroke="#3a0a10", sw=40) + P(f"M 480 {h - 120} C 540 {h - 60} 650 {h - 60} 720 {h - 110}", stroke="#c01e2a", sw=34)
    g += P(f"M 490 {h - 112} C 550 {h - 52} 650 {h - 52} 710 {h - 100}", stroke="#7a0e18", sw=3, op=.7)
    s, z = shot_close("maren", h, dict(eyes="closed", mouth="open", brow="soft", blush=True), GO, side=-1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P18
def p18():
    h = 680
    g = loc_lanthorn_street(W, h, seed=18) + dim(h, .45, "#0a1020") + rain(W, h, n=200, color="#b8c8e6", op=.35, seed=18)
    gy = h * .86
    g += P(f"M 330 {h * .62} C 360 {h * .72} 280 {h * .8} 200 {h * .9} L 40 {h} L 240 {h} C 380 {h * .86} 420 {h * .75} 380 {h * .62} Z", "#1a2438", op=.8)
    g += P(f"M 350 {h * .66} C 360 {h * .75} 300 {h * .82} 220 {h * .93}", stroke="#8aa0d0", sw=3, op=.5)
    g += boat(300, h * .8, .7, -10)
    g += shadow(520, gy, 46) + F("x_child", "x_child", 520, gy, .3, RA, dict(eyes="closed", mouth="smile"))
    g += rain(W, h, n=60, color="#d8e4ff", op=.4, seed=19) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = mood_bg("rain", h, seed=19) + R(0, 0, W, h, "#04050a", op=.6)
    g += E(400, h * .6, 330, 180, "#03040a") + E(400, h * .6, 330, 180, "none", stroke="#2a3a6a", sw=2)
    for i in range(7):
        x = 140 + i * 86
        g += R(x, h * .6 - 180, 18, 360, "#2a2a34", stroke="#0a0a10", sw=2)
    g += R(60, h * .6 - 20, 680, 18, "#2a2a34", stroke="#0a0a10", sw=2)
    g += P(f"M 0 {h * .34} C 150 {h * .4} 250 {h * .46} 340 {h * .52}", stroke="#5a78b8", sw=14, op=.6)
    g += boat(420, h * .6 - 48, 1.4, 14, "#e8dcc0")
    g += _kit.hand(600, -20, pose="open", side=1, s=1.6, ang=15, col="#e0cdbd", L=_kit.norm_lit(RA), arm=1000, sleeve="#262a3a")
    g += rain(W, h, n=120, color="#d8e4ff", op=.4, seed=20) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[])


# ---------------------------------------------------------------- P20
def p20():
    h = 1100
    g = mood_bg("lake", h, seed=20) + R(0, 0, W, h, "#04050c", op=.55)
    for i in range(9):
        g += E(400, 620, 90 + i * 55, 24 + i * 12, "none", stroke="#4a5ab8", sw=2.4 - i * .15, op=.8 - i * .08)
    g += mud_splash(400, 560, r=250, seed=20, col="#05060c", hl="#6a7aff")
    for i in range(14):
        a = i * 0.45
        g += E(400 + math.cos(a) * (90 + 14 * i), 380 - abs(math.sin(a)) * 160 - 6 * i, 7, 12, "#05060c", stroke="#8aa0ff", sw=1.4, op=.9)
    g += rglow(400, 560, 340, "#5a6aff", .2) + vignette(W, h, .75)
    return panel(h, g, zone="top", at=[(60, 4, 30)])


# ---------------------------------------------------------------- P21
def p21():
    h = 620
    g = mood_bg("rain", h, seed=21) + rglow(400, h * .5, 400, "#6a7aa8", .15)
    g += speed_lines(300, h * .45, W, h, n=70, r0=200, color="#cfd8f0", op=.35, seed=21)
    g += scarf_tail(560, 140, 1.5, 70) + scarf_tail(620, 250, 1.2, 100)
    s, z = shot_close("maren", h, dict(eyes="wide", mouth="open", brow="worried", tears=True, wet=True), RA, side=-1, tilt=-6)
    g += s + rain(W, h, n=140, color="#d8e4ff", op=.35, seed=22) + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 40, 42)])


# ---------------------------------------------------------------- P22
def p22():
    h = 520
    g = loc_black_water(W, h, seed=22, horizon=.05) + R(0, 0, W, h, "#04050c", op=.5)
    for i in range(6):
        g += E(400, 300, 70 + i * 60, 18 + i * 8, "none", stroke="#4a5ab8", sw=1.6, op=.5 - i * .06)
    g += shadow(400, 330, 50) + boat(400, 300, 1.7, -4) + vignette(W, h, .7)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P23
def p23():
    h = 680
    g = mood_bg("rain", h, seed=23) + R(0, h * .66, W, h * .34, "#0a0c12") + R(0, h * .66, W, 3, "#2a3040")
    g += E(520, h * .72, 90, 20, "#12141c") + gravestone(520, h * .7, .8, "#3a4258", text=None)
    g += rglow(520, h * .5, 260, "#6a7aa8", .15)
    s, _ = shot_back("maren", h, rim="#8aa0d0", x=230, s=1.7)
    g += s + rain(W, h, n=200, color="#d8e4ff", op=.4, seed=24) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P24
def p24():
    h = 720
    g = mood_bg("night", h, seed=24) + R(0, h * .72, W, h * .28, "#1a1210")
    g += R(30, h * .5, 250, 18, "#3a2a20", stroke="#0a0604", sw=3) + R(40, h * .5 + 18, 230, 60, "#5a4a5a", rx=6) + R(34, h * .5 - 50, 14, 130, "#3a2a20") + R(262, h * .5 - 20, 14, 100, "#3a2a20")
    g += R(480, h * .14, 190, 250, "#2a1c18", rx=8, stroke="#0a0604", sw=4)
    g += R(520, h * .18, 110, 170, "#b88a40", rx=10, stroke="#3a2a08", sw=4)
    g += P(f"M 575 {h * .21} L 575 {h * .24} M 560 {h * .24} L 590 {h * .24} L 586 {h * .38} L 564 {h * .38} Z", "#fff0c0", stroke="#3a2a08", sw=3, flt="glow")
    g += rglow(575, h * .3, 220, "#ffe8b0", .4)
    s, _ = shot_back("maren", h, rim="#ffcf8a", x=420, s=1.5)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P25
def p25():
    h = 560
    g = vgrad(W, h, [(0, "#3a2a10"), (1, "#14100a")]) + R(160, 40, 480, 480, "#b88a40", rx=16, stroke="#3a2a08", sw=6)
    g += P("M 400 120 L 400 160 M 360 160 L 440 160 L 430 400 L 370 400 Z", "#fff0c0", stroke="#3a2a08", sw=4, op=.9)
    g += rglow(400, 300, 400, "#ffffff", .85) + speed_lines(400, 300, W, h, n=80, r0=90, color="#ffffff", op=.5, seed=25)
    g += _kit.hand(400, -40, pose="open", side=1, s=3.0, ang=0, col="#ead8c8", L=_kit.norm_lit(GO), arm=533, sleeve="#262a3a")
    g += rglow(400, 330, 200, "#ffffff", .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P26
def p26():
    h = 520
    g = R(0, 0, W, h, "#08060c") + R(0, 0, W, h * .5, "#ffffff")
    pts = [(0, h * .5)]
    rnd = random.Random(26)
    x = 0
    while x < W:
        x += rnd.uniform(24, 60)
        pts.append((min(x, W), h * .5 + rnd.uniform(-30, 30)))
    d = "M 0 0 L " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in pts[::-1][::-1]) + f" L {W} 0 Z"
    g = R(0, 0, W, h, "#08060c") + P(d, "#ffffff") + P(d.replace("M 0 0", "M 0 6", 1), "none", stroke="#d8d0e8", sw=2)
    g += vgrad(W, h * .5, [(0, "#ffffff"), (1, "#eee8f6")])[:0]
    g += P("M 0 " + f"{h * .5 + 8:.0f}" + " L " + " L ".join(f"{a:.0f} {b + 10:.0f}" for a, b in pts), stroke="#6a5a8a", sw=2, op=.5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P27
def p27():
    h = 640
    g = loc_dorm(W, h, seed=27, night=True) * 0 + vgrad(W, h, [(0, "#0a0a14"), (1, "#2a1c14")])
    for i in range(8):
        g += R(0, h * .3 + i * 50 + i * i * 2, W, 3, "#08060a", op=.7)
    g += rglow(400, h * .4, 380, "#8a5cff", .18)
    g += hd("wren", 400, 200, 1.5, dict(JH, eyes="pin", mouth="open", brow="worried", sweat=True), NI, rot=-4, body=False)
    g += _kit.hand(255, h + 30, pose="open", side=1, s=2.8, ang=180, col="#14121c", glove=True, L=_kit.norm_lit(NI), arm=571, sleeve="#262a3a")
    g += _kit.hand(545, h + 30, pose="open", side=-1, s=2.8, ang=180, col="#14121c", glove=True, L=_kit.norm_lit(NI), arm=571, sleeve="#262a3a")
    g += rglow(400, h * .85, 150, "#ffd56b", .25) + G(crumb(1.0, True, "worried"), 400, h * .93, 1)
    g += vignette(W, h, .65)
    return panel(h, g, zone="bottom", at=[(52, 66, 42)])


# ---------------------------------------------------------------- P28
def p28():
    h = 480
    g = mood_bg("violet", h, seed=28) + rglow(300, h * .5, 360, "#8a5cff", .35)
    s, z = shot_close("wren", h, dict(hl=False, eyes="wide", mouth="grit", brow="worried", glow="#b48cff"), VI, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(56, 8, 40), (60, 62, 34)])


# ---------------------------------------------------------------- P29
def p29():
    h = 620
    g = loc_dorm(W, h, seed=29, night=True) + dim(h, .6, "#050610") + rglow(400, h * .5, 300, "#8a5cff", .2)
    s, z = shot_hand(h, "open", x=400, y=h * .05, s=3.4, ang=-8, glove=True, skin="#14121c", lit=VI)
    g += s
    for dx in (-190, 190):
        g += P(f"M {400 + dx} {h * .4:.0f} q {-12 * (dx / 190)} 20 0 40 M {400 + dx * 1.15:.0f} {h * .45:.0f} q {-10 * (dx / 190)} 18 0 36", stroke="#b48cff", sw=3, op=.6)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(4, 62, 60), (4, 72, 60), (4, 82, 60)])


# ---------------------------------------------------------------- P30
def p30():
    h = 520
    g = loc_lanthorn(W, h, seed=30) + R(0, 0, W, h, "#ffb070", op=.12)
    g += R(0, 0, W, 50, "#0c0810") + R(0, h - 50, W, 50, "#0c0810") + R(0, 0, 50, h, "#0c0810") + R(W - 50, 0, 50, h, "#0c0810")
    g += R(W / 2 - 4, 0, 8, h, "#0c0810") + R(0, h * .45, W, 8, "#0c0810")
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[])


SIL = None


def crowd(h, places, col="#14101a", hh=420):
    return repeat(human_silhouette(hh, col), places)


def loaf(x, y, s=1, col="#c88a48"):
    g = E(0, 0, 44, 20, col, stroke="#3a2008", sw=2)
    g += P("M -24,-8 l 10,-8 M -6,-12 l 10,-8 M 12,-10 l 10,-8", stroke="#f0c888", sw=3)
    return G(g, x, y, s)


def counter(h, top=.8):
    g = R(0, h * top, W, h * (1 - top), "#5a3e28", stroke="#1a1008", sw=3) + R(0, h * top, W, 10, "#8a6a48")
    for i in range(7):
        g += loaf(70 + i * 110 + (i % 2) * 20, h * top - 4 - (i % 2) * 10, 1.0 if i % 2 else .9, "#c88a48" if i % 3 else "#a8683a")
    return g


def awning(h, y=.0):
    g = ""
    for i in range(10):
        g += P(f"M {i * 80} {y} L {i * 80 + 80} {y} L {i * 80 + 80} {y + 70} Q {i * 80 + 40} {y + 100} {i * 80} {y + 70} Z", "#a8503a" if i % 2 else "#e8d8b8", stroke="#1a1008", sw=2)
    return g


MK = lambda h, seed: loc_tinder_market(W, h, seed=seed)


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = MK(h, 31)
    g += crowd(h, [(150, h * .72, .45), (260, h * .7, .38, True), (560, h * .72, .42), (640, h * .7, .36, True), (420, h * .66, .26)])
    g += crowd(h, [(60, h * .98, .8), (730, h * .98, .85, True)], "#0a0810")
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(3, 2, 36), (3, 12, 56)])


# ---------------------------------------------------------------- P32
def p32():
    h = 720
    g = MK(h, 32) + crowd(h, [(560, h * .66, .4), (650, h * .68, .34, True), (480, h * .62, .3)])
    s, z = shot_hero("wren", "wren", h, dict(JH, eyes="half"), DU, x=230, rim="#ffcf8a")
    g += s + vignette(W, h, .45)
    return panel(h, g, zone="right", at=[])


# ---------------------------------------------------------------- P33
def p33():
    h = 620
    g = MK(h, 33) + dim(h, .35, "#2a1408")
    g += awning(h, 0) + counter(h, .78)
    g += R(150, h * .3, 500, 110, "#7a5230", rx=8, stroke="#1a1008", sw=5) + R(160, h * .3 + 8, 480, 94, "#c89860", rx=4)
    g += T(400, h * .3 + 62, "ADAIR'S", 52, "#4a1a10", font="Georgia", anchor="middle", weight="bold")
    g += T(400, h * .3 + 92, "FRESH SINCE DAWN", 26, "#4a1a10", font="Georgia", anchor="middle")
    g += rglow(400, h * .8, 300, "#ffb060", .25) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = loc_bakery(W, h, seed=34, dawn=True) * 0 + MK(h, 34) + dim(h, .4, "#2a1408") + awning(h, 0)
    g += rglow(400, h * .5, 320, "#ffd9a0", .3)
    g += hd("maren", 420, 340, 1.4, dict(eyes="normal", mouth="smile", brow="soft"), GO)
    g += counter(h, .8) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 18, 30)])


# ---------------------------------------------------------------- P35
def p35():
    h = 480
    g = MK(h, 35) + dim(h, .55, "#0a0614")
    s, z = shot_eyes("wren", h, dict(hl=False, eyes="pin", mouth="flat", glow="#b48cff"), VI)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P36
def p36():
    h = 660
    g = MK(h, 36) + dim(h, .4, "#2a1408") + rglow(250, h * .5, 340, "#ffd9a0", .25)
    s, z = shot_close("maren", h, dict(eyes="normal", mouth="open", brow="soft", blush=True), GO, side=1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(3, 4, 46)])


# ---------------------------------------------------------------- P37
def p37():
    h = 560
    g = MK(h, 37) + dim(h, .6, "#0a0614")
    s, z = shot_hand(h, "open", x=300, y=h * 1.0, s=3.2, ang=170, glove=True, skin="#14121c", lit=GO)
    g += s + loaf(300, h * .5, 1.7)
    g += rglow(300, h * .5, 200, "#ffd9a0", .2) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 30, 40)])


# ---------------------------------------------------------------- P38
def p38():
    h = 640
    g = MK(h, 38) + dim(h, .4, "#2a1408") + awning(h, 0) + rglow(300, h * .5, 340, "#ffd9a0", .25)
    s, z = shot_bust("maren", h, dict(eyes="closed", mouth="open", brow="soft", blush=True), GO, side=-1, s=1.55)
    g += s
    g += loaf(590, h - 110, 2.0) + P(f"M 520 {h - 90} L 660 {h - 70} L 700 {h - 100}", stroke="#e8d8b8", sw=14)
    g += vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(54, 6, 42)])


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = MK(h, 39) + dim(h, .35, "#2a1408") + awning(h, 0)
    g += rglow(560, h * .45, 280, "#ffd9a0", .3) + hd("maren", 580, 330, .85, dict(eyes="normal", mouth="smile", brow="soft"), GO) + counter(h, .8)
    s, _ = shot_back("wren", h, rim="#ffcf8a", x=190, s=1.8)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P40
def p40():
    h = 600
    g = MK(h, 40) + dim(h, .5, "#0a0614")
    s, z = shot_close("wren", h, dict(JH, eyes="normal", brow="worried", look=(3, 0)), DU, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(3, 6, 42)])


# ---------------------------------------------------------------- P41
def p41():
    h = 660
    g = MK(h, 41) + dim(h, .4, "#2a1408") + rglow(540, h * .45, 340, "#ffd9a0", .3)
    s, z = shot_bust("maren", h, dict(eyes="closed", mouth="open", brow="soft", blush=True), GO, side=1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(3, 6, 42), (3, 28, 40)])


# ---------------------------------------------------------------- P42
def p42():
    h = 480
    g = MK(h, 42) + dim(h, .5, "#2a1408")
    g += R(20, 30, 330, h - 60, "#0e0806", stroke="#3a2a20", sw=8) + rglow(180, h * .6, 200, "#c89a60", .25)
    g += R(40, h * .62, 220, 40, "#4a3a30") + R(40, h * .52, 200, 40, "#6a5a48", rx=6) + R(60, h * .46, 60, 40, "#e8dcc0", rx=6) + R(120, h * .48, 56, 36, "#d8ccb0", rx=6)
    g += R(210, 90, 130, 8, "#4a3a28") + boat(280, 90, .8, 0, "#c8b898")
    g += hd("maren", 570, 250, 2.0, dict(eyes="closed", mouth="smile", brow="soft", blush=True), GO)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P43
def p43():
    h = 540
    g = MK(h, 43) + dim(h, .6, "#0a0614")
    s, z = shot_hand(h, "fist", x=400, y=h * 1.0, s=3.4, ang=180, glove=True, skin="#14121c", lit=GO)
    g += s + loaf(400, h * .46, 1.5)
    for dx, dy in [(-30, 30), (40, 60), (10, 100), (-60, 80), (70, 20)]:
        g += C(400 + dx, h * .46 + dy, 3, "#e0b070", op=.9)
    g += P(f"M 360 {h * .42} l 14 10 l -6 12 M 420 {h * .45} l -12 10 l 8 10", stroke="#3a2008", sw=3)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 6, 36)])


# ---------------------------------------------------------------- P44
def p44():
    h = 520
    g = MK(h, 44) + crowd(h, [(560, h * .7, .4), (650, h * .72, .36, True), (150, h * .7, .38)])
    s, z = shot_wide("wren", "wren", h, dict(JH), DU, x=300, s=.42, ground=h * .88, rim="#ffcf8a")
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


def ghost_inset(x, y, w, h, inner, op=.55):
    cid = uid("gi")
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})" opacity="{op}"><g transform="translate({x},{y})">{inner}</g></g>' + R(x, y, w, h, "none", rx=14, stroke="#c9b5ff", sw=3, op=.7)
            + rglow(x + w / 2, y + h / 2, w * .7, "#b48cff", .2))


# ---------------------------------------------------------------- P45
def p45():
    h = 640
    g = MK(h, 45) + dim(h, .25, "#2a1408") + crowd(h, [(560, h * .68, .4), (660, h * .7, .34, True), (480, h * .64, .28)])
    s, z = shot_back("wren", h, rim="#ffcf8a", x=300, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 44), (52, 16, 44)])


# ---------------------------------------------------------------- P46
def p46():
    h = 660
    g = MK(h, 46) + dim(h, .3, "#2a1408")
    g += hd("x_elder", 250, 360, 1.5, dict(eyes="normal", mouth="smile", brow="soft", look=(2, 0)), GO)
    g += ghost_inset(380, 160, 380, 340, drawer_scene(380, 340), .6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 4, 46)])


# ---------------------------------------------------------------- P47
def p47():
    h = 660
    g = MK(h, 47) + dim(h, .35, "#0a1a10")
    g += hd("x_vigil", 240, 330, 1.45, dict(eyes="normal", mouth="flat"), DU)
    g += hd("x_child", 110, h - 120, .95, dict(eyes="normal", mouth="smile"), DU)
    sl = R(0, 0, 380, 340, "#122418") + R(130, -20, 110, 400, "#2c6a3c", stroke="#0a1a10", sw=4)
    sl += P("M 130 40 L 240 40 M 130 120 L 240 120 M 130 200 L 240 200", stroke="#1a4a28", sw=3)
    sl += _kit.hand(190, 335, pose="fist", side=1, s=2.0, ang=180, col="#e8d4c4", L=_kit.norm_lit(DU), arm=300, sleeve="#3a2a22")
    g += ghost_inset(390, 150, 370, 340, G(sl, 0, 0), .6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 4, 46)])


# ---------------------------------------------------------------- P48
def p48():
    h = 660
    g = MK(h, 48) + dim(h, .4, "#0a0e1a")
    g += hd("x_citizen_m", 230, 340, 1.5, dict(eyes="half", mouth="flat", brow="flat"), DU)
    car = R(0, 40, 200, 110, "#d8a840", rx=14, stroke="#3a2a08", sw=4) + R(20, 60, 60, 50, "#2a2a3a", rx=6) + R(100, 60, 60, 50, "#2a2a3a", rx=6)
    car += C(40, 160, 34, "#2a2010", stroke="#d8a840", sw=6) + C(160, 160, 34, "#2a2010", stroke="#d8a840", sw=6)
    g += G(car, 440, 380, 1.3) + speed_lines(560, 480, W, h, n=30, r0=300, color="#ffe8a0", op=.2, seed=48)
    g += ghost_inset(420, 60, 340, 220, rain(340, 220, n=60, color="#8aa0d0", op=.8, seed=49) + R(0, 0, 340, 220, "#0a1020", op=.5), .7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 4, 44)])


# ---------------------------------------------------------------- P49
def p49():
    h = 720
    g = MK(h, 49) + dim(h, .15, "#2a1408")
    g += crowd(h, [(70, h * .96, .8), (200, h * .88, .6, True), (620, h * .9, .62), (730, h * .98, .85, True), (320, h * .7, .3), (500, h * .7, .3, True)], "#0c0910", 500)
    g += P(f"M 0 {h * .8} L 260 {h * .8} M 540 {h * .8} L 800 {h * .8}", stroke="#ffffff", sw=2, op=.12)
    s, z = shot_wide("wren", "wren", h, dict(JH, eyes="half"), DU, x=400, s=.62, ground=h * .94, rim="#ffcf8a")
    g += s + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(3, 3, 46), (3, 12, 46)])


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = MK(h, 50) + rglow(400, 0, 500, "#fff4d0", .45)
    s, z = shot_close("wren", h, dict(JH, eyes="normal", mouth="flat", look=(1, -5), hl=True), GO, side=1, tilt=-4)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(3, 6, 44), (3, 20, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 1250
    g = loc_lanthorn(W, 700, seed=51)
    g += R(0, 0, W, 700, "#fff0c0", op=.12) + rglow(400, 120, 420, "#fff8dc", .6)
    # the Wracks beyond the Pale (right side, outside the light)
    g += R(600, 400, 200, 300, "#2a1a3a", op=.55) + mist(560, 380, 240, 300, n=6, color="#6b45c9", op=.3, seed=51)
    wr = human_silhouette(440, "#1a1030")
    g += repeat(wr, [(640 + (i % 4) * 44 + (i // 4) * 12, 560 + (i // 4) * 34, .55 + (i // 4) * .1, True) for i in range(16)])
    g += R(590, 380, 10, 330, "#e8dcc0", op=.55, flt="glow")
    # city ground line + cutaway
    g += R(0, 700, W, 550, "#0a0612")
    g += R(0, 696, W, 6, "#8a6a74")
    rnd = random.Random(51)
    houses = [60, 160, 260, 360, 460, 540]
    for hx in houses:
        g += R(hx - 24, 650, 48, 50, "#3a2a34", stroke="#0a0610", sw=2) + P(f"M {hx - 28} 650 L {hx} 624 L {hx + 28} 650 Z", "#2a1a24")
        g += R(hx - 6, 668, 12, 18, "#ffd98a", op=.8)
    trunk_y = 1000
    for i, hx in enumerate(houses):
        y1 = 760 + (i % 3) * 60
        g += P(f"M {hx} 702 L {hx} {y1} C {hx} {y1 + 90} {hx + 60} {trunk_y - 60} {640} {trunk_y + (i - 3) * 22}", stroke="#2a1c50", sw=12)
        g += P(f"M {hx} 702 L {hx} {y1} C {hx} {y1 + 90} {hx + 60} {trunk_y - 60} {640} {trunk_y + (i - 3) * 22}", stroke="#9a7bff", sw=4, flt="glow", op=.85)
    g += P(f"M 640 {trunk_y - 66} C 700 {trunk_y - 60} 740 {trunk_y - 120} 800 {trunk_y - 200}", stroke="#9a7bff", sw=6, flt="glow")
    g += rglow(700, 880, 260, "#8a5cff", .3)
    g += R(0, 700, W, 550, "#0a0612", op=.2) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 56)])


# ---------------------------------------------------------------- P52
def p52():
    h = 620
    g = MK(h, 52) + dim(h, .55, "#0a0614") + crowd(h, [(600, h * .8, .7), (700, h * .85, .8, True), (480, h * .76, .55)], "#0a0810", 500)
    g += rglow(300, h * .5, 360, "#8a5cff", .3)
    s, z = shot_close("wren", h, dict(JH, eyes="wide", mouth="flat", glow="#b48cff", brow="worried"), VI, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(55, 6, 40), (55, 52, 40), (60, 70, 30)])


# ---------------------------------------------------------------- P53
def p53():
    h = 660
    g = loc_dorm(W, h, seed=53, night=True) + dim(h, .35, "#050610")
    g += R(0, h * .78, W, h * .22, "#2a1c14") + R(0, h * .78, W, 8, "#4a3a2a")
    g += P(f"M 330 {h * .86} L 700 {h * .86} L 740 {h * .96} L 290 {h * .96} Z", "#e8dcc0", stroke="#2a2018", sw=2)
    g += P(f"M 515 {h * .86} L 515 {h * .96}", stroke="#8a7a60", sw=3)
    for i in range(5):
        g += P(f"M {350 + i * 3} {h * .875 + i * 12} L 500 {h * .875 + i * 12}", stroke="#8a7a60", sw=1.5, op=.7)
        g += P(f"M 532 {h * .875 + i * 12} L 690 {h * .875 + i * 12}", stroke="#8a7a60", sw=1.5, op=.7)
    g += candle(720, h * .84, 1.3)
    s, _ = shot_back("wren", h, rim="#ffcf8a", x=230, s=1.7)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P54
def p54():
    h = 500
    g = vgrad(W, h, [(0, "#2a1c14"), (1, "#14100a")]) + P(f"M 40 40 L 760 20 L 780 {h - 20} L 20 {h - 10} Z", "#e8dcc0", stroke="#2a2018", sw=3)
    g += rglow(600, 100, 400, "#ffd56b", .25)
    g += T(400, 220, "GLITCH LOG", 100, "#2a2018", font="Georgia", anchor="middle", weight="bold", ls=4)
    g += P("M 150 195 L 470 170", stroke="#8a1018", sw=9, op=.95) + P("M 150 205 L 470 178", stroke="#8a1018", sw=4, op=.6)
    g += T(310, 130, "PEOPLE", 64, "#1a1a60", font="Georgia", anchor="middle", italic=True, rot=-4)
    pen = R(-8, -230, 16, 230, "#14121c", rx=6, stroke="#6a5a8a", sw=2) + P("M -8,0 L 0,34 L 8,0 Z", "#c8c0d8", stroke="#14121c", sw=2)
    g += G(pen, 480, 175, 1, rot=-38) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[])


# ---------------------------------------------------------------- P55
def p55():
    h = 640
    g = vgrad(W, h, [(0, "#2a1c14"), (1, "#14100a")]) + P("M 70 60 L 740 40 L 760 600 L 50 610 Z", "#e8dcc0", stroke="#2a2018", sw=3)
    g += rglow(650, 90, 360, "#ffd56b", .25)
    for i, (t, c) in enumerate([("#1 - old man, drawer.", "#1a1a50"), ("#27 - child, green sleeve.", "#1a1a50"), ("#40 - laborer, rain.", "#1a1a50"), ("#41 - Maren Adair.", "#8a1018"), ("Tobin. Red scarf.", "#8a1018")]):
        g += T(100, 170 + i * 90, t, 34, c, font="Georgia", italic=True)
        g += P(f"M 100 {184 + i * 90} L 700 {182 + i * 90}", stroke="#b8a888", sw=1.5, op=.6)
    g += T(100, 100, "PEOPLE", 52, "#2a2018", font="Georgia", weight="bold", ls=3)
    s = dutch(g, h, -5)
    return panel(h, s + vignette(W, h, .5), zone="top", at=[])


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = loc_dorm(W, h, seed=56, night=True) + dim(h, .5, "#050610") + rglow(600, h * .7, 320, "#ffd56b", .3)
    s, z = shot_bust("wren", h, dict(JH, eyes="half", look=(5, 1)), NI, side=-1, s=1.5)
    g += s + bottle_lantern(600, h * .96, 2.3, 0, True) + G(crumb(1.5, False, "sleepy"), 600, h * .72, 1)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 3, 44), (3, 16, 44)])


# ---------------------------------------------------------------- P57
def p57():
    h = 440
    g = mood_bg("dusk", h, seed=57) + rglow(400, h * .5, 420, "#8a5cff", .25)
    rnd = random.Random(57)
    for i in range(40):
        g += C(rnd.uniform(40, 760), rnd.uniform(40, h - 40), rnd.uniform(2, 5), "#b48cff", op=rnd.uniform(.3, .8), flt="glow")
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P58
def p58():
    h = 780
    g = vgrad(W, h, [(0, "#fff4d8"), (.5, "#f0dcc0"), (1, "#8a7080")]) + rglow(700, 80, 600, "#ffffff", .8)
    s, z = shot_close("wren", h, dict(JH, eyes="half", mouth="flat", look=(4, 0), hl=True), light_for("warm"), side=-1)
    g += s + rglow(700, 100, 500, "#fff8e0", .35)
    g += _kit.hand(600, h * .98, pose="open", side=1, s=3.2, ang=180, col="#14121c", glove=True, L=_kit.norm_lit(GO), arm=500, sleeve="#262a3a")
    for x in (520, 780):
        g += R(x - 4, 0, 8, h, "#2a2030", op=.35)
    g += R(0, h * .42, W, 8, "#2a2030", op=.35) + P(f"M 440 0 L 380 {h}", stroke="#ffffff", sw=3, op=.35)
    g += vignette(W, h, .35)
    return panel(h, g, zone="top", at=[(48, 3, 48), (48, 13, 48)])
