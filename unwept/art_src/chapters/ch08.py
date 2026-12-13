"""Chapter 8: Counterfeit. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck

JH = dict(hl=False, mouth="flat")
DU, VI, RA, FI, NI, MO = None, light_for("violet"), light_for("rain"), light_for("fire"), light_for("night"), light_for("screen")
CO = light_for("white")
_EX = dict(wren=JH, otto=dict(brow="worried", eyes="normal", mouth="smile"), dorian=dict(brow="angry", mouth="grit"))


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    """full figure with a canonical look (each distinct look is stored once per page)"""
    ex = expr if expr is not None else _EX.get(key)
    g = _ck.fig(key, fkey, x, ground, s, ex, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def fogband(h, y, th, op=.5, col="#8a7aa8", seed=1):
    """soft horizontal fog bank"""
    return R(0, y - th / 2, W, th, col, op=op * .6, flt="blur30") + mist(-80, y - th / 2, W + 160, th, n=6, color=col, op=op, seed=seed, rmin=90, rmax=220)


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def window_card(x, y, w, lines, col="#9a7bff", size=26):
    """a small status window drawn in the art"""
    hh = 24 + (size + 6) * len(lines)
    g = R(x, y, w, hh, "#0a0818", rx=8, op=.92, stroke=col, sw=3)
    g += "".join(T(x + 16, y + 14 + size + i * (size + 6), ln, size, "#e8e0ff", font="VT323") for i, ln in enumerate(lines))
    return g + rglow(x + w / 2, y + hh / 2, w * .7, col, .15)


def wrack(h=700, face=None):
    """ENVY-WRACK: thin, stooped glossy black wax figure (origin at feet), blank wax face or another person's face rippling over it."""
    def make():
        s = h / 1000
        sil = human_silhouette(h, "#07050c")
        g = G(human_silhouette(h, "#5a4a80"), -5 * s, -4 * s, 1, op=.7) + sil
        g += E(-30 * s, -h + 380 * s, 8 * s, 120 * s, "#c9b5ff", op=.18, rot=8)
        g += E(0, -h + 62 * s, 42 * s, 54 * s, "#0d0a16", stroke="#2a2040", sw=2)
        g += E(-14 * s, -h + 40 * s, 10 * s, 20 * s, "#cdbbff", op=.3)
        return G(g, 0, 0, 1, rot=3, sx=.9)
    out = reuse("wrack", (h,), make)
    if face:
        s = h / 1000
        k = .62 * s * 1.05
        fc = hd(face, 0, -h + 62 * s, k, dict(eyes="dead", mouth="flat"), dict(rim="#8a6acc", amb="#0a0814", amb_t=.55, shade="#10081c"), body=False)
        out += G(fc + E(0, -h + 70 * s, 44 * s, 56 * s, "#120c1e", op=.38), 0, 0, 1, rot=3, sx=.9)
    return out


def lantern_glow(x, y, r=240, col="#ffb060", op=.4):
    return rglow(x, y, r, col, op)


# ---------------------------------------------------------------- P1
def p1():
    h = 560
    g = loc_great_hall(W, h, seed=1, hy=.74) + R(0, 0, W, h, "#ffb890", op=.1)
    g += R(60, h * .54, 680, 24, "#3a2c20", stroke="#120a06", sw=3) + R(60, h * .54 + 24, 680, 40, "#1c120c")
    g += F("x_auditor", "x_auditor", 250, h * .54 + 12, .27, DU) + F("x_auditor", "x_auditor", 550, h * .54 + 12, .27, DU)
    g += F("x_auditor", "x_auditor", 400, h * .54 + 18, .31, DU)
    crowd = [("x_student_m", "x_student_m"), ("x_student_f", "x_student_f"), ("x_student_lantern", "x_student_lantern"), ("x_student_beacon", "x_student_beacon")]
    for i, (k, fk) in enumerate(crowd):
        g += repeat(F(k, fk, 0, 0, 1, DU), [(60 + i * 90 + j * 360, h * (.96 + .03 * (j % 2)), .22) for j in range(2)])
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 620
    g = loc_great_hall(W, h, seed=2, hy=.74) + R(0, 0, W, h, "#1a0a2a", op=.35)
    s, z = shot_close("x_auditor", h, dict(mouth="flat", brow="flat"), DU, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(4, 6, 44), (4, 34, 44)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = loc_great_hall(W, h, seed=3, hy=.7) + R(0, 0, W, h, "#1a0a2a", op=.35)
    g += F("x_auditor", "x_auditor", 560, h * .55, .26, DU)
    g += lantern_glow(560, h * .3, 200, "#6ab8ff", .3)
    sil = human_silhouette(300, "#0a0812")
    g += repeat(sil, [(110, h * .88, .62), (250, h * .9, .66, True), (660, h * .9, .64), (740, h * .86, .6, True), (180, h * .94, .7)])
    s, _ = shot_back("wren", h, "#b48cff", x=400, s=1.5, cloth="#5a4a60")
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 36), (60, 3, 36), (4, 20, 46)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = mood_bg("dusk", h, seed=4) + rglow(560, h * .4, 280, "#8a5cff", .25)
    s, z = shot_close("wren", h, JH, DU, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(50, 6, 46), (60, 36, 24), (50, 50, 46)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = loc_dorm(W, h, seed=5, night=True)
    g += R(60, h * .48, 330, 130, "#3a3048", rx=8, stroke="#0a0710", sw=3)
    g += hd("wren", 170, h * .56, .85, dict(hl=False, mouth="flat", look=(0, -5)), NI, rot=-90)
    g += R(520, h * .5, 220, 12, "#4a3220", stroke="#120a06", sw=3) + R(530, h * .5 + 12, 10, 120, "#1a1008")
    g += F("otto", "otto", 600, h * .86, .27, NI, dict(eyes="normal", mouth="flat", brow="worried"))
    g += R(560, h * .38, 70, 60, "#d8cdb0", op=.5) + dim(h, .3, "#050610") + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 2, 44), (4, 18, 44), (4, 34, 44)])


