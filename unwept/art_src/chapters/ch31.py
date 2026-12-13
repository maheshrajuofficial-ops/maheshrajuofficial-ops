"""Chapter 31: Anger Is Also A Feeling. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, crowd, lake, tom, unwept, JH, CALM, BLANK, FLAT, SOFT,
                           WORRY, WIDE, HARD, SMIRK, GOLDC, VIO, WHITE, ribbon)
from chapters.ch30 import J, JE, knot
import random

VI = VIOL
JK, JF = "wren_tunic", "wren_exile"
GL = "#ffd56b"
CLOTH_J, CLOTH_W = "#4a4440", "#3a4a5a"


def count(x, y, size=60, op=1.0, glow=True):
    g = T(x, y, "FINAL TALLY — 8 DAYS", size, GL, font="VT323", anchor="middle", op=op, flt="glow" if glow else None)
    return rglow(x, y - size * .3, size * 5, GL, .22 * op) + g


def jag(w, h, cx, cy, n=14, col="#e8d8ff", seed=1, r0=120, op=.55):
    rnd = random.Random(seed)
    out = ""
    for i in range(n):
        a = rnd.uniform(0, 6.283)
        r1, r2 = rnd.uniform(r0, r0 * 1.8), rnd.uniform(r0 * 2, r0 * 3.5)
        pts = [(cx + math.cos(a) * r1, cy + math.sin(a) * r1)]
        for k in range(1, 4):
            rr = r1 + (r2 - r1) * k / 3
            aa = a + rnd.uniform(-.14, .14)
            pts.append((cx + math.cos(aa) * rr, cy + math.sin(aa) * rr))
        out += P("M " + " L ".join(f"{x:.0f},{y:.0f}" for x, y in pts), stroke=col, sw=rnd.uniform(1.5, 4), op=op)
    return out


def steam(h, seed=2, y0=.3, y1=.9, n=7, op=.3, col="#9aa8d8"):
    return mist(0, h * y0, W, h * (y1 - y0), n=n, color=col, op=op, seed=seed, rmin=80, rmax=220)


def bubbles(x0, y0, w, h, n=30, seed=1, col="#a9b8ff"):
    rnd = random.Random(seed)
    out = ""
    for _ in range(n):
        r = rnd.uniform(3, 12)
        x, y = rnd.uniform(x0, x0 + w), rnd.uniform(y0, y0 + h)
        out += E(x, y, r, r * .8, "none", stroke=col, sw=1.6, op=rnd.uniform(.3, .7)) + E(x - r * .3, y - r * .3, r * .25, r * .2, "#fff", op=.5)
    return out


def rock_edge(h, ly, seed=1, x0=0, x1=W, col="#0a0812", rim="#4a3a7a"):
    """Jagged rock mass whose top edge sits near ly*h, filling to the bottom."""
    rnd = random.Random(seed)
    y = h * ly
    pts, x = [], x0
    while x < x1:
        pts.append((x, y + rnd.uniform(-9, 9)))
        x += rnd.uniform(40, 90)
    pts.append((x1, y + rnd.uniform(-9, 9)))
    d = "M " + " L ".join(f"{a:.0f},{b:.0f}" for a, b in pts) + f" L {x1},{h} L {x0},{h} Z"
    g = P(d, col)
    g += P("M " + " L ".join(f"{a:.0f},{b:.0f}" for a, b in pts), stroke=rim, sw=3, op=.7)
    for _ in range(7):
        cx = rnd.uniform(x0, x1)
        g += P(f"M {cx:.0f},{y + 14:.0f} l {rnd.uniform(-20, 20):.0f},{rnd.uniform(30, 70):.0f}", stroke="#1c1630", sw=3)
    return g


def ledge_bg(h, seed=1, ly=.78, hz=.58, tally=True, steamy=True, glow=None):
    g = loc_stillwater(W, h, seed=seed, horizon=hz, time="night")
    g += R(0, h * hz + 6, W, h * (1 - hz), "#05060f", op=.55)
    if tally:
        g += count(400, h * .2, 54)
    if glow:
        g += rglow(400, h * hz, 380, glow, .22)
    if steamy:
        g += steam(h, seed, .45, .85)
    return g


def bh(key, x, y, s, rim="#9a7bff", cloth=None):
    return G(_ck.back_head(key, rim=rim, body=True, cloth=cloth or (CLOTH_J if key == JK else CLOTH_W)), x, y, s)


def seated(key, x, ly_px, s, rim="#9a7bff"):
    return bh(key, x, ly_px - 190 * s, s, rim)


def jmask(x, y, s=1.3, crack=False, op=None):
    return G(hush_mask(0, 0, 1, True, crack) + FA(-34, -48, 68, 114), x, y, s, op=op)


# ---------------------------------------------------------------- P1
def p1():
    h = 560
    g = lake(h, 31, "night", .5)
    g += rglow(400, h * .3, 300, GL, .25) + count(400, h * .3, 56)
    g += sil([(40, h * .98, .5), (110, h * .985, .5), (190, h * .98, .5), (265, h * .99, .5), (540, h * .985, .5), (620, h * .98, .5), (700, h * .985, .5), (770, h * .99, .5)], "#1c1430")
    g += steam(h, 31, .5, .8, 4, .2) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 3, 38)])


# ---------------------------------------------------------------- P2
def p2():
    h = 680
    g = lake(h, 32, "night", .5) + dim(h, .15)
    g += shadow(300, h * .91, 120, .6)
    for i, (x, y, r) in enumerate(((250, .88, 22), (330, .9, 16), (290, .93, 12))):
        g += E(x, h * y, r * 2, r * .6, "#0a070c") + P(f"M {x - r},{h * y} q {r},{-r * .7} {2 * r},0", stroke="#2a2036", sw=2)
    g += ringripple_(300, h * .64)
    s, zone = shot_back("june", h, rim="#9a7bff", x=560, s=1.35, cloth=CLOTH_W)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 6, 40)])


def ringripple_(x, y):
    return "".join(E(x, y, 90 * (1 + .4 * i), 90 * (1 + .4 * i) * .12, "none", stroke="#8a7ad8", sw=1.2, op=.35 - .1 * i) for i in range(3))


# ---------------------------------------------------------------- P3
def p3():
    h = 700
    g = lake(h, 33, "night", .46) + dim(h, .15)
    # the far crater cliff
    g += P(f"M 520,{h * .46} L 560,{h * .1} L 640,{h * .05} L 800,{h * .02} L 800,{h * .46} Z", "#0c0916") + P(f"M 560,{h * .1} L 520,{h * .46}", stroke="#4a3a7a", sw=3, op=.7)
    g += rglow(630, h * .08, 40, "#9a7bff", .5)
    s, zone = shot_two("iona", "june", h, dict(eyes="normal", mouth="flat", brow="soft"), dict(eyes="normal", mouth="frown", brow="worried"), VI, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P4
def p4():
    h = 760
    g = ledge_bg(h, 34, .74, .56, tally=False, glow="#9a7bff")
    g += E(300, h * .72, 90, 110, "#7a4aff", op=.18, flt="blur30")
    g += seated(JK, 330, h * .74, 1.9)
    g += knot(190, h * .68, 18, 120, .9)
    g += rock_edge(h, .74, 4) + steam(h, 35, .6, .75, 3, .25) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P5
def p5():
    h = 560
    g = lake(h, 35, "night", .42)
    g += R(0, h * .5, W, h * .5, "#05060f", op=.5)
    for i in range(5):
        g += E(400, h * .75, 70 + i * 50, (70 + i * 50) * .16, "none", stroke="#8a9aff", sw=2, op=.5 - .09 * i)
    g += bubbles(240, h * .66, 320, h * .2, 22, 5) + rglow(400, h * .75, 220, "#7a4aff", .3)
    g += steam(h, 5, .4, .7, 4, .22) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 4, 40), None])


# ---------------------------------------------------------------- P6
def p6():
    h = 700
    g = lake(h, 36, "night", .5) + dim(h, .12)
    g += rglow(560, h * .6, 330, "#ff9a3a", .35)
    g += unwept([(70, h * .95, .3), (170, h * .97, .34), (270, h * .955, .3), (360, h * .97, .28)])
    g += tom(600, h * .95, .5)
    g += particles(380, h * .15, 400, h * .6, n=28, color="#ffb35a", rmax=2, seed=6) + steam(h, 6, .6, .9, 3, .2) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P7
def p7():
    h = 680
    g = mood_bg("dusk", h, 37) + jag(W, h, 560, 330, 16, "#e8d8ff", 7, 200)
    s, zone = shot_close(JK, h, JE(dict(eyes="normal", brow="flat", glow="#9a7bff", cracks=True)), VI, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone, at=[(52, 6, 42)])


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = mood_bg("violet", h, 38)
    for i in range(9):
        g += E(400, h * .5, 60 + i * 38, (60 + i * 38) * .8, "none", stroke="#c9a5ff", sw=1.4, op=.5 - i * .05, rot=i * 12)
    g += jag(W, h, 400, h * .5, 12, "#f0e8ff", 8, 140)
    g += knot(400, h * .5, 54, 300) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P9
def p9():
    h = 480
    g = mood_bg("dusk", h, 39) + jag(W, h, 400, h * .4, 10, "#e8d8ff", 9, 220, .35)
    s, zone = shot_eyes(JK, h, JE(dict(eyes="half", brow="flat", glow="#9a7bff")), VI)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone)


# ---------------------------------------------------------------- P10
def p10():
    h = 720
    g = mood_bg("violet", h, 40)
    for k in range(6):
        g += ribbon(120 + k * 120, h * .9, 280 + k * 30, -80 + k * 8, "#c9a5ff", 3, .5)
    s, zone = shot_bust(JK, h, JE(dict(eyes="half", brow="worried", glow="#9a7bff", cracks=True)), VI, side=1, s=1.6)
    g += s + jag(W, h, 570, h * .5, 10, "#e8d8ff", 10, 230, .3) + vignette(W, h, .6)
    return panel(h, g, zone=zone)


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = mood_bg("violet", h, 41) + knot(400, h * .62, 60, 420)
    s, zone = shot_hand(h, "fist", x=400, y=h * .08, s=3.4, lit=VI)
    g += s + rglow(400, h * .64, 150, GL, .5) + jag(W, h, 400, h * .62, 10, "#fff0c0", 11, 160, .5) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 640
    g = mood_bg("screen", h, 42)
    g += R(0, h * .86, W, h * .14, "#14182a") + R(0, h * .86, W, 4, "#2a3a5a", op=.7)
    g += rglow(240, h * .7, 160, "#6a8aff", .12)
    s, zone = shot_bust("lily17", h, dict(eyes="half", mouth="frown", brow="worried"), MON, side=1, s=1.5)
    g += s + phone(180, h * .82, 110, 200, "", rot=-12, glow=False) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(3, 4, 44), (3, 24, 44)])


def pen(x, y, txt, size=34, col="#2a2018", rot=0):
    return T(x, y, txt, size, col, font="Caveat", rot=rot)


def paper_page(h, lines=(), seed=1):
    g = mood_bg("dusk", h, seed) + rglow(400, h * .5, 360, "#ffd8a0", .18)
    g += G(R(-300, -h * .38, 600, h * .76, "#e8dcc0", stroke="#8a7a58", sw=3) + R(-300, -h * .38, 18, h * .76, "#c8b890", op=.7), 400, h * .5, 1, rot=-2)
    return g


# ---------------------------------------------------------------- P13
def p13():
    h = 700
    g = lake(h, 43, "night", .45)
    g += R(0, h * .45, W, h * .55, "#05060f", op=.4)
    g += bubbles(0, h * .55, W, h * .35, 70, 13) + rglow(400, h * .7, 380, "#7a4aff", .3)
    for i in range(5):
        g += E(400, h * .72, 110 + i * 70, (110 + i * 70) * .12, "none", stroke="#9aa8ff", sw=2, op=.5 - .08 * i)
    for k in range(7):
        g += ribbon(60 + k * 110, h * .8, 300 + (k % 3) * 70, -90 + (k - 3) * 6, "#c8d0ff", 14, .12)
    g += steam(h, 13, .3, .8, 9, .4) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 4, 40), (24, 14, 52)])


# ---------------------------------------------------------------- P14
def p14():
    h = 480
    g = loc_spill(W, h, seed=14) + dim(h, .2)
    g += repeat(wail(1), [(150, h * .78, .32), (330, h * .86, .4), (560, h * .8, .3), (700, h * .9, .45, True)])
    g += rglow(100, h * .5, 200, "#7a4aff", .25) + steam(h, 14, .5, .9, 4, .25) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(60, 5, 30)])


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = lake(h, 45, "night", .48) + dim(h, .15) + rglow(650, h * .5, 300, "#7a4aff", .25)
    s, zone = shot_two("moth", "kit", h, dict(eyes="wide", mouth="o", brow="worried"), dict(eyes="dead", mouth="flat"), VI)
    g += s + steam(h, 15, .6, .95, 4, .25) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 42)])


# ---------------------------------------------------------------- P16
def p16():
    h = 640
    g = mood_bg("violet", h, 46)
    s, zone = shot_close(JK, h, JE(dict(eyes="normal", brow="flat", glow="#b48cff", cracks=True)), VI, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone, at=[(4, 6, 40), (4, 30, 40)])


# ---------------------------------------------------------------- P17
def cliff_slope(h, seed=1):
    g = mood_bg("dusk", h, seed) + rglow(500, h * .2, 260, "#7a4aff", .2)
    g += P(f"M 800,0 L 330,0 L 360,{h * .3} L 300,{h * .55} L 420,{h * .8} L 800,{h * .8} Z", "#120c1e")
    g += P(f"M 360,{h * .3} L 300,{h * .55} L 420,{h * .8}", stroke="#4a3a7a", sw=3, op=.7)
    g += P(f"M 300,{h * .85} L 380,{h * .7} L 330,{h * .55} L 470,{h * .42} L 420,{h * .3} L 560,{h * .2}", stroke="#2a2040", sw=10, op=.9)
    g += R(0, h * .88, W, h * .12, "#0a0812")
    return g


def p17():
    h = 700
    g = cliff_slope(h, 47)
    s, zone = shot_wide("iona", "iona", h, dict(eyes="normal", mouth="open", brow="angry"), VI, x=190, s=.62, ground=h * .94)
    g += s + steam(h, 17, .55, .95, 4, .25) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(40, 4, 50), (40, 24, 44)])


# ---------------------------------------------------------------- P18
def p18():
    h = 760
    g = ledge_bg(h, 48, .9, .5, tally=False)
    g += rock_edge(h, .3, 8, 380, 800)
    g += seated(JK, 610, h * .31, .95)
    g += rock_edge(h, .72, 18, 0, 700)
    g += hd("dorian", 250, h * .56, 1.15, dict(eyes="normal", mouth="frown", brow="soft"), VI)
    g += rock_edge(h, .8, 19, 0, 500) + steam(h, 18, .5, .9, 4, .25) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 48), (4, 14, 48)])


# ---------------------------------------------------------------- P19
def p19():
    h = 680
    g = ledge_bg(h, 49, .9, .6, tally=False)
    g += P(f"M 150,{h} L 190,{h * .25} L 330,{h * .1} L 460,{h * .22} L 520,{h * .5} L 600,{h}", "#100b1c") + P(f"M 190,{h * .25} L 330,{h * .1} L 460,{h * .22}", stroke="#4a3a7a", sw=3, op=.7)
    g += bh(JK, 450, h * .2 - 20, .45) + bh("dorian", 280, h * .5, .45, cloth="#2a3a3a")
    g += steam(h, 19, .3, .8, 7, .4) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 800
    g = lake(h, 50, "night", .5) + dim(h, .1)
    g += P(f"M 0,{h * .5} L 60,{h * .1} L 110,0 L 0,0 Z", "#0c0916")
    g += rglow(480, h * .3, 340, "#ff9a3a", .35)
    g += tom(560, h * .95, .55) + steam(h, 20, .5, .95, 5, .35) + particles(300, h * .1, 400, h * .5, n=24, color="#ffb35a", rmax=2, seed=20) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P21
def p21():
    h = 720
    g = mood_bg("dusk", h, 51) + R(0, h * .85, W, h * .15, "#0a0812") + rglow(400, h * .4, 380, "#7a4aff", .12)
    g += P(f"M 0,{h * .84} Q 200,{h * .8} 400,{h * .84} T 800,{h * .82} L 800,{h} L 0,{h} Z", "#14101e")
    g += hd("iona", 560, h * .6, 1.0, dict(eyes="normal", mouth="flat", brow="soft"), VI)
    g += hd("dorian", 710, h * .66, .85, dict(eyes="normal", mouth="flat", brow="soft"), VI)
    g += hd("vesk", 230, h * .62, 1.3, dict(eyes="half", mouth="flat", brow="flat"), VI)
    g += steam(h, 21, .7, .95, 3, .25) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 3, 40), (56, 3, 38), (3, 18, 46)])


# ---------------------------------------------------------------- P22
def p22():
    h = 700
    g = mood_bg("dusk", h, 52) + rglow(560, h * .5, 300, "#7a4aff", .15)
    g += hd("june", 520, h * .56, 1.5, dict(eyes="normal", mouth="grit", brow="angry"), VI)
    g += G(R(-70, -50, 140, 100, "#5a3a2a", rx=4, stroke="#1a100a", sw=3) + R(-60, -42, 14, 84, "#8a6a4a") + P("M 20,-30 h 30", stroke="#caa860", sw=3), 520, h * .94, 1, rot=-4)
    g += hd("vesk", 150, h * .7, 1.6, dict(eyes="half", mouth="flat", brow="flat"), VI, flip=True) + dim(h, .0) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 3, 42)])


# ---------------------------------------------------------------- P23
def p23():
    h = 780
    g = cliff_slope(h, 53)
    s = _ck.fig("june", "june", 400, h * .6, .4, dict(eyes="normal", mouth="flat", brow="soft"), rim="#9a7bff", lit=VI)
    g += s + G(crumb(1), 372, h * .6 - 330 * .4, .3)
    g += steam(h, 23, .3, .95, 9, .45) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[])


# ---------------------------------------------------------------- P24
def p24():
    h = 720
    g = ledge_bg(h, 54, .86, .5, tally=False)
    g += seated(JK, 560, h * .86, 1.7)
    g += hd("june", 200, h * .6, 1.2, dict(eyes="normal", mouth="frown", brow="soft"), VI, flip=False)
    g += rock_edge(h, .86, 24) + steam(h, 24, .6, .95, 4, .3) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P25
def p25():
    h = 640
    g = ledge_bg(h, 55, .8, .55, tally=False, glow="#9a7bff")
    g += seated(JK, 280, h * .8, 1.45) + seated("june", 520, h * .8, 1.45)
    g += G(R(-52, -4, 50, 64, "#5a3a2a", stroke="#1a100a", sw=2, rx=3) + R(2, -4, 50, 64, "#e8dcc0", stroke="#8a7a58", sw=2, rx=3), 520, h * .8 - 70, 1, rot=-6)
    g += rock_edge(h, .8, 25) + steam(h, 25, .65, .95, 3, .25) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P26
def p26():
    h = 520
    g = paper_page(h, seed=56)
    for i in range(7):
        g += P(f"M 150,{h * .22 + i * 46} q 120,{-8 + (i % 3) * 8} 250,0 t 250,0", stroke="#4a3a2a", sw=3, op=.6)
    g += pen(150, h * .22 + 3 * 46 - 12, "...", 40)
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P27
def p27():
    h = 480
    g = mood_bg("dusk", h, 57)
    s, zone = shot_eyes(JK, h, JE(dict(eyes="normal", brow="soft", look=(4, 0), glow="#9a7bff")), VI)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone)


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = mood_bg("dusk", h, 58) + steam(h, 28, .5, .95, 4, .25)
    s, zone = shot_bust("june", h, dict(eyes="normal", mouth="frown", brow="worried", welling=True), VI, side=-1, s=1.6)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone)


# ---------------------------------------------------------------- P29
def p29():
    h = 520
    g = mood_bg("dusk", h, 59) + R(0, h * .75, W, h * .25, "#0a0812")
    s, zone = shot_hand(h, "relaxed", x=400, y=h * .05, s=2.6, lit=VI)
    g += s + steam(h, 29, .6, 1, 3, .3) + vignette(W, h, .6)
    return panel(h, g, zone=zone)


# ---------------------------------------------------------------- P30
def p30():
    h = 640
    g = paper_page(h, seed=60)
    g += pen(250, h * .55, "June, I'm sorry", 46, "#2a1a10", -2) + pen(250, h * .55 + 56, "I wasn't enough.", 46, "#2a1a10", -2)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(6, 3, 44)])


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = paper_page(h, seed=61)
    g += pen(240, h * .3, "GLITCH", 62, "#2a1a10", -1) + P(f"M 230,{h * .3 - 22} L 470,{h * .3 - 28}", stroke="#8a1a1a", sw=5)
    g += pen(250, h * .3 - 78, "PEOPLE", 52, "#2a1a10", -1)
    for i, n in enumerate(("June", "Iona", "Dorian", "Vesk", "Crumb")):
        g += pen(230, h * .5 + i * 52, f"{i + 1}. {n}", 40, "#3a2a1a")
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P32
def p32():
    h = 700
    g = mood_bg("dusk", h, 62) + steam(h, 32, .5, .95, 4, .25)
    s, zone = shot_close("june", h, dict(eyes="normal", mouth="frown", brow="worried", welling=True, tears=True), VI, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone, at=[(3, 4, 46), (3, 40, 46)])


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = ledge_bg(h, 63, .88, .55, tally=False, glow="#9a7bff")
    g += seated(JK, 400, h * .88, 1.5)
    g += rock_edge(h, .88, 33) + steam(h, 33, .5, .9, 6, .4) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P34
def p34():
    h = 760
    g = mood_bg("dusk", h, 64)
    s, zone = shot_close("june", h, dict(eyes="normal", mouth="frown", brow="soft", welling=True), VI, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone, at=[(50, 5, 46), (50, 40, 46)])


# ---------------------------------------------------------------- P35
def p35():
    h = 760
    g = mood_bg("dusk", h, 65) + steam(h, 35, .6, .95, 4, .25)
    s, zone = shot_two(JK, "june", h, JE(dict(eyes="half", brow="soft", look=(2, 1))), dict(eyes="normal", mouth="frown", brow="soft"), VI)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone, at=[(52, 3, 42), (52, 15, 42)])


# ---------------------------------------------------------------- P36
def p36():
    h = 560
    g = loc_stillwater(W, h, seed=66, horizon=.3, time="night")
    g += R(0, h * .3, W, h * .7, "#05060f", op=.4) + bubbles(0, h * .4, W, h * .5, 60, 36)
    g += rglow(400, h * .65, 360, "#7a4aff", .3) + steam(h, 36, .35, .95, 9, .4)
    g += P(f"M 0,{h} L 0,{h * .85} L 120,{h * .9} L 260,{h} Z M 800,{h} L 800,{h * .88} L 650,{h * .93} L 560,{h} Z", "#0a0812")
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P37
def p37():
    h = 700
    g = ledge_bg(h, 67, .82, .5, tally=False, glow="#7a4aff")
    g += seated(JK, 250, h * .82, 1.0) + seated("june", 420, h * .82, 1.0)
    g += rock_edge(h, .82, 37) + steam(h, 37, .45, .95, 9, .45) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 4, 44), (52, 20, 44)])


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = mood_bg("violet", h, 68)
    s, zone = shot_hand(h, "open", x=400, y=h * .06, s=3.0, lit=VI)
    g += knot(400, h * .62, 30, 200, .8) + s + jag(W, h, 400, h * .6, 8, "#d8c0ff", 38, 200, .3) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 700
    g = mood_bg("dusk", h, 69) + steam(h, 39, .5, .95, 4, .3)
    s, zone = shot_close(JK, h, JE(dict(eyes="half", brow="worried", glow="#9a7bff", cracks=True, welling=True)), VI, side=0, tilt=-4)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P40
def p40():
    h = 700
    g = mood_bg("dusk", h, 70) + steam(h, 40, .6, .95, 3, .25)
    s, zone = shot_bust("june", h, dict(eyes="normal", mouth="flat", brow="soft"), VI, side=1, s=1.7)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone, at=[(4, 6, 44)])


# ---------------------------------------------------------------- P41
def p41():
    h = 480
    g = mood_bg("dusk", h, 71)
    s, zone = shot_eyes("june", h, dict(eyes="normal", mouth="frown", brow="soft", welling=True), VI)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone=zone, at=[(8, 62, 60)])


def masked(x, y, s, partial=None, expr=None, rot=0, crack=False):
    """Jonah's head with the bone mask. partial = fraction (0..1) of the mask closed from the edges."""
    e = JE(dict(eyes="half", brow="angry", glow="#9a7bff", cracks=True, mouth="grit"))
    if expr:
        e.update(expr)
    g = hd(JK, x, y, s, e, VI, rot=rot)
    if partial is None:
        return g + G(hush_mask(0, 0, 1, True, crack) + FA(-34, -48, 68, 114), x, y - 6 * s, s * 1.2, rot=rot)
    cid = uid("mk")
    r = 70 * s * (1 - partial) * 1.3
    d = f"M {x - 400},{y - 400} h 800 v 800 h -800 Z M {x - r},{y} a {r},{r} 0 1 0 {2 * r},0 a {r},{r} 0 1 0 {-2 * r},0 Z"
    g += f'<defs><clipPath id="{cid}"><path d="{d}" clip-rule="evenodd"/></clipPath></defs><g clip-path="url(#{cid})">' + G(hush_mask(0, 0, 1, True, crack), x, y - 6 * s, s * 1.2, rot=rot) + "</g>"
    return g


