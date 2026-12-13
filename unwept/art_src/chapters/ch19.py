"""Chapter 19: Capsize. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
import random
from figures import prop
from cast.tomorrow import tomorrow as _tomorrow, capsize as _capsize

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
DUS = dict(rim="#ff9a7a", shade="#2a1a3a", amb="#8a4a6a", amb_t=.14, key="#ffe0d0")
BRASS = "#c8963c"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


_CANON = {"wren": dict(JH, eyes="half"), "wren_tunic": dict(JH, eyes="half"), "solenne": dict(eyes="normal", mouth="flat", brow="sharp"),
          "june": dict(eyes="normal", mouth="flat"), "dorian": dict(eyes="half", mouth="flat", hl=False)}


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    if key in _CANON and expr is None:
        expr = _CANON[key]
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .14, "#000", op=op, flt="blur6")


def clipg(x, y, w, h, content):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def crowd(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def _tomr():
    return reuse("tom19", (), lambda: _tomorrow(1))


def tom(x, ground, s, flip=False, op=1):
    g = G(_tomr(), x, ground, s, op=op)
    return mirror(g, x) if flip else g


def hushat(x, ground, s, flip=False, seam="#a673ff"):
    g = G(hush(seam), x, ground - 965 * s, s)
    return mirror(g, x) if flip else g


def capz(x, ground, s, op=1):
    return G(reuse("cap19", (), lambda: _capsize(1)), x, ground, s, op=op)


def tower(x, y, s=1, glow="#ffd890", h=360):
    """Brass emitter pylon, base at (x, y)."""
    g = P("M -34 0 L -20 -%d L 20 -%d L 34 0 Z" % (h, h), "#8a6a2c", stroke="#2a1a08", sw=3)
    g += P("M -10 0 L -6 -%d L 6 -%d L 10 0 Z" % (h, h), "#d8b060", op=.55)
    for k in range(1, 7):
        yy = -h * k / 7
        g += R(-30 + k * 2.2, yy, 60 - k * 4.4, 8, "#5a4018", stroke="#2a1a08", sw=1.5)
    g += R(-26, -h - 22, 52, 24, "#b8863a", stroke="#2a1a08", sw=2.5) + C(0, -h - 40, 18, glow, op=.95) + C(0, -h - 40, 46, glow, op=.35, flt="blur14")
    g += R(-44, -8, 88, 16, "#3a2810", stroke="#1a1008", sw=2)
    return G(g, x, y, s)


def sunset(h, op=1):
    return vgrad(W, h, [(0, "#1a1030"), (.4, "#5a2a4a"), (.62, "#c8603a"), (1, "#2a1018")])


def threads(x0, x1, y0, y1, n, seed=1, col="#c9a5ff", sw=1.6, op=.6):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        x = rnd.uniform(x0, x1)
        y = rnd.uniform(y0, y1)
        ln = rnd.uniform(120, 360)
        g += P(f"M {x:.0f} {y:.0f} Q {x + rnd.uniform(-30, 30):.0f} {y - ln * .5:.0f} {x + rnd.uniform(-14, 14):.0f} {y - ln:.0f}", stroke=col, sw=sw, op=round(rnd.uniform(.25, op), 2))
    return g


def ward(h, seed=1, fire=False, horizon=.62):
    return loc_outer_ward(W, h, seed=seed, horizon=horizon, fire=fire)


def vigil(places, lit=DUS, flip=False):
    return repeat(F("x_vigil", "x_vigil", 0, 0, 1, lit), places)


# ---------------------------------------------------------------- P1
def p1():
    h = 560
    hy = h * .66
    g = sunset(h) + rglow(400, hy - 40, 420, "#ffb070", .4)
    g += R(0, 0, W, hy - 20, "#c9b8ff", op=.13) + R(220, 0, 360, hy - 20, "#e8e0ff", op=.14, flt="blur14")
    g += R(0, hy - 20, W, 40, "#2a1630") + R(0, hy + 10, W, h, "#120a14")
    for x in (80, 250, 560, 720):
        g += tower(x, hy + 40 + (x % 3) * 6, .5 + (x % 200) / 1000)
    pl = [(40 + i * 62, hy + 120 + (i % 3) * 14, .22 + (i % 3) * .015, i % 2 == 0) for i in range(13)]
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, DUS), pl)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 15, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 620
    g = ward(h, seed=2, horizon=.7) + R(0, 0, W, h, "#c06a6a", op=.12)
    g += R(0, h * .78, W, h, "#2a2230") + R(0, h * .78, W, 6, BRASS, op=.7)
    for x in (60, 740):
        g += R(x - 4, h * .5, 8, h * .3, "#3a2a1a")
    g += shadow(520, h * .9, 150) + F("iona", "iona", 520, h * .94, .6, DUS, dict(eyes="half", mouth="frown", brow="sharp"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 40), (4, 60, 36)])


# ---------------------------------------------------------------- P3
def p3():
    h = 600
    g = ward(h, seed=3, horizon=.64) + dim(h, .15)
    g += crowd([(110 + i * 70, h * .74 + (i % 2) * 22, .5 - (i % 2) * .06) for i in range(9)], "#120a1a", 300)
    s, z = shot_bust("dorian", h, dict(eyes="half", mouth="flat", hl=False), DUS, side=-1, s=1.45)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 4, 46), (4, 58, 36), (48, 40, 46)])


# ---------------------------------------------------------------- P4
def p4():
    h = 700
    g = vgrad(W, h, [(0, "#1a1030"), (.5, "#5a2a4a"), (1, "#1a0c18")]) + rglow(600, 300, 380, "#ffb070", .3)
    g += R(0, h * .84, W, h, "#140c14")
    g += tower(540, h * .88, 1.5, h=360)
    g += shadow(300, h * .94, 90) + F("june", "june", 300, h * .96, .55, DUS, dict(eyes="normal", mouth="open"))
    g += shadow(110, h * .92, 60) + F("x_student_m", "x_student_m", 110, h * .93, .42, DUS)
    g += shadow(700, h * .93, 60) + F("x_student_f", "x_student_f", 700, h * .94, .44, DUS, flip=True)
    g += R(400, h * .9, 80, 40, "#3a2a1a", stroke="#1a1008", sw=2) + G(crumb(1), 440, h * .9, .45)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = vgrad(W, h, [(0, "#10081c"), (.55, "#4a2040"), (1, "#c8603a")]) + rglow(400, h * .85, 460, "#ffb070", .35)
    g += R(0, 0, W, h, "#c9b8ff", op=.05)
    g += crowd([(60 + i * 110, h * .9, .22) for i in range(8)], "#1a0e1a", 300)
    g += R(0, h * .72, W, 30, "#2a1a20", stroke="#0a0408", sw=3) + R(0, h * .72, W, 5, BRASS, op=.8)
    g += R(0, h * .75, W, h, "#140c14")
    for x in (80, 400, 720):
        g += P(f"M {x - 30} {h * .72} L {x} {h * .66} L {x + 30} {h * .72}", "#8a6a2c", stroke="#2a1a08", sw=2)
    g += shadow(300, h * .72, 80) + F("solenne", "solenne", 300, h * .72, .62, DUS, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += shadow(580, h * .72, 50) + F("x_vigil", "x_vigil", 580, h * .72, .4, DUS, flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P6
def p6():
    h = 600
    g = ward(h, seed=6, horizon=.6) + dim(h, .2)
    s, z = shot_two("otto", "wren", h, dict(eyes="wide", mouth="grit", sweat=True), dict(JH, eyes="half"), DUS, swap=True)
    g += s
    g += R(-10, h - 70, W + 20, 10, "#6a4a2a", stroke="#1a1008", sw=2) + R(-10, h - 58, W + 20, 70, "#8a7a6a", op=.9) + R(-10, h - 70, W + 20, 6, "#a08a6a")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 48), (50, 20, 44)])


# ---------------------------------------------------------------- P7
def p7():
    h = 620
    g = loc_crown_chamber(W, h, seed=7)
    g += rglow(400, h * .3, 360, "#fff8d0", .45) + R(350, 0, 100, h * .6, "#fffbe8", op=.35, flt="blur14")
    g += R(0, h * .72, W, 14, "#8a8a98", stroke="#5a5a68", sw=2)
    g += shadow(260, h * .96, 120) + F("severin", "severin", 260, h * .98, .66, CO, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += shadow(560, h * .96, 100) + F("hask", "hask", 560, h * .98, .62, CO, flip=True)
    g += vignette(W, h, .35)
    return panel(h, g, zone="right", at=[(52, 4, 42)])


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = vgrad(W, h, [(0, "#e8ecf6"), (.5, "#ffffff"), (1, "#c8ccdc")])
    g += rglow(400, h * .5, 460, "#fff6d0", .9)
    for i in range(7):
        g += E(400, h * .5, 70 + i * 62, 70 + i * 62, "none", stroke="#c9b060", sw=5 - i * .5, op=.5 - i * .06)
    g += P(f"M 380 {h} L 388 0 L 412 0 L 420 {h} Z", "#fffbe8", op=.8, flt="blur6")
    g += speed_lines(400, h * .5, W, h, n=70, r0=120, color="#b89a40", op=.35, seed=8)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P9
def p9():
    h = 1200
    g = vgrad(W, h, [(0, "#10081c"), (.35, "#3a1a50"), (.6, "#a04a5a"), (1, "#1a0c18")])
    g += rglow(400, h * .55, 520, "#ffb070", .25)
    g += loc_rooftops(W, h, seed=9, towers=5, glow="#8a5cff")
    g += R(0, h * .66, W, h, "#0e0814", op=.8)
    for k in range(9):
        x = 40 + k * 90
        g += P(f"M {x} {h * .96} L {x + 30} {h * .66 + (k % 3) * 30} L {x + 60} {h * .96} Z", "#07040c", stroke="#2a1a40", sw=2)
    g += threads(20, 780, h * .9, h * .9, 90, seed=9, col="#c9a5ff", sw=1.8, op=.8)
    g += threads(20, 780, h * .62, h * .66, 50, seed=19, col="#e8d8ff", sw=2.2, op=.9)
    g += threads(100, 700, h * .4, h * .5, 36, seed=29, col="#b48cff", sw=1.4, op=.6)
    g += particles(0, 0, W, h, n=60, color="#d8c8ff", rmax=2.4, seed=9)
    g += rglow(400, h * .98, 500, "#8a5cff", .35) + vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(4, 3, 36)])


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = vgrad(W, h, [(0, "#0a0614"), (.6, "#241240"), (1, "#08040f")])
    for x in (40, 760):
        g += R(x - 30, 0, 60, h, "#140c24", stroke="#2a1c44", sw=2)
    g += P(f"M 0 {h * .3} L {W} {h * .26}", stroke="#4a3a6a", sw=26) + P(f"M 0 {h * .3} L {W} {h * .26}", stroke="#8a7aba", sw=4, op=.4)
    g += rglow(400, h * .55, 360, "#8a5cff", .3)
    s, z = shot_two("x_citizen_f", "x_child", h, dict(eyes="half", mouth="smile"), dict(eyes="half", mouth="smile"), VI)
    g += s + threads(280, 520, h * .5, h * .5, 14, seed=10, col="#d8c8ff", sw=2, op=.9)
    g += particles(150, 100, 500, 350, n=26, color="#e0d0ff", rmax=2.6, seed=10)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(55, 4, 40), (55, 38, 40)])


def pipes(h, col="#6a4a24", glow="#c9a5ff"):
    g = ""
    for i, y in enumerate((h * .15, h * .45, h * .78)):
        g += pipe_band(-20, y, W + 20, y + 30 - i * 40, th=70, col=col, hi="#d8a85a", glow=True)
    return g + rglow(400, h * .5, 400, glow, .2)


def murs(places, facing=1):
    return repeat(murmur(1.0, facing), places)


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = vgrad(W, h, [(0, "#10081c"), (.5, "#3a1a50"), (1, "#0a0614")]) + pipes(h)
    g += threads(0, 800, h, h, 40, seed=11, col="#d8c8ff", sw=2, op=.8)
    s, z = shot_close("wren", h, dict(eyes="pin", mouth="grit", sweat=True, brow="worried", hl=True), VI, side=1, tilt=-6)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 3, 36), (4, 30, 46), (4, 52, 40), (4, 68, 40)])


# ---------------------------------------------------------------- P12
def p12():
    h = 560
    hy = h * .62
    g = loc_spill(W, h, seed=12)
    g += R(0, 0, W, hy, "#6a4aa8", op=.15)
    pale = vgrad(W, hy, [(0, "#f4f0ff"), (1, "#8a70d0")])
    cid = uid("pl")
    g += f'<defs><clipPath id="{cid}"><path d="M0 {hy * .55} L{W} {hy * .35} L{W} {hy} L0 {hy} Z"/></clipPath></defs><g clip-path="url(#{cid})" opacity=".55">{pale}</g>'
    g += R(0, hy - 6, W, 18, "#d8ccff", op=.5, flt="blur6")
    g += crowd([(70 + i * 120, h * .98, .4) for i in range(7)], "#0a0612", 300)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (50, 12, 40)])


# ---------------------------------------------------------------- P13
def p13():
    h = 480
    g = vgrad(W, h, [(0, "#04060e"), (.6, "#0a1024"), (1, "#020308")]) + particles(0, 0, W, h * .4, n=40, color="#fff", rmax=1.2, seed=13)
    g += mist(-40, h * .5, W + 80, 140, n=6, color="#2a2a5a", op=.3, seed=13, rmin=80, rmax=180)
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, NI), [(80 + i * 105, h * .98 + (i % 2) * 6, .46, i % 2 == 0) for i in range(8)])
    g += vignette(W, h, .65)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 460
    g = loc_spill(W, h, seed=14, horizon=.55) + dim(h, .45, "#04060e")
    g += mist(-40, h * .5, W + 80, 200, n=7, color="#4a3a8a", op=.35, seed=14, rmin=100, rmax=220)
    g += crowd([(60 + i * 140, h * .98, .4) for i in range(6)], "#050308", 300)
    for x in (260, 520):
        g += P(f"M {x} {h * .5} l 18 -3 l 6 14 l -22 4 Z", "#3a6a4a", op=.5)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 1150
    g = loc_spill(W, h, seed=15, horizon=.5) + R(0, 0, W, h, "#3a1a50", op=.25)
    rnd = random.Random(15)
    for r in range(6):
        y = h * (.5 + r * .075)
        sc = .16 + r * .06
        n = 14 - r
        pl = [(40 + i * (W / n) + rnd.uniform(-8, 8), y + 120 * sc, sc * 1.6) for i in range(n)]
        g += G(crowd(pl, "#%02x%02x%02x" % (40 + r * 12, 34 + r * 10, 60 + r * 14), 300), 0, 0, 1, op=.95)
        for i in range(0, n, 3):
            bx = 60 + i * (W / n)
            g += P(f"M {bx:.0f} {y - 50 * sc * 4:.0f} L {bx:.0f} {y:.0f}", stroke="#1a1020", sw=2 + r) + P(f"M {bx:.0f} {y - 50 * sc * 4:.0f} l {50 * sc * 2:.0f} 8 l -8 {40 * sc * 2:.0f} l -{40 * sc:.0f} -10 Z", "#2a5a3a", op=.85)
        g += mist(-40, y - 20, W + 80, 90, n=4, color="#8a6ac8", op=.3, seed=15 + r, rmin=60, rmax=140)
    g += shadow(400, h * .93, 180) + tom(400, h * .95, .72)
    g += mist(-40, h * .6, W + 80, 220, n=7, color="#a98aff", op=.25, seed=15, rmin=100, rmax=220)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P16
def p16():
    h = 760
    g = loc_spill(W, h, seed=16) + dim(h, .35, "#1a0828")
    g += mist(-40, h * .62, W + 80, 220, n=6, color="#6a4aa8", op=.3, seed=16, rmin=100, rmax=200)
    g += G(_tomr(), 400, h * 1.28, .95)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(55, 4, 40), (54, 22, 42), (54, 42, 40)])


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = ward(h, seed=17, fire=True, horizon=.6)
    g += repeat(murmur(1.0, 1), [(100 + i * 70, h * (.8 + (i % 3) * .05), .45 + (i % 3) * .05) for i in range(9)])
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, DUS), [(520 + i * 90, h * (.82 + (i % 2) * .08), .34, True) for i in range(3)])
    g += G(wail(1), 330, h * .84, .4)
    g += R(0, h * .5, W, 120, "#a98aff", op=.12, flt="blur14")
    s, z = shot_impact(h, 480, h * .6, "#c9a5ff")
    g += G(s, 0, 0, 1, op=.5) + vignette(W, h, .5)
    return panel(h, dutch(g, h, -4), zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P18
def p18():
    h = 620
    g = ward(h, seed=18, fire=True, horizon=.6) + dim(h, .15)
    for i in range(5):
        g += E(80, h * .5, 120 + i * 120, 120 + i * 90, "none", stroke="#a98aff", sw=5 - i * .7, op=.4 - i * .07)
    g += tom(60, h * .84, .4, op=.5)
    for x, fl in ((300, False), (560, True)):
        g += shadow(x, h * .94, 70) + F("x_vigil", "x_vigil", x, h * .96, .55, DUS, dict(eyes="pin", mouth="o", sweat=True), flip=fl)
    g += P(f"M 430 {h * .94} l 90 -14", stroke="#8a9098", sw=4) + P(f"M 200 {h * .96} l -80 10", stroke="#8a9098", sw=4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40), (4, 14, 46)])


# ---------------------------------------------------------------- P19
def p19():
    h = 700
    g = ward(h, seed=19, fire=True, horizon=.58) + dim(h, .2, "#14082a")
    g += repeat(murmur(1.0, 1), [(80, h * .8, .42), (200, h * .86, .5), (700, h * .8, .44), (610, h * .88, .52)])
    g += shadow(420, h * .96, 100) + F("dorian", "dorian", 420, h * .98, .66, VI, dict(eyes="half", mouth="flat", hl=False, brow="flat"))
    g += E(420, h * .62, 220, 40, "#c9a5ff", op=.25, flt="blur14", rot=-20)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(4, 4, 38), (58, 6, 38), (4, 20, 34)])


# ---------------------------------------------------------------- P20
def p20():
    h = 480
    g = loc_spill(W, h, seed=20, horizon=.5) + dim(h, .25, "#14082a") + mist(-40, h * .6, W + 80, 160, n=7, color="#7a5ac8", op=.3, seed=20, rmin=80, rmax=170)
    g += repeat(murmur(1.0, 1), [(60 + i * 90, h * (.74 + (i % 3) * .05), .26) for i in range(9) if i % 4 != 2])
    g += G(wail(1), 140, h * .8, .2) + G(wail(1), 660, h * .8, .22)
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, VI), [(340, h * .92, .24), (470, h * .93, .24, True), (415, h * .86, .2)])
    g += shadow(400, h * .94, 40) + F("dorian", "dorian", 400, h * .96, .3, VI)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def lying(key, fkey, x, y, s, lit, rot=84, expr=None):
    """A fallen figure: the finished model rotated onto its side."""
    return G(F(key, fkey, 0, 0, s, lit, expr), x, y, 1, rot=rot)


def blackpool(x, y, rx, h=60):
    return E(x, y, rx, h, "#05030a", op=.95) + E(x, y, rx * .8, h * .6, "#1a0a30", op=.8) + rglow(x, y, rx, "#8a5cff", .3)


# ---------------------------------------------------------------- P21
def p21():
    h = 700
    g = vgrad(W, h, [(0, "#1a1030"), (.5, "#3a1a4a"), (1, "#140c14")]) + rglow(400, h * .8, 400, "#8a5cff", .2)
    g += R(0, h * .88, W, h, "#0e0810")
    g += tower(520, h * .92, 1.65, glow="#ffd890", h=360)
    g += repeat(murmur(1.0, 1), [(470, h * .45, .17), (570, h * .5, .17, True), (515, h * .33, .15), (500, h * .64, .18)])
    g += shadow(150, h * .94, 70) + F("x_citizen_m", "x_citizen_m", 150, h * .96, .5, VI, dict(eyes="pin", mouth="o", sweat=True), flip=True)
    g += shadow(320, h * .95, 80) + F("june", "june", 320, h * .97, .58, VI, dict(eyes="normal", mouth="grit", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(2, 3, 38), (46, 3, 48)][::1])


# ---------------------------------------------------------------- P22
def p22():
    h = 600
    g = ward(h, seed=22, horizon=.6) + dim(h, .35)
    g += G(F("otto", "otto", 0, 0, 1, DUS, dict(eyes="wide", mouth="o")), 110, h * .96, 1, op=1) if False else ""
    g += shadow(130, h * .96, 50) + F("otto", "otto", 130, h * .97, .4, DUS, dict(eyes="wide", mouth="o"))
    g += G(R(0, 0, 520, 12, "#6a4a2a", stroke="#1a1008", sw=2) + R(40, 80, 440, 10, "#8a7a6a"), 250, h * .62, 1, rot=14)
    s, z = shot_hand(h, "open", x=600, y=h + 20, s=3.4, ang=165, glove=True, lit=DUS)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 38), (4, 20, 38)])


# ---------------------------------------------------------------- P23
def p23():
    h = 720
    g = loc_tinder_alley(W, h, seed=23) + R(0, 0, W, h, "#ff6a1a", op=.22) + rglow(400, h * .85, 420, "#ff7a1a", .4)
    g += particles(0, 0, W, h, n=40, color="#ffb35a", rmax=2.6, seed=23)
    s, z = shot_hero("wren", "wren", h, dict(JH, eyes="normal", mouth="grit", cracks=True), FI, x=500)
    g += s + shot_hand(h, "fist", x=230, y=h + 10, s=2.6, ang=190, lit=FI, skin="#e9e3ec", sleeve="#1e2433")[0]
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 36), (3, 18, 36)])


# ---------------------------------------------------------------- P24
def p24():
    h = 760
    g = vgrad(W, h, [(0, "#0a0614"), (.5, "#2a1050"), (1, "#05030a")]) + rglow(400, h * .5, 460, "#8a5cff", .45)
    g += speed_lines(400, h * .5, W, h, n=90, r0=200, color="#c9a5ff", op=.4, seed=24)
    g += blackpool(400, h * .94, 380, 70)
    for sd in (1, 2):
        g += tendrils(60, h * .94, 740, h * .94, 12, 260, "#0a0414", seed=24 + sd, w=(12, 26), sway=60, op=.9) if False else ""
    g += hushat(400, h * .96, .7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (4, 14, 50)][::1])


# ---------------------------------------------------------------- P25
def p25():
    h = 560
    g = ward(h, seed=25, fire=True, horizon=.62) + dim(h, .15)
    g += R(0, h * .5, W, 160, "#a98aff", op=.1, flt="blur14")
    for i, (x, op) in enumerate(((120, .18), (260, .28), (410, .42), (560, .6), (690, 1))):
        g += G(hush("#a673ff", False), x - 40, h * .88 - 965 * (.2 + i * .05), .2 + i * .05, op=op)
    g += speed_lines(690, h * .6, W, h, n=70, r0=300, color="#c9a5ff", op=.3, seed=25)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 4, 36)])


# ---------------------------------------------------------------- P26
def p26():
    h = 720
    g = ward(h, seed=26, fire=True, horizon=.6) + dim(h, .25, "#14082a")
    g += shadow(560, h * .98, 200) + G(wail(1), 560, h * 1.0, 1.0)
    g += shot_bust("dorian", h, dict(eyes="wide", mouth="cough", brow="worried", hl=True), VI, side=-1, s=1.25)[0]
    g += P("M 330 280 L 420 310", stroke="#ff3a3a", sw=0) if False else ""
    g += vignette(W, h, .5)
    return panel(h, dutch(g, h, 5), zone="top", at=[(4, 4, 36)])


# ---------------------------------------------------------------- P27
def p27():
    h = 680
    g = ward(h, seed=27, fire=True, horizon=.6) + dim(h, .3, "#14082a")
    w = wail(1)
    g += clipg(0, 0, 400, h, G(w, 340, h * .72, .75, rot=-10)) + clipg(400, 0, 400, h, G(w, 470, h * .8, .75, rot=14))
    g += hushat(400, h * 1.02, .66)
    g += speed_lines(400, h * .5, W, h, n=60, r0=240, color="#ffffff", op=.3, seed=27)
    g += particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=3, seed=27)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 5, 30)])


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = ward(h, seed=28, fire=True, horizon=.55) + dim(h, .3, "#14082a")
    g += G(hush("#a673ff", True), 400, h * .4 - 965 * 0.55 + 600 * .55 - 400, .9) if False else ""
    g += hushat(470, h * .55, 1.0) + dim(h, .0)
    g += lying("x_vigil", "x_vigil", 90, h * .86, .34, VI) + lying("x_vigil", "x_vigil", 700, h * .9, .34, VI)
    g += R(0, h * .66, W, h, "#05030a", op=.35)
    g += hd("dorian", 330, h * .8, 1.45, dict(eyes="half", mouth="grit", hl=False, brow="worried"), VI, rot=-80)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 32)])


# ---------------------------------------------------------------- P29
def p29():
    h = 620
    g = ward(h, seed=29, fire=True, horizon=.58) + dim(h, .3, "#14082a")
    g += P(f"M 800 {h * .5} L 520 {h * .52}", stroke="#c9a5ff", sw=26, op=.35, flt="blur6") + G(hush("#a673ff", False), 680, h * .7 - 965 * .22, .22, op=.4)
    g += lying("x_vigil", "x_vigil", 110, h * .93, .4, VI) + lying("x_vigil", "x_vigil", 260, h * .97, .4, VI, rot=-86)
    s, z = shot_bust("dorian", h, dict(eyes="normal", mouth="frown", brow="worried", hl=True), VI, side=1, s=1.45)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(4, 4, 36), (4, 18, 40), (4, 60, 34)] if False else None)


# ---------------------------------------------------------------- P30
def p30():
    h = 760
    g = vgrad(W, h, [(0, "#10081c"), (.5, "#3a1a50"), (1, "#0a0612")]) + rglow(560, h * .3, 400, "#8a5cff", .25)
    g += tower(560, h * .98, 1.9, h=360)
    g += hushat(520, h * .66, .5)
    g += repeat(murmur(1.0, 1), [(300, h * .3, .15), (760, h * .22, .14, True), (660, h * .4, .13)])
    g += hd("june", 150, h * .86, 1.1, dict(eyes="wide", mouth="o", look=(3, -4)), VI)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 34)])


def hudw(x, y, w, lines, col="#c9a5ff", size=24):
    hh = 20 + len(lines) * (size + 4)
    g = R(0, 0, w, hh, "#0a0612", op=.85, stroke=col, sw=2.5, rx=5)
    for i, ln in enumerate(lines):
        g += T(14, 8 + size + i * (size + 4), ln, size, "#fff" if i == 0 else col, font="VT323")
    return rglow(x + w / 2, y + hh / 2, w * .7, col, .18) + G(g, x, y)


# ---------------------------------------------------------------- P31
def p31():
    h = 760
    g = loc_outer_ward(W, h, seed=31, horizon=.6, fire=True) + rain(W, h, n=160, color="#b8c8e6", op=.22, seed=31) + dim(h, .15)
    g += R(0, h * .55, W, 160, "#a98aff", op=.08, flt="blur14")
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, VI), [(150, h * .9, .26), (230, h * .93, .26, True)])
    g += hushat(150, h * .72, .24, seed="#a673ff") if False else ""
    g += G(hush("#a673ff", False), 520, h * .98 - 965 * .6, .6)
    for i in range(3):
        g += E(520, h * .98, 110 + i * 70, 24 + i * 12, "none", stroke="#c9a5ff", sw=4 - i, op=.6 - i * .15)
    g += G(hush("#a673ff", False), 130, h * .55 - 965 * .2, .2, op=.8) + G(hush("#a673ff", False), 330, h * .5 - 965 * .13, .13, op=.6)
    g += P(f"M 150 {h * .5} L 520 {h * .8}", stroke="#c9a5ff", sw=3, op=.3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P32
def p32():
    h = 640
    g = ward(h, seed=32, fire=True, horizon=.7) + dim(h, .2)
    g += R(0, h * .78, W, h, "#1a1220") + R(0, h * .78, W, 6, BRASS, op=.7)
    g += G(hush("#a673ff", False), 650, h * .5 - 965 * .12, .12, op=.9) + rglow(650, h * .45, 80, "#a98aff", .4)
    s, z = shot_bust("iona", h, dict(eyes="half", mouth="frown", brow="sharp"), VI, side=-1, s=1.45)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(50, 5, 36)])


# ---------------------------------------------------------------- P33
def p33():
    h = 900
    g = loc_crown_chamber(W, h, seed=33) + rglow(400, h * .2, 400, "#fff8d0", .4)
    s, z = shot_two("severin", "hask", h, dict(eyes="normal", mouth="flat", brow="sharp"), dict(eyes="normal", mouth="frown", brow="worried"), CO, swap=True)
    g += s + vignette(W, h, .3)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 16, 40), (56, 30, 40), (4, 44, 40), (56, 58, 40)][:6])


# ---------------------------------------------------------------- P34
def p34():
    h = 700
    g = vgrad(W, h, [(0, "#f4f6ff"), (.6, "#ffffff"), (1, "#c8ccdc")]) + rglow(400, h * .3, 500, "#fff2b0", .9)
    g += R(370, 0, 60, h * .75, "#ffffff", op=.9, flt="blur6")
    g += speed_lines(400, h * .3, W, h, n=80, r0=150, color="#c9a040", op=.3, seed=34)
    g += R(0, h * .66, W, h, "#2a1a4a")
    g += crowd([(40 + i * 60, h * .75 + (i % 2) * 10, .3) for i in range(14)], "#241a38", 300)
    g += mist(-40, h * .78, W + 80, 200, n=8, color="#8a5cff", op=.45, seed=34, rmin=100, rmax=210)
    g += repeat(murmur(1.0, 1), [(120 + i * 130, h * .93, .3) for i in range(6)])
    g += vignette(W, h, .3)
    return panel(h, g, zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 700
    g = vgrad(W, h, [(0, "#0a0614"), (.5, "#2a1050"), (1, "#05030a")]) + rglow(400, h * .45, 420, "#8a5cff", .4)
    g += threads(0, 800, h, h, 70, seed=35, col="#d8c8ff", sw=1.8, op=.7)
    g += hush_mask(400, h * .45, 3.4, True, True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(4, 3, 44), (5, 66, 90)] if False else None)


# ---------------------------------------------------------------- P36
def p36():
    h = 720
    g = loc_outer_ward(W, h, seed=36, horizon=.55, fire=True) + R(0, 0, W, h, "#ff6a1a", op=.14)
    g += shadow(400, h * .95, 220) + G(_tomr(), 400, h * 1.2, .9)
    g += particles(0, 0, W, h, n=40, color="#ffb35a", rmax=2.6, seed=36) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P37
def p37():
    h = 700
    g = ward(h, seed=37, fire=True, horizon=.6) + dim(h, .2, "#14082a")
    g += shadow(220, h * .96, 140) + tom(200, h * .97, .56)
    g += G(hush("#a673ff", False), 640, h * .9 - 965 * .5, .5, rot=-18)
    g += E(400, h * .45, 90, 90, "#ffffff", op=.5, flt="blur14") + speed_lines(400, h * .45, W, h, n=60, r0=60, color="#ffffff", op=.5, seed=37)
    g += hudw(250, 40, 300, ["THE WINDOW", "COMMIT NONE  0"], "#ff6a5a")
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(48, 60, 40)][:0] or None)


# ---------------------------------------------------------------- P38
def p38():
    h = 760
    g = vgrad(W, h, [(0, "#1a1030"), (.5, "#3a1a4a"), (1, "#140c14")]) + R(0, h * .9, W, h, "#0e0810")
    g += tower(560, h * .92, 1.6, h=360)
    g += shadow(260, h * .95, 190) + tom(260, h * .96, .66, flip=True)
    g += P(f"M 330 {h * .85} Q 440 {h * .8} 540 {h * .88}", stroke="#c9a5ff", sw=18, op=.35, flt="blur6")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P39
def p39():
    h = 800
    g = vgrad(W, h, [(0, "#1a1030"), (.5, "#4a2030"), (1, "#140c14")]) + rglow(400, h * .8, 400, "#ff7a1a", .3)
    g += R(0, h * .92, W, h, "#0e0810")
    pyl = tower(0, 0, 1.7, h=360) + G(F("june", "june", 0, 0, .2, VI, dict(eyes="wide", mouth="o")), 0, -640, 1)
    g += G(pyl, 300, h * .92, 1, rot=24)
    g += particles(0, 0, W, h, n=40, color="#ffb35a", rmax=3, seed=39)
    g += speed_lines(300, h * .9, W, h, n=40, r0=120, color="#ffffff", op=.25, seed=39)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 4, 40), (60, 70, 30)])


# ---------------------------------------------------------------- P40
def p40():
    h = 640
    g = ward(h, seed=40, fire=True, horizon=.6) + dim(h, .3, "#14082a")
    g += P(f"M 40 {h * .55} L 420 {h * .5}", stroke="#c9a5ff", sw=40, op=.3, flt="blur14")
    g += G(hush("#a673ff", False), 260, h * .95 - 965 * .55, .55, rot=-6, op=.4) + G(hush("#a673ff", False), 420, h * .98 - 965 * .6, .6)
    g += hd("june", 620, h * .38, 1.3, dict(eyes="wide", mouth="o", look=(4, 2)), VI, rot=-35)
    g += speed_lines(520, h * .5, W, h, n=70, r0=200, color="#ffffff", op=.3, seed=40)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 80, 30)])


def blade(x, y, ln, ang, w=70, col="#3a3a48"):
    g = P(f"M 0 0 L {ln} {-w * .2} L {ln + 40} 0 L {ln} {w * .5} L 0 {w * .5} Z", col, stroke="#0a0a12", sw=3)
    g += P(f"M 0 {w * .2} L {ln + 20} {w * .1}", stroke="#8a8aa0", sw=3, op=.6)
    return G(g, x, y, 1, rot=ang)


# ---------------------------------------------------------------- P41
def p41():
    h = 700
    g = ward(h, seed=41, fire=True, horizon=.6) + dim(h, .35, "#14082a")
    g += G(hush("#a673ff", False), 400, h * 1.15 - 965 * 1.0, 1.0)
    g += blade(-40, h * .1, 900, 38, 90)
    g += E(470, h * .38, 120, 90, "#ffffff", op=.55, flt="blur14") + speed_lines(470, h * .38, W, h, n=80, r0=100, color="#ffffff", op=.5, seed=41)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 70, 50)])


# ---------------------------------------------------------------- P42
def p42():
    h = 700
    g = vgrad(W, h, [(0, "#0a0614"), (.5, "#2a1050"), (1, "#05030a")]) + rglow(500, h * .3, 420, "#8a5cff", .4)
    g += hush_mask(560, h * .3, 3.6, True, True)
    g += mist(300, h * .3, 400, 200, n=6, color="#0a0414", op=.7, seed=42, rmin=40, rmax=90)
    g += hd("june", 250, h * .76, 1.7, dict(eyes="wide", mouth="tiny", look=(3, -4), welling=True), VI, rot=8)
    g += particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=2.6, seed=42) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P43
def p43():
    h = 620
    g = ward(h, seed=43, fire=True, horizon=.6) + dim(h, .3, "#14082a")
    g += hushat(560, h * .96, .55, flip=True)
    pts = "M 20 %d L 60 %d L 140 %d L 200 %d L 300 %d L 360 %d L 380 %d Z" % (h, h * .64, h * .6, h * .68, h * .62, h * .72, h)
    g += hd("june", 200, h * .6, .9, dict(eyes="half", mouth="tiny", look=(3, 0)), VI)
    g += P(pts, "#1a1220", stroke="#0a0610", sw=3) + P(f"M 60 {h * .64} L 140 {h * .6} L 200 {h * .68}", stroke="#5a4a6a", sw=3, op=.6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 38)])


# ---------------------------------------------------------------- P44
def p44():
    h = 900
    g = vgrad(W, h, [(0, "#04060c"), (.6, "#0a1428"), (1, "#03050a")]) + rglow(400, h * .5, 460, "#6ab8ff", .2)
    specs = [("lily4", 40, 40, 330, 280, -5, dict(eyes="normal", mouth="tiny")), ("maren", 430, 150, 330, 280, 4, dict(eyes="half", mouth="flat")),
             ("june", 70, 360, 340, 280, 3, dict(eyes="half", mouth="smile")), ("jonah", 420, 480, 340, 280, -4, dict(eyes="normal", mouth="flat", headset=True)),
             ("x_student_f", 60, 680, 300, 200, -3, dict(eyes="wide", mouth="o"))]
    for key, x, y, w, hh, rot, ex in specs:
        cid = uid("mf")
        inner = f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{w}" height="{hh}"/></clipPath></defs><g clip-path="url(#{cid})">' + R(0, 0, w, hh, "#10182a") + hd(key, w / 2, hh * .52, .8 if hh > 250 else .6, ex, MON if False else None) + R(0, 0, w, hh, "#6ab8ff", op=.12) + '</g>' + R(0, 0, w, hh, "none", stroke="#9ad0ff", sw=3, op=.8)
        g += rglow(x + w / 2, y + hh / 2, w * .7, "#6ab8ff", .18) + G(inner, x, y, 1, rot=rot, op=.9)
    g += phone(470, 690, 150, 230, "", rot=6) if False else ""
    g += G(R(0, 0, 220, 90, "#10182a", stroke="#9ad0ff", sw=2, rx=8) + T(14, 56, "call me after your run?", 20, "#cfe6ff", font="VT323"), 480, 700, 1, rot=5)
    g += G(P("M 0 0 L 60 0 L 50 22 L 10 22 Z", "#e8e0d0", stroke="#6a5a4a", sw=2) + P("M 30 0 L 30 -50 L 60 -6 Z", "#f4f0e8"), 560, 800, 1, rot=-8)
    g += rglow(400, 450, 120, "#ffffff", .15) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 3, 44), (4, 12, 44), (4, 21, 44)] if False else None)


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = ward(h, seed=45, fire=True, horizon=.6) + dim(h, .4, "#14082a")
    g += R(0, h * .62, W, h, "#0a0610")
    g += hush_mask(560, h * .4, 2.3, True, True)
    g += P(f"M 0 {h} L 0 {h * .5} L 120 {h * .56} L 220 {h * .5} L 260 {h}", "#1a1220", stroke="#0a0610", sw=3)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 34)])


# ---------------------------------------------------------------- P46
def p46():
    h = 520
    g = vgrad(W, h, [(0, "#04060c"), (.5, "#0a0a18"), (1, "#03050a")]) + rglow(400, h * .5, 400, "#8a5cff", .3)
    g += R(60, 80, 680, 360, "#0a0610", stroke="#2a2a3a", sw=8, rx=6) + R(60, 80, 680, 360, "#1a1230", op=.4)
    g += P("M 430 80 L 410 180 L 450 250 L 400 330 L 430 440", stroke="#ffffff", sw=3) + P("M 410 180 L 330 210 M 450 250 L 540 280 M 400 330 L 330 380", stroke="#c9a5ff", sw=2, op=.8)
    g += P("M 430 80 L 410 180 L 450 250 L 400 330 L 430 440", stroke="#8a5cff", sw=10, op=.4, flt="blur6")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(10, 6, 80), (60, 80, 30)])


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = vgrad(W, h, [(0, "#04060c"), (.5, "#14082a"), (1, "#03050a")]) + rglow(400, h * .5, 500, "#c9a5ff", .5)
    rnd = random.Random(47)
    for i in range(34):
        a = rnd.uniform(0, 6.283)
        r = rnd.uniform(60, 420)
        x, y = 400 + math.cos(a) * r, h * .5 + math.sin(a) * r * .7
        sz = rnd.uniform(20, 70) * (r / 300 + .4)
        pts = " ".join(f"{x + math.cos(a + k * 2.1 + rnd.uniform(-.4, .4)) * sz:.0f},{y + math.sin(a + k * 2.1) * sz:.0f}" for k in range(3))
        g += f'<polygon points="{pts}" fill="#1a1230" stroke="#e8d8ff" stroke-width="2" opacity=".9"/>'
    g += speed_lines(400, h * .5, W, h, n=80, r0=80, color="#ffffff", op=.5, seed=47) + E(400, h * .5, 70, 70, "#ffffff", op=.7, flt="blur14")
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P48
def p48():
    h = 1050
    g = loc_outer_ward(W, h, seed=48, horizon=.6, fire=True) + R(0, 0, W, h, "#1a1a2a", op=.35)
    ex = [dict(eyes="pin", mouth="cough", sweat=True), dict(eyes="wide", mouth="sob", tears=True), dict(eyes="pin", mouth="o", sweat=True)]
    for i, (x, y, s, fl) in enumerate([(120, .8, .46, False), (330, .86, .54, True), (560, .8, .46, False), (700, .88, .5, True)]):
        g += shadow(x, h * y, 60) + F("x_vigil", "x_vigil", x, h * y, s, DUS, ex[i % 3], flip=fl)
    g += repeat(F("x_citizen_m", "x_citizen_m", 0, 0, 1, DUS, ex[0]), [(220, h * .74, .3), (450, h * .72, .28, True)])
    for k in range(6):
        x = 100 + k * 120
        g += P(f"M {x} {h * .5} q -20 -60 0 -120 q 30 40 20 80 Z", "#ffb35a", op=.8, flt="glow2")
    g += R(60, 120, 680, 170, "none", stroke="#e8e0f0", sw=4, op=.6) if False else ""
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 5, 40), (4, 88, 50)] if False else None)


# ---------------------------------------------------------------- P49
def p49():
    h = 1300
    g = vgrad(W, h, [(0, "#06020e"), (.5, "#1a0c30"), (1, "#05030a")]) + rglow(400, h * .4, 500, "#8a5cff", .25)
    g += mist(-40, h * .86, W + 80, 260, n=8, color="#6a4aa8", op=.3, seed=49, rmin=100, rmax=230)
    g += R(0, h * .92, W, h, "#07040c")
    g += capz(400, h * .98, .47)
    g += particles(0, 0, W, h, n=40, color="#c9a5ff", rmax=2.6, seed=49) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P50
def p50():
    h = 700
    g = vgrad(W, h, [(0, "#06020e"), (.5, "#1a0c30"), (1, "#05030a")]) + rglow(400, h * .8, 440, "#8a5cff", .3)
    g += repeat(murmur(1.0, 1), [(40 + i * 62, h * (.9 + (i % 3) * .03), .5 + (i % 2) * .05) for i in range(13)])
    g += G(wail(1), 200, h * .86, .35) + G(wail(1), 580, h * .88, .38)
    g += tendrils(-20, 0, 820, 0, 9, 560, "#2a1a4a", seed=50, w=(30, 56), sway=90, op=1)
    g += tendrils(0, 0, 800, 0, 8, 420, "#6a4aa8", seed=51, w=(10, 20), sway=60, op=.8)
    g += threads(60, 740, h * .9, h * .9, 40, seed=50, col="#e0d0ff", sw=2.4, op=1)
    g += particles(0, 300, W, 400, n=40, color="#e0d0ff", rmax=3, seed=50) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(30, 4, 40)] if False else None)


# ---------------------------------------------------------------- P51
def p51():
    h = 720
    g = ward(h, seed=51, fire=True, horizon=.6) + dim(h, .3, "#14082a")
    g += capz(1050, h * 1.5, .5, op=1)
    g += P(f"M 600 {h * .05} Q 760 {h * .2} 740 {h * .5}", "#0a0414", stroke="#8a5cff", sw=3) if False else ""
    g += G(tom(0, 0, .42), 330, h * .62, 1, rot=-50)
    g += speed_lines(330, h * .6, W, h, n=50, r0=180, color="#ffffff", op=.35, seed=51)
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, VI), [(60, h * .96, .3), (170, h * .98, .3, True)])
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P52
def p52():
    h = 700
    g = loc_spill(W, h, seed=52, horizon=.55) + dim(h, .3, "#1a0828")
    g += capz(560, h * .72, .22, op=.55)
    g += mist(-40, h * .6, W + 80, 220, n=7, color="#6a4aa8", op=.3, seed=52, rmin=100, rmax=200)
    g += shadow(260, h * .98, 150) + tom(260, h * 1.0, .5)
    g += rglow(300, h * .38, 50, "#ffb35a", .3)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 42), (52, 22, 42)])


# ---------------------------------------------------------------- P53
def p53():
    h = 760
    g = ward(h, seed=53, fire=True, horizon=.6) + dim(h, .3, "#14082a")
    g += capz(560, h * .8, .34, op=.95)
    g += R(0, h * .72, W, 90, "#2a2230", stroke="#0a0610", sw=3)
    for x, a in ((120, 18), (300, -22), (680, 28)):
        g += G(tower(0, 0, .8, h=360), x, h * .74, 1, rot=a)
    g += tendrils(60, h * .2, 760, h * .2, 8, 420, "#05030a", seed=53, w=(24, 44), sway=70, op=.95)
    g += mist(-40, h * .74, W + 80, 120, n=7, color="#8a7ab8", op=.4, seed=53, rmin=80, rmax=170)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P54
def p54():
    h = 640
    g = ward(h, seed=54, fire=True, horizon=.7) + dim(h, .3, "#14082a")
    g += capz(640, h * .65, .16, op=.8)
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, VI), [(560, h * .98, .5), (700, h * .99, .46, True), (440, h * .99, .46)])
    s, z = shot_bust("iona", h, dict(eyes="wide", mouth="frown", brow="worried"), VI, side=-1, s=1.45)
    g += s
    g += P(f"M 150 {h * .12} q 80 -16 160 6 M 90 {h * .18} q 90 -10 170 10", stroke="#cfc0ff", sw=3, op=.35)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(50, 5, 36)])


# ---------------------------------------------------------------- P55
def p55():
    h = 620
    g = loc_crown_chamber(W, h, seed=55) + rglow(250, h * .3, 480, "#fffbe0", .8) + R(150, 0, 200, h, "#ffffff", op=.35, flt="blur14")
    for i in range(4):
        g += E(250, h * .3, 120 + i * 80, 120 + i * 80, "none", stroke="#ffe890", sw=3, op=.4 - i * .08)
    s, z = shot_bust("severin", h, dict(eyes="half", mouth="smirk", brow="sharp"), CO, side=1, s=1.5)
    g += s + vignette(W, h, .35)
    return panel(h, g, zone="left", at=[(4, 6, 34)])


# ---------------------------------------------------------------- P56
def p56():
    h = 700
    g = vgrad(W, h, [(0, "#2a2a3a"), (.5, "#6a6270"), (1, "#a09090")]) + rain(W, h, n=200, color="#b8c8e6", op=.3, seed=56)
    g += R(0, h * .82, W, h, "#1a1418")
    g += capz(400, h * .88, .27, op=.8) + mist(-40, h * .7, W + 80, 200, n=7, color="#6a6a7a", op=.4, seed=56, rmin=100, rmax=200)
    g += tendrils(120, h * .5, 680, h * .5, 6, 300, "#0a0614", seed=56, w=(14, 26), sway=30, op=.6)
    for i in range(8):
        g += P(f"M {80 + i * 90} {h * .82} l {(-1) ** i * 40} 20 l 30 20 Z", "#2a2028", op=.9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30)])


# ---------------------------------------------------------------- P57
def p57():
    h = 600
    g = vgrad(W, h, [(0, "#2a2a3a"), (.55, "#7a6a78"), (1, "#a09090")]) + R(0, h * .7, W, h, "#1a1418")
    g += capz(700, h * .75, .2, op=.7)
    for i, op in enumerate((.18, .3, .45)):
        g += F("solenne", "solenne", 120 + i * 90, h * .96, .5, COLD, dict(eyes="normal", mouth="flat", brow="sharp")).replace("<g", f'<g opacity="{op}"', 1)
    g += shadow(420, h * .96, 90) + F("solenne", "solenne", 420, h * .96, .55, COLD, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += speed_lines(200, h * .6, W, h, n=40, r0=300, color="#ffffff", op=.2, seed=57)
    for i in range(8):
        g += P(f"M {60 + i * 100} {h * .94} l 40 -26 l 30 28 Z", "#2a2028")
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(60, 5, 34)])


# ---------------------------------------------------------------- P58
def p58():
    h = 520
    g = vgrad(W, h, [(0, "#2a2a3a"), (.55, "#6a6270"), (1, "#a09090")]) + rain(W, h, n=100, color="#b8c8e6", op=.25, seed=58)
    g += hush_mask(520, h * .5, 6.0, False, True)
    g += P(f"M 520 {h * .08} L 505 {h * .35} L 535 {h * .55} L 510 {h * .95}", stroke="#8a5cff", sw=7, op=.5, flt="blur6")
    g += R(0, h * .9, W, h, "#1a1418", op=.95) + shadow(140, h * .96, 50) + F("solenne", "solenne", 140, h * .98, .28, COLD)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P59
def p59():
    h = 720
    g = vgrad(W, h, [(0, "#0a0614"), (.5, "#1a0c30"), (1, "#05030a")]) + rglow(400, h * .5, 360, "#8a5cff", .35)
    g += E(400, h * .5, 190, 250, "#05030a") + mist(250, h * .3, 300, 300, n=6, color="#0a0414", op=.8, seed=59, rmin=60, rmax=120)
    g += hd("wren_tunic", 400, h * .5, 1.5, dict(eyes="closed", mouth="flat", hl=False), COLD, body=False)
    g += clipg(0, 0, 400, h, G(hush_mask(0, 0, 6.2, False, True), 150, h * .5, 1, rot=-14)) + clipg(400, 0, 400, h, G(hush_mask(0, 0, 6.2, False, True), 650, h * .5, 1, rot=14))
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P60
def p60():
    h = 480
    g = vgrad(W, h, [(0, "#2a2a3a"), (1, "#a09090")])
    s, z = shot_eyes("solenne", h, dict(eyes="wide", mouth="flat", brow="sharp"), COLD)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom")
