"""Chapter 39: Credits. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, FLAT, SOFT, WORRY, WIDE, HARD, GOLDC, VIO)
from chapters.ch34 import win, tallybar
from chapters.ch37 import heart, column, halo, inset, WL
from chapters.ch38 import fath, stars, NITE, FX
import random

JK = "jonah"
MK = "miriam"
GC = "#e8c060"
CR = dict(eyes="normal", mouth="sob", brow="worried", tears=True)
SM = dict(eyes="normal", mouth="smile", brow="soft")
TS = dict(eyes="normal", mouth="smile", brow="worried", tears=True)
DAWNL = dict(rim="#ffd0a0", shade="#3a2a4a", amb="#d8a0a0", amb_t=.12, key="#fff0e0")


def pt(*a, **k):
    return panel(*a, **k)


def mot(w, h, n, seed, col="#fff0b0", rmax=3.0, y0=0):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        g += C(rnd.uniform(0, w), rnd.uniform(y0, h), rnd.uniform(1, rmax), col, op=rnd.uniform(.4, .95), flt="glow")
    return g


def hb(h, seed, glow=1.0, dm=.25):
    """Heart background, dimmed."""
    return heart(h, seed, glow) + dim(h, dm, "#1a1228")


def knot(x, y, s=1.0):
    """The First Knot: a white-gold tangle of light."""
    g = rglow(x, y, 170 * s, "#fff0b0", .9)
    for i in range(5):
        rx, ry = (60 - i * 6) * s, (34 + i * 8) * s
        g += (f'<g transform="rotate({i * 36} {x} {y})">' + E(x, y, rx, ry, "none", stroke="#fff6d0" if i % 2 else GC, sw=4 * s, op=.9, flt="glow") + "</g>")
    g += C(x, y, 16 * s, "#ffffff", op=.95, flt="glow")
    return g


def sunrays(h, cx=400, cy=-80, n=9, col="#ffe6a0", op=.28):
    g = ""
    for i in range(n):
        a = -0.9 + i * (1.8 / (n - 1))
        x2 = cx + math.sin(a) * 1500
        y2 = cy + math.cos(a) * 1500
        g += P(f"M {cx - 14},{cy} L {cx + 14},{cy} L {x2 + 70},{y2} L {x2 - 70},{y2} Z", col, op=op * (.6 + .4 * (i % 2)), flt="blur6")
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 700
    g = hb(h, 3901, 1.0, .1) + R(0, h * .84, W, h * .16, "#6a5a70", op=.9)
    g += column(580, 120, h * .86, 150, hs=.7, seed=3)
    for i in range(7):
        x = 520 + i * 24
        g += P(f"M {x},{150 + i * 30} L {x + 20 - i * 6},{300 + i * 40} L {x - 14},{420 + i * 20}", stroke="#fffbe0", sw=4, op=.9, flt="glow")
    g += rglow(580, 380, 300, "#ffffff", .5)
    g += shadow(300, h * .87, 120) + fath(300, h * .87, .62)
    g += sil([(720, h * .86, .46)], "#2a2236")
    g += shadow(110, h * .9, 110)
    g += E(110, h * .9, 80, 18, "#9a8a7a", op=.9) + E(95, h * .88, 50, 14, "#b8a898", op=.8)
    g += hd("dorian", 120, h * .8, .6, dict(eyes="half", mouth="frown", brow="worried"), WL)
    g += E(110, h * .93, 95, 20, "#9a8a7a", op=.95)
    g += mot(W, h, 20, 11)
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P2
def p2():
    h = 560
    g = hb(h, 3902, 1.0, .25) + R(0, h * .86, W, h * .14, "#6a5a70", op=.9)
    g += rglow(400, 240, 380, "#fff0c0", .7)
    rnd = random.Random(2)
    for _ in range(30):
        x, y = rnd.uniform(200, 600), rnd.uniform(40, 460)
        g += P(f"M {x:.0f},{y:.0f} l {rnd.uniform(-16, 16):.0f},{-rnd.uniform(14, 34):.0f} l {rnd.uniform(8, 20):.0f},{rnd.uniform(6, 22):.0f} z", "#fff6d8", op=.7, flt="glow")
    g += mot(W, h, 40, 21, rmax=4)
    g += hd("miriam_crystal", 400, 300, 1.5, dict(eyes="closed", mouth="flat"), WL, rot=14)
    g += rglow(400, 300, 260, "#fff6d8", .3)
    return pt(h, g + vignette(W, h, .35), zone="top")


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = hb(h, 3903, .8, .3) + mot(W, h, 30, 31, rmax=3.5)
    g += hd(MK, 330, 450, 1.0, dict(eyes="closed", mouth="flat", brow="soft"), WL, rot=-62, body=False)
    g += hd(JK, 500, 290, 1.7, dict(eyes="half", mouth="tiny", brow="soft", look=(-2, 3)), WL)
    for x, y in ((470, 288), (540, 288)):
        g += C(x, y, 3, "#e8c060", op=.9, flt="glow")
    g += stars(W, h, 40, 7, rmax=2.2, op=.7)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = hb(h, 3904, .9, .35)
    s, z = shot_close(MK, h, dict(eyes="half", mouth="flat", brow="soft"), WL, side=0)
    g += s + mot(W, h, 24, 41, rmax=3)
    return pt(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = hb(h, 3905, .9, .3)
    s, z = shot_two(MK, JK, h, dict(eyes="wide", mouth="o", brow="soft", welling=True), dict(eyes="normal", mouth="tiny", brow="soft"), WL)
    g += s + mot(W, h, 20, 51)
    return pt(h, g + vignette(W, h, .4), zone=z, at=[(30, 70, 50)])


# ---------------------------------------------------------------- P6
def p6():
    h = 560
    g = hb(h, 3906, .8, .35)
    s, z = shot_close(JK, h, dict(eyes="wide", mouth="tiny", brow="worried", welling=True), WL, side=-1)
    g += s
    return pt(h, g + vignette(W, h, .5), zone=z, at=[(54, 40, 40)])


# ---------------------------------------------------------------- P7
def p7():
    h = 500
    g = hb(h, 3907, .8, .4) + rglow(400, 260, 300, "#fff0c0", .35)
    s, z = shot_hand(h, "open", x=330, y=240, s=3.0, lit=WL, skin="#ead8c8")
    g += s + mot(W, h, 18, 71)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P8
def p8():
    h = 760
    g = hb(h, 3908, .9, .3)
    s, z = shot_two(MK, JK, h, dict(eyes="closed", mouth="smile", brow="soft", tears=True), dict(eyes="half", mouth="flat", brow="worried"), WL)
    g += s + mot(W, h, 20, 81)
    return pt(h, g + vignette(W, h, .4), zone="top", at=[(3, 3, 46), (3, 17, 46), (52, 6, 44)])


# ---------------------------------------------------------------- P9
def p9():
    h = 600
    g = hb(h, 3909, .8, .45) + rglow(300, 300, 360, "#fff0b0", .5)
    s, z = shot_hand(h, "open", x=300, y=330, s=3.0, lit=WL, skin="#e0c8b8", ang=-10)
    g += s + knot(300, 270, 1.4) + mot(W, h, 24, 91, rmax=3)
    return pt(h, g + vignette(W, h, .45), zone="right", at=[(54, 12, 40)])


# ---------------------------------------------------------------- P10
def p10():
    h = 680
    g = hb(h, 3910, .8, .4)
    s, z = shot_bust(MK, h, dict(eyes="wide", mouth="tiny", brow="worried", welling=True, look=(2, 4)), WL, side=-1, s=1.55)
    g += s + knot(560, 520, .9)
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(4, 3, 46), (52, 3, 44)])


# ---------------------------------------------------------------- P11
def p11():
    h = 560
    g = hb(h, 3911, .8, .45) + rglow(400, 300, 380, "#fff0b0", .5)
    s, z = shot_hand(h, "open", x=400, y=300, s=3.2, lit=WL, skin="#ead8c8", ang=8)
    g += s + knot(400, 300, 1.1)
    for i in range(10):
        g += P(f"M {400 + i * 14 - 60},{300 - i * 6} Q {470 + i * 10},{200 + i * 12} {620},{120 + i * 18}", stroke="#fff6d0", sw=3, op=.6, flt="glow")
    return pt(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 700
    g = hb(h, 3912, .9, .35)
    s, z = shot_bust(MK, h, dict(eyes="normal", mouth="sob", brow="worried", tears=True), WL, side=-1, s=1.7)
    g += s + mot(W, h, 24, 121, rmax=3)
    return pt(h, g + vignette(W, h, .45), zone="right", at=[(52, 10, 44), (52, 38, 44)])


# ---------------------------------------------------------------- P13
def p13():
    h = 520
    g = hb(h, 3913, .8, .4)
    s, z = shot_eyes(JK, h, dict(eyes="normal", mouth="frown", brow="worried", welling=True), WL)
    g += s
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 600
    g = hb(h, 3914, .9, .35)
    g += hd(JK, 400, 330, 1.7, dict(eyes="half", mouth="frown", brow="worried", welling=True), WL)
    g += hd(MK, 400, 330, 1.7, dict(eyes="closed", mouth="smile", brow="soft", tears=True), WL, rot=0) if False else ""
    s, z = shot_two(JK, MK, h, dict(eyes="half", mouth="frown", brow="worried", welling=True), dict(eyes="closed", mouth="smile", brow="soft", tears=True), WL, swap=True)
    g = hb(h, 3914, .9, .35) + s
    return pt(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = hb(h, 3915, .6, .5)
    s, z = shot_close(JK, h, dict(eyes="normal", mouth="open", brow="worried", welling=True), WL, side=-1)
    g += s
    return pt(h, g + vignette(W, h, .5), zone=z, at=[(52, 30, 44)])


# ---------------------------------------------------------------- P16
def p16():
    h = 480
    g = hb(h, 3916, .5, .55) + R(0, 0, W, h, "#2a3a5a", op=.2)
    s, z = shot_hand(h, "fist", x=400, y=250, s=3.0, lit=WL, skin="#e0c8b8")
    g += s
    return pt(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P17
def p17():
    h = 560
    g = hb(h, 3917, .7, .45)
    s, z = shot_bust(MK, h, dict(eyes="normal", mouth="frown", brow="worried", tears=True, look=(-2, 0)), WL, side=1, s=1.6)
    g += s
    return pt(h, g + vignette(W, h, .45), zone=z)


# ---------------------------------------------------------------- P18
def p18():
    h = 520
    g = hb(h, 3918, .6, .5)
    s, z = shot_eyes(JK, h, dict(eyes="normal", mouth="frown", brow="worried", tears=True, look=(-2, 2)), WL)
    g += s
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P19
def p19():
    h = 600
    g = hb(h, 3919, .7, .4)
    s, z = shot_two(MK, JK, h, dict(eyes="closed", mouth="smile", brow="soft", tears=True), dict(eyes="half", mouth="open", brow="worried", tears=True), WL, swap=True)
    g += s
    return pt(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = hb(h, 3920, .5, .55)
    s, z = shot_close(JK, h, dict(eyes="closed", mouth="sob", brow="worried", tears=True), WL, side=1)
    g += s
    return pt(h, g + vignette(W, h, .55), zone=z, at=[(4, 30, 44)])


# ---------------------------------------------------------------- P21
def p21():
    h = 600
    g = hb(h, 3921, .8, .4)
    s, z = shot_close(MK, h, dict(eyes="closed", mouth="sob", brow="worried", tears=True), WL, side=1)
    g += s
    return pt(h, g + vignette(W, h, .5), zone=z, at=[(4, 30, 44)])


# ---------------------------------------------------------------- P22
def p22():
    h = 480
    g = hb(h, 3922, .6, .5)
    s, z = shot_hand(h, "open", x=300, y=h * .95, s=3.0, ang=180, lit=WL, skin="#ead8c8", sleeve="#4a5a3a")
    g += s + hd(JK, 640, 260, .9, dict(eyes="closed", mouth="frown", brow="worried", tears=True), WL)
    return pt(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P23
def p23():
    h = 520
    g = hb(h, 3923, .4, .6)
    s, z = shot_eyes(JK, h, dict(eyes="normal", mouth="tiny", brow="worried", welling=True, look=(0, 3)), WL)
    g += s
    return pt(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P24
def p24():
    h = 1150
    g = hb(h, 3924, 1.0, .25) + rglow(400, 500, 560, "#fff0c0", .35)
    g += hd(MK, 500, 640, 2.0, dict(eyes="closed", mouth="frown", brow="worried", tears=True), WL)
    g += hd(JK, 330, 440, 2.5, dict(eyes="closed", mouth="sob", brow="worried", tears=True), WL, rot=-8)
    g += mot(W, h, 50, 241, rmax=4)
    for x in (230, 300, 270):
        g += P(f"M {x},560 L {x - 6},{700}", stroke="#bfe6ff", sw=5, op=.8, flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(55, 6, 40), (4, 88, 60)])


# ---------------------------------------------------------------- P25
def p25():
    h = 760
    g = hb(h, 3925, .9, .3)
    g += hd(JK, 470, 470, 1.9, dict(eyes="closed", mouth="sob", brow="worried", tears=True), WL, rot=6)
    g += hd(MK, 280, 400, 1.7, dict(eyes="closed", mouth="smile", brow="worried", tears=True), WL, rot=-6)
    g += mot(W, h, 24, 251)
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(52, 4, 44), (4, 4, 40), (4, 15, 40)])


# ---------------------------------------------------------------- P26
def p26():
    h = 520
    g = hb(h, 3926, 1.0, .1) + R(0, h * .82, W, h * .18, "#6a5a70", op=.9)
    g += rglow(400, 380, 420, "#ffffff", .35)
    g += shadow(380, h * .9, 160)
    g += hd(MK, 440, 330, .9, dict(eyes="closed", mouth="frown", tears=True), WL)
    g += hd(JK, 340, 340, .95, dict(eyes="closed", mouth="sob", tears=True), WL, rot=8)
    g += sil([(700, h * .84, .55)], "#2a2236")
    g += hd("dorian", 120, h * .74, .5, dict(eyes="half", mouth="frown", brow="worried"), WL)
    g += E(120, h * .92, 90, 18, "#9a8a7a", op=.95)
    g += mot(W, h, 30, 261, rmax=3.5)
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P27
def p27():
    h = 680
    g = hb(h, 3927, .9, .35)
    s, z = shot_two(MK, JK, h, dict(eyes="normal", mouth="smile", brow="soft", welling=True), dict(eyes="half", mouth="frown", brow="worried", welling=True), WL)
    g += s + mot(W, h, 40, 271, rmax=3.5)
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(3, 3, 46), (52, 3, 44)])


# ---------------------------------------------------------------- P28
def p28():
    h = 480
    g = hb(h, 3928, .6, .45)
    s, z = shot_hand(h, "open", x=330, y=250, s=3.0, lit=WL, skin="#ead8c8")
    g += s + mot(W, h, 30, 281, rmax=3.5)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P29
def p29():
    h = 700
    g = hb(h, 3929, .8, .35)
    s, z = shot_bust(JK, h, dict(eyes="normal", mouth="frown", brow="worried", tears=True), WL, side=-1, s=1.6)
    g += s
    return pt(h, g + vignette(W, h, .45), zone="right", at=[(52, 40, 44), (52, 62, 44)])


# ---------------------------------------------------------------- P30
def p30():
    h = 680
    g = hb(h, 3930, .9, .3)
    s, z = shot_bust(MK, h, dict(eyes="normal", mouth="smile", brow="soft", tears=True), WL, side=-1, s=1.6)
    g += s + mot(W, h, 30, 301, rmax=3.5)
    return pt(h, g + vignette(W, h, .4), zone="right", at=[(52, 8, 44), (52, 34, 44)])


# ---------------------------------------------------------------- P31
def p31():
    h = 600
    g = hb(h, 3931, .8, .4)
    s, z = shot_two(JK, MK, h, dict(eyes="normal", mouth="frown", brow="worried", tears=True), dict(eyes="normal", mouth="smile", brow="soft", tears=True), WL, swap=True)
    g += s + mot(W, h, 30, 311, rmax=3.5)
    return pt(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P32
def p32():
    h = 620
    g = mood_bg("screen", h, 3932) + dim(h, .3)
    g += rglow(400, 250, 360, "#ffd56b", .45)
    s, z = shot_hand(h, "open", x=400, y=170, s=2.2, lit=WL, skin="#e0c8b8")
    g += s + C(400, 190, 40, "#ffd56b", op=.85, flt="glow") + halo(400, 120, 180, 6, .3, .8)
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(8, 40, 84)])


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = hb(h, 3933, .8, .4)
    s, z = shot_eyes(MK, h, dict(eyes="normal", mouth="smile", brow="soft", welling=True, look=(1, 0)), WL)
    g += s + mot(W, h, 20, 331)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = hb(h, 3934, .8, .45) + rglow(400, 300, 300, "#ffd56b", .5)
    g += win(180, 360, 440, 170, "", "#ffd56b") + T(400, 470, "[ YES ]", 64, "#ffe9a8", anchor="middle", flt="glow", font="VT323")
    s1, _ = shot_hand(h, "open", x=300, y=240, s=2.4, lit=WL, skin="#ead8c8", ang=-8)
    s2, _ = shot_hand(h, "open", x=510, y=240, s=2.4, lit=WL, skin="#e0c8b8", ang=8, side=-1)
    g += s1 + s2 + mot(W, h, 20, 341)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 44), (52, 4, 44)])


# ---------------------------------------------------------------- P35
def p35():
    h = 480
    g = hb(h, 3935, .8, .5) + rglow(400, 240, 260, "#fff0b0", .7)
    s, z = shot_hand(h, "relaxed", x=400, y=240, s=3.0, lit=WL, skin="#e0c8b8")
    g += s + shot_impact(h, 400, 260, "#fff0b0")[0]
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P36
def p36():
    h = 640
    g = hb(h, 3936, .8, .45)
    rnd = random.Random(36)
    for i in range(9):
        x = 100 + i * 75
        y = 80 + i * 40 - (i % 2) * 20
        g += E(x, y, 22, 17, GC, op=.9, flt="glow") + R(x + 18, y - 70, 4, 70, GC, op=.8)
        g += P(f"M {x},{y - 80} L {x},{y + 60}", stroke="#fff0b0", sw=2, op=.3, flt="blur6")
    g += mot(W, h, 50, 361, rmax=3)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P37
def p37():
    h = 560
    g = mood_bg("dusk", h, 3937) + dim(h, .35)
    for x, y, w, hh in ((100, 80, 220, 140), (480, 120, 240, 150), (260, 300, 280, 170)):
        g += win(x, y, w, hh, "", "#ffd56b")
    rnd = random.Random(37)
    for _ in range(90):
        x, y = rnd.uniform(60, 740), rnd.uniform(60, 500)
        g += R(x, y, rnd.uniform(4, 12), rnd.uniform(4, 10), "#fff0b0", op=rnd.uniform(.4, .95), flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P38
def p38():
    h = 700
    g = loc_wick_gate(W, h, 3938, .5) + R(0, 0, W, h, "#ffd9b0", op=.12)
    g += sunrays(h, 400, -60, 7, "#fff0d0", .18)
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_rooftops(W, h, 3939, 3, "#ffc890")
    g += R(0, 0, W, h, "#ffd0a0", op=.1) + sunrays(h, 400, -100, 7, "#ffe6a0", .15)
    g += sil([(120, h * .86, .32), (250, h * .8, .3), (520, h * .85, .34), (660, h * .82, .3)], "#1a1224")
    g += mot(W, h, 70, 391, "#fff6d0", 3)
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P40
def p40():
    h = 640
    g = loc_lanthorn(W, h, 3940)
    g += R(0, 0, W, h, "#ffe0b0", op=.14) + sunrays(h, 400, -60, 9, "#fff0b0", .35)
    g += rglow(400, 30, 400, "#fff6d0", .8)
    return pt(h, g + vignette(W, h, .35), zone="bottom")


# ---------------------------------------------------------------- P41
def p41():
    h = 640
    g = loc_weeping_vents(W, h, 3941)
    g += R(0, 0, W, h, "#ffe0b0", op=.12) + sunrays(h, 600, -60, 8, "#fff0b0", .3)
    return pt(h, g + vignette(W, h, .35), zone="bottom")


# ---------------------------------------------------------------- P42
def p42():
    h = 700
    g = loc_sewer_tunnel(W, h, 3942)
    g += sunrays(h, 400, -40, 5, "#fff0b0", .35) + rglow(400, 120, 300, "#fff6d0", .5)
    s, z = shot_two("june", "otto", h, dict(eyes="normal", mouth="smile", brow="soft"), dict(eyes="normal", mouth="smile", brow="soft"), DAWNL)
    g += s
    return pt(h, g + vignette(W, h, .4), zone="top", at=[(3, 3, 46), (52, 3, 44)])


def _vig(h, seed, key, expr, loc, side=-1, lit=DAWNL, sun=True):
    g = loc(W, h, seed)
    if sun:
        g += sunrays(h, 600, -60, 6, "#fff0b0", .25)
    s, z = shot_bust(key, h, expr, lit, side=side, s=1.5)
    return pt(h, g + s + vignette(W, h, .4), zone=z)


def p43():
    return _vig(560, 3943, "solenne", dict(eyes="normal", mouth="smile", brow="soft", welling=True), loc_lanternhall)


def p44():
    return _vig(520, 3944, "dorian", dict(eyes="half", mouth="smile", brow="soft"), loc_training_yard, side=1)


def p45():
    return _vig(560, 3945, "iona", dict(eyes="normal", mouth="smile", brow="soft"), loc_classroom)


def p46():
    h = 560
    g = loc_rooftops(W, h, 3946, 3, "#ffc890") + sunrays(h, 400, -60, 6, "#fff0b0", .25)
    g += hd("kit", 280, h - 300, 1.1, dict(eyes="normal", mouth="smile", brow="soft"), DAWNL)
    g += hd("moth", 540, h - 280, 1.0, dict(eyes="normal", mouth="smile", brow="soft"), DAWNL)
    return pt(h, g + vignette(W, h, .4), zone="top")


def p47():
    return _vig(520, 3947, "lily17", dict(eyes="normal", mouth="smile", brow="soft", welling=True), loc_bakery, side=1)


def p48():
    return _vig(560, 3948, "maren", dict(eyes="normal", mouth="smile", brow="soft"), loc_lanthorn_street, side=-1)


# ---------------------------------------------------------------- P49
def p49():
    h = 700
    g = hb(h, 3949, 1.0, .1) + rglow(400, 300, 420, "#ffffff", .4)
    s, z = shot_two(MK, JK, h, dict(eyes="normal", mouth="tiny", brow="soft", welling=True), dict(eyes="normal", mouth="frown", brow="worried", welling=True), WL)
    g += s
    rnd = random.Random(49)
    for _ in range(60):
        x = rnd.uniform(60, 440); y = rnd.uniform(100, 640)
        g += C(x, y - (x - 60) * .2, rnd.uniform(1.5, 4), "#fff0b0", op=.8, flt="glow")
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(3, 3, 50), (3, 18, 50)])


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = hb(h, 3950, .9, .35)
    s, z = shot_bust(JK, h, dict(eyes="closed", mouth="smile", brow="worried", tears=True), WL, side=-1, s=1.6)
    g += s + mot(W, h, 20, 501)
    return pt(h, g + vignette(W, h, .45), zone="right", at=[(52, 10, 44), (52, 34, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 480
    g = hb(h, 3951, .7, .45)
    s, z = shot_eyes(MK, h, dict(eyes="normal", mouth="smile", brow="soft", welling=True), WL)
    g += s + mot(W, h, 24, 511)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P52
def p52():
    h = 680
    g = hb(h, 3952, .9, .3)
    s, z = shot_close(MK, h, dict(eyes="closed", mouth="smile", brow="soft", tears=True), WL, side=1)
    g += s + mot(W, h, 40, 521, rmax=3.5)
    return pt(h, g + vignette(W, h, .45), zone=z, at=[(3, 8, 44), (3, 34, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 900
    g = hb(h, 3953, 1.0, .1) + rglow(400, 600, 500, "#fff6d0", .6)
    g += P(f"M 400,640 C 380,500 430,300 400,-20", stroke="#ffd56b", sw=10, op=.95, flt="glow")
    g += P(f"M 400,640 C 380,500 430,300 400,-20", stroke="#ffffff", sw=3, op=.95)
    g += hd(MK, 400, 700, 1.0, dict(eyes="closed", mouth="smile", brow="soft", tears=True), WL, body=False)
    g += rglow(400, 700, 220, "#ffffff", .6)
    g += mot(W, h, 60, 531, rmax=4)
    g += hd(JK, 400, 880, 1.1, dict(eyes="closed", mouth="frown", brow="worried", tears=True), WL, rot=0)
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(30, 4, 40), (3, 20, 50)])


# ---------------------------------------------------------------- P54
def p54():
    h = 640
    g = hb(h, 3954, .8, .35)
    s, z = shot_bust("june", h, dict(eyes="wide", mouth="open", brow="worried"), WL, side=-1, s=1.6)
    g += s + G(crumb(1.0), 560, 380, 1.0)
    return pt(h, g + vignette(W, h, .4), zone="top", at=[(30, 3, 66)])


# ---------------------------------------------------------------- P55
def p55():
    h = 760
    g = hb(h, 3955, .7, .45) + rglow(400, 380, 280, "#fff0b0", .35)
    s, z = shot_hand(h, "open", x=400, y=400, s=3.0, lit=WL, skin="#ead8c8")
    g += s + G(crumb(1.1), 400, 520, 1.0)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 44), (52, 12, 44), (4, 30, 44), (52, 46, 44)])


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = loc_pale(W, h, 3956) + R(0, 0, W, h, "#b89a60", op=.35)
    g += hd("wren_tunic", 400, 300, 1.8, dict(eyes="closed", mouth="sob", brow="worried", tears=True), GOLD)
    g += rglow(240, 520, 90, "#ffd56b", .7) + R(228, 490, 24, 50, "#cfe0ff", op=.7)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P57
def p57():
    h = 700
    g = hb(h, 3957, .8, .35)
    s, z = shot_two("june", JK, h, dict(eyes="closed", mouth="sob", brow="worried", tears=True), dict(eyes="normal", mouth="smile", brow="worried", tears=True), WL)
    g += s + hd("otto", 690, h - 160, .6, dict(eyes="closed", mouth="frown", brow="worried", tears=True), WL)
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(3, 3, 44), (52, 3, 44)])


# ---------------------------------------------------------------- P58
def p58():
    h = 760
    g = loc_wick_bridge(W, h, 3958)
    g += R(0, 0, W, h, "#ffe0b0", op=.12) + sunrays(h, 400, -60, 7, "#fff0b0", .25)
    g += G(reuse("tom39", (), lambda: __import__("cast.tomorrow", fromlist=["x"]).tomorrow(1)), 470, h * .86, .42)
    g += violet_threads(h) if False else ""
    for i in range(7):
        g += P(f"M 470,{h * .35:.0f} Q {500 + i * 30},{h * .2:.0f} {700 + i * 10},{40 + i * 20}", stroke="#b48cff", sw=3, op=.7, flt="glow")
    g += shadow(200, h * .9, 80) + fig(JK, JK, 200, h * .9, .42, dict(eyes="normal", mouth="flat", brow="soft"), rim="#ffe3a0", lit=WL)
    return pt(h, g + vignette(W, h, .4), zone="top", at=[(3, 3, 46), (3, 18, 46)])