# ---------------------------------------------------------------- P42
def p42():
    h = 720
    g = mood_bg("violet", h, 72) + jag(W, h, 400, h * .45, 12, "#e8d8ff", 42, 260, .3)
    g += masked(400, h * .46, 2.4, partial=.75)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P43
def p43():
    h = 700
    g = ledge_bg(h, 73, .96, .6, tally=True, glow="#9a7bff")
    g += masked(400, h * .6, 2.2, rot=0)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P44
def p44():
    h = 1150
    g = loc_stillwater(W, h, seed=74, horizon=.8, time="night")
    g += count(400, h * .12, 78) + jag(W, h, 400, h * .55, 24, "#ffffff", 44, 220, .45)
    g += rglow(300, h * .7, 360, "#9a7bff", .35)
    g += masked(300, h * .72, 2.6, rot=-14, expr=dict(brow="angry"))
    g += R(0, h * .92, W, h * .08, "#0a0812") + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(40, 28, 56)])


# ---------------------------------------------------------------- P45
def p45():
    h = 720
    g = lake(h, 75, "night", .55)
    for k in range(6):
        g += ribbon(400 + (k - 3) * 40, h * .75, 520, -90 + (k - 3) * 3, "#e8eeff", 46 - k * 3, .3)
    g += E(400, h * .78, 160, 30, "#fff", op=.35, flt="blur14") + rglow(400, h * .6, 300, "#9aa8ff", .35)
    g += bubbles(200, h * .78, 400, h * .15, 24, 45) + steam(h, 45, .4, .9, 7, .4) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(48, 3, 48)])