# ---------------------------------------------------------------- P6
def p6():
    h = 620
    g = loc_dorm(W, h, seed=6, night=True) + dim(h, .3, "#050610")
    s, z = shot_bust("otto", h, dict(eyes="normal", mouth="open", brow="soft"), NI, side=-1, s=1.6)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(48, 5, 48)])


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = loc_dorm(W, h, seed=7, night=True) + dim(h, .3, "#050610")
    s, z = shot_two("wren", "otto", h, dict(hl=False, mouth="flat", eyes="half"), dict(eyes="normal", mouth="open", brow="worried"), NI, swap=False)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 3, 44), (50, 14, 44), (4, 28, 44), (4, 40, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    g = loc_tinder_alley(W, h, seed=8)
    g += E(560, h * .86, 150, 36, "#030308") + E(560, h * .86, 110, 24, "#0a0a18", stroke="#6a5a48", sw=3)
    g += P(f"M 470 {h * .86} L 650 {h * .86}", stroke="#6a5a48", sw=3) + P(f"M 560 {h * .83} L 560 {h * .895}", stroke="#6a5a48", sw=3)
    g += R(70, h * .22, 240, 120, "#12101a", stroke="#3a3248", sw=3)
    g += T(90, h * .22 + 40, "RAT PATROL", 38, "#e8e4d8", font="VT323") + T(90, h * .22 + 78, "NO ENTRY AFTER", 30, "#e8e4d8", font="VT323") + T(90, h * .22 + 108, "10TH BELL", 30, "#e8e4d8", font="VT323")
    g += F("wren", "wren", 290, h * .98, .5, NI, JH)
    g += G(crumb(.45), 322, h * .98 - 305, 1)
    g += dim(h, .2, "#050610") + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 3, 44), (52, 16, 44), (52, 36, 30), (52, 56, 36)])


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = loc_sewer_tunnel(W, h, seed=9, pipes=False)
    g += R(300, 0, 10, h * .6, "#4a4036", stroke="#0a0810", sw=2) + R(420, 0, 10, h * .6, "#4a4036", stroke="#0a0810", sw=2)
    g += "".join(R(300, y, 130, 8, "#6a5a48", stroke="#0a0810", sw=1.5) for y in range(30, int(h * .6), 52))
    g += lantern_glow(380, h * .55, 360, "#ffc878", .45)
    s, z = shot_back("wren", h, "#ffc878", x=360, s=1.15, cloth="#5a4a60")
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(60, 4, 34)])


# ---------------------------------------------------------------- P10
def p10():
    h = 1100
    g = loc_sewer_tunnel(W, h, seed=10, pipes=True)
    g += lantern_glow(400, h * .9, 280, "#ffc878", .35)
    g += F("wren", "wren", 400, h * .96, .2, VI, JH)
    g += mist(0, h * .5, W, h * .4, n=6, color="#6a5a9a", op=.15, seed=10) + vignette(W, h, .7)
    return panel(h, g, zone="top")


def wrack_big(cx, cy, s, face=None, h=700):
    """ENVY-WRACK scaled so its head centre lands at (cx, cy)."""
    return G(wrack(h, face), cx, cy + s * h * .938, s)


def pipe_h(y, th, x0=-20, x1=820, frost=True):
    """a horizontal brass-banded pipe"""
    g = R(x0, y, x1 - x0, th, "#4a3a3a", stroke="#0a0810", sw=4) + R(x0, y + th * .08, x1 - x0, th * .12, "#d8b878", op=.35)
    g += R(x0, y + th * .78, x1 - x0, th * .22, "#050308", op=.5)
    for x in range(40, x1, 190):
        g += R(x, y - 6, 34, th + 12, "#b08a48", stroke="#2a1a08", sw=3) + R(x + 5, y - 4, 7, th + 8, "#f0d890", op=.4)
    if frost:
        g += R(x0, y, x1 - x0, th * .5, "#e8f4ff", op=.22, flt="blur6") + particles(0, y, W, th, n=30, color="#ffffff", rmax=2, seed=int(y), op=.6)
    return g


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = loc_sewer_tunnel(W, h, seed=11, pipes=False) + dim(h, .35)
    g += pipe_h(180, 260)
    s, _ = shot_hand(h, "relaxed", x=400, y=330, s=3.0, ang=-8, glove=True, lit=VI)
    g += s + lantern_glow(560, 120, 300, "#ffc878", .3)
    g += P("M 40 150 Q 120 120 200 150 M 560 120 Q 640 90 720 120", stroke="#9a7bff", sw=3, op=.35, flt="blur6")
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 3, 30), (4, 74, 44), (4, 86, 44)])


# ---------------------------------------------------------------- P12
def p12():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=12, pipes=False) + dim(h, .4)
    g += R(430, 0, 230, h, "#4a3a3a", stroke="#0a0810", sw=4) + R(445, 0, 30, h, "#d8b878", op=.3)
    g += "".join(R(420, y, 250, 36, "#b08a48", stroke="#2a1a08", sw=3) for y in (80, 300, 520))
    g += R(430, 0, 230, h, "#e8f4ff", op=.12, flt="blur6")
    s, z = shot_close("wren", h, dict(hl=False, eyes="closed", mouth="flat"), VI, side=-1, tilt=-4)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 82, 40)])


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = loc_sewer_tunnel(W, h, seed=13, pipes=True) + dim(h, .3)
    s, z = shot_bust("wren", h, dict(hl=False, mouth="flat", eyes="normal", brow="flat"), VI, side=1, s=1.5)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(4, 4, 40), (4, 20, 40), (4, 36, 44), (4, 54, 30)])


