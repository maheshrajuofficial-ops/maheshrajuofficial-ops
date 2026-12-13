"""Chapter 18: The Harvest Bell. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from figures import prop
from cast.tomorrow import tomorrow as _tomorrow

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
SEV = dict(CO, rim="#e8eeff")
GOLDC = "#ffd56b"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


_CANON = {"wren": dict(JH, eyes="half"), "solenne": dict(eyes="normal", mouth="flat", brow="sharp"),
          "june": dict(eyes="normal", mouth="flat"), "dorian": dict(eyes="normal", mouth="flat", brow="sharp")}


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    if key in _CANON and expr is None:
        expr = _CANON[key]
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


def hudw(x, y, w, lines, col="#ff6a5a", size=26):
    hh = 20 + len(lines) * (size + 4)
    g = R(0, 0, w, hh, "#0a0612", op=.82, stroke=col, sw=2.5, rx=5)
    for i, ln in enumerate(lines):
        g += T(14, 8 + size + i * (size + 4), ln, size, "#fff" if i == 0 else col, font="VT323")
    return rglow(x + w / 2, y + hh / 2, w * .7, col, .18) + G(g, x, y)


def tom(x, ground, s, op=.28, flip=False):
    g = G(_tomorrow(1), x, ground, s, op=op)
    return mirror(g, x) if flip else g


def army(cx, gy, n=18, s=.2, op=.25, seed=1):
    import random
    rnd = random.Random(seed)
    pl = []
    for r in range(3):
        for i in range(n // 3):
            pl.append((cx - 300 + i * 100 + rnd.uniform(-10, 10) + r * 30, gy - r * 18, s * (1 - r * .12)))
    return G(crowd(pl, "#b8a0ff", 300), 0, 0, 1, op=op)


def lanternstring(y0, y1, n=9, col="#ff9a6a"):
    g = P(f"M -10 {y0} Q 400 {y1} 810 {y0}", stroke="#2a1a10", sw=2)
    for i in range(n):
        t = (i + .5) / n
        x = -10 + 820 * t
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * y1 + t * t * y0
        y = y0 + (y1 - y0) * 2 * t * (1 - t) * 1.0
        g += rglow(x, y + 18, 34, col, .5) + E(x, y + 18, 11, 15, col, stroke="#4a1a10", sw=1.5)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = loc_harvest_bell(W, h, seed=1)
    fy = h * .96
    g += P(f"M {W * .56} 420 L {W * .56} {fy - 250}", stroke="#8a6a40", sw=5)
    for x, fl in ((W * .56 - 56, 0), (W * .56 + 56, 1)):
        g += shadow(x, fy, 46) + F("x_elder", "x_elder", x, fy, .32, DA, dict(eyes="half", mouth="grit"), flip=bool(fl))
    g += P(f"M {W * .56} {fy - 250} L {W * .56 - 10} {fy - 180}", stroke="#8a6a40", sw=5)
    for i in range(3):
        g += E(W * .56, 440, 120 + i * 60, 40 + i * 20, "none", stroke="#fff2d0", sw=3, op=.3 - i * .08)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 3, 34), (2, 72, 38)])


# ---------------------------------------------------------------- P2
def p2():
    h = 580
    g = loc_lanthorn_street(W, h, seed=2) + R(0, 0, W, h, "#c07a90", op=.18)
    fy = h * .92
    pl = [(90, fy, .36), (250, fy - 30, .3), (540, fy - 20, .32), (700, fy, .38)]
    g += repeat(F("x_citizen_m", "x_citizen_m", 0, 0, 1, DU, dict(eyes="wide", mouth="o")), [(x, y, s) for x, y, s in pl[:2]] + [(x, y, s, True) for x, y, s in pl[2:]])
    g += shadow(400, fy, 70) + F("x_citizen_f", "x_citizen_f", 400, fy, .5, DU, dict(eyes="wide", mouth="o"))
    for i in range(4):
        g += E(400, 80 + i * 20, 160 + i * 90, 60 + i * 26, "none", stroke="#fff2d0", sw=2, op=.2 - i * .04)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 22, 50)])


# ---------------------------------------------------------------- P3
def p3():
    h = 1200
    g = vgrad(W, h, [(0, "#2a1c10"), (.4, "#7a5a28"), (.62, "#d8a850"), (1, "#3a2a1a")])
    g += loc_rooftops(W, 520, seed=3, towers=3, glow="#ffcf6a") + R(0, 0, W, 520, "#ffb04a", op=.28)
    for i, (x, y, w, hh) in enumerate(((60, 40, 330, 120), (300, 190, 420, 140), (80, 360, 360, 110))):
        win = R(0, 0, w, hh, "#fff2c0", op=.16, stroke=GOLDC, sw=3, rx=6)
        for k in range(3):
            win += R(18, 20 + k * 30, w - 36 - k * 50, 6, GOLDC, op=.7)
        g += rglow(x + w / 2, y + hh / 2, w * .7, GOLDC, .22) + G(win, x, y, 1, rot=(-3, 2, -2)[i])
    g += R(0, 560, W, 640, "#2a2018") + R(0, 560, W, 14, "#e8d8a8", op=.5)
    for i in range(9):
        g += R(i * 100 - 10, 1030, 60, 170, "#5a4a30", stroke="#1a1208", sw=3) + R(i * 100 - 10, 1030, 60, 8, "#e8d8a8", op=.4)
    g += R(0, 1030, W, 14, "#e8d8a8", op=.7)
    g += shadow(220, 1020, 100) + F("severin", "severin", 220, 1020, .72, dict(CO, rim="#fff0c0"), dict(eyes="normal", mouth="flat", brow="sharp"))
    g += shadow(560, 1020, 100) + F("x_instructor", "x_instructor", 560, 1020, .7, dict(GOLD), dict(eyes="normal", mouth="open"), flip=True)
    g += R(500, 700, 120, 60, "#f6e8b0", stroke="#6a4a18", sw=2, rot=0) if False else ""
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(5, 2, 56), (5, 12, 56)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = loc_lanthorn_street(W, h, seed=4) + R(0, 0, W, h, "#e0a050", op=.14)
    pl = [(60 + i * 90, h * .98 + (i % 3) * 8, .5 + (i % 2) * .08) for i in range(9)]
    g += crowd(pl, "#150e1c", 300)
    for x in (130, 330, 520, 700):
        g += P(f"M {x} {h * .8:.0f} l -8 -70 M {x} {h * .8:.0f} l 10 -76", stroke="#150e1c", sw=6)
    s, z = shot_back("wren", h, rim="#ffd890", x=400, s=1.6)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = loc_festival_canyon(W, h, seed=5, banner="THE HARVEST") + R(0, 0, W, h, "#6a2a8a", op=.1)
    g += lanternstring(110, 190, 9, "#c88aff") + lanternstring(250, 320, 8, "#ffb06a")
    fy = h * .96
    g += R(540, fy - 230, 230, 24, "#6a3a8a", stroke="#1a0a2a", sw=3) + R(550, fy - 206, 210, 206, "#2a1a3a", stroke="#1a0a2a", sw=3)
    for i in range(6):
        g += R(560 + i * 34, fy - 262, 24, 34, "#b070ff", stroke="#3a1a5a", sw=2, rx=3)
    g += shadow(650, fy, 60) + F("x_citizen_m", "x_citizen_m", 650, fy - 24, .45, VI, dict(eyes="normal", mouth="smile"), flip=True)
    for x, y in ((150, fy), (300, fy - 10), (440, fy + 6)):
        g += shadow(x, y, 36) + F("x_child", "x_child", x, y, .36, VI, dict(eyes="normal", mouth="smile"))
        g += C(x + 30, y - 190, 18, "#ffb06a", stroke="#4a1a10", sw=2) + rglow(x + 30, y - 190, 50, "#ffb06a", .5)
    g += particles(0, 0, W, h, n=36, color="#ffd2a0", rmax=2.4, seed=5)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P6
def p6():
    h = 600
    g = loc_dining_hall(W, h, seed=6, hy=.46)
    s, z = shot_two("otto", "wren", h, dict(eyes="wide", mouth="open"), dict(JH, eyes="half"), light_for("warm"))
    return panel(h, g + s + vignette(W, h, .45), zone="top", at=[(3, 3, 56), (3, 21, 56)])


# ---------------------------------------------------------------- P7
def p7():
    h = 580
    g = loc_dining_hall(W, h, seed=7, hy=.46) + dim(h, .45, "#10081a")
    g += hd("otto", 640, h - 150, .9, dict(eyes="wide", mouth="open"), DU)
    s, z = shot_close("wren", h, dict(JH, eyes="normal", look=(-3, 1), brow="worried"), DU, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 3, 42), (52, 40, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 520
    g = vgrad(W, h, [(0, "#1a0e2a"), (1, "#0a0614")])
    g += army(400, h * .55, 18, .22, .3, seed=8)
    g += tom(130, h * .62, .38, .3) + tom(690, h * .62, .38, .3, flip=True)
    g += P(f"M 90 {h * .8:.0f} L 720 {h * .76:.0f}", stroke="#b8a0ff", sw=3, op=.35)
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", look=(0, 0)), DU)
    g += s + rglow(400, 200, 300, "#9a7bff", .15) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 62, 70), (8, 80, 70)])


# ---------------------------------------------------------------- P9
def p9():
    h = 480
    g = loc_dining_hall(W, h, seed=9, hy=.4, students=False) + dim(h, .55, "#10081a")
    g += R(0, h * .7, W, h * .3, "#3a2416", op=.9) + E(560, h * .78, 80, 14, "#d8d0c0", op=.8)
    g += shot_hand(h, "hold", x=320, y=h * .3, s=3.0, ang=-20, glove=True, lit=DU)[0]
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P10
def p10():
    h = 460
    g = loc_dining_hall(W, h, seed=10, hy=.5)
    s, z = shot_wide("wren", "wren", h, dict(JH, eyes="half"), DU, x=250, s=.36, ground=h * .96)
    g += s
    g += hd("otto", 600, h - 90, .5, dict(eyes="wide", mouth="open"), DU)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = loc_great_shrine(W, h, seed=11)
    g += shadow(400, h * .84, 90) + F("severin", "severin", 400, h * .80, .3, CO, dict(eyes="normal", mouth="flat"))
    g += G(back_head("dorian", rim="#fff0c0", cloth="#e8e4f0"), 330, h - 250 * 1.5 + 40, 1.5)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 14, 40)])


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = loc_great_shrine(W, h, seed=12) + dim(h, .35, "#0a0814")
    g += hd("dorian", 400, 400, 1.7, dict(eyes="closed", mouth="flat", brow="flat"), CO, rot=6)
    g += shot_hand(h, "open", x=690, y=h + 10, s=2.6, ang=190, glove=True, skin="#f4f4fa", lit=CO, sleeve="#e8e4ec")[0]
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 44), (3, 18, 44)])


# ---------------------------------------------------------------- P13
def p13():
    h = 640
    g = loc_great_shrine(W, h, seed=13) + R(0, 0, W, h, "#fff4c0", op=.12)
    for k in range(6):
        g += P(f"M {330 + k * 8} {h * .62:.0f} C {260 - k * 30} {h * .45:.0f} {420 + k * 40} {h * .3:.0f} {400 + k * 10} {h * .12:.0f}", stroke="#c0407a", sw=26 - k * 3, op=.3, flt="blur6")
        g += P(f"M {330 + k * 8} {h * .62:.0f} C {260 - k * 30} {h * .45:.0f} {420 + k * 40} {h * .3:.0f} {400 + k * 10} {h * .12:.0f}", stroke="#b890ff", sw=8 - k, op=.5)
    g += G(back_head("dorian", rim="#fff0c0", cloth="#e8e4f0"), 330, h - 250 * 1.6 + 60, 1.6)
    g += shot_hand(h, "open", x=90, y=h * .36, s=2.2, ang=-90, glove=True, skin="#f4f4fa", lit=CO, side=-1, sleeve="#e8e4ec")[0]
    g += shot_hand(h, "open", x=560, y=h * .36, s=2.2, ang=90, glove=True, skin="#f4f4fa", lit=CO, side=1, sleeve="#e8e4ec")[0]
    g += particles(100, 100, 600, 400, n=26, color="#e8c0ff", rmax=2.6, seed=13)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(52, 3, 44), (52, 22, 44)])


# ---------------------------------------------------------------- P14
def p14():
    h = 560
    g = mood_bg("rain", h, seed=14) + R(0, 0, W, h, "#2a1a4a", op=.4)
    s, z = shot_close("dorian", h, dict(eyes="normal", mouth="flat", brow="sharp"), RA, side=-1)
    g += s + hudw(420, 60, 360, ["DORIAN ASHGRAVE", "LANTERN", "Lv 39 -> 47"], "#ffd56b", 32)
    for i in range(4):
        g += P(f"M {430 + i * 80} 300 l 0 -40", stroke="#ffd56b", sw=3, op=.5)
    return panel(h, g + vignette(W, h, .55), zone="bottom", at=[(52, 60, 40)])


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = loc_great_shrine(W, h, seed=15) + dim(h, .6, "#0a0814")
    g += hd("dorian", 400, 230, 1.35, dict(eyes="dead", mouth="flat", brow="soft", hl=False, look=(0, 4)), DU)
    g += shot_hand(h, "open", x=400, y=h + 10, s=2.4, ang=180, glove=False, lit=DU, sleeve="#7a1a1a")[0]
    g += vignette(W, h, .65)
    return panel(h, g, zone="left", at=[(2, 3, 40), (2, 22, 46), (2, 44, 40)])


# ---------------------------------------------------------------- P16
def p16():
    h = 520
    g = loc_corridor(W, h, seed=16) + dim(h, .3, "#0a0814")
    g += E(400, h * .8, 70, 12, "#000", op=.5, flt="blur6")
    g += F("severin", "severin", 400, h * .78, .3, CO, dict(eyes="normal", mouth="flat"), flip=False)
    g += F("dorian", "dorian", 150, h * .98, .62, DU, dict(eyes="dead", mouth="flat", hl=False, brow="soft"), flip=True) if False else ""
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P17
def p17():
    h = 700
    g = loc_iron_door(W, h, seed=17)
    fy = h * .97
    g += shadow(400, fy, 80) + F("iona", "iona", 400, fy, .5, DU, dict(eyes="half", mouth="flat", look=(0, -2)))
    g += prop("lantern", 470, fy - 140, 1.2)
    g += rglow(470, fy - 190, 170, "#ffcf8a", .35)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 16, 46)])


# ---------------------------------------------------------------- P18
def p18():
    h = 600
    g = loc_outer_ward(W, h, seed=18, fire=True)
    fy = h * .9
    g += crowd([(100, fy, .55, False), (240, fy + 20, .5, False), (620, fy + 6, .55, True), (720, fy + 24, .5, False)], "#2a1a14", 300)
    for x, y, r in ((160, fy + 30, 88), (520, fy + 36, -86), (680, fy + 44, 90)):
        g += G(human_silhouette(300, "#1a100c"), x, y, .5, rot=r)
    g += shadow(400, fy, 70) + F("iona", "iona", 400, fy, .52, GO, dict(eyes="half", mouth="grit", brow="worried"))
    g += R(0, 0, W, h, "#a08a68", op=.4)
    g += vignette(W, h, .75)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 22, 50)])


# ---------------------------------------------------------------- P19
def p19():
    h = 600
    g = loc_iron_door(W, h, seed=19)
    g += shot_hand(h, "fist", x=410, y=h * .5, s=2.3, ang=-8, skin="#c89a4a", lit=GO)[0]
    g += rglow(400, h * .46, 120, "#ff6a4a", .25)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 560
    g = loc_iron_door(W, h, seed=20)
    g += shot_hand(h, "fist", x=400, y=h * .5, s=2.6, ang=-4, skin="#c89a4a", lit=GO)[0]
    for i in range(7):
        g += P(f"M 400 {h * .46:.0f} l {math.cos(i * .9) * 200:.0f} {math.sin(i * .9) * 150:.0f}", stroke="#8ad0ff", sw=4, op=.8, flt="glow")
    g += shot_impact(h, 400, h * .46, "#ffe0b0")[0]
    return panel(h, g, zone="top", at=[(4, 4, 70)])


BRASS = "#c89a4a"


def ledger(x, y, w, hh, rot=0, title=None, lines=7, col="#e8e4ec", seed=1, hot=None):
    import random
    rnd = random.Random(seed)
    g = R(-w / 2 + 8, -hh / 2 + 10, w, hh, "#000", op=.5, flt="blur8") + R(-w / 2, -hh / 2, w, hh, col, stroke="#5a5060", sw=3)
    g += R(-w / 2, -hh / 2, w, 10, "#d8a830", op=.5)
    if title:
        g += T(0, -hh / 2 + 52, title, 34, "#6a4a18", font="VT323", anchor="middle")
    for i in range(lines):
        yy = -hh / 2 + (96 if title else 40) + i * ((hh - 130) / max(lines, 1))
        g += R(-w / 2 + 30, yy, w - 60 - rnd.randint(0, 120), 6, "#6a6070", op=.55)
        if hot is not None and i == hot:
            g += R(-w / 2 + 20, yy - 8, w - 40, 22, "#ffd56b", op=.35, flt="blur4")
    return G(g, x, y, 1, rot=rot)


# ---------------------------------------------------------------- P21
def p21():
    h = 720
    g = loc_ledger_vault(W, h, seed=21)
    g += shadow(400, h * .74, 36) + F("iona", "iona", 400, h * .74, .24, DU, dict(eyes="half", mouth="flat"))
    g += rglow(430, h * .55, 90, "#ffcf8a", .3)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = loc_ledger_vault(W, h, seed=22) + dim(h, .5, "#06050c")
    g += ledger(400, h * .56, 520, 440, rot=-2, title="HARVEST REGISTER", lines=6, seed=22)
    g += shot_hand(h, "relaxed", x=560, y=h * .5, s=1.8, ang=-50, skin=BRASS, lit=DU)[0]
    return panel(h, g, zone="top", at=[(6, 3, 88)])


# ---------------------------------------------------------------- P23
def p23():
    h = 520
    g = mood_bg("dusk", h, seed=23) + dim(h, .4, "#06050c")
    g += ledger(400, h * .5, 640, 380, lines=4, seed=23, hot=2)
    g += T(400, h * .56, "212", 150, "#8a1a22", font="VT323", anchor="middle")
    g += shot_hand(h, "relaxed", x=520, y=h * .55, s=2.0, ang=-70, skin=BRASS, lit=DU)[0]
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 54), (4, 18, 54)])


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = loc_ledger_vault(W, h, seed=24) + R(0, 0, W, h, "#bfe6ff", op=.08)
    g += ledger(580, h * .6, 330, 400, rot=4, title="WICK-WORKS", lines=5, seed=24, col="#d8d4e0")
    g += T(580, h * .6 - 60, "DRAW SCHEDULE", 24, "#6a4a18", font="VT323", anchor="middle") + T(580, h * .6 + 20, "FULL DRAW - Y302", 26, "#8a1a22", font="VT323", anchor="middle")
    s, z = shot_bust("iona", h, dict(eyes="normal", mouth="flat", brow="sharp"), CO, side=-1, s=1.45)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 17, 44)])


# ---------------------------------------------------------------- P25
def p25():
    h = 600
    g = loc_ledger_vault(W, h, seed=25) + dim(h, .45, "#06050c")
    s, z = shot_close("iona", h, dict(eyes="wide", mouth="flat", brow="worried", look=(-2, 2)), DU, side=1)
    return panel(h, g + s + vignette(W, h, .55), zone=z, at=[(5, 6, 42), (5, 36, 42)])


# ---------------------------------------------------------------- P26
def p26():
    h = 560
    g = mood_bg("dusk", h, seed=26) + dim(h, .5, "#06050c")
    g += ledger(400, h * .52, 680, 440, lines=4, seed=26, hot=3)
    g += rglow(400, h * .75, 220, "#ff6a5a", .15)
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(6, 4, 88)])


# ---------------------------------------------------------------- P27
def p27():
    h = 440
    g = vgrad(W, h, [(0, "#16101a"), (1, "#06050c")])
    g += R(40, 120, 720, 200, "#e8e4ec", stroke="#5a5060", sw=3)
    g += T(400, 238, "Acceptable losses: 300.", 56, "#8a1a22", font="VT323", anchor="middle")
    g += R(60, 262, 680, 6, "#8a1a22", op=.6)
    g += rglow(400, 230, 400, "#ff3a3a", .12) + vignette(W, h, .7)
    return panel(h, g, zone="bottom", at=[])


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = loc_ledger_vault(W, h, seed=28) + dim(h, .3, "#06050c")
    s, z = shot_hero("iona", "iona", h, dict(eyes="half", mouth="grit", brow="angry"), DU, x=260)
    g += s
    for i in range(5):
        g += P(f"M {440 + i * 14} {h * .5:.0f} l {16 - i * 6} {-30 + i * 22}", stroke="#d8c0a0", sw=3, op=.8)
    g += R(420, h * .5 - 6, 380, 22, "#4a3a30") + R(420, h * .5 + 16, 380, 6, "#000", op=.4)
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(60, 3, 36), (56, 20, 40), (56, 34, 40)])


# ---------------------------------------------------------------- P29
def p29():
    h = 620
    g = loc_ledger_vault(W, h, seed=29) + dim(h, .55, "#06050c")
    pg = R(-300, -130, 600, 260, "#d8d0b8", stroke="#2a2018", sw=3) + R(-300, -130, 20, 260, "#3a1a1a")
    pg += T(-250, -60, "SNUFFING REGISTER - Y312", 30, "#4a2a18", font="VT323") + T(-250, 6, "CALLOWAY, WREN", 52, "#1a1410", font="VT323")
    pg += P("M -240 60 Q -180 30 -120 62 Q -60 90 0 50", stroke="#1a1a5a", sw=4)
    g += G(pg, 380, h * .5, 1, rot=-3)
    g += shot_hand(h, "relaxed", x=560, y=h * .6, s=1.9, ang=-60, skin=BRASS, lit=DU)[0]
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 48), (4, 16, 48)])


# ---------------------------------------------------------------- P30
def p30():
    h = 600
    g = vgrad(W, h, [(0, "#0a1020"), (1, "#141c30")])
    for i in range(5):
        g += R(20 + i * 150, 40, 120, 340, "#1a2236", stroke="#0a0e1a", sw=2)
        for k in range(6):
            g += R(28 + i * 150, 60 + k * 54, 104, 40, "#2a3450", op=.8)
    g += rglow(400, 120, 340, "#6ab0ff", .35) + P("M 400 0 L 400 80", stroke="#0a0e1a", sw=3) + P("M 360 120 L 440 120 L 420 84 L 380 84 Z", "#bfe6ff", op=.9)
    g += R(0, h * .72, W, h * .28, "#2a1c14") + R(0, h * .72, W, 8, "#6a5a48", op=.5)
    g += R(420, h * .66, 260, 150, "#d8d4c0", stroke="#2a2018", sw=2, rot=-4) if False else ""
    s, z = shot_bust("hask", h, dict(eyes="half", mouth="flat", hl=False), COLD, side=-1, s=1.5)
    g += s + R(360, h * .76, 300, 120, "#e8e0c8", stroke="#2a2018", sw=2) + T(380, h * .76 + 40, "CALLOWAY, WREN", 30, "#2a2018", font="VT323")
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 4, 42)])


def chip(x, y, s=1, glow=True, rot=0):
    g = ""
    if glow:
        g += rglow(0, 0, 90, "#9a6cff", .5)
    # a sharp shard of the black lantern-glass: three facets, a violet edge glow and a white glint
    g += P("M -40,10 L -22,-30 L 18,-38 L 44,-6 L 30,26 L -10,32 Z", "#1c1626", stroke="#b48cff", sw=2.4, flt=None)
    g += P("M -22,-30 L 18,-38 L 6,-6 L -14,-2 Z", "#3c3256") + P("M 18,-38 L 44,-6 L 30,26 L 6,-6 Z", "#120d1a") + P("M -40,10 L -14,-2 L 6,-6 L 30,26 L -10,32 Z", "#2a2238")
    g += P("M -22,-30 L 18,-38 L 44,-6 L 30,26 L -10,32 L -40,10 Z", stroke="#b48cff", sw=1.6, flt="glow")
    g += P("M -14,-2 L 6,-6 L 30,26 M 6,-6 L 18,-38", stroke="#7a68a8", sw=1, op=.7)
    g += P("M -18,-24 L 10,-33 L 4,-16 Z", "#ffffff", op=.9) + P("M -36,8 L -28,-6 L -26,6 Z", "#d8c8ff", op=.7)
    g += P("M 14,2 L 22,14", stroke="#b48cff", sw=1.6, op=.9, flt="glow")
    return G(g, x, y, s, rot=rot)


def badge(x, y, s=1, rot=0):
    g = R(-120, -70, 240, 140, "#c8a048", stroke="#4a3010", sw=4, rx=10) + R(-110, -60, 220, 120, "none", stroke="#6a4a18", sw=2, rx=6)
    g += T(0, -12, "BREACH CREW NINE", 28, "#2a1a08", font="VT323", anchor="middle") + T(0, 30, "CALLOWAY, J.", 30, "#2a1a08", font="VT323", anchor="middle")
    return G(g, x, y, s, rot=rot)


def roof_bg(h, seed, glow="#6a5aff"):
    return loc_rooftops(W, h, seed=seed, towers=3, glow=glow, rings=False)


# ---------------------------------------------------------------- P31
def p31():
    h = 520
    g = vgrad(W, h, [(0, "#0a1020"), (1, "#141c30")]) + rglow(400, 200, 400, "#6ab0ff", .2)
    pg = R(-360, -150, 720, 300, "#e0d8c0", stroke="#2a2018", sw=3)
    pg += T(-330, -90, "CALLOWAY, WREN - OBSERVATIONS", 28, "#4a3a28", font="VT323")
    for i in range(3):
        pg += R(-330, -60 + i * 28, 620 - i * 80, 5, "#8a7a5a", op=.5)
    pg += R(-340, 40, 680, 70, "#ffd56b", op=.35) + T(-330, 62, "Snuffing observation: Subject wept continuously.", 28, "#8a1a22", font="VT323") + T(-330, 94, "Begged. Had to be carried past the Sluice.", 28, "#8a1a22", font="VT323")
    g += G(pg, 400, 240, 1, rot=-2) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 15, 50)])


# ---------------------------------------------------------------- P32
def p32():
    h = 640
    g = loc_wickworks(W, h, seed=32) + R(0, 0, W, h, "#fff0d8", op=.08)
    s, z = shot_two("june", "wren", h, dict(eyes="wide", mouth="smile", brow="soft"), dict(JH, eyes="half"), light_for("white"), swap=True)
    g += s + badge(250, 360, .9, rot=-8)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(3, 3, 36), (3, 14, 50)])


# ---------------------------------------------------------------- P33
def p33():
    h = 460
    g = loc_wickworks(W, h, seed=33) + dim(h, .55, "#10081a")
    g += badge(400, h * .5, 1.15, rot=-4)
    g += shot_hand(h, "hold", x=300, y=h * .6, s=2.4, ang=20, glove=True, lit=DU)[0]
    return panel(h, g + vignette(W, h, .55), zone="top", at=[])


# ---------------------------------------------------------------- P34
def p34():
    h = 620
    g = vgrad(W, h, [(0, "#0a0614"), (1, "#14102a")])
    g += army(400, h * .5, 18, .26, .3, seed=34) + tom(400, h * .62, .5, .25)
    s, z = shot_close("wren", h, dict(JH, eyes="wide", look=(0, 0)), DU, side=0)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 3, 44), (56, 3, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 560
    g = loc_wickworks(W, h, seed=35) + dim(h, .25, "#10081a")
    s, z = shot_bust("wren", h, dict(JH, eyes="normal", mouth="o", brow="worried"), DU, side=-1, s=1.6)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[])


# ---------------------------------------------------------------- P36
def p36():
    h = 440
    g = loc_wickworks(W, h, seed=36) + dim(h, .45, "#10081a")
    g += shot_hand(h, "open", x=300, y=h * .5, s=2.6, ang=60, glove=True, lit=DU)[0]
    g += badge(560, h * .5, .8, rot=6)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[])


# ---------------------------------------------------------------- P37
def p37():
    h = 580
    g = loc_wickworks(W, h, seed=37) + dim(h, .3, "#10081a")
    s, z = shot_close("june", h, dict(eyes="normal", mouth="frown", brow="sharp"), DU, side=1)
    g += s + badge(200, h - 120, .55, rot=-6) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 6, 44)])


# ---------------------------------------------------------------- P38
def p38():
    h = 640
    g = vgrad(W, h, [(0, "#0a0814"), (1, "#14102a")]) + rglow(400, 300, 400, "#4a3a8a", .18)
    s, z = shot_bust("wren", h, dict(JH, eyes="normal", mouth="open", brow="worried", sweat=True), VI, side=0, s=1.8)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 18, 50)])


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_wickworks(W, h, seed=39) + dim(h, .3, "#10081a")
    s, z = shot_bust("june", h, dict(eyes="normal", mouth="flat", brow="soft"), DU, side=1, s=1.6)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 44), (3, 22, 44), (3, 44, 44), (62, 82, 24)])


# ---------------------------------------------------------------- P40
def p40():
    h = 680
    g = roof_bg(h, 40)
    g += R(0, h * .78, W, h * .22, "#14101c") + R(0, h * .78, W, 10, "#6a5a78", op=.5)
    s, z = shot_back("wren", h + 120, rim="#b48cff", x=330, s=1.5)
    g += s + R(0, h * .88, W, h * .12, "#0a0810") + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 3, 30)])


# ---------------------------------------------------------------- P41
def p41():
    h = 600
    g = roof_bg(h, 41) + R(0, h * .8, W, h * .2, "#14101c") + R(0, h * .8, W, 8, "#6a5a78", op=.5)
    g += G(back_head("wren", rim="#b48cff"), 560, h * .84 - 250 * .9 + 20, .9)
    g += shadow(180, h * .95, 70) + F("solenne", "solenne", 180, h * .95, .5, NI, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(48, 3, 40)])


# ---------------------------------------------------------------- P42
def p42():
    h = 560
    g = roof_bg(h, 42) + R(0, h * .78, W, h * .22, "#14101c") + R(0, h * .78, W, 8, "#6a5a78", op=.5)
    g += shadow(260, h * .96, 70) + F("solenne", "solenne", 260, h * .96, .5, NI, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += G(back_head("wren", rim="#b48cff"), 640, h * .84 - 250 * .7 + 20, .7)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P43
def p43():
    h = 440
    g = vgrad(W, h, [(0, "#10142a"), (1, "#06060c")]) + rglow(600, 60, 300, "#6a5aff", .2)
    g += R(0, h * .6, W, h * .4, "#2a2630") + R(0, h * .6, W, 12, "#7a7088", op=.7) + R(0, h * .6 + 12, W, 4, "#000", op=.5)
    g += chip(420, h * .56, 1.5)
    g += shot_hand(h, "relaxed", x=260, y=h * .5, s=1.8, ang=70, glove=False, skin="#e9e3ec", lit=NI)[0]
    return panel(h, g + vignette(W, h, .5), zone="top", at=[])


def ledge(h, y=.78):
    return R(0, h * y, W, h * (1 - y), "#14101c") + R(0, h * y, W, 10, "#6a5a78", op=.5)


# ---------------------------------------------------------------- P44
def p44():
    h = 460
    g = roof_bg(h, 44) + ledge(h, .74)
    g += G(back_head("wren", rim="#b48cff"), 250, h * .8 - 250 * .8 + 20, .8)
    g += G(back_head("solenne", rim="#bfe6ff"), 560, h * .8 - 250 * .8 + 20, .8)
    g += chip(405, h * .79, 1.3) + rglow(405, h * .79, 140, "#9a6cff", .25)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = roof_bg(h, 45) + dim(h, .45, "#06060e")
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="flat"), NI, side=-1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(52, 40, 36)])


# ---------------------------------------------------------------- P46
def p46():
    h = 580
    g = vgrad(W, h, [(0, "#0a0c1a"), (1, "#14102a")])
    g += R(0, h * .7, W, h * .3, "#2a2630") + R(0, h * .7, W, 10, "#7a7088", op=.6)
    g += chip(560, h * .84, 1.6)
    s, z = shot_close("wren", h, dict(JH, eyes="normal", look=(2, 5), brow="soft"), NI, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P47
def p47():
    h = 520
    g = vgrad(W, h, [(0, "#0a0c1a"), (1, "#06060c")])
    top = clipg(0, 0, W, 230, hd("wren", 400, 250, 5.2, dict(JH, eyes="normal", look=(0, 2)), NI))
    g += top + R(0, 230, W, 290, "#0a0814")
    g += P("M 120,420 L 190,250 L 400,236 L 620,300 L 690,450 L 520,500 L 220,500 Z", "#e8e4ec", stroke="#6a6070", sw=4)
    g += clipg(120, 250, 570, 250, hd("wren", 400, 330, 3.6, dict(JH, eyes="normal", glow="#9a6cff"), VI)) + P("M 120,420 L 190,250 L 400,236 L 620,300 L 690,450 L 520,500 L 220,500 Z", "#9a6cff", op=.25)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P48
def p48():
    h = 620
    g = roof_bg(h, 48) + dim(h, .3, "#06060e")
    for i in range(7):
        y = 60 + i * 80
        g += P(f"M {-20} {y} Q 300 {y - 24} 820 {y + 10}", stroke="#cfe0ff", sw=2, op=.25)
    s, z = shot_bust("wren", h, dict(JH, eyes="half", look=(-3, 0)), NI, side=1, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(3, 3, 30)])


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = roof_bg(h, 49) + ledge(h, .8)
    g += R(60, h * .52, 130, h * .3, "#1a1420", stroke="#3a2a48", sw=3) + R(70, h * .55, 110, h * .27, "#050308")
    g += shadow(500, h * .96, 80) + F("wren", "wren", 500, h * .96, .55, NI, dict(JH, eyes="half"), flip=True)
    g += G(back_head("solenne", rim="#bfe6ff"), 650, h * .98 - 250 * .8 + 20, .8)
    g += chip(660, h * .93, .5, glow=True)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P50
def p50():
    h = 600
    g = roof_bg(h, 50) + ledge(h, .8) + dim(h, .25, "#06060e")
    g += R(500, h * .5, 110, h * .3, "#1a1420", stroke="#3a2a48", sw=3) + R(508, h * .53, 94, h * .27, "#050308")
    g += F("wren", "wren", 556, h * .8, .2, NI, dict(JH, eyes="half"))
    s, z = shot_back("solenne", h, rim="#bfe6ff", x=230, s=1.7)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 4, 46), (48, 16, 46)])


# ---------------------------------------------------------------- P51
def p51():
    h = 640
    g = roof_bg(h, 51) + dim(h, .5, "#06060e")
    s, z = shot_bust("solenne", h, dict(eyes="closed", mouth="flat", brow="soft"), NI, side=1, s=1.5)
    g += s
    g += chip(570 - 170 + 170, h - 90, .8)
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 4, 40), (3, 18, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 520
    g = vgrad(W, h, [(0, "#0a0c1a"), (1, "#14142a")])
    g += P("M 0,520 L 0,200 Q 200,110 400,180 Q 600,110 800,200 L 800,520 Z", "#e4e6f0", stroke="#6a7088", sw=3)
    g += P("M 360,180 L 400,330 L 440,180", stroke="#9a9ab0", sw=3)
    g += rglow(400, 300, 190, "#9a6cff", .45) + C(400, 300, 20, "#c0a0ff", op=.7, flt="glow")
    g += shot_hand(h, "open", x=400, y=330, s=2.2, ang=-90, skin="#f0e6ee", lit=NI)[0]
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 48), (4, 17, 48), (4, 30, 48)])


# ---------------------------------------------------------------- P53
def p53():
    h = 640
    g = loc_stairwell(W, h, seed=53) + dim(h, .25, "#06060e")
    g += shot_hand(h, "fist", x=440, y=h * .55, s=2.6, ang=-20, glove=True, lit=DU)[0]
    for i in range(4):
        g += P(f"M {350 + i * 40} {h * .36 + i * 14:.0f} l 26 -30 l 14 34 Z", "#0a0a10", stroke="#3a3a50", sw=2)
    g += P(f"M 330 {h * .38:.0f} L 520 {h * .34:.0f}", stroke="#6a6a80", sw=3, op=.6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (4, 80, 50)])


# ---------------------------------------------------------------- P54
def p54():
    h = 600
    g = vgrad(W, h, [(0, "#0a0614"), (1, "#14102a")])
    g += shot_hand(h, "fist", x=300, y=h * .55, s=2.6, ang=-10, glove=True, lit=DU)[0]
    for i in range(3):
        g += P(f"M {250 + i * 40} {h * .4:.0f} l 22 -26 l 14 30 Z", "#0a0a10", stroke="#3a3a50", sw=2)
    g += shot_hand(h, "open", x=520, y=h * .3, s=2.4, ang=-60, glove=False, skin="#e9e3ec", lit=DU)[0]
    g += rglow(300, h * .5, 200, "#9a6cff", .15) + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(8, 58, 84)])


# ---------------------------------------------------------------- P55
def p55():
    h = 640
    g = loc_stairwell(W, h, seed=55) + mist(0, 0, W, h, n=10, color="#6b45c9", op=.3, seed=55)
    s, z = shot_close("wren", h, dict(JH, eyes="pin", mouth="grit", brow="worried", sweat=True), VI, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[])


# ---------------------------------------------------------------- P56
def p56():
    h = 760
    g = vgrad(W, h, [(0, "#10142a"), (1, "#2a2a4a")])
    g += particles(0, 0, W, h * .5, n=40, color="#ffffff", rmax=1.4, seed=56)
    g += C(600, 120, 46, "#f4f0ff", op=.9, flt="glow") + rglow(600, 120, 260, "#cfe0ff", .3)
    g += harvest_bell(300, 120, .75, glow="#cfe0ff")
    g += R(0, 560, W, 200, "#10101c")
    wf = R(0, 0, W, h, "#0a0814") 
    g += P(f"M 0 0 L {W} 0 L {W} {h} L 0 {h} Z M 90 70 L 710 70 L 710 560 L 90 560 Z", "#0e0c18", extra=' fill-rule="evenodd"')
    g += R(90, 70, 620, 490, "none", stroke="#3a3248", sw=10) + R(396, 70, 8, 490, "#3a3248")
    g += hudw(520, 600, 230, ["HARVEST", "5 DAYS"], "#c9a5ff", 30)
    s, z = shot_back("wren", h + 140, rim="#b48cff", x=170, s=1.2)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 14, 40)])