# ---------------------------------------------------------------- P46
def p46():
    h = 520
    g = mood_bg("violet", h, 76) + jag(W, h, 400, h * .4, 14, "#e8d8ff", 46, 200, .4)
    g += G(hush_mask(0, 0, 1, True, False), 400, h * .46, 5.2)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def rock_face(h, seed=1, cr=None):
    rnd = random.Random(seed)
    g = vgrad(W, h, [(0, "#1c1626"), (1, "#0a0812")])
    for i in range(34):
        x, y = rnd.uniform(-20, W), rnd.uniform(0, h)
        g += P(f"M {x:.0f},{y:.0f} l {rnd.uniform(40, 140):.0f},{rnd.uniform(-14, 14):.0f}", stroke=rnd.choice(("#2a2238", "#120e1c", "#3a3050")), sw=rnd.uniform(2, 6), op=.8)
    return g


# ---------------------------------------------------------------- P47
def p47():
    h = 700
    g = rock_face(h, 47) + rglow(400, h * .4, 380, "#7a4aff", .15)
    s, zone = shot_back(JK, h, rim="#9a7bff", x=330, s=1.9, cloth=CLOTH_J)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P48
def p48():
    h = 640
    g = rock_face(h, 48)
    g += P(f"M 400,{h * .5} l -60,-120 M 400,{h * .5} l 90,-90 M 400,{h * .5} l 150,40 M 400,{h * .5} l -140,70 M 400,{h * .5} l 20,150", stroke="#05030a", sw=6)
    s, zone = shot_hand(h, "fist", x=250, y=h * .02, s=3.4, ang=-30, lit=VI)
    g += s + shot_impact(h, 400, h * .5, "#c9a5ff")[0] + rglow(400, h * .5, 120, "#fff", .5) + vignette(W, h, .5)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P49
