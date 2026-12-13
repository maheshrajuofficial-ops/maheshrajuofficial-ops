"""Chapter 4: Clipping Through Heaven. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *

JH = dict(hl=False, mouth="flat")
JC = dict(hl=False, mouth="flat", cracks=True)
VI = light_for("violet")
DU = light_for("dusk")
WA = light_for("warm")
JT = "wren_tunic", "wren_exile"


def lit(m):
    return light_for(m)


def crowd(h, ground, seed=1, n=14, x0=0, x1=800, col="#150e24", hmin=.5, hmax=.9):
    """a crowd of dark silhouettes standing on the ground line (one drawing, repeated)"""
    rnd = random.Random(seed)
    one = human_silhouette(300, col)
    pl = []
    for i in range(n):
        s = rnd.uniform(hmin, hmax)
        pl.append((rnd.uniform(x0, x1), ground + rnd.uniform(-10, 40), s, rnd.random() < .5))
    pl.sort(key=lambda p: p[1])
    return repeat(one, pl)


def pale_wall(h, seed=1, hy=None):
    return loc_pale(W, h, seed=seed, horizon=(hy or .7))


def frames_bar(x, y, w, on=(357, 360)):
    """a 360-frame timeline bar with the refresh gap marked"""
    g = R(x, y, w, 22, "#0d0820", stroke="#9a6bff", sw=2)
    a = x + w * (on[0] / 360)
    g += R(a, y, x + w - a, 22, "#ffd56b", op=.85)
    g += R(x + 2, y + 4, a - x - 4, 14, "#8a5cff", op=.5)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 1250
    g = vgrad(W, h, [(0, "#f4eeff"), (.35, "#c9b8ff"), (.75, "#5a3aa0"), (1, "#0c0618")])
    rnd = random.Random(4)
    for _ in range(46):
        x = rnd.uniform(120, 680)
        g += P(f"M {x:.1f} {rnd.uniform(0, 200):.1f} Q {x + rnd.uniform(-30, 30):.1f} {h * .5:.1f} {400 + (x - 400) * 1.5:.1f} {h * .86:.1f}",
               stroke="#ffffff", sw=rnd.uniform(1.5, 5), op=round(rnd.uniform(.25, .7), 2))
    g += R(0, 0, 150, h, "#08040f", op=.6, flt="blur30") + R(650, 0, 150, h, "#08040f", op=.6, flt="blur30")
    g += rglow(400, h * .25, 380, "#ffffff", .5)
    g += R(0, h * .86, W, h, "#0a0614") + R(0, h * .86 - 4, W, 8, "#8a6cff", op=.5, flt="blur6")
    g += crowd(h, h * .93, seed=7, n=22, x0=-20, x1=820, hmin=.9, hmax=1.4)
    s, _ = shot_wide(*JT, h, JH, VI, x=400, s=.16, ground=h * .96)
    g += s + mist(-100, h * .88, W + 200, 260, n=9, color="#6a4aa8", op=.5, seed=3)
    g += particles(100, h * .3, 600, h * .5, n=26, color="#ffffff", rmax=2.4, seed=4)
    return panel(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P2
def p2():
    h = 600
    g = loc_pale(W, h, seed=2, horizon=.78)
    g += crowd(h, h * .86, seed=3, n=9, x0=-20, x1=420, hmin=.9, hmax=1.3)
    g += G(murmur(1.15, 1), 560, h * .92, 1)
    g += speed_lines(640, h * .62, W, h, n=60, r0=60, color="#ffffff", op=.7, seed=5)
    g += rglow(640, h * .62, 220, "#ffffff", .8) + particles(480, h * .3, 320, h * .55, n=30, color="#ffffff", rmax=3.4, seed=2)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(8, 6)])


# ---------------------------------------------------------------- P3
def p3():
    h = 560
    g = loc_pale(W, h, seed=3, horizon=.72)
    g += crowd(h, h * .84, seed=11, n=8, x0=420, x1=820, hmin=.8, hmax=1.1)
    s, _ = shot_wide(*JT, h, JH, DU, x=210, s=.42, ground=h * .9)
    g += s + G(crumb(1.2), 300, h * .9, 1)
    g += mist(-100, h * .78, W + 200, 120, n=6, color="#5a3aa0", op=.3, seed=3)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 620
    g = loc_pale(W, h, seed=4, horizon=.74)
    # stone arcs in, passes through the wall, lands behind
    g += P("M 130 430 Q 360 150 640 300", stroke="#e0d0ff", sw=3, op=.5, extra='stroke-dasharray="10 10"')
    g += C(420, 215, 14, "#7a7080", stroke="#201830", sw=2)
    g += E(420, 215, 40, 40, "none", stroke="#ffffff", sw=3, op=.6)
    g += C(640, 300, 11, "#6a6070", stroke="#201830", sw=2, op=.8)
    g += E(640, 360, 36, 8, "#000", op=.4, flt="blur4")
    s, _ = shot_hand(h, "open", x=110, y=h * .78, s=1.9, ang=-40, skin="#cfc6d8", lit=DU, side=1)
    g += s
    g += particles(380, 160, 120, 120, n=10, color="#ffffff", rmax=2, seed=6)
    return panel(h, g + vignette(W, h, .55), zone="bottom", at=[(50, 74), (8, 88, 70)])


# ---------------------------------------------------------------- P5
def p5():
    h = 560
    g = vgrad(W, h, [(0, "#2a1c50"), (.5, "#6a5ab0"), (1, "#b8a8f0")])
    rnd = random.Random(5)
    for _ in range(40):
        x = rnd.uniform(0, W)
        g += P(f"M {x:.1f} 0 Q {x + rnd.uniform(-12, 12):.1f} {h / 2} {x + rnd.uniform(-8, 8):.1f} {h}", stroke="#ffffff", sw=rnd.uniform(1, 3), op=.3)
    for i, y in enumerate((470, 360, 250)):
        g += E(400, y, 520, 70, "none", stroke="#ffffff", sw=8 - i * 2, op=.35 + i * .15, flt="blur4")
    g += E(400, 150, 560, 80, "#ffffff", op=.5, flt="blur14") + E(400, 150, 330, 10, "#2a1c50", op=.8, flt="blur4")
    g += rglow(400, 150, 300, "#ffffff", .6)
    g += R(0, 0, W, 90, "#0a0618", op=.35)
    return panel(h, g + vignette(W, h, .45), zone="bottom")


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = loc_pale(W, h, seed=6, horizon=.8) + R(0, 0, W, h, "#06101e", op=.55)
    g += sys_window(70, 70, 660, ["PULSE: 360 FRAMES", "REFRESH: FRAMES 358-360", "DENSITY: 0%"], kind="screen", size=34, title="WALL // SCAN")[0]
    g += frames_bar(70, 330, 660)
    g += T(70, 380, "1", 22, "#d8ecff") + T(730, 380, "360", 22, "#ffd56b", anchor="end")
    g += P("M 700 330 l 0 -34", stroke="#ffd56b", sw=3) + T(700, 288, "GAP", 22, "#ffd56b", anchor="middle")
    return panel(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 600
    g = mood_bg("sepia", h, seed=7)
    ps = 8
    scr = pixel_screen("forest", 560, 340, ps=ps)
    # pixel lantern-boy slipping through a pixel barrier
    scr += R(300, 20, 24, 300, "#8a5cff", op=.85) + R(308, 20, 8, 300, "#f4f0ff", op=.9)
    for xx, op in ((230, .35), (262, .6)):
        scr += pixels([".kk.", "kyyk", ".kk.", "k..k"], xx, 210, ps, PAL)
    scr += pixels([".kk.", "kyyk", ".kk.", "k..k"], 300, 210, ps, PAL)
    g += monitor(120, 130, 560, 340, G(scr, 0, 0), glow="#ffd56b")
    g += rglow(400, 300, 380, "#ffd56b", .18)
    return panel(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = mood_bg("dusk", h, seed=8) + rglow(560, 200, 300, "#ffffff", .12)
    s, z = shot_close("wren_tunic", h, dict(eyes="dead", mouth="flat", brow="flat", hl=False), DU, side=1)
    g += s
    return panel(h, g + vignette(W, h, .7), zone=z, at=[(6, 14, 38), (6, 34, 40)])


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = mood_bg("violet", h, seed=9) + rglow(400, 320, 380, "#8a5cff", .25)
    xs = [(40, "HUMAN FOLD", "#c9a5ff"), (290, "BLINK STEP", "#6fb8ff"), (540, "GAP", "#ffd56b")]
    sub = ["minimum Wrack-matter", "8 m, 3 invuln. frames", "3 frames"]
    for (x, t, c), sb in zip(xs, sub):
        g += R(x, 80, 220, 120, "#0d0820", stroke=c, sw=3, rx=8, op=.92)
        g += T(x + 110, 134, t, 34, c, anchor="middle") + T(x + 110, 172, sb, 22, "#ddd0ff", anchor="middle", op=.85)
    g += T(262, 150, "+", 56, "#ddd0ff", anchor="middle") + T(512, 150, "+", 56, "#ddd0ff", anchor="middle")
    g += P("M 150 230 L 150 270 L 650 270 L 650 230", stroke="#ddd0ff", sw=3, op=.7)
    g += T(400, 330, "ERROR TOLERANCE: 0 FRAMES", 40, "#ff8a7a", anchor="middle")
    return panel(h, g + vignette(W, h, .55), zone="bottom")


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = mood_bg("dusk", h, seed=10) + rglow(300, 320, 260, "#8a9a60", .2)
    # cloth of the tunic opening, bottle lantern with Crumb held against it
    g += P("M 0 120 Q 200 60 420 160 L 420 600 L 0 600 Z", "#5a5654", stroke="#201c20", sw=3)
    g += P("M 40 200 Q 200 150 380 220", stroke="#3a3636", sw=3, op=.7)
    g += G(bottle_lantern(0, 0, 1, 0), 210, 330, 1.7)
    g += G(crumb(1.1, scared=True), 210, 380, 1)
    s, _ = shot_hand(h, "hold", x=150, y=500, s=2.0, ang=-20, skin="#cfc6d8", lit=DU, side=1)
    g += s
    return panel(h, g + vignette(W, h, .55), zone="right", at=[(54, 24, 38), (54, 54, 38)])


# ---------------------------------------------------------------- P11
def p11():
    h = 700
    g = loc_pale(W, h, seed=11, horizon=.6)
    g += crowd(h, h * .62, seed=5, n=10, x0=-20, x1=820, hmin=.9, hmax=1.2)
    for x in (80, 250, 560, 720):
        g += C(x, h * .43, 4, "#ffd0ff", flt="glow") + C(x + 16, h * .43, 4, "#ffd0ff", flt="glow")
    s, _ = shot_back("wren_tunic", h, rim="#b48cff", x=400, s=1.5)
    g += s + mist(-100, h * .8, W + 200, 120, n=6, color="#5a3aa0", op=.3, seed=2)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 700
    g = loc_pale(W, h, seed=12, horizon=.8)
    g += repeat(wail(1.0), [(180, h * .98, 1.3), (620, h * .98, 1.3, True), (400, h * 1.02, 1.5)])
    s, _ = shot_wide(*JT, h, JH, VI, x=400, s=.3, ground=h * .9)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(6, 4, 40), (60, 4)])


# ---------------------------------------------------------------- P13
def p13():
    h = 640
    g = loc_pale(W, h, seed=13, horizon=.8) + R(0, 0, W, h, "#10061e", op=.4)
    g += hush_mask(620, 260, 2.4, glow=True)
    s, z = shot_close("wren_tunic", h, dict(eyes="normal", mouth="tiny", brow="flat", hl=False, sweat=True), VI, side=-1)
    g += s
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 480
    rh = 156
    g = ""
    one = fig(*JT, 0, 0, 1, JH, rim="#b48cff", lit=VI)
    pos = [(220, .13), (400, .13), (590, .13)]
    labels = ["FRAME 1", "FRAME 2", "FRAME 3"]
    for i in range(3):
        y0 = i * (rh + 6)
        cid = uid("fr")
        g += f'<defs><clipPath id="{cid}"><rect x="0" y="{y0}" width="800" height="{rh}"/></clipPath></defs><g clip-path="url(#{cid})">'
        g += R(0, y0, W, rh, "#120a24") + R(340, y0, 120, rh, "#ffffff", op=.25 + .25 * (1 - abs(i - 1)) * 0 + (.7 if i == 1 else .15 if i == 0 else .15), flt="blur6")
        g += R(380, y0, 40, rh, "#ffffff", op=.9 if i != 1 else .2)
        x, s = pos[i]
        g += G(one, x, y0 + rh - 12, s)
        if i >= 1:
            g += G(one, pos[i - 1][0], y0 + rh - 12, s, op=.35)
        if i == 2:
            g += G(wail(.5), 180, y0 + rh - 10, 1) + P(f"M 220 {y0 + 40} l 30 30 l -30 30", stroke="#ffffff", sw=4, op=.7)
        g += T(14, y0 + 30, labels[i], 26, "#ffd56b") + "</g>"
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 700
    g = loc_fields(W, h, seed=15, horizon=.5)
    g += R(560, 0, 240, h * .55, "#e8e0ff", op=.75) + R(560, 0, 240, h * .55, "#ffffff", op=.5, flt="blur14")
    g += speed_lines(680, h * .3, W, h, n=50, r0=40, color="#ffffff", op=.7, seed=5)
    g += particles(560, 20, 240, h * .5, n=26, color="#ffffff", rmax=3, seed=3)
    g += G(fig(*JT, 0, 0, 1, JC, rim="#ffd8a8", lit=WA), 300, h * .86, .45, rot=78)
    g += E(300, h * .87, 150, 14, "#000", op=.4, flt="blur6")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(8, 6)])


# ---------------------------------------------------------------- P16
def p16():
    h = 560
    g = mood_bg("fire", h, seed=16) + rglow(400, 380, 300, "#ff9a3a", .35)
    g += P("M 40 600 L 70 220 Q 400 160 740 230 L 780 600 Z", "#5a5654", stroke="#201c20", sw=3)
    g += P("M 70 330 Q 400 290 750 340 L 760 400 Q 400 370 66 395 Z", "#3a3636", op=.8)
    for i in range(9):
        x = 90 + i * 76
        g += P(f"M {x} 395 q 14 -40 -6 -80 q 30 30 10 -70", stroke="#0a0710", sw=7 + i % 3, op=.7, flt="blur4")
        g += C(x, 392, 3, "#ffb35a", flt="glow")
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = vgrad(W, h, [(0, "#fff0c8"), (.5, "#e8d4a0"), (1, "#6a7a58")]) + rglow(650, 60, 420, "#ffffff", .8)
    s, _ = shot_close("wren_tunic", h, dict(eyes="closed", mouth="flat", brow="worried", hl=False), WA, side=-1, tilt=-18)
    g += s
    sh, _ = shot_hand(h, "open", x=300, y=150, s=2.3, ang=170, skin="#e8d8c8", lit=WA, side=1)
    g += sh
    for i in range(30):
        x = i * 28 + (i % 3) * 5
        g += P(f"M {x} {h} q 6 -60 -4 -{110 + (i * 37) % 70}", stroke="#5a7a50", sw=4, op=.9)
    g += rglow(650, 60, 300, "#ffffff", .5)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P18
def p18():
    h = 1250
    g = loc_lanthorn(W, h, seed=18, horizon=.55)
    hy = h * .55
    g += rglow(400, hy - 280, 420, "#fff4c0", .55)
    g += P("M -40 260 Q 400 -90 840 260", stroke="#fff", sw=6, op=.35)
    g += R(0, hy + 60, W, h - hy, "#4a6a48")
    g += vgrad(W, h - hy - 60, [(0, "#8aa078"), (1, "#2a3a2c")], y=hy + 60) if False else ""
    rnd = random.Random(18)
    for i in range(14):
        y = hy + 90 + i * (h - hy - 90) / 14
        g += R(0, y, W, 3, "#2a3a2e", op=.7)
        for _ in range(3):
            x, rx = rnd.uniform(0, W), 20 + i * 6
            g += E(x, y + 30 + i * 4, rx, rx * .5, "#8a7aa0", op=.8) + E(x - 4, y + 24 + i * 4, rx * .5, rx * .22, "#d8c8e0", op=.4)
    g += R(0, h * .93, W, h * .07, "#0a1008", op=.5)
    s, _ = shot_back("wren_tunic", h, rim="#ffd8a8", x=400, s=.55)
    g += s
    return panel(h, g + vignette(W, h, .35), zone="top")


# ---------------------------------------------------------------- P19
def p19():
    h = 480
    g = mood_bg("dusk", h, seed=19) + rglow(400, 200, 400, "#fff4c0", .2)
    s, _ = shot_eyes("wren_tunic", h, dict(eyes="wide", mouth="flat", hl=True), WA)
    g += s
    for x in (310, 490):
        g += P(f"M {x} 150 L {x + 4} 190 L {x + 8} 150 Z", "#fff8d8", op=.9, flt="glow")
    return panel(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P20
def p20():
    h = 600
    g = loc_fields(W, h, seed=20, horizon=.6) + R(0, 0, W, h, "#000", op=.35)
    s, z = shot_bust("wren_tunic", h, dict(eyes="dead", mouth="flat", look=(-5, 1), hl=False), DU, side=1, s=1.45)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="left")


def glaive(x, y, ang=0, s=1, len_=420):
    """a lantern-headed glaive laid along a line (object, no body)"""
    g = P(f"M 0 {len_} L 0 0", stroke="#3a2c20", sw=7) + P("M 0 0 l -10 -40 l 10 -26 l 10 26 Z", "#cfd6e0", stroke="#202830", sw=2)
    g += C(0, 14, 10, "#ffd98a", flt="glow")
    return G(g, x, y, s, rot=ang)


# ---------------------------------------------------------------- P21
def p21():
    h = 700
    g = loc_fields(W, h, seed=21, horizon=.5)
    g += E(300, h * .92, 330, 24, "#000", op=.3, flt="blur6")
    one = fig("x_vigil", "x_vigil", 0, 0, 1, dict(mouth="open", brow="angry"), rim="#ffd8a8", lit=DU)
    g += repeat(one, [(150, h * .76, .3), (360, h * .88, .5), (590, h * .8, .38)])
    s, _ = shot_back("wren_tunic", h, rim="#ffd8a8", x=130, s=.55)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 46)])


# ---------------------------------------------------------------- P22
def p22():
    h = 600
    g = vgrad(W, h, [(0, "#c8b8a0"), (.6, "#8a9078"), (1, "#3a4a38")])
    s, z = shot_close("wren_tunic", h, dict(eyes="half", mouth="flat", brow="flat", hl=False), WA, side=-1, tilt=-8)
    g += s
    for sd, x in ((1, 560), (-1, 700)):
        sh, _ = shot_hand(h, "open", x=x, y=h * .82, s=2.4, ang=180 + sd * 10, skin="#e0d0c0", lit=WA, side=sd)
        g += sh
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(52, 5, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 620
    g = mood_bg("rain", h, seed=23) + rain(W, h, n=90, seed=5)
    g += hd("x_vigil", 580, 190, 1.5, dict(eyes="wide", mouth="o"), lit("rain"))
    g += G(iron_tag(0, 0, 1, 0), 250, 470, 2.4, rot=-8)
    sh, _ = shot_hand(h, "hold", x=230, y=330, s=2.4, ang=165, skin="#d8c8b8", lit=lit("rain"), side=1)
    g += sh
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 44), (50, 56, 44)])


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = loc_fields(W, h, seed=24, horizon=.5) + R(0, 0, W, h, "#000", op=.25)
    s, _ = shot_two("wren_tunic", "x_vigil", h, dict(eyes="half", mouth="flat", hl=False, brow="flat"), dict(brow="angry", mouth="grit"), DU)
    g += s
    for x0 in (150, 330):
        g += P(f"M {x0 + 120} 470 L {x0 + 340} 360", stroke="#cfd6e0", sw=7, op=.9) + P(f"M {x0 + 330} 354 l 40 -20 l -16 32 Z", "#e8eef6", stroke="#202830", sw=2)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(52, 4, 42), (52, 30, 42)])


# ---------------------------------------------------------------- P25
def p25():
    h = 820
    g = loc_barracks(W, h, seed=25)
    g += repeat(human_silhouette(300, "#0a0810"), [(640, h * .72, 1.0), (700, h * .73, 1.05), (600, h * .74, .95, True)])
    g += E(250, h * .96, 200, 26, "#000", op=.45, flt="blur14")
    g += hd("wren_tunic", 250, h - 250 * 1.1 - 40, 1.1, dict(eyes="half", mouth="flat", hl=False, brow="flat"), lit("fire"))
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P26
def p26():
    h = 640
    g = loc_barracks(W, h, seed=26)
    g += R(560, h * .72 - 340, 230, 340, "#c8e0c0", op=.35, flt="blur14")
    g += repeat(human_silhouette(300, "#0a0810"), [(80, h * .85, 1.1), (180, h * .86, 1.05, True)])
    g += G(fig("iona", "iona", 0, 0, 1, dict(mouth="flat", brow="flat"), rim="#9ac8a0", lit=DU), 670, h * .74, .45)
    g += R(540, h * .72 - 360, 260, 380, "#000", op=.0)
    g += E(600, h * .62, 120, 200, "#9ac8a0", op=.18, flt="blur30")
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P27
def p27():
    h = 1000
    g = mood_bg("night", h, seed=27) + rglow(400, h * .45, 420, "#6a7cff", .25)
    s, z = shot_hero("iona", "iona", h, dict(mouth="flat", brow="flat"), lit("night"), x=400)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P28
def p28():
    h = 560
    g = mood_bg("rain", h, seed=28) + rglow(220, 260, 300, "#9fb2d6", .2)
    s, z = shot_close("iona", h, dict(eyes="wide", mouth="o", brow="worried"), lit("rain"), side=-1)
    g += s
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(54, 40, 36)])


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = mood_bg("dusk", h, seed=29) + rglow(300, 300, 300, "#ffd56b", .15)
    g += P("M 560 -20 L 480 700", stroke="#3a2c20", sw=26) + P("M 560 -20 L 480 700", stroke="#6a5030", sw=6, op=.5)
    sh, _ = shot_hand(h, "fist", x=520, y=300, s=3.2, ang=-10, skin="#c9a14a", lit=DU, side=-1)
    g += sh + particles(300, 200, 300, 200, n=8, color="#ffd56b", rmax=2, seed=4)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(3, 4), (3, 30, 52), (3, 62, 52)])


# ---------------------------------------------------------------- P30
def p30():
    h = 600
    g = loc_barracks(W, h, seed=30, door=False)
    s, z = shot_bust("wren_tunic", h, dict(eyes="dead", mouth="flat", brow="flat", hl=False), lit("fire"), side=1, s=1.5)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="left", at=[None, None, (4, 60, 36)])


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = loc_barracks(W, h, seed=31, door=False)
    s, z = shot_two("iona", "wren_tunic", h, dict(eyes="half", brow="worried", mouth="flat"), dict(eyes="normal", mouth="flat", hl=False), lit("fire"), swap=True)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 40), (52, 36, 36)])


# ---------------------------------------------------------------- P32
def p32():
    h = 620
    g = loc_barracks(W, h, seed=32, door=False) + R(0, 0, W, h, "#000", op=.2)
    s, z = shot_bust("iona", h, dict(eyes="half", mouth="flat", brow="flat"), lit("fire"), side=-1, s=1.5)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(54, 20, 40), (54, 52, 38)])


# ---------------------------------------------------------------- P33
def p33():
    h = 700
    g = loc_barracks(W, h, seed=33)
    g += repeat(human_silhouette(300, "#0a0810"), [(60, h * .8, 1.15), (160, h * .82, 1.1, True), (330, h * .8, 1.1)])
    g += E(660, h * .8, 100, 14, "#000", op=.5, flt="blur6")
    g += fig("x_auditor", "x_auditor", 660, h * .8, .5, dict(), rim="#6fb8ff", lit=lit("night"))
    g += rglow(660, h * .4, 120, "#6fb8ff", .22)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 50)])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = mood_bg("night", h, seed=34) + rglow(420, 280, 360, "#6fb8ff", .2)
    s, z = shot_close("x_auditor", h, dict(), lit("night"), side=1)
    g += s
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(4, 10), (4, 38, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 640
    g = loc_barracks(W, h, seed=35, door=False)
    s, z = shot_bust("wren_tunic", h, dict(eyes="dead", mouth="flat", brow="flat", hl=False), lit("fire"), side=1, s=1.5)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 6, 44), (4, 34, 56), (4, 62, 44)])


# ---------------------------------------------------------------- P36
def p36():
    h = 720
    g = loc_barracks(W, h, seed=36, door=False)
    g += E(590, h * .96, 170, 24, "#000", op=.4, flt="blur14")
    g += hd("x_auditor", 600, h - 255 * 1.0 - 40, 1.0, dict(), lit("night"))
    g += hd("iona", 230, h - 255 * 1.5 + 30, 1.5, dict(eyes="half", brow="angry", mouth="grit"), lit("fire"))
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(52, 4, 36), (30, 14, 30), (50, 26, 36)])


# ---------------------------------------------------------------- P37
def p37():
    h = 720
    g = mood_bg("fire", h, seed=37) + rglow(400, 500, 380, "#ff9a3a", .4)
    sh, _ = shot_hand(h, "open", x=400, y=h * .8, s=3.0, ang=180, skin="#c9a14a", lit=lit("fire"), side=1)
    g += sh
    rnd = random.Random(37)
    for i in range(26):
        x = 160 + i * 20
        g += P(f"M {x} {h * .52} q {rnd.uniform(-14, 14):.0f} -40 0 -{rnd.uniform(40, 110):.0f}", stroke="#ffb35a", sw=rnd.uniform(4, 9), op=.8, flt="glow")
    g += particles(140, 120, 520, 400, n=20, color="#ffd98a", rmax=3, seed=3)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = loc_barracks(W, h, seed=38, door=False)
    g += E(400, h * .93, 330, 18, "#000", op=.4, flt="blur6")
    g += fig("iona", "iona", 400, h * .93, .5, dict(mouth="flat", brow="angry"), rim="#ffb35a", lit=lit("fire"))
    g += fig("x_auditor", "x_auditor", 140, h * .93, .5, dict(), rim="#6fb8ff", lit=lit("night"))
    g += fig(*JT, 640, h * .93, .5, JH, rim="#ffb35a", lit=lit("fire"))
    g += rglow(400, h * .35, 260, "#ffb35a", .25)
    return panel(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 600
    g = mood_bg("dusk", h, seed=39) + R(0, 0, W, h, "#06101e", op=.4)
    s, z = shot_close("x_auditor", h, dict(), lit("night"), side=-1)
    g += s
    return panel(h, g + vignette(W, h, .6), zone=z, at=[(52, 30, 40)])


# ---------------------------------------------------------------- P40
def p40():
    h = 620
    g = loc_barracks(W, h, seed=40)
    g += speed_lines(640, h * .5, W, h, n=40, r0=240, color="#ffffff", op=.2, seed=2)
    g += G(fig("x_auditor", "x_auditor", 0, 0, 1, dict(), rim="#6fb8ff", lit=lit("night")), 640, h * .84, .5, op=.9)
    g += R(540, h * .84 - 330, 260, 340, "#000", op=.0)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 10, 44)])


# ---------------------------------------------------------------- P41
def p41():
    h = 640
    g = mood_bg("gold", h, seed=41) + rglow(600, 220, 340, "#ffd56b", .3)
    g += particles(380, 80, 420, 340, n=34, color="#ffd56b", rmax=3, seed=4)
    s, z = shot_bust("wren_tunic", h, dict(eyes="normal", mouth="flat", brow="flat", hl=True, look=(3, -2)), lit("gold"), side=-1, s=1.45)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(54, 6, 40), (54, 30, 40), (54, 54, 40)])


# ---------------------------------------------------------------- P42
def p42():
    h = 860
    g = loc_lanthorn_street(W, h, seed=42, horizon=.5)
    g += hd("x_citizen_m", 130, 440, .8, dict(mouth="open"), lit("violet"))
    g += hd("x_citizen_f", 680, 460, .8, dict(mouth="smirk"), lit("violet"))
    sheet = R(210, 470, 380, 340, "#e8dcc0", stroke="#3a2c20", sw=4) + R(222, 482, 356, 316, "none", stroke="#6a5a40", sw=2)
    sheet += T(400, 530, "THE LANTERN HERALD", 27, "#2a1c10", anchor="middle", font="serif", weight="bold")
    sheet += R(230, 546, 340, 3, "#2a1c10")
    sheet += T(400, 600, "SNUFFED BOY WALKS BACK", 26, "#2a1c10", anchor="middle", font="serif", weight="bold")
    sheet += T(400, 632, "FROM THE SPILL", 26, "#2a1c10", anchor="middle", font="serif", weight="bold")
    sheet += T(400, 690, "'THE FLUKE OF THE FRINGE.'", 22, "#4a3a28", anchor="middle", font="serif", italic=True)
    for i in range(5):
        sheet += R(236, 720 + i * 16, 328, 4, "#8a7a5a", op=.6)
    g += sheet
    for x, an in ((120, -90), (680, 90)):
        sh, _ = shot_hand(h, "hold", x=x, y=640, s=1.5, ang=an, skin="#d8c0a8", lit=lit("violet"), side=1 if x < 400 else -1, sleeve="#4a3a2c")
        g += sh
    return panel(h, g + vignette(W, h, .45), zone="split", at=[(4, 3, 50), (2, 22, 30), (70, 22, 28)])


# ---------------------------------------------------------------- P43
def p43():
    h = 780
    g = loc_lanthorn_street(W, h, seed=43, horizon=.58)
    g += crowd(h, h * .74, seed=8, n=12, x0=-20, x1=820, hmin=.9, hmax=1.3, col="#1a1220")
    g += E(400, h * .93, 200, 20, "#000", op=.4, flt="blur6")
    g += fig(*JT, 330, h * .93, .5, JH, rim="#ffd8a8", lit=DU)
    g += fig("iona", "iona", 480, h * .93, .53, dict(mouth="flat", brow="flat"), rim="#ffd8a8", lit=DU)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(2, 2, 42), (52, 2, 42), (2, 16, 42)])


# ---------------------------------------------------------------- P44
def p44():
    h = 480
    g = loc_lanthorn_street(W, h, seed=44, horizon=.6) + R(0, 0, W, h, "#000", op=.35)
    s, z = shot_eyes("wren_tunic", h, dict(eyes="wide", mouth="flat", look=(-5, 0), hl=True), DU)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P45
def p45():
    h = 760
    g = loc_lanthorn_street(W, h, seed=45, horizon=.55)
    g += speed_lines(400, h * .5, W, h, n=70, r0=300, color="#ffffff", op=.3, seed=4)
    g += crowd(h, h * .66, seed=9, n=8, x0=-20, x1=820, hmin=.7, hmax=1.0, col="#1a1220")
    s, _ = shot_hero("june", "june", h, dict(mouth="sob", tears=True, eyes="wide"), DU, x=430)
    g += s + particles(200, h * .85, 400, 80, n=14, color="#c8b090", rmax=4, seed=3, flt=None) if False else s
    g += mist(-100, h * .88, W + 200, 110, n=6, color="#c8b090", op=.35, seed=3)
    return panel(h, g + vignette(W, h, .4), zone="left", at=[(4, 6, 30)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = loc_lanthorn_street(W, h, seed=46, horizon=.5) + R(0, 0, W, h, "#000", op=.25)
    s, _ = shot_two("june", "wren_tunic", h, dict(eyes="closed", mouth="sob", tears=True), dict(eyes="wide", mouth="o", hl=False), DU)
    g += s
    i, _ = shot_impact(h, 300, h * .5)
    g += i
    return panel(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 680
    g = mood_bg("dusk", h, seed=47) + rglow(500, 300, 340, "#ffc890", .15)
    g += P("M 0 560 Q 200 500 450 540 L 450 680 L 0 680 Z", "#5a5654", stroke="#201c20", sw=3)
    s, z = shot_close("june", h, dict(eyes="closed", mouth="sob", tears=True, brow="worried"), DU, side=1)
    g += s
    for x in (90, 230):
        sh, _ = shot_hand(h, "fist", x=x, y=620, s=1.5, ang=170, skin="#e8d4c4", lit=DU, side=1)
        g += sh
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(3, 4, 42), (3, 32, 44), (3, 58, 44)][:2] if False else [(3, 4, 40), (3, 24, 40)])


# ---------------------------------------------------------------- P48
def p48():
    h = 520
    g = mood_bg("dusk", h, seed=48) + rglow(400, 240, 300, "#ffc890", .12)
    g += hd("june", 200, h + 120, 1.3, dict(eyes="closed"), DU, rot=0)
    g += hd("wren_tunic", 600, h - 255 * 1.0 - 10, 1.0, dict(eyes="wide", mouth="flat", hl=False, brow="flat"), DU)
    for x, sd in ((250, 1), (390, -1)):
        sh, _ = shot_hand(h, "open", x=x, y=200, s=1.7, ang=180, skin="#cfc6d8", lit=DU, side=sd)
        g += sh
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 46)])


# ---------------------------------------------------------------- P49
def p49():
    h = 680
    g = mood_bg("dusk", h, seed=49)
    g += R(-20, 200, 840, 500, "#5a6040", stroke="#1c2010", sw=4)
    g += P("M 0 420 L 800 440", stroke="#2a2a1c", sw=22) + R(360, 410, 40, 40, "#8a7a4a", rx=6, stroke="#2a2010", sw=3)
    g += P("M 100 200 Q 160 400 120 700 M 700 200 Q 640 400 680 700", stroke="#3a4028", sw=4, op=.7)
    sh, _ = shot_hand(h, "relaxed", x=330, y=260, s=2.8, ang=190, skin="#cfc6d8", lit=DU, side=1)
    g += sh + P("M 470 330 q 20 10 10 30 M 500 320 q 20 10 10 30", stroke="#ffffff", sw=3, op=.5)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 2, 46)])


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = loc_lanthorn_street(W, h, seed=50, horizon=.5) + R(0, 0, W, h, "#000", op=.3)
    s, z = shot_bust("june", h, dict(eyes="normal", mouth="o", tears=True, look=(2, 5), brow="soft"), DU, side=-1, s=1.5)
    g += s
    g += G(bottle_lantern(0, 0, 1, 0), 610, 470, 1.3, rot=6)
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(52, 6, 40)])


# ---------------------------------------------------------------- P51
def p51():
    h = 620
    g = mood_bg("dusk", h, seed=51) + rglow(250, 320, 300, "#8aa070", .2)
    g += P("M 250 -20 L 250 100", stroke="#2a2018", sw=6)
    g += G(bottle_lantern(0, 0, 1, 0), 250, 380, 3.4)
    g += R(228, 330, 44, 70, "#d8d0b8", rx=4, op=.0)
    return panel(h, g + vignette(W, h, .6), zone="right", at=[(54, 30, 38)])


# ---------------------------------------------------------------- P52
def p52():
    h = 620
    g = loc_lanthorn_street(W, h, seed=52, horizon=.5) + R(0, 0, W, h, "#000", op=.3)
    s, z = shot_close("june", h, dict(eyes="closed", mouth="smile", tears=True, blush=True, brow="worried"), DU, side=1)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(3, 10, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 440
    g = mood_bg("dusk", h, seed=53) + rglow(400, 260, 240, "#ffd8a8", .18)
    g += P("M 150 h-1 L 150 460 L 650 460 L 650 380 Q 520 280 400 300 Q 280 280 150 380 Z".replace("h-1", "440"), "#6c6a68", stroke="#201c20", sw=3)
    g += P("M 270 300 Q 400 360 530 300", stroke="#3a3636", sw=4)
    g += G(crumb(2.6, mood="happy") if False else crumb(2.6), 400, 330, 1)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P54
def p54():
    h = 580
    g = mood_bg("dusk", h, seed=54)
    g += P("M 150 640 L 150 400 Q 400 300 650 400 L 650 640 Z", "#6c6a68", stroke="#201c20", sw=3)
    g += G(crumb(2.4), 400, 410, 1)
    sh, _ = shot_hand(h, "relaxed", x=420, y=120, s=2.5, ang=185, skin="#cfc6d8", lit=DU, side=1)
    g += sh
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4)])


# ---------------------------------------------------------------- P55
def p55():
    h = 460
    g = loc_lanthorn_street(W, h, seed=55, horizon=.5) + R(0, 0, W, h, "#000", op=.45)
    s, z = shot_eyes("june", h, dict(eyes="half", mouth="flat", tears=True, brow="sharp"), DU)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P56
def p56():
    h = 680
    g = loc_lanthorn_street(W, h, seed=56, horizon=.5) + R(0, 0, W, h, "#000", op=.25)
    s, z = shot_bust("iona", h, dict(eyes="half", mouth="smirk", brow="soft"), DU, side=-1, s=1.55)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(54, 6, 42), (54, 34, 42)])


# ---------------------------------------------------------------- P57
def p57():
    h = 560
    g = loc_lanthorn(W, h, seed=57, horizon=.6)
    g += rglow(400, 120, 360, "#ffffff", .5)
    g += R(0, h * .72, W, h, "#2a2030", op=.8)
    g += E(400, h * .95, 150, 12, "#000", op=.4, flt="blur6")
    g += fig(*JT, 350, h * .96, .16, JH, rim="#ffd8a8", lit=WA)
    g += fig("june", "june", 440, h * .96, .15, dict(), rim="#ffd8a8", lit=WA)
    return panel(h, g + vignette(W, h, .35), zone="top")
