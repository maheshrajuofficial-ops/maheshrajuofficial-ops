"""Chapter 36: Inside The Wick. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, crowd, tom, FLAT, SOFT, WORRY, WIDE, HARD, SMIRK, GOLDC, VIO, WHITE)
from chapters.ch30 import J, JE
from chapters.ch34 import win, tallybar
from chapters.ch32 import rhand, clipg
import random

JK, JF = "wren_tunic", "wren_exile"
WL = dict(rim="#ffe3a0", shade="#2a2244", amb="#b8a8d8", amb_t=.14, key="#fff4e0")
CRY = dict(eyes="normal", mouth="frown", brow="worried", tears=True)
CALM = dict(eyes="half", mouth="flat", brow="soft")
BLUE = "#6fb8ff"
GLD = "#d8b060"


def lt(mood):
    return {"white": WL, "dusk": WL, "fire": FIRE, "dawn": DAWN, "night": NIGHT, "violet": VIOL, "lake": COLD}.get(mood, WL)


def pt(*a, **k):
    return panel(*a, **k)


def warden_svg():
    """Lamp-warden: faceless construct of white light and gold plate with a lantern head. Feet at (0,0), ~300 tall."""
    g = R(-26, -120, 18, 120, "#e8dcc0", stroke="#6a5a58", sw=2) + R(8, -120, 18, 120, "#e8dcc0", stroke="#6a5a58", sw=2)
    g += R(-30, -14, 26, 14, GLD, stroke="#6a4a18", sw=2) + R(4, -14, 26, 14, GLD, stroke="#6a4a18", sw=2)
    g += P("M -44,-120 L 44,-120 L 36,-215 L -36,-215 Z", "#f4ecd8", stroke="#6a5a58", sw=2.5)
    g += P("M -36,-215 L 36,-215 L 26,-250 L -26,-250 Z", GLD, stroke="#6a4a18", sw=2)
    g += P("M -44,-205 L -66,-200 L -64,-130 L -50,-130 Z", "#e8dcc0", stroke="#6a5a58", sw=2)
    g += P("M 44,-205 L 66,-200 L 64,-130 L 50,-130 Z", "#e8dcc0", stroke="#6a5a58", sw=2)
    g += R(-4, -200, 8, 70, "#fff", op=.7, flt="glow")
    g += R(-22, -330, 44, 80, "#fff6d8", stroke=GLD, sw=4, rx=10, flt="glow")
    g += R(-12, -318, 24, 56, "#fff", op=.9, rx=8)
    g += P("M -26,-330 L 0,-352 L 26,-330 Z", GLD, stroke="#6a4a18", sw=2) + C(0, -358, 5, GLD)
    g += FA(-24, -354, 48, 104)
    return g


def wardens(places):
    """places: (x, ground_y, s [, flip]). One stored drawing."""
    return repeat(G(reuse("ward36", (), warden_svg), 0, 0, 1), places)


def shaft_glow(h, x=400, w=70, op=.6):
    return R(x - w, 0, 2 * w, h, "#fff6d8", op=op * .6, flt="blur14") + R(x - w * .3, 0, w * .6, h, "#fff", op=op)


def timer(text, h, seed, sub="", loc=None, col=BLUE, y=None, size=64):
    g = (loc or (lambda: loc_wick_hall(W, h, seed)))() + dim(h, .35)
    yy = y if y is not None else h * .42
    g += win(90, yy, 620, 150, sub or "TIMER", col)
    g += T(400, yy + 108, text, size, "#e8f4ff", font="VT323", anchor="middle", flt="glow")
    return g


def plaque(txt, sub=""):
    g = R(110, 150, 580, 220, "#e8dcc0", stroke="#6a4a18", sw=6, rx=6)
    g += R(124, 164, 552, 192, "none", stroke=GLD, sw=3)
    g += R(110, 150, 580, 220, "#fff", op=.18, rx=6)
    g += T(400, 275, txt, 44, "#5a3e12", font="Georgia", anchor="middle", weight="bold", ls=3)
    g += P("M 240,310 L 560,310", stroke=GLD, sw=3)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 1250
    g = loc_wick_core(W, h, 3601)
    gy = h * .975
    g += R(0, h * .93, W, h * .07, "#6a5a70") + R(0, h * .93, W, 5, GLD, op=.8)
    g += shadow(400, gy, 200, .5)
    g += F("dorian", "dorian", 330, gy, .26, WL, FLAT)
    g += F(JK, JF, 400, gy + 4, .26, WL, JE())
    g += F("solenne", "solenne", 470, gy, .26, WL, SOFT)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 2, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 520
    g = loc_wick_hall(W, h, 3602, .8) + dim(h, .3)
    g += plaque("I. THE ROOT GARDEN.")
    g += rglow(400, 260, 360, "#fff0c0", .25)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P3
def p3():
    h = 560
    g = loc_wick_hall(W, h, 3603) + dim(h, .4)
    g += win(340, 190, 430, 150, "RUN", BLUE)
    g += T(555, 290, "RUN START", 40, "#cfe8ff", font="VT323", anchor="middle", flt="glow")
    g += T(555, 328, "00:00.000", 46, "#fff", font="VT323", anchor="middle", flt="glow")
    s, _ = shot_back(JK, h, rim="#ffe3a0", x=170, s=2.0)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = loc_wick_hall(W, h, 3604)
    gy = h * .9
    g += R(W * .44, 0, W * .12, gy, "#fff6d8", op=.28, flt="blur14")
    g += shadow(400, gy, 200, .45)
    g += F("dorian", "dorian", 300, gy, .38, WL, FLAT)
    g += F(JK, JF, 410, gy + 4, .4, WL, JE(dict(eyes="normal", brow="soft")))
    g += F("solenne", "solenne", 520, gy, .38, WL, SOFT)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = loc_wick_garden(W, h, 3605)
    fy = h * .6
    g += wardens([(150, fy + 70, .42), (640, fy + 100, .5), (390, fy + 40, .3), (730, fy + 40, .3)])
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = mood_bg("screen", h, 3606)
    g += dim(h, .2)
    rnd = random.Random(36)
    ox, oy, cs = 100, 230, 40
    g += R(ox - 10, oy - 10, 620 + 20, 360 + 20, "#04101c", stroke=BLUE, sw=3, op=.9)
    for r in range(9):
        for c in range(15):
            if rnd.random() < .22 or r in (0, 8) or c in (0, 14):
                g += R(ox + c * cs + 2, oy + r * cs + 2, cs - 4, cs - 4, "#2a5a8a", op=.8)
    for (tx, ty) in ((4, 3), (7, 5), (10, 2)):
        g += R(ox + tx * cs, oy + ty * cs, cs, cs, "#ffe6a8", op=.9)
        g += R(ox + tx * cs - 6, oy + ty * cs - 28, cs + 12, 10, "#ffe6a8", op=.5)
    cx_, cy_ = ox + 7 * cs + cs / 2, oy + 5 * cs + cs / 2
    g += E(cx_, cy_, 44, 44, "none", stroke="#ffd56b", sw=4, flt="glow")
    g += T(cx_, cy_ + 76, "CLIP", 40, "#ffd56b", font="VT323", anchor="middle", flt="glow")
    g += P(f"M {cx_},{cy_ + 46} L {cx_},{cy_ + 52}", stroke="#ffd56b", sw=3)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 50)])


# ---------------------------------------------------------------- P7
def p7():
    h = 560
    g = loc_wick_garden(W, h, 3607)
    wx = 540
    g += R(wx, h * .06, 230, h * .55, "#c8bcc4", stroke="#6a5a70", sw=3, op=.9)
    g += P(f"M {wx},{h * .1:.0f} L {wx + 40},{h * .3:.0f} L {wx + 10},{h * .5:.0f}", stroke="#fff", sw=4, op=.9, flt="glow")
    g += rglow(wx + 20, h * .35, 120, "#fff6d8", .8)
    gy = h * .94
    g += shadow(330, gy, 100, .5)
    g += F(JK, JF, 330, gy, .5, WL, JE(dict(eyes="normal", mouth="grit", brow="angry")))
    for i in range(7):
        y = gy - 60 - i * 38
        g += P(f"M {120 - i * 4},{y} l 130,0", stroke="#fff", sw=2.5, op=.6)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = loc_wick_garden(W, h, 3608) + dim(h, .15)
    g += R(480, 40, 8, 260, "#fff", op=.8, flt="glow")
    s, z = shot_two("dorian", "solenne", h, dict(eyes="closed", mouth="grit", brow="worried", sweat=True), dict(eyes="normal", mouth="flat", brow="soft"), WL, swap=False)
    g += s
    g += T(150, 120, "*", 50, "#ffd56b", font="VT323", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(50, 1, 40), (3, 8, 36)])


# ---------------------------------------------------------------- P9
def p9():
    h = 460
    g = timer("00:38.112", h, 3609, "TIER I", loc=lambda: loc_wick_garden(W, h, 3609))
    return pt(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = loc_wick_gallery(W, h, 3610, .62)
    gy = h * .94
    g += F("dorian", "dorian", 250, gy, .38, WL, FLAT)
    g += F(JK, JF, 400, gy, .42, WL, JE())
    g += F("solenne", "solenne", 550, gy, .38, WL, SOFT)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


def bone_chip(x, y, s=1.0, rot=0, cord=True):
    g = ""
    if cord:
        g += P("M 0,-170 Q 6,-90 0,-14", stroke="#3a2a1a", sw=3 * s)
    # a jagged shard of the black lantern-glass mask (same shard as Ch 18 / Ch 33), not a long sliver that reads as a finger
    g += rglow(0, 10, 40, "#9a7bff", .4)
    g += P("M -24,10 L -27,-8 L -8,-14 L 0,-14 L 20,-10 L 29,8 L 14,28 L -10,30 Z", "#1c1626", stroke="#b48cff", sw=2)
    g += P("M -8,-14 L 0,-14 L 20,-10 L 8,6 L -12,2 Z", "#3c3256") + P("M 20,-10 L 29,8 L 14,28 L 8,6 Z", "#120d1a") + P("M -24,10 L -12,2 L 8,6 L 14,28 L -10,30 Z", "#2a2238")
    g += P("M -27,-8 L -8,-14 L 20,-10 L 29,8 L 14,28 L -10,30 L -24,10 Z", stroke="#b48cff", sw=1.4, flt="glow")
    g += P("M -12,2 L 8,6 L 14,28", stroke="#7a68a8", sw=.9, op=.7)
    g += P("M -7,-12 L 12,-10 L 5,-2 Z", "#ffffff", op=.9) + P("M 4,12 L 9,20", stroke="#b48cff", sw=1.4, flt="glow")
    return G(g, x, y, s, rot=rot)


def platform(x, y, w=140):
    g = R(x - w / 2, y, w, 16, "#e8dcc0", stroke="#6a5a58", sw=2) + R(x - w / 2, y, w, 4, "#fff", op=.8)
    g += R(x - w / 2 + 6, y + 14, w - 12, 8, GLD, op=.8) + R(x - w / 2, y + 20, w, 10, "#fff6d8", op=.25, flt="blur6")
    return g


# ---------------------------------------------------------------- P11
def p11():
    h = 480
    g = loc_wick_gallery(W, h, 3611, .6, 1.0) + dim(h, .35)
    s, z = shot_eyes(JK, h, JE(dict(eyes="normal", mouth="flat", brow="soft")), WL)
    g += s
    g += R(300, 170, 200, 24, BLUE, op=.15, flt="blur6")
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = loc_wick_gallery(W, h, 3612, .75, 1.3) + dim(h, .3)
    s, z = shot_hand(h, "open", x=330, y=300, s=3.4, ang=-20, skin="#e9e3ec", lit=WL)
    g += s
    g += win(470, 380, 260, 120, "FRAME DATA", BLUE)
    g += T(600, 450, "GAP: 0.4 s", 36, "#cfe8ff", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = loc_wick_gallery(W, h, 3613, .35, .8)
    s, z = shot_back(JK, h, rim="#ffe3a0", x=250, s=2.0)
    g += s
    g += E(560, h * .75, 120, 28, "#fff", op=.2, flt="blur14")
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 560
    g = loc_wick_gallery(W, h, 3614, .5, 1.5) + dim(h, .15)
    g += speed_lines(400, h * .45, W, h, n=40, r0=200, color="#fff", op=.4, seed=14)
    g += P(f"M 800,{h * .55:.0f} L 480,{h * .5:.0f}", stroke="#fff", sw=18, op=.85, flt="glow")
    g += P(f"M 800,{h * .6:.0f} L 520,{h * .55:.0f}", stroke="#ffe6a8", sw=8, op=.7, flt="glow")
    gy = h * .98
    g += hd("dorian", 420, gy - 250, .7, dict(eyes="closed", mouth="grit", brow="worried"), WL, rot=12)
    g += F(JK, JF, 280, gy, .55, WL, JE(dict(eyes="normal", mouth="grit", brow="angry")))
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(52, 3, 42)])


# ---------------------------------------------------------------- P15
def p15():
    h = 460
    g = timer("01:21.440", h, 3615, "TIER II", loc=lambda: loc_wick_gallery(W, h, 3615, .5, .5))
    return pt(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P16
def p16():
    h = 700
    g = loc_wick_gears(W, h, 3616)
    for (x, y, w) in ((200, 560, 150), (420, 440, 130), (620, 320, 140), (400, 210, 120)):
        g += platform(x, y, w)
    g += F(JK, JF, 200, 560, .2, WL, JE())
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_wick_gears(W, h, 3617) + dim(h, .2)
    for (x, y, w) in ((150, 560, 150), (390, 470, 150), (640, 380, 150)):
        g += platform(x, y, w)
    g += F("solenne", "solenne", 150, 560, .27, WL, SOFT)
    g += F(JK, JF, 400, 400, .3, WL, JE(dict(eyes="normal", mouth="grit", brow="angry")))
    g += F("dorian", "dorian", 640, 380, .27, WL, HARD)
    g += win(430, 520, 340, 90, "FRAME DATA", BLUE)
    g += T(600, 580, "DOWNBEAT: NOW", 32, "#cfe8ff", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P18
def p18():
    h = 700
    g = loc_wick_gears(W, h, 3618) + dim(h, .35)
    gy = h * .9
    g += R(120, gy, 560, 22, "#e8dcc0", stroke="#6a5a58", sw=3) + R(120, gy, 560, 5, "#fff", op=.8)
    g += shadow(400, gy, 160, .5)
    g += F("cassius", "cassius", 400, gy, .62, GOLD, dict(eyes="normal", mouth="flat", brow="soft"))
    g += rglow(400, gy - 300, 260, "#fff0c0", .25)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P19
def p19():
    h = 560
    g = loc_wick_gears(W, h, 3619) + dim(h, .55)
    s, z = shot_hand(h, "hold", x=400, y=140, s=3.0, ang=0, glove=True, skin="#f4ecd8", lit=WL)
    g += s
    g += bone_chip(400, 270, 1.6)
    g += rglow(400, 330, 160, "#fff0c0", .4)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = loc_wick_gears(W, h, 3620) + dim(h, .45)
    g += rglow(560, 120, 300, "#fff6d8", .9)
    g += R(480, 0, 160, 320, "#fff6d8", op=.35, flt="blur14")
    g += hd("cassius", 280, h - 255 * 1.5 + 20, 1.5, dict(eyes="normal", mouth="flat", brow="soft"), GOLD)
    g += vignette(W, h, .5)
    return pt(h, g, zone="right", at=[(52, 40, 44)])


def hud_map(h, title, seed, y0=250, hearts=False):
    rnd = random.Random(seed)
    ox, oy, cs = 100, y0, 40
    g = R(ox - 10, oy - 10, 640, 340, "#04101c", stroke=BLUE, sw=3, op=.9)
    for r in range(8):
        for c in range(15):
            if rnd.random() < .25 or r in (0, 7) or c in (0, 14):
                g += R(ox + c * cs + 2, oy + r * cs + 2, cs - 4, cs - 4, "#2a5a8a", op=.8)
    if hearts:
        for (x, y) in ((250, 140), (420, 230), (520, 120), (300, 240)):
            g += E(ox + x - 80, oy + y - 60, 60, 60, "#ff5a6a", op=.18, stroke="#ff8a9a", sw=2)
    g += T(ox, oy - 20, title, 28, "#9ad0ff", font="VT323", flt="glow")
    return g


# ---------------------------------------------------------------- P21
def p21():
    h = 640
    g = loc_wick_gears(W, h, 3621) + dim(h, .35)
    gy = h * .94
    g += rglow(300, gy - 250, 360, "#ffc8a0", .55)
    g += R(60, gy, 680, 20, "#e8dcc0", stroke="#6a5a58", sw=3)
    g += F("dorian", "dorian", 600, gy, .38, WL, HARD)
    g += F(JK, JF, 690, gy, .36, WL, JE(dict(eyes="wide", brow="worried")))
    g += shadow(300, gy, 130, .5)
    g += F("solenne", "solenne", 300, gy, .5, DAWN, dict(eyes="normal", mouth="grit", brow="angry"))
    g += particles(100, 200, 400, 400, n=30, color="#ffd0b0", rmax=3, seed=21, op=.9)
    g += vignette(W, h, .45)
    return pt(h, g, zone="top", at=[(3, 2, 30), (60, 2, 30), (3, 20, 30)])


# ---------------------------------------------------------------- P22
def p22():
    h = 660
    g = loc_wick_gears(W, h, 3622) + dim(h, .5)
    g += rglow(250, 300, 300, "#ffc8a0", .3)
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="grit", brow="angry", tears=True), DAWN, side=-1)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone=z, at=[(54, 25, 42)])


# ---------------------------------------------------------------- P23
def p23():
    h = 520
    g = loc_wick_gears(W, h, 3623) + dim(h, .45)
    g += repeat(F(JK, JF, 0, 0, .3, WL, JE(dict(eyes="normal", mouth="grit"))), [(560, 470, 1), (680, 480, 1)])
    g += P(f"M 760,{470} L 480,{465}", stroke="#fff", sw=3, op=.3)
    g += hd("cassius", 250, 300, 1.5, dict(eyes="normal", mouth="flat", brow="worried"), GOLD, flip=True)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P24
def p24():
    h = 460
    g = timer("02:05.009", h, 3624, "TIER III", loc=lambda: loc_wick_gears(W, h, 3624))
    return pt(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = loc_wick_atrium(W, h, 3625)
    fy = h * .58
    pl = [(130, fy + 90, .45), (330, fy + 60, .36), (560, fy + 70, .4), (730, fy + 110, .5), (440, fy + 30, .27), (220, fy + 30, .25), (650, fy + 30, .25)]
    pl.sort(key=lambda p: p[1])
    g += wardens(pl)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P26
def p26():
    h = 700
    g = mood_bg("screen", h, 3626) + dim(h, .2)
    g += hud_map(h, "LEVEL 4  STEALTH", 26, y0=300, hearts=True)
    g += T(420, 660, "SENTRIES DETECT: FEELING", 36, "#ff8a9a", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 55)])


# ---------------------------------------------------------------- P27
def p27():
    h = 640
    g = loc_wick_atrium(W, h, 3627)
    fy = h * .58
    g += wardens([(120, fy + 40, .4), (680, fy + 50, .42), (260, fy + 20, .26)])
    g += P(f"M 120,{fy - 90} L 380,{h * .9} L 20,{h * .9} Z", "#fff6d8", op=.12)
    gy = h * .93
    g += shadow(400, gy, 90, .4)
    g += F(JK, JF, 400, gy, .5, WL, JE(dict(eyes="half", mouth="flat", brow="flat")))
    g += R(0, gy - 20, W, 50, "#7ac8e0", op=.3)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 640
    g = loc_wick_atrium(W, h, 3628)
    fy = h * .58
    g += wardens([(80, fy + 40, .36), (240, fy + 20, .25)])
    gy = h * .95
    g += F(JK, JF, 640, gy, .42, WL, JE(dict(eyes="half", mouth="flat", brow="flat")))
    g += F("dorian", "dorian", 440, gy, .4, WL, dict(eyes="normal", mouth="smirk", brow="soft"))
    g += R(0, gy - 16, W, 50, "#7ac8e0", op=.3)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40), (55, 11, 42), (3, 24, 40)])


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = loc_wick_atrium(W, h, 3629) + dim(h, .3)
    g += P("M 150,0 L 480,300 L 120,360 Z", "#fff6d8", op=.35, flt="blur6")
    g += wardens([(110, h * .5, .45)])
    s, z = shot_bust(JK, h, JE(dict(eyes="wide", mouth="grit", brow="worried", sweat=True)), WL, side=1, s=1.4)
    g += s
    g += G(hd("iona", 0, 0, 1, dict(eyes="normal", mouth="frown", brow="soft"), GOLD), 200, 470, .8, op=.6)
    g += win(430, 40, 340, 110, "HUD", "#ff8a9a")
    g += T(600, 110, "HEART METER: rising", 32, "#ffb0b8", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P30
def p30():
    h = 520
    g = loc_wick_atrium(W, h, 3630) + dim(h, .4)
    s, z = shot_close(JK, h, JE(dict(eyes="closed", mouth="flat", brow="soft")), WL, side=1)
    g += s
    g += tallybar(60, 440, 260, 25, "#6fd8a8")
    g += T(60, 430, "HEART METER", 26, "#9ad0ff", font="VT323")
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 4, 44)])


def unw(places):
    """Unwept (Hush figures), one stored drawing. places: (x, ground, s)."""
    return repeat(G(reuse("hu36", (), lambda: hush()), 0, -965, 1), places)


# ---------------------------------------------------------------- P31
def p31():
    h = 460
    g = timer("03:47.551", h, 3631, "TIER IV", loc=lambda: loc_wick_atrium(W, h, 3631))
    return pt(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P32
def p32():
    h = 440
    g = loc_wick_bridge(W, h, 3632)
    by = h * .52
    g += F(JK, JF, 300, by - 4, .17, WL, JE())
    g += F("dorian", "dorian", 340, by - 4, .17, WL, FLAT)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P33
def p33():
    h = 640
    g = loc_wick_bridge(W, h, 3633, .56) + dim(h, .15)
    by = h * .56
    g += R(0, 0, W, h, "#ff4a2a", op=.08)
    pl = [(20 + i * 22, by - 6 + (i % 3) * 4, .17) for i in range(8)] + [(W - 20 - i * 22, by - 6 + (i % 3) * 4, .17) for i in range(8)]
    pl += [(10 + i * 30, by + 20, .22) for i in range(5)] + [(W - 10 - i * 30, by + 20, .22) for i in range(5)]
    g += wardens(pl)
    g += F(JK, JF, 360, by + 2, .2, WL, JE(dict(eyes="wide")))
    g += F("dorian", "dorian", 440, by + 2, .2, WL, WIDE)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(10, 3, 80)])


# ---------------------------------------------------------------- P34
def p34():
    h = 600
    g = loc_wick_bridge(W, h, 3634, .75, deck=True) + dim(h, .2)
    by = h * .75
    g += wardens([(60, by + 12, .3), (160, by + 14, .3), (640, by + 12, .3), (740, by + 14, .3), (30, by + 24, .38), (770, by + 24, .38)])
    g += shadow(400, by + 20, 120, .5)
    g += F("dorian", "dorian", 450, by + 20, .5, WL, dict(eyes="normal", mouth="grit", brow="worried", sweat=True), flip=True)
    g += F(JK, JF, 350, by + 20, .5, WL, JE(dict(eyes="normal", mouth="grit", brow="worried")))
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(55, 4, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 480
    g = loc_wick_bridge(W, h, 3635, .4) + dim(h, .4)
    by = h * .4
    g += G(reuse("tom36", (), lambda: tomorrow_fn(1)), 560, h * 1.35, .5, op=.75)
    g += R(0, by - 6, W, 24, "#e8dcc0", op=.0)
    g += E(400, h * .98, 300, 30, "#fff6d8", op=.35, flt="blur14")
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


from cast.tomorrow import tomorrow as tomorrow_fn  # noqa: E402


# ---------------------------------------------------------------- P36
def p36():
    h = 680
    g = loc_wick_bridge(W, h, 3636, .98, deck=False)
    g += R(0, 0, 200, h, "#4a3c58", stroke=GLD, sw=4) + R(600, 0, 200, h, "#4a3c58", stroke=GLD, sw=4)
    g += _ck.G("", 0, 0)
    g += _crystal_wall(h)
    g += G(reuse("tom36", (), lambda: tomorrow_fn(1)), 470, 600, .36, rot=-8)
    g += unw([(560, 640, .3), (640, 690, .26), (700, 580, .24)])
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 36)])


def _crystal_wall(h):
    rnd = random.Random(36)
    g = ""
    for i in range(14):
        x, y = rnd.uniform(10, 190), rnd.uniform(0, h)
        g += P(f"M {x:.0f},{y:.0f} l 40,-20 l 30,30 l -20,50 Z", "#e8dcc0", stroke="#6a5a58", sw=2, op=.6)
    return g


# ---------------------------------------------------------------- P37
def p37():
    h = 640
    g = loc_wick_bridge(W, h, 3637, .75) + dim(h, .2)
    by = h * .75
    g += E(560, by + 14, 200, 30, "#fff", op=.4, flt="blur14")
    g += G(reuse("tom36", (), lambda: tomorrow_fn(1)), 560, by + 20, .42)
    g += F(JK, JF, 160, by + 20, .36, WL, JE(dict(eyes="wide")))
    g += F("dorian", "dorian", 250, by + 20, .36, WL, WIDE)
    g += speed_lines(560, by, W, h, n=30, r0=220, color="#fff", op=.3, seed=37)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 38)])


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = loc_wick_bridge(W, h, 3638, .8) + dim(h, .35)
    s, z = shot_two("dorian", JK, h, dict(eyes="wide", mouth="open", brow="worried"), JE(dict(eyes="wide", mouth="tiny", brow="worried")), WL)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone=z)


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_wick_bridge(W, h, 3639, .62) + dim(h, .3)
    by = h * .62
    g += R(0, 0, W, h, "#6a3aff", op=.1)
    g += wardens([(560 + i * 30, by + 10 + (i % 2) * 8, .3) for i in range(8)])
    g += unw([(120 + i * 60, by + 14 + (i % 2) * 8, .36) for i in range(6)])
    g += G(reuse("tom36", (), lambda: tomorrow_fn(1)), 400, by + 30, .5)
    g += rglow(500, by - 150, 160, "#fff", .8)
    g += speed_lines(500, by - 150, W, h, n=40, r0=100, color="#fff", op=.35, seed=39)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P40
def p40():
    h = 460
    g = timer("04:12.300", h, 3640, "TIER V", loc=lambda: loc_wick_bridge(W, h, 3640))
    return pt(h, g + vignette(W, h, .55), zone="top")


def valve(x, y, r=46, col="#d8a85a"):
    g = C(x, y, r, "none", stroke=col, sw=10) + C(x, y, 10, col)
    for i in range(6):
        a = math.tau * i / 6
        g += P(f"M {x:.0f},{y:.0f} L {x + math.cos(a) * r:.0f},{y + math.sin(a) * r:.0f}", stroke=col, sw=6)
    return g


def steam(x, y, w, hh, seed, op=.5):
    return mist(x, y, w, hh, n=7, color="#e8e0f0", op=op, seed=seed, rmin=40, rmax=120)


# ---------------------------------------------------------------- P41
def p41():
    h = 640
    g = loc_sewer_tunnel(W, h, 3641) + dim(h, .15)
    for i, x in enumerate((90, 230, 370, 510, 650)):
        g += valve(x, 250 + (i % 2) * 40, 40)
    gy = h * .95
    g += F("otto", "otto", 300, gy, .5, WL, dict(eyes="wide", mouth="open", brow="worried", sweat=True, wet=True))
    g += F("june", "june", 560, gy, .5, WL, HARD)
    g += steam(0, 250, 800, 380, 41, .55)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 46)])


# ---------------------------------------------------------------- P42
def p42():
    h = 600
    g = loc_trunk_pipe(W, h, 3642) + dim(h, .15)
    g += pipe_band(-40, 330, W + 40, 220, 220, bands=8, glow=True)
    vx, vy = 520, 280
    g += C(vx, vy, 80, "none", stroke="#6a4a24", sw=16)
    g += P(f"M {vx - 70},{vy + 30} q 20,60 10,110 M {vx + 10},{vy + 80} q 10,50 0,90", stroke="#ffb860", sw=7, op=.8, flt="glow")
    g += rglow(vx, vy, 120, "#ff8a3a", .4)
    g += steam(200, 150, 600, 300, 42, .6)
    g += hd("june", 170, h - 255 * 1.1 + 20, 1.1, HARD, WL)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(40, 3, 50)])


# ---------------------------------------------------------------- P43
def p43():
    h = 560
    g = loc_trunk_pipe(W, h, 3643) + dim(h, .15)
    g += pipe_band(300, 560, 800, 120, 150, bands=5, glow=True)
    wr = P("M -150,0 L 150,0", stroke="#c8902a", sw=30) + C(160, 0, 34, "none", stroke="#c8902a", sw=22) + R(-165, -17, 30, 34, "#c8902a")
    g += G(wr, 440, 230, 1.0, rot=-40)
    s, z = shot_hand(h, "hold", x=250, y=200, s=3.0, ang=-30, skin="#d8b090", lit=WL)
    g += s
    g += steam(0, 300, 800, 240, 43, .6)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 46), (55, 3, 40)])


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = loc_pipe_inside(W, h, 3644, glow="#ffd56b") + dim(h, .2)
    g += win(130, 180, 540, 150, "FINAL TALLY", "#ffd56b")
    g += T(400, 275, "FINAL TALLY — 74% (STALLED)", 36, "#fff2c8", font="VT323", anchor="middle", flt="glow")
    g += tallybar(160, 292, 480, 74)
    g += hd("otto", 190, h - 255 * 1.0 + 40, 1.0, dict(eyes="normal", mouth="open", brow="soft", sweat=True), GOLD)
    g += hd("june", 610, h - 255 * 1.0 + 40, 1.0, HARD, GOLD, flip=True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 2, 40), (57, 2, 40)])


# ---------------------------------------------------------------- P45
def p45():
    h = 700
    g = loc_wick_gears(W, h, 3645) + dim(h, .4)
    g += R(330, 0, 140, h * .5, "#fff6d8", op=.7, flt="blur14") + R(370, 0, 60, h * .5, "#fff", op=.9)
    g += P(f"M 400,{h * .5:.0f} L 200,{h} L 600,{h} Z", "#ffb8a0", op=.45, flt="blur14")
    g += rglow(400, h * .5, 260, "#fff0e0", .95)
    g += speed_lines(400, h * .5, W, h, n=44, r0=100, color="#fff", op=.4, seed=45)
    g += F("cassius", "cassius", 400, 150, .16, GOLD, dict(eyes="normal", mouth="grit", brow="angry"))
    gy = h * .97
    g += F("solenne", "solenne", 400, gy, .42, DAWN, dict(eyes="normal", mouth="grit", brow="angry"))
    g += vignette(W, h, .45)
    return pt(h, g, zone="top", at=[(55, 20, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 660
    g = loc_wick_gears(W, h, 3646) + dim(h, .45)
    g += speed_lines(600, h * .4, W, h, n=60, r0=240, color="#fff6d8", op=.45, seed=46)
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="open", brow="angry", tears=True), DAWN, side=1, tilt=-6)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone=z, at=[(3, 4, 46), (3, 34, 46)])


# ---------------------------------------------------------------- P47
def p47():
    h = 640
    g = loc_wick_gears(W, h, 3647) + dim(h, .5)
    g += rglow(600, 150, 280, "#fff6d8", .35)
    s, z = shot_close("cassius", h, dict(eyes="wide", mouth="frown", brow="worried", tears=True), GOLD, side=1)
    g += s
    g += bone_chip(300, 380, 1.3, rot=25)
    g += vignette(W, h, .5)
    return pt(h, g, zone=z, at=[(3, 4, 40)])


# ---------------------------------------------------------------- P48
def p48():
    h = 680
    g = loc_wick_gears(W, h, 3648) + dim(h, .5)
    g += R(0, h * .86, W, 30, "#e8dcc0", stroke="#6a5a58", sw=3, op=.8)
    s, z = shot_hand(h, "hold", x=190, y=h * .9, s=2.6, ang=180, skin="#f1e4e0", lit=DAWN, sleeve="#1e2433")
    g += s + bone_chip(190, 400, 1.2, cord=False)
    g += rglow(190, 420, 120, "#ffc8a0", .4)
    g += hd("cassius", 560, 500, 1.3, dict(eyes="dead", mouth="flat", brow="flat"), GOLD, rot=6)
    g += vignette(W, h, .5)
    return pt(h, g, zone="right", at=[(50, 4, 45)])


# ---------------------------------------------------------------- P49
def p49():
    h = 420
    g = loc_wick_tower(W, h, 3649)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = loc_wick_tower(W, h, 3650, door=False) + dim(h, .35)
    gy = h * .94
    g += R(150, gy, 620, 24, "#e8dcc0", stroke="#6a5a58", sw=3)
    g += shadow(560, gy, 120, .5)
    lance = P("M 0,0 L 0,-520", stroke="#d8d0c0", sw=8) + P("M 0,-520 C 26,-560 24,-610 0,-650 C -14,-610 -14,-560 0,-520 Z", "#7ac8ff", stroke="#cfe8ff", sw=3, flt="glow") + R(-12, -520, 24, 10, GLD)
    g += G(lance, 690, gy, 1.0)
    g += F("halloran", "halloran", 560, gy, .6, WL, dict(eyes="normal", mouth="flat", brow="angry"))
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 640
    g = loc_wick_tower(W, h, 3651, door=False) + dim(h, .4)
    gy = h * .94
    g += R(150, gy, 620, 24, "#e8dcc0", stroke="#6a5a58", sw=3)
    g += rglow(400, gy - 250, 320, "#ff9a3a", .6)
    g += shadow(400, gy, 120, .5)
    g += F("dorian", "dorian", 400, gy, .6, FIRE, dict(eyes="normal", mouth="grit", brow="angry"))
    g += particles(200, 100, 400, 500, n=30, color="#ffb35a", rmax=3, seed=51, op=.9)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40), (3, 17, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 560
    g = loc_wick_tower(W, h, 3652, door=True) + dim(h, .3)
    g += rglow(150, h * .8, 260, "#ff9a3a", .4)
    s, z = shot_back(JK, h, rim="#ffe3a0", x=450, s=1.7)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P53
def p53():
    h = 640
    g = loc_wick_tower(W, h, 3653, door=False) + dim(h, .35)
    gy = h * .9
    g += R(80, gy, 640, 24, "#e8dcc0", stroke="#6a5a58", sw=3)
    g += rglow(400, gy - 250, 200, "#ffb35a", .8)
    g += F("dorian", "dorian", 290, gy, .5, FIRE, dict(eyes="normal", mouth="grit", brow="angry"))
    g += F("halloran", "halloran", 510, gy, .5, WL, dict(eyes="normal", mouth="grit", brow="angry"), flip=True)
    g += speed_lines(400, gy - 250, W, h, n=36, r0=90, color="#ffe9b0", op=.5, seed=53)
    g += particles(300, gy - 400, 200, 300, n=26, color="#ffd890", rmax=3, seed=53, op=.95)
    g += F(JK, JF, 700, gy - 80, .2, WL, JE())
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P54
def p54():
    h = 460
    g = timer("05:59.880", h, 3654, "TIER VI", loc=lambda: loc_wick_tower(W, h, 3654, door=True))
    return pt(h, g + vignette(W, h, .55), zone="top")


def pixel_door(x, y, w, hh):
    g = R(x, y, w, hh, "#1a1428", stroke=BLUE, sw=4)
    for r in range(8):
        for c in range(5):
            if (r + c) % 2 == 0:
                g += R(x + 8 + c * (w - 16) / 5, y + 8 + r * (hh - 16) / 8, (w - 16) / 5, (hh - 16) / 8, "#5a7ab0", op=.7)
    g += R(x + w * .72, y + hh * .5, 8, 8, "#ffd56b")
    return g


# ---------------------------------------------------------------- P55
def p55():
    h = 700
    g = loc_wick_tower(W, h, 3655, door=False) + dim(h, .35)
    dx, dy, dw, dh = 300, 150, 200, 360
    g += rglow(400, 330, 280, "#fff6d8", .4)
    g += R(dx, dy, dw, dh, "#e8dcc0", stroke=GLD, sw=6) + R(dx + 10, dy + 10, dw - 20, dh - 20, "#d8cca8", stroke="#9a8a70", sw=2)
    g += R(dx + dw * .75, dy + dh * .5, 12, 12, GLD)
    g += R(60, 420, 200, 240, "#04101c", stroke=BLUE, sw=3, op=.9) + pixel_door(100, 450, 120, 190)
    g += T(160, 676, "LEVEL 6", 26, "#9ad0ff", font="VT323", anchor="middle", flt="glow")
    s, z = shot_back(JK, h, rim="#ffe3a0", x=560, s=1.2)
    g += s
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 52)])


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = loc_wick_tower(W, h, 3656, door=False) + dim(h, .3)
    g += P("M 300,100 L 500,100 L 540,520 L 260,520 Z", "#fff6d8")
    g += rglow(400, 320, 340, "#fff", .9)
    for i in range(14):
        a = -math.pi / 2 + (i - 6.5) * .22
        g += P(f"M 400,320 L {400 + math.cos(a) * 700:.0f},{320 + math.sin(a) * 700:.0f}", stroke="#fff", sw=10, op=.25)
    g += P("M 300,100 L 190,130 L 190,500 L 260,520 Z", "#e8dcc0", stroke=GLD, sw=5)
    s, z = shot_back(JK, h, rim="#ffe3a0", x=400, s=1.1)
    g += s
    g += vignette(W, h, .4)
    return pt(h, g, zone="top", at=[(3, 3, 30), (3, 14, 46)])


# ---------------------------------------------------------------- P57
def p57():
    h = 640
    g = loc_wick_tower(W, h, 3657, door=True) + dim(h, .5)
    s, z = shot_close(JK, h, JE(dict(eyes="wide", mouth="flat", brow="soft")), WL, side=1)
    g += s
    g += win(30, 400, 380, 180, "RUN COMPLETE", BLUE)
    g += T(220, 470, "RUN COMPLETE", 36, "#cfe8ff", font="VT323", anchor="middle", flt="glow")
    g += T(220, 530, "06:13.207", 66, "#fff", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 3, 44), (3, 17, 44)])


# ---------------------------------------------------------------- P58
def p58():
    h = 1300
    g = loc_wick_heart(W, h, 3658)
    # Miriam in column
    mx, my = 400, 960
    g += R(mx - 90, 640, 180, 420, "#fff6d8", stroke=GLD, sw=4, op=.35, rx=40)
    g += R(mx - 60, 640, 120, 420, "#fff", op=.3, rx=30, flt="blur14")
    g += F("miriam_crystal", "miriam_crystal", mx, 1030, .33, WL, dict(eyes="closed", mouth="flat", brow="soft"))
    for i in range(10):
        a = math.pi * 2 * i / 10
        g += P(f"M {mx},{my - 70} Q {mx + math.cos(a) * 140:.0f},{my - 70 + math.sin(a) * 60:.0f} {mx + math.cos(a) * 340:.0f},{my - 70 + math.sin(a) * 300:.0f}", stroke="#fff0b0", sw=3, op=.7, flt="glow")
    g += rglow(mx, 560, 360, "#fff", .6)
    for sd in (-1, 1):
        for k, (ang, ln) in enumerate(((-70, 380), (-35, 430), (0, 380))):
            a = math.radians(ang)
            ex, ey = mx + sd * math.cos(a) * ln, 430 + math.sin(a) * ln * .9
            g += P(f"M {mx + sd * 30},430 C {mx + sd * 150},{430 + (ey - 430) * .2:.0f} {ex - sd * 60:.0f},{ey - 80:.0f} {ex:.0f},{ey:.0f} C {ex - sd * 30:.0f},{ey + 70:.0f} {mx + sd * 120},{440 + k * 30} {mx + sd * 30},{450 + k * 20} Z", "#fff6e0", stroke="#fff", sw=2, op=.8, flt="glow")
    g += F("severin_zenith", "severin_zenith", mx, 620, .58, WL, dict(eyes="normal", mouth="smile", brow="soft"))
    g += vignette(W, h, .45)
    return pt(h, g, zone="split", at=[(3, 82, 50), (3, 90, 50)])


def _title(fn, txt):
    def w():
        r = fn()
        h = r["h"]
        r["svg"] += R(150, h - 82, 500, 56, "#0a0614", op=.7, stroke=GLD, sw=2, rx=4)
        r["svg"] += T(400, h - 44, txt, 28, "#ffe6a8", font="Georgia", anchor="middle", weight="bold", ls=2)
        return r
    return w


p10 = _title(p10, "II. THE GALLERY OF PULSES.")
p16 = _title(p16, "III. THE GEARWORK STAIR.")
p25 = _title(p25, "IV. THE DROWNED ATRIUM.")
p32 = _title(p32, "V. THE LONG BRIDGE.")
p49 = _title(p49, "VI. THE TOWER.")
