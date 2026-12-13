"""Chapter 9: The Ninth Bell. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck

JH = dict(hl=False, mouth="flat")
DU, VI, RA, FI, NI, MO = None, light_for("violet"), light_for("rain"), light_for("fire"), light_for("night"), light_for("screen")
DA = light_for("dawn")
UN = dict(rim="#ffcf6a", shade="#2a1450", amb="#8a5cff", amb_t=.28, key="#f4e4ff", rim_side=-1)


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    """full figure, each distinct look stored once per page"""
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .14, "#000", op=op, flt="blur6")


def HU(x, gy, s):
    """the Hush placed with its feet on gy (hush frame: feet at y 965)"""
    return G(hush(), x, gy - 965 * s, s)


def LA(x, gy, s):
    return G(lament(1.0), x, gy, s)


def waves(x, y, w, n=3, col="#c9b5ff", op=.5, amp=14):
    """wavering song lines"""
    g = ""
    for i in range(n):
        yy = y + i * 26
        g += P(f"M {x} {yy} q {w * .17:.0f} {-amp} {w * .25:.0f} 0 t {w * .25:.0f} 0 t {w * .25:.0f} 0 t {w * .25:.0f} 0", stroke=col, sw=3, op=op - i * .1, flt="glow")
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 560
    fy = h * .72
    g = loc_dorm(W, h, seed=1, night=True)
    g += R(300, h * .58, 200, 12, "#3a2c40", stroke="#0a0710", sw=2)
    g += rglow(400, h * .52, 150, "#ffd56b", .22)
    g += bottle_lantern(400, h * .58, .62, 0, True) + G(crumb(.9, False, "sleepy"), 400, h * .58 - 6, 1)
    g += hd("wren", 92, fy - 78, .62, dict(hl=False, mouth="flat", look=(0, -5)), NI, rot=-90, body=False)
    g += R(140, fy - 98, 112, 74, "#4a3a5a", rx=10, stroke="#0a0710", sw=3, op=.95)
    g += hd("otto", 708, fy - 78, .62, dict(eyes="closed", mouth="flat"), NI, rot=90, body=False)
    g += R(548, fy - 98, 112, 74, "#3a4a5a", rx=10, stroke="#0a0710", sw=3, op=.95)
    g += dim(h, .25, "#050610") + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 34), (4, 14, 46)])


# ---------------------------------------------------------------- P2
def p2():
    h = 440
    g = mood_bg("dusk", h, seed=2) + rglow(400, h * .4, 380, "#ffcf8a", .12)
    s, z = shot_eyes("wren", h, dict(hl=True, eyes="wide", mouth="flat"), NI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(52, 62, 40)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = loc_rooftops(W, h, seed=3, towers=4, rings=True) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 18, 44), (4, 33, 46), (60, 56, 36)])


# ---------------------------------------------------------------- P4
def p4():
    h = 580
    g = loc_dorm(W, h, seed=4, night=True) + dim(h, .3, "#050610")
    s, z = shot_bust("otto", h, dict(eyes="wide", mouth="open", brow="worried"), NI, side=-1, s=1.65)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(54, 8, 40), (54, 40, 30)])


# ---------------------------------------------------------------- P5
def p5():
    h = 440
    g = loc_dorm(W, h, seed=5, night=True) + dim(h, .5, "#050610")
    s, z = shot_hand(h, "open", x=400, y=h * .46, s=3.2, ang=-6, lit=NI)
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = loc_corridor(W, h, seed=6, hy=.55) + dim(h, .28, "#0a0618") + rglow(400, h * .45, 360, "#ff9a60", .12)
    sil = human_silhouette(420, "#06050c")
    g += repeat(sil, [(250, h * .66, .3), (330, h * .64, .27, True), (470, h * .65, .3), (540, h * .66, .28, True), (400, h * .62, .22)])
    g += repeat(sil, [(120, h * .92, .78, True), (260, h * .96, .86), (560, h * .94, .8, True), (700, h * .97, .9)])
    g += F("x_instructor", "x_instructor", 405, h * .9, .5, DU, dict(mouth="open", brow="angry"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P7
def p7():
    h = 760
    g = loc_atrium(W, h, seed=7) + dim(h, .3, "#0a0618")
    s, z = shot_hero("x_vigil", "x_vigil", h, dict(mouth="open", eyes="wide", sweat=True), None, x=250)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 6, 48)])


# ---------------------------------------------------------------- P8
def p8():
    h = 600
    g = mood_bg("dusk", h, seed=8) + rglow(250, h * .5, 340, "#8a5cff", .22) + loc_corridor(W, h, seed=8) * 0
    s, z = shot_close("wren", h, dict(hl=False, mouth="flat", brow="worried", eyes="wide"), NI, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=z, at=[(4, 6, 40), (4, 26, 40), (4, 44, 20)])


# ---------------------------------------------------------------- P9
def p9():
    h = 600
    g = loc_corridor(W, h, seed=9, hy=.55) + dim(h, .22, "#0a0618")
    g += P(f"M 30 {h * .88:.0f} L 30 {h * .3:.0f} Q 150 {h * .16:.0f} 270 {h * .3:.0f} L 270 {h * .88:.0f} Z", "#030208", stroke="#3a3248", sw=6)
    g += E(150, h * .55, 90, 140, "#8a5cff", op=.1, flt="blur30")
    g += repeat(human_silhouette(420, "#06050c"), [(380, h * .78, .46), (440, h * .8, .4, True), (500, h * .78, .44)])
    g += F("otto", "otto", 600, h * .98, .5, DU, dict(eyes="normal", mouth="o", brow="worried"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 4, 26)])


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = loc_corridor(W, h, seed=10, hy=.55) + dim(h, .35, "#0a0618")
    steps = "".join(P(f"M {40 + i * 46} {h * .62 - i * 34:.0f} L {40 + i * 46} {h * .62 - i * 34 - 34:.0f} L {W} {h * .62 - i * 34 - 34:.0f} L {W} {h * .62 - i * 34:.0f} Z", "#1a1624", stroke="#3a3248", sw=2) for i in range(9))
    g += P(f"M 0 {h * .66:.0f} L 40 {h * .62:.0f} L 400 {h * .62 - 306:.0f} L 400 {h * .62 - 330:.0f} L 0 {h * .45:.0f} Z", "#0c0a14", op=.0)
    g += rglow(120, h * .14, 200, "#ffcf8a", .35)
    s, z = shot_bust("otto", h, dict(eyes="normal", look=(-4, -4), mouth="flat", brow="worried"), NI, side=1, s=1.5)
    g += s
    g += R(60, h * .9, 210, 14, "#b08a48", rx=6, stroke="#2a1a08", sw=3)
    g += vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 4, 44)])


# ---------------------------------------------------------------- P11
def p11():
    h = 1240
    g = loc_outer_ward(W, h, seed=11, horizon=.62)
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, VI), [(160, h * .78, .13), (260, h * .8, .12, True), (590, h * .79, .13), (680, h * .77, .11, True)])
    g += shadow(400, h * .88, 300, .6) + LA(400, h * .9, 1.42)
    g += P(f"M 0 {h} L 0 {h * .86:.0f} Q 200 {h * .83:.0f} 400 {h * .88:.0f} T 800 {h * .85:.0f} L 800 {h} Z", "#04030a", op=.92)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 560
    g = loc_outer_ward(W, h, seed=12, horizon=.7, fire=True) + dim(h, .35, "#05030f")
    g += G(lament(1.0), 340, 2130, 2.4)
    g += waves(520, h * .3, 240, 3, "#c9b5ff", .55) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(60, 56, 32)])


def cracks(x, y, n=6, L=120, seed=1, col="#05030a"):
    """cracked cobbles radiating from a point"""
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        a = rnd.uniform(0, 6.28)
        d = f"M {x} {y}"
        px, py = x, y
        for k in range(3):
            a += rnd.uniform(-.5, .5)
            px += math.cos(a) * L / 3
            py += math.sin(a) * L / 3 * .45
            d += f" L {px:.0f} {py:.0f}"
        g += P(d, stroke=col, sw=3, op=.85)
    return g


# ---------------------------------------------------------------- P13
def p13():
    h = 620
    g = loc_outer_ward(W, h, seed=13, horizon=.55) + dim(h, .3, "#05030f")
    s, z = shot_two("x_vigil", "x_vigil", h, dict(eyes="half", mouth="sob", tears=True, brow="worried"), dict(eyes="closed", mouth="sob", tears=True, brow="worried"), VI, swap=True)
    g += s + cracks(200, h * .96, 7, 220, 13) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 3, 40)])


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = loc_outer_ward(W, h, seed=14, horizon=.6) + dim(h, .4, "#05030f")
    s, z = shot_close("iona", h, dict(eyes="normal", mouth="grit", brow="angry", tears=True, sweat=True), VI, side=-1)
    g += s + cracks(560, h * .94, 8, 260, 14) + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(52, 8, 44)])


# ---------------------------------------------------------------- P15
def p15():
    h = 560
    g = loc_rooftops(W, h, seed=15, towers=2, glow="#7a6aff") + R(0, 0, W, h, "#3a2a8a", op=.15)
    g += LA(560, h * .98, .78) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 8, 28)])


# ---------------------------------------------------------------- P16
def p16():
    h = 700
    g = loc_cinder_lane(W, h, seed=16)
    sil = human_silhouette(420, "#06050c")
    g += repeat(sil, [(100, h * .82, .42), (180, h * .86, .46, True), (680, h * .84, .44), (330, h * .66, .3), (760, h * .9, .5, True)])
    jx, gy, s = 520, h * .98, .66
    g += hd("x_child", jx + 28, gy - 965 * s * .92, .5, dict(eyes="closed", mouth="sob", tears=True), VI)
    g += shadow(jx, gy, 120) + F("june", "june", jx, gy, s, VI, dict(eyes="normal", mouth="open", brow="angry"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 42)])


# ---------------------------------------------------------------- P17
def p17():
    h = 600
    g = loc_cinder_lane(W, h, seed=17, flood=.9)
    g += P(f"M 0 0 L {W} 0 L {W} {h * .35:.0f} Q {W * .6:.0f} {h * .55:.0f} {W * .3:.0f} {h * .45:.0f} Q {W * .1:.0f} {h * .4:.0f} 0 {h * .5:.0f} Z", "#020106", op=.7, flt="blur14")
    g += repeat(human_silhouette(420, "#06050c"), [(120, h * .7, .3), (200, h * .74, .34, True), (330, h * .66, .24)])
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 70, 40)])


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = loc_tinder_alley(W, h, seed=18) + R(0, 0, W, h, "#5a4aff", op=.08)
    g += shadow(280, h * .96, 90) + F("wren", "wren", 280, h * .96, .58, NI, dict(hl=False, mouth="open", brow="worried", sweat=True))
    g += vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 5, 44), (52, 38, 44)])


# ---------------------------------------------------------------- P19
def p19():
    h = 520
    g = mood_bg("violet", h, seed=19) + loc_tinder_alley(W, h, seed=19) * 0
    s, z = shot_hand(h, "open", x=400, y=h * .3, s=3.0, ang=-4, lit=VI)
    g += s
    for i in range(6):
        g += P(f"M {250 + i * 50} {h * .8:.0f} Q {280 + i * 50} {h * .5:.0f} {330 + i * 40} {h * .2:.0f}", stroke="#b48cff", sw=3, op=.7, flt="glow2")
    g += rglow(400, h * .5, 300, "#8a5cff", .3) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 18, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 1150
    g = mood_bg("violet", h, seed=20) + loc_tinder_alley(W, h, seed=20) + R(0, 0, W, h, "#12041e", op=.55)
    g += tendrils(400, h * .9, 400, h * .45, 14, 520, "#0a0614", seed=20, w=(14, 34), sway=160, op=.95)
    g += shadow(400, h * .93, 320, .8) + HU(400, h * .93, .98)
    g += shot_impact(h, 400, h * .55, "#b48cff")[0] + vignette(W, h, .6)
    return panel(h, g, zone="split", at=[(10, 3, 80), (10, 90, 80)])


# ---------------------------------------------------------------- P21
def p21():
    h = 760
    g = loc_tinder_alley(W, h, seed=21) + dim(h, .25, "#0a0420")
    g += mist(0, h * .5, W, h * .5, n=6, color="#8a7aa8", op=.18, seed=21)
    g += shadow(400, h * .95, 260, .7) + HU(400, h * .95, .74) + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(52, 4, 44), (4, 4, 36)])


# ---------------------------------------------------------------- P22
def p22():
    h = 600
    g = loc_outer_ward(W, h, seed=22, horizon=.5)
    g += LA(500, h * .62, .75)
    g += cracks(330, h * .9, 7, 200, 22)
    g += shadow(340, h * .94, 110) + HU(340, h * .94, .5) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 4, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 600
    g = loc_outer_ward(W, h, seed=23, horizon=.55) + dim(h, .35, "#05030f")
    g += HU(580, h * .7, .22)
    s, z = shot_bust("iona", h, dict(eyes="wide", mouth="o", brow="worried", tears=True), VI, side=-1, s=1.55)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(54, 8, 38)])


# ---------------------------------------------------------------- P24
def p24():
    h = 700
    g = loc_outer_ward(W, h, seed=24, horizon=.5) + dim(h, .2, "#05030f")
    g += LA(580, h * .98, 1.15)
    g += shadow(190, h * .96, 90) + HU(190, h * .96, .34) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 24)])


def window_card(x, y, w, lines, col="#9a7bff", size=26):
    """a small status window drawn in the art"""
    hh = 24 + (size + 6) * len(lines)
    g = R(x, y, w, hh, "#0a0818", rx=8, op=.92, stroke=col, sw=3)
    g += "".join(T(x + 16, y + 14 + size + i * (size + 6), ln, size, "#e8e0ff", font="VT323") for i, ln in enumerate(lines))
    return g + rglow(x + w / 2, y + hh / 2, w * .7, col, .15)


def cell(x, w, h, content, gap=6):
    """one clipped cell of a multi-cell panel"""
    cid = uid("cl")
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="0" width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{content}</g>')


def knot(x, y, s=1.0):
    """the glowing violet Knot: a tangle of luminous loops"""
    g = rglow(x, y, 260 * s, "#8a5cff", .6)
    for i in range(7):
        a = i * 26
        g += E(x, y, 90 * s, 48 * s, "none", stroke="#d8c4ff" if i % 2 else "#a673ff", sw=9 * s, op=.9, rot=a, flt="glow2")
    g += C(x, y, 34 * s, "#f4eaff", op=.9, flt="glow2")
    return g


def MU(x, y, s, flip=False):
    return G(murmur(1.0, -1 if not flip else 1), x, y, s)


# ---------------------------------------------------------------- P25
def p25():
    h = 480
    g = mood_bg("violet", h, seed=25) + LA(640, h * 1.3, .9) * 0
    g += HU(180, h * .98, .42)
    g += window_card(300, 80, 440, ["LAMENT", "ARM SLAM  startup 40f", "tell: song stops"], "#9a7bff", 30)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(4, 66, 54)])


# ---------------------------------------------------------------- P26
def p26():
    h = 700
    g = loc_outer_ward(W, h, seed=26, horizon=.55) + dim(h, .25, "#05030f")
    g += G(lament(1.0), 540, h * 2.15, 2.4)
    g += shadow(220, h * .96, 100) + HU(220, h * .96, .4) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 440
    bg = lambda n: mood_bg("violet", h, seed=n)
    a = bg(271) + LA(130, h * .98, .5)
    b = bg(272) + shadow(130, h * .96, 90) + HU(130, h * .96, .45)
    c = bg(273) + HU(133, h * 1.12, .62) + R(0, 0, 270, h, "#8a5cff", op=.05)
    g = R(0, 0, W, h, "#050309")
    for i, (cx, c_) in enumerate(((0, a), (267, b), (534, c))):
        g += cell(cx + 3, 261, h, G(c_, cx - 0 + (0 if i else 140), 0, 1) if False else G(c_, cx + 3 - 0, 0, 1) if False else f'<g transform="translate({cx - 0},0)">{c_}</g>')
    g += vignette(W, h, .4)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 640
    g = loc_outer_ward(W, h, seed=28, horizon=.5) + dim(h, .2, "#05030f")
    g += G(lament(1.0), 560, h * 1.75, 1.9)
    g += shadow(300, h * .96, 100) + HU(300, h * .96, .56)
    g += shot_impact(h, 470, h * .45, "#e8d8ff")[0] + particles(300, 100, 400, 340, n=40, color="#8aa0d8", rmax=4, seed=28)
    g += T(500, h * .62, "x27", 64, "#ffe08a", font="VT323") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P29
def p29():
    h = 620
    g = loc_outer_ward(W, h, seed=29, horizon=.5)
    g += G(lament(1.0), 520, h * 1.3, 1.5)
    for i in range(5):
        g += P(f"M {330 + i * 40} {h * .2 + i * 30:.0f} q 30 40 10 100", stroke="#8aa0d8", sw=3, op=.45, flt="glow")
    g += shadow(190, h * .95, 90) + HU(190, h * .95, .45) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 28), (4, 22, 32), (4, 40, 32)])


# ---------------------------------------------------------------- P30
def p30():
    h = 1000
    g = mood_bg("lake", h, seed=30)
    for i in range(9):
        y = i * 120
        g += P(f"M -20 {y} Q 200 {y - 60} 400 {y + 20} T 820 {y - 20} L 820 {y + 80} Q 600 {y + 40} 400 {y + 100} T -20 {y + 70} Z", "#06081a", op=.5, stroke="#5a6aaa", sw=2)
    g += knot(400, h * .42, 1.5) + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = loc_outer_ward(W, h, seed=31, horizon=.5) + dim(h, .2, "#05030f")
    g += G(lament(1.0), 540, h * 1.3, 1.5)
    for x, y in ((380, .5), (430, .62), (350, .7)):
        g += P(f"M {x} {h * y:.0f} q -8 24 0 34 q 8 -10 0 -34", "#0a0614", stroke="#8aa0d8", sw=2)
    g += repeat(murmur(1.0, -1), [(130, h * .95, .55), (240, h * .88, .42, True), (330, h * .96, .5), (70, h * .8, .35)]) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 26)])


# ---------------------------------------------------------------- P32
def p32():
    h = 620
    g = loc_outer_ward(W, h, seed=32, horizon=.5) + dim(h, .25, "#05030f")
    ms = [(90, .8, .42), (210, .74, .34), (130, .96, .6), (700, .82, .42, True), (590, .76, .34, True), (670, .97, .6, True), (240, .98, .55), (560, .98, .52, True)]
    g += repeat(murmur(1.0, -1), [(x, h * y, s) + ((True,) if len(r) > 3 else ()) for r in ms for x, y, s in [r[:3]]])
    g += shadow(400, h * .94, 110) + HU(400, h * .94, .5) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = mood_bg("dusk", h, seed=33) + rglow(600, h * .5, 300, "#8a5cff", .25)
    g += HU(610, h * 1.12, .62) * 1
    g += window_card(60, 250, 440, ["BLINK STEP  recovery 12f", "CANCEL: input BLINK", "during recovery -> 0f"], "#9a7bff", 28)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 44), (4, 20, 44)])


# ---------------------------------------------------------------- P34
def p34():
    h = 1240
    g = loc_outer_ward(W, h, seed=34, horizon=.4) + dim(h, .2, "#05030f")
    pts = [(560, .2), (240, .36), (580, .52), (220, .68), (560, .84)]
    bolt = "M " + " L ".join(f"{x} {h * y:.0f}" for x, y in pts)
    g += P(bolt, stroke="#b48cff", sw=14, op=.35, flt="glow3") + P(bolt, stroke="#f0e4ff", sw=4, op=.9)
    mus = [(x + (-90 if x < 400 else 90), y + .02, .34 + y * .3, x > 400) for x, y in pts]
    g += repeat(murmur(1.0, -1), [(x, h * y, s, f) for x, y, s, f in mus])
    ghosts = "".join(f'<g opacity="{.35 + .12 * i:.2f}">{HU(x, h * (y + .02), .22 + y * .3)}</g>' for i, (x, y) in enumerate(pts[:-1]))
    g += ghosts + HU(pts[-1][0], h * (pts[-1][1] + .02), .22 + pts[-1][1] * .3) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 24)])


# ---------------------------------------------------------------- P35
def p35():
    h = 600
    g = loc_outer_ward(W, h, seed=35, horizon=.5) + dim(h, .25, "#05030f")
    g += particles(100, 200, 600, 300, n=50, color="#b48cff", rmax=3.4, seed=35)
    g += mist(100, h * .7, 600, 180, n=5, color="#6a5aa8", op=.3, seed=35)
    g += shadow(400, h * .95, 130) + HU(400, h * .95, .56) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(10, 4, 60)])


# ---------------------------------------------------------------- P36
def p36():
    h = 680
    g = loc_rooftops(W, h, seed=36, towers=1) + dim(h, .3, "#05030f")
    cid = uid("lens")
    lens = loc_outer_ward(W, 520, seed=36, horizon=.55) + shadow(260, 440, 80) + HU(260, 460, .3)
    g += f'<defs><clipPath id="{cid}"><circle cx="500" cy="300" r="230"/></clipPath></defs><g clip-path="url(#{cid})"><g transform="translate(240,40)">{lens}</g></g>'
    g += C(500, 300, 230, "none", stroke="#c8963c", sw=16) + C(500, 300, 244, "none", stroke="#2a1a08", sw=5)
    g += R(40, 520, 470, 26, "#b08a48", rx=8, stroke="#2a1a08", sw=3)
    g += hd("otto", 150, 520, .9, dict(eyes="normal", mouth="o", brow="worried", look=(4, -2)), NI, body=False)
    g += R(0, 560, W, 130, "#161320", stroke="#3a3248", sw=3) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 17, 40)])


# ---------------------------------------------------------------- P37
def p37():
    h = 600
    g = loc_rooftops(W, h, seed=37, towers=2) + dim(h, .3, "#05030f")
    s, z = shot_close("otto", h, dict(eyes="normal", welling=True, mouth="smile", brow="soft", blush=True), NI, side=-1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(52, 10, 42)])


# ---------------------------------------------------------------- P38
def p38():
    h = 640
    g = loc_cinder_lane(W, h, seed=38, flood=.5) + dim(h, .15, "#05030f")
    g += G(lament(1.0), 360, h * 1.25, 1.6)
    g += shot_impact(h, 360, h * .3, "#8aa0ff")[0]
    return panel(h, dutch(g, h, -6), zone="right", at=[(52, 6, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 1100
    g = loc_cinder_lane(W, h, seed=39, flood=.8)
    g += G(lament(1.0), 640, h * 1.85, 2.2) + R(0, 0, W, h * .3, "#02010a", op=.5, flt="blur30")
    jx, gy, s = 300, h * .93, .85
    g += hd("x_child", jx + 34, gy - 965 * s * .9, .75, dict(eyes="closed", mouth="sob", tears=True), VI)
    g += shadow(jx, gy, 180) + F("june", "june", jx, gy, s, VI, dict(eyes="wide", mouth="o", brow="worried"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 40, 30)])


# ---------------------------------------------------------------- P40
def p40():
    h = 480
    g = loc_outer_ward(W, h, seed=40, horizon=.7) + dim(h, .55, "#030208")
    g += G(lament(1.0), 340, 1840, 2.1) + vignette(W, h, .7)
    return panel(h, g, zone="right", at=[(54, 40, 36)])


def brass_bell(x, y, s=1.0):
    """a big brass bell hanging from a beam, origin at the top"""
    g = R(-120, -20, 240, 26, "#3a2410", stroke="#120a06", sw=3)
    g += P("M -16,6 L -16,40 L 16,40 L 16,6 Z", "#6a4a20", stroke="#120a06", sw=3)
    g += P("M -70,230 C -70,120 -50,50 0,44 C 50,50 70,120 70,230 C 92,240 100,256 100,262 L -100,262 C -100,256 -92,240 -70,230 Z", "#c8963c", stroke="#2a1a08", sw=4)
    g += P("M -44,210 C -46,130 -32,76 -10,60", stroke="#ffe8a8", sw=8, op=.55)
    g += R(-100, 252, 200, 14, "#8a6428", stroke="#2a1a08", sw=3) + E(0, 278, 18, 18, "#6a4a20", stroke="#2a1a08", sw=3)
    return G(g, x, y, s)


# ---------------------------------------------------------------- P41
def p41():
    h = 640
    g = loc_outer_ward(W, h, seed=41, horizon=.5) + dim(h, .15, "#05030f")
    g += G(lament(1.0), 600, h * 1.35, 1.55)
    g += shadow(170, h * .96, 100) + HU(170, h * .96, .5)
    g += P(f"M 230 {h * .6:.0f} L 560 {h * .42:.0f}", stroke="#b48cff", sw=26, op=.4, flt="glow3") + P(f"M 230 {h * .6:.0f} L 560 {h * .42:.0f}", stroke="#f0e4ff", sw=7)
    g += shot_impact(h, 560, h * .42, "#d8c4ff")[0] + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P42
def p42():
    h = 600
    g = mood_bg("lake", h, seed=42)
    for i in range(6):
        y = i * 110
        g += P(f"M -20 {y} Q 200 {y - 50} 400 {y + 20} T 820 {y - 10} L 820 {y + 70} Q 600 {y + 30} 400 {y + 90} T -20 {y + 60} Z", "#06081a", op=.55, stroke="#5a6aaa", sw=2)
    g += knot(400, h * .5, 1.0) + f'<g opacity=".92">{HU(400, h * .98, .5)}</g>' + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 24)])


# ---------------------------------------------------------------- P43
def p43():
    h = 1150
    g = loc_outer_ward(W, h, seed=43, horizon=.55) + dim(h, .3, "#05030f")
    g += rain(W, h, n=260, color="#8aa0d8", op=.5, seed=43)
    g += shot_impact(h, 400, h * .5, "#ffffff")[0]
    g += shadow(400, h * .9, 300) + HU(400, h * .9, .86)
    g += knot(560, h * .56, .45) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = loc_outer_ward(W, h, seed=44, horizon=.5, fire=False) + dim(h, .3, "#05070f")
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, RA), [(100, h * .9, .42), (230, h * .94, .5), (640, h * .92, .46, True), (720, h * .96, .52)])
    g += shadow(430, h * .97, 100) + F("iona", "iona", 430, h * .97, .56, RA, dict(eyes="half", mouth="frown", brow="worried", tears=True))
    g += rain(W, h, n=200, color="#8aa0d8", op=.4, seed=44) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 24)])


# ---------------------------------------------------------------- P45
def p45():
    h = 440
    g = loc_outer_ward(W, h, seed=45, horizon=.5, fire=False) + dim(h, .45, "#05070f")
    g += rain(W, h, n=160, color="#8aa0d8", op=.45, seed=45) + waves(260, h * .3, 280, 2, "#e8e0ff", .35, 10) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P46
def p46():
    h = 1000
    g = loc_cinder_lane(W, h, seed=46, flood=.5)
    g += P(f"M 0 0 L {W} 0 L {W} {h * .25:.0f} Q 520 {h * .34:.0f} 300 {h * .24:.0f} Q 100 {h * .3:.0f} 0 {h * .22:.0f} Z", "#030208", op=.85, flt="blur14")
    g += rain(W, h, n=260, color="#8aa0d8", op=.5, seed=46)
    jx, gy, s = 400, h * .96, .8
    g += hd("x_child", jx + 30, gy - 965 * s * .9, .75, dict(eyes="wide", mouth="o", wet=True), RA)
    g += shadow(jx, gy, 180) + F("june", "june", jx, gy, s, RA, dict(eyes="closed", mouth="grit", brow="worried", wet=True))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 40, 30)])


# ---------------------------------------------------------------- P47
def p47():
    h = 700
    g = loc_cinder_lane(W, h, seed=47, flood=.6) + dim(h, .15, "#05030f")
    g += F("june", "june", 170, h * .98, .5, RA, dict(eyes="wide", mouth="o", brow="worried", wet=True))
    g += shadow(560, h * .98, 160) + HU(560, h * .98, .78) + knot(640, h * .58, .35)
    g += rain(W, h, n=240, color="#8aa0d8", op=.5, seed=47) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P48
def p48():
    h = 460
    g = mood_bg("violet", h, seed=48)
    s, z = shot_eyes("june", h, dict(eyes="wide", mouth="tiny", brow="worried", wet=True), VI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(52, 66, 36)])


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = loc_tinder_alley(W, h, seed=49) + dim(h, .15, "#05030f")
    g += mist(0, h * .5, W, h * .45, n=6, color="#8a7aa8", op=.2, seed=49)
    g += f'<g opacity=".8">{HU(400, h * .74, .26)}</g>' + rain(W, h, n=120, color="#8aa0d8", op=.3, seed=49) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 4, 40)])


# ---------------------------------------------------------------- P50
def p50():
    h = 620
    g = loc_cinder_lane(W, h, seed=50, flood=.3) + dim(h, .3, "#05030f")
    s, z = shot_bust("june", h, dict(eyes="normal", look=(4, 0), mouth="flat", brow="soft", wet=True), RA, side=-1, s=1.55)
    g += s + rain(W, h, n=150, color="#8aa0d8", op=.4, seed=50) + vignette(W, h, .5)
    return panel(h, g, zone=z, at=[(52, 10, 42)])


# ---------------------------------------------------------------- P51
def p51():
    h = 700
    g = loc_rooftops(W, h, seed=51, towers=0, glow="#6a5aff") + dim(h, .15, "#05030f")
    g += f'<g opacity=".8">{HU(640, h * .56, .12)}</g>'
    g += R(0, h * .7, W, h * .3, "#14101c", stroke="#3a3248", sw=3) + R(60, 0, 24, h * .7, "#0e0a14") + R(W - 84, 0, 24, h * .7, "#0e0a14")
    g += brass_bell(330, 20, .6) + P(f"M 330 {20 + 260 * .6:.0f} L 330 {h * .55:.0f}", stroke="#8a6a38", sw=5)
    g += shadow(330, h * .97, 120) + F("x_elder", "x_elder", 330, h * .97, .56, NI, dict(eyes="wide", mouth="open", brow="worried"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 36)])


# ---------------------------------------------------------------- P52
def p52():
    h = 760
    g = loc_rooftops(W, h, seed=52, towers=0) + dim(h, .35, "#05030f")
    g += R(0, h * .66, W, h * .34, "#14101c", stroke="#3a3248", sw=3)
    g += "".join(E(400, 280, r, r * .8, "none", stroke="#ffe0a0", sw=3, op=.5 - k * .15) for k, r in enumerate((190, 260, 330)))
    g += brass_bell(400, 40, 1.0)
    g += F("x_elder", "x_elder", 200, h * .97, .46, NI, dict(eyes="wide", mouth="open", brow="angry"))
    g += F("x_citizen_m", "x_citizen_m", 620, h * .97, .46, NI, dict(eyes="wide", mouth="open", brow="worried"), flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 28), (4, 34, 34), (62, 20, 34)])


# ---------------------------------------------------------------- P53
def p53():
    h = 500
    g = loc_rooftops(W, h, seed=53, towers=3, rings=True)
    g += repeat(hd("x_citizen_f", 0, 0, .6, dict(eyes="wide", mouth="o"), NI), [(170, h * .88, 1), (640, h * .84, 1, True)])
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(50, 6, 30)])


# ---------------------------------------------------------------- P54
def p54():
    h = 700
    g = loc_tinder_alley(W, h, seed=54) + dim(h, .2, "#0a0420")
    g += mist(0, h * .6, W, h * .4, n=6, color="#aaa0c8", op=.3, seed=54)
    s, z = shot_close("wren", h, dict(hl=False, eyes="wide", mouth="cough", brow="worried", cracks=True, sweat=True, glow="#b48cff"), VI, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z, at=[(4, 6, 50)])


# ---------------------------------------------------------------- P55
def p55():
    h = 560
    g = loc_tinder_alley(W, h, seed=55) + dim(h, .5, "#05030f")
    s, z = shot_hand(h, "open", x=400, y=h * .42, s=2.8, ang=-4, lit=VI)
    g += s + knot(400, h * .66, .5) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = mood_bg("dawn", h, seed=56) + R(0, h * .72, W, h * .28, "#2a1c1c")
    pg = R(130, 40, 540, 560, "#d8ccb0", stroke="#5a4a38", sw=4)
    pg += T(400, 110, "THE LANTERN HERALD", 40, "#1a1410", font="Georgia", anchor="middle", weight="bold")
    pg += R(150, 126, 500, 4, "#1a1410")
    pg += T(400, 190, "THE NIGHT OF THE NINTH BELL", 26, "#1a1410", font="Georgia", anchor="middle", weight="bold")
    pg += T(400, 250, "A WRACK THAT KILLS WRACKS", 30, "#1a1410", font="Georgia", anchor="middle", weight="bold")
    pg += T(400, 300, "'IT NEVER MADE A SOUND'", 28, "#3a2a20", font="Georgia", anchor="middle", italic=True)
    pg += T(400, 350, "Witnesses call it: THE HUSH.", 28, "#1a1410", font="Georgia", anchor="middle")
    pg += R(170, 380, 460, 190, "#9a8a70", op=.6) + HU(400, 560, .16) * 0
    for i in range(7):
        pg += R(180, 390 + i * 25, 440, 6, "#4a3a2a", op=.55)
    g += G(pg, 0, 0, 1, rot=-2)
    return panel(h, g, zone="top", at=[(4, 3, 24)])


# ---------------------------------------------------------------- P57
def p57():
    h = 560
    g = R(0, 0, W, h, "#050309")
    heads = [("x_citizen_m", dict(eyes="wide", mouth="open", brow="worried")), ("x_citizen_f", dict(eyes="normal", mouth="o", brow="soft")), ("x_elder", dict(eyes="half", mouth="smirk", brow="sharp"))]
    for i, (k, ex) in enumerate(heads):
        x0 = i * 267
        bg = loc_lanthorn_street(267, h, seed=57 + i) + R(0, 0, 267, h, "#4a2a30", op=.25)
        bg += hd(k, 133, h - 255 * 1.0 + 20, 1.0, ex, DA)
        g += cell(x0 + 3, 261, h, f'<g transform="translate({x0},0)">{bg}</g>')
    return panel(h, g, zone="top", at=[(1, 3, 30), (34, 3, 30), (67, 3, 30)])


# ---------------------------------------------------------------- P58
def p58():
    h = 720
    g = loc_dorm(W, h, seed=58, night=False) + R(0, 0, W, h, "#4a5a7a", op=.18)
    s, z = shot_two("otto", "wren", h, dict(eyes="wide", mouth="open", brow="soft", wet=True, blush=True), dict(hl=False, mouth="flat", glow="#b48cff"), DA, swap=False)
    g += s + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 2, 46), (52, 2, 38), (52, 22, 40)])
