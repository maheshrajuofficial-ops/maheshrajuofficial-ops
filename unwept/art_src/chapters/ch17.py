"""Chapter 17: Ring-Out. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from figures import prop

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain")
SEV = dict(RA, rim="#e8eeff")
WARM = dict(GOLD, rim="#ffc070")
GOLDC = "#ffd56b"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


_CANON = {"wren": dict(JH, eyes="half"), "solenne": dict(eyes="normal", mouth="flat", brow="sharp"),
          "june": dict(eyes="normal", mouth="flat"), "dorian": dict(eyes="normal", mouth="flat", brow="sharp")}


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    if key in _CANON:
        expr, lit = _CANON[key], DU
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


def crowd(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def ring_line(y, x0=60, x1=740, col=GOLDC, op=.9):
    return R(x0, y, x1 - x0, 6, col, op=op) + R(x0, y - 4, x1 - x0, 14, col, op=.25, flt="blur6")


def paper(x, y, w, h, rot=0, col="#d8cfb4"):
    g = R(-w / 2 + 5, -h / 2 + 6, w, h, "#000", op=.45, flt="blur6") + R(-w / 2, -h / 2, w, h, col, stroke="#2a2018", sw=2)
    return G(g, x, y, 1, rot=rot)


def hudw(x, y, w, lines, col="#ff6a5a", size=26):
    hh = 20 + len(lines) * (size + 4)
    g = R(0, 0, w, hh, "#0a0612", op=.82, stroke=col, sw=2.5, rx=5)
    for i, ln in enumerate(lines):
        g += T(14, 8 + size + i * (size + 4), ln, size, "#fff" if i == 0 else col, font="VT323")
    return rglow(x + w / 2, y + hh / 2, w * .7, col, .18) + G(g, x, y)


# ---------------------------------------------------------------- P1
def p1():
    h = 600
    g = loc_sewer_tunnel(W, h, seed=1) + R(0, 0, W, h, "#ffb890", op=.12)
    s, z = shot_bust("wren_tunic", h, dict(eyes="half", mouth="flat", cracks=True, hl=False), DA, side=1, s=1.5)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(4, 4, 40), (4, 26, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 560
    g = loc_pale(W, h, seed=2) + dim(h, .35, "#04060e")
    g += F("wren_tunic", "wren_exile", 520, h * .86, .42, NI, dict(JH, eyes="normal")) + shadow(520, h * .86, 60)
    for i in range(5):
        g += P(f"M {120 + i * 40} {h * .5:.0f} l 90 {-30 + i * 14}", stroke="#c9a5ff", sw=2, op=.6)
    g += particles(100, h * .3, 600, h * .5, n=20, color="#b48cff", rmax=2.2, seed=2)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 4, 44), (4, 22, 52)])


# ---------------------------------------------------------------- P3
def p3():
    h = 480
    g = loc_lanternhall(W, h, seed=3) + R(0, 0, W, h, "#ff9a60", op=.1)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = loc_ring(W, h, seed=4, horizon=.5)
    fy = h * .9
    g += ring_line(fy - 40)
    g += shadow(180, fy, 70) + F("wren", "wren", 180, fy, .5, DU, dict(JH, eyes="half"))
    g += G(F("x_student_m", "x_student_m", 0, 0, .5, DU, dict(eyes="wide", mouth="open")), 600, fy - 70, 1, rot=38)
    g += speed_lines(560, fy - 160, W, h, n=20, r0=120, color="#ffffff", op=.25, seed=4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40), (30, 20, 56)])


# ---------------------------------------------------------------- P5
def p5():
    h = 560
    g = loc_ring(W, h, seed=5, horizon=.5) + dim(h, .15, "#1a0a10")
    fy = h * .92
    g += shadow(190, fy, 70) + F("wren", "wren", 190, fy, .5, DU, dict(JH, eyes="half"))
    g += shadow(610, fy, 70) + F("x_student_lantern", "x_student_lantern", 610, fy, .5, DU, dict(eyes="normal", mouth="tiny", brow="worried"), flip=True)
    g += prop("rapier", 430, fy - 40, .35, rot=100)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 44), (4, 3, 38)])


# ---------------------------------------------------------------- P6
def p6():
    h = 440
    g = vgrad(W, h, [(0, "#3a3040"), (1, "#14101c")])
    pg = R(-340, -190, 680, 380, "#d8cfb4", stroke="#2a2018", sw=3)
    pg += T(-310, -140, "THE LANTERNHALL HERALD", 22, "#2a2018", font="VT323")
    pg += R(-310, -130, 620, 4, "#2a2018")
    pg += T(-310, -70, "THE FLUKE IN THE SEMIFINAL", 40, "#1a1410", font="VT323")
    pg += T(-310, -28, "'IS LUCK A GRADE?' ASKS NATION", 30, "#3a2a20", font="VT323")
    for i in range(4):
        pg += R(-310 + (i % 2) * 320, 10 + (i // 2) * 70, 290, 50, "#a89c80", op=.45)
    pg += R(-310, 160, 200, 18, "#a89c80", op=.45)
    g += G(paper(0, 0, 0, 0), 0, 0) + G(pg, 400, 215, 1, rot=-3) + R(60, 40, 680, 380, "#000", op=.0)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 600
    g = loc_ring(W, h, seed=7, horizon=.5)
    fy = h * .92
    g += ring_line(fy - 60)
    g += shadow(250, fy, 80) + F("dorian", "dorian", 250, fy, .62, FIRE if False else DU, dict(eyes="normal", mouth="grit", brow="angry"))
    g += G(F("x_student_m", "x_student_m", 0, 0, .45, DU, dict(eyes="wide", mouth="open")), 640, fy - 110, 1, rot=48)
    g += P(f"M 300 {fy - 520} Q 420 {fy - 420} 520 {fy - 200}", stroke="#ffffff", sw=10, op=.8, flt="blur4")
    g += speed_lines(520, fy - 200, W, h, n=40, r0=100, color="#ffffff", op=.35, seed=7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 3, 44), (52, 24, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 1200
    g = loc_amphitheater(W, h, seed=8, box=True) + R(0, 0, W, h, "#ffb060", op=.08)
    cy = h * .88
    g += E(400, cy, 330, 70, "none", stroke=GOLDC, sw=7, op=.95) + E(400, cy, 330, 70, "none", stroke=GOLDC, sw=18, op=.3, flt="blur8")
    g += E(400, cy, 300, 58, "#c8d8ff", op=.2)
    g += shadow(300, cy + 12, 40) + F("wren", "wren", 300, cy + 12, .2, DU, dict(JH, eyes="half"))
    g += shadow(500, cy + 12, 40) + F("solenne", "solenne", 500, cy + 12, .2, DU, dict(eyes="normal", mouth="flat"), flip=True)
    for i in range(6):
        g += P(f"M {120 + i * 110} {h * .2:.0f} L {400 + (i - 2.5) * 40} {cy - 40:.0f}", stroke="#fff2d0", sw=30, op=.05)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 2, 40)])


# ---------------------------------------------------------------- P9
def p9():
    h = 600
    g = vgrad(W, h, [(0, "#e8e4ee"), (1, "#8a8a9c")]) + dim(h, .45, "#1a1a2a")
    for k in range(7):
        g += R(-20 + k * 130, 0, 70, h, "#e8e4ee", op=.4, stroke="#8a7a50", sw=3)
    g += R(0, h * .86, W, h * .14, "#d8a840", op=.8)
    g += hd("hask", 400, 230, 1.0, dict(eyes="normal", mouth="flat", hl=False), SEV)
    g += hd("cassius", 610, 340, 1.25, dict(eyes="normal", mouth="grit", brow="sharp", hl=False), SEV)
    g += hd("severin", 230, 380, 1.5, dict(eyes="normal", mouth="flat", hl=False), SEV)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P10
def p10():
    h = 640
    g = loc_amphitheater(W, h, seed=10, box=False) + dim(h, .45, "#1a0a30")
    g += hd("june", 590, 330, 1.15, dict(eyes="normal", mouth="flat", brow="flat"), VI)
    g += hd("otto", 240, 320, 1.25, dict(eyes="wide", mouth="open", brow="worried"), VI)
    bn = R(0, 0, 560, 130, "#e8dcc0", stroke="#4a3a20", sw=4, rx=4) + T(280, 68, "WREN (& THE HUSH)", 54, "#7a1a2a", font="VT323", anchor="middle") + T(280, 108, "~ painted by the Order ~", 24, "#4a3a20", font="VT323", anchor="middle")
    g += G(bn, 120, h - 150, 1, rot=-3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 2, 60)])


# ---------------------------------------------------------------- P11
def p11():
    h = 520
    g = loc_amphitheater(W, h, seed=11, box=False) + dim(h, .4, "#0a0614")
    g += R(0, h * .8, W, 14, "#4a3a58") + R(0, h * .8 + 14, W, h, "#120c18")
    s, z = shot_bust("iona", h, dict(eyes="normal", mouth="grit", brow="sharp", hl=False), DU, side=1, s=1.5)
    return panel(h, g + s + vignette(W, h, .55), zone=z)


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = loc_ring(W, h, seed=12, horizon=.5) + dim(h, .2, "#0a0614")
    fy = h * .94
    g += E(400, fy - 20, 340, 50, "none", stroke=GOLDC, sw=5, op=.8)
    g += shadow(190, fy, 80) + F("wren", "wren", 190, fy, .55, DU, dict(JH, eyes="half"))
    g += shadow(610, fy, 80) + F("solenne", "solenne", 610, fy, .55, DU, dict(eyes="normal", mouth="flat", brow="sharp"), flip=True)
    g += prop("rapier", 520, fy - 190, .45, rot=62)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(40, 3, 56), (40, 17, 56)])


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = vgrad(W, h, [(0, "#10182a"), (1, "#06080f")])
    s, z = shot_close("wren", h, dict(JH, eyes="normal", look=(-2, -3), brow="worried"), light_for("screen"), side=-1)
    g += s
    g += hudw(400, 40, 380, ["WIN -> exposure", "LOSE BADLY -> she knows", "LOSE CLOSE -> real fight"], "#9ad8ff", 28)
    return panel(h, g + vignette(W, h, .5), zone="bottom", drop=(0,), at=[None, None])


# ---------------------------------------------------------------- P14
def p14():
    h = 560
    g = vgrad(W, h, [(0, "#3a2a1a"), (1, "#1a120a")])
    bk = R(120, 120, 560, 380, "#e8d8b0", stroke="#3a2410", sw=4, rx=6) + R(120, 120, 20, 380, "#7a4a22")
    bk += T(180, 190, "BOOK OF TRIALS", 46, "#5a2a14", font="VT323") + T(180, 236, "ARTICLE FOURTEEN", 34, "#5a2a14", font="VT323")
    for i in range(6):
        bk += R(180, 290 + i * 28, 440 - (i % 3) * 40, 5, "#8a7a5a", op=.55)
    bk += R(180, 346, 440, 10, "#ffd56b", op=.55)
    g += bk
    g += shot_hand(h, "relaxed", x=520, y=330, s=2.2, ang=-60, glove=True, lit=GO)[0]
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 56), (4, 22, 40)])


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = loc_ring(W, h, seed=15, horizon=.5)
    fy = h * .94
    g += shadow(400, fy, 80) + F("x_instructor", "x_instructor", 400, fy, .62, DU, dict(eyes="normal", mouth="open"))
    g += P(f"M 430 {fy - 500} L 560 {fy - 560} L 540 {fy - 480} Z", "#ffd56b", stroke="#6a4a18", sw=3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 3, 44), (3, 26, 44), None])


# ---------------------------------------------------------------- P16
def p16():
    h = 600
    g = loc_ring(W, h, seed=16, horizon=.5) + dim(h, .25, "#0a0614")
    fy = h * .94
    g += shadow(170, fy, 80) + F("solenne", "solenne", 170, fy, .58, DU, dict(eyes="normal", mouth="flat", brow="sharp"))
    for i in range(3):
        y = fy - 330 + i * 60
        g += P(f"M 260 {y} L 740 {y + 20}", stroke="#ffffff", sw=12, op=.9) + P(f"M 260 {y} L 740 {y + 20}", stroke="#cfe6ff", sw=30, op=.3, flt="blur8")
        g += P(f"M 700 {y + 18} L 780 {y + 22}", stroke="#ffffff", sw=5)
    g += F("wren", "wren", 650, fy, .45, DU, dict(JH, eyes="normal"), flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(40, 3, 40), (40, 14, 50)])


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_ring(W, h, seed=17, horizon=.5)
    fy = h * .94
    g += shadow(400, fy, 100) + F("wren", "wren", 400, fy, .66, DU, dict(JH, eyes="half", look=(-3, 0)))
    for i in range(3):
        y = fy - 480 + i * 50
        g += P(f"M 40 {y} L 760 {y + 10}", stroke="#ffffff", sw=8, op=.55)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(3, 3, 40), (62, 3, 36), (60, 22, 38)])


# ---------------------------------------------------------------- P18
def p18():
    h = 600
    g = loc_ring(W, h, seed=18, horizon=.5) + dim(h, .15)
    fy = h * .94
    g += F("solenne", "solenne", 200, fy, .5, dict(rim="#ffffff"), dict(eyes="normal", mouth="flat")) .replace("<g", "<g opacity=\".25\"", 1)
    g += shadow(560, fy, 80) + F("solenne", "solenne", 570, fy, .58, DU, dict(eyes="normal", mouth="grit", brow="sharp"), flip=True)
    g += F("wren", "wren", 380, fy + 90, .55, DU, dict(JH, eyes="half"))
    g += P(f"M 640 {fy - 330} Q 500 {fy - 280} 360 {fy - 230}", stroke="#ffffff", sw=9, op=.9, flt="blur2")
    g += speed_lines(500, fy - 250, W, h, n=30, r0=120, color="#ffffff", op=.3, seed=18)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 3, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = loc_ring(W, h, seed=19, horizon=.5) + dim(h, .3, "#0a0614")
    fy = h * .94
    g += shadow(400, fy, 80) + F("wren", "wren", 400, fy, .6, DU, dict(JH, eyes="half"))
    for x, y, fl in ((120, fy, 0), (690, fy, 1), (230, fy - 110, 0)):
        g += F("solenne", "solenne", x, y, .42, DU, dict(eyes="normal", mouth="flat", brow="sharp"), flip=bool(fl)).replace("<g", "<g opacity=\".6\"", 1)
    for i in range(8):
        a = i * .8
        g += P(f"M {400 + math.cos(a) * 60:.0f} {fy - 300 + math.sin(a) * 60:.0f} L {400 + math.cos(a) * 340:.0f} {fy - 300 + math.sin(a) * 200:.0f}", stroke="#ffffff", sw=4, op=.55)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 560
    g = loc_ring(W, h, seed=20, horizon=.4) + dim(h, .5, "#0a0614")
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="sharp"), DU, side=1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(3, 6, 40), (3, 24, 40)])


# ---------------------------------------------------------------- P21
def p21():
    h = 560
    g = mood_bg("rain", h, seed=21) + R(0, 0, W, h, "#6a0a1a", op=.25)
    s, z = shot_close("wren", h, dict(JH, eyes="half", look=(2, 2), sweat=True), light_for("rain"), side=-1)
    g += s + hudw(430, 60, 340, ["UNDERTOW 86%", "STILLNESS strain: 31%"], "#ff5a6a", 30)
    for i in range(6):
        g += E(60 + i * 130, 40 + (i % 3) * 200, 70, 40, "#9a6cff", op=.08, flt="blur14")
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = loc_ring(W, h, seed=22, horizon=.4) + dim(h, .5, "#0a0614")
    s, z = shot_two("wren", "solenne", h, dict(JH, eyes="half"), dict(eyes="normal", mouth="flat", brow="sharp"), DU)
    g += s
    g += P(f"M 120 {h * .96:.0f} L 680 {h * .86:.0f}", stroke="#e9eef6", sw=7) + P(f"M 160 {h * .86:.0f} L 640 {h * .96:.0f}", stroke="#b08a50", sw=10)
    g += shot_hand(h, "open", x=640, y=h * .84, s=1.5, lit=DU)[0] + R(620, h * .8, 36, 24, "#f4f0e8", rx=6) if False else ""
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(48, 3, 48)])


# ---------------------------------------------------------------- P23
def p23():
    h = 480
    g = vgrad(W, h, [(0, "#10101a"), (1, "#050508")])
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", look=(0, 0)), light_for("screen"))
    return panel(h, g + s + vignette(W, h, .6), zone=z)


# ---------------------------------------------------------------- P24
def p24():
    h = 400
    g = vgrad(W, h, [(0, "#10101a"), (1, "#050508")])
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", glow="#9a6cff"), VI)
    g += s + R(0, 0, 30, h, "#9a6cff", op=.18, flt="blur14")
    return panel(h, g + vignette(W, h, .6), zone=z, drop=())


# ---------------------------------------------------------------- P25
def p25():
    h = 560
    g = loc_ring(W, h, seed=25, horizon=.4) + dim(h, .45, "#0a0614")
    s, z = shot_bust("wren", h, dict(JH, eyes="closed"), DU, side=-1, s=1.55)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(48, 5, 48), (48, 24, 40)])


# ---------------------------------------------------------------- P26
def p26():
    h = 520
    g = loc_ring(W, h, seed=26, horizon=.4) + dim(h, .45, "#0a0614")
    s, z = shot_bust("solenne", h, dict(eyes="half", mouth="flat", brow="flat", look=(-3, 0)), DU, side=1, s=1.5)
    g += s + shot_hand(h, "fist", x=190, y=h + 10, s=1.7, ang=180, lit=DU, sleeve="#1e2433")[0]
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(4, 5, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 640
    g = loc_ring(W, h, seed=27, horizon=.5) + R(0, 0, W, h, "#ffcf8a", op=.12)
    fy = h * .94
    g += rglow(600, fy - 300, 340, "#fff0c0", .55)
    for i in range(10):
        g += P(f"M 600 {fy - 300} L {600 + math.cos(i * .63) * 420:.0f} {fy - 300 + math.sin(i * .63) * 420:.0f}", stroke="#fff0c0", sw=14, op=.14)
    g += shadow(600, fy, 80) + F("solenne", "solenne", 600, fy, .6, dict(DA), dict(eyes="normal", mouth="flat", brow="sharp"), flip=True)
    g += shadow(160, fy, 60) + F("wren", "wren", 160, fy, .4, DU, dict(JH, eyes="half"))
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 3, 44), (22, 30)])


# ---------------------------------------------------------------- P28
def p28():
    h = 1100
    g = loc_amphitheater(W, h, seed=28, box=True) + R(0, 0, W, h, "#ffcf8a", op=.15)
    cy = h * .8
    g += rglow(400, cy - 260, 500, "#fff0c0", .5)
    g += shadow(400, cy, 100) + F("solenne", "solenne", 400, cy, .75, DA, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += hudw(230, h * .5, 340, ["SKILL: DAYBREAK"], "#ffe49a", 44)
    g += vignette(W, h, .4)
    return panel(h, g, zone="split", at=[(3, 3, 44), (54, 40, 42)])


# ---------------------------------------------------------------- P29
def p29():
    h = 600
    g = vgrad(W, h, [(0, "#10182a"), (1, "#06080f")])
    s, z = shot_close("wren", h, dict(JH, eyes="half", look=(3, 0)), light_for("screen"), side=-1)
    g += s + hudw(410, 50, 370, ["DAYBREAK", "charge  startup 22f", "LINE: straight", "COMMIT: total"], "#9ad8ff", 28)
    return panel(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P30
def p30():
    h = 600
    g = loc_ring(W, h, seed=30, horizon=.5)
    fy = h * .92
    g += R(0, fy - 40, W, 8, GOLDC, op=.9) + R(0, fy - 46, W, 20, GOLDC, op=.25, flt="blur6")
    g += shadow(640, fy - 40, 70) + F("wren", "wren", 640, fy - 50, .5, DU, dict(JH, eyes="half"), flip=True)
    g += shadow(110, fy, 70) + F("solenne", "solenne", 110, fy, .5, DA, dict(eyes="normal", mouth="flat"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50), (50, 20, 46)])


# ---------------------------------------------------------------- P31
def p31():
    h = 560
    g = loc_ring(W, h, seed=31, horizon=.5) + R(0, 0, W, h, "#ffcf8a", op=.15)
    fy = h * .88
    g += P(f"M 40 {fy - 200} L 640 {fy - 200}", stroke="#fff6d0", sw=90, op=.9, flt="blur8") + P(f"M 40 {fy - 200} L 700 {fy - 200}", stroke="#ffffff", sw=30)
    g += speed_lines(700, fy - 200, W, h, n=70, r0=80, color="#fff0c0", op=.45, seed=31)
    g += F("wren", "wren", 700, fy, .45, DU, dict(JH, eyes="half"), flip=True)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 3, 60)])


# ---------------------------------------------------------------- P32
def p32():
    h = 440
    g = loc_ring(W, h, seed=32, horizon=.5) + dim(h, .3, "#0a0614")
    fy = h * .94
    parts = ""
    for i, (dx, hx) in enumerate(((0, 0), (1, 1), (2, 2))):
        x0 = i * 267
        cell = R(x0 + 3, 0, 261, h, "none", stroke="#fff", sw=4)
        sx = 40 + i * 70
        cell += P(f"M {x0 + 10} {fy - 150} L {x0 + sx + 80} {fy - 150}", stroke="#fff6d0", sw=34 - i * 4, op=.85, flt="blur6")
        cell += E(x0 + 220, fy - 110 - i * 8 , 28 , 60, "#0e0a14", op=.0)
        cell += shot_hand(h, "open", x=x0 + 190, y=fy - 150, s=1.0 + i * .2, glove=True, lit=DU)[0] if i else ""
        parts += clipg(x0 + 3, 0, 261, h, cell)
    g += parts
    for i in range(3):
        g += R(i * 267 + 3, 0, 261, h, "none", stroke="#fff", sw=4)
    return panel(h, g + vignette(W, h, .4), zone="top", at=[])


# ---------------------------------------------------------------- P33
def p33():
    h = 600
    g = loc_ring(W, h, seed=33, horizon=.5)
    fy = h * .94
    g += shadow(400, fy, 120)
    g += F("solenne", "solenne", 330, fy, .62, DU, dict(eyes="normal", mouth="grit", brow="sharp"))
    g += F("wren", "wren", 480, fy, .62, DU, dict(JH, eyes="half"), flip=True)
    g += P(f"M 120 {fy - 300} Q 400 {fy - 520} 700 {fy - 300}", stroke="#fff6d0", sw=10, op=.6, flt="blur4")
    g += speed_lines(400, fy - 300, W, h, n=30, r0=200, color="#fff0c0", op=.3, seed=33)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P34
def p34():
    h = 480
    g = loc_ring(W, h, seed=34, horizon=.4) + dim(h, .2)
    g += R(0, h * .72, W, 8, GOLDC, op=.9) + R(0, h * .72 - 6, W, 20, GOLDC, op=.3, flt="blur6")
    gy = h * .78
    g += shadow(340, h * .93, 70, .5) + shadow(470, h * .93, 70, .5)
    g += F("solenne", "solenne", 320, gy, .9, DU, dict(eyes="normal", mouth="grit"))
    g += F("wren", "wren", 480, gy, .9, DU, dict(JH, eyes="half"), flip=True)
    g += rglow(400, h * .85, 200, "#ffcf8a", .4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P35
def p35():
    h = 520
    g = loc_ring(W, h, seed=35, horizon=.4) + R(0, 0, W, h, "#ffd56b", op=.1)
    fy = h * .9
    g += rglow(400, fy - 40, 300, "#ffe49a", .6)
    g += mist(100, fy - 60, 600, 80, n=6, color="#ffe49a", op=.35, seed=35)
    g += G(F("solenne", "solenne", 0, 0, .4, DU, dict(eyes="closed", mouth="grit")), 240, fy - 40, 1, rot=82)
    g += G(F("wren", "wren", 0, 0, .4, DU, dict(JH, eyes="closed")), 560, fy - 40, 1, rot=-82)
    g += speed_lines(400, fy - 40, W, h, n=50, r0=100, color="#ffffff", op=.3, seed=35)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P36
def p36():
    h = 480
    g = loc_amphitheater(W, h, seed=36, box=True) + dim(h, .45, "#0a0614")
    g += vignette(W, h, .7)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P37
def p37():
    h = 560
    g = loc_ring(W, h, seed=37, horizon=.5) + dim(h, .3)
    fy = h * .92
    g += E(400, fy - 30, 340, 56, "none", stroke="#ffffff", sw=8, op=.95) + E(400, fy - 30, 340, 56, "none", stroke=GOLDC, sw=26, op=.5, flt="blur8")
    g += rglow(400, h * .5, 360, "#ffe49a", .3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(14, 8, 72)])


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = loc_amphitheater(W, h, seed=38, box=False)
    cr = []
    for i in range(14):
        cr.append((60 + i * 52, h * .98 - (i % 3) * 30, 1))
    g += crowd(cr, "#120c1a", 330)
    g += speed_lines(400, h * .4, W, h, n=30, r0=260, color="#ffffff", op=.15, seed=38)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P39
def p39():
    h = 560
    g = vgrad(W, h, [(0, "#e8e4ee"), (1, "#8a8a9c")]) + dim(h, .5, "#1a1a2a")
    for k in range(7):
        g += R(-20 + k * 130, 0, 70, h, "#e8e4ee", op=.35, stroke="#8a7a50", sw=3)
    g += hd("severin", 590, 340, 1.3, dict(eyes="normal", mouth="flat", hl=False), SEV)
    g += hd("cassius", 230, 330, 1.45, dict(eyes="normal", mouth="grit", brow="sharp", hl=False), SEV)
    g += shot_hand(h, "fist", x=100, y=h + 20, s=1.5, ang=180, lit=SEV, skin="#d8c0a8", sleeve="#f0f0f6")[0]
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P40
def p40():
    h = 600
    g = loc_ring(W, h, seed=40, horizon=.4) + R(0, 0, W, h, "#4a1a8a", op=.2)
    fy = h * .86
    g += rglow(400, fy - 20, 300, "#b48cff", .25)
    g += G(F("wren", "wren", 0, 0, .45, VI, dict(JH, eyes="normal", look=(0, -4))), 220, fy, 1, rot=-82)
    g += G(F("solenne", "solenne", 0, 0, .45, VI, dict(eyes="half", mouth="flat")), 600, fy, 1, rot=24)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P41
def p41():
    h = 640
    g = loc_ring(W, h, seed=41, horizon=.4) + dim(h, .45, "#0a0614")
    s, z = shot_two("solenne", "wren", h, dict(eyes="normal", mouth="flat", brow="soft"), dict(JH, eyes="half"), DU)
    return panel(h, g + s + vignette(W, h, .5), zone="top", at=[(4, 3, 50), (50, 14, 46)])


# ---------------------------------------------------------------- P42
def p42():
    h = 520
    g = loc_ring(W, h, seed=42, horizon=.45) + dim(h, .3)
    fy = h * .9
    g += shadow(300, fy, 80) + F("wren", "wren", 300, fy, .5, DU, dict(JH, eyes="half"))
    g += shadow(520, fy, 80) + F("solenne", "solenne", 520, fy, .5, DU, dict(eyes="half", mouth="flat"), flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P43
def p43():
    h = 560
    g = loc_ring(W, h, seed=43, horizon=.4) + dim(h, .5, "#0a0614")
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="tiny", brow="flat", look=(-2, 3)), DU, side=1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(3, 6, 40), (3, 26, 40)])


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = loc_ring(W, h, seed=44, horizon=.5)
    fy = h * .94
    g += E(400, fy - 20, 340, 50, "none", stroke=GOLDC, sw=5, op=.6)
    g += shadow(400, fy, 80) + F("x_instructor", "x_instructor", 400, fy, .6, DU, dict(eyes="wide", mouth="tiny", brow="worried"))
    g += P(f"M 430 {fy - 480} L 560 {fy - 540} L 540 {fy - 460} Z", "#e8e4ee", stroke="#6a4a18", sw=3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 44), (3, 28, 44)])


# ---------------------------------------------------------------- P45
def p45():
    h = 580
    g = loc_ring(W, h, seed=45, horizon=.5)
    fy = h * .92
    g += E(400, fy - 20, 340, 50, "none", stroke=GOLDC, sw=5, op=.6)
    g += shadow(400, fy, 80) + F("dorian", "dorian", 400, fy, .62, DU, dict(eyes="half", mouth="flat", brow="flat"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 620
    g = loc_ring(W, h, seed=46, horizon=.5)
    fy = h * .94
    g += shadow(220, fy, 70) + F("severin", "severin", 220, fy, .62, SEV, dict(eyes="normal", mouth="flat", hl=False))
    g += shadow(580, fy, 70) + F("dorian", "dorian", 580, fy, .62, DU, dict(eyes="half", mouth="flat"), flip=True)
    g += prop("lantern", 400, fy - 330, 1.6) + rglow(400, fy - 380, 120, "#ffd56b", .6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P47
def p47():
    h = 600
    g = vgrad(W, h, [(0, "#2a2030"), (1, "#0e0a14")])
    lan = P("M 0 -260 C -120 -200 -150 100 -110 220 L 110 220 C 150 100 120 -200 0 -260 Z", "#e6b84a", stroke="#5a3a10", sw=6)
    lan += E(0, 0, 70, 220, "#f6d878", op=.55) + P("M -40 -180 Q -70 0 -40 190", stroke="#fff4c0", sw=10, op=.6)
    g += G(lan, 560, 330, 1)
    g += G(hd("dorian", 0, 0, .55, dict(eyes="half", mouth="grit", brow="worried"), DU), 560, 330, 1, rot=0, op=.55) if False else ""
    s, z = shot_close("dorian", h, dict(eyes="half", mouth="flat", brow="worried"), DU, side=-1)
    g += s + G(lan, 600, 330, .9, op=.9)
    return panel(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P48
def p48():
    h = 600
    g = loc_ring(W, h, seed=48, horizon=.5) + dim(h, .35)
    fy = h * .94
    g += shadow(160, fy, 80) + F("wren", "wren", 150, fy, .4, DU, dict(JH, eyes="half"))
    s, z = shot_bust("dorian", h, dict(eyes="normal", mouth="grit", brow="angry", look=(-4, 0)), light_for("fire"), side=1, s=1.5)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(3, 4, 40)])


# ---------------------------------------------------------------- P49
def p49():
    h = 600
    g = vgrad(W, h, [(0, "#e8e4ee"), (1, "#8a8a9c")]) + dim(h, .5, "#1a1a2a")
    for k in range(7):
        g += R(-20 + k * 130, 0, 70, h, "#e8e4ee", op=.35, stroke="#8a7a50", sw=3)
    g += hd("hask", 560, 300, 1.2, dict(eyes="normal", mouth="flat", hl=False), SEV)
    g += hd("severin", 240, 360, 1.45, dict(eyes="half", mouth="flat", hl=False), SEV, rot=0)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 36), (60, 3, 36)])


# ---------------------------------------------------------------- P50
def p50():
    h = 520
    g = vgrad(W, h, [(0, "#e8e4ee"), (1, "#8a8a9c")]) + dim(h, .55, "#1a1a2a")
    g += R(0, h * .6, W, h, "#d8a840", op=.6)
    s, z = shot_hand(h, "fist", x=250, y=h + 10, s=2.4, ang=180, glove=True, lit=SEV, sleeve="#1e2433")
    g += s
    g += hd("severin", 640, 330, .8, dict(eyes="half", mouth="flat", hl=False), SEV)
    return panel(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P51
def p51():
    h = 520
    g = vgrad(W, h, [(0, "#10101a"), (1, "#050508")])
    s, z = shot_eyes("hask", h, dict(eyes="normal", mouth="flat", hl=False), SEV)
    g += s + rglow(520, 200, 80, "#ffffff", .25)
    g += P("M 500 140 L 540 260", stroke="#ffffff", sw=2, op=.7)
    return panel(h, g + vignette(W, h, .6), zone=z)


# ---------------------------------------------------------------- P52
def p52():
    h = 600
    g = loc_academy_bridge(W, h, seed=52) + dim(h, .25, "#1a0a30")
    fy = h * .92
    g += shadow(300, fy, 70) + F("wren", "wren", 300, fy, .52, DU, dict(JH, eyes="half"))
    g += shadow(500, fy, 60) + F("june", "june", 500, fy, .5, DU, dict(eyes="normal", mouth="flat"), flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P53
def p53():
    h = 520
    g = loc_lanthorn_street(W, h, seed=53) + dim(h, .3, "#1a0a30")
    fy = h * .92
    g += shadow(300, fy, 70) + F("wren", "wren", 300, fy, .6, DU, dict(JH, eyes="normal"))
    g += shadow(520, fy, 60) + F("june", "june", 520, fy, .58, DU, dict(eyes="normal", mouth="flat"), flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P54
def p54():
    h = 440
    g = loc_academy_bridge(W, h, seed=54) + dim(h, .35, "#1a0a30")
    s, z = shot_bust("june", h, dict(eyes="half", mouth="smile", brow="soft", look=(-4, 0)), DU, side=1, s=1.3)
    g += s + hd("wren", 150, h - 180, .55, dict(JH, eyes="half"), DU)
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(3, 5, 44)])


# ---------------------------------------------------------------- P55
def p55():
    h = 560
    g = vgrad(W, h, [(0, "#10101a"), (1, "#050508")])
    s, z = shot_close("wren", h, dict(JH, eyes="normal", mouth="flat", look=(2, 0)), light_for("screen"), side=0)
    g += s
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = loc_academy_bridge(W, h, seed=56) + R(0, 0, W, h, "#ff9a50", op=.08) + dim(h, .2, "#1a0a30")
    s, z = shot_back("wren", h, rim="#ffc070", x=400, s=.9)
    fy = h * .9
    g += shadow(380, fy, 60) + F("wren", "wren", 380, fy, .36, DU, dict(JH, eyes="normal"), flip=True)
    g += shadow(450, fy, 50) + F("june", "june", 450, fy, .34, DU, dict(eyes="normal", mouth="flat"), flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split")