# ---------------------------------------------------------------- P14
def p14():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=14, pipes=True, vp=(.5, .5)) + dim(h, .2)
    g += repeat(human_silhouette(300, "#2a2230"), [(400, h * .72, .42)])
    g += E(400, h * .72, 70, 8, "#9a7bff", op=.3, flt="blur6")
    g += rglow(400, h * .5, 200, "#8a7aff", .15) + fogband(h, h * .62, 120, .3, seed=14)
    s, _ = shot_back("wren", h, "#ffc878", x=220, s=1.0, cloth="#5a4a60")
    g += s + vignette(W, h, .7)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=15, pipes=False) + dim(h, .45) + rglow(400, 280, 300, "#8a5cff", .25)
    wl = dict(rim="#8a6acc", amb="#0a0814", amb_t=.5, shade="#10081c")
    ex = dict(eyes="dead", mouth="flat")
    g += hd("x_elder", 440, 290, 2.5, ex, wl) + dim(h, 0)
    g += G(hd("x_child", 380, 300, 2.5, ex, wl), 0, 0, 1, op=.5) + G(hd("x_citizen_m", 410, 285, 2.5, ex, wl), 0, 0, 1, op=.5)
    g += hd("x_citizen_f", 400, 290, 2.5, ex, wl, body=True) * 0
    g += G(hd("x_citizen_f", 390, 290, 2.5, ex, wl), 0, 0, 1, op=.6)
    g += E(400, 300, 190, 230, "#0a0612", op=.35) + P("M 300 480 Q 310 560 300 620 M 500 470 Q 490 560 505 620", stroke="#0a0612", sw=8, op=.8)
    return panel(h, g + vignette(W, h, .65), zone="bottom", at=[(8, 84, 40)])


# ---------------------------------------------------------------- P16
def p16():
    h = 760
    g = mood_bg("violet", h, seed=16) + loc_sewer_tunnel(W, h, seed=16, pipes=False) * 0
    g = loc_sewer_tunnel(W, h, seed=16, pipes=False) + dim(h, .3, "#1a0a3a") + rglow(400, h * .5, 340, "#8a5cff", .35)
    g += G(wrack(760), 400, h - 20, 1) + mist(0, h * .7, W, h * .3, n=6, color="#8a5cff", op=.25, seed=16) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_sewer_tunnel(W, h, seed=17, pipes=True) + dim(h, .35)
    g += wrack_big(240, 230, 1.5, "x_citizen_f", 700) + G(wrack(700), 0, 0, 0)
    s, _ = shot_bust("wren", h, dict(hl=False, mouth="smirk", brow="flat", eyes="half"), VI, side=1, s=1.3)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 46), (56, 36, 36)])


# ---------------------------------------------------------------- P18
def p18():
    h = 600
    g = loc_sewer_tunnel(W, h, seed=18, pipes=False) + dim(h, .4) + rglow(400, 260, 320, "#8a5cff", .25)
    g += wrack_big(400, 260, 3.0, "wren", 700) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 84, 34)])


# ---------------------------------------------------------------- P19
def p19():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=19, pipes=True) + dim(h, .3) + lantern_glow(400, h * .8, 340, "#ffc878", .3)
    g += E(250, h * .96, 120, 14, "#000", op=.5) + E(560, h * .96, 120, 14, "#000", op=.5)
    g += F("wren", "wren", 250, h * .96, .58, VI, JH)
    g += G(wrack(700, "wren"), 560, h * .96, .86, sx=-.86)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 3, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=20, pipes=True) + dim(h, .3) + lantern_glow(400, h * .8, 340, "#ffc878", .25)
    g += G(F("wren", "wren", 330, h * .96, .58, VI, JH), 0, 0, 1, op=.25)
    g += F("wren", "wren", 250, h * .96, .58, VI, JH)
    g += G(G(wrack(700, "wren"), 560, h * .96, .86, sx=-.86), 0, 0, 1, op=.25)
    g += G(wrack(700, "wren"), 640, h * .96, .86, sx=-.86)
    g += window_card(250, 40, 300, ["MIMIC DELAY: 6f"], "#ffcf6a", 30)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 82, 70)])


def bread(x, y, s=1, rot=0):
    g = E(0, 0, 44, 28, "#c8883a", stroke="#5a3410", sw=3) + P("M -26 -10 Q 0 -24 26 -10", stroke="#f0c070", sw=3, op=.7)
    g += P("M -10 -20 L -4 -4 M 6 -22 L 12 -6", stroke="#7a4a1a", sw=2.5, op=.7)
    return G(g, x, y, s, rot=rot)


WAX = dict(rim="#8a6acc", amb="#0a0814", amb_t=.5, shade="#10081c")


def clipped(h, y0, y1, inner):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="0" y="{y0}" width="{W}" height="{y1 - y0}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'


# ---------------------------------------------------------------- P21
def p21():
    h = 600
    g = loc_sewer_tunnel(W, h, seed=21, pipes=True) + dim(h, .4)
    g += bread(235, 250, 1.7, rot=-10)
    s1, _ = shot_hand(h, "hold", x=235, y=300, s=3.0, ang=-6, glove=True, lit=VI)
    s2, _ = shot_hand(h, "open", x=570, y=330, s=3.0, ang=6, skin="#17111f", lit=VI, side=-1)
    g += s1 + s2 + rglow(570, 300, 160, "#8a5cff", .2) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P22
