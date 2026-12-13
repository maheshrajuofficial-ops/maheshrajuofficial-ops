"""Chapter 13: The Grading Trials. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast import kit as _kit

JH = dict(hl=False, mouth="flat")
VI, RA, FI, NI, MO = light_for("violet"), light_for("rain"), light_for("fire"), light_for("night"), light_for("screen")
GO, DA, DU, CO = light_for("warm"), light_for("dawn"), light_for("dusk"), light_for("white")
SEV = dict(RA, rim="#e8eeff")
WARM = dict(GOLD, rim="#ffc070")


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


_CANON = {"wren": (dict(JH, eyes="half"), "WARM"), "otto": (dict(eyes="wide", mouth="open", brow="worried"), "WARM"),
          "dorian": (dict(eyes="normal", mouth="grit", brow="worried"), "FI"), "severin": (dict(eyes="normal", mouth="flat", hl=False), "SEV"),
          "x_student_m": (dict(eyes="wide", mouth="open"), "WARM"), "x_student_f": (dict(eyes="wide", mouth="tiny", brow="worried"), "WARM"),
          "x_student_lantern": (dict(eyes="wide", mouth="grit", brow="angry"), "FI")}


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    """Figure with one canonical look per character, so each is stored once per page (keeps the page small)."""
    if key in _CANON:
        expr, ln = _CANON[key]
        lit = globals()[ln]
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .14, "#000", op=op, flt="blur6")


def clipg(x, y, w, h, content):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def hud(x, y, w, h, lines, col="#9ad8ff", size=30):
    g = R(x, y, w, h, "#04101c", op=.8, stroke=col, sw=3, rx=6) + R(x + 8, y + 8, w - 16, h - 16, "none", stroke=col, sw=1, op=.4)
    for i, ln in enumerate(lines):
        g += T(x + 24, y + 12 + size + i * (size + 8), ln, size, col if i else "#ffffff", font="VT323")
    return g + rglow(x + w / 2, y + h / 2, w * .7, col, .15)


def paper(x, y, w, h, rot=0, col="#d8cfb4"):
    g = R(-w / 2 + 5, -h / 2 + 6, w, h, "#000", op=.45, flt="blur6") + R(-w / 2, -h / 2, w, h, col, stroke="#2a2018", sw=2)
    return G(g, x, y, 1, rot=rot)


def bread(x, y, s=1, rot=0):
    g = E(0, 0, 34, 20, "#c88a48", stroke="#5a3410", sw=2.5) + E(-6, -6, 22, 9, "#e8b070", op=.7)
    g += P("M -14 -8 q 6 6 0 14 M 2 -12 q 6 8 0 18 M 16 -8 q 5 6 0 14", stroke="#7a4a1c", sw=2, op=.7)
    return G(g, x, y, s, rot=rot)


def crowd(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def lantern(x, y, s=1, glow=.5):
    g = rglow(x, y + 20 * s, 150 * s, "#ffb040", glow) + R(x - 9 * s, y - 14 * s, 18 * s, 6 * s, "#b8863a")
    g += R(x - 14 * s, y - 8 * s, 28 * s, 42 * s, "#ffd98a", stroke="#b8863a", sw=3 * s) + R(x - 16 * s, y + 34 * s, 32 * s, 6 * s, "#b8863a")
    return g


def board(x, y, w, h, title, lines, rot=0, size=26, col="#e8d8a0"):
    g = R(0, 0, w, h, "#1c1a24", rx=8, stroke="#6a5a4a", sw=8) + R(10, 10, w - 20, h - 20, "#262430", rx=4)
    g += T(w / 2, 24 + size, title, size, "#ffd56b", font="VT323", anchor="middle")
    for i, ln in enumerate(lines):
        g += T(28, 34 + size * 2 + i * (size + 6), ln, size - 2, col, font="VT323")
    return G(g, x, y, 1, rot=rot)


# ---------------------------------------------------------------- P1
def p1():
    h = 1150
    g = loc_festival_canyon(W, h, seed=1)
    g += mist(-100, h * .72, W + 200, 160, n=7, color="#f0d0c0", op=.18, seed=3)
    g += particles(0, 0, W, h * .6, n=30, color="#ffd56b", rmax=2.4, seed=2)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 38), (4, 11, 50)])


# ---------------------------------------------------------------- P2
def p2():
    h = 680
    g = loc_festival_canyon(W, h, seed=2) + dim(h, .35, "#1a0c14")
    g += R(180, h * .72, 440, 14, "#4a3220", stroke="#14101c", sw=3) + R(200, h * .72, 14, h * .28, "#3a2616") + R(586, h * .72, 14, h * .28, "#3a2616")
    g += shadow(400, h * .72, 90)
    g += F("x_elder", "x_elder", 400, h * .72 + 4, .5, WARM, dict(mouth="open", eyes="normal"))
    g += G(R(-40, -22, 80, 44, "#e8c860", stroke="#6a4a18", sw=3, rx=4) + R(-34, -14, 68, 4, "#8a6a28", op=.6) + R(-34, -4, 56, 4, "#8a6a28", op=.6), 470, h * .72 - 150, 1, rot=-12)
    g += crowd([(60, h * 1.0, .85), (170, h * 1.02, .8), (640, h * 1.0, .85), (740, h * 1.02, .8), (110, h * 1.06, .95, True), (700, h * 1.06, .95, True)])
    g += vignette(W, h, .6)
    return panel(h, g, zone="split", at=[(4, 3, 50), (50, 74, 44)])


# ---------------------------------------------------------------- P3
def p3():
    h = 600
    g = loc_festival_canyon(W, h, seed=3) + dim(h, .45, "#1a0c14")
    g += crowd([(80, h * 1.02, .9), (720, h * 1.02, .95, True), (180, h * 1.05, 1.0)], "#0c0812")
    s, z = shot_close("wren", h, dict(JH, eyes="half", look=(2, 2)), WARM, side=-1)
    g += s + bread(560, h * .6, 2.0, -14)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 5, 46), (48, 30, 46)])


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = loc_corridor(W, h, seed=4) + dim(h, .15)
    g += board(150, 70, 500, 400, "TRIALS ENTRANTS - FIRST YEAR",
               ["VESPER, ANSEL", "HOLLIS, MARGO", "ASHGRAVE, DORIAN", "PELL, NORA", "...", "CALLOWAY, WREN"], size=28)
    g += R(160, 400, 480, 4, "#ffd56b", op=.0) + R(176, 424, 150, 6, "#ff6a5a", op=.7)
    g += crowd([(60, h * 1.0, .9), (130, h * 1.04, 1.0), (700, h * 1.0, .9), (640, h * 1.04, 1.0), (30, h * 1.1, 1.1, True)], "#0e0a14")
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = loc_corridor(W, h, seed=5) + dim(h, .3, "#14081c")
    s, z = shot_two("otto", "wren", h, dict(eyes="normal", mouth="open", brow="soft"), dict(JH, eyes="half"), DU, swap=False)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 24), (60, 3, 34), (4, 16, 50), (50, 28, 44)])


# ---------------------------------------------------------------- P6
def p6():
    h = 560
    g = vgrad(W, h, [(0, "#1c1a24"), (1, "#0a0810")]) + R(0, 0, W, h, "#262430")
    g += rglow(400, 250, 420, "#ffe0b0", .15)
    g += R(60, 60, 680, 250, "#d8cfb4", stroke="#2a2018", sw=4)
    g += T(100, 120, "CALLOWAY, WREN", 40, "#2a2018", font="VT323")
    g += P("M 100 140 L 700 140", stroke="#8a7a58", sw=2)
    g += T(100, 200, "Withdrawal after posting constitutes", 36, "#3a2a1c", font="VT323")
    g += T(100, 244, "desertion. Penalty: expulsion.", 36, "#8a1c24", font="VT323")
    g += P("M 100 252 L 600 252", stroke="#8a1c24", sw=3, op=.6)
    g += vignette(W, h, .7)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 600
    g = loc_corridor(W, h, seed=7) + dim(h, .35, "#14081c")
    s, z = shot_bust("wren", h, dict(JH, eyes="half", mouth="flat"), DU, side=-1, s=1.6)
    g += s
    g += hd("otto", 600, 150, 1.05, dict(eyes="wide", mouth="open", brow="soft"), DU)
    g += P("M 540 90 l -16 -10 M 560 70 l -6 -20 M 640 70 l 8 -20 M 690 100 l 18 -8", stroke="#ffd56b", sw=3, op=.7)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(40, 56, 50), (4, 76, 36)])


# ---------------------------------------------------------------- P8
def p8():
    h = 520
    g = mood_bg("screen", h, seed=8) + dim(h, .2)
    s, z = shot_eyes("wren", h, dict(JH, eyes="half", look=(0, 1)), MO)
    g += s
    g += hud(130, 270, 540, 150, ["OBJECTIVE:", "LOSE EARLY. LOSE AVERAGE. LOSE UNREMARKABLY."], size=30)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 46), (4, 14, 46)])


# ---------------------------------------------------------------- P9
def p9():
    h = 620
    g = loc_amphitheater(W, h, seed=9)
    g += vignette(W, h, .45)
    return panel(h, g, zone="bottom", at=[(4, 88, 36)])


# ---------------------------------------------------------------- P10
def p10():
    h = 760
    g = vgrad(W, h, [(0, "#d8d8e4"), (1, "#8a8a9c")]) + R(0, 0, W, h, "#1a1a2a", op=.55)
    for k in range(7):
        g += R(-20 + k * 130, 0, 70, h, "#e8e4ee", op=.5, stroke="#8a7a50", sw=3)
        g += R(-20 + k * 130, 0, 70, 30, "#d8a840", op=.8)
    g += R(150, 0, 500, 120, "#e8e4ee", stroke="#8a7a50", sw=4) + R(150, 100, 500, 14, "#d8a840")
    g += rglow(400, 360, 360, "#e8eeff", .3)
    g += hd("severin", 400, 380, 1.45, dict(eyes="normal", mouth="flat", brow="flat", hl=False), dict(RA, rim="#e8eeff"))
    g += R(0, 0, W, h, "#0a0814", op=.25) + vignette(W, h, .7)
    return panel(h, g, zone="bottom", at=[(8, 88, 70)])


def plank(x, y, w, s=1, col="#5a4028"):
    return R(x, y, w, 12 * s, col, stroke="#1a1008", sw=2) + R(x + 3, y + 2, w - 6, 3 * s, "#8a6a44", op=.5)


def falling(places, col="#120a14", hh=200):
    """places: (x, y, scale, rot) silhouettes tumbling."""
    sil = human_silhouette(hh, col)
    return "".join(G(sil, x, y, s, rot=r) for x, y, s, r in places)


# ---------------------------------------------------------------- P11
def p11():
    h = 620
    g = loc_amphitheater(W, h, seed=11) + dim(h, .5, "#0a0614")
    s, z = shot_close("wren", h, dict(JH, eyes="half", look=(3, -5)), DU, side=1, tilt=4)
    g += s
    g += G(hd("severin", 0, 0, .3, dict(eyes="normal", mouth="flat", brow="flat", hl=False), dict(RA, rim="#e8eeff")), 200, 110)
    g += vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(3, 6, 40), (3, 30, 40), (3, 56, 36), (3, 76, 20)])


# ---------------------------------------------------------------- P12
def p12():
    h = 560
    g = loc_gauntlet(W, h, seed=12)
    g += R(0, h * .74, W, 8, "#ffd56b", op=.5)
    places = [(60 + i * 24, h * .93 + (i % 3) * 8, .26 + (i % 3) * .02) for i in range(30)]
    g += crowd(places, "#0e0610", 300)
    g += R(300, h * .42, 200, 8, "#e8e4ee") + G(hd("x_instructor", 0, 0, .28, dict(mouth="open"), WARM), 400, h * .36)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 50), None])


# ---------------------------------------------------------------- P13
def p13():
    h = 640
    g = loc_gauntlet(W, h, seed=13) + dim(h, .15, "#2a1010")
    g += crowd([(700 + i * 12, h * .78 + i * 3, .2) for i in range(6)] + [(560 + i * 20, h * .8, .22, True) for i in range(5)], "#0e0610", 300)
    s, z = shot_wide("wren", "wren", h, dict(JH, eyes="half", look=(3, 0)), WARM, x=300, s=.5, ground=h * .96)
    g += s + bread(300 + 60, h * .96 - 300, .7, 20)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 600
    g = loc_gauntlet(W, h, seed=14) + dim(h, .1, "#2a1010")
    g += falling([(330, h * .5, .9, -50), (480, h * .55, .9, 40)], "#150a14", 260)
    g += P(f"M 0 {h * .42:.0f} Q 400 {h * .5:.0f} 800 {h * .42:.0f}", stroke="#2a1a10", sw=12)
    g += P("M 300 330 L 340 300 M 460 330 L 430 300", stroke="#ffd56b", sw=4, op=.6)
    g += speed_lines(400, h * .5, W, h, n=40, r0=200, color="#ffd0a0", op=.3, seed=14)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 600
    g = loc_gauntlet(W, h, seed=15) + dim(h, .35, "#1a0a10")
    g += "".join(plank(x, h * .84, 120) for x in (30, 160, 290, 420, 550, 680))
    g += R(0, h * .84 + 12, W, 20, "#14101c", op=.5)
    for x in (160, 550):
        g += P(f"M {x + 10} {h * .84 + 6:.0f} l 100 0", stroke="#ffd56b", sw=2, op=.0)
    s, z = shot_hero("wren", "wren", h, dict(JH, eyes="half", look=(0, 5)), WARM, x=330)
    g = g + s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 5, 48)])


# ---------------------------------------------------------------- P16
def p16():
    h = 600
    g = loc_gauntlet(W, h, seed=16) + dim(h, .2, "#1a0a10")
    g += "".join(plank(x, h * .55, 120) for x in (30, 160, 290, 420, 550, 680) if x not in (160, 420, 550))
    g += falling([(220, h * .7, .7, 70), (350, h * .8, .6, -80), (470, h * .72, .66, 110), (580, h * .84, .6, 40), (190, h * .88, .5, -30), (640, h * .74, .55, 150)], "#120a14", 200)
    g += F("x_student_m", "x_student_m", 90, h * .55, .38, WARM, dict(eyes="wide", mouth="open"))
    g += speed_lines(400, h * .6, W, h, n=36, r0=260, color="#ffd0a0", op=.22, seed=16)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_gauntlet(W, h, seed=17) + R(0, 0, W, h, "#ff5a10", op=.12)
    for fx in (150, 300, 450, 600, 730):
        g += rglow(fx, h * .6, 110, "#ff7a1a", .4)
        g += P(f"M {fx - 16} {h * .8} Q {fx - 28} {h * .6} {fx} {h * .45} Q {fx + 28} {h * .6} {fx + 16} {h * .8} Z", "#ff8a2a", op=.9, flt="glow") + P(f"M {fx - 7} {h * .8} Q {fx - 10} {h * .65} {fx} {h * .55} Q {fx + 10} {h * .65} {fx + 7} {h * .8} Z", "#fff0a0")
    g += crowd([(90, h * .98, .55), (230, h * .98, .55), (380, h * .98, .55, True), (520, h * .98, .55), (660, h * .98, .55, True)], "#0e0610", 400)
    g += back_head("wren", rim="#ffb35a", cloth="#2a2a3a") if False else ""
    s, z = shot_back("wren", h, rim="#ffb35a", x=130, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(48, 4, 48), (48, 18, 48)])


# ---------------------------------------------------------------- P18
def p18():
    h = 680
    g = loc_gauntlet(W, h, seed=18) + R(0, 0, W, h, "#ff5a10", op=.15)
    fy = h * .94
    jx = 560
    g += P(f"M {jx - 60} {fy} Q {jx - 90} {fy - 250} {jx - 40} {fy - 420} Q {jx + 20} {fy - 250} {jx} {fy} Z", "#ff8a2a", op=.9, flt="glow") + rglow(jx - 40, fy - 200, 180, "#ff7a1a", .5)
    g += shadow(400, fy, 90) + F("wren", "wren", 400, fy, .6, FI, dict(JH, eyes="half", look=(3, 0)))
    g += falling([(90, h * .8, .6, 80), (200, h * .88, .5, -100)], "#150a14", 200)
    g += F("x_student_m", "x_student_m", 110, h * .6, .4, FI, dict(eyes="wide", mouth="open", sweat=True), flip=True)
    g += particles(0, 0, W, h, n=24, color="#ffb35a", rmax=2.5, seed=18)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None, (4, 4, 30), (50, 4, 44)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = loc_gauntlet(W, h, seed=19) + R(0, 0, W, h, "#5a2aff", op=.12)
    m = murmur(1.0, 1)
    g += repeat(m, [(120, h * .6, .5), (240, h * .72, .6), (400, h * .8, .7, True), (560, h * .7, .6), (690, h * .62, .5, True), (320, h * .64, .45), (500, h * .6, .4)])
    g += crowd([(70, h * .98, .55), (730, h * .98, .55, True)], "#0e0610", 400)
    g += particles(0, 0, W, h, n=22, color="#b48cff", rmax=2.5, seed=19)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 4, 46), (4, 82, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 700
    g = vgrad(W, h, [(0, "#0d0618"), (.55, "#24113e"), (1, "#08040f")]) + rglow(400, h * .5, 400, "#8a5cff", .25)
    g += R(0, h * .88, W, h * .12, "#14101c")
    m = murmur(1.0, 1)
    g += repeat(m, [(90, h * .94, .8), (700, h * .94, .85, True), (200, h * .9, .55), (610, h * .9, .55, True)])
    g += F("wren", "wren", 400, h * .94, .62, VI, dict(JH, eyes="half", look=(4, 2)))
    g += repeat(m, [(500, h * .97, .42, True)])
    g += particles(0, 0, W, h, n=26, color="#c9a5ff", rmax=2.4, seed=20)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 46), (4, 15, 46)])


# ---------------------------------------------------------------- P21
def p21():
    h = 560
    g = loc_gauntlet(W, h, seed=21) + R(0, 0, W, h, "#3a1aaa", op=.15)
    g += R(0, h * .75, W, h * .25, "#1a1018") + mud_splash(520, h * .8, 150, seed=3)
    g += falling([(520, h * .74, .6, 30), (610, h * .82, .55, -20), (440, h * .85, .5, 60)], "#0a060c", 220)
    g += repeat(murmur(1.0, 1), [(180, h * .88, .65), (290, h * .78, .55), (60, h * .8, .5)])
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(48, 4, 40)])


# ---------------------------------------------------------------- P22
def p22():
    h = 600
    g = loc_ring(W, h, seed=22, horizon=.5) + dim(h, .2, "#1a0a10")
    fy = h * .94
    g += R(0, fy - 130, W, 8, "#ffffff", op=.85) + R(0, fy - 130, W, 3, "#ff6a5a", op=.9)
    g += P(f"M 100 {fy - 130} L 100 {fy - 260} M 700 {fy - 130} L 700 {fy - 260} M 100 {fy - 250} Q 400 {fy - 300} 700 {fy - 250}", stroke="#ffd56b", sw=5)
    g += shadow(380, fy, 80)
    g += F("wren", "wren", 380, fy, .55, WARM, dict(JH, eyes="half", look=(3, 0)))
    g += bread(420, fy - 380, .5, 30)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 6, 30)])


def results_lines(y, rows):
    return "".join(T(80, y + i * 46, r, 36, c, font="VT323") for i, (r, c) in enumerate(rows))


# ---------------------------------------------------------------- P23
def p23():
    h = 600
    g = loc_atrium(W, h, seed=23) + dim(h, .25)
    g += R(120, 60, 560, 360, "#14121c", stroke="#6a5a4a", sw=10) + R(132, 72, 536, 336, "#1c1a26")
    g += T(400, 130, "CALLOWAY, WREN", 44, "#ffd56b", font="VT323", anchor="middle")
    g += T(400, 190, "41st of 120 - ADVANCES", 40, "#9ae8a8", font="VT323", anchor="middle")
    g += P("M 160 230 L 640 230", stroke="#6a5a4a", sw=2)
    g += T(400, 290, "Finishers: 48", 34, "#e8e0f0", font="VT323", anchor="middle")
    g += T(400, 340, "Eliminated by hazards: 72", 34, "#ff8a7a", font="VT323", anchor="middle")
    g += rglow(400, 240, 380, "#ffd56b", .15)
    g += crowd([(60, h * 1.0, .8), (150, h * 1.04, .9), (700, h * 1.0, .8), (630, h * 1.04, .9)], "#0e0a14", 300)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P24
def p24():
    h = 600
    g = loc_atrium(W, h, seed=24) + dim(h, .45)
    g += R(560, 60, 300, 260, "#14121c", stroke="#6a5a4a", sw=8) + T(710, 140, "41st", 60, "#ffd56b", font="VT323", anchor="middle", op=.8)
    s, z = shot_close("wren", h, dict(JH, eyes="normal", look=(4, -2), brow="flat"), DU, side=-1, tilt=-3)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 40, 44), (52, 62, 44)])


# ---------------------------------------------------------------- P25
def p25():
    h = 640
    g = loc_keep_field(W, h, seed=25, night=True) + dim(h, .15, "#04061a")
    fy = h * .8
    tw = F("x_student_f", "x_student_f", 0, 0, 1, NI, dict(eyes="wide", mouth="tiny", brow="worried", sweat=True))
    g += repeat(tw, [(250, fy, .42), (340, fy + 6, .42)])
    g += F("otto", "otto", 520, fy + 8, .46, NI, dict(eyes="wide", mouth="open", brow="worried"))
    g += F("wren", "wren", 650, fy + 30, .46, NI, dict(JH, eyes="half"))
    g += R(70, fy - 20, 8, 60, "#1a1008")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (4, 14, 30), (60, 14, 30), (4, 26, 44)])


# ---------------------------------------------------------------- P26
def p26():
    h = 600
    g = loc_keep_field(W, h, seed=26, ditch=False) + dim(h, .2, "#1a0a10")
    fy = h * .86
    st = F("x_student_lantern", "x_student_lantern", 0, 0, 1, FI, dict(eyes="normal", mouth="smirk", brow="sharp"))
    g += repeat(st, [(230, fy - 40, .36), (330, fy, .4), (450, fy - 30, .36, True), (560, fy + 10, .42, True)])
    g += lantern(400, fy - 400, .8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 56)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = loc_keep_field(W, h, seed=27) + dim(h, .2, "#14081c")
    g += shadow(150, h * .8, 60)
    g += F("wren", "wren", 150, h * .82, .4, WARM, dict(JH, eyes="half"))
    g += F("otto", "otto", 420, h * .9, .5, WARM, dict(eyes="wide", mouth="open", brow="worried"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(40, 4, 52), (40, 22, 52), (40, 40, 52)])


# ---------------------------------------------------------------- P28
def p28():
    h = 600
    g = loc_keep_field(W, h, seed=28, ditch=False) + dim(h, .45, "#1a0a10")
    s, z = shot_bust("x_student_lantern", h, dict(eyes="normal", mouth="smirk", brow="sharp", look=(4, 0)), FI, side=-1, s=1.7)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(46, 10, 48)])


# ---------------------------------------------------------------- P29
def p29():
    h = 680
    g = loc_keep_field(W, h, seed=29) + R(0, 0, W, h, "#ff5a10", op=.1)
    st = F("x_student_lantern", "x_student_lantern", 0, 0, 1, FI, dict(eyes="wide", mouth="grit", brow="angry"))
    g += repeat(st, [(560, h * .66, .42), (500, h * .74, .5), (610, h * .82, .6), (400, h * .9, .6, True)])
    g += shadow(110, h * .78, 40) + F("wren", "wren", 110, h * .8, .3, WARM, dict(JH, eyes="half"))
    g += speed_lines(120, h * .6, W, h, n=70, r0=300, color="#ffd0a0", op=.3, seed=29)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, (4, 5, 44), (4, 17, 44)])


# ---------------------------------------------------------------- P30
def p30():
    h = 480
    g = loc_keep_field(W, h, seed=30) + dim(h, .3, "#14081c")
    fy = h * .94
    g += shadow(420, fy, 80)
    g += F("wren", "wren", 330, fy, .5, WARM, dict(JH, eyes="half", look=(3, 0)))
    g += G(F("wren", "wren", 0, 0, .5, WARM, dict(JH, eyes="half")), 420, fy, 1, op=.3)
    g += F("wren", "wren", 500, fy, .5, WARM, dict(JH, eyes="half", look=(-3, 0)))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(60, 6, 30)])


# ---------------------------------------------------------------- P31
def p31():
    h = 600
    g = loc_keep_field(W, h, seed=31) + dim(h, .15, "#14081c")
    g += mud_splash(400, h * .8, 260, seed=5)
    g += falling([(250, h * .74, .6, 60), (360, h * .8, .6, -70), (470, h * .72, .6, 110), (570, h * .82, .55, 30)], "#2e1c38", 220)
    g += lantern(430, h * .15, 1.0)
    g += speed_lines(400, h * .6, W, h, n=50, r0=260, color="#ffd0a0", op=.22, seed=31)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P32
def p32():
    h = 560
    g = loc_keep_field(W, h, seed=32, ditch=False) + dim(h, .35, "#14081c")
    s, z = shot_close("otto", h, dict(eyes="wide", mouth="o", brow="soft", look=(0, -3)), WARM, side=1)
    g += s + lantern(240, h * .5, 2.2, .6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 6, 34), (3, 70, 34)])


# ---------------------------------------------------------------- P33
def p33():
    h = 520
    g = loc_keep_field(W, h, seed=33) + dim(h, .2, "#14081c")
    g += mud_splash(400, h * .84, 280, seed=6)
    st = hd("x_student_lantern", 0, 0, .5, dict(eyes="wide", mouth="open", brow="worried", wet=True), FI)
    g += clipg(0, h * .6, W, h * .26, repeat(st, [(250, h * .78), (370, h * .8), (500, h * .78), (620, h * .8)]))
    g += R(0, h * .84, W, h * .16, "#1a1008", op=.8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P34
def p34():
    h = 700
    g = loc_keep_field(W, h, seed=34, night=True) + dim(h, .1, "#04061a") + rglow(400, h * .3, 260, "#ffcf7a", .3)
    fy = h * .84
    tw = F("x_student_f", "x_student_f", 0, 0, 1, GO, dict(eyes="closed", mouth="smile", brow="soft"))
    g += repeat(tw, [(150, fy, .42), (225, fy + 4, .42, True)])
    g += F("otto", "otto", 460, fy, .44, GO, dict(eyes="closed", mouth="open", brow="soft", tears=True))
    g += lantern(445, 120, 1.1, .7)
    g += F("wren", "wren", 680, fy + 40, .4, GO, dict(JH, eyes="half"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 38), (52, 3, 44), (52, 14, 44)])


# ---------------------------------------------------------------- P35
def p35():
    h = 600
    g = vgrad(W, h, [(0, "#2a1e3a"), (.5, "#6a4a5a"), (1, "#d8a080")]) + rglow(400, 100, 400, "#ffe0c0", .3)
    pg = R(-300, -240, 600, 480, "#e0d4b8", stroke="#2a2018", sw=3)
    pg += T(0, -190, "THE LANTHORN HERALD", 34, "#2a2018", font="VT323", anchor="middle")
    pg += T(0, -148, "THE LUCKIEST BOY IN LANTHORN", 30, "#7a1c24", font="VT323", anchor="middle")
    pg += T(0, -112, "NULL 'FLUKE' ADVANCES AGAIN", 24, "#2a2018", font="VT323", anchor="middle")
    pg += R(-200, -90, 150, 190, "#b8a880", stroke="#2a2018", sw=2)
    pg += clipg(-200, -90, 150, 190, hd("wren", -125, 40, .5, dict(JH, eyes="half"), light_for("sepia")) + R(-200, -90, 150, 190, "#c8a870", op=.35)) + bread(-60, 60, .5, 10)
    for i in range(8):
        pg += P(f"M -30 {-80 + i * 24} L 260 {-80 + i * 24}", stroke="#5a4a38", sw=3, op=.45)
    g += G(pg, 400, 320, 1, rot=-3) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P36
def p36():
    h = 640
    g = loc_atrium(W, h, seed=36) + dim(h, .1, "#1a1020")
    g += R(450, 70, 280, 220, "#14121c", stroke="#6a5a4a", sw=7) + T(590, 150, "1st: SOLENNE", 34, "#ffd56b", font="VT323", anchor="middle")
    s, z = shot_bust("solenne", h, dict(eyes="normal", mouth="flat", brow="soft", look=(0, 4)), GO, side=-1, s=1.6)
    g += s + paper(250, h * .92, 200, 140, -6, "#e0d4b8") + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(46, 40, 50), (46, 60, 50)])


# ---------------------------------------------------------------- P37
def p37():
    h = 480
    g = loc_sluice_gate(W, h, seed=37) + dim(h, .5, "#0a0418") + rglow(400, h * .5, 360, "#8a5cff", .3)
    g += shadow(300, h * .94, 70) + G(hush(), 300, h * .94 - 965 * .42, .42)
    g += particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=2.4, seed=37)
    g += vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(40, 8, 56)])


# ---------------------------------------------------------------- P38
def p38():
    h = 680
    g = loc_training_yard(W, h, seed=38, mist_on=True) + R(0, 0, W, h, "#04061a", op=.72) + rglow(560, h * .42, 260, "#ffb050", .3)
    g += lantern(560, h * .25, 1.2, .6)
    g += shadow(300, h * .86, 90) + F("dorian", "dorian", 300, h * .86, .55, FI, dict(eyes="normal", mouth="grit", brow="angry", sweat=True, wet=True))
    g += P(f"M 400 {h * .4:.0f} Q 450 {h * .55:.0f} 400 {h * .72:.0f}", stroke="#ffb35a", sw=8, op=.5, flt="blur4")
    g += speed_lines(380, h * .56, W, h, n=24, r0=210, color="#ffd0a0", op=.15, seed=38)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 14, 36)])


# ---------------------------------------------------------------- P39
def p39():
    h = 560
    g = mood_bg("fire", h, seed=39) + dim(h, .3, "#1a0404")
    s, z = shot_hand(h, "hold", x=400, y=h * .3, s=3.4, ang=0, skin="#e8d8d0", lit=FI)
    g += s
    for dx in (360, 430, 480):
        g += P(f"M {dx} {h * .62:.0f} q 4 40 0 90", stroke="#a01414", sw=7, op=.9)
    g += E(470, h * .88, 9, 14, "#c01818", op=.9)
    g += rglow(560, h * .3, 120, "#ffd56b", .5) + P("M 520 90 l 20 -26 l 24 26 l -24 26 Z", "none", stroke="#ffd56b", sw=3, op=.9, flt="glow")
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 4, 24)])


# ---------------------------------------------------------------- P40
def p40():
    h = 560
    g = vgrad(W, h, [(0, "#2a2016"), (.6, "#4a3a28"), (1, "#1a140c")]) + rglow(400, h * .5, 400, "#ffb050", .4)
    for i in range(14):
        a = i * math.tau / 14
        g += P(f"M {400 + math.cos(a) * 150:.0f} {260 + math.sin(a) * 150:.0f} Q {400 + math.cos(a + .3) * 250:.0f} {260 + math.sin(a + .3) * 250:.0f} {400 + math.cos(a) * 340:.0f} {260 + math.sin(a) * 340:.0f}", stroke="#ff7a1a", sw=16, op=.5, flt="blur6")
    g += hd("wren_tunic", 400, 280, 1.3, dict(JH, eyes="normal", mouth="smile"), light_for("sepia"))
    g += R(0, 0, W, h, "#6a4a20", op=.2, extra='style="mix-blend-mode:multiply"') + R(14, 14, W - 28, h - 28, "none", stroke="#e8d8b0", sw=6, op=.6) + vignette(W, h, .6)
    return panel(h, g, zone="split", at=[(4, 4, 40), None, (4, 80, 40)])


# ---------------------------------------------------------------- P41
def p41():
    h = 560
    g = loc_training_yard(W, h, seed=41) + R(0, 0, W, h, "#04061a", op=.75)
    s, z = shot_close("dorian", h, dict(eyes="wide", mouth="tiny", brow="worried", sweat=True, look=(4, 1)), FI, side=-1, tilt=3)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(55, 70, 30)])


# ---------------------------------------------------------------- P42
def p42():
    h = 760
    g = loc_training_yard(W, h, seed=42) + R(0, 0, W, h, "#04061a", op=.7)
    g += R(230, h * .1, 340, h * .82, "#08060e", op=.6) + rglow(400, h * .5, 300, "#e8eeff", .25)
    g += shadow(400, h * .9, 100) + F("severin", "severin", 400, h * .9, .62, dict(RA, rim="#e8eeff"), dict(eyes="normal", mouth="flat", brow="flat", hl=False))
    aud = F("x_auditor", "x_auditor", 0, 0, 1, NI, dict(eyes="normal", mouth="flat"))
    g += repeat(aud, [(250, h * .9, .55), (555, h * .9, .55, True)])
    g += F("dorian", "dorian", 120, h * .99, .42, FI, dict(eyes="wide", mouth="tiny"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = loc_training_yard(W, h, seed=43) + R(0, 0, W, h, "#0a0814", op=.78)
    s, z = shot_two("severin", "dorian", h, dict(eyes="normal", mouth="flat", brow="flat", hl=False), dict(eyes="wide", mouth="tiny", brow="worried", sweat=True), SEV)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (52, 3, 44)])


# ---------------------------------------------------------------- P44
def p44():
    h = 500
    g = mood_bg("dusk", h, seed=44)
    s, z = shot_eyes("severin", h, dict(eyes="normal", mouth="flat", brow="flat", hl=False), SEV)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 62, 64)])


# ---------------------------------------------------------------- P45
def p45():
    h = 520
    g = loc_training_yard(W, h, seed=45) + R(0, 0, W, h, "#04061a", op=.75)
    s, z = shot_hand(h, "relaxed", x=400, y=h * .15, s=3.0, ang=0, glove=True, skin="#f2f2f6", lit=DU)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = loc_training_yard(W, h, seed=46) + R(0, 0, W, h, "#04061a", op=.75)
    s, z = shot_bust("severin", h, dict(eyes="normal", mouth="flat", brow="flat", look=(-3, 5), hl=False), SEV, side=1, s=1.6)
    g += s + hd("dorian", 190, h - 150, .8, dict(eyes="normal", mouth="frown", brow="flat", look=(3, 3)), FI)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 34), (4, 20, 34), (62, 3, 34)])


# ---------------------------------------------------------------- P47
def p47():
    h = 420
    g = loc_training_yard(W, h, seed=47) + R(0, 0, W, h, "#04061a", op=.85)
    g += shadow(260, h * .9, 50) + F("dorian", "dorian", 260, h * .9, .36, FI, dict(eyes="normal", mouth="flat"))
    g += shadow(520, h * .9, 50) + F("severin", "severin", 520, h * .9, .38, SEV, dict(eyes="normal", mouth="flat", hl=False), flip=True)
    g += vignette(W, h, .75)
    return panel(h, g, zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P48
def p48():
    h = 560
    g = loc_training_yard(W, h, seed=48) + R(0, 0, W, h, "#04061a", op=.78)
    s, z = shot_close("dorian", h, dict(eyes="normal", mouth="flat", brow="worried", look=(-2, 4), welling=True), FI, side=0)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P49
def p49():
    h = 600
    g = loc_training_yard(W, h, seed=49) + R(0, 0, W, h, "#04061a", op=.75)
    g += shadow(560, h * .78, 60) + F("severin", "severin", 600, h * .78, .42, SEV, dict(eyes="normal", mouth="flat", hl=False), flip=True)
    g += hd("dorian", 190, h - 200, 1.05, dict(eyes="normal", mouth="frown", brow="worried", look=(4, 0)), FI)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 4, 56)])


# ---------------------------------------------------------------- P50
def p50():
    h = 560
    g = loc_training_yard(W, h, seed=50) + R(0, 0, W, h, "#04061a", op=.78)
    s, z = shot_close("dorian", h, dict(eyes="normal", mouth="open", brow="worried", look=(4, 0), sweat=True), FI, side=-1, tilt=-3)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 40, 42)])


# ---------------------------------------------------------------- P51
def p51():
    h = 520
    g = loc_training_yard(W, h, seed=51) + R(0, 0, W, h, "#04061a", op=.78)
    g += hd("severin", 400, 260, 1.6, dict(eyes="half", mouth="flat", brow="flat", look=(-5, 0), hl=False), SEV, flip=True)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(52, 6, 44)])


# ---------------------------------------------------------------- P52
def p52():
    h = 760
    g = loc_training_yard(W, h, seed=52) + R(0, 0, W, h, "#04061a", op=.75) + lantern(520, h * .24, 1.3, .6)
    g += shadow(400, h * .9, 80) + F("dorian", "dorian", 400, h * .9, .6, FI, dict(eyes="normal", mouth="grit", brow="worried", welling=True))
    g += mist(-100, h * .8, W + 200, 100, n=5, color="#9a9ab8", op=.15, seed=52)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P53
def p53():
    h = 640
    g = loc_training_yard(W, h, seed=53) + R(0, 0, W, h, "#04061a", op=.7)
    s, z = shot_hero("dorian", "dorian", h, dict(eyes="normal", mouth="grit", brow="angry", welling=True), FI, x=480)
    g += s + P(f"M 560 60 Q 700 200 600 420", stroke="#ffb35a", sw=10, op=.45, flt="blur4")
    g += vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(4, 8, 34), (4, 40, 30)]) if False else panel(h, g, zone="left", at=[(4, 8, 34), (4, 40, 30)])


# ---------------------------------------------------------------- P54
def p54():
    h = 640
    g = loc_dorm(W, h, seed=54, night=False) + dim(h, .3, "#14081c")
    g += G(R(-90, -120, 180, 240, "#d8cfb4", stroke="#2a2018", sw=3) + T(0, -80, "TRIALS - ROUND TWO", 22, "#2a2018", font="VT323", anchor="middle") + T(0, -48, "THE RULE-LABYRINTH", 24, "#7a1c24", font="VT323", anchor="middle") + T(0, -14, "(pairs)", 24, "#2a2018", font="VT323", anchor="middle"), 400, h * .55, 1, rot=3)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 46)])


# ---------------------------------------------------------------- P55
def p55():
    h = 560
    g = loc_dorm(W, h, seed=55, night=True) + dim(h, .4, "#14081c")
    s, z = shot_hand(h, "hold", x=400, y=h * .15, s=3.0, ang=0, skin="#ecdfe6", lit=DU)
    g += paper(400, h * .6, 300, 220, -4, "#d8cfb4")
    g += T(400, h * .8, "THE RULE-LABYRINTH", 30, "#2a2018", font="VT323", anchor="middle")
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 46)])


# ---------------------------------------------------------------- P56
def p56():
    h = 520
    g = mood_bg("violet", h, seed=56) + dim(h, .3)
    s, z = shot_eyes("wren", h, dict(JH, eyes="half", glow="#b48cff", look=(0, 0)), VI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(4, 62, 46), (4, 80, 40)])