def p49():
    h = 1250
    rnd = random.Random(49)
    g = loc_stillwater(W, h, seed=77, horizon=.7, time="night")
    g += R(0, h * .7, W, h * .3, "#05060f", op=.45)
    # left half remains, right half slides
    g += P(f"M 0,0 L 330,0 L 360,{h * .3} L 300,{h * .55} L 340,{h * .7} L 0,{h * .7} Z", "#161020") + P(f"M 330,0 L 360,{h * .3} L 300,{h * .55} L 340,{h * .7}", stroke="#c9a5ff", sw=4, op=.8, flt="glow")
    g += G(P(f"M 360,0 L 800,0 L 800,{h * .75} L 380,{h * .62} L 330,{h * .52} L 390,{h * .3} Z", "#0e0a18") + P("M 390,300 L 330,650", stroke="#3a2e5a", sw=3), 80, 120, 1, rot=14)
    for i in range(40):
        x, y, r = rnd.uniform(380, 780), rnd.uniform(h * .3, h * .72), rnd.uniform(8, 36)
        g += P(f"M {x:.0f},{y:.0f} l {r:.0f},{-r * .3:.0f} l {r * .3:.0f},{r:.0f} l {-r:.0f},{r * .5:.0f} Z", rnd.choice(("#1c1626", "#2a2238", "#0e0a18")), stroke="#4a3a7a", sw=1.5)
    g += E(560, h * .78, 360, 90, "#e8eeff", op=.55, flt="blur30") + E(560, h * .74, 260, 150, "#c8d0ff", op=.35, flt="blur30")
    g += P(f"M 0,{h * .8} Q 300,{h * .6} 560,{h * .72} T 800,{h * .66} L 800,{h * .9} L 0,{h * .9} Z", "#aab4e8", op=.35)
    g += mist(0, h * .5, W, h * .4, n=10, color="#8a98c8", op=.5, seed=9) + speed_lines(560, h * .55, W, h, n=70, r0=300, color="#c9a5ff", op=.3, seed=49)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(10, 8, 60)])