def p22():
    h = 660
    g = loc_sewer_tunnel(W, h, seed=22, pipes=False) + dim(h, .4) + rglow(400, 270, 320, "#8a5cff", .3)
    g += wrack_big(400, 280, 3.0, "x_citizen_m", 700)
    ex = dict(eyes="wide", mouth="open")
    g += G(hd("x_child", 440, 285, 2.2, ex, WAX, body=False), 0, 0, 1, op=.4) + G(hd("x_elder", 360, 290, 2.2, ex, WAX, body=False), 0, 0, 1, op=.35)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(6, 76, 46), (56, 88, 20)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = loc_sewer_tunnel(W, h, seed=23, pipes=False) + dim(h, .4) + rglow(400, 280, 340, "#ff5a8a", .22)
    ex = dict(eyes="pin", mouth="cough")
    g += wrack_big(400, 300, 3.0, "x_citizen_f", 700)
    g += G(hd("x_elder", 400, 300, 2.5, ex, WAX, body=False), 0, 0, 1, op=.45) + cracks(400, 300, n=9, length=150, color="#b98cff", seed=23, sw=3)
    s, _ = shot_impact(h, 400, 300, "#d8ccff")
    g += s + vignette(W, h, .6)
    return panel(h, dutch(g, h, -5), zone="top")


# ---------------------------------------------------------------- P24
def p24():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=24, pipes=True) + dim(h, .3) + lantern_glow(400, h * .9, 300, "#ffc878", .3)
    s, z = shot_hero("wren", "wren", h, dict(hl=False, mouth="grit", brow="sharp"), VI, x=330)
    g += s + speed_lines(330, h * .4, W, h, n=30, r0=260, color="#c9a5ff", op=.25, seed=24) + vignette(W, h, .6)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=25, pipes=True) + dim(h, .35) + lantern_glow(300, h * .9, 300, "#ffc878", .3)
    g += F("wren", "wren", 170, h * .96, .5, VI, JH)
    g += G(wrack(700, "wren"), 570, h * .98, .9, rot=-9, sx=-.9) + speed_lines(450, h * .5, W, h, n=36, r0=200, color="#ffffff", op=.3, seed=25)
    g += window_card(250, 330, 310, ["COMMIT", "WINDOW OPEN: FRAME 1/3"], "#ff7a8a", 26) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 16, 50)])


# ---------------------------------------------------------------- P26
def p26():
    h = 620
    g = loc_sewer_tunnel(W, h, seed=26, pipes=False) + dim(h, .45) + rglow(560, h * .45, 300, "#8a5cff", .3)
    g += F("wren", "wren", 170, h * .96, .55, VI, JH)
    g += G(wrack(700), 590, h * .98, .86)
    g += P(f"M 240 {h * .52} Q 380 {h * .35} 560 {h * .4}", stroke="#8a5cff", sw=22, op=.5, flt="blur6")
    g += P(f"M 240 {h * .52} Q 380 {h * .35} 560 {h * .4}", stroke="#050308", sw=12)
    g += knot(560, h * .4, 34, "#b78cff", seed=26) + speed_lines(560, h * .4, W, h, n=30, r0=60, color="#d8ccff", op=.5, seed=26)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 14, 46)])


# ---------------------------------------------------------------- P27
def p27():
    h = 640
    g = loc_sewer_tunnel(W, h, seed=27, pipes=False) + dim(h, .4) + rglow(400, h * .6, 300, "#8a5cff", .25)
    g += clipped(h, 0, h * .66, G(wrack(700, "x_elder"), 560, h * .98, .86))
    g += E(560, h * .8, 200, 46, "#07050c", stroke="#5a4a80", sw=2) + E(540, h * .78, 90, 10, "#cdbbff", op=.2)
    g += F("wren", "wren", 210, h * .96, .58, VI, dict(hl=False, mouth="grit"))
    g += knot(330, h * .55, 24, "#b78cff", seed=27) + P(f"M 330 {h * .55} Q 440 {h * .5} 520 {h * .55}", stroke="#050308", sw=7)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 34), (52, 3, 44)])


# ---------------------------------------------------------------- P28
def p28():
    h = 640
    g = mood_bg("rain", h, seed=28) + loc_tinder_alley(W, h, seed=28) * 0 + dim(h, 0)
    g += R(0, h * .72, W, h * .28, "#10121c") + R(0, h * .72, W, 6, "#8a9ab8", op=.25)
    g += rglow(600, h * .5, 260, "#ffd56b", .3)
    car = R(470, h * .46, 260, 110, "#d8a838", rx=14, stroke="#2a1a08", sw=4) + R(490, h * .5, 70, 50, "#2a1a08", op=.6) + R(580, h * .5, 70, 50, "#2a1a08", op=.6)
    car += "".join(C(x, h * .72, 34, "#1a1008", stroke="#d8a838", sw=5) for x in (520, 690))
    g += car
    g += F("x_citizen_m", "x_citizen_m", 230, h * .94, .6, RA, dict(eyes="normal", mouth="grit", brow="angry", wet=True))
    g += rain(W, h, n=220, color="#b8c8e6", op=.3, seed=28) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(10, 80, 70)])


