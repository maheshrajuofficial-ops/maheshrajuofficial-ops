"""Chapter 11: The Order Convenes. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast import kit as _kit

JH = dict(hl=False, mouth="flat")
VI, RA, FI, NI, MO = light_for("violet"), light_for("rain"), light_for("fire"), light_for("night"), light_for("screen")
GO, DA, DU = light_for("warm"), light_for("dawn"), light_for("dusk")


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


def slate(x, y, w, h, rot=0, title=None, size=26):
    g = R(0, 0, w, h, "#1c1a24", rx=10, stroke="#6a5a4a", sw=8) + R(10, 10, w - 20, h - 20, "#262430", rx=6)
    if title:
        g += T(26, 20 + size, title, size, "#e8e0f0", font="VT323")
    return G(g, x, y, 1, rot=rot)


def chalk(d, col="#e8e0f0", sw=3, op=.85):
    return P(d, stroke=col, sw=sw, op=op)


def paper(x, y, w, h, rot=0, col="#d8cfb4"):
    g = R(-w / 2 + 5, -h / 2 + 6, w, h, "#000", op=.45, flt="blur6") + R(-w / 2, -h / 2, w, h, col, stroke="#2a2018", sw=2)
    return G(g, x, y, 1, rot=rot)


def hud(x, y, w, h, lines, col="#9ad8ff", size=30):
    g = R(x, y, w, h, "#04101c", op=.78, stroke=col, sw=3, rx=6) + R(x + 8, y + 8, w - 16, h - 16, "none", stroke=col, sw=1, op=.4)
    for i, ln in enumerate(lines):
        g += T(x + 24, y + 12 + size + i * (size + 8), ln, size, col if i else "#ffffff", font="VT323")
    return g + rglow(x + w / 2, y + h / 2, w * .7, col, .15)


def wisp(x0, y0, x1, y1, col="#b48cff"):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    d = f"M {x0} {y0} C {mx - 30} {my - 60} {mx + 40} {my + 20} {x1} {y1}"
    return P(d, stroke=col, sw=10, op=.35, flt="blur6") + P(d, stroke="#efe6ff", sw=3, op=.85)


def shrine(x, y, s=1, glow=0.0):
    g = R(-70, -100, 140, 200, "#2a2024", stroke="#0a0608", sw=4) + R(-58, -88, 116, 176, "#b8883a", stroke="#4a3010", sw=3)
    g += R(-48, -78, 96, 156, "#8a6224", op=.6)
    pl = P("M 0,-62 L 16,-40 L 14,0 L 34,20 L 28,56 L -28,56 L -34,20 L -14,0 L -16,-40 Z", "#ffe0a0", stroke="#4a3010", sw=3, op=.9)
    g += pl + R(-3, -76, 6, 14, "#4a3010")
    if glow:
        g += rglow(0, 0, 180, "#ffd56b", glow)
    return G(g, x, y, s)


def pin_board(x, y, w, h):
    g = R(x, y, w, h, "#3a2a1c", stroke="#14100a", sw=6) + R(x + 12, y + 12, w - 24, h - 24, "#6a5030")
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 700
    g = mood_bg("violet", h, seed=1) + R(0, 0, W, h, "#000", op=.25)
    cards = [(250, 190, 440, 230, -4, "THE HUSH:", "GUARDIAN OR", "GREATER THREAT?"),
             (560, 360, 420, 220, 5, "SECOND SIGHTING", "NEAR SLUICE SIX", None),
             (270, 560, 440, 220, -3, "CONCORD:", "'DO NOT APPROACH.'", None)]
    for x, y, w, hh, rot, a, b, c in cards:
        p = paper(0, 0, w, hh, 0, "#d8cfb4")
        p += R(-w / 2 + 16, -hh / 2 + 16, w - 32, 6, "#2a2018") + T(0, -hh / 2 + 56, "THE LANTERN HERALD", 22, "#4a3a2a", anchor="middle", font="VT323")
        p += T(0, -hh / 2 + 112, a, 38, "#14100a", anchor="middle", font="VT323", weight="bold")
        p += T(0, -hh / 2 + 156, b, 38, "#14100a", anchor="middle", font="VT323", weight="bold")
        if c:
            p += T(0, -hh / 2 + 200, c, 38, "#14100a", anchor="middle", font="VT323", weight="bold")
        g += G(p, x, y, 1, rot=rot)
    g += G(hush_mask(0, 0, 1.5, glow=True), 640, 580, 1) + rglow(640, 580, 160, "#8a5cff", .3)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 2, 36)])


# ---------------------------------------------------------------- P2
def p2():
    h = 700
    g = loc_tinder_market(W, h, seed=2, wet=False) + dim(h, .3, "#1a0a30")
    gy = h * .9
    for x, (k, sc) in [(150, ("x_citizen_m", .5)), (300, ("x_citizen_f", .44))]:
        g += shadow(x, gy - 40 if sc > .46 else gy - 80, 60) + F(k, k, x, gy - 20 if sc > .46 else gy - 70, sc, VI)
    g += F("x_elder", "x_elder", 620, h * .86, .5, VI)
    g += P(f"M 560 {h * .86 - 330} L 560 {h * .86 - 380}", stroke="#4a3a2a", sw=4)
    sign = R(-95, -34, 190, 68, "#d8cfb4", stroke="#2a2018", sw=3) + T(0, -6, "THE HUSH IS", 30, "#7a1010", anchor="middle", font="VT323", weight="bold") + T(0, 24, "JUDGMENT.", 30, "#7a1010", anchor="middle", font="VT323", weight="bold")
    g += P("M 640 460 L 640 330", stroke="#4a3a2a", sw=6) + G(sign, 640, 310, 1, rot=-4)
    for i, (x, y) in enumerate([(140, 330), (260, 360), (380, 330)]):
        g += G(paper(0, 0, 90, 110, 0, "#e0d8c0") + G(hush_mask(0, 0, .7, glow=False), 0, 0), x, y, 1, rot=(-6, 4, -3)[i])
    kids = _ck.fig("x_child", "x_child", 0, 0, 1, None, rim="#9a7bff", lit=VI)
    g += repeat(G(hush_mask(0, 0, .5, glow=False), 0, 0), [(0, 0)]) * 0
    g += F("x_child", "x_child", 430, gy + 20, .3, VI) + F("x_child", "x_child", 500, gy - 10, .26, VI, flip=True)
    g += G(hush_mask(0, 0, .32, glow=False), 430, gy - 270, 1) + G(hush_mask(0, 0, .28, glow=False), 500, gy - 235, 1)
    g += rglow(400, 120, 300, "#8a5cff", .18) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 44), (50, 2, 46)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = mood_bg("dusk", h, seed=3) + R(0, 0, W, h, "#000", op=.2)
    g += pin_board(40, 40, 720, 560)
    for x, y, r in [(110, 110, -4), (650, 130, 5), (120, 480, 3)]:
        g += paper(x, y, 130, 90, r, "#bcb094") + R(x - 50, y - 24, 100, 5, "#4a3a2a", op=.6) + R(x - 50, y - 8, 80, 5, "#4a3a2a", op=.6)
    p = paper(0, 0, 440, 480, 0, "#e0d4b4")
    p += R(-200, -218, 400, 44, "#7a1010") + T(0, -184, "WRACK CLASSIFICATION", 34, "#f4ecd8", anchor="middle", font="VT323", weight="bold")
    p += T(0, -146, "NEW: CLASS 'SILENT'", 40, "#7a1010", anchor="middle", font="VT323", weight="bold")
    p += G(hush_mask(0, 0, 1.9, glow=False), 0, -20)
    p += T(0, 120, "DO NOT ENGAGE", 36, "#14100a", anchor="middle", font="VT323", weight="bold")
    p += T(0, 160, "REPORT ALL SIGHTINGS", 30, "#14100a", anchor="middle", font="VT323")
    g += G(p, 530, 325, .9, rot=1.5) + C(400, 94, 9, "#a02020", stroke="#3a0a0a", sw=2)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(2, 8, 25), (2, 30, 25)], drop=())


# ---------------------------------------------------------------- P4
def p4():
    h = 680
    fy = h * .72
    g = loc_dorm(W, h, seed=4, night=True) + dim(h, .35, "#050610")
    # bed with Jonah reading (lying on his bed, head turned)
    g += R(30, fy - 100, 330, 12, "#0a0710")
    g += R(30, fy - 90, 330, 66, "#3a3048", stroke="#0a0710", sw=3) + R(30, fy - 112, 330, 28, "#6a5a78", rx=8, stroke="#0a0710", sw=3)
    g += hd("wren", 110, fy - 128, .55, dict(JH, eyes="half", look=(0, 3)), NI, rot=-90, body=False)
    g += R(150, fy - 150, 80, 44, "#3a2a1c", rx=3, stroke="#0a0710", sw=2) + R(154, fy - 146, 72, 36, "#d8cfb4", rx=2)
    # Otto's bed with light spilling under
    bx = W - 250
    g += E(bx + 110, fy + 40, 260, 40, "#ffb040", op=.35, flt="blur14")
    g += R(bx, fy - 90, 220, 70, "#3a3048", rx=6, stroke="#0a0710", sw=3) + R(bx, fy - 100, 220, 26, "#6a5a78", rx=8, stroke="#0a0710", sw=3)
    g += R(bx - 6, fy - 22, 232, 62, "#0a0710") + rglow(bx + 110, fy + 20, 160, "#ffb040", .55)
    g += P(f"M {bx + 20} {fy + 40} L {bx + 200} {fy + 40}", stroke="#ffd56b", sw=3, op=.6)
    g += rglow(bx + 110, fy + 30, 90, "#ffe0a0", .6)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 2, 40)])


# ---------------------------------------------------------------- P5
def p5():
    h = 480
    g = vgrad(W, h, [(0, "#05040a"), (1, "#1a1008")])
    g += R(0, 0, W, 60, "#2a1c14") + R(0, 52, W, 12, "#0a0604")
    for i in range(7):
        g += R(i * 120 + 10, 0, 14, 70, "#14100a")
    g += R(0, h - 90, W, 90, "#3a2818") + R(0, h - 92, W, 6, "#8a6a40", op=.4)
    g += rglow(400, h - 140, 380, "#ffb040", .5)
    g += R(0, 60, W, 10, "#000", op=.3)
    heads = [("otto", 110, dict(eyes="normal", mouth="o", brow="soft")), ("fennick", 230, dict(eyes="wide", mouth="tiny", brow="worried")),
             ("mags", 340, dict(mouth="flat", eyes="half")), ("x_student_f", 640, dict(eyes="normal", mouth="smile")),
             ("x_student_f", 760, dict(eyes="normal", mouth="smile")), ("x_student_m", 520, dict(eyes="wide", mouth="tiny")),
             ("x_citizen_m", 740, dict(eyes="half", mouth="flat"))]
    xs = [(110, 0), (225, 0), (335, 0), (440, 1), (550, 1), (655, 0), (755, 1)]
    keys = ["otto", "fennick", "mags", "x_student_beacon", "x_student_f", "x_student_m", "x_citizen_m"]
    exs = [dict(eyes="normal", mouth="o", brow="soft"), dict(eyes="wide", mouth="tiny", brow="worried"), dict(eyes="half", mouth="flat"),
           dict(eyes="normal", mouth="smile"), dict(eyes="normal", mouth="smile"), dict(eyes="wide", mouth="tiny"), dict(eyes="half", mouth="flat")]
    for k, (x, fl), ex in zip(keys, xs, exs):
        g += hd(k, x, h - 130 + (12 if x % 2 else 0), .5, ex, GO, body=False, flip=bool(fl))
    g += R(0, h - 54, W, 54, "#1a1008")
    g += slate(60, h - 76, 90, 54, 0) if False else ""
    g += candle(400, h - 50, 1.1) + E(400, h - 52, 36, 8, "#9ab8c8", op=.5)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(3, 4, 36), (60, 4, 36), (3, 18, 36), (60, 20, 36)])


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = loc_dorm(W, h, seed=6, night=True) + dim(h, .4, "#0a0610") + rglow(500, h * .5, 340, "#8a5cff", .18)
    s, z = shot_bust("otto", h, dict(eyes="normal", mouth="smile", brow="soft"), VI, side=-1, s=1.5)
    g += s
    sl = slate(0, 0, 360, 230, 0, "THE NINE-STEP PLAN", 30)
    sl += T(26, 110, "OF THE HUSH", 30, "#e8e0f0") + T(26, 175, "(theory)", 28, "#b8a8d8")
    g += G(sl, 410, 240, 1, rot=5) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 40)])


STEPS = [
    "1. BORN IN THE SPILL, FROM THE GRIEF OF THE SNUFFED",
    "2. EATS THE KNOTS OF THE FALLEN",
    "3. GROWS STRONGER IN THE SHALLOWS",
    "4. KILLS A LAMENT (!!)",
    "5. SAVES ONE (1) KINDLE GIRL",
    "6. HAUNTS SLUICE SIX",
    "7. LIKES TINDER EAST (WHY?)",
    "8. EVADES THE VIGIL",
    "9. ???",
]


def _icon(i, x, y):
    k = i % 9
    g = ""
    if k == 0:
        g += chalk(f"M {x} {y} q 30 -30 50 0 q -10 40 -45 20 q -30 -30 5 -50", sw=3) + chalk(f"M {x + 6} {y - 10} q 12 -4 18 6", sw=2)
    elif k == 1:
        g += C(x + 25, y, 14, "none", stroke="#b48cff", sw=3) + C(x + 25, y, 4, "#b48cff") + chalk(f"M {x - 20} {y} l 20 0")
    elif k == 2:
        g += chalk(f"M {x} {y + 20} l 20 -10 l 20 -20 l 20 -20 M {x + 60} {y - 30} l -12 2 M {x + 60} {y - 30} l -2 12")
    elif k == 3:
        g += G(wail(.12), x + 30, y + 20, 1) + chalk(f"M {x} {y - 30} l 60 50 M {x + 60} {y - 30} l -60 50", col="#ff6a6a", sw=4)
    elif k == 4:
        g += P(f"M {x + 30} {y + 20} q -40 -20 -10 -40 q 20 -10 20 10 q 10 -20 30 -10 q 10 25 -40 40 Z", None, stroke="#ff9ab0", sw=3)
    elif k == 5:
        g += chalk(f"M {x} {y + 22} L {x} {y - 24} L {x + 50} {y - 24} L {x + 50} {y + 22}") + chalk(f"M {x + 25} {y - 24} L {x + 25} {y + 22}", op=.5)
    elif k == 6:
        g += E(x + 28, y + 4, 28, 14, "#c89a58", stroke="#e8d0a0", sw=2) + chalk(f"M {x + 12} {y} l 8 -4 M {x + 30} {y + 6} l 8 -4", col="#6a4a28")
    elif k == 7:
        g += P(f"M {x} {y} q 28 -26 56 0 q -28 26 -56 0 Z", None, stroke="#e8e0f0", sw=3) + C(x + 28, y, 7, "#e8e0f0") + chalk(f"M {x + 8} {y + 30} l 40 -60", col="#ff6a6a", sw=4)
    else:
        g += T(x + 10, y + 26, "?", 74, "#b48cff", weight="bold")
    return g


def _slate_page(h, idxs, seed, rot=0, otto=None, lit=None):
    g = mood_bg("dusk", h, seed=seed) + rglow(400, h * .5, 360, "#ffcf8a", .12)
    n = len(idxs)
    sh = min(h - 60, 140 * n + 70)
    sl = R(0, 0, 640, sh, "#1c1a24", rx=10, stroke="#6a5a4a", sw=8) + R(10, 10, 620, sh - 20, "#262430", rx=6)
    sl += T(30, 46, "THE NINE-STEP PLAN OF THE HUSH", 30, "#e8e0f0")
    for j, i in enumerate(idxs):
        y = 90 + j * 140
        txt = STEPS[i]
        words = txt.split(" ")
        l1, l2 = "", ""
        for wd in words:
            if len(l1) + len(wd) < 24:
                l1 += wd + " "
            else:
                l2 += wd + " "
        sl += T(30, y + 6, l1.strip(), 34, "#e8e0f0") + T(30, y + 42, l2.strip(), 34, "#e8e0f0")
        sl += _icon(i, 500, y + 20)
        sl += chalk(f"M 24 {y + 70} q 300 8 580 -4", col="#6a5a78", sw=1.5, op=.5)
    g += G(sl, 80, (h - sh) / 2, 1, rot=rot)
    return g


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    g = _slate_page(h, [0, 1, 2], 7, rot=-1.5)
    g += hd("otto", 710, h - 90, .75, dict(eyes="normal", mouth="smile", brow="soft", welling=True), GO, body=False)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(3, 78, 50), (56, 90, 36)])


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    g = _slate_page(h, [3, 4], 8, rot=2) + _kit.hand(150, h - 10, pose="open", side=1, s=1.6, ang=170, col="#e0cdbd", L=_kit.norm_lit(GO), arm=200, sleeve="#1e2433")
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P9
def p9():
    h = 620
    g = _slate_page(h, [5, 6], 9, rot=-2)
    s, z = shot_eyes("otto", 200, dict(eyes="wide", mouth="open", brow="worried", welling=True), GO)
    g += G(s, 0, h - 120, .55) if False else ""
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P10
def p10():
    h = 560
    g = _slate_page(h, [7], 10, rot=1)
    g += hd("otto", 640, 400, .9, dict(eyes="normal", mouth="o", brow="worried"), GO)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = _slate_page(h, [8], 11, rot=-1) + rglow(400, h * .5, 280, "#8a5cff", .25)
    g += hd("otto", 140, 520, .8, dict(eyes="wide", mouth="grit", brow="sharp", sweat=True), GO, rot=-6, body=False)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P12
def p12():
    h = 640
    fy = h * .72
    g = loc_dorm(W, h, seed=12, night=True) + dim(h, .4, "#0a0610")
    g += R(0, fy - 110, W, 150, "#3a3048", stroke="#0a0710", sw=3) + R(0, fy - 130, W, 30, "#6a5a78", stroke="#0a0710", sw=3)
    g += rglow(240, fy + 10, 300, "#ffb040", .4)
    g += hd("otto", 240, fy + 60, 1.0, dict(eyes="normal", mouth="smile", brow="soft", look=(0, -4)), GO, rot=-6, body=False)
    g += R(0, fy - 22, W, 12, "#1a1218") + R(0, fy - 130, W, 6, "#8a7a98", op=.3)
    g += hd("wren", 560, fy - 190, .8, dict(JH, eyes="half", look=(0, 4)), NI, rot=-12)
    g += R(480, fy - 130, 130, 8, "#0a0710", op=.0)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 2, 44), (54, 3, 42)])


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = loc_dorm(W, h, seed=13, night=True) + dim(h, .35, "#0a0610") + rglow(400, h * .5, 360, "#ffcf8a", .35)
    g += speed_lines(400, h * .5, W, h, n=40, r0=240, color="#ffe0a0", op=.25, seed=13)
    s, z = shot_close("otto", h, dict(eyes="closed", mouth="smile", brow="soft", blush=True, welling=True), GO, side=0, tilt=-4)
    g += s
    g += particles(0, 0, W, h, n=24, color="#ffe8a0", rmax=3, seed=13, op=.7) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 36), (3, 20, 40), (3, 33, 40)])


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = loc_dorm(W, h, seed=14, night=True) + dim(h, .5, "#050610")
    g += shrine(570, h * .42, 1.4, .0) + rglow(570, h * .42, 160, "#b8883a", .15)
    s, z = shot_back("otto", h, rim="#b48cff", x=260, s=1.7, cloth="#4a3a5a")
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(3, 2, 40)])


# ---------------------------------------------------------------- P15
def p15():
    h = 560
    g = mood_bg("dusk", h, seed=15) + R(0, 0, W, h, "#2a1c14", op=.5)
    g += shrine(520, 290, 3.2, .0) + rglow(520, 290, 300, "#8a5cff", .18)
    g += _kit.hand(40, 330, pose="open", side=1, s=2.8, ang=-90, col="#e0cdbd", L=_kit.norm_lit(NI), arm=200, sleeve="#1e2433")
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 4, 40)])


# ---------------------------------------------------------------- P16
def p16():
    h = 500
    g = loc_dorm(W, h, seed=16, night=True) + dim(h, .55, "#0a0618")
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", glow="#b48cff", look=(3, 0)), VI)
    g += s
    g += wisp(560, 420, 760, 470) + particles(480, 380, 300, 100, n=10, color="#b48cff", rmax=2.4, seed=16)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(4, 62, 30), (36, 80, 56)])


# ---------------------------------------------------------------- P17
def p17():
    h = 520
    g = mood_bg("dusk", h, seed=17) + R(0, 0, W, h, "#2a1c14", op=.5)
    g += shrine(400, 270, 3.0, .0) + rglow(400, 270, 280, "#ffd56b", .5)
    g += wisp(120, 150, 400, 270) + particles(150, 150, 300, 150, n=14, color="#cfaaff", rmax=2.6, seed=17)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 82, 70)])


# ---------------------------------------------------------------- P18
def p18():
    h = 680
    g = loc_dorm(W, h, seed=18, night=True) + dim(h, .35, "#0a0610") + rglow(300, h * .4, 320, "#ffcf8a", .12)
    s, z = shot_two("otto", "wren", h, dict(eyes="half", mouth="smile", brow="soft"), dict(JH, eyes="half"), NI, swap=False)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 40), (3, 16, 36), (52, 28, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = loc_dorm(W, h, seed=19, night=True) + dim(h, .5, "#050610")
    g += shrine(580, h * .42, 1.3, .12)
    fy = h * .72
    g += R(30, fy - 90, 330, 66, "#3a3048", stroke="#0a0710", sw=3) + R(30, fy - 112, 330, 28, "#6a5a78", rx=8, stroke="#0a0710", sw=3)
    g += hd("otto", 110, fy - 128, .55, dict(eyes="closed", mouth="smile", brow="soft"), NI, rot=-90, body=False)
    s, z = shot_back("wren", h, rim="#b48cff", x=400, s=1.5)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(3, 3, 44), (3, 14, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 560
    g = loc_sluice_gate(W, h, seed=20) + R(0, 0, W, h, "#04060e", op=.55)
    gy = h * .93
    g += speed_lines(210, gy - 80, W, h, n=36, r0=200, color="#b48cff", op=.35, seed=20)
    g += P(f"M 120 {gy - 60} L 420 {gy - 110}", stroke="#b48cff", sw=8, op=.5, flt="blur6")
    g += shadow(500, gy, 90) + G(hush(), 500, gy - 965 * .24, .24)
    g += rglow(400, h * .4, 300, "#8a5cff", .15) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 3, 38)])


# ---------------------------------------------------------------- P21
def p21():
    h = 640
    g = mood_bg("screen", h, seed=21) + rglow(400, h * .45, 380, "#4aa3ff", .18)
    g += hud(90, 150, 620, 320, ["NEXT LAMENT: ???", "CURRENT: Lv 41", "MONSTER FORM COST: +1%/min", "UNDERTOW: 68%"])
    g += R(100, 400, 600, 14, "#0a1c30", rx=4) + R(100, 400, 408, 14, "#8a5cff", rx=4) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 46), (3, 12, 46)])


# ---------------------------------------------------------------- P22
def p22():
    h = 480
    g = mood_bg("screen", h, seed=22) + rglow(400, h * .5, 340, "#4aa3ff", .15)
    g += hud(60, 100, 680, 220, ["ROUTE: 90-SECOND HUNTS.", "IN.  KILL.  GNAW.  OUT."], size=44)
    g += G(hush_mask(0, 0, .9), 400, 410, 1) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 44), (50, 2, 46)])


# ---------------------------------------------------------------- P23
def p23():
    h = 1200
    cw = h / 3
    g = ""
    marks = ["00:31", "00:58", "01:27"]
    for i in range(3):
        y0 = i * cw
        cell = loc_shallows(W, cw, seed=23 + i, horizon=.62) + R(0, 0, W, cw, "#0a0614", op=.35)
        gy = cw * .86
        if i == 0:
            cell += G(wail(.5), 240, gy, 1) + G(hush(), 560, gy - 965 * .36, .36) + P(f"M 380 {gy - 200} L 300 {gy - 140}", stroke="#b48cff", sw=6, op=.6, flt="blur4")
        elif i == 1:
            cell += G(wail(.4), 560, gy - 20, 1) + G(wail(.55), 200, gy, 1) + G(hush(), 380, gy - 965 * .42, .42)
            cell += speed_lines(380, gy - 200, W, cw, n=40, r0=120, color="#b48cff", op=.3, seed=24)
        else:
            cell += G(hush(), 300, gy - 965 * .5, .5) + knot(600, gy - 70, 22, "#9a6cff", seed=5) + rglow(600, gy - 70, 120, "#8a5cff", .5)
            cell += P(f"M 330 {gy - 260} C 420 {gy - 330} 540 {gy - 200} 590 {gy - 90}", stroke="#cfaaff", sw=7, op=.6, flt="blur4")
        cell += rglow(60, 80, 120, "#04101c", .8) + R(24, 24, 170, 56, "#04101c", op=.8, rx=6, stroke="#9ad8ff", sw=2) + T(40, 66, "TIMER " + marks[i], 34, "#9ad8ff")
        g += f'<g transform="translate(0,{y0:.0f})">' + cell + '</g>'
        if i:
            g += R(0, y0 - 3, W, 6, "#05030a")
    g += vignette(W, h, .5)
    return panel(h, g, zone="split", at=None)


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = loc_pale(W, h, seed=24, horizon=.74) + R(0, 0, W, h, "#04060e", op=.45)
    s, z = shot_bust("wren", h, dict(JH, eyes="half", mouth="open", sweat=True, look=(0, 4)), VI, side=1, s=1.5)
    g += s + rglow(260, h * .5, 220, "#ffffff", .12) + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(4, 4, 44)])


# ---------------------------------------------------------------- P25
def p25():
    h = 720
    g = loc_dorm(W, h, seed=25, night=False) + dim(h, .25, "#0a0610")
    sl = slate(0, 0, 640, 380, 0, "SIGHTINGS", 32)
    sl += T(30, 100, "#2  SLUICE SIX, 2ND BELL", 34, "#e8e0f0") + T(30, 150, "#3  FRINGE ROOFS", 34, "#e8e0f0")
    sl += T(30, 200, "#4  SLUICE SIX AGAIN!!", 34, "#ffb0b0")
    for k in range(3):
        sl += E(150 + k * 4, 100 + (k % 2) * 3, 124, 26, "none", stroke="#ff6a6a", sw=3, rot=0)
    sl += E(190, 200, 190, 30, "none", stroke="#ff6a6a", sw=4)
    sl += chalk("M 440 120 q 80 -30 120 30 q -40 60 -90 20", col="#ff6a6a", sw=3)
    g += G(sl, 80, 60, 1, rot=-1.5)
    s, z = shot_bust("otto", h, dict(eyes="wide", mouth="open", brow="worried", sweat=True), DU, side=1, s=1.4)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 66, 46), (3, 82, 46)])


# ---------------------------------------------------------------- P26
def p26():
    h = 700
    g = loc_dining_hall(W, h, seed=26, hy=.4) + dim(h, .15, "#1a0800")
    g += hd("dorian", 190, 470, 1.25, dict(eyes="half", mouth="frown", brow="angry"), FI)
    g += hd("otto", 600, 520, 1.1, dict(eyes="wide", mouth="open", brow="soft"), FI)
    g += hd("wren", 400, 600, .8, dict(JH, eyes="half", look=(0, 4)), FI)
    g += R(0, h - 70, W, 70, "#4a2e1c") + R(0, h - 72, W, 6, "#d8a870", op=.4)
    g += E(400, h - 52, 90, 16, "#d8d0c0", op=.9) + P(f"M 360 {h - 62} q 40 -26 80 0", "#c89a58", stroke="#2a1a10", sw=2)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 44), (50, 2, 46), (55, 14, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 640
    g = loc_dining_hall(W, h, seed=27, hy=.4) + dim(h, .4, "#1a0800")
    s, z = shot_close("dorian", h, dict(eyes="half", mouth="smirk", brow="sharp"), FI, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 10, 42), (52, 36, 42)])


# ---------------------------------------------------------------- P28
def p28():
    h = 600
    g = loc_dining_hall(W, h, seed=28, hy=.4) + dim(h, .45, "#1a0800")
    g += hd("wren", 560, 330, 1.35, dict(JH, eyes="half", mouth="flat", look=(0, 3)), FI)
    g += hd("dorian", 90, 540, .7, dict(eyes="half", mouth="frown", brow="angry"), FI, flip=True) if False else ""
    g += E(430, 480, 90, 18, "#d8d0c0", op=.9) + P("M 380 470 q 50 -34 100 0", "#c89a58", stroke="#2a1a10", sw=2)
    g += _kit.hand(340, h - 20, pose="hold", side=1, s=1.5, ang=170, col="#e0cdbd", L=_kit.norm_lit(FI), arm=200, sleeve="#5a5048")
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 6, 40), (3, 30, 40)])


# ---------------------------------------------------------------- P29
def p29():
    h = 680
    g = loc_bakery(W, h, seed=29) + dim(h, .08, "#ffd9a0")
    s, z = shot_two("maren", "wren", h, dict(eyes="normal", mouth="smile", brow="soft"), dict(JH, eyes="half"), DA, swap=False)
    g += s + particles(0, 0, W, h, n=24, color="#fff4d8", rmax=2, seed=29, op=.6) + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(3, 2, 40), (52, 3, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 480
    g = ""
    cw = W // 4
    for i in range(4):
        cell = loc_bakery(cw, h, seed=30 + i, dawn=(i != 2)) + R(0, 0, cw, h, "#1a0a00", op=.12 + .08 * i)
        cell += hd("maren", cw / 2, 220, .58, dict(eyes="normal", mouth="smile", brow="soft"), DA)
        cell += E(cw / 2, 396, 56, 14, "#e8d2a8", stroke="#2a1a0e", sw=2)
        cell += R(0, h - 56, cw, 56, "#5a3e28") + R(0, h - 58, cw, 5, "#e8d8b8", op=.6)
        cid = uid("cl")
        g += f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{cw}" height="{h}"/></clipPath></defs><g transform="translate({i * cw},0)" clip-path="url(#{cid})">{cell}</g>'
        if i:
            g += R(i * cw - 2, 0, 4, h, "#05030a")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = loc_bakery(W, h, seed=31) + dim(h, .2, "#ffd9a0")
    g += hd("maren", 560, h - 250, .85, dict(eyes="normal", mouth="smile", brow="soft"), DA)
    s, z = shot_bust("wren", h, dict(JH, eyes="normal", mouth="o", brow="worried", look=(3, 0)), DA, side=-1, s=1.5)
    g += s + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(52, 3, 40), (3, 3, 38)])


# ---------------------------------------------------------------- P32
def p32():
    h = 560
    g = loc_bakery(W, h, seed=32) + dim(h, .4, "#10080a")
    s, z = shot_close("wren", h, dict(JH, eyes="half", mouth="grit", brow="worried", look=(0, 4)), DU, side=1)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone=z, at=[(4, 8, 42)])


# ---------------------------------------------------------------- P33
def p33():
    h = 900
    g = loc_tinder_market(W, h, seed=33, wet=True) + dim(h, .45, "#14082a") + rglow(400, h * .4, 380, "#8a5cff", .15)
    gy = h * .62
    g += shadow(560, gy + 30, 40) + F("maren", "x_citizen_f", 560, gy + 30, .22, VI) if False else ""
    g += hd("maren", 600, 330, .5, dict(eyes="normal", mouth="smile", brow="soft"), VI)
    s, z = shot_back("wren", h, rim="#b48cff", x=300, s=1.9)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="split", at=None)


# ---------------------------------------------------------------- P34
def p34():
    h = 620
    g = loc_war_room(W, h, seed=34)
    gy = h * .84
    g += F("iona", "iona", 400, gy - 40, .38, DU)
    g += F("hask", "hask", 150, gy, .4, DU)
    g += F("solenne", "solenne", 700, gy + 10, .42, DU)
    g += repeat(_ck.fig("x_vigil", "x_vigil", 0, 0, 1, None, rim="#9a7bff", lit=DU), []) if False else ""
    g += F("x_vigil", "x_vigil", 270, gy - 70, .3, DU) + F("x_vigil", "x_vigil", 540, gy - 70, .3, DU, flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 44), (3, 12, 30)])


# ---------------------------------------------------------------- P35
def p35():
    h = 680
    g = loc_war_room(W, h, seed=35) + dim(h, .3, "#0a0610")
    s, z = shot_bust("iona", h, dict(eyes="normal", mouth="flat", brow="sharp", look=(2, 3)), DU, side=-1, s=1.55)
    g += s
    g += hd("x_vigil", 650, h - 220, .8, dict(eyes="wide", mouth="o", brow="worried"), DU)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 44), (3, 3, 40), (52, 22, 40)])


# ---------------------------------------------------------------- P36
def p36():
    h = 640
    g = loc_war_room(W, h, seed=36) + dim(h, .35, "#0a0610")
    s, z = shot_two("hask", "iona", h, dict(eyes="half", mouth="flat", brow="flat"), dict(eyes="normal", mouth="frown", brow="angry"), DU, swap=False)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 44), (3, 3, 40), (52, 22, 40)])


# ---------------------------------------------------------------- P37
def p37():
    h = 560
    g = loc_war_room(W, h, seed=37) + dim(h, .5, "#0a0610")
    s, z = shot_close("iona", h, dict(eyes="half", mouth="frown", brow="angry"), DU, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(4, 8, 44)])


# ---------------------------------------------------------------- P38
def p38():
    h = 680
    g = loc_war_room(W, h, seed=38) + dim(h, .3, "#0a0610")
    gy = h * .94
    g += F("iona", "iona", 220, gy, .6, DU, flip=False) + F("solenne", "solenne", 600, gy, .6, DU, flip=True)
    g += F("x_vigil", "x_vigil", 420, gy - 150, .3, DU)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 2, 40), (52, 3, 40), (3, 14, 44)])


# ---------------------------------------------------------------- P39
def p39():
    h = 700
    g = loc_war_room(W, h, seed=39) + dim(h, .35, "#0a0610")
    s, z = shot_hero("solenne", "solenne", h, dict(eyes="normal", mouth="flat", brow="flat"), DU, x=470)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 6, 40)])


# ---------------------------------------------------------------- P40
def p40():
    h = 640
    g = loc_war_room(W, h, seed=40) + dim(h, .5, "#050410")
    gy = h * .9
    g += F("iona", "iona", 250, gy, .5, DU) + F("solenne", "solenne", 580, gy, .5, DU, flip=True)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(3, 2, 42), (54, 2, 40)])


# ---------------------------------------------------------------- P41
def p41():
    h = 500
    g = mood_bg("dusk", h, seed=41) + R(0, 0, W, h, "#cdbf9c", op=.0)
    g += R(0, 0, W, h, "#cdbf9c", op=.75) + R(0, 0, W, h, "#000", op=.35)
    rnd = random.Random(41)
    for i in range(10):
        a, b = rnd.uniform(60, 740), rnd.uniform(40, 460)
        g += C(a, b, 9, "#c01e2a", stroke="#3a0a10", sw=2)
    g += P("M 40 280 Q 400 340 760 260", stroke="#4a6a8a", sw=14, op=.5)
    g += G(paper(0, 0, 160, 200, 0, "#e8e0cc") + hush_mask(0, 0, 1.0, glow=False), 540, 250, 1, rot=5)
    g += _kit.hand(200, h + 120, pose="open", side=1, s=2.8, ang=172, col="#b8883a", L=_kit.norm_lit(DU), glove=False, arm=200, sleeve="#7a1a1a")
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P42
def p42():
    h = 480
    g = loc_war_room(W, h, seed=42) + dim(h, .5, "#050410")
    s, z = shot_eyes("solenne", h, dict(eyes="normal", mouth="flat", look=(3, 2)), DU)
    g += s + G(paper(0, 0, 130, 160, 0, "#e8e0cc") + hush_mask(0, 0, .8, glow=False), 690, 340, 1, rot=6) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(4, 70, 60)])


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = loc_war_room(W, h, seed=43) + dim(h, .45, "#0a0610")
    s, z = shot_bust("iona", h, dict(eyes="half", mouth="frown", brow="worried", look=(-2, 2)), DU, side=1, s=1.6)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(4, 6, 44)])


# ---------------------------------------------------------------- P44
def p44():
    h = 600
    g = loc_war_room(W, h, seed=44) + dim(h, .35, "#0a0610")
    gy = h * .95
    g += F("iona", "iona", 190, gy, .52, DU) + F("solenne", "solenne", 620, gy, .52, DU, flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 3, 40), (52, 3, 40), (30, 14, 36)])


# ---------------------------------------------------------------- P45
def p45():
    h = 640
    g = loc_war_room(W, h, seed=45) + dim(h, .45, "#0a0610")
    s, z = shot_bust("solenne", h, dict(eyes="half", mouth="flat", brow="flat", look=(-3, 2)), DU, side=-1, s=1.5)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(52, 5, 40), (52, 20, 40), (52, 36, 36)])


# ---------------------------------------------------------------- P46
def p46():
    h = 520
    g = loc_war_room(W, h, seed=46) + dim(h, .5, "#050410")
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="sharp"), DU, side=0)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(60, 4, 36)])


# ---------------------------------------------------------------- P47
def p47():
    h = 680
    g = loc_war_room(W, h, seed=47) + dim(h, .35, "#0a0610")
    s, z = shot_two("iona", "solenne", h, dict(eyes="normal", mouth="flat", brow="sharp"), dict(eyes="half", mouth="flat", brow="flat"), DU, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 3, 40), (52, 3, 42), (52, 18, 42)])


# ---------------------------------------------------------------- P48
def p48():
    h = 720
    g = loc_dorm(W, h, seed=48, night=True) + dim(h, .5, "#050610")
    g += bottle_lantern(640, h * .88, 1.7, 0, True) + G(crumb(1.5, False, "worried"), 640, h * .78, 1) + rglow(640, h * .72, 200, "#ffd56b", .3)
    s, z = shot_bust("wren", h, dict(JH, eyes="wide", mouth="o", brow="worried", sweat=True, look=(2, 0)), NI, side=-1, s=1.55)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 3, 40), (3, 3, 40), (3, 20, 40)])
