"""Chapter 40: Stillwater Runs Deep. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil)
import random

GL = dict(rim="#ffd8a0", shade="#3a3050", amb="#e0b090", amb_t=.14, key="#fff2dc")
SUN = dict(rim="#ffe6b0", shade="#4a4a6a", amb="#e8c8a0", amb_t=.1, key="#fffaf0")
SM = dict(eyes="normal", mouth="smile", brow="soft")
GR = dict(eyes="closed", mouth="open", brow="soft")
CRY = dict(eyes="half", mouth="sob", brow="worried", tears=True)
CALM = dict(eyes="normal", mouth="flat", brow="soft")
TEAR_SM = dict(eyes="closed", mouth="smile", brow="worried", tears=True)
GC = "#e8c060"


def pt(*a, **k):
    return panel(*a, **k)


def mot(w, h, n, seed, col="#fff0b0", rmax=2.6, y0=0):
    rnd = random.Random(seed)
    return "".join(C(rnd.uniform(0, w), rnd.uniform(y0, h), rnd.uniform(1, rmax), col, op=rnd.uniform(.4, .9), flt="glow") for _ in range(n))


def house(x, y, s=1, col="#b8a898", roof="#8a5a4a", seed=1):
    """A stone house with a tiled roof, base at (x, y)."""
    w, hh = 120 * s, 80 * s
    g = R(x - w / 2, y - hh, w, hh, col) + R(x - w / 2, y - hh, w * .12, hh, "#fff", op=.12)
    g += P(f"M {x - w / 2 - 8 * s},{y - hh} L {x},{y - hh - 56 * s} L {x + w / 2 + 8 * s},{y - hh} Z", roof)
    g += R(x - 12 * s, y - 40 * s, 24 * s, 40 * s, "#5a3a2a", rx=3 * s)
    for dx in (-40, 40):
        g += R(x + dx * s - 10 * s, y - 62 * s, 20 * s, 22 * s, "#ffe8a8", op=.9, stroke="#6a5a4a", sw=2 * s)
    return g


def greenhouse(x, y, s=1):
    """A glass sun-greenhouse with ribs and green plants inside."""
    w, hh = 170 * s, 90 * s
    g = P(f"M {x - w / 2},{y} L {x - w / 2},{y - hh * .5} Q {x},{y - hh * 1.6} {x + w / 2},{y - hh * .5} L {x + w / 2},{y} Z", "#d8f4ff", op=.5, stroke="#f4ffff", sw=2.5 * s)
    for k in range(-3, 4):
        g += P(f"M {x + k * w / 7},{y} Q {x + k * w / 9},{y - hh * 1.2} {x + k * w / 22},{y - hh * 1.5}", stroke="#f4ffff", sw=1.6 * s, op=.7)
    for k in range(7):
        g += E(x - w * .4 + k * w * .13, y - 10 * s, 11 * s, 16 * s, "#5aa84a", op=.9)
    g += P(f"M {x - w * .3},{y - hh * .9} L {x - w * .1},{y - hh * 1.1}", stroke="#fff", sw=3 * s, op=.7)
    return g


def dock(h, y0=None, col="#6a4a34"):
    """Wooden dock planks in perspective across the bottom of the panel."""
    y0 = y0 if y0 is not None else h * .8
    g = P(f"M 0,{y0} L {W},{y0} L {W},{h} L 0,{h} Z", col)
    for i in range(1, 9):
        y = y0 + (h - y0) * (i / 9) ** 1.5
        g += R(0, y, W, 2.5, "#2a1a10", op=.7)
    for x in range(-40, W, 130):
        g += R(x, y0, 3, h - y0, "#2a1a10", op=.35)
    g += R(0, y0, W, 5, "#a8825a", op=.7)
    return g


def lawn(h, y0, seed=1, col="#4a7a3a"):
    rnd = random.Random(seed)
    g = P(f"M 0,{y0} Q {W * .3},{y0 - 18} {W * .6},{y0 - 4} T {W},{y0 - 12} L {W},{h} L 0,{h} Z", col)
    for _ in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(y0, h)
        g += P(f"M {x:.0f},{y:.0f} l {rnd.uniform(-3, 3):.0f},-{rnd.uniform(8, 16):.0f}", stroke="#2e5a2e", sw=1.6, op=.8)
    return g


def cause(h, hy, tx):
    """A pale causeway road over the water to the far tower."""
    return P(f"M {tx - 5},{hy + 3} L {tx + 5},{hy + 3} L {W * .8},{h * .9} L {W * .7},{h * .9} Z", "#d8c8a8", op=.5) + \
        P(f"M {tx},{hy + 3} L {W * .74},{h * .9}", stroke="#8a7a60", sw=2, op=.6)


def lampost(x, y, s=1):
    return R(x - 2 * s, y - 70 * s, 4 * s, 70 * s, "#2a2a30") + C(x, y - 74 * s, 7 * s, "#ffe0a0", flt="glow")


# ---------------------------------------------------------------- P1
def p1():
    h = 480
    g = loc_clear_lake(W, h, seed=4001, time="sunset", horizon=.55)
    g += mot(W, h, 30, 11, rmax=2.2, y0=h * .5)
    return pt(h, g + vignette(W, h, .45), zone="top", at=[(30, 12, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 1200
    hy = h * .46
    g = loc_clear_lake(W, h, seed=4002, time="dawn", horizon=.46, reeds=False)
    g += cause(h, hy, 550)
    for i in range(6):
        t = i / 5
        g += lampost(550 + (W * .74 - 550) * t + 14, hy + 8 + (h * .9 - hy - 8) * t, .3 + t * .9)
    rnd = random.Random(2)
    for x, y, s in ((120, h * .79, 1.5), (300, h * .76, 1.0), (60, h * .86, 1.9)):
        g += house(x, y, s, seed=rnd.randint(1, 9))
    g += greenhouse(260, h * .93, 1.5)
    g += windmill(330, h * .72, 1.5, rot=20, col="#6a7a88")
    g += windmill(740, h * .8, 1.2, rot=60, col="#5a6a78")
    g += lawn(h, h * .93, 3, "#4a8a44")
    for i in range(34):
        rx = rnd.uniform(0, W)
        ry = h * rnd.uniform(.93, .99)
        g += P(f"M {rx:.0f},{ry:.0f} q {rnd.uniform(-6, 6):.0f},-{rnd.uniform(30, 60):.0f} {rnd.uniform(-10, 10):.0f},-{rnd.uniform(60, 110):.0f}", stroke="#2e6a38", sw=3)
    g += mot(W, h, 40, 21, rmax=2.4, y0=h * .1)
    return pt(h, g + vignette(W, h, .3), zone="top")


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = loc_lanthorn_street(W, h, seed=4003) + dim(h, .12, "#ffb070")
    # distant couple hugging and children laughing
    g += F("x_citizen_m", "x_citizen_m", 560, h * .67, .22, GL, SM) + F("x_citizen_f", "x_citizen_f", 600, h * .67, .22, GL, SM)
    g += F("x_child", "x_child", 130, h * .66, .2, GL, GR) + F("x_child", "x_child", 190, h * .67, .2, GL, GR, flip=True)
    # bench with the crying man and the stranger
    g += R(60, h * .86, 460, 16, "#4a3226") + R(70, h * .86 + 16, 14, 56, "#2a1c16") + R(500, h * .86 + 16, 14, 56, "#2a1c16")
    g += hd("x_citizen_m", 230, h * .6, .9, CRY, GL)
    g += hd("x_instructor", 410, h * .62, .85, dict(eyes="normal", mouth="flat", brow="soft"), GL, flip=True)
    g += R(330, h * .745, 56, 18, "#c8483a", rx=3) + T(358, h * .745 + 13, "FATHOMER", 14, "#fff0e0", font="VT323", anchor="middle")
    g += R(0, h * .88, W, h * .12, "#3a2c34", op=.8) + R(60, h * .86, 460, 16, "#4a3226")
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 520
    g = vgrad(W, h, [(0, "#2a2a3a"), (1, "#14121c")])
    g += R(60, 0, 680, h, "#8a8478") + R(60, 0, 680, h, "#000", op=.18)
    rnd = random.Random(4)
    for r in range(8):
        for c in range(9):
            g += R(60 + c * 76 + (r % 2) * 38, r * 66, 74, 64, "#a09a8c", stroke="#5a564c", sw=2, op=.45)
    g += R(240, 250, 320, 270, "#20141a") + P("M 240,250 Q 400,150 560,250", stroke="#c8c0b0", sw=26)
    g += R(160, 80, 480, 100, "#b0aa9a", rx=8, stroke="#5a564c", sw=4)
    g += T(400, 124, "LAW III:", 40, "#3a3226", font="serif", weight="bold", anchor="middle") + T(400, 164, "NO ONE CRIES ALONE.", 38, "#3a3226", font="serif", weight="bold", anchor="middle")
    for x in (190, 610):
        g += lampost(x, 440, 1.3) + rglow(x, 360, 120, "#ffd890", .45)
    g += P("M 70,520 Q 90,420 120,430 Q 100,470 130,520 Z", "#4a7a3a", op=.9)
    g += rglow(400, 360, 160, "#ffd890", .3)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P5
def p5():
    h = 680
    g = loc_clear_lake(W, h, seed=4005, time="day", horizon=.4, reeds=False) + lawn(h, h * .62, 5, "#4a7a3a")
    g += F("vesk", "vesk", 130, h * .84, .5, SUN, dict(eyes="normal", mouth="open", brow="soft"))
    g += sil([(300 + i * 60 + (i % 2) * 14, h * .82 + (i % 3) * 6, .42) for i in range(5)], "#2a3a4a")
    g += hd("x_student_f", 520, h * .74, .7, CRY, SUN) + hd("x_citizen_m", 640, h * .75, .75, dict(eyes="closed", mouth="flat", brow="soft"), SUN, flip=True)
    g += lawn(h, h * .91, 7, "#3a6a30")
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(38, 4, 50), (54, 22, 42), (54, 34, 42)])


# ---------------------------------------------------------------- P6
def p6():
    h = 560
    g = vgrad(W, h, [(0, "#4a5a7a"), (.6, "#8a9ab0"), (1, "#c8c0b0")])
    g += R(0, h * .5, W, h * .5, "#8a7a68") + house(560, h * .72, 2.6, "#a89a8a", "#7a4a40")
    g += R(130, h * .72, 300, 14, "#6a5a4a")
    g += E(250, 70, 190, 46, "#4a5260", op=.9, flt="blur14") + E(200, 90, 130, 36, "#5a6270", op=.9, flt="blur14")
    for k in range(18):
        x = 140 + k * 8
        g += P(f"M {x},{110 + (k % 3) * 8} l -4,34", stroke="#b8c8e0", sw=1.6, op=.55)
    g += P("M 360,0 L 520,0 L 380,240 L 330,240 Z", "#fff0b0", op=.35, flt="blur14") + rglow(430, 80, 160, "#ffe8a8", .5)
    g += hd("x_citizen_f", 250, h * .58, 1.0, dict(eyes="closed", mouth="frown", brow="worried"), SUN)
    g += hd("x_instructor", 370, h * .64, .85, CALM, SUN, flip=True)
    g += R(0, h * .84, W, h * .16, "#6a5a4a") + R(0, h * .84, W, 8, "#a89878")
    return pt(h, g + vignette(W, h, .35), zone="right")


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = loc_crown_chamber(W, h, seed=4007)
    g += sil([(60 + i * 62, h * .8 + (i % 2) * 14, .55) for i in range(13)], "#4a4a5a", )
    g += R(110, h * .66, 580, 30, "#f4f2ee", rx=6, stroke="#8a8a98", sw=2) + R(110, h * .66 + 30, 580, 70, "#d0d0da", op=.9)
    g += hd("solenne", 400, h * .42, 1.0, dict(eyes="closed", mouth="open", brow="soft"), COLD)
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(10, 4, 60)])


# ---------------------------------------------------------------- P8
def p8():
    h = 520
    g = loc_lanthorn(W, h, seed=4008, horizon=.66) + dim(h, .12, "#ffb070") + mot(W, h, 18, 8, rmax=2)
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = loc_archive_of_burdens(W, h, seed=4009, lit=.35)
    g += R(60, 40, 480, 70, "#2a2018", rx=6, stroke="#c8a860", sw=3, op=.95) + T(300, 90, "RETURNING OFFICE", 44, "#f0d890", font="serif", weight="bold", anchor="middle")
    g += R(220, h * .74, 360, 16, "#4a3426") + R(240, h * .74 + 16, 14, 60, "#2a1c16") + R(546, h * .74 + 16, 14, 60, "#2a1c16")
    for i in range(5):
        x = 260 + i * 70
        g += R(x - 14, h * .74 - 44, 28, 44, "#c8d8ff", rx=9, op=.3, stroke="#c8d8ff", sw=1.4) + E(x, h * .74 - 20, 6, 9, "#ffd870", flt="glow") + R(x - 10, h * .74 - 12, 20, 8, "#f4ead0", op=.9)
    g += F("cassius", "cassius", 640, h * .74, .4, GL, dict(eyes="normal", mouth="flat", brow="soft"))
    return pt(h, g + vignette(W, h, .35), zone="bottom")


# ---------------------------------------------------------------- P10
def p10():
    h = 700
    g = vgrad(W, h, [(0, "#8ab8e8"), (.6, "#e8e0c0"), (1, "#a8c890")])
    g += R(0, 0, 220, h * .7, "#a8a090") + R(580, 0, 220, h * .7, "#a8a090") + R(0, 0, 220, h, "#000", op=.08)
    for i in range(30):
        g += C((i * 97) % W, h * .62 + (i * 41) % 90, 7, ["#ff8aa0", "#ffd870", "#fff"][i % 3], op=.9)
    g += lawn(h, h * .72, 10, "#5a9a48")
    g += R(80, h * .86, 640, 22, "#6a4a30") + R(110, h * .86 + 22, 18, 80, "#3a2a1c")
    s, z = shot_two("imogen", "dorian_armor", h, dict(eyes="closed", mouth="open", brow="soft"), dict(eyes="normal", mouth="smile", brow="worried"), SUN, swap=False)
    g += s
    return pt(h, g + vignette(W, h, .3), zone="top")


# ---------------------------------------------------------------- P11
def p11():
    h = 700
    g = vgrad(W, h, [(0, "#3a2a2a"), (1, "#1a1216")])
    g += R(430, 60, 300, 280, "#ffd8a0", op=.55, stroke="#4a3426", sw=10, flt="blur6") + R(430, 60, 300, 280, "none", stroke="#4a3426", sw=10)
    g += R(0, h * .8, W, h * .2, "#5a3a26") + R(0, h * .8, W, 6, "#8a6444")
    g += R(480, h * .72, 90, 10, "#d8b078", rx=5) + E(530, h * .72, 50, 8, "#c89a58")
    s, z = shot_two("otto", "dorian", h, dict(eyes="normal", mouth="open", brow="soft"), dict(eyes="half", mouth="flat", brow="soft"), GL)
    return pt(h, g + s + vignette(W, h, .4), zone=z, at=[(4, 3, 44), (54, 14, 40), (4, 17, 44), (54, 29, 42)])


# ---------------------------------------------------------------- P12
def p12():
    h = 560
    g = vgrad(W, h, [(0, "#2a2040"), (1, "#14101e")])
    g += R(60, 30, 680, 360, "#241a30", stroke="#8a6a44", sw=14) + R(60, 30, 680, 360, "#ffd890", op=.12)
    rnd = random.Random(12)
    cols = ["#c84a3a", "#3a6ac8", "#e8c060"]
    for r in range(4):
        for c in range(8):
            x, y = 90 + c * 82, 70 + r * 78
            g += R(x, y, 70, 68, cols[(r + c) % 3], rx=3, stroke="#1a1014", sw=2)
            g += T(x + 35, y + 26, "THE HUSH", 15, "#fff0d0", font="serif", weight="bold", anchor="middle") + T(x + 35, y + 44, "AND I", 15, "#fff0d0", font="serif", weight="bold", anchor="middle")
    g += R(250, 6, 300, 44, "#e8c060", rx=6, stroke="#1a1014", sw=3) + T(400, 38, "BESTSELLER", 34, "#2a1a10", font="serif", weight="bold", anchor="middle")
    g += R(60, 392, 680, 20, "#5a3a26")
    g += sil([(60 + i * 56 + rnd.uniform(-8, 8), h + 10, .62 + (i % 3) * .06) for i in range(14)], "#0c0814")
    return pt(h, g + vignette(W, h, .4), zone="top", at=None)


# ---------------------------------------------------------------- P13
def p13():
    h = 640
    g = vgrad(W, h, [(0, "#3a2a24"), (1, "#1a1210")])
    g += R(450, 50, 330, 330, "#ffd8a0", op=.8) + R(450, 50, 330, 330, "none", stroke="#4a3426", sw=10)
    g += F("jonah", "jonah", 620, h * .55, .27, GL, dict(eyes="half", mouth="flat", brow="flat"))
    g += R(450, 50, 330, 330, "#9ac0e0", op=.12)
    g += R(0, h * .78, W, h * .22, "#4a2e1e") + R(40, h * .74, 400, 20, "#6a4a30")
    for i in range(4):
        g += R(80 + i * 60, h * .74 - 30 - i * 4, 46, 30 + i * 4, ["#c84a3a", "#3a6ac8", "#e8c060", "#c84a3a"][i])
    g += hd("x_citizen_f", 130, h * .62, .75, dict(eyes="wide", mouth="open", brow="soft"), GL)
    g += hd("otto", 320, h * .58, .95, dict(eyes="normal", mouth="smile", brow="soft"), GL)
    return pt(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = vgrad(W, h, [(0, "#2a2018"), (1, "#14100c")])
    g += R(80, 60, 640, 580, "#f2e8d0", rx=6, stroke="#8a7a5a", sw=4) + R(396, 60, 8, 580, "#cdbf9c")
    for i in range(3):
        g += R(120, 160 + i * 26, 240 - (i % 3) * 30, 6, "#8a7a62", op=.7)
    for i in range(2):
        g += R(430, 160 + i * 26, 240 - (i % 2) * 40, 6, "#8a7a62", op=.7)
    g += R(430, 226, 260, 2, "#6a5a42")
    g += T(430, 262, "*The Warden denies this.", 21, "#3a2e22", font="serif", italic=True)
    g += T(430, 294, "The Warden denies most things.", 21, "#3a2e22", font="serif", italic=True)
    g += T(430, 326, "See Appendix C.", 21, "#3a2e22", font="serif", italic=True)
    g += rglow(400, 380, 380, "#ffd890", .18)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 1100
    g = vgrad(W, h, [(0, "#5a6aa8"), (.5, "#f0b8a0"), (1, "#ffe8b0")]) + rglow(200, h * .5, 400, "#fff0c0", .6)
    g += greenhouse(210, h * .66, 3.2) + lawn(h, h * .78, 15, "#4a8a44")
    g += R(520, h * .5, 180, h * .5, "#9a8a78") + P(f"M 510,{h * .5} L 610,{h * .4} L 710,{h * .5} Z", "#7a4a40")
    for k in range(4):
        g += P(f"M 610,{h * .43} L {610 + 230 * math.cos(k * math.pi / 2 + .5):.0f},{h * .43 + 230 * math.sin(k * math.pi / 2 + .5):.0f}", stroke="#d8c8a0", sw=14)
    g += R(480, h * .58, 260, 14, "#8a6a44") + R(490, h * .58, 8, h * .42, "#6a4a30") + R(722, h * .58, 8, h * .42, "#6a4a30")
    g += P(f"M 490,{h * .58} L 730,{h * .9} M 730,{h * .58} L 490,{h * .9}", stroke="#6a4a30", sw=6)
    g += F("june", "june", 600, h * .58, .45, DAWN, dict(eyes="normal", mouth="open", brow="angry"))
    g += sil([(240 + i * 70, h * .9, .5) for i in range(5)], "#3a3a2a") + lawn(h, h * .95, 16, "#3a7a38")
    return pt(h, g + vignette(W, h, .3), zone="top", at=[(4, 3, 50), (4, 15, 56)])


# ---------------------------------------------------------------- P16
def p16():
    h = 640
    g = loc_clear_lake(W, h, seed=4016, time="day", horizon=.4, reeds=False) + lawn(h, h * .7, 16, "#4a7a3a")
    g += R(150, h * .38, 70, h * .42, "#9a948a", stroke="#5a564c", sw=3) + R(140, h * .34, 90, 24, "#aaa498") + lampost(185, h * .34, 1.1) + rglow(185, h * .26, 90, "#ffd890", .5)
    g += P(f"M 330,{h * .8} L 330,{h * .56}", stroke="#c8d0e0", sw=8) + P(f"M 308,{h * .6} L 352,{h * .6}", stroke="#c8d0e0", sw=8) + C(330, h * .54, 8, "#c8d0e0")
    g += windmill(600, h * .76, 2.4, rot=30, col="#8a7a6a") + R(540, h * .66, 120, 36, "#5a3a26", rx=3) + T(600, h * .66 + 16, "BRANNOCH'S MILL", 18, "#f0d890", font="serif", weight="bold", anchor="middle") + T(600, h * .66 + 31, "It's Quiet Here.", 14, "#f0d890", font="serif", italic=True, anchor="middle")
    g += lawn(h, h * .88, 17, "#3a6a30")
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(30, 4, 46)])


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_clear_lake(W, h, seed=4017, time="day", horizon=.36, reeds=False) + lawn(h, h * .55, 17, "#4a7a3a")
    g += R(350, h * .22, 100, h * .4, "#9a948a", stroke="#5a564c", sw=3) + R(338, h * .18, 124, 26, "#aaa498") + lampost(400, h * .18, 1.3) + rglow(400, h * .1, 110, "#ffd890", .5)
    g += sil([(60 + i * 62, h * .74 + (i % 2) * 8, .5) for i in range(13)], "#2a3040")
    g += repeat(back_head("dorian", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(130, h * .9, .8), (670, h * .9, .8)])
    g += repeat(back_head("otto", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(290, h * .86, .72), (520, h * .86, .72)])
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = vgrad(W, h, [(0, "#6aa0e0"), (.6, "#d8e4f0"), (1, "#a8c890")]) + lawn(h, h * .5, 18, "#6aa456")
    g += loc_clear_lake(W, h * .5, seed=4018, time="day", horizon=.9, reeds=False, town=False, tower=False)[:0]
    g += R(480, h * .46, 110, 130, "#8a8a92", rx=40, stroke="#5a5a62", sw=3) + T(535, h * .46 + 56, "TOBIN", 20, "#3a3a42", font="serif", weight="bold", anchor="middle") + T(535, h * .46 + 80, "ADAIR", 20, "#3a3a42", font="serif", weight="bold", anchor="middle")
    g += R(480, h * .46 + 120, 110, 10, "#5a7a4a")
    g += hd("maren", 280, h * .6, 1.1, dict(eyes="closed", mouth="open", brow="soft"), SUN)
    g += lawn(h, h * .86, 19, "#4a8a3e") + P(f"M 390,{h * .9} L 450,{h * .9} L 470,{h * .86} L 370,{h * .86} Z", "#f4f0e0", stroke="#8a8a80", sw=2)
    return pt(h, g + vignette(W, h, .3), zone="top", at=[(52, 5, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 700
    g = vgrad(W, h, [(0, "#e8a878"), (.6, "#a87a6a"), (1, "#3a4a38")]) + lawn(h, h * .45, 20, "#5a7a44")
    g += R(500, h * .3, 100, 130, "#8a8a92", rx=40, op=.7)
    s, z = shot_two("maren", "jonah", h, dict(eyes="half", mouth="smile", brow="soft"), dict(eyes="normal", mouth="tiny", brow="soft"), GL)
    g += s + E(300, h * .93, 36, 16, "#d8a058", stroke="#8a5a28", sw=2)
    return pt(h, g + vignette(W, h, .35), zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = loc_clear_lake(W, h, seed=4020, time="day", horizon=.36, reeds=False) + R(0, h * .5, W, h * .5, "#b8a888")
    for i in range(10):
        g += R(0, h * .55 + i * i * 1.4, W, 2, "#8a7a5a", op=.5)
    g += house(80, h * .52, 1.6) + house(730, h * .52, 1.6, "#a89a8a")
    g += sil([(300 + (i % 4) * 60, h * .74 + (i // 4) * 26, .38 + (i // 4) * .06) for i in range(8)], "#2a2a3a")
    g += F("kit", "kit", 150, h * .92, .5, SUN, dict(eyes="normal", mouth="open", brow="angry"))
    g += F("moth", "moth", 660, h * .94, .42, SUN, dict(eyes="normal", mouth="smile", brow="soft"))
    return pt(h, g + vignette(W, h, .3), zone="top", at=[(30, 3, 46), (30, 20, 46)])


def hands_up(places, lit=None, ang=0, pose="open"):
    from cast import kit
    L = kit.norm_lit(lit)
    g = ""
    for x, y, s, skin in places:
        sk = kit.skin_tones(skin, L)
        inner = _ck.reuse("h40", (skin, pose, ang, lit), lambda: kit.hand(0, 0, pose=pose, side=1, s=1, ang=ang, col=skin, sk=sk, L=L, glove=False, arm=1600, sleeve="#2a2d3d"))
        g += G(inner, x, y, s)
    return g


def crowd_back(h, y, n, seed, hh=.5, x0=20, x1=780, col="#1e2432"):
    rnd = random.Random(seed)
    return sil([(x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-8, 8), y + (i % 3) * 14, hh + (i % 3) * .05) for i in range(n)], col)


# ---------------------------------------------------------------- P21
def p21():
    h = 1000
    g = loc_clear_lake(W, h, seed=4021, time="day", horizon=.28, reeds=False) + R(0, h * .36, W, h * .64, "#b8a070")
    for i in range(8):
        g += P(f"M {i * 120 - 20},{h * .3} Q {i * 120 + 40},{h * .34} {i * 120 + 100},{h * .3}", stroke="#c84a3a" if i % 2 else "#e8c060", sw=3)
    g += sil([(20 + i * 52, h * .5 + (i % 4) * 22, .4) for i in range(15)], "#2a2a3a") + dim(h, .0)
    g += R(60, h * .62, 680, 24, "#6a4a30") + R(80, h * .62 + 24, 14, 100, "#3a2a1c") + R(706, h * .62 + 24, 14, 100, "#3a2a1c")
    for x in (190, 330, 470, 610):
        g += E(x, h * .62, 62, 18, "#7a7a82") + R(x - 62, h * .62 - 70, 124, 70, "#9a9aa2") + E(x, h * .62 - 70, 62, 16, "#3a2a20") + E(x, h * .62 - 74, 52, 12, "#c88a3a", op=.8)
        g += P(f"M {x - 20},{h * .62 - 90} q 10,-30 0,-50 M {x + 10},{h * .62 - 92} q 10,-24 0,-44", stroke="#fff", sw=5, op=.4, flt="blur6")
    g += F("mags", "mags", 400, h * .63, .62, SUN, dict(eyes="normal", mouth="open", brow="soft"))
    for x, y, s in ((140, h * .86, 1), (320, h * .9, 1.1), (560, h * .88, 1.0)):
        g += E(x, y, 60 * s, 52 * s, "#6a3a2a") + E(x, y - 8 * s, 52 * s, 36 * s, "#d8b078") + E(x, y - 40 * s, 40 * s, 10 * s, "#e8c898", op=.8)
    g += F("x_citizen_f", "x_citizen_f", 680, h * .78, .34, SUN, SM) + F("x_citizen_m", "x_citizen_m", 90, h * .8, .34, SUN, SM)
    g += lawn(h, h * .96, 21, "#4a8a3e")
    return pt(h, g + vignette(W, h, .3), zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = loc_clear_lake(W, h, seed=4022, time="day", horizon=.38, reeds=False) + lawn(h, h * .52, 22, "#4a7a3a")
    g += F("vesk", "vesk", 560, h * .66, .42, SUN, dict(eyes="normal", mouth="smirk", brow="sharp"))
    g += crowd_back(h, h * .82, 11, 22, .55)
    g += crowd_back(h, h * .94, 9, 23, .75, 40, 760, "#161a26")
    return pt(h, g + vignette(W, h, .3), zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = vgrad(W, h, [(0, "#6a8ad0"), (.6, "#f0c8a0"), (1, "#5a6a48")]) + lawn(h, h * .8, 23, "#4a7a3a")
    rnd = random.Random(23)
    skins = ["#e9c7a8", "#c89874", "#8a5a3c", "#f0d4b8", "#a87850"]
    pl = [(60 + i * 62 + rnd.uniform(-14, 14), h * rnd.uniform(.5, .98), rnd.uniform(1.1, 1.8), skins[i % 5]) for i in range(12)]
    pl.sort(key=lambda p: p[1])
    g += hands_up(pl, SUN, ang=0)
    return pt(h, g + vignette(W, h, .3), zone="top")


# ---------------------------------------------------------------- P24
def p24():
    h = 520
    g = loc_clear_lake(W, h, seed=4024, time="day", horizon=.36, reeds=False) + lawn(h, h * .5, 24, "#4a7a3a")
    g += crowd_back(h, h * .82, 16, 24, .5) + crowd_back(h, h * .94, 10, 25, .7, 40, 760, "#161a26")
    g += F("jonah", "jonah", 400, h * .72, .34, SUN, dict(eyes="normal", mouth="flat", brow="flat"))
    return pt(h, g + vignette(W, h, .35), zone="top")


# ---------------------------------------------------------------- P25
def p25():
    h = 460
    s, z = shot_eyes("jonah", h, dict(eyes="normal", mouth="flat", brow="flat", look=(2, 1)), SUN)
    return pt(h, vgrad(W, h, [(0, "#8ab0e0"), (1, "#e8d0b0")]) + s + vignette(W, h, .3), zone=z)


# ---------------------------------------------------------------- P26
def p26():
    h = 700
    g = loc_clear_lake(W, h, seed=4026, time="day", horizon=.3, reeds=False) + dim(h, .15, "#203050")
    s, z = shot_bust("jonah", h, dict(eyes="half", mouth="flat", brow="soft"), SUN, side=-1, s=1.45)
    return pt(h, g + s + vignette(W, h, .35), zone="left", at=[(4, 4, 40), (4, 22, 40), (54, 40, 38)])


# ---------------------------------------------------------------- P27
def p27():
    h = 480
    g = loc_clear_lake(W, h, seed=4027, time="day", horizon=.2, reeds=False, town=False)
    for k, r in enumerate((30, 70, 120, 180)):
        g += E(400, h * .66, r * 1.6, r * .4, "none", stroke="#fff", sw=2, op=.6 - k * .12)
    g += mot(W, h, 20, 27, rmax=2)
    return pt(h, g + vignette(W, h, .3), zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = loc_clear_lake(W, h, seed=4028, time="day", horizon=.3, reeds=False) + dim(h, .15, "#203050")
    s, z = shot_two("june", "jonah", h, dict(eyes="closed", mouth="smile", brow="soft"), dict(eyes="normal", mouth="flat", brow="soft"), SUN)
    return pt(h, g + s + vignette(W, h, .3), zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = loc_clear_lake(W, h, seed=4029, time="day", horizon=.4, reeds=False) + lawn(h, h * .58, 29, "#4a7a3a")
    g += crowd_back(h, h * .7, 14, 29, .38, 20, 780)
    s, z = shot_back("jonah", h, rim="#ffe6b0", x=300, s=1.5, cloth="#4a4a5a")
    return pt(h, g + s + vignette(W, h, .3), zone="right", at=[(54, 6, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 520
    g = loc_clear_lake(W, h, seed=4030, time="day", horizon=.3, reeds=False) + dim(h, .2, "#203050")
    for key, x, y, sc in (("otto", 140, h * .62, .8), ("solenne", 330, h * .6, .85), ("june", 520, h * .62, .8), ("dorian", 690, h * .64, .75)):
        g += hd(key, x, y, sc, dict(eyes="wide", mouth="o", brow="soft"), SUN)
    return pt(h, g + vignette(W, h, .3), zone="top")


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = loc_clear_lake(W, h, seed=4031, time="day", horizon=.3, reeds=False) + dim(h, .1, "#ffd090")
    s, z = shot_close("jonah", h, dict(eyes="normal", mouth="smile", brow="soft"), SUN, side=-1)
    return pt(h, g + s + vignette(W, h, .35), zone=z)


def petals(w, h, n, seed):
    rnd = random.Random(seed)
    return "".join(E(rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(3, 6), 2.4, rnd.choice(["#ff9ab0", "#ffe080", "#fff"]), op=.85, rot=rnd.uniform(0, 180)) for _ in range(n))


def duskdock(h, seed, time="sunset", hz=.4, dy=.8):
    return loc_clear_lake(W, h, seed=seed, time=time, horizon=hz, reeds=False) + dock(h, h * dy)


# ---------------------------------------------------------------- P32
def p32():
    h = 640
    g = loc_clear_lake(W, h, seed=4032, time="day", horizon=.4, reeds=False) + lawn(h, h * .55, 32, "#4a7a3a")
    rnd = random.Random(32)
    g += hands_up([(40 + i * 58 + rnd.uniform(-10, 10), h * rnd.uniform(.5, .62), rnd.uniform(.9, 1.2), ["#e9c7a8", "#c89874", "#8a5a3c"][i % 3]) for i in range(14)], SUN)
    g += hd("otto", 190, h * .78, .85, dict(eyes="normal", mouth="open", brow="soft"), SUN)
    g += hd("june", 600, h * .8, .85, TEAR_SM, SUN, flip=True)
    g += petals(W, h, 40, 32)
    return pt(h, g + vignette(W, h, .3), zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P33
def p33():
    h = 520
    g = loc_clear_lake(W, h, seed=4033, time="day", horizon=.36, reeds=False) + lawn(h, h * .5, 33, "#4a7a3a")
    g += crowd_back(h, h * .84, 14, 33, .5) + petals(W, h, 50, 33)
    g += F("jonah", "jonah", 400, h * .74, .34, SUN, SM)
    return pt(h, g + vignette(W, h, .3), zone="top")


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = loc_clear_lake(W, h, seed=4034, time="day", horizon=.4, reeds=False) + lawn(h, h * .6, 34, "#4a7a3a")
    g += R(90, h * .38, 14, h * .5, "#5a3a26") + R(380, h * .38, 14, h * .5, "#5a3a26")
    g += R(70, h * .34, 340, 130, "#8a6a44", rx=6, stroke="#4a3220", sw=4) + T(240, h * .34 + 58, "LAKE", 52, "#3a2412", font="serif", weight="bold", anchor="middle") + T(240, h * .34 + 112, "JONAH", 52, "#3a2412", font="serif", weight="bold", anchor="middle")
    g += F("vesk", "vesk", 560, h * .88, .5, SUN, dict(eyes="normal", mouth="smirk", brow="soft"))
    g += lawn(h, h * .94, 35, "#3a6a30")
    g += hd("otto", 690, h * .3, .0001, None, SUN) if False else ""
    return pt(h, g + vignette(W, h, .3), zone="top", at=[(4, 4, 50)])


# ---------------------------------------------------------------- P35
def p35():
    h = 520
    g = duskdock(h, 4035, "sunset", .42, .78) + mot(W, h, 20, 35, rmax=2, y0=h * .3)
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(25, 66, 50)])


# ---------------------------------------------------------------- P36
def p36():
    h = 700
    g = duskdock(h, 4036, "sunset", .42, .86)
    s, z = shot_back("jonah", h, rim="#ffd8a0", x=300, s=1.5, cloth="#4a4a5a")
    return pt(h, g + s + dock(h, h * .9) + vignette(W, h, .35), zone="right", at=[(52, 5, 44), (52, 26, 44)])


# ---------------------------------------------------------------- P37
def p37():
    h = 640
    g = duskdock(h, 4037, "sunset", .4, .8)
    g += hd("jonah", 120, h * .66, .62, CALM, GL)
    for key, x, y in (("solenne", 240, .66), ("june", 350, .66), ("otto", 460, .67), ("dorian", 570, .66), ("vesk", 680, .65)):
        g += hd(key, x, h * y, .55, dict(eyes="normal", mouth="smile", brow="soft"), GL)
    g += dock(h, h * .88) + R(0, h * .88, W, 8, "#a8825a")
    return pt(h, g + vignette(W, h, .35), zone="top")


# ---------------------------------------------------------------- P38
def p38():
    h = 520
    g = duskdock(h, 4038, "sunset", .4, .85)
    s, z = shot_bust("jonah", h, dict(eyes="normal", mouth="o", brow="soft", look=(3, 0)), GL, side=0, s=1.3)
    return pt(h, g + s + vignette(W, h, .35), zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 700
    g = duskdock(h, 4039, "sunset", .35, .85)
    s, z = shot_two("otto", "jonah", h, dict(eyes="normal", mouth="smile", brow="worried"), dict(eyes="half", mouth="flat", brow="soft"), GL)
    return pt(h, g + s + vignette(W, h, .35), zone="top", at=[(4, 3, 40), (56, 6, 40), (4, 20, 44)])


# ---------------------------------------------------------------- P40
def p40():
    h = 700
    g = duskdock(h, 4040, "sunset", .35, .9)
    g += hd("jonah", 270, h * .6, 1.5, dict(eyes="normal", mouth="open", brow="soft"), GL)
    g += hands_up([(560, h * .72, 2.0, "#e9d8c8"), (680, h * .62, 1.6, "#e9d8c8")], GL, ang=20)
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(48, 4, 48), (48, 22, 48)])


# ---------------------------------------------------------------- P41
def p41():
    h = 700
    g = duskdock(h, 4041, "sunset", .35, .86)
    g += hd("jonah", 400, h * .6, 1.2, dict(eyes="normal", mouth="smile", brow="soft"), GL)
    for key, x, y, fl in (("june", 130, .7, False), ("otto", 690, .7, True), ("dorian", 260, .78, False), ("kit", 560, .8, True)):
        g += hd(key, x, h * y, .7, GR, GL, flip=fl)
    g += dock(h, h * .92)
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(30, 3, 50), (30, 18, 50)])


# ---------------------------------------------------------------- P42
def p42():
    h = 520
    g = vgrad(W, h, [(0, "#e8d0a8"), (1, "#a8845a")]) + R(0, 0, W, 70, "#c8b088")
    g += E(400, 150, 90, 24, "#f4f0e8", stroke="#9a9a98", sw=4) + E(400, 144, 30, 8, "#6a6a6a") + C(400, 144, 6, "#ff4a3a", flt="glow")
    rnd = random.Random(42)
    for k in range(5):
        g += P(f"M {330 + k * 35},{190} q {rnd.uniform(-40, 40):.0f},-60 {rnd.uniform(-50, 50):.0f},-130 q {rnd.uniform(-50, 50):.0f},-60 {rnd.uniform(-40, 40):.0f},-130", stroke="#6a6a70", sw=26, op=.28, flt="blur14")
    g += R(250, 400, 300, 120, "#6a4a30") + E(400, 400, 100, 26, "#2a2a2a") + E(400, 396, 100, 26, "#4a3a2a")
    g += P("M 320,372 L 380,330 L 440,330 L 480,372 Z", "#3a2a1a")
    g += rglow(400, 300, 300, "#ffd890", .3)
    return pt(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = duskdock(h, 4043, "sunset", .3, .9) + dim(h, .12, "#ffb070")
    s, z = shot_close("jonah", h, TEAR_SM, GL, side=-1)
    return pt(h, g + s + vignette(W, h, .4), zone=z)


# ---------------------------------------------------------------- P44
def p44():
    h = 700
    g = duskdock(h, 4044, "sunset", .3, .9)
    g += hd("dorian", 560, h * .52, .8, dict(eyes="normal", mouth="smile", brow="soft"), GL)
    g += hd("jonah", 400, h * .62, 1.1, TEAR_SM, GL)
    g += hd("june", 215, h * .66, .9, dict(eyes="closed", mouth="smile", brow="soft"), GL, rot=-8)
    g += hd("moth", 625, h * .76, .8, dict(eyes="closed", mouth="smile", brow="soft"), GL, rot=8, flip=True)
    g += hd("otto", 90, h * .82, .75, CRY, GL)
    g += dock(h, h * .95)
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(30, 3, 50)])


# ---------------------------------------------------------------- P45
def p45():
    h = 640
    g = duskdock(h, 4045, "sunset", .3, .9) + dim(h, .1, "#ffb070")
    s, z = shot_close("jonah", h, dict(eyes="closed", mouth="open", brow="worried", tears=True), GL, side=1)
    return pt(h, g + s + vignette(W, h, .4), zone=z)


# ---------------------------------------------------------------- P46
def p46():
    h = 440
    g = duskdock(h, 4046, "sunset", .3, .9)
    s, z = shot_two("solenne", "jonah", h, dict(eyes="half", mouth="tiny", brow="soft"), dict(eyes="half", mouth="flat", brow="soft"), GL)
    return pt(h, g + s + vignette(W, h, .4), zone=z, at=[(4, 4, 18)])


# ---------------------------------------------------------------- P47
def p47():
    h = 640
    g = duskdock(h, 4047, "sunset", .3, .9) + rglow(300, h * .4, 300, "#ffd890", .25)
    s, z = shot_bust("jonah", h, dict(eyes="closed", mouth="smile", brow="soft", blush=True), GL, side=-1, s=1.55)
    return pt(h, g + s + vignette(W, h, .35), zone="right", at=[(54, 8, 38)])


# ---------------------------------------------------------------- P48
def p48():
    h = 500
    g = vgrad(W, h, [(0, "#3a3a6a"), (.5, "#c8809a"), (1, "#6a4a34")]) + dock(h, h * .35, "#7a5a3c") + rglow(400, h * .5, 300, "#ffc890", .3)
    g += hands_up([(330, h * .33, 2.4, "#f0e0d8"), (400, h * .37, 2.4, "#e4c8b0")], GL, ang=0, pose="relaxed")
    return pt(h, g + vignette(W, h, .4), zone="top", at=[(4, 4, 50), (4, 22, 50)])


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = loc_clear_lake(W, h, seed=4049, time="sunset", horizon=.45, reeds=False)
    g += E(400, h * .45, 90, 70, "#fff0c0", flt="glow2") + R(0, h * .45, W, h * .6, "#000", op=0)
    for k, r in enumerate((40, 90, 150)):
        g += E(400, h * .62, r * 1.6, r * .3, "none", stroke="#fff0c0", sw=2, op=.5 - k * .12)
    g += note_glyph(300, h * .3, 1.4) + note_glyph(520, h * .24, 1.1)
    g += dock(h, h * .85)
    g += repeat(back_head("dorian", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(210, h * .94, .5), (590, h * .94, .5)])
    g += repeat(back_head("june", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(310, h * .95, .5)])
    g += repeat(back_head("otto", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(490, h * .95, .5)])
    g += repeat(back_head("jonah", rim="#ffd8a0", body=True, cloth="#4a4a5a"), [(400, h * .96, .52)])
    return pt(h, g + vignette(W, h, .35), zone="top")


# ---------------------------------------------------------------- P50
def p50():
    h = 460
    g = loc_clear_lake(W, h, seed=4050, time="sunset", horizon=.45, reeds=False, town=False)
    g += R(330, 60, 140, 110, "#fff8d8", rx=4, op=.35, flt="glow2") + R(332, 62, 136, 106, "none", stroke="#fff8d8", sw=4, op=.6)
    g += P("M 378,150 L 378,100 M 422,150 L 422,100 M 372,100 L 428,100 M 380,90 Q 400,60 420,90 M 400,94 L 400,108", stroke="#6a5a48", sw=2.4, op=.7)
    g += dock(h, h * .88) + repeat(back_head("jonah", rim="#ffd8a0", body=True, cloth="#4a4a5a"), [(400, h * .98, .42)])
    return pt(h, g + vignette(W, h, .4), zone="bottom")


# ---------------------------------------------------------------- P51
def p51():
    h = 480
    g = vgrad(W, h, [(0, "#c8a070"), (1, "#6a4a34")]) + rglow(400, 40, 380, "#fff0c0", .5)
    s, z = shot_eyes("jonah", h, dict(eyes="wide", mouth="tiny", brow="soft", welling=True), GL)
    return pt(h, g + s + vignette(W, h, .35), zone=z)


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = duskdock(h, 4052, "sunset", .3, .9) + rglow(500, h * .2, 320, "#fff0b0", .45)
    s, z = shot_close("jonah", h, TEAR_SM, GL, side=-1, tilt=-4)
    return pt(h, g + s + vignette(W, h, .4), zone=z)


# ---------------------------------------------------------------- P53
def p53():
    h = 560
    g = loc_clear_lake(W, h, seed=4053, time="sunset", horizon=.2, reeds=False, town=False, tower=False)
    for k, r in enumerate((20, 50, 90, 140)):
        g += E(400, h * .72, r * 1.8, r * .38, "none", stroke="#ffe8a0", sw=2, op=.6 - k * .13)
    g += P(f"M 330,{h * .2} Q 420,{h * .3} 380,{h * .5} T 400,{h * .7}", stroke="#ffe8a0", sw=2, op=.35, flt="blur6")
    g += C(400, h * .68, 9, "#fff0a0", flt="glow2") + mot(W, h, 12, 53, rmax=1.8, y0=h * .3)
    return pt(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P54
def p54():
    h = 1200
    hy = h * .46
    g = loc_clear_lake(W, h, seed=4054, time="sunset", horizon=.46, reeds=True)
    g += R(60, hy - 90, 36, 100, "#9a948a") + lampost(78, hy - 90, .9) + windmill(700, hy + 6, 1.0, rot=40, col="#4a4a5a")
    g += P(f"M 330,{h * .96} L 470,{h * .96} L 412,{hy + 150} L 388,{hy + 150} Z", "#7a5a3c") + P(f"M 330,{h * .96} L 470,{h * .96} L 440,{h * .96 - 30} L 360,{h * .96 - 30} Z", "#8a6a48", op=.6)
    gy = hy + 190
    g += repeat(back_head("dorian", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(370, gy, .17), (430, gy + 2, .17)])
    g += repeat(back_head("june", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(392, gy + 6, .17)])
    g += repeat(back_head("otto", rim="#ffd8a0", body=True, cloth="#3a3a4a"), [(412, gy + 8, .17)])
    g += repeat(back_head("jonah", rim="#ffd8a0", body=True, cloth="#4a4a5a"), [(402, gy + 5, .18)])
    g += mot(W, h, 40, 54, rmax=2.4, y0=h * .2)
    g += lawn(h, h * .985, 54, "#2a5a30")
    return pt(h, g + vignette(W, h, .35), zone="top", at=[(10, 3, 70), (10, 12, 70)])


# ---------------------------------------------------------------- P55
def p55():
    h = 640
    g = vgrad(W, h, [(0, "#060a1c"), (.55, "#1a2450"), (1, "#0a1226")])
    rnd = random.Random(55)
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, h * .5)
        g += C(x, y, rnd.uniform(.8, 2.2), "#fff", op=rnd.uniform(.4, 1), flt="glow") + C(x, 2 * h * .5 - y + 4, rnd.uniform(.6, 1.6), "#cfe0ff", op=.35)
    g += R(0, h * .5, W, 3, "#3a4a7a", op=.7) + P(f"M 0,{h * .5} L 0,{h * .46} Q 200,{h * .43} 400,{h * .47} T {W},{h * .46} L {W},{h * .5} Z", "#0a1020")
    g += mot(W, h, 3, 5, "#ffe090", 3, h * .4) + rglow(400, h * .5, 200, "#6a8aff", .14)
    return pt(h, g + vignette(W, h, .5), zone="top")