# ---------------------------------------------------------------- P29
def p29():
    h = 780
    g = loc_sewer_tunnel(W, h, seed=29, pipes=False) + dim(h, .4) + rglow(250, 480, 260, "#b78cff", .4)
    s, z = shot_close("wren", h, dict(hl=False, eyes="half", mouth="flat", look=(-4, 3)), VI, side=1)
    g += s
    hs, _ = shot_hand(h, "hold", x=240, y=470, s=2.6, ang=0, glove=True, lit=VI)
    g += hs + knot(250, 440, 44, "#b78cff", seed=29) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(3, 3, 44), (3, 22, 44)])


# ---------------------------------------------------------------- P30
def p30():
    h = 560
    g = loc_sewer_tunnel(W, h, seed=30, pipes=True) + dim(h, .45) + rglow(400, 260, 260, "#8a5cff", .3)
    s, _ = shot_hand(h, "fist", x=400, y=260, s=3.4, ang=0, glove=True, lit=VI)
    g += s + particles(250, 100, 300, 300, n=24, color="#c9a5ff", rmax=3, seed=30) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(4, 70, 50), (4, 84, 52)])


def monocle(x, y, r=60, tag=True):
    g = C(x, y, r, "#cfe6ff", op=.22) + C(x, y, r, "none", stroke="#b08a48", sw=12) + C(x, y, r + 6, "none", stroke="#2a1a08", sw=3)
    g += P(f"M {x - r * .5} {y - r * .4} Q {x - r * .2} {y - r * .7} {x + r * .1} {y - r * .7}", stroke="#fff", sw=4, op=.6)
    g += P(f"M {x + r * .7} {y + r * .8} Q {x + r * 1.2} {y + r * 1.4} {x + r * 1.0} {y + r * 2.0}", stroke="#b08a48", sw=3)
    return g


def table(y, h, col="#5a3a22"):
    return R(-10, y, W + 20, h - y + 10, col, stroke="#2a1a10", sw=3) + R(-10, y, W + 20, 8, "#d8a870", op=.4)


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = loc_dorm(W, h, seed=31, night=True) + dim(h, .3, "#050610")
    g += R(30, h * .56, 250, 110, "#3a3048", rx=8, stroke="#0a0710", sw=3) + hd("otto", 100, h * .62, .6, dict(eyes="closed", mouth="open", brow="soft"), NI, rot=-90)
    s, _ = shot_bust("wren", h, dict(hl=False, mouth="flat", eyes="half", look=(-3, 4)), NI, side=1, s=1.5)
    g += s
    hs, _ = shot_hand(h, "hold", x=420, y=h * .62, s=1.7, ang=0, glove=True, lit=NI)
    g += hs + monocle(430, h * .5, 36)
    g += R(470, h * .56, 120, 50, "#e8dcb8", stroke="#6a5a38", sw=2) + T(478, h * .56 + 18, "READ YOUR OWN", 14, "#2a1a08") + T(478, h * .56 + 34, "GRADE! 2 COPPERS", 14, "#2a1a08")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P32
def p32():
    h = 700
    g = loc_dorm(W, h, seed=32, night=True) + dim(h, .45, "#050610")
    cid = uid("mc")
    g += f'<defs><clipPath id="{cid}"><circle cx="400" cy="250" r="200"/></clipPath></defs>'
    inner = R(200, 50, 400, 400, "#0a1224") + rglow(400, 250, 200, "#bfe6ff", .3)
    inner += hd("wren", 400, 280, .75, dict(hl=False, mouth="flat"), CO)
    inner += window_card(250, 90, 300, ["WREN CALLOWAY", "UNLIT -- --"], "#bfe6ff", 30)
    g += f'<g clip-path="url(#{cid})">{inner}</g>' + C(400, 250, 200, "none", stroke="#b08a48", sw=22) + C(400, 250, 212, "none", stroke="#1a1008", sw=4)
    g += P("M 560 380 Q 640 450 600 560", stroke="#b08a48", sw=6) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 66, 84)])


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = loc_dorm(W, h, seed=33, night=True) + dim(h, .4, "#050610")
    s, z = shot_close("wren", h, dict(hl=False, mouth="flat", brow="flat", eyes="half"), NI, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 8, 44), (4, 34, 44)])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = loc_dining_hall(W, h, seed=34, hy=.45) + dim(h, .15, "#2a0a00")
    g += F("dorian", "dorian", 200, h * 1.12, .72, FI, dict(brow="flat", mouth="flat", eyes="half"))
    g += F("otto", "otto", 560, h * 1.1, .7, FI, dict(eyes="normal", mouth="smile", brow="soft"), flip=True)
    g += F("wren", "wren", 700, h * 1.1, .7, FI, JH)
    g += table(h * .8, h) + C(250, h * .8 + 6, 30, "#ffd56b", op=.5, flt="blur14") + E(250, h * .8 + 10, 22, 6, "#ffd56b", op=.9, flt="glow")
    g += E(670, h * .86, 40, 10, "#d8d0c0", op=.8) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(32, 84, 38)])


# ---------------------------------------------------------------- P35
def p35():
    h = 640
    g = loc_dining_hall(W, h, seed=35, hy=.45, students=False) + dim(h, .3, "#2a0a00")
    s, z = shot_two("otto", "dorian", h, dict(eyes="normal", mouth="smile", brow="soft", blush=True), dict(eyes="pin", mouth="grit", brow="angry", sweat=True), FI, swap=False)
    g += s + R(60, h * .86, 340, 40, "#d8e8f0", op=.85, stroke="#6a7a88", sw=3) + R(70, h * .84, 320, 30, "#e8f4ff", op=.7)
    g += vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 3, 50), (50, 20, 46)])


