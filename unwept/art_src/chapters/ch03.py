"""Chapter 3: Thirty Nights. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
from chapters.ch02 import rebar, wail_at, pillar, hud_box, glass, gauge

H = dict(cracks=True, mouth="flat", hl=False)   # Jonah in Wren's silt body


def J(**k):
    d = dict(H)
    d.update(k)
    return d


V = VIOL
JF = "wren_tunic", "wren_exile"


def brick_wall(x, y, w, h, seed=1, col="#1c1626", line="#2e2540", rows=None):
    """a ruined stone wall face with mortar lines and a broken top edge"""
    rnd = random.Random(seed)
    g = R(x, y, w, h, col, stroke="#3a2c52", sw=2)
    rh = 34
    for i in range(int(h // rh)):
        yy = y + i * rh
        g += R(x, yy, w, 2, line, op=.8)
        off = (i % 2) * 40
        for bx in range(int(x + off), int(x + w), 80):
            g += R(bx, yy, 2, rh, line, op=.7)
    for _ in range(int(w * h / 14000)):
        bx, by = x + rnd.uniform(10, w - 30), y + rnd.uniform(10, h - 30)
        g += R(bx, by, rnd.uniform(12, 30), rnd.uniform(8, 18), "#0a0710", op=.5)
    return g


def lantern_at(x, y, s=1, rot=0, lit=False):
    return bottle_lantern(x, y, s, rot, lit)


def biscuit(x, y, s=1, rot=0):
    g = R(-26, -26, 52, 52, "#8a7a5c", rx=5, stroke="#3a2e1c", sw=2) + R(-22, -22, 44, 44, "#a8987a", rx=4)
    for dx, dy in ((-12, -12), (12, -12), (-12, 12), (12, 12), (0, 0)):
        g += C(dx, dy, 2.2, "#4a3e28")
    g += P("M -26 20 l 52 0", stroke="#6a5a3c", sw=2, op=.6)
    return G(g, x, y, s, rot=rot)


def tin(x, y, w, h, rot=0, open_=True):
    g = R(0, 0, w, h, "#4a4a52", rx=10, stroke=LINE, sw=3) + R(8, 8, w - 16, h - 16, "#14121a", rx=6)
    g += R(0, 0, w, 10, "#7a7a86", rx=5, op=.7)
    return G(g, x, y, 1, rot=rot)


def stars(h, n=40, seed=2):
    return particles(0, 0, W, h * .5, n=n, color="#ffffff", rmax=1.2, seed=seed)


# ---------------------------------------------------------------- P1
def p1():
    h = 1000
    g = mood_bg("violet", h, seed=3) + loc_spill(W, h, seed=41, horizon=.42)
    g += mist(-100, h * .45, W + 200, 260, n=9, color="#7a4ad0", op=.32, seed=5)
    gy = h * .5
    far, _ = shot_wide("wren_tunic", "wren_exile", h, J(), V, x=640, s=.28, ground=h * .52)
    g += far
    g += mud_splash(400, h * .78, 220, seed=8, col="#07040c", hl="#b48cff")
    g += E(400, h * .8, 190, 36, "#050309") + E(400, h * .79, 120, 18, "#150f24")
    g += lantern_at(404, h * .8, 1.5, rot=-6)
    s, _ = shot_hand(h, "hold", x=402, y=h * .55, s=2.3, ang=176, skin="#cfc6d8", lit=V, side=1)
    g += s
    g += rglow(404, h * .7, 200, "#8a5cff", .18) + particles(150, h * .5, 500, h * .4, n=24, color="#c9a5ff", rmax=2.4, seed=4)
    g += mist(-100, h * .82, W + 200, 160, n=6, color="#5a3aa0", op=.3, seed=6)
    return panel(h, g + vignette(W, h, .65), zone="top")


# ---------------------------------------------------------------- P2
def p2():
    h = 640
    g = mood_bg("dusk", h, seed=9) + rglow(400, 300, 360, "#8a5cff", .14)
    g += lantern_at(400, 470, 3.4, rot=0)
    # candle stub, never lit: cold wick
    g += R(374, 262, 52, 70, "#d8d0b8", rx=6, stroke=LINE, sw=2) + P("M 400 262 l 0 -18", stroke="#1a1410", sw=3)
    g += mud_splash(400, 560, 120, seed=3, col="#07040c")
    s, _ = shot_hand(h, "open", x=400, y=-40, s=2.4, ang=180, skin="#8a7aa0", lit=V, side=1)
    g += s + particles(0, 0, W, h, n=20, color="#c9a5ff", rmax=2, seed=7)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P3
def p3():
    h = 600
    g = loc_spill(W, h, seed=42, horizon=.55)
    gy = h * .9
    g += E(520, gy, 120, 14, "#000", op=.55, flt="blur6")
    g += fig(*JF, 520, gy, .5, J(look=(-3, 4)), rim="#b48cff", lit=V)
    g += lantern_at(470, gy - 215, .5, rot=8)
    g += E(230, gy, 50, 8, "#000", op=.5, flt="blur4") + G(crumb(2.4), 240, gy, 1)
    return panel(h, g + mist(-100, gy - 60, W + 200, 120, n=6, color="#6a4aa0", op=.28, seed=7) + vignette(W, h, .6),
                 zone="top", at=[(26, 8, 22)])


# ---------------------------------------------------------------- P4
def p4():
    h = 620
    g = loc_spill(W, h, seed=43, horizon=.7)
    wall = brick_wall(230, 40, 540, 380, seed=4)
    wall += P("M 230 40 l 60 -24 l 50 18 l 80 -22 l 60 20 l 90 -14 l 60 24 l 0 -2", stroke="#3a2c52", sw=2, op=0)
    ink = "#e0d0b0"
    m = P("M 290 360 Q 340 330 380 350 T 470 300 T 560 260", stroke=ink, sw=3.4, op=.9)
    m += P("M 300 350 l 20 -26 l 22 26 l 18 -20 l 20 20", stroke=ink, sw=3, op=.8)
    m += P("M 450 330 l 0 -60 l 20 -22 l 20 22 l 0 60 Z", stroke=ink, sw=3, op=.8) + P("M 470 272 l 0 -32", stroke=ink, sw=3)
    m += C(640, 130, 44, "none", stroke="#ffe9a8", sw=4, op=.9) + C(640, 130, 62, "#fff0c0", op=.22, flt="blur14")
    m += P("M 604 130 a 36 36 0 0 1 72 0", "#fff4c8", op=.6) + T(640, 82, "LIGHT", 34, "#fff0b8", anchor="middle")
    m += P("M 560 260 Q 600 210 636 172", stroke=ink, sw=3, op=.7, extra='stroke-dasharray="8 8"')
    m += P("M 270 150 l 60 36 M 330 150 l -60 36", stroke="#ff8a7a", sw=4) + T(300, 214, "WAIL NEST — SKIP", 26, "#ff9a8a", anchor="middle")
    m += E(420, 150, 54, 28, "none", stroke=ink, sw=3, op=.5) + T(420, 156, "FOG — ???", 26, ink, anchor="middle")
    m += T(250, 396, "SILT FIELD", 22, ink, op=.8) + T(430, 396, "RUINS", 22, ink, op=.8)
    g += wall + m + rglow(640, 130, 130, "#ffe9a8", .28)
    gy = h * .92
    s, _ = shot_wide(*JF, h, J(look=(4, -2)), V, x=130, s=.42, ground=gy)
    g += s + G(crumb(1.6), 90 + 120, gy, 1)
    g += E(390, 80, 0, 0, "none")
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(4, 3, 44), (4, 16, 44)]) if False else \
        panel(h, g + vignette(W, h, .55), zone="bottom")


# ---------------------------------------------------------------- P5
def p5():
    h = 520
    g = mood_bg("night", h, seed=11) + R(40, 30, 720, 330, "#1a1624", rx=8, stroke="#3a2c52", sw=3)
    g += brick_wall(40, 30, 720, 330, seed=5, col="#1a1624")
    for r in range(3):
        for i in range(10):
            x, y = 70 + i * 68, 62 + r * 82
            g += R(x, y, 52, 52, "none", stroke="#e0d0b0", sw=3, op=.85)
            if r == 0 and i < 2:
                g += P(f"M {x + 4} {y + 4} L {x + 48} {y + 48} M {x + 48} {y + 4} L {x + 4} {y + 48}", stroke="#ff9a7a", sw=5)
    g += T(400, 316, "GOAL: LIGHT.   CONDITION: 30 NIGHTS.", 34, "#fff0b8", anchor="middle")
    g += rglow(400, 310, 300, "#ffe9a8", .1)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P6
def p6():
    h = 760
    g = mood_bg("dusk", h, seed=12) + rglow(400, 200, 360, "#8a5cff", .14)
    g += brick_wall(120, -20, 560, h + 40, seed=6, col="#17121f")
    for i in range(5):
        g += R(120 + (i * 137) % 480, 160 + i * 130, 110, 22, "#0a0710", op=.6)
    g += R(60, -20, 80, h + 40, "#0a0710") + R(660, -20, 80, h + 40, "#0a0710")
    g += P("M 380 460 l -30 -90 M 380 460 l 30 -110", stroke="#0a0710", sw=0)
    s1, _ = shot_hand(h, "open", x=330, y=300, s=2.6, ang=165, skin="#8a7aa0", lit=V, side=1)
    s2, _ = shot_hand(h, "open", x=520, y=470, s=2.4, ang=200, skin="#8a7aa0", lit=V, side=-1)
    g += s1 + s2
    for k in range(8):
        g += P(f"M {260 + k * 36} {640 + (k % 3) * 20} l 0 90", stroke="#c9a5ff", sw=2, op=.22)
    g += particles(150, 150, 500, 500, n=20, color="#c9a5ff", rmax=2.2, seed=2)
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = loc_black_water(W, h, seed=13, horizon=.55)
    wy = h * .62
    g += mist(-100, wy - 120, W + 200, 160, n=6, color="#5a6ab0", op=.25, seed=5)
    g += R(160, wy - 230, 460, 250, "#1c1c26", stroke="#3a3a52", sw=3)
    g += P(f"M 140 {wy - 230} L 640 {wy - 230} L 600 {wy - 270} L 180 {wy - 270} Z", "#14141c", stroke="#3a3a52", sw=3)
    for i in range(4):
        g += R(160, wy - 220 + i * 34, 460, 2, "#2e2e42", op=.8)
    g += R(260, wy - 150, 80, 110, "#07070c") + R(420, wy - 160, 90, 80, "#07070c", rx=4)
    g += P(f"M 520 {wy - 150} L 560 {wy - 150} L 570 {wy - 30} L 510 {wy - 30} Z", "#0a0a10")
    # sign: silver lantern stamp
    sg = R(-60, -40, 120, 80, "#2c3040", stroke="#6a7088", sw=3)
    sg += R(-14, -22, 28, 36, "none", stroke="#c8d0e0", sw=3, rx=4) + P("M -8 -22 l 8 -14 l 8 14", stroke="#c8d0e0", sw=3) + C(0, -4, 6, "#dfe6f4", op=.9)
    g += G(sg, 590, wy - 220, 1, rot=-8)
    # lantern glaive leaning
    g += P(f"M 120 {wy + 20} L 210 {wy - 260}", stroke="#4a3626", sw=10) + P(f"M 210 {wy - 260} l -26 -50 l 36 14 l 20 -10 Z", "#7a5a46", stroke=LINE, sw=2)
    g += C(206, wy - 230, 10, "none", stroke="#8a6a52", sw=3)
    # green cloth scraps
    g += P(f"M 520 {wy - 20} q 30 -50 60 -20 q 30 20 40 -10 l 10 40 q -50 24 -110 -10 Z", "#2e4a38", stroke="#14241a", sw=2, op=.9)
    g += R(0, wy, W, h - wy, "#05060c", op=.88)
    for i in range(7):
        g += E(120 + i * 100, wy + 20 + (i % 3) * 22, 60, 3, "none", stroke="#6a7ab8", sw=1.4, op=.35)
    g += P(f"M 140 {wy} L 640 {wy}", stroke="#4a5ab8", sw=2, op=.6)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(52, 6, 40)])


# ---------------------------------------------------------------- P8
def p8():
    h = 540
    g = mood_bg("dusk", h, seed=14) + rglow(400, 300, 340, "#8a5cff", .12)
    g += R(70, 130, 660, 340, "#5a5560", rx=14, stroke=LINE, sw=4) + R(88, 148, 624, 304, "#1a1620", rx=8)
    g += R(86, 100, 628, 54, "#6a6674", rx=8, stroke=LINE, sw=3)
    g += R(70, 150, 140, 190, "#7a7060", rx=3)  # label scrap
    g += T(140, 200, "VIGIL", 30, "#2a2418", anchor="middle", font="Georgia", weight="bold") \
        + T(140, 238, "RATIONS", 26, "#2a2418", anchor="middle", font="Georgia", weight="bold") \
        + T(140, 276, "Y281", 26, "#2a2418", anchor="middle", font="Georgia") + T(140, 312, "HARDTACK", 24, "#2a2418", anchor="middle", font="Georgia", weight="bold")
    for r in range(3):
        for c in range(7):
            g += biscuit(250 + c * 66, 190 + r * 90, .95, rot=((r * 7 + c * 3) % 5) - 2)
    s, _ = shot_hand(h, "open", x=660, y=60, s=2.2, ang=-30, skin="#9a8aa8", lit=V, side=-1)
    g += s + particles(0, 0, W, h, n=14, color="#c9a5ff", rmax=1.8, seed=3)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(60, 62), (4, 4, 40)]) if False else panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P9
def p9():
    h = 720
    g = loc_spill(W, h, seed=44, horizon=.5)
    g += R(0, h * .72, W, h * .3, "#0a0710", op=.7)
    s, z = shot_bust("wren_tunic", h, J(mouth="open", eyes="half", brow="soft", look=(-2, 3)), V, side=1, s=1.45)
    g += s
    gy = h * .94
    for i in range(14):
        g += biscuit(60 + (i * 53) % 330, gy - 8 - (i % 3) * 9, .2 + (i % 2) * .08, rot=i * 30)
    g += E(220, gy, 80, 10, "#000", op=.5, flt="blur4") + G(crumb(2.7), 215, gy, 1)
    g += particles(150, h * .5, 400, h * .4, n=22, color="#c8b890", rmax=2.4, seed=6, flt=None)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(60, 4, 30), (4, 3, 46), (4, 60, 30), (46, 52, 46)])


# ---------------------------------------------------------------- P10
def p10():
    h = 560
    g = loc_black_water(W, h, seed=15, horizon=.4)
    g += R(0, h * .6, W, h * .4, "#0a0710")
    coat = P("M 140 380 Q 200 300 330 310 Q 470 300 560 340 Q 640 380 610 450 Q 500 490 360 470 Q 210 490 150 440 Z", "#2f4d3a", stroke="#14241a", sw=3)
    coat += P("M 330 312 q 20 70 -10 150 M 240 330 q 30 50 10 120 M 470 320 q -10 70 20 140", stroke="#1c3225", sw=3, op=.8)
    coat += P("M 150 400 l -50 40 l 30 20 l 40 -30 Z", "#2a4434") + C(334, 380, 8, "#c8d0e0") + C(334, 380, 4, "#2a3040")
    g += coat
    slab = P("M 330 250 L 700 220 L 740 400 L 430 430 L 380 360 Z", "#16121e", stroke="#3a2c52", sw=3)
    slab += P("M 430 290 l 60 40 l -10 50 M 600 260 l 20 100", stroke="#0a0710", sw=5)
    g += slab
    g += P("M 120 470 l 60 -24 l 40 30 l -50 14 Z M 560 460 l 50 -20 l 50 26 l -60 18 Z", "#140f1c", stroke="#2e2540", sw=2)
    g += mist(-100, 420, W + 200, 140, n=6, color="#5a6ab0", op=.22, seed=4)
    return panel(h, g + vignette(W, h, .65), zone="top")


def fog(h, n=10, op=.4, seed=1, y0=0.0, col="#9a7ad8"):
    g = ""
    for i in range(n):
        g += mist(-100, y0 + (h - y0) * i / n, W + 200, 160, n=5, color=col, op=op, seed=seed + i, rmin=100, rmax=240)
    return g


def pw(s=1.0):
    """Panic-Wrack: a knot of thin angular limbs and wide white eyes, origin at its centre"""
    rnd = random.Random(7)
    g = ""
    for i in range(11):
        a = i / 11 * math.tau + rnd.uniform(-.2, .2)
        L = rnd.uniform(70, 130)
        x1, y1 = math.cos(a) * L * .5, math.sin(a) * L * .5
        x2, y2 = x1 + math.cos(a + rnd.uniform(-1.2, 1.2)) * L * .6, y1 + math.sin(a + rnd.uniform(-1.2, 1.2)) * L * .6
        g += P(f"M 0 0 L {x1:.0f} {y1:.0f} L {x2:.0f} {y2:.0f}", stroke="#0a0710", sw=7, cap="round") + P(f"M 0 0 L {x1:.0f} {y1:.0f} L {x2:.0f} {y2:.0f}", stroke="#6a4a9a", sw=1.6, op=.8)
    g += E(0, 0, 34, 30, "#0d0818", stroke="#6a4a9a", sw=2)
    for ex, ey, r in ((-12, -6, 12), (10, 4, 14), (-2, 16, 9)):
        g += C(ex, ey, r, "#f4f0ff", stroke="#0a0710", sw=1.5) + C(ex + 1, ey, r * .25, "#0a0710")
    return G(g, 0, 0, s)


def statue(x, y, h, col="#3a3448", broken=0):
    """a broken stone statue: silhouette model in stone colour, snapped at `broken` fraction from top"""
    cid = uid("st")
    cut = h * broken
    g = f'<defs><clipPath id="{cid}"><path d="M {x - 120} {y - h - 20 + cut} L {x - 40} {y - h + cut + 14} L {x + 20} {y - h + cut - 8} L {x + 120} {y - h + cut + 10} L {x + 120} {y + 10} L {x - 120} {y + 10} Z"/></clipPath></defs>'
    g += f'<g clip-path="url(#{cid})">{G(human_silhouette(h, col), x, y, 1)}</g>'
    g += R(x - 46, y, 92, 26, "#2a2438", stroke="#4a4060", sw=2)
    return g


# ---------------------------------------------------------------- P11
def p11():
    h = 520
    g = mood_bg("violet", h, seed=16)
    for i in range(4):
        g += R(90 + i * 200, 80 + (i % 2) * 40, 46, h, "#1a1030", op=.5 - i * .06)
    g += fog(h, 9, .5, 3) + rglow(400, 260, 260, "#c9a5ff", .18)
    g += particles(0, 0, W, h, n=30, color="#e0ccff", rmax=2.6, seed=5)
    return panel(h, g + vignette(W, h, .75), zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 700
    g = mood_bg("violet", h, seed=17) + fog(h, 6, .45, 5)
    g += G(hush(), 410 - 80, h * .98 - 965 * .62 * 0, .62) if False else G(hush(), 250, h * .96 - 965 * .66, .66)
    g += fog(h, 8, .5, 20, y0=h * .2) + rglow(400, 330, 280, "#c9a5ff", .12)
    return panel(h, g + vignette(W, h, .7), zone="top", at=[(52, 6, 36)])


# ---------------------------------------------------------------- P13
def p13():
    h = 440
    a = mood_bg("violet", h, seed=18) + fog(h, 5, .5, 4) + G(hush(), 120, h - 965 * .26, .26) + fog(h, 4, .4, 14, y0=h * .3)
    b = mood_bg("violet", h, seed=19) + fog(h, 5, .4, 6) + G(hush(), 70, h - 965 * .46, .46) + fog(h, 3, .35, 16, y0=h * .5)
    # a bead of sweat: the moment of fear that pulls it closer
    b += hd("wren_tunic", 300, h - 40, .62, J(eyes="normal", brow="worried", sweat=True), V)
    cw = 396
    def cell(inner, x):
        cid = uid("c")
        return f'<defs><clipPath id="{cid}"><rect x="{x}" y="0" width="{cw}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{G(inner, x, 0, 1)}</g>'
    g = cell(a, 0) + cell(b, 404)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(30, 4, 40), (4, 80, 40)])


# ---------------------------------------------------------------- P14
def p14():
    h = 600
    g = mood_bg("dusk", h, seed=20) + fog(h, 6, .4, 8)
    g += G(hush(), 560, h * .96 - 965 * .4, .4)
    s, z = shot_bust("wren_tunic", h, J(eyes="wide", brow="sharp", mouth="grit", look=(4, -2)), V, side=-1, s=1.45)
    g += s + fog(h, 3, .3, 30, y0=h * .5)
    return panel(h, g + vignette(W, h, .65), zone="right")


# ---------------------------------------------------------------- P15
def p15():
    h = 480
    g = mood_bg("dusk", h, seed=21)
    s, _ = shot_eyes("wren_tunic", h, J(eyes="half", brow="flat", look=(0, 0)), dict(V, rim="#c9a5ff"))
    g += s + vignette(W, h, .7)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P16
def p16():
    h = 520
    g = mood_bg("dusk", h, seed=22) + fog(h, 4, .35, 9)
    gy = h * .9
    g += R(0, gy, W, h, "#07050b") + E(300, gy, 90, 10, "#000", op=.5, flt="blur6")
    g += fig(*JF, 250, gy, .5, J(eyes="half", brow="flat"), rim="#b48cff", lit=V)
    hs = G(hush(), 640, gy - 965 * .45, .45)
    g += hs + P(f"M 640 {gy - 400} l 4 -10 l -6 -6", stroke="#c9a5ff", sw=2, op=.5)
    for i in range(3):
        g += P(f"M {330 + i * 70} {gy + 14} q 20 -8 40 0", stroke="#3a2c52", sw=2)
    g += fog(h, 5, .3, 11, y0=h * .45)
    return panel(h, g + vignette(W, h, .65), zone="top")


# ---------------------------------------------------------------- P17
def p17():
    h = 600
    g = mood_bg("violet", h, seed=23) + fog(h, 4, .3, 12)
    g += G(hush(), 560, h * .98 - 965 * 1.0 * .75 * 0, .75) if False else G(hush(), 330, h + 40 - 965 * .75, .75)
    g += rebar(30, 340, 520, 330, 16) + rglow(420, 330, 120, "#c9a5ff", .7)
    s, _ = shot_hand(h, "fist", x=60, y=250, s=2.0, ang=-90, skin="#cfc6d8", lit=V, side=1)
    g += s + shot_impact(h, 430, 330, "#c9a5ff")[0] + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(60, 6, 30)])


# ---------------------------------------------------------------- P18
def p18():
    h = 800
    g = mood_bg("violet", h, seed=24) + fog(h, 5, .3, 3)
    hs = G(hush(), 330, 470 - 965 * .5, .5)
    g += G(hs, 0, 0, 1, op=.55)
    for i in range(14):
        x = 200 + i * 28
        g += P(f"M {x} {330 + (i % 4) * 30} q {-30 + i * 6} -90 {10 + i * 4} -240", stroke="#c9a5ff", sw=2.4, op=.5 - (i % 5) * .06, flt="glow")
    g += knot(400, 450, 30, "#b78cff", 4) + rglow(400, 450, 140, "#b78cff", .4)
    g += particles(150, 100, 500, 400, n=26, color="#e0ccff", rmax=2.4, seed=8)
    s, _ = shot_bust("wren_tunic", h, J(eyes="closed", brow="worried", mouth="o"), V, side=-1, s=1.15)
    g += s
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(6, 4, 70), None, (14, 12, 72), (56, 56, 36)])


# ---------------------------------------------------------------- P19
def p19():
    h = 520
    g = mood_bg("dusk", h, seed=25) + loc_spill(W, h, seed=45, horizon=.55)
    gy = h * .86
    for i, (x, hh, br) in enumerate(((120, 230, .0), (330, 260, .22), (620, 240, .3), (730, 200, .1))):
        g += statue(x, gy - 40 - (i % 2) * 20, hh, "#6a6482", br)
    trail = ""
    for k, (x, y, op) in enumerate(((120, 380, .12), (260, 320, .2), (420, 400, .3), (560, 330, .45))):
        trail += G(pw(.55), x, y, 1, op=op)
    g += trail + G(pw(.9), 690, 360, 1)
    g += P("M 120 380 L 260 320 L 420 400 L 560 330 L 690 360", stroke="#c9a5ff", sw=2, op=.35, extra='stroke-dasharray="6 8"')
    g += mist(-100, gy - 40, W + 200, 100, n=6, color="#6a4aa0", op=.3, seed=2)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 4, 38)])


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = loc_spill(W, h, seed=46, horizon=.5)
    gy = h * .92
    g += fig(*JF, 300, gy, .62, J(eyes="wide", brow="sharp", look=(4, 0)), rim="#b48cff", lit=V)
    g += G(pw(1.5), 560, h * .5, 1)
    g += P("M 620 120 Q 520 240 360 380", stroke="#ffffff", sw=10, op=.85, flt="glow") + P("M 640 140 Q 530 270 380 410", stroke="#c9a5ff", sw=4, op=.7)
    g += speed_lines(450, h * .5, W, h, n=40, r0=260, color="#ffffff", op=.2, seed=3)
    return panel(h, g + vignette(W, h, .6), zone="top")


def plaza(h, seed, hz=.55):
    return mood_bg("dusk", h, seed=seed) + loc_spill(W, h, seed=seed, horizon=hz)


def hud_dot(x, y, r=9, col="#7dffb0"):
    return C(x, y, r, col, flt="glow") + C(x, y, r * 2.2, "none", stroke=col, sw=1.5, op=.5)


# ---------------------------------------------------------------- P21
def p21():
    h = 620
    g = plaza(h, 47)
    gy = h * .9
    g += statue(560, gy - 20, 420, "#6a6482", .0)
    g += R(0, gy - 20, W, h, "#07050b", op=.6)
    s, _ = shot_bust("wren_tunic", h, J(eyes="half", brow="sharp", look=(3, -1)), V, side=-1, s=1.15)
    g += s
    for i, (x, y) in enumerate(((90, 190), (300, 150), (470, 230), (660, 160), (230, 300), (700, 300))):
        g += hud_dot(x, y, 8 + (i % 2) * 3)
    g += T(60, 70, "FOUND: 6 LANDINGS", 26, "#7dffb0", op=.85) + R(0, 0, W, h, "none", stroke="#7dffb0", sw=3, op=.2)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P22
def p22():
    h = 620
    g = mood_bg("screen", h, seed=26) + R(0, h * .12, W, h * .8, "#06100e", op=.6)
    pts = [(120, 420), (300, 180), (520, 440), (680, 200), (400, 330)]
    for a, b in zip(pts, pts[1:] + pts[:1]):
        g += P(f"M {a[0]} {a[1]} L {b[0]} {b[1]}", stroke="#7dffb0", sw=2.4, op=.7, extra='stroke-dasharray="10 8"')
    for i, (x, y) in enumerate(pts):
        g += hud_dot(x, y, 10)
    g += hud_dot(400, 560, 18, "#ff7a7a") + T(430, 566, "FEAR", 24, "#ff9a8a")
    g += P("M 400 560 L 300 180", stroke="#ff7a7a", sw=2, op=.5)
    g += R(0, 0, W, h, "none", stroke="#7dffb0", sw=3, op=.25)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 3, 50), (4, 15, 50)])


# ---------------------------------------------------------------- P23
def p23():
    h = 560
    g = plaza(h, 48)
    s, _ = shot_hand(h, "relaxed", x=140, y=-10, s=0.01, skin="#cfc6d8", lit=V) if False else ("", "")
    g += hd("wren_tunic", 210, 280, 1.5, J(eyes="normal", brow="soft", look=(5, 3)), V)
    gy = h * .94
    g += E(610, gy, 70, 10, "#000", op=.5, flt="blur4") + G(crumb(3.2, False, "curious"), 610, gy, 1)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(56, 3, 24), (56, 22, 24), (40, 40, 24)])


# ---------------------------------------------------------------- P24
def p24():
    h = 520
    g = plaza(h, 49, .6)
    gy = h * .9
    g += statue(180, gy - 10, 250, "#6a6482", .1)
    g += E(600, gy, 80, 10, "#000", op=.5, flt="blur4") + G(crumb(3.0, True), 600, gy, 1)
    for k in range(3):
        g += P(f"M {520 - k * 10} {gy - 120 + k * 30} l -30 0 M {680 + k * 10} {gy - 120 + k * 30} l 30 0", stroke="#c9a5ff", sw=2.5, op=.6)
    g += fig(*JF, 110, gy - 4, .27, J(), rim="#b48cff", lit=V) * 0
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(52, 4, 40), (4, 4, 38)])


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = mood_bg("violet", h, seed=27) + loc_spill(W, h, seed=50, horizon=.5)
    gy = h * .9
    g += fig(*JF, 580, gy, .6, J(brow="sharp", eyes="half", look=(-4, 0)), rim="#b48cff", lit=V)
    g += rebar(440, gy - 280, 160, gy - 330, 12)
    g += G(pw(1.2), 130, gy - 330, 1) + rglow(160, gy - 330, 90, "#c9a5ff", .6)
    g += P("M 40 150 L 200 300", stroke="#ffffff", sw=4, op=.7) + speed_lines(150, gy - 330, W, h, n=30, r0=180, color="#c9a5ff", op=.3, seed=2)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[None, (40, 3, 36)])


# ---------------------------------------------------------------- P26
def p26():
    h = 640
    g = plaza(h, 51)
    gy = h * .92
    g += hd("wren_tunic", 520, 300, 1.6, J(mouth="open", eyes="half", brow="soft"), UNDER)
    g += knot(250, 330, 30, "#b78cff", 5) + rglow(250, 330, 160, "#b78cff", .3)
    g += E(150, gy, 70, 9, "#000", op=.5, flt="blur4") + G(crumb(2.4, False, "sleepy"), 120, gy, 1) * 0
    g += E(120, gy, 60, 9, "#000", op=.5, flt="blur4") + G(crumb(2.4, False, "sleepy"), 120, gy, 1)
    for i in range(6):
        g += note_glyph(300 + i * 40, 120 + (i % 3) * 20, 1.0, "#ffd56b")
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(4, 3, 40), (46, 3, 50), (56, 58, 40), (5, 64, 24)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = mood_bg("violet", h, seed=28) + loc_spill(W, h, seed=52, horizon=.5)
    for i in range(4):
        x = 80 + i * 200
        g += P(f"M {x} {h * .52} L {x} {h * .1} Q {x + 90} {h * .0} {x + 180} {h * .1} L {x + 180} {h * .52}", stroke="#2e2540", sw=36, op=.9)
    gy = h * .9
    g += repeat(wail(1.0), [(170, gy, .5), (400, gy + 20, .6, True), (640, gy, .5)])
    g += mist(-100, gy - 60, W + 200, 120, n=6, color="#6a4aa0", op=.3, seed=2)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 3, 38), (52, 3, 44)])


# ---------------------------------------------------------------- P28
def p28():
    h = 600
    g = mood_bg("dusk", h, seed=29) + R(0, 0, W, h, "#05030a", op=.6)
    g += P(f"M -20 80 L 820 40 L 820 140 L -20 200 Z", "#14101c", stroke="#2e2540", sw=3)
    g += P(f"M -20 {h} L -20 420 L 300 380 L 520 420 L 820 390 L 820 {h} Z", "#0a0710", stroke="#2e2540", sw=3)
    s, _ = shot_bust("wren_tunic", h, J(eyes="half", brow="flat", look=(0, 4), mouth="flat"), V, side=-1, s=1.4)
    g += s + biscuit(600, 460, 1.4, 12) + hud_box(480, 380, 240, 170, "#ffcf6a", None) * 0
    s2, _ = shot_hand(h, "relaxed", x=610, y=400, s=1.6, ang=14, skin="#cfc6d8", lit=V, side=-1)
    g += s2 + biscuit(612, 520, 1.1, 14)
    return panel(h, g + vignette(W, h, .75), zone="top", at=[(48, 5, 46), (56, 28, 36)])


# ---------------------------------------------------------------- P29
def p29():
    h = 560
    g = mood_bg("dusk", h, seed=30) + R(0, 0, W, h, "#05030a", op=.5)
    s, _ = shot_hand(h, "fist", x=300, y=60, s=2.4, ang=0, skin="#cfc6d8", lit=V, side=1)
    g += s + biscuit(300, 440, 1.5, -8)
    for i in range(10):
        g += T(520, 130 + i * 0, "", 10)
    g += E(600, 240, 120, 120, "none", stroke="#ffcf6a", sw=6, op=.8) + T(600, 262, "7", 130, "#ffcf6a", anchor="middle", op=.9)
    g += rglow(600, 240, 220, "#ffcf6a", .15)
    return panel(h, g + vignette(W, h, .7), zone="bottom")


# ---------------------------------------------------------------- P30
def p30():
    h = 760
    g = mood_bg("violet", h, seed=31) + loc_spill(W, h, seed=53, horizon=.5)
    gy = h * .9
    g += G(wail(.95), 590, gy, 1) + G(wail(.7), 160, gy - 40, 1) + rglow(590, gy - 440, 110, "#b48cff", .3)
    g += fig(*JF, 420, gy - 30, .55, J(mouth="open", eyes="half", brow="sharp"), rim="#b48cff", lit=V)
    ghost = fig(*JF, 330, gy - 80, .55, J(), rim="#b48cff", lit=V)
    g += G(ghost, 0, 0, 1, op=.3)
    g += biscuit(480, gy - 330, .7, 10) + rebar(540, gy - 360, 640, gy - 240, 8)
    g += shot_impact(h, 590, gy - 300, "#c9a5ff")[0]
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 3, 28)])


def ribs(h, n=6, x0=-60, x1=860, base=None, col="#8a8a98", seed=3, thick=34):
    """calcified rib arches rising from the ground, big stone-grey curves"""
    base = base if base is not None else h
    g = ""
    step = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * step
        top = h * (.04 + .06 * abs(math.sin(i * 1.3)))
        g += P(f"M {x} {base} C {x + 20} {base * .5} {x + step * .15} {top} {x + step * .6} {top + 10}", stroke="#14121c", sw=thick + 8)
        g += P(f"M {x} {base} C {x + 20} {base * .5} {x + step * .15} {top} {x + step * .6} {top + 10}", stroke=col, sw=thick)
        g += P(f"M {x + 8} {base} C {x + 28} {base * .5} {x + step * .15 + 8} {top + 6} {x + step * .6} {top + 18}", stroke="#c4c4d0", sw=5, op=.5)
    return g


# ---------------------------------------------------------------- P31
def p31():
    h = 520
    g = mood_bg("violet", h, seed=32) + loc_spill(W, h, seed=54, horizon=.55)
    gy = h * .9
    for i, x in enumerate((130, 300, 470)):
        g += G(wail(.5), x, gy - i * 14, 1, op=.28 - i * .04)
        g += T(x - 30, gy - 330 - i * 20, "×3.0", 44, "#ffd56b", op=.55 - i * .1)
    s, _ = shot_bust("wren_tunic", h, J(mouth="smirk", eyes="half", look=(-3, 2)), V, side=1, s=1.35)
    g += s + biscuit(560, 400, 1.0, 18)
    g += particles(0, 0, W, h, n=24, color="#d8c0ff", rmax=2.6, seed=8)
    return panel(h, g + vignette(W, h, .6), zone="left")


# ---------------------------------------------------------------- P32
def p32():
    h = 520
    g = mood_bg("dusk", h, seed=33) + rglow(600, h * .6, 260, "#8a5cff", .18)
    g += drowned_ruins(W, h, horizon=.7, seed=6, detail=.5).replace('</', '</', 1)
    g += ribs(h * .86, 7, -30, 840, base=h * .88, col="#7a7a8c", thick=30)
    g += R(0, h * .86, W, h * .2, "#07050b") + mist(-100, h * .78, W + 200, 100, n=6, color="#6a4aa0", op=.3, seed=2)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 3, 36), (4, 14, 50)])


# ---------------------------------------------------------------- P33
def p33():
    h = 640
    g = mood_bg("violet", h, seed=34) + R(0, h * .86, W, h, "#05030a")
    g += ribs(h * .9, 5, -80, 880, base=h * .9, col="#4e4e60", thick=44)
    g += repeat(wail(1.0), [(70, h * .96, .32), (730, h * .96, .32, True)])
    g += hd("wren_tunic", 330, 330, 1.3, J(eyes="closed", brow="flat", mouth="flat"), V, rot=-10)
    g += E(600, h * .9, 80, 10, "#000", op=.5, flt="blur4")
    g += lantern_at(600, h * .9 - 10, 1.5) + rglow(600, h * .78, 150, "#8a5cff", .55)
    g += G(crumb(1.1, False, "sleepy"), 600, h * .9 - 8, 1)
    return panel(h, g + vignette(W, h, .65), zone="top", at=[(4, 3, 40), (54, 3, 42)])


# ---------------------------------------------------------------- P34
def p34():
    h = 600
    g = mood_bg("dusk", h, seed=35) + R(150, -20, 500, h + 40, "#5a5a6c", stroke="#14121c", sw=6)
    g += R(150, -20, 70, h + 40, "#8a8a9c", op=.5) + R(580, -20, 70, h + 40, "#2e2e3c", op=.5)
    rnd = random.Random(5)
    for i in range(13):
        y = 150 + i * 34
        g += P(f"M 200 {y} l {rnd.uniform(220, 380):.0f} {rnd.uniform(-3, 3):.0f}", stroke="#2a2a34", sw=3, op=.8)
        g += P(f"M 200 {y + 3} l {rnd.uniform(200, 340):.0f} 0", stroke="#a8a8b8", sw=1, op=.35)
    g += P("M 200 100 l 230 0", stroke="#2a2a34", sw=5) + P("M 200 118 l 160 0", stroke="#2a2a34", sw=2)
    g += rglow(400, 300, 300, "#8a5cff", .12)
    return panel(h, g + vignette(W, h, .65), zone="top")


# ---------------------------------------------------------------- P35
def p35():
    h = 520
    g = mood_bg("dusk", h, seed=36) + ribs(h * .6, 4, 100, 700, base=h * .6, col="#4e4e60", thick=28) * 0
    g += P(f"M 0 0 L {W} 0 L {W} 120 Q 400 -40 0 120 Z", "#4e4e60") + P(f"M -20 {h} Q 200 {h * .15} 340 -20", stroke="#6a6a7c", sw=40, op=.8) + P(f"M 820 {h} Q 600 {h * .15} 460 -20", stroke="#6a6a7c", sw=40, op=.8)
    g += hd("wren_tunic", 400, 330, 1.4, J(eyes="half", look=(0, -5), brow="flat"), V, rot=0)
    return panel(h, g + vignette(W, h, .7), zone="top", at=[(4, 4, 36), (4, 18, 50)])


# ---------------------------------------------------------------- P36
def p36():
    h = 660
    g = loc_black_water(W, h, seed=37, horizon=.62)
    wy = h * .7
    g += P(f"M 140 {wy} L 140 160 L 260 60 L 400 20 L 540 60 L 660 160 L 660 {wy} Z", "#100c1c", stroke="#3a2c52", sw=3)
    g += C(400, 270, 150, "#05030a", stroke="#6a4a8a", sw=8)
    for k in range(12):
        a = k / 12 * math.tau
        g += P(f"M 400 270 L {400 + math.cos(a) * 150:.0f} {270 + math.sin(a) * 150:.0f}", stroke="#6a4a8a", sw=4)
    g += P("M 330 320 l 50 -60 l 30 40 l 40 -70 l 40 60 l -40 70 Z", "#0a0710", op=.0)
    g += rglow(400, 270, 200, "#8a5cff", .25)
    g += fig(*JF, 400, wy + 70, .26, J(), rim="#b48cff", lit=V)
    g += R(0, wy - 6 + 70 - 20, W, h, "#05060c", op=.9)
    g += E(400, wy + 52, 80, 6, "none", stroke="#6a7ab8", sw=2, op=.6)
    g += mist(-100, wy - 40, W + 200, 100, n=5, color="#5a6ab0", op=.25, seed=3)
    return panel(h, g + vignette(W, h, .65), zone="top")


# ---------------------------------------------------------------- P37
def p37():
    h = 520
    g = mood_bg("lake", h, seed=38)
    wy = h * .78
    for i in range(5):
        x = 80 + i * 150
        g += R(x, 40, 50, wy - 40, "#1a1530", stroke="#3a2c52", sw=2) + P(f"M {x + 25} 40 Q {x + 100} -30 {x + 175} 40", stroke="#2a2040", sw=30, op=.7)
    cols = ["#a04a3a", "#c0a050", "#4a6aa0", "#7a4a8a"]
    for i in range(4):
        x = 140 + i * 150
        g += R(x, 120, 96, 200, cols[i], rx=6, op=.45, stroke="#3a2c52", sw=2) + C(x + 48, 200, 22, "#e8d8b0", op=.35)
    for i, x in enumerate((60, 330, 560, 720)):
        g += E(x, wy - 4, 40, 18, "#8a5cff", op=.55, flt="glow") + E(x, wy - 4, 22, 10, "#d8c0ff", op=.5)
    g += R(0, wy, W, h - wy, "#05060c") + R(0, wy, W, 3, "#4a5ab8", op=.5)
    for i in range(8):
        g += E(80 + i * 95, wy + 28 + (i % 3) * 18, 50, 3, "none", stroke="#8a5cff", sw=1.4, op=.4)
    g += mist(-100, wy - 60, W + 200, 100, n=5, color="#6a4aa0", op=.25, seed=3)
    return panel(h, g + vignette(W, h, .6), zone="top")


def mural_frame(w, h, col="#2a2236"):
    return R(10, 10, w - 20, h - 20, "none", stroke=col, sw=22) + R(24, 24, w - 48, h - 48, "none", stroke="#6a5a78", sw=2, op=.6)


# ---------------------------------------------------------------- P38
def p38():
    h = 620
    g = mood_bg("fire", h, seed=39) + R(0, 0, W, h, "#8a5a3a", op=.12)
    g += rglow(400, h * .6, 420, "#ff7a1a", .25)
    kings = ""
    for i in range(7):
        x = 90 + i * 100
        sil = G(human_silhouette(300, "#1a0c08"), x, h * .72, 1)
        crown = P(f"M {x - 22} {h * .72 - 300} l 6 -22 l 8 14 l 8 -22 l 8 22 l 8 -14 l 6 22 Z", "#ffcf6a", stroke="#3a1c08", sw=2)
        heart = C(x, h * .72 - 200, 24, "#ffb35a", flt="glow2") + C(x, h * .72 - 200, 10, "#fff0c0")
        kings += sil + crown + heart
    g += kings
    for k in range(16):
        x = 40 + k * 48
        g += P(f"M {x} {h * .8} l 8 -90", stroke="#2a1008", sw=3) + P(f"M {x + 8} {h * .8 - 90} l 8 -12 l -4 14 Z", "#ffb35a")
    g += R(0, h * .84, W, h * .2, "#100604")
    for k in range(20):
        g += P(f"M {(k * 97) % 800} -10 l -10 {90 + (k % 4) * 30}", stroke="#8a8a98", sw=6, op=.55)
    g += mural_frame(W, h, "#2a1008") + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 6, 46)])


# ---------------------------------------------------------------- P39
def p39():
    h = 620
    g = mood_bg("violet", h, seed=40) + R(0, 0, W, h, "#1a1030", op=.4)
    g += E(400, 190, 170, 80, "#e8e0f0", op=.85, stroke="#2a2236", sw=5) + C(400, 190, 60, "#4a3a78") + C(400, 190, 24, "#0a0710") + C(386, 176, 8, "#ffffff")
    for i in range(7):
        x = 290 + i * 36
        g += P(f"M {x} 250 q {-30 + i * 10} 120 {-60 + i * 20} 260", stroke="#7a9cff", sw=4, op=.6)
    g += P("M 0 270 Q 200 330 400 300 T 800 280 L 800 620 L 0 620 Z", "#0a0818", op=.7)
    for i in range(9):
        x = 40 + i * 90
        g += R(x, 470 - (i % 3) * 30, 50, 150, "#05030a") + P(f"M {x} {470 - (i % 3) * 30} l 25 -30 l 25 30 Z", "#05030a")
    g += mist(-100, 420, W + 200, 220, n=7, color="#1a1030", op=.7, seed=3) + R(0, 560, W, 60, "#02010a", op=.8)
    g += G(human_silhouette(140, "#0a0818"), 90, 560, 1)
    g += mural_frame(W, h, "#2a2236") + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P40
def p40():
    h = 1150
    g = vgrad(W, h, [(0, "#3a1a3a"), (.5, "#5a3a5a"), (1, "#1a1020")])
    g += mist(-100, 0, W + 200, 400, n=8, color="#8a4a8a", op=.4, seed=4)
    for i in range(10):
        g += P(f"M {i * 90} 0 q 30 {120 + i * 20} {-10 + i * 8} {260}", stroke="#2a1030", sw=18, op=.35)
    g += hd("miriam", 400, 400, 2.2, dict(eyes="closed", mouth="sob", tears=True, brow="worried"), dict(rim="#ffd0a0", shade="#2a1a3a", amb="#8a5a7a", amb_t=.2), rot=-24)
    g += P("M 250 160 L 610 20", stroke="#e8d8b0", sw=8) + C(250, 160, 9, "#ffd56b")
    g += lantern_at(650, 700, 1.4, rot=18, lit=True)
    for i in range(6):
        g += P(f"M {330 + i * 10} {560 + i * 40} l 0 60", stroke="#bfe6ff", sw=3, op=.6)
    sp = P("M 330 1150 L 360 760 L 380 700 L 400 640 L 420 700 L 440 760 L 470 1150 Z", "#f4f0ff", stroke="#8a7a98", sw=3) + rglow(400, 760, 200, "#ffffff", .4)
    g += sp
    for k in range(14):
        g += P(f"M {k * 60 + 10} 0 l {(k % 3 - 1) * 18} 1150", stroke="#14081a", sw=1.2, op=.25)
    g += mural_frame(W, h, "#2a1830") + vignette(W, h, .5)
    return panel(h, g, zone="split")


def veins(x, y, n=7, length=70, seed=3):
    return cracks(x, y, n=n, length=length, color="#9a6aff", seed=seed, sw=2, spread=math.pi * .8, base=math.pi * .1)


# ---------------------------------------------------------------- P41
def p41():
    h = 520
    g = mood_bg("dusk", h, seed=41) + ribs(h * .5, 3, 0, 800, base=h * .45, col="#4e4e60", thick=26) * 0
    g += P(f"M -20 {h * .35} Q 400 -80 820 {h * .35}", stroke="#4e4e60", sw=40, op=.7)
    s, z = shot_close("wren_tunic", h, J(eyes="normal", look=(1, -5), brow="soft"), V, side=0)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(4, 3, 40), (62, 72)])


# ---------------------------------------------------------------- P42
def p42():
    h = 640
    g = mood_bg("dusk", h, seed=42) + R(120, 40, 560, 460, "#1a1020", op=.9, stroke="#2a2236", sw=10)
    g += P("M 320 440 L 400 90 L 480 440", "#f4f0ff", op=.12) + rglow(400, 240, 220, "#8a5cff", .15)
    s, _ = shot_back("wren_tunic", h, rim="#b48cff", x=520, s=1.7)
    g += s
    return panel(h, g + vignette(W, h, .7), zone="top", at=[(4, 4, 38), (4, 18, 30)])


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = mood_bg("violet", h, seed=43) + loc_spill(W, h, seed=55, horizon=.5)
    gy = h * .9
    g += G(wail(.8), 280, gy, 1, op=.45, rot=10) + particles(100, gy - 400, 420, 400, n=50, color="#d8c0ff", rmax=3.2, seed=4)
    g += fig(*JF, 570, gy, .55, J(brow="flat", eyes="half"), rim="#b48cff", lit=V) + E(570, gy, 80, 10, "#000", op=.5, flt="blur6")
    g += mist(-100, gy - 50, W + 200, 100, n=6, color="#6a4aa0", op=.3, seed=3)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 3, 34), (4, 14, 50), (4, 28, 44)])


# ---------------------------------------------------------------- P44
def p44():
    h = 700
    g = mood_bg("dusk", h, seed=44) + rglow(640, h * .5, 280, "#f4f0ff", .35)
    g += R(0, h * .55, W, h * .5, "#0a0710") + P(f"M 520 {h * .55} A 150 80 0 0 1 800 {h * .55} Z", "#f4f0ff", op=.5, flt="glow2")
    g += ribs(h * .9, 4, -60, 860, base=h * .95, col="#4e4e60", thick=36)
    s, _ = shot_bust("wren_tunic", h, J(eyes="half", brow="soft", look=(3, 2), mouth="flat"), dict(V, rim="#f4f0ff"), side=-1, s=1.25)
    g += s + E(560, h * .86, 50, 8, "#000", op=.5) + G(crumb(2.6, False, "curious"), 570, h * .88, 1)
    return panel(h, g + vignette(W, h, .55), zone="right", at=[(4, 3, 34), (50, 8, 30), (50, 20, 30), (50, 32, 40)])


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = mood_bg("dusk", h, seed=45)
    s, _ = shot_close("wren_tunic", h, J(eyes="dead", mouth="flat", brow="flat", hl=False), V, side=-1)
    g += s + vignette(W, h, .75)
    return panel(h, g, zone="right", at=[(52, 10, 36), (52, 30, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 520
    g = vgrad(W, h, [(0, "#1a1030"), (.5, "#4a3a70"), (1, "#a07a90")])
    g += rglow(560, h * .6, 300, "#ffd0b0", .45) + R(0, h * .66, W, h, "#07050b")
    g += mist(-100, h * .5, W + 200, 160, n=7, color="#b890c0", op=.35, seed=3)
    for i in range(10):
        x = 20 + i * 85
        g += P(f"M {x} {h * .68} L {x + 12} {h * .52 - (i % 4) * 28} L {x + 30} {h * .55} L {x + 44} {h * .68} Z", "#1a1228")
    g += P(f"M 520 {h * .66} A 150 90 0 0 1 800 {h * .66} Z", "#fff4e8", op=.7, flt="glow2")
    g += E(400, h * .8, 300, 20, "#2a1d40", op=.5) + R(0, h * .66, W, 2, "#d8b0c0", op=.4)
    return panel(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 1300
    g = mood_bg("violet", h, seed=47) + R(0, h * .72, W, h, "#05030a")
    g += speed_lines(400, h * .5, W, h, n=70, r0=380, color="#c9a5ff", op=.3, seed=3) + rglow(400, h * .45, 420, "#8a5cff", .35)
    g += mud_splash(400, h * .86, 380, seed=7, col="#07040c", hl="#b48cff")
    g += G(back_head("wren_tunic", rim="#b48cff"), 400, h * .96 - 250 * 2.5, 2.5)
    # obsidian shoulder plates over the cloth
    for sx in (-1, 1):
        x0 = 400 + sx * 210
        g += P(f"M {x0} {h * .78} L {x0 + sx * 120} {h * .74} L {x0 + sx * 150} {h * .84} L {x0 + sx * 40} {h * .9} Z", "#0a0710", stroke="#8a5cff", sw=3)
        g += P(f"M {x0 + sx * 10} {h * .8} L {x0 + sx * 110} {h * .77}", stroke="#c9a5ff", sw=2, op=.7)
    g += tendrils(400, h * .78, 400, h * .4, 14, 520, "#0a0710", seed=3, w=(14, 30), sway=140, op=.95)
    g += tendrils(400, h * .8, 400, h * .35, 8, 420, "#8a5cff", seed=9, w=(2, 5), sway=120, op=.6)
    g += particles(0, 0, W, h, n=60, color="#e0ccff", rmax=3, seed=6) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P48
def p48():
    h = 640
    g = loc_black_water(W, h, seed=48, horizon=.12)
    g += R(0, 0, W, h, "#05060c", op=.35)
    g += tendrils(400, 520, 400, 260, 10, 280, "#0a0710", seed=4, w=(8, 18), sway=90, op=.9)
    g += hush_mask(400, 290, 3.2, glow=True)
    g += R(0, 0, W, h, "#0a0d1c", op=.28)
    for i in range(5):
        g += E(400, 300, 120 + i * 60, 22 + i * 10, "none", stroke="#8a9aff", sw=2, op=.35 - i * .06)
    g += P("M 220 440 l 360 0", stroke="#8a9aff", sw=1.2, op=.3)
    return panel(h, g + vignette(W, h, .65), zone="top", at=[(4, 4, 20), (4, 14, 20)])


# ---------------------------------------------------------------- P49
def p49():
    h = 520
    g = mood_bg("dusk", h, seed=49) + rglow(400, 260, 300, "#8a5cff", .25)
    s, _ = shot_hand(h, "fist", x=400, y=20, s=2.8, ang=0, skin="#6a5a88", lit=V, side=1)
    g += s + veins(400, 200, 9, 110, 6)
    g += particles(0, 0, W, h, n=24, color="#c9a5ff", rmax=2.4, seed=8)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P50
def p50():
    h = 700
    g = mood_bg("rain", h, seed=50) + loc_black_water(W, h, seed=50, horizon=.7).replace('<rect', '<rect', 1) * 0
    g += R(0, h * .75, W, h, "#05060c")
    for i in range(14):
        x = 120 + i * 40
        g += P(f"M {x} {120 + (i % 4) * 30} Q {x + 20 * (1 if i % 2 else -1)} {h * .5} {400 + (x - 400) * .2} {h * .8}", stroke="#0a0710", sw=14 - (i % 3) * 3, op=.8) + P(f"M {x} {120 + (i % 4) * 30} Q {x + 20 * (1 if i % 2 else -1)} {h * .5} {400 + (x - 400) * .2} {h * .8}", stroke="#8a5cff", sw=1.4, op=.7)
    s, _ = shot_bust("wren_tunic", h, dict(eyes="half", mouth="flat", brow="soft", look=(0, 4), wet=True), RAIN, side=0, s=1.5)
    g += s + E(400, h * .78, 200, 20, "#0a0710", op=.8)
    g += veins(320, h * .9, 6, 40, 3)
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P51
def p51():
    h = 560
    g = mood_bg("dusk", h, seed=51) + rglow(400, 260, 320, "#8a5cff", .14)
    s, _ = shot_hand(h, "open", x=330, y=20, s=3.0, ang=0, skin="#e9e3ec", lit=V, side=1)
    g += s + veins(330, 300, 8, 90, 4)
    g += lantern_at(620, h * .86, 1.2) + rglow(620, h * .72, 100, "#8a5cff", .4)
    g += G(crumb(1.1, False, "curious"), 628, h * .84, 1)
    return panel(h, g + vignette(W, h, .65), zone="top", at=[(4, 4, 36), (4, 18, 44)])


# ---------------------------------------------------------------- P52
def p52():
    h = 700
    g = mood_bg("lake", h, seed=52) + drowned_ruins(W, h, horizon=.65, seed=9, detail=.4)
    g += P(f"M 480 {h * .66} L 500 120 L 560 100 L 580 {h * .66} Z", "#0a0818", stroke="#3a2c52", sw=3)
    g += P(f"M 120 {h * .58} Q 300 120 520 150", stroke="#0a0710", sw=14) + P(f"M 120 {h * .58} Q 300 120 520 150", stroke="#8a5cff", sw=2, op=.7)
    sm = fig(*JF, 330, 300, .12, J(), rim="#b48cff", lit=V)
    g += sm
    for i, (x, y) in enumerate(((120, 480), (200, 410), (260, 350))):
        g += G(fig(*JF, x, y, .1, J(), rim="#b48cff", lit=V), 0, 0, 1, op=.35)
    g += R(0, h * .72, W, h, "#05060c", op=.7) + speed_lines(330, 260, W, h, n=40, r0=240, color="#c9a5ff", op=.22, seed=2)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(60, 4, 30)])


# ---------------------------------------------------------------- P53
def p53():
    h = 1200
    g = loc_pale(W, h, seed=53, horizon=.5)
    g += P(f"M 0 {h * .5} Q 400 {h * .46} 800 {h * .5} L 800 {h * .5} Z", "#120a1e")
    crowd = human_silhouette(300, "#07040c")
    rnd = random.Random(5)
    for row, (y, sc, n) in enumerate(((h * .52, .22, 22), (h * .58, .3, 16), (h * .66, .42, 11), (h * .76, .6, 7))):
        pl = [(rnd.uniform(0, W), y + rnd.uniform(-8, 8), sc * rnd.uniform(.9, 1.1), rnd.random() < .5) for _ in range(n)]
        g += repeat(crowd, pl)
    g += repeat(wail(1.0), [(120, h * .62, .22), (640, h * .6, .2, True), (400, h * .56, .18)])
    g += R(0, h * .84, W, h, "#05030a") + mist(-100, h * .8, W + 200, 140, n=6, color="#6a4aa0", op=.3, seed=2)
    g += G(back_head("wren_tunic", rim="#e8e0ff"), 400, h * .98 - 250 * 1.3, 1.3)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 28), (4, 12, 40)])


# ---------------------------------------------------------------- P54
def p54():
    h = 620
    g = vgrad(W, h, [(0, "#d8ccff"), (.4, "#6a4a9a"), (1, "#0a0618")]) + rglow(400, 0, 500, "#ffffff", .55)
    rnd = random.Random(9)
    pl = []
    for r, (y, sc, n) in enumerate(((300, 1.4, 6), (450, 2.0, 4), (600, 2.8, 3))):
        for i in range(n):
            pl.append((60 + i * (W - 120) / (n - 1) + rnd.uniform(-30, 30), y + rnd.uniform(-20, 20), sc * rnd.uniform(.9, 1.1), rnd.random() < .5))
    g += repeat(hush_mask(0, 0, 1.0, glow=True), pl) 
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 14, 40)])


# ---------------------------------------------------------------- P55
def p55():
    h = 640
    g = mood_bg("violet", h, seed=55) + R(0, 0, W, h * .5, "#f4f0ff", op=.12)
    crowd = human_silhouette(380, "#09050f")
    g += repeat(crowd, [(60, h * .95, 1), (210, h * .96, 1.05, True), (600, h * .95, 1.0), (740, h * .96, 1.05, True), (130, h * .8, .6), (680, h * .8, .6)])
    g += repeat(wail(1.0), [(120, h * .98, .55), (700, h * .98, .5, True)])
    g += G(fig(*JF, 400, h * .96, .66, J(eyes="half", brow="flat"), rim="#b48cff", lit=V), 0, 0, 1, op=.4)
    g += mist(0, h * .3, W, h * .7, n=10, color="#8a6ad0", op=.5, seed=6) + rglow(400, h * .6, 180, "#8a5cff", .3)
    g += lantern_at(410, h * .68, .3) + rglow(410, h * .62, 40, "#8a5cff", .6)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(52, 3, 44), (4, 3, 42)])


# ---------------------------------------------------------------- P56
def p56():
    h = 620
    g = mood_bg("violet", h, seed=56) + R(0, 0, W, h, "#f4f0ff", op=.1)
    g += wail_at(330, 270, 1.8) + rglow(330, 270, 220, "#b48cff", .3)
    g += G(fig(*JF, 640, h * .98, .55, J(eyes="half", brow="flat"), rim="#b48cff", lit=V), 0, 0, 1, op=.4)
    g += mist(0, h * .5, W, h * .5, n=8, color="#8a6ad0", op=.4, seed=5)
    return panel(h, g + vignette(W, h, .65), zone="top", at=[(60, 4, 28)])


# ---------------------------------------------------------------- P57
def p57():
    h = 640
    g = vgrad(W, h, [(0, "#f4f0ff"), (.5, "#a89ad8"), (1, "#1a1030")])
    for i in range(4):
        g += E(400, 220 + i * 40, 420 - i * 60, 40 + i * 10, "none", stroke="#ffffff", sw=5 - i, op=.35 - i * .06)
    g += P("M 0 120 L 800 120", stroke="#ffffff", sw=0)
    g += rglow(400, 200, 400, "#ffffff", .5) + R(0, h * .86, W, h, "#07050b")
    s, _ = shot_back("wren_tunic", h, rim="#f4f0ff", x=400, s=1.7)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P58
def p58():
    h = 480
    g = vgrad(W, h, [(0, "#e8e0ff"), (1, "#2a1a4a")]) + R(0, 0, W, h, "#000", op=.45)
    s, _ = shot_eyes("wren_tunic", h, J(eyes="normal", look=(5, -3), brow="flat"), dict(COLD, rim="#ffffff"))
    g += s + E(640, 90, 300, 40, "none", stroke="#ffffff", sw=6, op=.4, flt="blur6")
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P59
def p59():
    h = 440
    g = R(0, 0, W, h, "#e8e4f4")
    s, _ = shot_close("wren_tunic", h, J(eyes="half", brow="sharp", mouth="flat", look=(0, 0), hl=True), dict(COLD, rim="#ffffff"), side=-1)
    g += s + R(0, 0, W, h, "#d8d8f0", op=.12) + vignette(W, h, .5)
    return panel(h, g, zone="right")
