"""Chapter 38: Fathom. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, FLAT, SOFT, WORRY, WIDE, HARD, GOLDC, VIO)
from chapters.ch34 import win, tallybar
from chapters.ch37 import heart, column, halo, zen, jfig, threads, inset, WL, CALM, GLD
import random

JK = "jonah"
SZ = "severin_zenith"
FA = "fathom"
FX = dict(eyes="normal", mouth="smile", brow="soft")
FXS = dict(eyes="half", mouth="flat", brow="soft")
NITE = dict(rim="#ffe3a0", shade="#0a0f2a", amb="#6a7ad8", amb_t=.2, key="#e8e4ff")
GC = "#e8c060"


def pt(*a, **k):
    return panel(*a, **k)


def fath(x, gy, s, expr=None, lit=None):
    return F(FA, FA, x, gy, s, lit or NITE, expr or FX)


def stars(w, h, n, seed, cols=("#e8c060", "#a673ff", "#cfe0ff"), rmax=2.6, op=.9):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        g += C(rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(.8, rmax), rnd.choice(cols), op=op * rnd.uniform(.5, 1))
    return g


def crystal_floor(h, y=.84, col="#5a4a70"):
    g = R(0, h * y, W, h * (1 - y), col, op=.92)
    g += P(f"M 0,{h * y:.0f} L {W},{h * y:.0f}", stroke="#d8c8ff", sw=3, op=.5)
    return g


def ripples(cx, cy, n=5, r0=40, dr=34, col="#cfe0ff", op=.5, sw=2, k=.3):
    g = ""
    for i in range(n):
        r = r0 + i * dr
        g += E(cx, cy, r, r * k, "none", stroke=col, sw=sw, op=op * (1 - i / (n + 1)))
    return g


def gauge(x, y, w, h, level, col="#9a7bff", label="UNDERTOW"):
    g = R(x, y, w, h, "#06101c", rx=10, op=.9, stroke=col, sw=3, flt="glow")
    fh = (h - 20) * level
    if fh > 2:
        g += R(x + 8, y + h - 10 - fh, w - 16, fh, col, rx=6, op=.75, flt="glow")
        g += P(f"M {x + 8},{y + h - 10 - fh:.0f} Q {x + w / 2},{y + h - 22 - fh:.0f} {x + w - 8},{y + h - 10 - fh:.0f}", stroke="#fff", sw=2, op=.7)
    g += T(x + w / 2, y - 10, label, 22, col, anchor="middle")
    return g


def tally_win(x, y, w, h, lines, col="#ffd56b", title="TALLY"):
    g = win(x, y, w, h, title, col)
    for i, (t, sz, c) in enumerate(lines):
        g += T(x + w / 2, y + 62 + i * (sz + 8), t, sz, c, anchor="middle", flt="glow")
    return g


def xshot(sh):
    return sh[0]


# ---------------------------------------------------------------- P1
def p1():
    h = 1200
    g = heart(h, 3801, 1.0) + crystal_floor(h, .86)
    g += rglow(400, 700, 700, "#ffffff", .8)
    for i, r in enumerate((90, 200, 330, 470, 620)):
        g += E(400, 720, r, r * .42, "none", stroke="#2a0a4a", sw=34 - i * 5, op=.85, flt="blur6")
        g += E(400, 720, r, r * .42, "none", stroke="#a673ff", sw=6 - i * .7, op=.9, flt="glow")
    g += speed_lines(400, 720, W, h, n=80, r0=130, color="#d8c0ff", op=.55, seed=3)
    rnd = random.Random(38)
    for i in range(16):
        x = rnd.uniform(0, W); y = rnd.uniform(200, 1050)
        g += P(f"M {x:.0f},{y:.0f} L {x + rnd.uniform(-90, 90):.0f},{y + rnd.uniform(-120, 120):.0f} L {x + rnd.uniform(-140, 140):.0f},{y + rnd.uniform(-160, 160):.0f}", stroke="#fff", sw=3, op=.8)
    g += column(130, 380, 1000, 110, hs=.6, seed=4)
    g += jfig(400, 800, .34, dict(eyes="closed", mouth="open", brow="worried"))
    g += halo(560, 150, 200, 7, .4, 1.0) + zen(560, 330, .3, dict(eyes="half", mouth="flat", brow="angry"))
    for a in (-1, 1):
        g += P(f"M {560 + a * 30},{210} L {560 + a * 250},{60} L {560 + a * 200},{240}", "#fff6e0", op=.6, flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom", at=[(3, 88, 94)])


# ---------------------------------------------------------------- P2
def p2():
    h = 440
    g = heart(h, 3802, .6) + dim(h, .3, "#2a2244")
    s, z = shot_eyes(SZ, h, dict(eyes="half", mouth="flat", brow="angry"), WL)
    g += s
    for a in (-1, 1):
        g += P(f"M {400 + a * 80},0 Q {400 + a * 330},{h * .4:.0f} {400 + a * 380},{h}", stroke="#fff6e0", sw=26, op=.55, flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(8, 74, 40)])


# ---------------------------------------------------------------- P3
def p3():
    h = 560
    g = mood_bg("dusk", h, 3803) + dim(h, .3)
    g += rglow(400, 280, 360, "#ffd56b", .25)
    g += win(70, 60, 660, 400, "FINAL TALLY", GLD)
    g += T(400, 190, "FINAL TALLY", 58, "#ffe9a8", anchor="middle", flt="glow")
    g += tallybar(120, 240, 560, 74)
    g += T(400, 330, "74%...", 60, "#ffd56b", anchor="middle", flt="glow")
    g += T(400, 410, "SPARK DETECTED —", 44, "#ff9a7a", anchor="middle", flt="glow")
    g += particles(0, 0, W, h, n=24, color="#fff0b0", rmax=2.2, seed=3)
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P4
def p4():
    h = 700
    g = mood_bg("violet", h, 3804)
    g += R(0, h * .55, W, h * .45, "#7a5a10", op=.55) + rglow(400, h * .85, 520, "#ffd56b", .6)
    rnd = random.Random(4)
    for i in range(9):
        y0 = 40 + i * 40
        g += P(f"M -20,{y0} C 200,{y0 - 110} 300,{y0 + 140} 480,{y0 + 20} S 760,{y0 + 150} 840,{y0 + 70}", stroke="#10041e", sw=26 - i, op=.8, flt="blur6")
        g += P(f"M -20,{y0} C 200,{y0 - 110} 300,{y0 + 140} 480,{y0 + 20} S 760,{y0 + 150} 840,{y0 + 70}", stroke="#b890ff", sw=3, op=.7, flt="glow")
    for i in range(6):
        x = 120 + i * 120
        g += P(f"M {x},{200 + rnd.randint(0, 80)} L {x + rnd.randint(-30, 30)},{h * .62:.0f}", stroke="#a673ff", sw=6, op=.7, flt="glow")
    g += R(0, h * .6, W, 6, "#fff0b0", op=.8, flt="glow") + T(400, h * .92, "D E P T H", 52, "#ffe9a8", anchor="middle", op=.8, flt="glow")
    g += particles(0, h * .5, W, h * .5, n=30, color="#ffe9b0", rmax=2.2, seed=4)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P5
def p5():
    h = 520
    g = mood_bg("dusk", h, 3805) + rglow(400, h * .5, 360, "#ffd56b", .35)
    s, z = shot_hand(h, "open", x=400, y=h * .5, s=3.1, lit=WL, skin="#e0c8b8")
    g += s
    for i in range(7):
        x = 150 + i * 85
        g += P(f"M {x},{h} Q {x + 20},{h * .6:.0f} {x - 10 + i * 6},{h * .3:.0f}", stroke="#ffd56b", sw=3, op=.6, flt="glow")
    g += particles(0, 0, W, h, n=36, color="#fff0b0", rmax=2.4, seed=5)
    return pt(h, g + vignette(W, h, .55))


# ---------------------------------------------------------------- P6
def p6():
    h = 600
    g = heart(h, 3806, .6) + dim(h, .3)
    g += tally_win(30, 60, 400, 250, [("FINAL TALLY", 40, "#ffe9a8"), ("SPARK —", 64, "#ff9a7a"), ("LOST.", 64, "#ff6a5a")], GLD)
    for i in range(5):
        y = 90 + i * 55
        g += R(30, y, 400, 4, "#ff6a5a", op=.35)
    g += halo(650, 130, 120, 6, .7, .6)
    g += hd(SZ, 650, h - 255 * 1.05, 1.05, dict(eyes="wide", mouth="open", brow="worried"), WL)
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 74, 40)])


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = mood_bg("dusk", h, 3807) + dim(h, .25) + rglow(400, 320, 460, "#ffd56b", .4)
    g += R(40, 40, 720, 560, "#06101c", rx=10, op=.9, stroke="#e8c060", sw=8, flt="glow")
    g += R(60, 60, 680, 520, "none", rx=6, stroke="#fff0b0", sw=2, op=.6)
    g += ripples(400, 520, 6, 60, 50, "#e8c060", .35)
    g += stars(W, h, 40, 7, ("#e8c060",), 2.4, .6)
    return pt(h, g + vignette(W, h, .4), zone="top", at=[(8, 12, 84)])


# ---------------------------------------------------------------- P8
def p8():
    h = 500
    g = mood_bg("lake", h, 3808) + rglow(400, 200, 340, "#ffd56b", .3)
    s, z = shot_eyes(JK, h, dict(eyes="half", mouth="flat", brow="soft"), WL)
    return pt(h, g + s + stars(W, h, 18, 8) + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P9
def p9():
    h = 700
    g = heart(h, 3809, .5) + dim(h, .15, "#0a0614")
    g += crystal_floor(h, .86)
    rnd = random.Random(9)
    for i in range(46):
        x, y, r = rnd.uniform(10, 790), rnd.uniform(40, h * .8), rnd.uniform(3, 9)
        g += E(x, y, r * .8, r, "#05040e", stroke="#6a5a90", sw=1.4)
        g += C(x - r * .25, y - r * .3, r * .22, "#cfc0ff", op=.7)
    g += jfig(400, h * .92, .36, dict(eyes="closed", mouth="flat", brow="soft"))
    g += halo(640, 110, 130, 6, .5, .7) + zen(640, 270, .22)
    g += rglow(400, h * .5, 300, "#fff", .15)
    return pt(h, g + vignette(W, h, .55), zone="bottom", at=[(30, 90, 40)])


# ---------------------------------------------------------------- P10
def p10():
    h = 1260
    g = mood_bg("lake", h, 3810)
    g += stars(W, h, 90, 10)
    g += C(400, 640, 470, "#070a22", op=.85) + C(400, 640, 470, "none", stroke="#6a7ad8", sw=3, op=.7, flt="glow")
    g += rglow(400, 640, 450, "#3a4cc0", .35)
    g += ripples(400, 1010, 8, 90, 55, "#cfe0ff", .45, 2, .22)
    g += fath(400, 1060, 1.0, dict(eyes="normal", mouth="smile", brow="soft"))
    g += particles(0, 100, W, 1000, n=34, color="#e8c060", rmax=2.8, seed=10)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = mood_bg("rain", h, 3811)
    g += gauge(60, 140, 190, 400, .99) + gauge(305, 140, 190, 400, .45) + gauge(550, 140, 190, 400, 0)
    g += P("M 270,340 L 290,340 M 280,330 L 290,340 L 280,350", stroke="#cfe0ff", sw=3)
    g += P("M 515,340 L 535,340 M 525,330 L 535,340 L 525,350", stroke="#cfe0ff", sw=3)
    g += particles(0, 0, W, h, n=24, color="#a673ff", rmax=2.2, seed=11)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P12
def p12():
    h = 520
    g = mood_bg("dusk", h, 3812) + dim(h, .2)
    g += R(60, 70, 680, 380, "#06101c", rx=12, op=.92, stroke="#a673ff", sw=5, flt="glow")
    g += R(80, 90, 640, 340, "#02030a", rx=8)
    g += rglow(400, 330, 420, "#ffd56b", .45)
    g += R(60, 326, 760, 8, "#fff0b0", flt="glow") + R(60, 326, 760, 40, "#ffd56b", op=.25, flt="blur6")
    g += T(400, 290, "DEPTH", 48, "#ffe9a8", anchor="middle", flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P13
def p13():
    h = 700
    g = mood_bg("lake", h, 3813) + rglow(400, 340, 420, "#6a7ad8", .3)
    g += R(60, 40, 680, 420, "#9ad0ff", rx=14, op=.12, stroke="#cfe0ff", sw=3, flt="glow")
    g += ripples(400, 250, 7, 60, 50, "#cfe0ff", .3, 2, .4)
    g += stars(W, 480, 24, 13)
    g += hd(FA, 560, 560, .85, FX, NITE)
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(6, 8, 88)])


# ---------------------------------------------------------------- P14
def p14():
    h = 560
    g = mood_bg("dusk", h, 3814) + rglow(400, h * .5, 380, "#6a7ad8", .35)
    s, z = shot_hand(h, "open", x=400, y=h * .5, s=3.1, lit=NITE, skin="#12194a")
    g += s + stars(W, h, 40, 14, rmax=2.4)
    g += ripples(400, h * .55, 5, 120, 60, "#cfe0ff", .35, 2, .3)
    return pt(h, g + vignette(W, h, .55))


# ---------------------------------------------------------------- P15
def p15():
    h = 700
    g = heart(h, 3815, 1.0) + crystal_floor(h, .8, "#7a6a90")
    g += threads(400, h * .45, 26, 15, r0=520, col="#fff0b0", op=.6, w=3)
    g += shadow(400, h * .8, 90)
    g += ripples(400, h * .8, 4, 70, 40, "#cfe0ff", .5, 2, .2)
    g += fath(400, h * .8, .5)
    g += rglow(400, h * .45, 120, "#ffe9a8", .5)
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(5, 3, 90)])


# ---------------------------------------------------------------- P16
def p16():
    h = 600
    g = heart(h, 3816, .6) + dim(h, .35, "#0a0f2a")
    s, z = shot_close(FA, h, FXS, NITE, side=-1)
    g += s + stars(W, h, 26, 16)
    return pt(h, g + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P17
def p17():
    h = 560
    g = heart(h, 3817, .9) + dim(h, .15)
    g += halo(560, 130, 220, 7, .9, 1.2)
    g += zen(560, 480, .5, dict(eyes="wide", mouth="flat", brow="worried"))
    g += jfig(180, h * .96, .22, dict(eyes="normal", mouth="flat", brow="soft"))
    g += crystal_floor(h, .92)
    return pt(h, g + vignette(W, h, .5), zone="left")


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = heart(h, 3818) + dim(h, .15)
    g += R(60, 60, 330, 70, "#06101c", rx=4, op=.85, stroke="#ffd56b", sw=2, flt="glow") + T(225, 108, "GRAVITY: REVERSED", 30, "#ffd56b", anchor="middle")
    g += halo(600, 140, 200, 7, 1.7, 1.1)
    s, z = shot_close(SZ, h, dict(eyes="normal", mouth="shout", brow="angry"), WL, side=1)
    g += s
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(4, 62, 36), (4, 4, 52)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = heart(h, 3819, .7) + crystal_floor(h, .84)
    rnd = random.Random(19)
    for i in range(30):
        x = rnd.uniform(0, W); y = rnd.uniform(0, h * .8)
        g += P(f"M {x:.0f},{y + 40:.0f} L {x:.0f},{y:.0f}", stroke="#cfc0ff", sw=2, op=.5)
        g += C(x, y - 4, rnd.uniform(2, 5), "#05040e", stroke="#8a7ab0", sw=1)
    s, z = shot_hero(FA, FA, h, FXS, NITE, x=560)
    g += s + ripples(560, h * .86, 4, 90, 50, "#cfe0ff", .4, 2, .12)
    return pt(h, g + vignette(W, h, .5), zone="left")


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = heart(h, 3820, .8) + dim(h, .2, "#2a0a00") + crystal_floor(h, .88)
    g += halo(400, 90, 280, 8, .3, 1.2)
    for i, a in enumerate((-1.2, -.7, -.3, .3, .7, 1.2)):
        x = 400 + a * 300
        g += P(f"M {x:.0f},60 L 400,{h * .5:.0f}", stroke="#fff6d8", sw=5, op=.85, flt="glow")
        g += P(f"M {400 + a * 330:.0f},0 Q {400 + a * 200:.0f},{h * .3:.0f} 400,{h * .5:.0f}", stroke="#fff6e0", sw=18, op=.45, flt="glow")
    g += fath(400, h * .9, .55)
    g += ripples(400, h * .5, 5, 60, 45, "#cfe0ff", .6, 2.5, .5)
    g += speed_lines(400, h * .5, W, h, n=40, r0=250, color="#fff6d8", op=.4, seed=20)
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 85, 70)])


# ---------------------------------------------------------------- P21
def p21():
    h = 560
    g = heart(h, 3821, .5) + dim(h, .3, "#0a0f2a")
    s, z = shot_bust(FA, h, FXS, NITE, side=-1, s=1.35)
    g += s + ripples(600, 300, 5, 40, 50, "#cfe0ff", .25, 2, .4) + stars(W, h, 20, 21)
    return pt(h, g + vignette(W, h, .5), zone=z, at=[(48, 8, 46), (48, 32, 46)])


# ---------------------------------------------------------------- P22
def p22():
    h = 760
    g = mood_bg("night", h, 3822) + rglow(400, 380, 500, "#2a3aa0", .45)
    g += R(0, 0, W, h, "#05061a", op=.35)
    rnd = random.Random(22)
    cols = ("#ffd56b", "#ff7a7a", "#9ad0ff", "#c8a8ff", "#ffb35a", "#fff0b0", "#8affc0")
    for i in range(90):
        x, y, r = rnd.uniform(20, 780), rnd.uniform(120, 720), rnd.uniform(2, 7)
        c = rnd.choice(cols)
        g += rglow(x, y, r * 5, c, .3) + C(x, y, r, c, flt="glow")
    for i in range(10):
        y = 200 + i * 55
        g += P(f"M 0,{y} Q 200,{y - 24} 400,{y} T 800,{y}", stroke="#6a7ad8", sw=1.5, op=.25)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(6, 3, 70)])


# ---------------------------------------------------------------- P23
def p23():
    h = 440
    g = mood_bg("lake", h, 3823) + rglow(400, 200, 300, "#e8c060", .2)
    s, z = shot_eyes(FA, h, dict(eyes="closed", mouth="flat", brow="soft"), NITE)
    g += s + ripples(400, 180, 4, 150, 70, "#cfe0ff", .3, 2, .25)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = heart(h, 3824, .6) + dim(h, .35, "#0a0f2a")
    s, z = shot_close(FA, h, dict(eyes="normal", mouth="smile", brow="soft"), NITE, side=-1)
    g += s + stars(W, h, 24, 24)
    return pt(h, g + vignette(W, h, .5), zone="right", at=[(54, 12, 42), (50, 66, 46)])


# ---------------------------------------------------------------- P25
def p25():
    h = 700
    g = loc_wick_core(W, h, 3825) + dim(h, .15)
    for i in range(14):
        x = 40 + i * 55
        g += P(f"M {x},0 L {x},{h}", stroke="#fff0b0", sw=3, op=.45, flt="glow")
        for j in range(5):
            y = (j * 150 + i * 37) % h
            g += P(f"M {x - 10},{y} L {x},{y + 16} L {x + 10},{y}", stroke="#fff6d8", sw=3, op=.8, flt="glow")
    g += particles(0, 0, W, h, n=40, color="#fff0b0", rmax=2.6, seed=25)
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(4, 2, 56), (4, 20, 56), (40, 86, 56)][:3])


# ---------------------------------------------------------------- P26
def p26():
    h = 640
    g = loc_pipe_inside(W, h, 3826) + dim(h, .15)
    for i in range(6):
        y = 120 + i * 80
        g += P(f"M 0,{y} L {W},{y}", stroke="#ffd56b", sw=3, op=.3, flt="glow")
        g += P(f"M 560,{y} L 590,{y} M 580,{y - 8} L 590,{y} L 580,{y + 8}", stroke="#fff0b0", sw=3, op=.7)
    s, z = shot_two("otto", "june", h, dict(eyes="wide", mouth="open", brow="worried"), dict(eyes="wide", mouth="frown", brow="worried", tears=True), WL)
    g += s
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 44), (52, 4, 44)])


# ---------------------------------------------------------------- P27
def p27():
    h = 720
    g = mood_bg("dusk", h, 3827)
    g += inset(30, 30, 520, 340, loc_lanthorn_street(W, 340, 3827) + hd("x_citizen_m", 330, 190, 1.2, dict(eyes="normal", mouth="smile", brow="soft", tears=True), WL), -1)
    g += inset(250, 400, 520, 290, mood_bg("warm", 290, 27) + P("M 150,0 L 190,130 M 650,0 L 610,130", stroke="#6a4a2a", sw=4) + hd("x_child", 400, 120, 1.0, dict(eyes="closed", mouth="open", brow="soft"), WL), 1)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 640
    g = loc_tinder_market(W, h, 3828) + dim(h, .15)
    g += R(480, 440, 300, 14, "#5a3a22") + R(480, 454, 300, 80, "#3a2414", op=.8)
    g += P("M 560,440 L 640,440 L 620,414 L 580,414 Z", "#f4ecd8", stroke="#8a7a60", sw=2) + P("M 600,414 L 600,380 L 628,414", "#e8dcc0", stroke="#8a7a60", sw=2)
    s, z = shot_bust("maren", h, dict(eyes="normal", mouth="frown", brow="soft", tears=True), WL, side=-1, s=1.4)
    g += s
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(48, 4, 46)])


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = loc_ashgrave_room(W, h, 3829) + dim(h, .2)
    g += R(60, 40, 260, 340, "#0a0a18", stroke="#6a5a48", sw=6, op=.5)
    g += R(540, 330, 14, 110, "#c8a868", rx=3)
    for i in range(6):
        g += P(f"M {547 + (i - 3) * 2},{440 + i * 3} l 0,10", stroke="#c8a868", sw=2)
    g += P("M 547,300 L 547,330", stroke="#fff", sw=2, op=.3)
    s, z = shot_bust("imogen", h, dict(eyes="wide", mouth="open", brow="worried"), WL, side=-1, s=1.35)
    g += s
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(48, 4, 46)])


def cracks(cx, cy, n=7, r=120, seed=1, col="#e8b040", sw=2.5):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        a = rnd.uniform(0, math.tau)
        x0, y0 = cx + math.cos(a) * r * .2, cy + math.sin(a) * r * .2
        d = f"M {x0:.0f},{y0:.0f}"
        for k in range(3):
            a += rnd.uniform(-.6, .6)
            x0 += math.cos(a) * r / 3; y0 += math.sin(a) * r / 3
            d += f" L {x0:.0f},{y0:.0f}"
        g += P(d, stroke=col, sw=sw, op=.9, flt="glow")
    return g


def flame(cx, cy, s=1.0, col="#ffd56b"):
    d = f"M {cx},{cy - 150 * s} C {cx + 70 * s},{cy - 60 * s} {cx + 70 * s},{cy + 20 * s} {cx},{cy + 50 * s} C {cx - 70 * s},{cy + 20 * s} {cx - 70 * s},{cy - 60 * s} {cx},{cy - 150 * s} Z"
    return rglow(cx, cy - 40 * s, 220 * s, col, .5) + P(d, "#ffb040", op=.85, flt="glow") + P(d.replace("150", "100").replace("60", "40"), "#fff6c8", op=.95)


# ---------------------------------------------------------------- P30
def p30():
    h = 640
    g = loc_stillwater(W, h, 3830, time="dusk") + dim(h, .1)
    s, z = shot_two("kit", "moth", h, dict(eyes="wide", mouth="open", brow="worried"), dict(eyes="wide", mouth="open", brow="worried"), WL)
    return pt(h, g + s + vignette(W, h, .45), zone="top", at=[(4, 4, 38), (58, 4, 38)])


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = loc_wick_gears(W, h, 3831) + dim(h, .2)
    g += threads(300, h * .62, 10, 31, r0=420, col="#fff0b0", op=.8, w=4)
    g += rglow(300, h * .6, 260, "#fff0b0", .35)
    g += hd("cassius", 300, h - 255 * 1.2 + 60, 1.2, dict(eyes="closed", mouth="open", brow="worried"), WL, rot=8)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(30, 4, 66)])


# ---------------------------------------------------------------- P32
def p32():
    h = 560
    g = loc_wick_bridge(W, h, 3832) + dim(h, .25)
    from chapters.ch29 import tom
    g += tom(560, h * .86, .35)
    pl = [(120 + i * 90, h * .88 + (i % 2) * 14, .2) for i in range(5)]
    g += sil(pl, "#0a0614", 300) + sil([(x, y, s) for x, y, s in pl][:0] or [(300, h * .86, .2)], "#0a0614", 300)
    g += mist(0, h * .7, W, 200, n=6, color="#2a1a4a", op=.4, seed=32)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 60)])


# ---------------------------------------------------------------- P33
def p33():
    h = 720
    g = heart(h, 3833, 1.0) + crystal_floor(h, .86)
    g += halo(560, 120, 160, 6, .5, .8) + zen(560, 250, .26)
    g += fath(560, h * .78, .4)
    g += rglow(120, h * .5, 300, "#fff", .4)
    g += F("dorian", "dorian", 190, h * 1.02, .62, WL, dict(eyes="wide", mouth="open", brow="worried"))
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(50, 4, 44)])


# ---------------------------------------------------------------- P34
def p34():
    h = 620
    g = heart(h, 3834, .6) + dim(h, .35, "#0a0f2a")
    g += hd(FA, 220, 330, 1.5, FXS, NITE)
    g += hd("dorian", 680, 470, .5, dict(eyes="half", mouth="flat", brow="flat"), WL)
    g += P("M 330,400 Q 500,330 640,440", stroke="#ff5a3a", sw=14, op=.35, flt="blur6") + C(520, 360, 14, "#ff6a3a", flt="glow") + C(520, 360, 6, "#fff0d0")
    g += particles(240, 300, 400, 200, n=12, color="#ff9a6a", rmax=2.2, seed=34)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(30, 3, 66)])


# ---------------------------------------------------------------- P35
def p35():
    h = 700
    g = heart(h, 3835, .8) + dim(h, .1, "#3a0a00") + rglow(250, h * .4, 300, "#ff5a2a", .35)
    s, z = shot_close("dorian", h, dict(eyes="angry", mouth="shout", brow="angry", tears=True), WL, side=1)
    g += s + speed_lines(560, h * .45, W, h, n=40, r0=300, color="#ff9a6a", op=.3, seed=35)
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(3, 5, 42), (3, 40, 42)])


# ---------------------------------------------------------------- P36
def p36():
    h = 560
    g = heart(h, 3836, .5) + dim(h, .3) + crystal_floor(h, .85)
    g += hd("dorian", 400, h - 100, 1.5, dict(eyes="closed", mouth="open", brow="worried", tears=True), WL, rot=-9)
    g += particles(0, 0, W, h, n=18, color="#fff0b0", rmax=2.0, seed=36)
    return pt(h, g + vignette(W, h, .55), zone="top", at=[(5, 4, 60)])


# ---------------------------------------------------------------- P37
def p37():
    h = 700
    g = heart(h, 3837, .6) + dim(h, .35, "#0a0f2a")
    s, z = shot_hand(h, "open", x=330, y=h * .55, s=3.0, lit=NITE, skin="#12194a")
    g += s + rglow(330, h * .38, 160, "#ffd56b", .8) + C(330, h * .38, 22, "#fff6c8", flt="glow")
    g += speed_lines(330, h * .38, W, h, n=36, r0=70, color="#ffe9a8", op=.5, seed=37)
    return pt(h, g + vignette(W, h, .5), zone="right", at=[(56, 6, 40), (56, 26, 40), (56, 60, 40)])


# ---------------------------------------------------------------- P38
def p38():
    h = 460
    g = heart(h, 3838, .5) + dim(h, .4) + crystal_floor(h, .84)
    g += fath(130, h * .9, .42) + zen(670, h * .92, .38, dict(eyes="normal", mouth="flat", brow="soft")).replace("", "")
    g += halo(670, 40, 130, 6, .5, .7)
    g += flame(400, h * .62, 1.1)
    g += particles(250, 100, 300, 300, n=24, color="#ffd56b", rmax=2.6, seed=38)
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = heart(h, 3839, .5) + dim(h, .25)
    s, z = shot_close(SZ, h, dict(eyes="half", mouth="smirk", brow="flat"), WL, side=1)
    g += s + rglow(120, h * .7, 200, "#ffd56b", .3)
    return pt(h, g + vignette(W, h, .5), zone=z, at=[(3, 6, 42)])


# ---------------------------------------------------------------- P40
def p40():
    h = 700
    g = heart(h, 3840, .5) + dim(h, .45)
    g += flame(400, h * .75, 2.4)
    g += R(80, 60, 640, 330, "#06101c", rx=8, op=.5, stroke="#e8c060", sw=4, flt="glow")
    g += particles(0, 0, W, h, n=40, color="#ffd56b", rmax=2.8, seed=40)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(10, 10, 80)])


# ---------------------------------------------------------------- P41
def p41():
    h = 560
    g = heart(h, 3841, .4) + dim(h, .55, "#0a0614")
    g += column(650, 90, h * .96, 140, hs=.8, seed=41)
    g += rglow(300, 400, 300, "#fff0b0", .25)
    for i, w in enumerate((380, 300)):
        y = 400 + i * 46
        g += P(f"M 60,{y} q 30,-26 60,0 t 60,0 t 60,0 t 60,0 t 60,0 t 60,0 t 60,0", stroke="#fff0b0", sw=3, op=.35, flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(5, 6, 60), (5, 28, 60)])


# ---------------------------------------------------------------- P42
def p42():
    h = 640
    g = heart(h, 3842, .5) + dim(h, .3)
    g += hd(SZ, 560, h - 255 * 1.35 + 20, 1.35, dict(eyes="half", mouth="frown", brow="worried"), WL)
    g += cracks(540, 420, 4, 80, 42)
    g += rglow(100, 520, 200, "#ffd56b", .25)
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(3, 6, 36)])


# ---------------------------------------------------------------- P43
def p43():
    h = 560
    g = heart(h, 3843, .6) + dim(h, .3, "#0a0f2a")
    s, z = shot_close("miriam_crystal", h, dict(eyes="closed", mouth="flat"), WL, side=0)
    g += s + R(0, 0, W, h, "#bfe0ff", op=.1) + P("M 120,0 L 300,h".replace("h", str(h)), stroke="#fff", sw=2, op=.5)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P44
def p44():
    h = 520
    g = mood_bg("dusk", h, 3844) + rglow(400, h * .5, 300, "#ffd56b", .25)
    s, z = shot_hand(h, "fist", x=400, y=h * .5, s=3.0, lit=WL, skin="#f2eee8")
    g += s + cracks(400, h * .5, 6, 120, 44)
    return pt(h, g + vignette(W, h, .55))


# ---------------------------------------------------------------- P45
def p45():
    h = 700
    g = heart(h, 3845, .7) + dim(h, .3) + crystal_floor(h, .88)
    g += zen(280, h * .94, .62, dict(eyes="normal", mouth="flat", brow="soft"))
    g += halo(280, 80, 170, 7, 1.0, 1.0)
    for i in range(4):
        y = 140 + i * 90
        g += P(f"M 500,{y} q 25,-24 50,0 t 50,0 t 50,0 t 50,0", stroke="#ffd56b", sw=4, op=.85, flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="right", at=[(50, 4, 46), (46, 24, 50)][:2] + [(46, 24, 50)][:0])


# ---------------------------------------------------------------- P46
def p46():
    h = 520
    g = heart(h, 3846, .4) + dim(h, .35, "#0a0f2a")
    s, z = shot_bust(FA, h, FXS, NITE, side=1, s=1.3)
    return pt(h, g + s + stars(W, h, 18, 46) + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = heart(h, 3847, .6) + dim(h, .2)
    s, z = shot_two(SZ, FA, h, dict(eyes="half", mouth="smirk", brow="flat"), FXS, NITE)
    return pt(h, g + s + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P48
def p48():
    h = 600
    g = heart(h, 3848, .4) + dim(h, .4, "#0a0f2a")
    s, z = shot_close(FA, h, dict(eyes="normal", mouth="frown", brow="worried"), NITE, side=-1)
    g += s + stars(W, h, 20, 48)
    return pt(h, g + vignette(W, h, .5), zone="right", at=[(54, 22, 40), (54, 48, 40)])


# ---------------------------------------------------------------- P49
def p49():
    h = 480
    g = heart(h, 3849, .6) + dim(h, .35) + crystal_floor(h, .8)
    g += F("solenne", "solenne", 90, h * .96, .3, WL, dict(eyes="wide", mouth="flat", brow="worried"))
    g += hd("dorian", 330, h * .76, .4, dict(eyes="closed", mouth="frown", brow="worried", tears=True), WL)
    g += fath(520, h * .88, .34) + zen(680, h * .9, .33, dict(eyes="half", mouth="flat", brow="flat"))
    g += halo(680, 40, 110, 6, .3, .6)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P50
def p50():
    h = 700
    g = heart(h, 3850, .6) + dim(h, .3, "#0a0f2a") + crystal_floor(h, .9)
    s, z = shot_hero(FA, FA, h, FXS, NITE, x=250)
    g += s + ripples(250, h * .94, 4, 90, 45, "#cfe0ff", .4, 2, .12)
    return pt(h, g + vignette(W, h, .5), zone="right", at=[(52, 8, 44), (52, 24, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 640
    g = mood_bg("rain", h, 3851) + dim(h, .3)
    g += hd(SZ, 220, h - 255 * 1.2 + 40, 1.2, dict(eyes="wide", mouth="open", brow="worried"), WL)
    g += win(430, 60, 340, 120, "SEARCH", "#9ad0ff") + T(450, 132, "[SEARCHING... ASHGRAVE,", 22, "#9ad0ff") + T(450, 158, "SEVERIN — FAMILY...]", 22, "#9ad0ff")
    g += win(400, 250, 370, 130, "RECORD", "#ff7a6a") + T(420, 322, "[RECORD: SEALED BY OWNER.", 22, "#ff9a7a") + T(420, 348, "YEAR 1.]", 22, "#ff9a7a")
    g += halo(220, 80, 190, 7, 1.4, .9)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = heart(h, 3852, .4) + dim(h, .35)
    s, z = shot_close(SZ, h, dict(eyes="wide", mouth="shout", brow="worried", tears=True), WL, side=1)
    g += s + cracks(500, 470, 4, 90, 52)
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(3, 6, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 440
    g = mood_bg("dusk", h, 3853) + rglow(400, 200, 320, "#ffd56b", .2)
    s, z = shot_eyes(SZ, h, dict(eyes="wide", mouth="flat", brow="worried", tears=True), WL)
    return pt(h, g + s + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P54
def p54():
    h = 760
    g = heart(h, 3854, 1.0) + crystal_floor(h, .86) + rglow(400, 300, 500, "#fff", .5)
    g += hd(FA, 560, 400, 1.0, FX, NITE)
    cx, cy = 230, 300
    g += rglow(cx, cy, 110, "#ffd56b", .8) + E(cx, cy, 50, 50, "none", stroke="#e8c060", sw=12, flt="glow") + E(cx, cy, 30, 30, "none", stroke="#fff0b0", sw=3)
    g += P(f"M {cx + 70},{cy + 10} Q 340,{cy - 50} 440,{cy + 40}", stroke="#ffd56b", sw=3, op=.5, flt="glow")
    g += hd(SZ, 220, h - 40, 1.2, dict(eyes="closed", mouth="open", brow="worried"), WL, rot=-10)
    for a in (-1, 1):
        g += P(f"M {220 + a * 120},{h * .75:.0f} Q {220 + a * 260},{h * .55:.0f} {220 + a * 340},{h * .8:.0f}", stroke="#fff6e0", sw=18, op=.35, flt="glow")
    g += particles(0, 0, W, h, n=30, color="#fff6d8", rmax=2.4, seed=54)
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P55
def p55():
    h = 700
    g = heart(h, 3855, .6) + dim(h, .35, "#0a0f2a")
    s, z = shot_hand(h, "open", x=250, y=h * .6, s=3.0, lit=NITE, skin="#12194a")
    g += s
    kx, ky = 250, h * .42
    g += rglow(kx, ky, 90, "#d8c890", .5)
    g += P(f"M {kx - 36},{ky} C {kx - 36},{ky - 40} {kx + 4},{ky - 40} {kx + 4},{ky} C {kx + 4},{ky + 36} {kx - 40},{ky + 30} {kx - 22},{ky - 8} C {kx - 8},{ky - 30} {kx + 40},{ky - 20} {kx + 34},{ky + 14}", stroke="#a8a090", sw=12, flt="glow")
    g += P(f"M {kx - 36},{ky} C {kx - 36},{ky - 40} {kx + 4},{ky - 40} {kx + 4},{ky} C {kx + 4},{ky + 36} {kx - 40},{ky + 30} {kx - 22},{ky - 8} C {kx - 8},{ky - 30} {kx + 40},{ky - 20} {kx + 34},{ky + 14}", stroke="#e8c060", sw=3)
    return pt(h, g + vignette(W, h, .5), zone="right", at=[(52, 6, 42), (52, 28, 42), (52, 58, 42)])


# ---------------------------------------------------------------- P56
def p56():
    h = 760
    g = mood_bg("sepia", h, 3856) + rglow(400, 600, 600, "#ff8a2a", .45) + dim(h, .15, "#2a0a00")
    g += rain(W, h, n=140, color="#d8b080", op=.3, seed=56)
    g += sil([(250, h * .9, .72), (350, h * .9, .66)], "#1a0e08", 300)
    g += sil([(470, h * .9, .32)], "#1a0e08", 300)
    g += rglow(500, h * .74, 80, "#ffd08a", .9) + R(490, h * .72, 20, 28, "#ffe0a0", rx=3, flt="glow")
    g += R(0, h * .9, W, h * .1, "#1a0e08")
    g += vignette(W, h, .6)
    return pt(h, g, zone="top", at=[(4, 3, 62)])


# ---------------------------------------------------------------- P57
def p57():
    h = 760
    g = heart(h, 3857, .4) + dim(h, .3)
    s, z = shot_close(SZ, h, dict(eyes="closed", mouth="open", brow="worried", tears=True), WL, side=1)
    g += s + cracks(520, 560, 4, 100, 57)
    g += particles(380, 300, 300, 400, n=14, color="#fff6d8", rmax=2.4, seed=57)
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(3, 5, 44), (3, 24, 44), (3, 44, 44)])


# ---------------------------------------------------------------- P58
def p58():
    h = 1000
    g = heart(h, 3858, 1.0) + crystal_floor(h, .88) + rglow(400, 450, 560, "#fff", .45)
    g += column(660, 160, h * .9, 170, hs=.9, seed=58)
    g += P("M 640,160 L 670,300 L 630,420 L 668,560", stroke="#fff", sw=4, op=.9, flt="glow")
    g += fath(360, h * .86, .6)
    rnd = random.Random(58)
    for i in range(70):
        x, y = 360 + rnd.uniform(-60, 100), rnd.uniform(300, 760)
        g += C(x + (y - 300) * .15, y, rnd.uniform(1.5, 4), "#fff", op=rnd.uniform(.4, .9))
    g += hd("dorian", 130, h * .74, .42, dict(eyes="closed", mouth="frown", brow="worried", tears=True), WL)
    g += F("solenne", "solenne", 70, h * .9, .26, WL, dict(eyes="wide", mouth="flat", brow="worried"))
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(4, 2, 60), (4, 12, 60), (36, 84, 60)][:3])
