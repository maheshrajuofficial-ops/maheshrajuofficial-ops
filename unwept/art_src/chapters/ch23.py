"""Chapter 23: Digestion. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
import random

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
CALM = dict(JH, eyes="half", brow="soft")
BLANK = dict(JH, eyes="normal", brow="flat")
GL = "#c8b0ff"
JK, JF = "wren_tunic", "wren_exile"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def clipg(x, y, w, h, content):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def vflip(svg, y):
    return f'<g transform="translate(0,{2 * y:.0f}) scale(1,-1)">{svg}</g>'


def lake(h, seed, time="dusk", hz=.52):
    return loc_stillwater(W, h, seed=seed, horizon=hz, time=time)


def jar(x, y, s=1, glow="#b78cff", seed=3):
    g = R(-34, -90, 68, 90, "#cfe0f0", rx=14, op=.18, stroke="#e8f0ff", sw=3) + R(-28, -108, 56, 20, "#6a4a30", rx=4)
    g += knot(0, -44, 20, glow, seed=seed) + P("M -26,-80 L -26,-20", stroke="#fff", sw=3, op=.4)
    return G(g, x, y, s)


def sparkle(h, n=20, seed=1, col="#c9a5ff"):
    return particles(0, 0, W, h, n=n, color=col, rmax=2, seed=seed)


def bakery_frame(h, bg, border=True):
    g = bg
    if border:
        g += R(14, 14, W - 28, h - 28, "none", stroke="#d8c8a0", sw=3, op=.55) + R(0, 0, W, h, "#6a4a20", op=.12)
        g += "".join(R(0, y, W, 1.5, "#000", op=.14) for y in range(0, int(h), 8))
    return g


def smoke(x, y, n=5, h=70, seed=1):
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        yy = y - i * h / n
        g += E(x + math.sin(i * 1.3) * 26 + rnd.uniform(-6, 6), yy, 18 + i * 8, 9 + i * 3, "#d8d0e0", op=.28 - i * .04, flt="blur6")
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 620
    g = lake(h, 1, "dawn")
    s, z = shot_back(JK, h, rim=_rim(DA), x=240, s=1.35, cloth="#4a4048")
    g += s + jar(450, h * .9, 1.0) + G(crumb(1), 560, h * .945, .75) + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(56, 5, 38)])


# ---------------------------------------------------------------- P2
def p2():
    h = 640
    g = lake(h, 2, "dusk")
    g += F("vesk", "vesk", 590, h * .93, .5, DU, dict(mouth="flat"))
    s, z = shot_back(JK, h, rim=_rim(DU), x=180, s=1.45, cloth="#4a4048")
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(5, 4, 40), (50, 25, 44), (5, 42, 36)])


# ---------------------------------------------------------------- P3
def p3():
    h = 600
    g = lake(h, 3, "dusk", hz=.45)
    s, z = shot_two("vesk", JK, h, dict(mouth="grit"), CALM, DU, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 22, 40)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = lake(h, 4, "dusk", hz=.4)
    s, z = shot_close(JK, h, dict(CALM, eyes="normal", look=(-3, 0)), DU, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 8, 36)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = lake(h, 5, "dusk", hz=.5) + dim(h, .15, "#3a1408") + rglow(100, h * .8, 300, "#ff7a1a", .25)
    s, z = shot_bust("vesk", h, dict(mouth="flat", eyes="half"), FI, side=-1, s=1.55)
    g += s + smoke(300, h * .5, 7, 170, 5) + P(f"M 300,{h * .5:.0f} Q 440,{h * .38:.0f} 560,{h * .44:.0f} T 780,{h * .38:.0f}", stroke="#d8d0e0", sw=8, op=.2, flt="blur6")
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 5, 46), (48, 33, 46)])


# ---------------------------------------------------------------- P6
def p6():
    h = 560
    g = mood_bg("sepia", h, seed=6)
    g += P(f"M 0,{h * .6:.0f} Q 200,{h * .5:.0f} 380,{h * .62:.0f} T 800,{h * .56:.0f} L 800,{h} L 0,{h} Z", "#6a5a48", op=.85)
    g += P(f"M 0,{h * .78:.0f} Q 260,{h * .66:.0f} 520,{h * .8:.0f} T 800,{h * .74:.0f} L 800,{h} L 0,{h} Z", "#4a3c30")
    g += E(300, h * .72, 150, 60, "#2a2018") + E(300, h * .66, 90, 38, "#3a2c20")
    hs, _ = shot_hand(h, "fist", x=300, y=h * .5, s=1.6, ang=12, skin="#c8b090", lit=GO)
    g += hs + particles(0, 0, W, h, n=70, color="#d8c8a8", rmax=2.4, seed=6, op=.6, flt=None)
    g += R(14, 14, W - 28, h - 28, "none", stroke="#d8c8a0", sw=3, op=.55) + vignette(W, h, .7)
    return panel(h, g, zone="right", at=[])


# ---------------------------------------------------------------- P7
def p7():
    h = 480
    g = lake(h, 7, "dusk", hz=.3) + dim(h, .3)
    s, z = shot_eyes("vesk", h, dict(eyes="half", mouth="flat"), DU)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P8
def p8():
    h = 480
    g = lake(h, 8, "dusk", hz=.5)
    g += F(JK, JF, 260, h * .92, .36, DU, CALM) + F("vesk", "vesk", 340, h * .93, .38, DU) + G(crumb(1), 440, h * .93, .5)
    g += smoke(370, h * .55, 4, 60, 8) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P9
def p9():
    h = 700
    g = lake(h, 9, "dusk", hz=.45) + dim(h, .35)
    s, z = shot_bust(JK, h, dict(CALM, look=(2, 5)), DU, side=1, s=1.5)
    g += s + rglow(230, h * .8, 120, "#8a5cff", .35)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 22, 40), (4, 40, 44)])


# ---------------------------------------------------------------- P10
def p10():
    h = 560
    g = lake(h, 10, "dusk", hz=.35) + dim(h, .35)
    hs, z = shot_hand(h, "open", x=400, y=h * .22, s=3.0, ang=0, skin="#d8d0e0", lit=VI)
    g += rglow(400, h * .62, 180, "#8a5cff", .45) + hs
    for a in (-30, 0, 35):
        g += P(f"M {400 + a * 3},{h * .66:.0f} q {a},-60 {a * .4:.0f},-120", stroke=GL, sw=3, op=.5)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P11
def p11():
    h = 560
    g = lake(h, 11, "dusk", hz=.3) + dim(h, .5)
    g += P(f"M 0,{h * .45:.0f} Q 400,{h * .38:.0f} 800,{h * .45:.0f} L 800,{h} L 0,{h} Z", "#4a4048") + R(0, h * .45, W, 3, "#9a7bff", op=.35)
    g += rglow(400, h * .7, 170, "#ff3a4a", .35)
    g += P(f"M 300,{h * .6:.0f} q 40,-30 80,0 q 40,30 80,-6 q 30,-10 50,20 q -40,20 -90,10 q -60,-10 -120,-10", "#d83a4a", op=.55, flt="glow")
    hs, _ = shot_hand(h, "open", x=470, y=h * .38, s=2.6, ang=-10, skin="#d8d0e0", lit=VI)
    g += hs + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P12
def p12():
    h = 680
    g = lake(h, 12, "night", hz=.4)
    s, z = shot_bust(JK, h, dict(JH, eyes="closed", brow="soft"), VI, side=0, s=1.6)
    g += s + rglow(400, h * .93, 150, "#9a6aff", .5) + sparkle(h, 30, 12) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = loc_bakery(W, h, seed=13)
    g += hd("maren", 250, h * .62, 1.0, dict(mouth="smile", eyes="normal"), GO)
    g = bakery_frame(h, g) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P14
def p14():
    h = 1100
    g = loc_tinder_market(W, h, seed=14, wet=True) + dim(h, .35, "#201008")
    g += mud_splash(400, h * .78, 230, seed=14)
    s, z = shot_close("maren", h * .75, dict(eyes="pin", mouth="open", brow="worried", tears=True), GO, side=0)
    g += s
    cx, cy = 400, h * .35
    cr = "".join(P(f"M {cx},{cy} l {math.cos(a) * L:.0f},{math.sin(a) * L:.0f} l {math.cos(a + .3) * L * .3:.0f},{math.sin(a + .3) * L * .3:.0f}", stroke="#fff", sw=2.5, op=.85)
                 for a, L in ((.2, 520), (1.1, 480), (1.9, 560), (2.6, 500), (3.4, 540), (4.2, 470), (5.0, 520), (5.7, 500)))
    g += cr + R(0, 0, W, h, "#fff", op=.04) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 520
    g = lake(h, 15, "night", hz=.4) + dim(h, .3)
    s, z = shot_close(JK, h, dict(BLANK, eyes="wide"), VI, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(48, 20, 48)])


# ---------------------------------------------------------------- P16
def p16():
    h = 680
    g = lake(h, 16, "night", hz=.45) + dim(h, .25)
    s, z = shot_bust("vesk", h, dict(eyes="half", mouth="flat", brow="flat"), NI, side=1, s=1.5)
    g += s + shot_back(JK, h, rim=_rim(NI), x=130, s=.9, cloth="#4a4048")[0] + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 4, 40), (3, 30, 30), (3, 52, 44)])


# ---------------------------------------------------------------- P17
def p17():
    h = 440
    g = lake(h, 17, "night", hz=.4) + dim(h, .25)
    s, z = shot_two("vesk", JK, h, dict(eyes="half", brow="sharp", mouth="grit"), BLANK, NI, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 46)])


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = mood_bg("rain", h, seed=18) + lake(h, 18, "night", hz=.5).replace("<rect", "<rect opacity=\".8\"", 1) * 0
    g = lake(h, 18, "night", hz=.55) + rain(W, h, n=120, color="#b8c8e6", op=.3, seed=18)
    s, z = shot_back(JK, h, rim=_rim(RA), x=300, s=1.5, cloth="#4a4048")
    g += s + rglow(300, h * .75, 220, "#7a5aff", .18) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(50, 4, 46), (50, 28, 46)])


# ---------------------------------------------------------------- P19
def p19():
    h = 560
    g = lake(h, 19, "night", hz=.3) + dim(h, .45)
    g += P(f"M 0,{h * .55:.0f} Q 300,{h * .45:.0f} 800,{h * .6:.0f} L 800,{h} L 0,{h} Z", "#4a4048") + R(0, h * .56, W, 3, "#9a7bff", op=.3)
    hs, _ = shot_hand(h, "fist", x=500, y=h * .3, s=2.8, ang=55, skin="#d8d0e0", lit=VI)
    g += hs + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(3, 5, 40), (3, 28, 30), (3, 46, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 560
    g = lake(h, 20, "night", hz=.4) + dim(h, .2)
    s, z = shot_close("vesk", h, dict(eyes="half", mouth="flat", brow="soft"), NI, side=-1, tilt=-3)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(50, 8, 46)])


# ---------------------------------------------------------------- P21
def p21():
    h = 720
    g = lake(h, 21, "night", hz=.4) + rglow(640, h * .5, 300, "#ff7a1a", .35)
    g += repeat(F("kit", "kit", 0, 0, 1, FI), [(520, h * .6, .3)]) + F("brannoch", "brannoch", 620, h * .6, .3, FI) + F("moth", "moth", 700, h * .6, .27, FI)
    g += P(f"M 560,{h * .62:.0f} l 10,-24 l 10,24 Z", "#ffb35a", op=.9, flt="glow") + rglow(600, h * .62, 50, "#ffb35a", .6)
    s, z = shot_two("vesk", JK, h, dict(eyes="half", mouth="flat"), CALM, FI, swap=True)
    g += dim(h, .15) + s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 14, 46)])


# ---------------------------------------------------------------- P22
def p22():
    h = 520
    g = lake(h, 22, "night", hz=.3) + dim(h, .4)
    s, z = shot_bust(JK, h, dict(JH, eyes="closed"), VI, side=0, s=2.7)
    g += s + rglow(400, h * .75, 170, "#9a6aff", .4) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(55, 6, 30)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = loc_bakery(W, h, seed=23)
    g += R(0, h * .8, W, h * .2, "#e8d8b8", op=.5)
    ha, _ = shot_hand(h, "relaxed", x=220, y=h * .55, s=2.6, ang=-8, skin="#f0dccd", lit=GO, side=1)
    hb, _ = shot_hand(h, "relaxed", x=430, y=h * .55, s=2.6, ang=8, skin="#f0dccd", lit=GO, side=-1)
    g += E(330, h * .86, 220, 40, "#e8d8b0", op=.9) + ha + hb
    g += hd("x_child", 640, h * .58, .95, dict(mouth="tiny", eyes="normal"), GO) + vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 4, 38), (4, 20, 46)])


# ---------------------------------------------------------------- P24
def p24():
    h = 540
    g = loc_bakery(W, h, seed=24) + dim(h, .45, "#1a1008")
    s, z = shot_close(JK, h, dict(JH, eyes="closed", brow="soft"), GO, side=1)
    g += s + rglow(220, h * .5, 200, "#ffb86a", .25) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 8, 36), (3, 28, 36)])


# ---------------------------------------------------------------- P25
def p25():
    h = 640
    g = loc_tinder_market(W, h, seed=25, wet=True) + rain(W, h, n=100, color="#b8c8e6", op=.25, seed=25) + dim(h, .15, "#101830")
    g += F("x_child", "x_child", 230, h * .86, .55, RA, dict(mouth="smile", eyes="normal"))
    g += hd("maren", 600, h * .72, 1.0, dict(mouth="smile", eyes="normal"), RA) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P26
def p26():
    h = 1000
    g = vgrad(W, h, [(0, "#0a0e18"), (1, "#1a2030")]) + R(0, 0, W, h, "#3a3a44", op=.5)
    g += "".join(R(0, y, W, 3, "#14141c", op=.7) for y in range(0, h, 70))
    gx0, gy0, gw, gh = 140, 360, 520, 380
    g += R(gx0 - 14, gy0 - 14, gw + 28, gh + 28, "#22242c", rx=6, stroke="#0a0a10", sw=4) + R(gx0, gy0, gw, gh, "#020308")
    g += rglow(400, 560, 220, "#4a5a8a", .25)
    g += "".join(R(gx0 + i * 40, gy0, 14, gh, "#3a3e4a", stroke="#0a0a10", sw=2) for i in range(1, 13))
    for i in range(1, 13):
        g += R(gx0 + i * 40 + 2, gy0, 3, gh, "#8a90a0", op=.35)
    g += E(400, 880, 150, 30, "#8aa0d0", op=.15, stroke="#b8c8e6", sw=2) + E(400, 880, 90, 18, "none", stroke="#b8c8e6", sw=2, op=.5)
    g += rain(W, h, n=200, color="#b8c8e6", op=.3, seed=26) + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(55, 78, 30)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = loc_tinder_market(W, h, seed=27, wet=True) + dim(h, .3)
    s, z = shot_eyes("maren", h, dict(eyes="pin", mouth="o", brow="worried"), RA)
    g += dutch(s + speed_lines(400, 200, W, h, n=60, r0=140, color="#fff", op=.2, seed=27), h, -14)
    g = f'<g transform="skewX(-6) translate(40,0)">{g}</g>' + R(0, 0, W, h, "#000", op=0) + vignette(W, h, .7)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = loc_tinder_market(W, h, seed=28, wet=True) + dim(h, .45, "#200808")
    g += speed_lines(400, 280, W, h, n=90, r0=200, color="#ff8a8a", op=.3, seed=28)
    s, z = shot_close("maren", h, dict(eyes="pin", mouth="open", brow="worried", tears=True), RA, side=0)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(10, 72, 80)])


# ---------------------------------------------------------------- P29
def p29():
    h = 600
    g = lake(h, 29, "night", hz=.3) + dim(h, .5)
    ha, _ = shot_hand(h, "open", x=400, y=h * .05, s=3.0, ang=0, skin="#a8785a", lit=NI)
    hb, _ = shot_hand(h, "fist", x=360, y=h * .12, s=3.0, ang=8, skin="#d8d0e0", lit=VI)
    g += ha + hb
    for i in range(6):
        g += P(f"M {300 + i * 30},{h * .55:.0f} q {(-1) ** i * 12},-30 0,-60", stroke="#9a6aff", sw=2, op=.6, flt="glow")
    g += P("M 40,560 q 20,-40 0,-80 M 760,560 q -20,-40 0,-80", stroke=GL, sw=3, op=.4) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(24, 78, 52)])


# ---------------------------------------------------------------- P30
def p30():
    h = 520
    g = lake(h, 30, "night", hz=.4) + dim(h, .3)
    g += E(400, h * .72, 90, 10, "#000", op=.6, flt="blur6")
    g += P(f"M 330,{h * .7:.0f} L 400,{h * .62:.0f} L 470,{h * .7:.0f} L 440,{h * .74:.0f} L 360,{h * .74:.0f} Z", "#e8e0d0", stroke="#8a8090", sw=2)
    g += P(f"M 400,{h * .62:.0f} L 400,{h * .74:.0f}", stroke="#8a8090", sw=2)
    g += vflip(P(f"M 330,{h * .7:.0f} L 400,{h * .62:.0f} L 470,{h * .7:.0f} Z", "#e8e0d0", op=.15), h * .74)
    g += "".join(E(400, h * .75, 70 + i * 60, 8 + i * 5, "none", stroke="#b8c8e6", sw=1.5, op=.4 - i * .1) for i in range(3))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = mood_bg("rain", h, seed=31)
    g += gravestone(150, h * .8, 1.6) if False else ""
    for k, x, y, sc, op, lit in (("maren", 130, 250, 1.0, .55, RA), ("miriam", 330, 360, 1.15, .6, RA), ("lily17", 540, 300, 1.1, .7, RA), ("jonah11", 690, 440, 1.2, 1.0, RA)):
        g += hd(k, x, y, sc, dict(JH, eyes="normal"), lit)
    for x in (240, 440, 620):
        g += rglow(x, 340, 140, "#c8b0ff", .25)
    g += P(f"M 60,{h * .82:.0f} l 0,-80 q 25,-30 50,0 l 0,80 Z", "#2a3040", stroke="#0a0c14", sw=3, op=.8) + rain(W, h, n=120, color="#b8c8e6", op=.3, seed=31) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(8, 86, 60)])


# ---------------------------------------------------------------- P32
def p32():
    h = 680
    left = loc_bakery(W, h, seed=32) + hd("maren", 200, h * .55, 1.1, dict(eyes="half", mouth="frown"), GO)
    right = mood_bg("rain", h, seed=32) + "".join(R(430 + (r % 2) * 20 + c * 80 - 20, 40 + r * 60, 78, 56, "#22242e", stroke="#08090e", sw=3) for r in range(11) for c in range(5))
    right += R(400, 0, 400, h, "#000", op=.35) + hd("jonah11", 600, 380, 1.0, dict(JH, eyes="normal"), RA, body=False) * 0
    g = clipg(0, 0, 400, h, left) + clipg(400, 0, 400, h, right)
    g += P(f"M 400,0 L 392,{h * .3:.0f} L 408,{h * .55:.0f} L 396,{h}", stroke="#fff", sw=6) + P(f"M 400,0 L 392,{h * .3:.0f} L 408,{h * .55:.0f} L 396,{h}", stroke="#9a7bff", sw=14, op=.3, flt="blur6")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 42), (54, 4, 40)])


# ---------------------------------------------------------------- P33
def p33():
    h = 700
    g = loc_dorm(W, h, seed=33, night=True) + dim(h, .5, "#080410")
    g += hd("maren", 540, h * .55, 1.5, dict(eyes="closed", mouth="frown", brow="worried", tears=True), NI)
    g += rglow(150, h * .75, 160, "#ff5a6a", .12) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(3, 5, 44), (3, 26, 44)])


# ---------------------------------------------------------------- P34
def p34():
    h = 480
    g = lake(h, 34, "night", hz=.45)
    g += F("vesk", "vesk", 250, h * .93, .4, NI) + F("moth", "moth", 600, h * .93, .3, NI) + F("kit", "kit", 650, h * .93, .3, NI)
    g += G(crumb(1), 500, h * .94, .5)
    bh = G(_ck.back_head(JK, rim=_rim(VI), cloth="#4a4048"), 400, h * .62, .9, rot=22)
    g += bh + E(400, h * .93, 80, 8, "#000", op=.5, flt="blur6") + sparkle(h, 16, 34) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(5, 4, 50)])


# ---------------------------------------------------------------- P35
def p35():
    h = 520
    g = lake(h, 35, "night", hz=.4) + dim(h, .4)
    s, z = shot_close(JK, h, dict(BLANK, eyes="wide", mouth="tiny"), VI, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 70, 40)])


# ---------------------------------------------------------------- P36
def p36():
    h = 700
    g = lake(h, 36, "night", hz=.4) + dim(h, .35)
    s, z = shot_bust(JK, h, dict(JH, eyes="closed", brow="soft"), VI, side=0, s=1.55)
    g += s + rglow(400, h * .86, 200, "#ffd56b", .35) + rglow(400, h * .86, 130, "#9a6aff", .4)
    for i in range(7):
        a = i * .9
        g += P(f"M 400,{h * .86:.0f} q {math.cos(a) * 80:.0f},{-60 - i * 14} {math.cos(a) * 150:.0f},{-130 - i * 8}", stroke="#ffd56b" if i % 2 else "#b48cff", sw=3, op=.6, flt="glow")
    g += sparkle(h, 30, 36, "#ffd56b") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(55, 4, 40)])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = mood_bg("lake", h, seed=37) + rglow(400, h * .8, 260, "#9a6aff", .3)
    hs, z = shot_hand(h, "open", x=400, y=h * .62, s=2.6, ang=0, skin="#d8d0e0", lit=VI)
    g += hs + knot(400, h * .72, 26, "#b78cff", seed=37) + sparkle(h, 30, 37) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P38
def p38():
    h = 520
    g = mood_bg("gold", h, seed=38) + rglow(400, h * .5, 300, "#ffd56b", .3)
    g += "".join(E(400, h * .75, 60 + i * 90, 10 + i * 12, "none", stroke="#ffd56b", sw=2, op=.5 - i * .1) for i in range(4))
    g += sparkle(h, 40, 38, "#ffe8a0") + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = lake(h, 39, "night", hz=.35)
    g += "".join(E(400, h * .88, 80 + i * 70, 10 + i * 8, "none", stroke="#b8c8e6", sw=2, op=.5 - i * .1) for i in range(5))
    g += hd(JK, 400, 400, 1.7, dict(JH, eyes="half", brow="soft", look=(0, 5), mouth="frown"), VI, rot=8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 42), (55, 3, 40)])


# ---------------------------------------------------------------- P40
def p40():
    h = 620
    g = lake(h, 40, "night", hz=.5) + dim(h, .15)
    g += F(JK, JF, 400, h * .9, .5, VI, CALM) + rglow(400, h * .6, 220, "#8a5cff", .3)
    for i in range(10):
        g += P(f"M {330 + i * 15},{h * .9:.0f} q {(-1) ** i * 10},-90 0,-{180 + i * 12}", stroke="#b48cff", sw=2, op=.45, flt="glow")
    g += sparkle(h, 40, 40) + vignette(W, h, .55)
    return panel(h, g, zone="top")


def MK(s, x, feet, op=None, flip=False):
    """Maelstrom Knight with feet at (x, feet)."""
    from cast.hush_forms import maelstrom_knight
    return G(reuse("mk", (), lambda: maelstrom_knight(1)), x, feet - 965 * s, s, op=op)


def vortex(cx, y0, y1, w0, w1, n=14, col="#7a8aff", op=.5):
    g = ""
    for i in range(n):
        t = i / (n - 1)
        y = y0 + (y1 - y0) * t
        w = w0 + (w1 - w0) * t
        g += E(cx, y, w, w * .16, "none", stroke=col if i % 2 else "#b48cff", sw=3, op=op * (.5 + .5 * t))
    return g


# ---------------------------------------------------------------- P41
def p41():
    h = 620
    g = lake(h, 41, "night", hz=.4) + dim(h, .45) + rglow(400, h * .5, 300, "#9a6aff", .45)
    hs, z = shot_hand(h, "fist", x=400, y=h * .35, s=2.4, ang=0, skin="#d8d0e0", lit=VI)
    sl, _ = shot_impact(h, 400, h * .55, "#c8b0ff")
    g += sl + hs + sparkle(h, 40, 41) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P42
def p42():
    h = 760
    g = lake(h, 42, "night", hz=.5) + dim(h, .2)
    g += P(f"M 300,{h * .85:.0f} Q 330,{h * .4:.0f} 340,0 L 460,0 Q 470,{h * .4:.0f} 500,{h * .85:.0f} Z", "#05060f", op=.85)
    g += vortex(400, h * .1, h * .86, 70, 190, 16) + rglow(400, h * .85, 260, "#7a8aff", .35)
    g += E(400, h * .86, 300, 36, "none", stroke="#b8c8ff", sw=3, op=.6) + E(400, h * .86, 400, 52, "none", stroke="#b8c8ff", sw=2, op=.3)
    g += speed_lines(400, h * .5, W, h, n=60, r0=240, color="#b8c8ff", op=.25, seed=42) + sparkle(h, 60, 42, "#b8c8ff") + vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(8, 40, 60)])


# ---------------------------------------------------------------- P43
def p43():
    h = 1250
    g = lake(h, 43, "night", hz=.5) + dim(h, .35) + rglow(400, h * .55, 420, "#6a5aff", .3)
    g += vortex(400, h * .15, h * .95, 150, 360, 22, op=.5)
    g += MK(1.0, 400, 1180) + vortex(400, h * .75, h * .95, 220, 380, 6, "#b8c8ff", .6)
    g += speed_lines(400, h * .55, W, h, n=70, r0=360, color="#b8c8ff", op=.2, seed=43) + sparkle(h, 60, 43, "#b8c8ff") + vignette(W, h, .5)
    return panel(h, g, zone="split", at=[])


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = lake(h, 44, "night", hz=.45) + dim(h, .15)
    g += E(400, h * .8, 140, 14, "#000", op=.5, flt="blur6") + MK(.5, 400, h * .8)
    g += vflip(MK(.5, 400, h * .8), h * .8) .replace("<g ", '<g opacity=".18" ', 1)
    g += E(400, h * .8, 120, 10, "none", stroke="#b8c8ff", sw=2, op=.5) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 85, 40)])


# ---------------------------------------------------------------- P45
def p45():
    h = 640
    g = lake(h, 45, "night", hz=.4) + dim(h, .2) + MK(.22, 400, h * .45)
    s, z = shot_two("moth", "brannoch", h, dict(eyes="wide", mouth="open"), dict(eyes="half", mouth="smile", tears=True, welling=True), NI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 36)])


# ---------------------------------------------------------------- P46
def p46():
    h = 720
    g = lake(h, 46, "night", hz=.4) + dim(h, .3) + rglow(400, h * .4, 300, "#6a5aff", .25)
    g += clipg(0, 0, W, h, MK(1.3, 400, 1500)) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 520
    g = mood_bg("lake", h, seed=47) + rglow(400, h * .5, 300, "#6a5aff", .25)
    g += clipg(0, 0, W, h, MK(3.2, 400, 3250)) + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P48
def p48():
    h = 620
    g = lake(h, 48, "night", hz=.45) + dim(h, .15)
    g += G(vflip(MK(.45, 330, h * .8), h * .8), 0, 0, 1, op=.0) + MK(.45, 250, h * .8, op=.22)
    g += F(JK, JF, 520, h * .9, .5, VI, CALM) + E(250, h * .8, 100, 10, "none", stroke="#b8c8ff", sw=2, op=.4)
    g += sparkle(h, 30, 48) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(55, 5, 36)])


# ---------------------------------------------------------------- P49
def p49():
    h = 680
    g = lake(h, 49, "dusk", hz=.35) + dim(h, .15)
    g += hd("vesk", 650, 470, 1.15, dict(eyes="half", mouth="flat"), DU) + hd(JK, 150, 470, 1.15, dict(CALM, mouth="smile"), DU)
    g += hd("brannoch", 400, 430, 1.55, dict(eyes="closed", mouth="smile", tears=True, brow="worried"), DU, rot=6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (52, 3, 40), (52, 20, 44)])


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = lake(h, 50, "dusk", hz=.4) + dim(h, .3)
    s, z = shot_close("brannoch", h, dict(eyes="closed", mouth="sob", brow="worried", tears=True), DU, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(50, 20, 46)])


# ---------------------------------------------------------------- P51
def p51():
    h = 600
    g = mood_bg("violet", h, seed=51) + lake(h, 51, "night", hz=.4).replace("<rect", "<rect opacity=\".5\"", 1) * 0
    g = lake(h, 51, "night", hz=.45) + dim(h, .2) + rglow(400, h * .5, 300, "#8a5cff", .2)
    s, z = shot_bust("brannoch", h, dict(eyes="half", mouth="flat", brow="soft", look=(0, 4)), VI, side=-1, s=1.55)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(50, 8, 46), (50, 30, 46)])


# ---------------------------------------------------------------- P52
def p52():
    h = 900
    g = lake(h, 52, "night", hz=.4) + dim(h, .2) + rglow(400, h * .8, 220, "#8a5cff", .25)
    s, z = shot_two(JK, "kit", h, CALM, dict(eyes="half", mouth="frown", brow="worried"), VI)
    g += s + jar(400, h * .93, 1.3) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 1, 52), (47, 12, 50), (3, 24, 52)])


# ---------------------------------------------------------------- P53
def p53():
    h = 720
    g = lake(h, 53, "night", hz=.35) + dim(h, .3)
    s, z = shot_bust("kit", h, dict(eyes="closed", mouth="frown", brow="worried", tears=True), VI, side=0, s=1.6)
    g += s + knot(400, h * .93, 24, "#b78cff", seed=53) + rglow(400, h * .93, 160, "#9a6aff", .5)
    g += sparkle(h, 30, 53) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P54
def p54():
    h = 700
    g = loc_training_yard(W, h, seed=54) + dim(h, .35, "#0a0820")
    gy = h * .9
    for i, a in enumerate((.12, .22, .38)):
        g += G(F("brannoch", "brannoch", 240 - (2 - i) * 40, gy, .55, VI), 0, 0, 1, op=a)
    g += F("brannoch", "brannoch", 240, gy, .55, VI) + F("kit", "kit", 560, gy, .45, VI) + MK(.38, 420, h * .72)
    g += sil([(80 + i * 60, h * .74, .3 + (i % 2) * .03, i % 2 == 0) for i in range(11)], "#0a0610") if False else ""
    g += sparkle(h, 30, 54, "#c8b0ff") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (50, 3, 44)])


# ---------------------------------------------------------------- P55
def p55():
    h = 560
    g = lake(h, 55, "dusk", hz=.45) + dim(h, .1)
    gy = h * .92
    g += F("vesk", "vesk", 640, gy, .5, DU, dict(mouth="smile")) + R(580, gy - 280, 14, 180, "#3a2418")
    g += R(530, gy - 330, 120, 60, "#5a3a24", rx=4, stroke="#150c08", sw=3)
    g += F("kit", "kit", 140, gy, .42, DU) + F("brannoch", "brannoch", 240, gy, .45, DU, dict(mouth="open")) + F("moth", "moth", 340, gy, .4, DU)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (40, 3, 40), (30, 24, 34)])


# ---------------------------------------------------------------- P56
def p56():
    h = 700
    g = lake(h, 56, "night", hz=.4) + dim(h, .1)
    bh = _ck.back_head(JK, rim=_rim(NI), cloth="#4a4048")
    g += clipg(0, 0, W, h * .56, G(bh, 300, h * .56 - 250 * .9 + 0, .9)) + G(crumb(1), 470, h * .56, .6)
    g += clipg(0, h * .56, W, h * .44, G(vflip(G(bh, 300, h * .56 - 225, .9), h * .56), 0, 0, 1, op=.35)) if False else ""
    refl = vflip(G(bh, 300, h * .56 - 225, .9) + MK(.3, 300, h * .56 - 20, op=.5), h * .56)
    g += clipg(0, h * .56, W, h * .44, G(refl, 0, 0, 1, op=.4, flt="blur2"))
    g += R(0, h * .56, W, 2, "#b8c8ff", op=.4) + sparkle(h, 20, 56) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(56, 3, 40), (56, 16, 40), (56, 28, 40)])