# ---------------------------------------------------------------- P36
def p36():
    h = 560
    g = loc_dining_hall(W, h, seed=36, hy=.45, students=False) + dim(h, .35, "#2a0a00")
    s, z = shot_close("otto", h, dict(eyes="wide", mouth="open", brow="soft", blush=True), FI, side=-1, tilt=4)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(48, 8, 48)])


# ---------------------------------------------------------------- P37
def p37():
    h = 1000
    g = loc_dining_hall(W, h, seed=37, hy=.45, students=False) + dim(h, .45, "#080a1a")
    g += hd("dorian", 230, 380, 2.4, dict(eyes="pin", mouth="open", brow="angry", sweat=True), RA)
    g += G(window_card(380, 150, 380, ["DORIAN ASHGRAVE", "LANTERN", "Lv 44"], "#ffcf6a", 40), 0, 0, 1)
    g += speed_lines(520, 300, W, h, n=70, r0=240, color="#ffe9a8", op=.35, seed=37) + rain(W, h, n=100, color="#b8c8e6", op=.2, seed=37)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(52, 70, 30), (6, 78, 60)])


# ---------------------------------------------------------------- P38
def p38():
    h = 440
    g = loc_dining_hall(W, h, seed=38, hy=.45, students=False) + dim(h, .3, "#10081a")
    g += hd("wren", 230, 300, 1.3, dict(hl=False, mouth="flat", eyes="half", look=(0, 5)), DU)
    g += R(400, 330, 140, 70, "#e8dcc0", rx=30, op=.9) + R(60, 360, 350, 90, "#5a3a22")
    g += R(600, 260, 160, 56, "#8a5cff", rx=6, op=.25, stroke="#ffcf6a", sw=2) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_dining_hall(W, h, seed=39, hy=.45, students=False) + dim(h, .2, "#2a0a00")
    g += hd("wren", 700, 250, .7, dict(hl=False, mouth="smile", eyes="half"), FI)
    g += hd("otto", 220, 330, 1.5, dict(eyes="wide", mouth="smile", brow="soft", blush=True, welling=True), FI)
    g += table(h * .78, h) + hd("dorian", 560, h * .78 + 30, .95, dict(eyes="closed", mouth="grit", brow="angry"), FI, rot=-30, body=False)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (52, 3, 44), (52, 16, 44)])


# ---------------------------------------------------------------- P40
def p40():
    h = 640
    g = loc_classroom(W, h, seed=40)
    g += repeat(human_silhouette(300, "#0a0812"), [(120, h * .9, .5), (250, h * .92, .52), (700, h * .9, .5, True), (590, h * .92, .52), (40, h * .96, .6)])
    g += F("x_instructor", "x_instructor", 250, h * .86, .5, DU)
    lx = 470
    g += "".join(P(f"M {lx} {h * .5} L {lx + d} {h * .86}", stroke="#4a3220", sw=7) for d in (-60, 0, 60))
    g += E(lx, h * .48, 40, 40, "#b08a48", stroke="#2a1a08", sw=5) + C(lx, h * .48, 28, "#bfe6ff", op=.45) + R(lx - 14, h * .5 + 36, 28, 22, "#b08a48")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 54)])


# ---------------------------------------------------------------- P41
def p41():
    h = 480
    g = loc_classroom(W, h, seed=41) + dim(h, .1)
    g += repeat(human_silhouette(300, "#0a0812"), [(90, h * .86, .5), (170, h * .9, .52), (640, h * .88, .5, True), (730, h * .9, .52)])
    g += F("solenne", "solenne", 300, h * .98, .4, DU, dict(eyes="normal", mouth="flat", brow="flat"))
    g += F("otto", "otto", 420, h * 1.0, .42, DU) + F("wren", "wren", 520, h * 1.0, .42, DU, JH)
    g += table(h * .84, h, "#4a3220") + vignette(W, h, .5)
    return panel(h, g, zone="top")


def lens_stand(x, y, r=60, s=1.0):
    """a brass reading lens on a wooden tripod"""
    g = "".join(P(f"M {x} {y} L {x + d * s} {y + 340 * s}", stroke="#4a3220", sw=10 * s) for d in (-90, 0, 90))
    g += C(x, y, r * s + 10, "none", stroke="#b08a48", sw=16 * s) + C(x, y, r * s, "#bfe6ff", op=.35) + C(x, y, r * s + 18, "none", stroke="#1a1008", sw=3)
    g += P(f"M {x - r * s * .5} {y - r * s * .4} Q {x - r * s * .2} {y - r * s * .7} {x + r * s * .1} {y - r * s * .7}", stroke="#fff", sw=5, op=.6)
    return g + R(x - 16 * s, y + r * s + 14, 32 * s, 26 * s, "#b08a48", stroke="#1a1008", sw=2)


def proj(x, y, w, lines, col="#bfe6ff", glitch=False, size=34):
    g = window_card(x, y, w, lines, col, size)
    if glitch:
        g += G(window_card(x + 14, y - 6, w, lines, "#ff7a8a", size), 0, 0, 1, op=.35)
    return g


# ---------------------------------------------------------------- P42
def p42():
    h = 640
    g = loc_classroom(W, h, seed=42) + dim(h, .15)
    g += lens_stand(180, h * .4, 70, 1.2) + rglow(180, h * .4, 200, "#bfe6ff", .2)
    s, z = shot_bust("wren", h, dict(hl=False, mouth="grit", eyes="normal", brow="worried", sweat=True), VI, side=1, s=1.6)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 4, 40), (3, 30, 30)])


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = loc_classroom(W, h, seed=43) + dim(h, .35)
    g += P(f"M 150 {h * .74} L 280 90 L 780 90 L 780 360 Z", "#bfe6ff", op=.1, flt="blur6")
    g += proj(300, 110, 440, ["WREN CALLOWAY", "UNLIT -- --"], "#bfe6ff", False, 40)
    g += lens_stand(150, h * .72, 40, .5) + F("x_instructor", "x_instructor", 80, h * .98, .32, DU)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30)])


