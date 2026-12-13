"""Chapter 35: Strand's Last Order. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, crowd, MK, ribbon, FLAT, SOFT, WORRY, WIDE, HARD, SMIRK, GOLDC, VIO, WHITE)
from chapters.ch30 import J, JE
from chapters.ch34 import win, tallybar, wick_sil
from chapters.ch32 import rhand, clipg
import random

JK, JF = "wren_tunic", "wren_exile"
WL = dict(rim="#ffe3a0", shade="#2a2244", amb="#b8a8d8", amb_t=.14, key="#fff4e0")
CRY = dict(eyes="normal", mouth="frown", brow="worried", tears=True)
GRIN = dict(eyes="normal", mouth="smirk", brow="angry")
BLOOD = dict(eyes="normal", mouth="grit", brow="angry", sweat=True)
CALM = dict(eyes="half", mouth="flat", brow="soft")
BLUE = "#6fb8ff"


def lt(mood):
    return {"white": WL, "dusk": WL, "fire": FIRE, "dawn": DAWN, "night": NIGHT, "violet": VIOL}.get(mood, WL)


def pt(*a, **k):
    return panel(*a, **k)


def gate(h, seed, gap=.42, cx=.5, hz=.78, tone=.25):
    g = loc_wick_gate(W, h, seed, gap, cx, hz)
    return g + dim(h, tone, "#0a0614")


def aud():
    return F("x_auditor", "x_auditor", 0, 0, 1, WL, dict(eyes="normal", mouth="flat"))


def glaive_svg(L=620, blade="#7ac8ff"):
    """Siphon-glaive in own frame: butt at (0,0), tip up at y=-L."""
    g = P(f"M 0,0 L 0,{-L * .78}", stroke="#d8d0c0", sw=7)
    g += P(f"M 0,{-L * .78} C 24,{-L * .86} 22,{-L * .96} 0,{-L} C -14,{-L * .94} -14,{-L * .84} 0,{-L * .78} Z", blade, stroke="#cfe8ff", sw=2.5, op=.9, flt="glow")
    g += R(-9, -L * .78 - 4, 18, 8, "#d8b060")
    return g


def glaives(places, L=620):
    """places: (x, y_butt, s, flip)."""
    return repeat(glaive_svg(L), places)


def crystal_door_shadow(h):
    return R(0, h * .8, W, h * .2, "#000", op=.25)


# ---------------------------------------------------------------- P1
def p1():
    h = 500
    g = gate(h, 3501, .46, .5, .8, .2)
    gy = h * .94
    pl = []
    for i in range(12):
        a = math.pi * (i + .5) / 12
        x = 400 - math.cos(a) * 330
        y = gy - math.sin(a) * 80
        pl.append((x, y, .27 + .06 * math.sin(a) * .3))
    pl.sort(key=lambda p: p[1])
    pl = [p for p in pl if abs(p[0] - 400) > 38]
    g += repeat(aud(), [(p[0], p[1], p[2]) for p in pl])
    g += glaives([(p[0] + 22, p[1] - 8, .27) for p in pl], 640)
    g += F("hask", "hask", 400, gy + 12, .4, WL, dict(eyes="normal", mouth="flat"))
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 600
    g = gate(h, 3502, .5, .5, .7, .3)
    gy = h * .96
    g += shadow(400, gy, 330, .4)
    g += F("iona", "iona", 150, gy, .52, WL, dict(eyes="normal", mouth="flat", brow="flat"))
    g += F("dorian", "dorian", 300, gy + 6, .5, WL, FLAT)
    g += F(JK, JF, 480, gy + 4, .5, WL, JE())
    g += F("solenne", "solenne", 640, gy, .5, WL, SOFT)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = gate(h, 3503, .5, .5, .8, .3)
    s, _z = shot_hero("hask", "hask", h, dict(eyes="normal", mouth="flat", brow="flat"), WL, x=560)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 8, 42), (3, 36, 42)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = gate(h, 3504, .5, .5, .8, .35)
    s, _z = shot_close(JK, h, JE(dict(eyes="half", mouth="grit", brow="angry")), WL, side=-1)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="right")


# ---------------------------------------------------------------- P5
def p5():
    h = 680
    g = gate(h, 3505, .5, .5, .8, .4)
    g += hd("iona", 230, h * .66, 1.25, dict(eyes="normal", mouth="grit", brow="angry"), WL)
    g += hd("hask", 610, h * .72, 1.0, dict(eyes="normal", mouth="flat", brow="flat"), WL, flip=True)
    g += rglow(120, h * .9, 160, "#ffb860", .4)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 42), (54, 3, 42)])


# ---------------------------------------------------------------- P6
def p6():
    h = 520
    g = gate(h, 3506, .5, .5, .8, .5)
    s, _z = shot_eyes("hask", h, dict(eyes="half", mouth="flat", brow="flat"), WL)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    g = gate(h, 3507, .5, .5, .76, .25)
    g += R(0, 0, W, h, "#ff7a2a", op=.1)
    gy = h * .94
    g += repeat(aud(), [(120, gy - 20, .3), (230, gy - 40, .27), (680, gy - 30, .3, True), (580, gy - 50, .27, True)])
    g += glaives([(145, gy - 26, .3), (255, gy - 46, .27), (655, gy - 36, .3), (555, gy - 56, .27)], 640)
    g += rglow(250, gy - 200, 200, "#ffb030", .6)
    g += F("dorian", "dorian", 230, gy, .46, FIRE, dict(eyes="normal", mouth="grit", brow="angry"))
    g += rglow(620, gy - 220, 240, "#fff0b0", .7)
    g += F("solenne", "solenne", 640, gy, .46, DAWN, dict(eyes="normal", mouth="grit", brow="angry"))
    g += MK(.55, 430, gy + 6)
    g += speed_lines(400, h * .6, W, h, n=50, r0=220, color="#ffd9a0", op=.3, seed=7)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P8
def p8():
    h = 760
    g = gate(h, 3508, .55, .5, .8, .15) + R(0, 0, W, h, "#ffb080", op=.12)
    gy = h * .96
    g += repeat(aud(), [(110, gy - 30, .3), (700, gy - 50, .3, True), (690, gy - 130, .24, True)])
    g += MK(.32, 140, gy - 50)
    g += rglow(630, h * .5, 240, "#fff0b0", .7)
    for i in range(10):
        a = i * .63
        g += P(f"M {630 + math.cos(a) * 30:.0f},{h * .5 + math.sin(a) * 30:.0f} l {math.cos(a) * 90:.0f},{math.sin(a) * 90:.0f} l {math.cos(a + .3) * 14:.0f},{math.sin(a + .3) * 14:.0f} Z", "#cfe8ff", op=.8)
    s, _z = shot_hero("dorian", "dorian", h, dict(eyes="normal", mouth="smirk", brow="flat"), WL, x=420)
    g += s
    for (x1, y1, x2, y2) in ((120, 160, 520, 420), (700, 120, 300, 520), (80, 520, 560, 300), (740, 420, 360, 600)):
        g += P(f"M {x1},{y1} Q {(x1 + x2) / 2},{(y1 + y2) / 2 - 60} {x2},{y2}", stroke="#cfe8ff", sw=6, op=.8, flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 2, 40)])


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = gate(h, 3509, .5, .5, .8, .3)
    gy = h * .95
    g += repeat(aud(), [(130, gy - 10, .5), (680, gy - 10, .5, True)])
    g += glaives([(170, gy - 20, .5), (650, gy - 20, .5)], 640)
    g += F("iona", "iona", 410, gy + 8, .56, WL, dict(eyes="normal", mouth="grit", brow="angry"))
    g += rglow(500, gy - 280, 120, "#ffb860", .7)
    g += P(f"M 560,{gy - 290} L 640,{gy - 340}", stroke="#cfe8ff", sw=14, op=.9, flt="glow")
    g += speed_lines(500, gy - 280, W, h, n=36, r0=90, color="#fff", op=.4, seed=9)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 30)])


# ---------------------------------------------------------------- P10
def p10():
    h = 520
    g = gate(h, 3510, .5, .5, .84, .35)
    gy = h * .96
    g += repeat(aud(), [(150, gy, .3), (620, gy, .3, True), (700, gy - 10, .28, True)])
    g += MK(.3, 330, gy)
    g += F("dorian", "dorian", 450, gy, .3, WL, FLAT)
    g += win(150, 40, 500, 150, "TALLY", "#ffd56b")
    g += T(400, 130, "FINAL TALLY — 55%", 50, "#fff3c8", font="VT323", anchor="middle", flt="glow")
    g += tallybar(190, 150, 420, 55)
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = gate(h, 3511, .22, .5, .8, .2)
    gy = h * .95
    g += repeat(aud(), [(120, gy, .36), (240, gy - 6, .34), (680, gy, .36, True)])
    g += F("hask", "hask", 560, gy + 6, .44, WL, dict(eyes="normal", mouth="smirk", brow="flat"))
    g += speed_lines(400, h * .4, W, h, n=24, r0=300, color="#fff", op=.18, seed=11)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(30, 3, 46), (3, 3, 26)])


# ---------------------------------------------------------------- P12
def p12():
    h = 440
    g = gate(h, 3512, .07, .5, .9, .2)
    g += rglow(400, h * .4, 200, "#fff0c0", .6)
    g += win(140, 250, 520, 130, "HUD", "#6fb8ff")
    g += T(400, 335, "GATE: SEALING — 9 sec", 46, "#cfe8ff", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P13
def p13():
    h = 680
    g = gate(h, 3513, .12, .66, .8, .3)
    gy = h * .95
    g += shadow(380, gy, 130)
    g += F("iona", "iona", 380, gy, .66, WL, dict(eyes="normal", mouth="grit", brow="angry"))
    g += rglow(500, gy - 330, 150, "#ffb860", .8)
    g += speed_lines(520, gy - 330, W, h, n=36, r0=80, color="#ffe9b0", op=.45, seed=13)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P14
def p14():
    h = 560
    g = gate(h, 3514, .1, .72, .8, .35)
    g += shot_hand(h, "fist", x=560, y=140, s=3.4, ang=0, skin="#b8863a", lit=WL)[0]
    for i in range(5):
        g += P(f"M {520 + i * 24},{240 + i * 10} l {random.Random(i).randint(-30, 30)},{-60 - i * 20}", stroke="#ffcf6a", sw=3, op=.9, flt="glow")
    g += vignette(W, h, .55)
    return pt(h, g, zone="left", at=[(3, 8, 40), (3, 34, 40)])


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = gate(h, 3515, .12, .8, .8, .4)
    g += hd("iona", 330, h * .64, 1.5, dict(eyes="normal", mouth="grit", brow="angry", sweat=True), WL)
    g += rglow(700, h * .5, 160, "#ffb860", .5)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P16
def p16():
    h = 480
    g = gate(h, 3516, .12, .5, .8, .5)
    s, _z = shot_eyes(JK, h, JE(dict(eyes="wide", mouth="grit", brow="worried")), WL)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P17
def p17():
    h = 680
    g = gate(h, 3517, .14, .35, .8, .55)
    gy = h * .95
    g += repeat(aud(), [(560, gy - 10, .5, True), (700, gy - 30, .46, True), (470, gy - 40, .42, True)])
    g += glaives([(600, gy - 14, .5), (730, gy - 34, .46)], 640)
    g += MK(.62, 220, gy + 10)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(48, 3, 44)])


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = mood_bg("night", h, 3518) + dim(h, .1)
    g += MK(1.5, 600, 1560)
    g += hd("iona", 230, h * .56, 1.4, dict(eyes="normal", mouth="open", brow="angry"), NIGHT)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = gate(h, 3519, .34, .5, .8, .5)
    gy = h * .95
    g += F("dorian", "dorian", 190, gy, .5, NIGHT, dict(eyes="normal", mouth="grit", brow="angry"))
    g += MK(.52, 420, gy + 6)
    g += F("solenne", "solenne", 650, gy, .5, NIGHT, dict(eyes="normal", mouth="grit", brow="worried"))
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P20
def p20():
    h = 620
    g = gate(h, 3520, .3, .5, .8, .55)
    gy = h * .95
    g += rglow(400, gy - 250, 260, "#ffe6a8", .4)
    g += MK(.5, 400, gy, ) 
    g += glaives([(120, gy - 10, .3)], 560)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


def lw(x1, y1, x2, y2):
    """Last Watch shaft + blade between two points (a weapon, not a limb)."""
    return (P(f"M {x1},{y1} L {x2},{y2}", stroke="#2a2018", sw=10) + P(f"M {x1},{y1} L {x2},{y2}", stroke="#b8893a", sw=3)
            + P(f"M {x2},{y2} l {(x2 - x1) * .12:.0f},{(y2 - y1) * .12:.0f}", stroke="#e8f4ff", sw=9, flt="glow"))


# ---------------------------------------------------------------- P21
def p21():
    h = 700
    g = gate(h, 3521, .1, .72, .8, .35)
    gy = h * .95
    g += repeat(aud(), [(90, gy - 40, .44), (210, gy - 90, .38), (330, gy - 130, .34), (90, gy - 200, .3), (700, gy - 40, .44, True), (590, gy - 110, .36, True)])
    g += F("hask", "hask", 200, gy + 10, .52, WL, dict(eyes="normal", mouth="flat", brow="flat"))
    g += shadow(450, gy, 120)
    g += F("iona", "iona", 450, gy, .62, WL, BLOOD)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = gate(h, 3522, .1, .1, .8, .45)
    s, z = shot_close("iona", h, dict(eyes="normal", mouth="smirk", brow="angry", sweat=True), WL, side=1)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone=z, at=[(3, 5, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 720
    g = gate(h, 3523, .1, .7, .8, .3)
    gy = h * .95
    g += repeat(aud(), [(100, gy - 20, .5), (260, gy - 100, .36, False), (700, gy - 10, .5, True)])
    g += F("iona", "iona", 430, gy, .72, WL, BLOOD)
    for k, (a, b) in enumerate(((60, 120), (190, 250), (-20, 40))):
        g += P(f"M 150,{gy - 420 + k * 70} A 300,150 0 0 1 700,{gy - 380 + k * 40}", stroke="#ffe9b0", sw=5 - k, op=.7 - k * .15, flt="glow")
    g += speed_lines(430, gy - 300, W, h, n=40, r0=240, color="#fff", op=.3, seed=23)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P24
def p24():
    h = 600
    g = mood_bg("violet", h, 3524) + gate(h, 3524, .1, .8, .8, .55)[0:0]
    g += rglow(400, h * .5, 360, "#b48cff", .35)
    g += hd("iona", 380, h * .5, 1.3, dict(eyes="wide", mouth="cough", brow="worried", sweat=True), VIOL, rot=-6)
    g += P(f"M 780,{h * .95} L 470,{h * .78}", stroke="#d8d0c0", sw=12) + P(f"M 470,{h * .78} l -90,-34", stroke="#7ac8ff", sw=14, flt="glow")
    for i in range(3):
        g += ribbon(430 + i * 18, h * .78, 220 + i * 30, -100 + i * 18, "#c8a0ff", 6, .9)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 30)])


# ---------------------------------------------------------------- P25
def p25():
    h = 680
    g = gate(h, 3525, .1, .85, .8, .45)
    g += hd("iona", 320, h * .6, 1.4, dict(eyes="half", mouth="open", brow="soft", tears=False, sweat=True), WL)
    for i in range(3):
        g += ribbon(620 + i * 16, h * .8, 260 + i * 30, -95 + i * 14, "#b48cff", 6, .85)
    g += rglow(620, h * .8, 120, "#b48cff", .5)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 52)])


# ---------------------------------------------------------------- P26
def p26():
    h = 640
    g = gate(h, 3526, .1, .8, .8, .35)
    gy = h * .95
    g += F("iona", "iona", 230, gy, .62, WL, dict(eyes="normal", mouth="grit", brow="angry"))
    g += repeat(aud(), [(560, gy, .6, True)])
    g += glaives([(740, gy - 20, .6)], 640)
    g += rglow(430, gy - 300, 120, "#ffffff", .7)
    g += speed_lines(430, gy - 300, W, h, n=36, r0=80, color="#fff", op=.5, seed=26)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(55, 3, 30)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = gate(h, 3527, .1, .86, .8, .5)
    g += hd("iona", 340, h * .68, 1.5, dict(eyes="half", mouth="grit", brow="worried", sweat=True), WL, rot=8)
    g += P(f"M 700,{h * .7} L 520,{h * .78}", stroke="#d8d0c0", sw=12) + P(f"M 520,{h * .78} l -50,10", stroke="#7ac8ff", sw=14, flt="glow")
    for i in range(3):
        g += ribbon(500 + i * 14, h * .78, 240, -90 + i * 16, "#b48cff", 6, .85)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 720
    g = gate(h, 3528, .1, .1, .8, .45)
    s, _z = shot_hero("hask", "hask", h, dict(eyes="normal", mouth="flat", brow="flat"), WL, x=520)
    g += s
    g += P(f"M 700,{h} L 620,{h * .45}", stroke="#d8d0c0", sw=9) + P(f"M 620,{h * .45} l -14,-110", stroke="#7ac8ff", sw=14, flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 6, 44)])


# ---------------------------------------------------------------- P29
def p29():
    h = 480
    g = gate(h, 3529, .1, .5, .8, .55)
    s, _z = shot_eyes("iona", h, dict(eyes="normal", mouth="grit", brow="angry", sweat=True), WL)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P30
def p30():
    h = 700
    g = gate(h, 3530, .1, .1, .8, .45)
    g += hd("hask", 560, h * .4, 1.5, dict(eyes="wide", mouth="open", brow="angry"), WL, flip=True)
    g += hd("iona", 200, h * .82, 1.0, dict(eyes="normal", mouth="grit", brow="angry"), WL, rot=-10)
    g += lw(250, h * .92, 540, h * .37)
    g += rglow(545, h * .37, 120, "#fff", .8)
    g += speed_lines(545, h * .37, W, h, n=36, r0=70, color="#fff", op=.5, seed=30)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 30)])


def lantern(x, y, s=1.0, r=220):
    g = rglow(x, y, r * s, "#ffc860", .8)
    g += R(x - 16 * s, y - 24 * s, 32 * s, 48 * s, "#ffe6a8", stroke="#b8893a", sw=3 * s, flt="glow")
    g += P(f"M {x - 16 * s},{y - 24 * s} L {x + 16 * s},{y + 24 * s} M {x + 16 * s},{y - 24 * s} L {x - 16 * s},{y + 24 * s}", stroke="#b8893a", sw=1.5 * s, op=.6)
    return g


# ---------------------------------------------------------------- P31
def p31():
    h = 500
    g = gate(h, 3531, .1, .5, .8, .6)
    s, _z = shot_eyes("hask", h, dict(eyes="dead", mouth="open", brow="flat", hl=False), NIGHT)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="bottom", at=[(3, 66, 44), (52, 78, 44)])


# ---------------------------------------------------------------- P32
def p32():
    h = 640
    g = gate(h, 3532, .1, .7, .8, .35)
    gy = h * .95
    g += repeat(aud(), [(90, gy - 10, .44), (250, gy - 60, .36), (640, gy - 90, .34, True), (720, gy - 20, .44, True)])
    g += shadow(400, gy, 150)
    g += G(F("hask", "hask", 0, 0, 1, WL, dict(eyes="closed", mouth="flat")), 460, gy - 4, .42, rot=-70)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P33
def p33():
    h = 680
    g = loc_wick_hall(W, h, 3533) + dim(h, .35, "#0a1024")
    gy = h * .94
    g += shadow(260, gy, 110)
    g += F(JK, JF, 260, gy, .62, NIGHT, JE(dict(eyes="wide", mouth="open", brow="worried")))
    g += R(640, 0, 160, h, "#d8d0c0", stroke="#6a4a18", sw=4, op=.85) + R(628, 0, 14, h, "#d8b060")
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(48, 3, 30)])


# ---------------------------------------------------------------- P34
def p34():
    h = 680
    g = mood_bg("violet", h, 3534) + gate(h, 3534, .1, .3, .8, .5)
    g += hd("iona", 540, h * .66, 1.4, dict(eyes="half", mouth="smile", brow="soft", sweat=True), VIOL, rot=10)
    for i in range(3):
        g += ribbon(520 + i * 40, h * .88, 160, -90 + i * 25, "#b48cff", 5, .45)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top", at=[(3, 5, 34)])


# ---------------------------------------------------------------- P35
def p35():
    h = 560
    g = loc_wick_hall(W, h, 3535) + dim(h, .4, "#0a1024")
    s, z = shot_close(JK, h, JE(dict(eyes="wide", mouth="open", brow="worried")), NIGHT, side=1)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone=z)


# ---------------------------------------------------------------- P36
def p36():
    h = 520
    g = gate(h, 3536, .08, .75, .8, .45)
    g += shot_hand(h, "fist", x=580, y=100, s=3.0, skin="#b8863a", lit=WL)[0]
    g += vignette(W, h, .55)
    return pt(h, g, zone="left")


# ---------------------------------------------------------------- P37
def p37():
    h = 520
    g = loc_wick_hall(W, h, 3537) + dim(h, .45, "#0a1024")
    g += shot_hand(h, "open", x=300, y=90, s=3.0, ang=-30, lit=NIGHT)[0]
    g += vignette(W, h, .55)
    return pt(h, g, zone="right")


# ---------------------------------------------------------------- P38
def p38():
    h = 700
    g = gate(h, 3538, .1, .1, .8, .5)
    s, z = shot_close("iona", h, dict(eyes="half", mouth="smile", brow="worried", tears=True), WL, side=1)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone=z, at=[(3, 5, 44)])


# ---------------------------------------------------------------- P39
def p39():
    h = 480
    g = loc_wick_hall(W, h, 3539) + dim(h, .45, "#0a1024")
    s, _z = shot_eyes(JK, h, JE(dict(eyes="normal", mouth="frown", brow="worried", welling=True)), NIGHT)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P40
def p40():
    h = 560
    g = gate(h, 3540, .1, .5, .8, .5)
    g += lw(400, h, 400, h * .3)
    g += lantern(400, h * .22, 1.3)
    g += vignette(W, h, .6)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P41
def p41():
    h = 540
    g = loc_wick_hall(W, h, 3541) + dim(h, .45, "#0a1024")
    g += hd("dorian", 220, h * .68, 1.1, dict(eyes="normal", mouth="frown", brow="worried"), NIGHT)
    g += hd("solenne", 590, h * .7, 1.1, dict(eyes="normal", mouth="frown", brow="worried", tears=True), NIGHT, flip=True)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P42
def p42():
    h = 680
    g = gate(h, 3542, .1, .2, .8, .4)
    gy = h * .95
    g += repeat(aud(), [(560, gy - 20, .5, True), (690, gy - 60, .44, True), (470, gy - 80, .4, True)])
    g += glaives([(600, gy - 24, .5), (730, gy - 64, .44)], 640)
    g += F("iona", "iona", 190, gy, .6, WL, dict(eyes="half", mouth="open", brow="worried", sweat=True))
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(40, 3, 40), (40, 20, 40)])


# ---------------------------------------------------------------- P43
def p43():
    h = 700
    g = gate(h, 3543, .1, .5, .8, .4)
    g += hd("iona", 400, h * .86, 1.2, dict(eyes="half", mouth="grit", brow="worried", sweat=True), WL)
    g += lw(400, h * .8, 400, h * .16)
    g += lantern(400, h * .14, 1.8, 300)
    g += speed_lines(400, h * .14, W, h, n=40, r0=100, color="#ffe9b0", op=.35, seed=43)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(60, 40, 30)])


# ---------------------------------------------------------------- P44
def p44():
    h = 660
    g = gate(h, 3544, .1, .85, .8, .5)
    g += lantern(620, h * .4, 1.2, 260) + lw(620, h, 620, h * .45)
    g += hd("iona", 300, h * .66, 1.4, dict(eyes="closed", mouth="smile", brow="soft", sweat=True), WL, rot=10)
    g += vignette(W, h, .65)
    return pt(h, g, zone="top", at=[(3, 3, 42), (3, 20, 42)])


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = gate(h, 3545, .12, .5, .8, .45)
    gy = h * .95
    g += repeat(aud(), [(110, gy, .4), (230, gy - 20, .36), (570, gy - 20, .36, True), (690, gy, .4, True)])
    g += lw(400, gy, 400, h * .3) + lantern(400, h * .27, 1.5, 280)
    g += hd("iona", 330, gy - 30, .55, dict(eyes="closed", mouth="flat", brow="soft"), WL, rot=12)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = loc_wick_hall(W, h, 3546) + dim(h, .35, "#0a1024")
    g += R(250, 0, 300, h * .74, "#ffe6a8", op=.2, flt="blur14")
    s, _z = shot_back(JK, h, "#ffe3a0", x=400, s=1.5)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 640
    g = loc_wick_hall(W, h, 3547) + dim(h, .45, "#0a1024")
    s, z = shot_close(JK, h, JE(dict(eyes="normal", mouth="frown", brow="worried", tears=True)), NIGHT, side=-1)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="right", at=[(54, 6, 40)])


# ---------------------------------------------------------------- P48
def p48():
    h = 460
    g = loc_wick_hall(W, h, 3548) + dim(h, .5, "#0a1024")
    s, _z = shot_eyes(JK, h, JE(dict(eyes="normal", mouth="flat", brow="soft", welling=True)), NIGHT)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = gate(h, 3549, .1, .85, .8, .3)
    g += hd(JK, 260, h * .62, 1.3, JE(dict(eyes="half", mouth="flat", brow="worried", welling=True)), WL)
    g += shot_hand(h, "open", x=620, y=h * .78, s=2.6, ang=175, lit=WL, sleeve="#e8e4ec")[0]
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(48, 3, 46)])


# ---------------------------------------------------------------- P50
def p50():
    h = 560
    g = loc_wick_hall(W, h, 3550) + dim(h, .4, "#0a1024")
    g += R(330, 0, 140, h * .74, "#ffe6a8", op=.35, flt="blur6")
    g += lw(400, h * .74, 400, h * .3) + lantern(400, h * .27, 1.2, 240)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P51
def p51():
    h = 640
    g = loc_wick_hall(W, h, 3551) + dim(h, .45, "#0a1024")
    g += hd(JK, 520, h * .66, 1.25, JE(dict(eyes="half", mouth="frown", brow="worried", tears=True)), NIGHT, flip=True)
    g += hd("solenne", 230, h * .7, 1.2, dict(eyes="half", mouth="frown", brow="worried", tears=True), NIGHT)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 40), (54, 3, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = loc_wick_hall(W, h, 3552) + dim(h, .4, "#0a1024")
    gy = h * .94
    g += F("dorian", "dorian", 220, gy, .5, NIGHT, dict(eyes="normal", mouth="flat", brow="worried"))
    g += F(JK, JF, 600, gy, .55, NIGHT, JE(dict(eyes="half", mouth="grit", brow="angry")))
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 40), (54, 3, 40)])


# ---------------------------------------------------------------- P53
def p53():
    h = 520
    g = gate(h, 3553, .12, .5, .76, .25)
    g += wick_sil(h, 400, h * .16, .3, "#fff6dc")[0:0]
    gy = h * .95
    g += repeat(aud(), [(110, gy, .34), (210, gy - 8, .3), (600, gy - 8, .3, True), (700, gy, .34, True)])
    g += lw(400, gy, 400, h * .45) + lantern(400, h * .42, 1.3, 240)
    g += hd("iona", 345, gy - 20, .5, dict(eyes="closed", mouth="flat", brow="soft"), WL, rot=12)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 44), (3, 16, 44)])


# ---------------------------------------------------------------- P54
def p54():
    h = 620
    g = loc_wick_hall(W, h, 3554) + dim(h, .2, "#0a1024")
    gy = h * .95
    g += shadow(400, gy, 260)
    g += F("dorian", "dorian", 270, gy, .44, WL, FLAT)
    g += F(JK, JF, 400, gy + 8, .5, WL, JE(dict(eyes="normal", mouth="grit", brow="angry")))
    g += F("solenne", "solenne", 540, gy, .44, WL, SOFT)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P55
def p55():
    h = 480
    g = loc_wick_hall(W, h, 3555) + dim(h, .5, "#0a1024")
    s, _z = shot_eyes(JK, h, JE(dict(eyes="normal", mouth="flat", brow="flat", hl=False)), NIGHT)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P56
def p56():
    h = 800
    g = loc_wick_hall(W, h, 3556, .8) + R(0, 0, W, h, "#06203a", op=.5)
    rnd = random.Random(56)
    for i in range(40):
        x, y = rnd.randrange(0, 800, 40), rnd.randrange(0, 560, 40)
        g += R(x, y, 40, 40, "#9ad0ff", op=.06, stroke="#9ad0ff", sw=1)
    g += sil([(400, h * .97, .5)], "#05101c")
    g += vignette(W, h, .6)
    return pt(h, g, zone="split")
