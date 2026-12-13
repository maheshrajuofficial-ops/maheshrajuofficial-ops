"""Chapter 14: The Rule-Labyrinth. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck

JH = dict(hl=False, mouth="flat")
FI, DU, NI, CO, RA = light_for("fire"), light_for("dusk"), light_for("night"), light_for("white"), light_for("rain")
WARM = dict(GOLD, rim="#ffc070")
BLU = dict(COLD, rim="#7ac0ff")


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


def crowd(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def win(x, y, w, hh, lines, col="#ffd56b", size=28):
    """In-world floating status window."""
    g = R(x, y, w, hh, "#1a1006", op=.88, stroke=col, sw=3, rx=6) + R(x + 6, y + 6, w - 12, hh - 12, "none", stroke=col, sw=1, op=.4)
    for i, ln in enumerate(lines):
        g += T(x + w / 2, y + 10 + size + i * (size + 6), ln, size, col if i else "#ffffff", font="VT323", anchor="middle")
    return g + rglow(x + w / 2, y + hh / 2, w * .7, col, .18)


def bread(x, y, s=1, rot=0):
    g = E(0, 0, 34, 20, "#c88a48", stroke="#5a3410", sw=2.5) + E(-6, -6, 22, 9, "#e8b070", op=.7)
    g += P("M -14 -8 q 6 6 0 14 M 2 -12 q 6 8 0 18 M 16 -8 q 5 6 0 14", stroke="#7a4a1c", sw=2, op=.7)
    return G(g, x, y, s, rot=rot)


def clipg(x, y, w, h, content):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def lens(x, y, r=90, glow="#5ab0ff"):
    """Auditor-style blue lens housing set in a ceiling."""
    g = rglow(x, y, r * 2.2, glow, .35) + C(x, y, r * 1.25, "#14181e", stroke="#5a6a7a", sw=5)
    g += C(x, y, r, "#0a1018", stroke="#2a3a4a", sw=4) + C(x, y, r * .7, glow, op=.55, flt="glow") + C(x, y, r * .38, "#0a2038", stroke="#bfe6ff", sw=3)
    g += C(x - r * .12, y - r * .12, r * .1, "#ffffff", op=.9)
    for a in range(0, 360, 45):
        g += P(f"M {x + math.cos(math.radians(a)) * r * 1.25:.0f} {y + math.sin(math.radians(a)) * r * 1.25:.0f} l {math.cos(math.radians(a)) * 18:.0f} {math.sin(math.radians(a)) * 18:.0f}", stroke="#5a6a7a", sw=6)
    return g


def coat(x, y, s=1, rot=0):
    """A dark long coat laid out flat/in flight (an object, not a body)."""
    d = "M -70 -40 Q -20 -70 30 -50 L 90 -30 Q 120 0 90 30 L 40 50 Q 0 70 -60 50 Q -100 20 -70 -40 Z"
    g = P(d, "#2a2634", stroke="#0a0810", sw=3) + P("M -50 -20 Q 0 0 60 -10 M -40 20 Q 10 40 60 25", stroke="#4a4258", sw=3, op=.7)
    g += P("M -70 -40 Q -20 -70 30 -50", stroke="#9aa8c0", sw=2, op=.5)
    return G(g, x, y, s, rot=rot)


# ---------------------------------------------------------------- P1
def p1():
    h = 1200
    g = loc_labyrinth(W, h, seed=1, hue="gold", wall=False, hy=.62)
    # maze walls of flame in perspective
    for i, (a, b, yy, t) in enumerate(((60, 330, .66, .5), (470, 740, .66, .5), (200, 600, .56, .42), (90, 280, .78, .56), (520, 710, .78, .56))):
        g += flame_wall(a, b, h * yy, h * t, seed=i + 2)
    # projection window above the entrance
    g += R(150, 90, 500, 270, "#0a0612", op=.82, stroke="#ffd56b", sw=5, rx=10) + rglow(400, 225, 380, "#ffcf8a", .18)
    g += crowd([(190 + i * 62, 340, .45) for i in range(7)], "#2a1a2e", 300)
    g += T(400, 150, "THE GRADING TRIALS - LIVE", 26, "#ffd56b", font="VT323", anchor="middle")
    g += R(330, 170, 140, 80, "#ff8a1a", op=.5, flt="blur6") + C(400, 210, 24, "#ffe0a0", op=.8, flt="glow")
    g += particles(0, 0, W, h * .9, n=34, color="#ffd56b", rmax=2.6, seed=3)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 34, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 640
    g = vgrad(W, h, [(0, "#14101c"), (1, "#2a1a14")]) + R(0, h * .86, W, h * .14, "#0c0812")
    rules = ("TURN NOT LEFT|IN THE GREEN HALL.", "SPEAK NO WORD|IN THE BLUE HALL.", "WALK BACKWARD|AMONG MIRRORS.", "TOUCH NO LANTERN.")
    cols = ("#8aff9a", "#8ac8ff", "#d8c8ff", "#ffb03a")
    for i, (r, c) in enumerate(zip(rules, cols)):
        x0 = 20 + i * 195
        g += rglow(x0 + 90, h * .5, 170, c, .22) + flame_wall(x0, x0 + 180, h * .86, h * (.2 + .06 * (i % 2)), seed=20 + i, text=r, tsize=26)
    g += particles(0, 0, W, h, n=30, color="#ffd56b", rmax=2.2, seed=5)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P3
def p3():
    h = 680
    g = loc_labyrinth(W, h, seed=3, hue="gold", wall=False) + dim(h, .3, "#14081c")
    g += crowd([(80, h * 1.02, .9), (200, h * 1.04, 1.0), (330, h * 1.02, .8, True)], "#0c0812", 300)
    s, z = shot_bust("x_instructor", h, dict(eyes="normal", mouth="flat", brow="sharp"), DU, side=1, s=1.7)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 4, 46), (4, 36, 46), (4, 62, 46)])


# ---------------------------------------------------------------- P4
def p4():
    h = 700
    g = loc_labyrinth(W, h, seed=4, hue="gold", wall=False) + dim(h, .25, "#14081c")
    gy = h * .94
    g += shadow(400, gy, 330, .5)
    g += F("solenne", "solenne", 60, gy, .52, DU, dict(eyes="normal", mouth="flat"))
    g += F("x_student_m", "x_student_m", 150, gy, .46, DU, dict(eyes="wide", mouth="tiny", brow="worried", sweat=True))
    g += F("dorian", "dorian", 300, gy, .55, FI, dict(eyes="normal", mouth="grit", brow="angry"))
    g += F("x_student_lantern", "x_student_lantern", 400, gy, .5, FI, dict(eyes="normal", mouth="smirk"))
    g += F("otto", "otto", 560, gy, .55, WARM, dict(eyes="wide", mouth="open", brow="worried"))
    g += F("wren", "wren", 690, gy, .55, WARM, dict(JH, eyes="half"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 42), (54, 18, 42)])


# ---------------------------------------------------------------- P5
def p5():
    h = 600
    g = loc_labyrinth(W, h, seed=5, hue="gold", wall=False) + dim(h, .4, "#14081c")
    s, z = shot_close("wren", h, dict(JH, eyes="half", look=(2, 2)), DU, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P6
def p6():
    h = 600
    g = loc_labyrinth(W, h, seed=6, hue="gold", wall=False) + dim(h, .4, "#14081c")
    s, z = shot_bust("wren", h, dict(JH, eyes="half", look=(4, 0)), DU, side=-1, s=1.6)
    g += s + win(440, 120, 320, 130, ["WREN CALLOWAY", "UNLIT  --  --"], col="#9ad8ff", size=30)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 520
    g = loc_labyrinth(W, h, seed=7, hue="gold", wall=False) + dim(h, .5, "#14081c")
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", look=(0, 3)), DU)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    g = loc_labyrinth(W, h, seed=8, hue="green", wall=True) + dim(h, .15, "#0a1410")
    s, z = shot_back("wren", h, rim="#8aff9a", x=330, s=1.6)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P9
def p9():
    h = 700
    g = loc_labyrinth(W, h, seed=9, hue="green", wall=False) + R(0, 0, W, h, "#5aff9a", op=.1)
    g += flame_wall(250, 560, h * .6, h * .22, seed=9, text="TURN NOT LEFT|IN THE GREEN HALL.", tsize=28)
    gy = h * .96
    g += shadow(400, gy, 220)
    g += F("otto", "otto", 210, gy, .62, dict(WARM, rim="#8aff9a"), dict(eyes="wide", mouth="o", brow="worried", sweat=True))
    g += F("wren", "wren", 560, gy, .62, dict(WARM, rim="#8aff9a"), dict(JH, eyes="half"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P10
def p10():
    h = 700
    g = loc_labyrinth(W, h, seed=10, hue="green", wall=False)
    g += flame_wall(0, 800, h * .98, h * .12, seed=10, op=.9)
    g += F("otto", "otto", 650, h * .98, .5, FI, dict(eyes="pin", mouth="open", brow="worried"))
    g += F("wren", "wren", 300, h * .98, .66, FI, dict(JH, eyes="half"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 42)])


# ---------------------------------------------------------------- P11
def p11():
    h = 560
    g = loc_labyrinth(W, h, seed=11, hue="green", wall=False) + dim(h, .2, "#0a1410")
    g += flame_wall(0, 800, h * 1.0, h * .08, seed=11, op=.85)
    s, z = shot_hand(h, "open", x=400, y=h * .5, s=3.4, ang=-80, glove=True, lit=FI)
    g += s + particles(0, 0, W, h, n=26, color="#ffd56b", rmax=2.6, seed=11)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = loc_lanternhall(W, h, seed=12) + dim(h, .45, "#14081c")
    g += R(170, 60, 460, 250, "#0a0612", op=.85, stroke="#ffd56b", sw=5, rx=8) + rglow(400, 185, 330, "#ffcf8a", .2)
    g += flame_wall(190, 610, 290, 90, seed=12, op=.6)
    g += F("wren", "wren", 400, 290, .22, FI, dict(JH, eyes="half"))
    g += crowd([(60 + i * 90, h * 1.04 + (i % 2) * 24, .9 + (i % 3) * .08, i % 2 == 0) for i in range(9)], "#0a0610", 300)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P13
def p13():
    h = 640
    g = loc_lanternhall(W, h, seed=13) + dim(h, .3, "#14081c")
    gy = h * .98
    ex = dict(eyes="wide", mouth="open", brow="worried")
    g += F("x_citizen_m", "x_citizen_m", 130, gy, .62, WARM, ex)
    g += F("x_citizen_f", "x_citizen_f", 300, gy, .6, WARM, ex)
    g += F("x_citizen_m", "x_citizen_m", 500, gy, .62, WARM, ex, flip=True)
    g += F("x_citizen_f", "x_citizen_f", 670, gy, .6, WARM, ex, flip=True)
    g += particles(0, 0, W, h, n=20, color="#ffd56b", rmax=2.4, seed=13)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = loc_labyrinth(W, h, seed=14, hue="green", wall=False)
    g += flame_wall(0, 800, h * .98, h * .1, seed=14, op=.5)
    s, z = shot_two("wren", "otto", h, dict(JH, eyes="half"), dict(eyes="wide", mouth="open", brow="worried"), FI, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 44), (52, 20, 44), (52, 33, 44)])


# ---------------------------------------------------------------- P15
def p15():
    h = 760
    g = vgrad(W, h, [(0, "#0a0814"), (1, "#14101c")])
    g += "".join(R(0, y, W, 1, "#2a2438", op=.5) for y in range(0, h, 40)) + "".join(R(x, 0, 1, h, "#2a2438", op=.5) for x in range(0, W, 40))
    walls = [(80, 160, 680, 14), (80, 160, 14, 520), (80, 666, 680, 14), (746, 160, 14, 520),
             (200, 160, 14, 340), (320, 340, 14, 340), (440, 160, 14, 340), (560, 340, 14, 340), (200, 486, 240, 14), (320, 340, 250, 14), (560, 486, 186, 14), (440, 200, 120, 14)]
    for (x, y, w, hh) in walls:
        g += R(x - 3, y - 3, w + 6, hh + 6, "#ffb03a", op=.35, flt="blur6") + R(x, y, w, hh, "#ffcf6a")
    # Jonah's dotted path through walls
    g += P("M 110 230 L 790 230 M 400 230 L 400 420 L 650 420 L 650 600 L 140 600 L 140 400 L 260 400", stroke="#b48cff", sw=5, op=.95, extra='stroke-dasharray="4 12"')
    g += P("M 110 230 L 270 230 L 270 410 L 380 410 L 380 600 L 500 600 L 500 250 L 700 250 L 700 620", stroke="#6aff9a", sw=8, op=.9, flt="glow")
    g += C(110, 230, 12, "#b48cff", flt="glow") + C(700, 620, 14, "#6aff9a", flt="glow")
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P16
def p16():
    h = 780
    g = loc_labyrinth(W, h, seed=16, hue="gold", wall=False) + dim(h, .2)
    g += R(100, h * .84, 600, 6, "#4a8aff", op=.4)
    gy = h * .96
    g += shadow(400, gy, 240)
    g += F("wren", "wren", 250, gy, .52, WARM, dict(JH, eyes="normal"))
    g += F("otto", "otto", 560, gy, .5, WARM, dict(eyes="wide", mouth="open", brow="soft"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (54, 3, 42), (4, 22, 44)])


# ---------------------------------------------------------------- P17
def p17():
    h = 700
    g = loc_labyrinth(W, h, seed=17, hue="blue", wall=False) + R(0, 0, W, h, "#4a9aff", op=.16)
    g += rglow(400, 0, 500, "#7ac0ff", .5)
    g += flame_wall(40, 330, h * .5, h * .12, seed=17, text="SPEAK NO WORD|IN THE BLUE HALL.", tsize=22, op=.9)
    for i in range(7):
        g += P(f"M {50 + i * 115} 0 Q {120 + i * 115} 90 {190 + i * 115} 0", stroke="#9ad8ff", sw=3, op=.6, flt="glow")
    g += shadow(500, h * .96, 140)
    g += F("otto", "otto", 500, h * .96, .62, BLU, dict(eyes="wide", mouth="o", brow="soft"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 60, 24)])


# ---------------------------------------------------------------- P18
def p18():
    h = 700
    g = loc_labyrinth(W, h, seed=18, hue="blue", wall=False) + R(0, 0, W, h, "#4a9aff", op=.12)
    s, z = shot_bust("otto", h, dict(eyes="pin", mouth="grit", brow="worried", sweat=True), BLU, side=1, s=1.8)
    g += s
    g += P("M 560 520 Q 520 430 570 350 Q 620 430 600 520 Z", "#ffb03a", op=.95, flt="glow") + P("M 565 515 Q 545 460 572 410 Q 595 460 590 515 Z", "#fff0a0")
    g += win(40, 360, 300, 110, ["OTTO WEXLEY", "Lv 7 -> 6"], col="#ffd56b", size=30)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 24), (40, 3, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 620
    g = loc_labyrinth(W, h, seed=19, hue="blue", wall=False) + R(0, 0, W, h, "#4a9aff", op=.12)
    g += hd("otto", 530, 300, 2.3, dict(eyes="wide", mouth="open", brow="worried"), BLU)
    s, z = shot_hand(h, "hold", x=250, y=h * .48, s=2.6, ang=0, glove=True, lit=BLU, side=1)
    g += s + bread(400, 340, 1.5, 8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 26), (4, 20, 38), (4, 34, 40)])


# ---------------------------------------------------------------- P20
def p20():
    h = 700
    g = loc_labyrinth(W, h, seed=20, hue="blue", wall=False) + R(0, 0, W, h, "#4a9aff", op=.14)
    for i in range(6):
        g += P(f"M {-20 + i * 150} 0 Q {60 + i * 150} 110 {140 + i * 150} 0", stroke="#9ad8ff", sw=3, op=.55, flt="glow")
    gy = h * .95
    g += shadow(400, gy, 250)
    g += F("wren", "wren", 280, gy, .68, BLU, dict(JH, eyes="half"))
    g += F("otto", "otto", 530, gy, .68, BLU, dict(eyes="pin", mouth="tiny", brow="worried", sweat=True))
    g += bread(528, 150, .8, 0)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P21
def p21():
    h = 760
    g = loc_labyrinth(W, h, seed=21, hue="gold", wall=False, hy=.6) + dim(h, .35, "#080614")
    g += R(250, 150, 300, 420, "#3a2a10", stroke="#ffd56b", sw=6, rx=8) + P("M 250 150 Q 400 60 550 150", "#3a2a10", stroke="#ffd56b", sw=6)
    g += rglow(400, 360, 260, "#ffd56b", .3) + R(396, 150, 8, 420, "#ffd56b", op=.6)
    for i, ln in enumerate(("EACH NIGHT IT IS TAKEN", "FROM YOU, AND YOU THANK", "THE ONE WHO TAKES IT.", "WHAT AM I?")):
        g += T(400, 260 + i * 38, ln, 26, "#fff8d8", font="VT323", anchor="middle", stroke="#6a3a00", sw=4, flt=None)
    gy = h * .97
    g += shadow(400, gy, 200)
    g += F("wren", "wren", 280, gy, .36, NI, dict(JH, eyes="half"))
    g += F("otto", "otto", 520, gy, .34, NI, dict(eyes="normal", mouth="tiny"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = loc_labyrinth(W, h, seed=22, hue="gold", wall=False) + dim(h, .25)
    g += hd("otto", 480, 360, 2.0, dict(eyes="normal", mouth="open", brow="soft"), DU)
    g += bread(250, 440, 1.7, -20)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 38), (4, 32, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 620
    g = loc_labyrinth(W, h, seed=23, hue="gold", wall=False) + dim(h, .5, "#08040e")
    g += R(500, 60, 260, 200, "#3a2a10", op=.6, stroke="#ffd56b", sw=3) + rglow(630, 160, 180, "#ffd56b", .2)
    s, z = shot_close("wren", h, dict(JH, eyes="normal", look=(5, -2)), NI, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 70, 42)])


# ---------------------------------------------------------------- P24
def p24():
    h = 760
    g = vgrad(W, h, [(0, "#2a1a08"), (1, "#0a0610")])
    g += rglow(400, 380, 520, "#fff0b0", .85) + R(300, 150, 200, 460, "#fff8d0", op=.9, flt="blur14")
    g += P("M 300 610 L 40 760 L 760 760 L 500 610 Z", "#ffe8a0", op=.5, flt="blur14")
    g += R(150, 140, 150, 480, "#4a3410", stroke="#ffd56b", sw=5) + R(500, 140, 150, 480, "#4a3410", stroke="#ffd56b", sw=5)
    g += speed_lines(400, 380, W, h, n=70, r0=120, color="#fff8d0", op=.35, seed=24)
    g += F("wren", "wren", 400, h * .96, .3, dict(NI, rim="#ffe8a0"), dict(JH, eyes="half"))
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 85, 56), (4, 3, 30)])


# ---------------------------------------------------------------- P25
def p25():
    h = 660
    g = loc_labyrinth(W, h, seed=25, hue="gold", wall=False) + dim(h, .45, "#14081c")
    s, z = shot_bust("wren", h, dict(JH, eyes="half", look=(0, 4)), DU, side=-1, s=1.6)
    g += dutch(s, h, 7)
    sh, _ = shot_hand(h, "open", x=640, y=h * .62, s=2.6, ang=-90, glove=True, lit=DU)
    g += R(540, 0, 260, h, "#1a1224", op=.8, stroke="#3a3048", sw=3) + sh
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 44)])


# ---------------------------------------------------------------- P26
def p26():
    h = 640
    g = mood_bg("violet", h, seed=26)
    for i in range(14):
        y = 40 + i * 42
        g += R(0, y, W, 4 + (i % 3) * 3, "#b48cff", op=.12 + (i % 4) * .04)
    s, z = shot_bust("wren", h, dict(JH, eyes="half"), VIOL, side=-1, s=1.5)
    g += s + R(0, 0, W, h, "#8a5cff", op=.15) + vlines(W, h, n=30, color="#d8c8ff", op=.2, seed=26)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 8, 48)])


# ---------------------------------------------------------------- P27
def p27():
    h = 760
    g = mood_bg("violet", h, seed=27) + rglow(400, 400, 420, "#8a5cff", .4)
    g += mist(0, h * .3, W, h * .5, n=8, color="#b48cff", op=.2, seed=27)
    g += hd("wren", 400, 460, 1.6, dict(JH, eyes="half"), VIOL)
    g += particles(0, 0, W, h, n=28, color="#d8c8ff", rmax=2.4, seed=27)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 600
    g = loc_labyrinth(W, h, seed=28, hue="gold", wall=False) + dim(h, .5, "#08040e")
    s, z = shot_close("wren", h, dict(JH, eyes="half", mouth="grit", look=(0, 3)), VIOL, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 20, 36), (4, 58, 40)])


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = loc_labyrinth(W, h, seed=29, hue="gold", wall=False) + dim(h, .3)
    s, z = shot_two("otto", "wren", h, dict(eyes="wide", mouth="open", brow="worried"), dict(JH, eyes="half"), DU)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (54, 3, 42)])


# ---------------------------------------------------------------- P30
def p30():
    h = 700
    g = loc_labyrinth(W, h, seed=30, hue="gold", wall=False) + dim(h, .35, "#14081c")
    g += P("M 560 180 Q 700 160 800 220 L 800 560 L 560 520 Z", "#080410") + rglow(700, 380, 260, "#ff5a2a", .45)
    g += P("M 560 180 L 560 520 M 800 220 L 800 560", stroke="#2a2236", sw=6) + speed_lines(700, 380, W, h, n=40, r0=140, color="#ff9a6a", op=.3, seed=30)
    g += F("wren", "wren", 280, h * .95, .62, DU, dict(JH, eyes="wide", look=(6, 0)))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 4, 54)])


# ---------------------------------------------------------------- P31
def p31():
    h = 600
    g = loc_labyrinth(W, h, seed=31, hue="gold", wall=False) + dim(h, .3)
    g += hd("otto", 190, 330, 1.7, dict(eyes="wide", mouth="tiny", brow="worried"), DU)
    g += hd("wren", 620, 330, 1.7, dict(JH, eyes="normal"), DU, flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 30), (62, 3, 34)])


# ---------------------------------------------------------------- P32
def p32():
    h = 700
    g = loc_labyrinth(W, h, seed=32, hue="gold", wall=False) + dim(h, .25)
    g += flame_wall(120, 680, h * .75, h * .22, seed=32, op=.9)
    s, z = shot_back("wren", h, rim="#ffb35a", x=400, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 17, 44)])


# ---------------------------------------------------------------- P33
def p33():
    h = 1000
    g = vgrad(W, h, [(0, "#0a0610"), (.5, "#2a1410"), (1, "#14080c")])
    g += E(400, 560, 380, 250, "#1a1018", stroke="#4a3040", sw=6) + R(0, h * .7, W, h * .3, "#0c0810")
    g += flame_wall(10, 200, h * .72, h * .38, seed=33, text="DO NOT|MOVE.", tsize=26)
    g += flame_wall(600, 790, h * .72, h * .38, seed=34, text="DO NOT|STAND STILL.", tsize=24)
    g += lens(400, 90, 70)
    g += shadow(400, h * .9, 160)
    g += F("dorian", "dorian", 400, h * .9, .78, FI, dict(eyes="pin", mouth="grit", brow="worried", sweat=True))
    for fx, fy in ((380, 500), (430, 540), (400, 470)):
        g += P(f"M {fx - 24} {fy + 40} Q {fx - 36} {fy - 10} {fx} {fy - 60} Q {fx + 36} {fy - 10} {fx + 24} {fy + 40} Z", "#ffb03a", op=.9, flt="glow") + P(f"M {fx - 10} {fy + 36} Q {fx - 14} {fy} {fx} {fy - 24} Q {fx + 14} {fy} {fx + 10} {fy + 36} Z", "#fff0a0")
    g += win(40, 120, 330, 130, ["LANTERN", "Lv 44 > 43 > 42 > 41..."], col="#ffb03a", size=26)
    g += particles(0, 0, W, h, n=26, color="#ffb35a", rmax=2.4, seed=33)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(60, 3, 30)])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = loc_labyrinth(W, h, seed=34, hue="red", wall=False) + dim(h, .35, "#1a0808")
    g += hd("dorian", 450, 360, 2.0, dict(eyes="pin", mouth="sob", brow="worried", sweat=True), FI, rot=-14)
    g += mist(0, h * .5, W, h * .5, n=7, color="#6a5a5a", op=.3, seed=34)
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 38), (4, 38, 38)])


# ---------------------------------------------------------------- P35
def p35():
    h = 760
    g = vgrad(W, h, [(0, "#0a0c14"), (1, "#1a1018")]) + R(0, 0, W, h * .42, "#12161e")
    for i in range(8):
        g += P(f"M {i * 115} 0 L {400 + (i - 3.5) * 40} {h * .4}", stroke="#2a3040", sw=3, op=.6)
    g += lens(400, 190, 120)
    g += P("M 400 300 L 150 760 L 650 760 Z", "#5ab0ff", op=.1)
    g += hd("wren", 230, 600, 1.2, dict(JH, eyes="normal", look=(4, -6)), CO)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 70, 40)])


# ---------------------------------------------------------------- P36
def p36():
    h = 760
    g = vgrad(W, h, [(0, "#06101c"), (1, "#0a1018")])
    g += lens(400, 260, 150)
    for i in range(5):
        r = 190 + i * 55
        g += R(400 - r * 1.1, 560 - r * .45 + i * 22, r * 2.2, r * .9, "none", stroke="#7ac0ff", sw=2, op=.5 - i * .07, rx=10)
    g += hd("dorian", 400, 600, 1.2, dict(eyes="pin", mouth="grit", brow="worried"), dict(CO, rim="#ff9a5a"))
    g += R(240, 510, 320, 190, "#5ab0ff", op=.12, stroke="#bfe6ff", sw=2)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 14, 44), (4, 25, 44)])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = loc_labyrinth(W, h, seed=37, hue="gold", wall=False) + dim(h, .4, "#0a0610")
    s, z = shot_bust("wren", h, dict(JH, eyes="half", look=(0, 0)), DU, side=-1, s=1.7)
    g += s
    sh, _ = shot_hand(h, "relaxed", x=590, y=h * .55, s=2.4, ang=-20, glove=True, lit=DU)
    g += sh + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 6, 44)])


# ---------------------------------------------------------------- P38
def p38():
    h = 760
    g = vgrad(W, h, [(0, "#0a0c14"), (1, "#1a1018")]) + R(0, 0, W, h * .3, "#12161e")
    g += lens(560, 130, 80)
    g += P("M 230 560 Q 400 300 530 170", stroke="#9aa8c0", sw=3, op=.4, extra='stroke-dasharray="8 12"')
    g += coat(380, 340, 1.5, -25)
    g += speed_lines(300, 460, W, h, n=24, r0=300, color="#9aa8c0", op=.2, seed=38)
    g += F("wren", "wren", 230, h * .98, .4, DU, dict(JH, eyes="half"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 600
    g = vgrad(W, h, [(0, "#0a0c14"), (1, "#14161e")])
    g += lens(400, 300, 190, glow="#3a6a9a")
    g += coat(400, 290, 3.3, 0)
    g += P("M 300 300 Q 400 240 500 300", stroke="#5ab0ff", sw=3, op=.6, flt="glow") + rglow(400, 300, 300, "#5ab0ff", .12)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (60, 80, 36)])


# ---------------------------------------------------------------- P40
def p40():
    h = 700
    g = vgrad(W, h, [(0, "#0a0610"), (.5, "#2a1410"), (1, "#14080c")]) + R(0, h * .75, W, h * .25, "#0c0810")
    g += F("dorian", "dorian", 650, h * .86, .32, FI, dict(eyes="pin", mouth="grit", sweat=True))
    g += F("wren", "wren", 330, h * .96, .72, FI, dict(JH, eyes="half"))
    g += flame_wall(380, 800, h * .98, h * .1, seed=40, op=.9) if False else ""
    g += flame_wall(0, 250, h * .98, h * .08, seed=40, op=.95)
    g += particles(0, 0, W, h, n=22, color="#ffb35a", rmax=2.4, seed=40)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 4, 44), (52, 14, 40)])


# ---------------------------------------------------------------- P41
def p41():
    h = 640
    g = loc_labyrinth(W, h, seed=41, hue="red", wall=False) + dim(h, .3, "#1a0808")
    g += hd("dorian", 540, 340, 2.2, dict(eyes="normal", mouth="grit", brow="angry"), FI)
    g += particles(0, 0, W, h, n=18, color="#ffb35a", rmax=2.2, seed=41)
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 34), (4, 38, 40), (4, 64, 40)])


# ---------------------------------------------------------------- P42
def p42():
    h = 660
    g = loc_labyrinth(W, h, seed=42, hue="red", wall=False) + dim(h, .3, "#1a0808")
    inner = hd("dorian", 560, 270, 1.5, dict(eyes="pin", mouth="open", brow="angry"), FI, rot=170) + hd("wren", 250, 400, 1.7, dict(JH, eyes="half", mouth="grit"), FI)
    g += dutch(inner, h, -6) + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[None, (40, 60, 52)])


# ---------------------------------------------------------------- P43
def p43():
    h = 680
    g = loc_labyrinth(W, h, seed=43, hue="red", wall=False) + dim(h, .4, "#0a0408")
    g += hd("dorian", 400, -60, 2.2, dict(eyes="pin", mouth="grit"), FI)
    g += mist(150, 330, 400, 220, n=6, color="#8a7a7a", op=.35, seed=43)
    g += win(430, 330, 320, 130, ["LANTERN", "Lv 39"], col="#9ad8ff", size=34)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 46), (4, 20, 40), (4, 34, 36)])


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = loc_labyrinth(W, h, seed=44, hue="gold", wall=False) + dim(h, .3)
    g += hd("dorian", 420, 320, 2.2, dict(eyes="normal", mouth="open", brow="angry", blush=True), FI, rot=180)
    g += R(0, 0, W, h, "#ff2a2a", op=.06)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(4, 66, 36), (56, 66, 40)])


# ---------------------------------------------------------------- P45
def p45():
    h = 760
    g = loc_labyrinth(W, h, seed=45, hue="gold", wall=False) + dim(h, .2)
    g += P("M 120 760 L 120 220 Q 400 60 680 220 L 680 760", stroke="#4a3a58", sw=40, op=.9)
    g += flame_wall(150, 650, h * .98, h * .3, seed=45, op=.55)
    g += F("wren", "wren", 400, h * .98, .62, FI, dict(JH, eyes="half"))
    g += hd("dorian", 560, 560, 1.0, dict(eyes="pin", mouth="grit", brow="angry"), FI, rot=175)
    g += sfx(560, 150, "BONK!", 70, "#ffd84d", rot=-8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", drop=(3,), at=[(4, 3, 40), (4, 18, 40), (52, 18, 42)])


# ---------------------------------------------------------------- P46
def p46():
    h = 660
    g = loc_labyrinth(W, h, seed=46, hue="gold", wall=False) + dim(h, .3)
    s, z = shot_two("dorian", "wren", h, dict(eyes="normal", mouth="grit", brow="angry"), dict(JH, eyes="normal"), DU, swap=False)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 18, 40), (52, 3, 42)])


# ---------------------------------------------------------------- P47
def p47():
    h = 620
    g = mood_bg("rain", h, seed=47) + dim(h, .3, "#1a0808")
    s, z = shot_close("dorian", h, dict(eyes="normal", mouth="frown", brow="worried"), RA, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(48, 6, 46), (48, 62, 46)])


# ---------------------------------------------------------------- P48
def p48():
    h = 640
    g = vgrad(W, h, [(0, "#0a0e18"), (1, "#14161e")])
    g += lens(400, 260, 170)
    g += R(210, 480, 380, 80, "#2a3040", stroke="#7a8aa0", sw=3) + T(400, 535, "SWEEP DIVISION", 44, "#9ad8ff", font="VT323", anchor="middle", op=.9)
    g += P("M 400 20 l 20 30 l -20 30 l -20 -30 Z", "none", stroke="#9aa8c0", sw=3, op=.7)
    g += rain(W, h, n=60, op=.18)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P49
def p49():
    h = 620
    g = loc_labyrinth(W, h, seed=49, hue="blue", wall=False) + dim(h, .5, "#06080e")
    g += R(200, 160, 400, 260, "#14181e", stroke="#5a6a7a", sw=6)
    for i in range(9):
        g += R(215, 175 + i * 27, 370, 12, "#02040a", stroke="#3a4a5a", sw=1)
    g += R(215, 175, 370, 240, "#5ab0ff", op=.12) + rglow(400, 290, 260, "#5ab0ff", .25)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 46), (50, 60, 46), (4, 80, 40)])


# ---------------------------------------------------------------- P50
def p50():
    h = 700
    g = loc_labyrinth(W, h, seed=50, hue="blue", wall=False) + dim(h, .45, "#06080e")
    g += R(500, 250, 200, 140, "#14181e", stroke="#5a6a7a", sw=5) + "".join(R(510, 262 + i * 24, 180, 9, "#02040a") for i in range(5)) + rglow(600, 320, 160, "#5ab0ff", .25)
    s, z = shot_hero("wren", "wren", h, dict(JH, eyes="half"), dict(CO, rim="#9ad8ff"), x=280)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(48, 4, 48), (48, 16, 48)])


def _exit_bg(h, seed):
    g = loc_labyrinth(W, h, seed=seed, hue="gold", wall=False, hy=.55)
    g += R(300, h * .25, 200, h * .5, "#fff0c8", op=.55, flt="blur14") + rglow(400, h * .5, 300, "#fff0c8", .35)
    return g


# ---------------------------------------------------------------- P51
def p51():
    h = 760
    g = _exit_bg(h, 51) + dim(h, .15)
    g += crowd([(50 + i * 100, h * 1.04 + (i % 2) * 22, .85, i % 2 == 0) for i in range(8)], "#0a0610", 300)
    g += win(500, 60, 280, 130, ["HOLLOWAY - 1st", "RULES BROKEN: 0"], col="#ffd56b", size=28)
    g += shadow(400, h * .9, 110) + F("solenne", "solenne", 400, h * .9, .66, WARM, dict(eyes="normal", mouth="flat"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = mood_bg("rain", h, seed=52) + dim(h, .3, "#1a0e18")
    g += win(40, 40, 320, 110, ["ASHGRAVE", "9th"], col="#ff9a5a", size=36)
    g += rain(W, h, n=60, op=.15)
    g += F("dorian", "dorian", 480, h * .97, .56, RA, dict(eyes="half", mouth="grit", brow="worried"))
    g += F("x_student_lantern", "x_student_lantern", 220, h * .97, .46, RA, dict(eyes="normal", mouth="tiny", look=(-6, 4)), flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P53
def p53():
    h = 700
    g = _exit_bg(h, 53) + dim(h, .2)
    gy = h * .96
    g += shadow(400, gy, 240)
    g += F("wren", "wren", 280, gy, .62, WARM, dict(JH, eyes="half"))
    g += F("otto", "otto", 530, gy, .6, WARM, dict(eyes="normal", mouth="smile"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 16, 40)])


# ---------------------------------------------------------------- P54
def p54():
    h = 660
    g = _exit_bg(h, 54) + dim(h, .15)
    g += hd("otto", 300, 400, 2.0, dict(eyes="normal", mouth="smile", brow="soft"), WARM)
    g += win(500, 320, 240, 100, ["OTTO WEXLEY", "Lv 6"], col="#ffd56b", size=30)
    g += hd("wren", 680, 560, .8, dict(JH, eyes="half", mouth="smile"), WARM, flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 3, 36), (4, 18, 40)])


# ---------------------------------------------------------------- P55
def p55():
    h = 620
    g = _exit_bg(h, 55) + dim(h, .25)
    g += F("solenne", "solenne", 580, h * .97, .56, WARM, dict(eyes="normal", mouth="flat"))
    g += G(R(0, 0, 300, 190, "#e8dcc0", stroke="#2a2018", sw=3) + R(0, 0, 300, 190, "none", stroke="#8a6a3a", sw=1)
           + T(150, 90, "Rules don't burn him.", 30, "#2a2018", font="VT323", anchor="middle")
           + P("M 40 120 L 260 120 M 40 146 L 200 146", stroke="#8a7a5a", sw=2), 60, 360, 1, rot=-5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P56
def p56():
    h = 760
    g = _exit_bg(h, 56) + dim(h, .35, "#08040e")
    g += F("hask", "hask", 520, h * 1.0, .78, dict(RA, rim="#9ad8ff"), dict(eyes="normal", mouth="flat"))
    g += G(back_head("wren", rim="#ffb35a", cloth="#2a2a3a"), 170, h - 250 * 1.3, 1.3)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 16, 36)])


# ---------------------------------------------------------------- P57
def p57():
    h = 640
    g = vgrad(W, h, [(0, "#06080e"), (1, "#14181e")])
    s, z = shot_close("hask", h, dict(eyes="normal", mouth="flat"), dict(RA, rim="#9ad8ff"), side=1)
    g += s + rglow(600, 300, 200, "#5ab0ff", .25) + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(4, 6, 40), (4, 28, 40)])


# ---------------------------------------------------------------- P58
def p58():
    h = 900
    g = loc_labyrinth(W, h, seed=58, hue="blue", wall=False) + dim(h, .45, "#08040e")
    g += F("hask", "hask", 600, h * .6, .3, dict(RA, rim="#9ad8ff"), dict(eyes="normal", mouth="flat"))
    s, z = shot_back("wren", h, rim="#b48cff", x=300, s=1.6)
    g += s + mist(0, h * .3, W, h * .5, n=6, color="#b48cff", op=.18, seed=58)
    g += particles(0, 0, W, h, n=22, color="#d8c8ff", rmax=2.4, seed=58)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 16, 50), (4, 24, 50), (4, 34, 50)])