# ---------------------------------------------------------------- P50
def p50():
    h = 560
    g = lake(h, 80, "night", .5)
    g += P(f"M 0,0 L 330,0 L 350,{h * .3} L 300,{h * .5} L 0,{h * .5} Z", "#161020")
    g += mist(0, h * .3, W, h * .5, n=8, color="#8a8aa8", op=.45, seed=50)
    for i in range(4):
        g += E(500, h * .78, 100 + i * 60, (100 + i * 60) * .1, "none", stroke="#8a9aff", sw=1.5, op=.3 - .06 * i)
    g += particles(0, h * .2, W, h * .6, n=30, color="#9a98b8", rmax=1.6, seed=50, op=.5) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(55, 6, 30)])


# ---------------------------------------------------------------- P51
def p51():
    h = 720
    g = ledge_bg(h, 81, .9, .55, tally=False, glow="#9a7bff")
    g += hd(JK, 400, h * .62, 1.9, JE(dict(eyes="half", brow="worried", wet=True, cracks=True, mouth="flat")), VI, rot=6)
    for x, y, r in ((300, .5, 60), (520, .56, 50), (330, .74, 40), (470, .78, 36)):
        g += G(P("M 0,-30 L 20,0 L 6,34 L -18,10 Z", "#f4f0f8", stroke="#9a90b8", sw=2), x, h * y, r / 40, rot=r * 3, op=.9)
    g += rock_edge(h, .93, 51) + steam(h, 51, .6, .95, 4, .3) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P52
