"""Chapter 7: It Tripped. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck

JH = dict(hl=False, mouth="flat")
DU, VI, RA, FI = None, light_for("violet"), light_for("rain"), light_for("fire")
_EX = dict(wren=JH, otto=dict(brow="worried", eyes="wide", mouth="o"), iona=dict(brow="flat", mouth="flat"),
           solenne=dict(brow="flat", mouth="flat"), x_vigil=dict(mouth="flat"))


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
    return (R(0, y - th / 2, W, th, col, op=op * .6, flt="blur30") + mist(-80, y - th / 2, W + 160, th, n=6, color=col, op=op, seed=seed, rmin=90, rmax=220))


def fogwall(h, seed=1, op=.8, col="#6a5a8a"):
    """heavy gray-violet fog filling the panel"""
    g = vgrad(W, h, [(0, col), (.5, "#8a7aa8"), (1, col)])
    g = f'<g opacity="{op}">{g}</g>'
    return g + mist(-80, 0, W + 160, h, n=10, color="#b8a8d0", op=.35, seed=seed, rmin=120, rmax=300)


def curtain_glow(x, w, h, op=.7):
    return R(x, 0, w, h, "#f4f0ff", op=op * .6, flt="blur14") + R(x + w * .25, 0, w * .5, h, "#ffffff", op=op, flt="blur6")


def spear(x1, y1, x2, y2, tip=True, col="#5a4028", sw=8):
    """a training spear: shaft from (x1,y1) to (x2,y2), steel point at (x2,y2)"""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    g = P(f"M {x1} {y1} L {x2} {y2}", stroke="#1a1008", sw=sw + 3) + P(f"M {x1} {y1} L {x2} {y2}", stroke=col, sw=sw)
    if tip:
        px, py = -uy, ux
        g += P(f"M {x2 - px * 9:.1f} {y2 - py * 9:.1f} L {x2 + ux * 46 :.1f} {y2 + uy * 46:.1f} L {x2 + px * 9:.1f} {y2 + py * 9:.1f} Z", "#cfd2e0", stroke="#1a1820", sw=2)
    return g


def bread(x, y, s=1, rot=0, bite=False):
    g = E(0, 0, 44, 28, "#c8883a", stroke="#5a3410", sw=3) + P("M -26 -10 Q 0 -24 26 -10", stroke="#f0c070", sw=3, op=.7)
    g += P("M -10 -20 L -4 -4 M 6 -22 L 12 -6", stroke="#7a4a1a", sw=2.5, op=.7)
    if bite:
        g += C(36, -6, 15, "#f4e4b0", stroke="#d8c890", sw=2)
    return G(g, x, y, s, rot=rot)


def window_card(x, y, w, lines, col="#9a7bff"):
    """a small public status window drawn in the art"""
    hh = 24 + 30 * len(lines)
    g = R(x, y, w, hh, "#0a0818", rx=8, op=.9, stroke=col, sw=3)
    g += "".join(T(x + 16, y + 38 + i * 30, ln, 26, "#e8e0ff", font="VT323") for i, ln in enumerate(lines))
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 1000
    g = loc_sluice_gate(W, h, seed=1, horizon=.74)
    g += rain(W, h, n=140, color="#b8c8e6", op=.22, seed=1)
    rows = [(.78, .2), (.85, .24), (.93, .29)]
    kinds = [("x_student_m", "x_student_m"), ("x_student_f", "x_student_f"), ("x_student_lantern", "x_student_lantern"), ("x_student_beacon", "x_student_beacon")]
    for r, (gy, sc) in enumerate(rows):
        pl = {}
        for i in range(7 - r):
            kk = kinds[(i + r) % 4]
            pl.setdefault(kk, []).append((120 + i * (560 / (6 - r)) + (r % 2) * 20, h * gy, sc))
        for (k, fk), places in pl.items():
            g += repeat(F(k, fk, 0, 0, 1, DU), places)
    g += F("wren", "wren", 330, h * .985, .34, DU) + F("otto", "otto", 470, h * .99, .34, DU)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 2, 40), (36, 6, 58)])


# ---------------------------------------------------------------- P2
def p2():
    h = 560
    g = loc_shallows(W, h, seed=2, horizon=.6)
    g += curtain_glow(40, 90, h * .64, .8) + rglow(85, h * .6, 200, "#f4f0ff", .35)
    sil = human_silhouette(300, "#0a0812")
    g += repeat(sil, [(200, h * .86, .55, False), (290, h * .9, .6, False), (400, h * .94, .66, False), (520, h * .98, .72, False), (150, h * .82, .5)])
    g += fogband(h, h * .6, 120, .3, seed=2) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 62, 40), (4, 76, 90)])


# ---------------------------------------------------------------- P3
def p3():
    h = 620
    g = loc_shallows(W, h, seed=3, horizon=.58, posts=False) + curtain_glow(560, 140, h * .62, .7)
    s, z = shot_close("wren", h, JH, DU, side=-1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(48, 8, 48), (48, 40, 48)])


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = loc_shallows(W, h, seed=4, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.35)
    s, z = shot_two("x_vigil", "otto", h, dict(mouth="flat"), dict(eyes="wide", mouth="tiny", brow="worried"), DU)
    g += s + spear(660, h, 610, 150) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 54)])


# ---------------------------------------------------------------- P5
def p5():
    h = 660
    g = loc_shallows(W, h, seed=5, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.4)
    g += hd("otto", 190, 200, 1.0, dict(eyes="normal", mouth="flat", brow="worried", look=(4, 2)), DU)
    s, _ = shot_hand(h, "hold", x=565, y=575, s=2.7, ang=172, glove=True, skin="#e9e3ec", lit=DU)
    g += bread(560, 420, 1.6, rot=-10) + s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 62, 44), (52, 62, 44)])


# ---------------------------------------------------------------- P6
def p6():
    h = 760
    g = loc_shallows(W, h, seed=6, horizon=.56) + R(0, 0, W, h, "#0a0614", op=.3)
    s, z = shot_hero("iona", "iona", h, _EX["iona"], DU, x=250)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(46, 6, 50), (46, 40, 50)])


# ---------------------------------------------------------------- P7
def p7():
    h = 660
    g = loc_shallows(W, h, seed=7, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.4)
    s, z = shot_hero("otto", "otto", h, dict(eyes="normal", mouth="flat", brow="worried"), DU, x=250)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 4, 50)])


# ---------------------------------------------------------------- P8
def p8():
    h = 660
    g = loc_shallows(W, h, seed=8, horizon=.5, posts=False) + R(0, 0, W, h, "#0a0614", op=.55)
    s, z = shot_close("iona", h, dict(eyes="half", brow="flat", mouth="flat", look=(-3, 2)), DU, side=1)
    g += s
    g += R(150, 160, 9, 520, "#2a1a10") + R(152, 160, 3, 520, "#6a4a30", op=.6)
    hs, _ = shot_hand(h, "hold", x=163, y=715, s=2.6, ang=180, skin="#c8923a", lit=DU)
    g += hs + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(3, 5, 40), (3, 35, 40), (3, 52, 40)])


# ---------------------------------------------------------------- P9
def p9():
    h = 560
    g = loc_shallows(W, h, seed=9, horizon=.55) + R(0, 0, W, h, "#0a0614", op=.2)
    sil = human_silhouette(300, "#0a0812")
    g += repeat(sil, [(90, h * .9, .5), (150, h * .93, .52), (210, h * .9, .5, True)])
    g += F("iona", "iona", 560, h * .95, .5, DU, flip=True) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (44, 4, 52), (44, 26, 52)])


# ---------------------------------------------------------------- P10
def p10():
    h = 520
    g = loc_shallows(W, h, seed=10, horizon=.55)
    g += F("solenne", "solenne", 620, h * .66, .2, DU) + F("x_student_f", "x_student_f", 570, h * .67, .2, DU) + F("x_student_m", "x_student_m", 680, h * .67, .2, DU)
    g += F("wren", "wren", 250, h * .98, .36, DU) + F("otto", "otto", 330, h * .96, .36, DU)
    g += F("x_student_lantern", "x_student_lantern", 170, h * .97, .35, DU) + F("x_student_beacon", "x_student_beacon", 410, h * .96, .35, DU)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = loc_shallows(W, h, seed=11, horizon=.55) + R(0, 0, W, h, "#2a1048", op=.3)
    g += repeat(murmur(1.0, 1), [(150, h * .74, .5), (330, h * .8, .6), (520, h * .72, .45)])
    g += repeat(human_silhouette(300, "#0a0812"), [(600, h * .96, .7, True), (690, h * .98, .75, True)])
    g += mist(0, h * .55, W, h * .4, n=6, color="#8a5cff", op=.3, seed=11) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 18, 44)])


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = loc_shallows(W, h, seed=12, horizon=.5) + R(0, 0, W, h, "#2a1048", op=.3)
    g += repeat(human_silhouette(300, "#0a0812"), [(120, h * .8, .6), (260, h * .78, .55)])
    g += G(murmur(1.0, 1), 0, 0, 1.0) and repeat(murmur(1.0, 1), [(180, h * .98, 1.15)])
    g += F("wren", "wren", 600, h * .98, .55, VI)
    g += speed_lines(300, h * .8, W, h, n=30, r0=150, color="#c9a5ff", op=.3, seed=12) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P13
def p13():
    h = 700
    g = loc_shallows(W, h, seed=13, horizon=.5) + R(0, 0, W, h, "#2a1048", op=.25)
    g += repeat(murmur(1.0, -1), [(320, h * .97, 1.0)])
    g += F("wren", "wren", 560, h * .98, .72, VI)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 2, 30), (4, 14, 46), (4, 26, 52)])


# ---------------------------------------------------------------- P14
def p14():
    h = 620
    g = loc_shallows(W, h, seed=14, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.3)
    s, z = shot_two("otto", "wren", h, dict(eyes="wide", mouth="o", brow="worried", sweat=True), JH, DU, swap=False)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(4, 3, 44), (50, 4, 46)])


# ---------------------------------------------------------------- P15
def p15():
    h = 500
    g = loc_shallows(W, h, seed=15, horizon=.5, posts=False) + R(0, 0, W, h, "#2a1048", op=.35)
    g += repeat(murmur(1.0, 1), [(280, h * .97, 1.0)])
    g += spear(800, h * .86, 470, h * .6) + speed_lines(330, h * .6, W, h, n=40, r0=110, color="#ffffff", op=.3, seed=15)
    g += C(460, h * .6, 40, "#fff", op=.4, flt="blur14") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 6, 50)])


# ---------------------------------------------------------------- P16
def p16():
    h = 620
    g = mood_bg("fire", h, seed=16)
    s, z = shot_close("otto", h, dict(eyes="wide", mouth="open", brow="soft", blush=True), FI, side=-1)
    g += s + window_card(470, 410, 300, ["OTTO WEXLEY", "Lv 6 -> 7"], "#ffb35a")
    g += particles(0, 0, W, h, n=30, color="#ffe0a0", rmax=3, seed=16) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 4, 44), (52, 20, 44), (52, 36, 44)])


# ---------------------------------------------------------------- P17
def p17():
    h = 600
    g = loc_shallows(W, h, seed=17, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.4)
    for i, (x, y) in enumerate(((110, 120), (620, 90), (700, 280), (90, 330))):
        g += window_card(x, y, 90, ["Lv"], "#ffd56b") if False else R(x, y, 70, 40, "#ffd56b", rx=6, op=.35, stroke="#ffd56b", sw=2)
    g += repeat(human_silhouette(300, "#0a0812"), [(60, h * .96, .8), (740, h * .96, .8, True), (150, h * .98, .75)])
    s, z = shot_bust("wren", h, JH, DU, side=1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(4, 4, 44), (4, 24, 44)])


# ---------------------------------------------------------------- P18
def p18():
    h = 480
    g = loc_shallows(W, h, seed=18, horizon=.6)
    g += repeat(murmur(1.0, 1), [(120, h * .72, .35), (230, h * .76, .3), (60, h * .78, .32)])
    g += F("solenne", "solenne", 590, h * .97, .42, DU)
    for i, (x, y, a) in enumerate(((430, 150, -12), (380, 200, -6), (330, 250, 0))):
        g += G(P("M 0 0 L 90 -6 L 0 6 Z", "#ffffff", flt="glow") + R(-110, -2, 110, 4, "#fff", op=.5), x, y, 1.2, rot=a + 180) if False else \
            G(P("M -120 -2 L 0 -2 L 30 0 L 0 2 L -120 2 Z", "#ffffff", flt="glow") + R(-120, -1, 120, 2, "#d8ccff"), x, y, 1.3, rot=a + 180, sx=-1.3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (50, 6, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = loc_shallows(W, h, seed=19, horizon=.5) + R(0, 0, W, h, "#2a1048", op=.3)
    g += repeat(murmur(1.0, 1), [(150, h * .9, .8)]) + particles(100, 400, 200, 200, n=25, color="#d8ccff", rmax=3, seed=19)
    for i, op in enumerate((.18, .3)):
        g += G(F("solenne", "solenne", 330 + i * 80, h * .98, .6, DU), 0, 0, 1, op=op, flt="blur6")
    g += F("solenne", "solenne", 560, h * .98, .6, DU)
    g += P("M 120 420 L 700 300", stroke="#fff", sw=5, op=.8, flt="glow") + P("M 160 360 L 640 250", stroke="#d8ccff", sw=3, op=.6)
    g += speed_lines(400, 320, W, h, n=50, r0=200, color="#ffffff", op=.35, seed=19) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P20
def p20():
    h = 620
    g = loc_shallows(W, h, seed=20, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.35)
    s, z = shot_two("solenne", "x_student_f", h, dict(eyes="normal", mouth="flat", brow="flat"), dict(eyes="normal", mouth="open", brow="soft"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (50, 24, 44)])


# ---------------------------------------------------------------- P21
def p21():
    h = 600
    g = loc_shallows(W, h, seed=21, horizon=.55) + R(0, 0, W, h, "#0a0614", op=.3)
    g += F("solenne", "solenne", 540, h * .6, .2, DU) + repeat(murmur(1.0, 1), [(420, h * .62, .22)])
    s, z = shot_back("wren", h, "#b48cff", x=200, s=1.7)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 20, 44)])


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = loc_shallows(W, h, seed=22, horizon=.55) + R(0, 0, W, h, "#2a1048", op=.3)
    g += fogwall(h, seed=22, op=.0) + R(380, 0, 460, h, "#8a7aa8", op=.55, flt="blur30") + mist(300, 0, 600, h, n=9, color="#b8a8d0", op=.5, seed=22, rmin=140, rmax=300)
    g += R(560, 0, 300, h, "#6a5a8a", op=.5, flt="blur30")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 14, 48)])


# ---------------------------------------------------------------- P23
def p23():
    h = 600
    g = loc_shallows(W, h, seed=23, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.35)
    sil = human_silhouette(300, "#0a0812")
    g += repeat(sil, [(100, h * .86, .55), (190, h * .9, .6), (290, h * .86, .5, True), (60, h * .96, .7), (380, h * .94, .62)])
    g += F("x_vigil", "x_vigil", 590, h * .98, .5, DU) + fogband(h, h * .55, 160, .4, seed=23) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P24
def p24():
    h = 520
    g = mood_bg("rain", h, seed=24) + fogwall(h, seed=24, op=.35, col="#2a2a48")
    g += G(dirge(1.0), 560, h * .9, .8, op=.5) + fogwall(h, seed=25, op=.5, col="#2a2a48") + vignette(W, h, .7)
    return panel(h, g, zone="top", at=[(30, 6, 60)])


# ---------------------------------------------------------------- P25
def p25():
    h = 600
    g = fogwall(h, seed=26, op=.9, col="#1a1430") + R(0, 0, W, h, "#0a0614", op=.3)
    s, z = shot_close("wren", h, dict(hl=False, mouth="flat", look=(-5, 0)), VI, side=1, tilt=-5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(4, 4, 44), (4, 26, 44), (4, 44, 44)])


# ---------------------------------------------------------------- P26
def p26():
    h = 600
    g = loc_shallows(W, h, seed=27, horizon=.5) + R(0, 0, W, h, "#0a0614", op=.3) + fogband(h, h * .6, 200, .4, seed=27)
    g += F("otto", "otto", 300, h * .98, .62, DU, flip=False) + F("wren", "wren", 520, h * .96, .62, DU)
    g += speed_lines(400, h * .6, W, h, n=24, r0=300, color="#fff", op=.18, seed=27) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (52, 4, 44)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = loc_shallows(W, h, seed=28, horizon=.5) + R(0, 0, W, h, "#2a1048", op=.3)
    g += repeat(human_silhouette(300, "#0a0812"), [(110, h * .9, .6, True)])
    g += F("wren", "wren", 560, h * .98, .62, VI)
    g += R(300, 0, 500, h, "#8a7aa8", op=.45, flt="blur30") + mist(300, 0, 520, h, n=8, color="#b8a8d0", op=.5, seed=28, rmin=120, rmax=260)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30)])


# ---------------------------------------------------------------- P28
def p28():
    h = 600
    g = fogwall(h, seed=29, op=.9, col="#3a2a5a") + rglow(400, h * .5, 300, "#8a5cff", .25)
    g += G(F("wren", "wren", 400, h * .98, .7, VI), 0, 0, 1, op=.35, flt="blur6")
    g += mist(100, h * .2, 600, h * .7, n=8, color="#b8a8d0", op=.35, seed=29, rmin=100, rmax=240) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P29
def p29():
    h = 740
    g = mood_bg("rain", h, seed=30) + fogwall(h, seed=30, op=.55, col="#2a2a48")
    s, z = shot_hero("wren", "wren", h, JH, RA, x=300)
    g += s + spear(560, 260, 560, 700, tip=False) + spear(560, 700, 560, 260, tip=False) * 0
    g += fogband(h, h * .8, 200, .35, col="#6a6a90", seed=30) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(48, 3, 48), (48, 24, 48), (48, 42, 48), (48, 66, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 1100
    g = mood_bg("violet", h, seed=31) + fogwall(h, seed=31, op=.4, col="#2a1a4a")
    g += G(dirge(1.0), 520, h * .7, 1.4, op=.55) + fogwall(h, seed=32, op=.55, col="#2a1a4a")
    s, _ = shot_back("wren", 300, "#b48cff", x=200, s=1.0)
    g += G(back_head("wren", rim="#b48cff"), 260, h - 250, 1.0) + vignette(W, h, .7)
    return panel(h, g, zone="top", at=[(4, 2, 30), (4, 10, 40), (4, 20, 54)])


def chain_ring(x0, y0, x1, y1, n=14, col="#9a7bff"):
    """a chain of links along a straight line"""
    g = ""
    for i in range(n + 1):
        t = i / n
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        g += E(x, y, 20, 10, "none", stroke=col, sw=5, rot=ang + (90 if i % 2 else 0), flt="glow")
    return g


# ---------------------------------------------------------------- P31
def p31():
    h = 600
    g = mood_bg("violet", h, seed=33) + fogwall(h, seed=33, op=.3, col="#2a1a4a")
    g += spear(380, 0, 380, h, tip=False, sw=14)
    s, _ = shot_hand(h, "hold", x=380, y=130, s=3.4, ang=0, glove=True, lit=VI)
    g += s + chain_ring(200, 330, 560, 330, 10) + C(380, 330, 70, "#b48cff", op=.3, flt="blur14") + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[])


# ---------------------------------------------------------------- P32
def p32():
    h = 760
    g = mood_bg("dusk", h, seed=34) + rglow(400, h * .5, 360, "#8a5cff", .25)
    g += chain_ring(30, 30, 770, 30, 18) + chain_ring(30, h - 30, 770, h - 30, 18) + chain_ring(30, 30, 30, h - 30, 14) + chain_ring(770, 30, 770, h - 30, 14)
    return panel(h, g, zone="top", at=[(8, 8, 84)])


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = mood_bg("dusk", h, seed=35) + fogwall(h, seed=35, op=.25, col="#2a1a4a")
    s, z = shot_close("wren", h, dict(hl=False, mouth="flat", brow="flat", eyes="half"), DU, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(50, 10, 46), (50, 36, 46)])


# ---------------------------------------------------------------- P34
def p34():
    h = 600
    g = loc_shallows(W, h, seed=36, horizon=.5, posts=False) + R(0, 0, W, h, "#0a0614", op=.3)
    for i, (x, y, w, hh) in enumerate(((20, 150, 160, 450), (160, 200, 110, 400), (60, 120, 120, 60), (500, 330, 200, 270))):
        g += R(x, y, w, hh, "#3a3246", stroke="#14101c", sw=3) + R(x + 6, y + 6, w - 12, 6, "#6a5a78", op=.5)
    g += lantern_post(640, h * .97, 1.0, lit=False) + particles(600, h * .4, 100, 140, n=14, color="#ffd56b", rmax=3, seed=36)
    for x, k in ((300, "x_student_m"), (420, "x_student_f"), (540, "x_student_beacon")):
        g += F(k, k, x, h * .98, .55, DU, expr=dict(eyes="pin", mouth="o", sweat=True, brow="worried"))
    g += fogband(h, h * .85, 150, .35, seed=36) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P35
def p35():
    h = 760
    g = mood_bg("rain", h, seed=37) + fogwall(h, seed=37, op=.4, col="#2a2a48")
    g += dirge(1.0) and G(dirge(1.0), 400, h * .96, 1.45)
    g += fogband(h, h * .93, 160, .5, col="#6a6a90", seed=37)
    for r in (200, 300, 400):
        g += E(400, h * .5, r, r * .5, "none", stroke="#c9b8ff", sw=3, op=.25)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 3, 60)])


# ---------------------------------------------------------------- P36
def p36():
    h = 620
    g = loc_shallows(W, h, seed=38, horizon=.5, posts=False) + R(0, 0, W, h, "#2a1048", op=.4)
    for r in range(1, 7):
        g += E(400, h * .5, r * 120, r * 90, "none", stroke="#c9b8ff", sw=4, op=.35 - r * .04)
    s, z = shot_two("x_student_m", "x_student_f", h, dict(eyes="closed", mouth="grit", brow="worried", sweat=True), dict(eyes="closed", mouth="sob", brow="worried"), VI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 48)])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = mood_bg("dusk", h, seed=39) + fogwall(h, seed=39, op=.35, col="#2a2a48")
    g += G(dirge(1.0), 400, h * 1.9, 2.4) + fogband(h, h * .9, 200, .5, col="#6a6a90", seed=39) + vignette(W, h, .65)
    return panel(h, g, zone="bottom", at=[(10, 72, 80)])


# ---------------------------------------------------------------- P38
def p38():
    h = 480
    g = fogwall(h, seed=40, op=.9, col="#1a1430")
    s, z = shot_eyes("wren", h, dict(hl=False, mouth="flat", glow="#b48cff"), VI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P39
def p39():
    h = 700
    g = mood_bg("violet", h, seed=41) + fogwall(h, seed=41, op=.3, col="#2a1a4a")
    g += G(dirge(1.0), 400, h * 1.0, 1.7) + R(0, 0, W, h, "#0a0614", op=.0)
    g += repeat(F("x_student_m", "x_student_m", 0, 0, 1, DU, expr=dict(eyes="pin", mouth="o")), [(300, h * .98, .3), (400, h * .99, .3), (500, h * .98, .3)])
    g += R(520, 40, 240, 70, "#0a0818", rx=6, op=.85, stroke="#ff5a7a", sw=3) + T(540, 90, "COMMIT: frame 0", 30, "#ff8a9a", font="VT323")
    g += fogband(h, h * .9, 140, .4, seed=41) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P40
def p40():
    h = 600
    g = loc_shallows(W, h, seed=42, horizon=.5, posts=False) + R(0, 0, W, h, "#2a1048", op=.35)
    g += repeat(F("x_student_f", "x_student_f", 0, 0, 1, DU, expr=dict(eyes="pin", mouth="o")), [(640, h * .98, .55)])
    g += G(F("wren", "wren", 200, h * .98, .66, VI), 0, 0, 1, op=.25, flt="blur6")
    g += G(F("wren", "wren", 320, h * .98, .66, VI), 0, 0, 1, op=.4)
    g += F("wren", "wren", 470, h * .98, .66, VI)
    g += speed_lines(300, h * .6, W, h, n=60, r0=180, color="#c9a5ff", op=.4, seed=42) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30)])


def shards(cx, cy, n, spread, seed=1, col="#c9a5ff"):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        x, y = cx + rnd.uniform(-spread, spread), cy + rnd.uniform(-spread * .8, spread * .8)
        s = rnd.uniform(6, 20)
        a = rnd.uniform(0, 360)
        g += G(P(f"M 0 {-s} L {s * .45:.1f} 0 L 0 {s * 1.4:.1f} L {-s * .4:.1f} 0 Z", col, stroke="#fff", sw=1, flt="glow"), x, y, 1, rot=a)
    return g


# ---------------------------------------------------------------- P41
def p41():
    h = 480
    sh = h / 3
    out = ""
    for i in range(3):
        cid = uid("st")
        y0 = i * sh
        c = f'<defs><clipPath id="{cid}"><rect x="0" y="{y0 + 3}" width="{W}" height="{sh - 6}"/></clipPath></defs><g clip-path="url(#{cid})">'
        c += mood_bg("violet", h, seed=43 + i)
        cy = y0 + sh / 2
        if i == 0:
            c += G(dirge(1.0), 400, y0 + sh + 380, 1.8, op=.9) + speed_lines(400, y0 - 100, W, h, n=40, r0=60, color="#c9a5ff", op=.4, seed=3)
        elif i == 1:
            c += knot(560, cy - 10, 36, "#b78cff", 5) + spear(80, cy + 60, 470, cy + 6) + speed_lines(470, cy + 6, W, h, n=30, r0=60, color="#fff", op=.25, seed=4)
        else:
            c += C(520, cy, 90, "#fff", op=.8, flt="blur14") + speed_lines(520, cy, W, h, n=70, r0=40, color="#ffffff", op=.6, seed=5) + knot(520, cy, 30, "#ffffff", 6)
        out += c + "</g>"
    return panel(h, out + vignette(W, h, .4), zone="top", at=[])


# ---------------------------------------------------------------- P42
def p42():
    h = 1100
    g = mood_bg("rain", h, seed=44) + G(dirge(1.0), 400, 1020, 2.6, op=.8)
    g += R(0, 0, W, h, "#fff", op=.18, flt="blur30") + speed_lines(400, 500, W, h, n=120, r0=120, color="#ffffff", op=.55, seed=44)
    for r in (110, 190, 280, 380):
        g += C(400, 500, r, "none", stroke="#e8dcff", sw=6, op=.7 - r / 700, flt="glow")
    g += C(400, 500, 90, "#ffffff", op=.9, flt="blur14") + knot(400, 500, 50, "#b78cff", 9)
    g += spear(130, 1060, 360, 560) + shards(400, 500, 36, 340, seed=44)
    for dx, dy, a in ((-60, -40, 30), (40, -70, -50), (80, 20, 80)):
        g += G(R(-4, -30, 8, 60, "#a07a50", stroke="#1a1008", sw=2), 360 + dx, 560 + dy, 1, rot=a)
    g += sfx(590, 820, "x27", size=130, fill="#ffffff", rot=-8, stroke="#6a3ad8", sw=12, glow="#b48cff") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 70)])


# ---------------------------------------------------------------- P43
def p43():
    h = 700
    g = mood_bg("violet", h, seed=45) + rglow(400, 380, 300, "#c9a5ff", .5)
    for sgn, (cx0, cx1) in ((-1, (0, 400)), (1, (400, 800))):
        cid = uid("hf")
        g += f'<defs><clipPath id="{cid}"><path d="M {cx0} 0 L {cx1} 0 L {cx1 + (-20 if sgn > 0 else 20)} {h} L {cx0} {h} Z"/></clipPath></defs>'
        g += f'<g clip-path="url(#{cid})"><g transform="translate({sgn * 44},{sgn * -6}) rotate({sgn * 3} 400 400)">{G(dirge(1.0), 400, 700, 1.6, op=.9)}</g></g>'
    rnd = random.Random(45)
    for i in range(10):
        x = rnd.uniform(40, 760)
        g += P(f"M {x:.0f} {rnd.uniform(0, 200):.0f} Q {x + rnd.uniform(-60, 60):.0f} 350 {x + rnd.uniform(-90, 90):.0f} {rnd.uniform(500, 700):.0f}", stroke="#0a0812", sw=rnd.uniform(5, 12), op=.8)
    g += shards(400, 370, 70, 340, seed=45) + P("M 400 0 L 392 140 L 410 260 L 396 400", stroke="#fff", sw=5, flt="glow") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 50)])


# ---------------------------------------------------------------- P44
def p44():
    h = 600
    g = mood_bg("dusk", h, seed=46) + fogwall(h, seed=46, op=.3, col="#2a2a48")
    g += G(dirge(1.0), 400, h * 1.15, 1.5, op=.3, flt="blur6") + particles(0, 0, W, h, n=50, color="#c9a5ff", rmax=3, seed=46)
    g += shards(400, 300, 20, 260, seed=46) + vignette(W, h, .6)
    return panel(h, g + R(0, h * .6, W, h * .4, "#0a0614", op=.7), zone="bottom", at=[(10, 72, 70)])


# ---------------------------------------------------------------- P45
def p45():
    h = 660
    g = mood_bg("violet", h, seed=47) + fogwall(h, seed=47, op=.3, col="#2a1a4a")
    g += repeat(F("x_student_m", "x_student_m", 0, 0, 1, DU, expr=dict(eyes="closed", mouth="grit", brow="worried")), [(190, h * .99, .5), (300, h * .985, .5)])
    g += F("x_student_f", "x_student_f", 400, h * .99, .5, DU, expr=dict(eyes="closed", mouth="grit", brow="worried"))
    g += F("wren", "wren", 590, h * .93, .6, VI) + shards(500, 260, 40, 300, seed=47) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P46
def p46():
    h = 600
    g = loc_shallows(W, h, seed=48, horizon=.5, posts=False) + fogwall(h, seed=48, op=.45, col="#2a2a48")
    s, z = shot_bust("x_student_m", h, dict(eyes="wide", mouth="o", brow="worried"), DU, side=-1, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(48, 6, 46)])


# ---------------------------------------------------------------- P47
def p47():
    h = 640
    g = loc_shallows(W, h, seed=49, horizon=.5, posts=False) + fogwall(h, seed=49, op=.3, col="#2a2a48")
    g += repeat(F("x_student_m", "x_student_m", 0, 0, 1, DU), [(110, h * .72, .22), (170, h * .73, .22)])
    g += F("wren", "wren", 560, h * .98, .62, DU)
    g += R(380, h * .62, 440, h * .4, "#3a3246", stroke="#14101c", sw=3) + R(380, h * .62, 440, 8, "#6a5a78", op=.5)
    g += R(300, h * .78, 100, h * .22, "#2c2638", stroke="#14101c", sw=3)
    g += P(f"M 90 {h * .93:.0f} L 290 {h * .9:.0f}", stroke="#1a1008", sw=11) + P(f"M 90 {h * .93:.0f} L 290 {h * .9:.0f}", stroke="#5a4028", sw=7)
    g += P(f"M 290 {h * .9:.0f} L 330 {h * .93:.0f}", stroke="#a07a50", sw=5) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 22, 44)])


# ---------------------------------------------------------------- P48
def p48():
    h = 700
    g = mood_bg("violet", h, seed=50) + fogwall(h, seed=50, op=.4, col="#2a1a4a") + R(0, 0, W, h, "#fff", op=.22, flt="blur30")
    s, z = shot_hero("solenne", "solenne", h, _EX["solenne"], VI, x=560)
    g += G(F("solenne", "solenne", 380, h - 20, (h - 20) / 695, VI), 0, 0, 1, op=.25, flt="blur6")
    g += s + speed_lines(400, h * .5, W, h, n=70, r0=160, color="#ffffff", op=.5, seed=50) + vignette(W, h, .45)
    return panel(h, g, zone="left", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P49
def p49():
    h = 560
    g = loc_shallows(W, h, seed=51, horizon=.5, posts=False) + fogwall(h, seed=51, op=.4, col="#2a2a48")
    g += repeat(F("x_student_m", "x_student_m", 0, 0, 1, DU), [(560, h * .68, .2), (610, h * .69, .2), (660, h * .68, .2)])
    for i in range(5):
        g += P(f"M {100 + i * 120} {h * .55:.0f} Q {120 + i * 120} {h * .75:.0f} {90 + i * 120} {h * .9:.0f}", stroke="#0a0812", sw=9, op=.5)
    g += shards(420, h * .88, 16, 160, seed=51) + P(f"M 200 {h * .92:.0f} L 360 {h * .87:.0f}", stroke="#5a4028", sw=7)
    g += F("solenne", "solenne", 250, h * .85, .38, VI) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P50
def p50():
    h = 520
    g = mood_bg("dusk", h, seed=52) + fogwall(h, seed=52, op=.3, col="#2a2a48")
    top = "M -20 250 L 300 238 L 340 250 L 420 232 L 520 248 L 640 236 L 820 246 L 820 262 L 640 252 L 520 262 L 430 250 L 340 264 L 300 252 L -20 266 Z"
    g += P(top, "#7a5a38", stroke="#1a1008", sw=4) + P("M -20 266 L 300 252 L 340 264 L 430 250 L 520 262 L 640 252 L 820 262 L 820 300 L -20 300 Z", "#5a4028", stroke="#1a1008", sw=4)
    g += P("M -20 266 L 820 262", stroke="#0a0604", sw=3)
    for x in (320, 430, 520):
        g += P(f"M {x} 252 L {x + 18} 230 L {x + 30} 256", "#c8a070", stroke="#1a1008", sw=2)
    g += rglow(400, 260, 200, "#c9a5ff", .15) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[])


# ---------------------------------------------------------------- P51
def p51():
    h = 480
    g = mood_bg("dusk", h, seed=53) + fogwall(h, seed=53, op=.25, col="#2a2a48")
    s, z = shot_eyes("solenne", h, dict(eyes="normal", mouth="flat", brow="flat", look=(5, 0)), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = loc_shallows(W, h, seed=54, horizon=.5, posts=False) + fogwall(h, seed=54, op=.4, col="#2a2a48")
    s, z = shot_two("solenne", "wren", h, dict(eyes="normal", mouth="flat", brow="flat"), JH, DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(4, 3, 46), (50, 8, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 520
    g = mood_bg("dusk", h, seed=55)
    for i, (key, ex, cx) in enumerate((("solenne", dict(eyes="normal", mouth="flat", brow="flat"), 400), ("wren", JH, 400))):
        cid = uid("sp")
        x0 = i * 400
        inner = hd(key, 200 + x0 + (0 if i else 30) - 0, 190, 3.6, ex, DU)
        g += f'<defs><clipPath id="{cid}"><rect x="{x0 + (0 if i == 0 else 4)}" y="0" width="396" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'
    g += R(398, 0, 4, h, "#0a0614") + vignette(W, h, .45)
    return panel(h, g, zone="bottom", at=[])


# ---------------------------------------------------------------- P54
def p54():
    h = 760
    g = loc_shallows(W, h, seed=56, horizon=.5, posts=False) + fogwall(h, seed=56, op=.45, col="#2a1a4a")
    g += shards(400, h * .6, 28, 110, seed=56) + F("solenne", "solenne", 200, h * .97, .75, VI) + F("wren", "wren", 600, h * .97, .75, VI)
    g += fogband(h, h * .9, 160, .4, seed=56) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 12, 40)])


# ---------------------------------------------------------------- P55
def p55():
    h = 620
    g = loc_shallows(W, h, seed=57, horizon=.5, posts=False) + fogwall(h, seed=57, op=.4, col="#2a1a4a")
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, DU), [(130, h * .9, .42), (680, h * .9, .42)])
    g += F("iona", "iona", 400, h * .99, .62, VI) + F("otto", "otto", 600, h * .97, .55, VI, expr=dict(eyes="wide", mouth="open", brow="worried"))
    g += fogband(h, h * .9, 130, .35, seed=57) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 5, 40)])


# ---------------------------------------------------------------- P56
def p56():
    h = 620
    g = loc_shallows(W, h, seed=58, horizon=.5, posts=False) + fogwall(h, seed=58, op=.4, col="#2a2a48")
    s, z = shot_two("solenne", "iona", h, dict(eyes="normal", mouth="flat", brow="flat", look=(-5, 0)), dict(brow="flat", mouth="flat"), DU, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(4, 3, 46), (50, 8, 44)])


# ---------------------------------------------------------------- P57
def p57():
    h = 560
    g = mood_bg("dusk", h, seed=59) + fogwall(h, seed=59, op=.4, col="#2a2a48")
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="flat", look=(-5, 0)), DU, side=1, tilt=3)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 20, 44)])


# ---------------------------------------------------------------- P58
def p58():
    h = 440
    g = mood_bg("dusk", h, seed=60) + fogwall(h, seed=60, op=.25, col="#2a2a48")
    s, z = shot_eyes("iona", h, dict(eyes="half", brow="sharp", mouth="flat", look=(-5, 1)), DU)
    g += s + R(560, 250, 220, 190, "#0a0614", rx=10, op=.9, stroke="#9a7bff", sw=3)
    g += hd("wren", 670, 350, .5, dict(hl=False, mouth="flat", look=(0, 2)), DU, body=False) + bread(720, 410, .7, rot=-15, bite=True) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 72, 40)])


# ---------------------------------------------------------------- P59
def p59():
    h = 640
    g = loc_shallows(W, h, seed=61, horizon=.5) + fogwall(h, seed=61, op=.35, col="#2a1a4a")
    g += repeat(human_silhouette(300, "#0a0812"), [(500, h * .72, .3), (540, h * .73, .3), (580, h * .72, .3), (620, h * .73, .3), (460, h * .74, .3)])
    s, z = shot_back("wren", h, "#b48cff", x=260, s=1.6)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 16, 44), (4, 28, 44)])