# ---------------------------------------------------------------- P44
def p44():
    h = 560
    g = loc_classroom(W, h, seed=44) + dim(h, .45, "#10081a")
    g += proj(160, 130, 480, ["WREN CALLOWAY", "LANTERN", "Lv 44"], "#ffcf6a", True, 44)
    g += R(0, 250, W, 5, "#fff", op=.4) + R(0, 330, W, 4, "#ff7a8a", op=.35)
    s, _ = shot_impact(h, 400, 250, "#ffe9a8")
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(60, 4, 30)])


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = loc_classroom(W, h, seed=45) + dim(h, .3, "#10081a")
    g += repeat(human_silhouette(300, "#0a0812"), [(80, h * .84, .55), (200, h * .86, .56), (650, h * .84, .55), (740, h * .86, .57, True), (130, h * .96, .7), (690, h * .98, .72)])
    g += rglow(420, h * .6, 190, "#ffd56b", .25) + F("solenne", "solenne", 420, h * .98, .42, DU, dict(eyes="wide", mouth="flat", brow="flat"))
    g += table(h * .86, h, "#4a3220") + R(450, h * .86 - 4, 40, 4, "#fff", op=.7) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 560
    g = loc_classroom(W, h, seed=46) + dim(h, .2)
    g += R(160, h * .64, 480, 36, "#5a3a22", stroke="#120a06", sw=3, rot=0) if False else R(160, h * .7, 480, 36, "#5a3a22", stroke="#120a06", sw=3)
    g += hd("otto", 420, 260, 1.5, dict(eyes="closed", mouth="open", brow="soft"), DU, rot=-68)
    g += speed_lines(420, 260, W, h, n=36, r0=220, color="#fff", op=.28, seed=46) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 60, 30)])


# ---------------------------------------------------------------- P47
def p47():
    h = 520
    g = loc_classroom(W, h, seed=47) + dim(h, .4, "#10081a")
    g += proj(160, 110, 480, ["WREN CALLOWAY", "UNLIT -- --"], "#bfe6ff", False, 44)
    g += R(0, 260, W, 3, "#ff7a8a", op=.25) + lens_stand(100, h * .9, 40, .45)
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(66, 4, 24)])


# ---------------------------------------------------------------- P48
def p48():
    h = 620
    g = loc_classroom(W, h, seed=48) + dim(h, .25)
    g += lens_stand(620, h * .45, 70, 1.15)
    s, z = shot_bust("x_instructor", h, dict(eyes="closed", mouth="flat", brow="soft"), DU, side=-1, s=1.55)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(4, 4, 38)][:0] + [(50, 4, 46)])


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = loc_classroom(W, h, seed=49) + dim(h, .3, "#10081a")
    g += hd("wren", 240, 330, 1.8, dict(hl=False, mouth="flat", eyes="half", look=(2, 4)), VI) + table(h * .86, h, "#4a3220")
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 44), (52, 36, 44)])


# ---------------------------------------------------------------- P50
def p50():
    h = 620
    g = R(0, 0, W, h, "#2a1c14") + rglow(400, 300, 420, "#ffcf8a", .25)
    g += R(120, 40, 560, 540, "#e8dcc0", stroke="#6a5a38", sw=4, rx=4) + "".join(R(150, 100 + i * 34, 500, 1.5, "#8aa0c0", op=.6) for i in range(14))
    ink = "#2a2438"
    g += T(160, 130, "60.00 x5", 36, ink, font="VT323") + T(160, 200, "11 frames", 36, ink, font="VT323") + T(160, 270, "It tripped", 36, ink, font="VT323")
    g += T(160, 400, "LANTERN -- 44?", 54, "#8a1a2a", font="VT323") + P("M 150 420 L 560 420", stroke="#8a1a2a", sw=3)
    pen = P("M 640 140 L 520 400", stroke="#1a1008", sw=14) + P("M 520 400 L 500 440", stroke="#bfa860", sw=6)
    g += pen + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P51
def p51():
    h = 640
    g = loc_wickworks(W, h, seed=51) + dim(h, .0)
    g += F("june", "june", 280, h * .98, .66, CO, dict(eyes="half", mouth="grit", brow="sharp"))
    g += particles(380, h * .6, 160, 120, n=40, color="#ffe9a8", rmax=3, seed=51) + rglow(420, h * .7, 110, "#ffd56b", .5)
    g += F("wren", "wren", 700, h * .98, .5, CO, JH)
    g += mist(0, h * .3, W, 300, n=5, color="#e8e0d0", op=.2, seed=51) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


def city_map(x, y, w, h, seed=1, stop=True):
    """a wall map of the city with red pressure lines that run out toward the Pale and stop"""
    from random import Random
    rnd = Random(seed)
    g = R(x, y, w, h, "#d8c8a0", stroke="#3a2a18", sw=5) + R(x + 6, y + 6, w - 12, h - 12, "#e8dab4")
    for i in range(10):
        g += P(f"M {x + rnd.uniform(20, w - 20):.0f} {y + rnd.uniform(20, h - 20):.0f} L {x + rnd.uniform(20, w - 20):.0f} {y + rnd.uniform(20, h - 20):.0f}", stroke="#8a7a5a", sw=1.5, op=.5)
    cx, cy = x + w * .3, y + h * .55
    for i in range(7):
        ex = x + w * (.7 + .02 * (i % 3))
        ey = y + h * (.15 + i * .11)
        g += P(f"M {cx + rnd.uniform(-30, 30):.0f} {cy + rnd.uniform(-30, 30):.0f} Q {x + w * .5:.0f} {ey + 30:.0f} {ex:.0f} {ey:.0f}", stroke="#c02a2a", sw=4)
    g += P(f"M {x + w * .74} {y + 12} L {x + w * .74} {y + h - 12}", stroke="#2a1a08", sw=3) + E(x + w * .88, y + h * .5, w * .1, h * .4, "#2a2438", op=.6)
    return g