def p52():
    h = 480
    g = ledge_bg(h, 82, .78, .55, tally=False)
    g += rock_edge(h, .78, 52) + G(crumb(1, True), 400, h * .8, 2.2) + steam(h, 52, .6, .95, 3, .3) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P53
def p53():
    h = 720
    g = loc_stillwater(W, h, seed=83, horizon=.5, time="night")
    g += P(f"M 800,0 L 520,0 L 560,{h * .3} L 500,{h * .5} L 800,{h * .5} Z", "#161020") + P(f"M 520,0 L 560,{h * .3} L 500,{h * .5}", stroke="#c9a5ff", sw=3, op=.6)
    s, zone = shot_back(JK, h, rim="#9a7bff", x=250, s=1.7, cloth=CLOTH_J)
    g += s + steam(h, 53, .5, .9, 4, .3) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(48, 5, 44), (48, 22, 44)])


# ---------------------------------------------------------------- P54
def p54():
    h = 720
    g = mood_bg("dusk", h, 84) + steam(h, 54, .6, .95, 3, .25)
    g += hd(JK, 520, h * .6, 1.5, JE(dict(eyes="half", brow="flat", mouth="flat")), VI)
    g += hd("june", 330, h * .66, 1.5, dict(eyes="closed", mouth="open", brow="soft", tears=True), VI, rot=12)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 3, 36), (60, 3, 36)])


# ---------------------------------------------------------------- P55
def p55():
    h = 760
    g = mood_bg("dusk", h, 85) + steam(h, 55, .6, .95, 3, .25)
    s, zone = shot_bust("june", h, dict(eyes="normal", mouth="smirk", brow="soft", welling=True), VI, side=-1, s=1.6)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(3, 4, 40), (54, 24, 42), (54, 44, 42)])


# ---------------------------------------------------------------- P56
def p56():
    h = 820
    g = ledge_bg(h, 86, .8, .5, tally=True, glow="#9a7bff")
    g += T(400, h * .6, "FINAL TALLY — 8 DAYS", 54, GL, font="VT323", anchor="middle", op=.25, flt="blur6")
    g += seated(JK, 300, h * .8, 1.3) + seated("june", 500, h * .8, 1.3)
    g += G(crumb(1), 500, h * .8 - 190 * 1.3 - 112 * 1.3 + 12, .55)
    g += rock_edge(h, .8, 56) + steam(h, 56, .65, .95, 4, .25) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 46), (4, 11, 46)])