def board_list(x, y, rows, hot):
    g = R(x, y, 380, 40 + 36 * len(rows), "#e8dcc0", stroke="#3a2a18", sw=4)
    g += T(x + 16, y + 30, "DISCREPANCY SWEEP -- FIRST-YEARS", 22, "#2a1a08", font="VT323")
    for i, r in enumerate(rows):
        yy = y + 68 + i * 36
        if i == hot:
            g += R(x + 8, yy - 24, 364, 32, "#c02a2a", op=.25) + P(f"M {x + 16} {yy + 6} L {x + 360} {yy + 6}", stroke="#c02a2a", sw=3)
        g += T(x + 16, yy, r, 26, "#2a1a08", font="VT323")
    return g


ROWS = ["DAY 7 -- HOLLOWAY, SOLENNE", "DAY 8 -- WEXLEY, OTTO", "DAY 9 -- CALLOWAY, WREN", "DAY 10 -- ASHGRAVE, DORIAN"]


# ---------------------------------------------------------------- P52
def p52():
    h = 660
    g = loc_wickworks(W, h, seed=52) + city_map(400, 60, 360, 300, 52)
    s, z = shot_bust("june", h, dict(eyes="normal", mouth="open", brow="soft"), CO, side=-1, s=1.55)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 42), (4, 26, 42)][:0] + [(44, 3, 52), (44, 38, 52)])


# ---------------------------------------------------------------- P53
def p53():
    h = 560
    g = R(0, 0, W, h, "#2a1c14") + city_map(60, 40, 680, 480, 53) + rglow(640, 280, 160, "#c02a2a", .25) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P54
def p54():
    h = 560
    g = loc_sewer_tunnel(W, h, seed=54, pipes=True) + dim(h, .35)
    g += pipe_h(130, 150, frost=True)
    g += hd("wren", 600, 400, .9, dict(hl=False, mouth="flat", eyes="normal", look=(-3, 0)), VI) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 70, 52)][:0] + [(4, 68, 50)])


# ---------------------------------------------------------------- P55
def p55():
    h = 560
    g = loc_wickworks(W, h, seed=55) + dim(h, .2)
    g += R(150, 330, 500, 200, "#2a2a30", stroke="#0a0810", sw=4) + "".join(P(f"M {200 + i * 70} 340 L {240 + i * 70 + (i % 3) * 14} 250", stroke="#b8b8c8", sw=9) for i in range(6))
    g += G(crumb(1.1), 400, 400, 1) + R(150, 400, 500, 130, "#3a3a46", stroke="#0a0810", sw=4) + R(150, 400, 500, 8, "#8a8a98", op=.5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 34)])


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = loc_wickworks(W, h, seed=56) + dim(h, .1)
    g += repeat(human_silhouette(300, "#0a0812"), [(690, h * .88, .62)])
    g += F("june", "june", 330, h * .98, .66, CO, dict(eyes="half", mouth="smirk", brow="flat", look=(5, 0)), flip=True)
    g += R(420, h * .86, 170, 70, "#3a3a46", stroke="#0a0810", sw=3) + R(420, h * .86, 170, 8, "#8a8a98", op=.5)
    g += E(490, h * .88, 10, 6, "#fff", op=.9) + E(520, h * .88, 10, 6, "#fff", op=.9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P57
def p57():
    h = 600
    g = loc_wickworks(W, h, seed=57) + dim(h, .45, "#10081a")
    s, z = shot_close("wren", h, dict(hl=False, mouth="flat", eyes="half", look=(4, 0)), VI, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(50, 4, 46), (50, 22, 46), (50, 40, 40), (50, 54, 40)][:4])


# ---------------------------------------------------------------- P58
def p58():
    h = 660
    g = loc_corridor(W, h, seed=58) + dim(h, .4, "#050610")
    g += R(330, 80, 440, 40 + 36 * 4 + 40, "#2a1c14", stroke="#0a0604", sw=6) + board_list(360, 110, ROWS, 2)
    s, _ = shot_back("wren", h, "#7a9cff", x=170, s=1.35, cloth="#4a4a60")
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P59
def p59():
    h = 480
    g = R(0, 0, W, h, "#2a1c14") + R(40, 40, 720, 380, "#e8dcc0", stroke="#3a2a18", sw=5)
    g += T(70, 130, "DAY 8 -- WEXLEY, OTTO", 44, "#7a6a4a", font="VT323") + T(70, 330, "DAY 10 -- ASHGRAVE", 44, "#7a6a4a", font="VT323")
    g += R(50, 160, 700, 90, "#c02a2a", op=.22) + T(70, 230, "DAY 9 -- CALLOWAY, WREN", 56, "#2a1a08", font="VT323") + P("M 70 245 L 700 245", stroke="#c02a2a", sw=4)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(8, 78, 30)])


# ---------------------------------------------------------------- P60
def p60():
    h = 480
    g = loc_academy_bridge(W, h, seed=60) + dim(h, .1)
    g += F("wren", "wren", 330, h * .86, .3, CO, JH) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 60)])
