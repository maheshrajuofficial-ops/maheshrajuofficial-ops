"""Chapter 37: Zenith. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, FLAT, SOFT, WORRY, WIDE, HARD, GOLDC, VIO)
from chapters.ch34 import win, tallybar
from cast.hush_forms import deepwarden, deepwarden_mask
from cast.tomorrow import capsize as _capsize
import random

JK = "jonah"
SZ = "severin_zenith"
WL = dict(rim="#ffe3a0", shade="#2a2244", amb="#b8a8d8", amb_t=.14, key="#fff4e0")
CALM = dict(eyes="half", mouth="flat", brow="soft")
GLD = "#d8b060"


def pt(*a, **k):
    return panel(*a, **k)


def heart(h, seed, glow=1.0):
    return loc_wick_heart(W, h, seed, glow)


def column(cx, ytop, ybot, w=150, head=True, hs=.9, seed=1):
    """Miriam's crystal column: a translucent faceted pillar with her sleeping face inside."""
    g = rglow(cx, (ytop + ybot) / 2, w * 2, "#fff0c0", .35)
    g += P(f"M {cx - w / 2},{ybot} L {cx - w / 2 + 10},{ytop + 30} L {cx},{ytop} L {cx + w / 2 - 10},{ytop + 30} L {cx + w / 2},{ybot} Z",
           "#cfe6ff", stroke="#fff6d8", sw=4, op=.55)
    if head:
        g += hd("miriam_crystal", cx, ytop + (ybot - ytop) * .38, hs, dict(eyes="closed", mouth="flat"), WL)
    rnd = random.Random(seed)
    for _ in range(5):
        x = cx + rnd.uniform(-w / 2, w / 2)
        g += P(f"M {x:.0f},{ytop + 40} L {x + rnd.uniform(-30, 30):.0f},{ybot}", stroke="#fff", sw=2, op=.5)
    g += P(f"M {cx - w / 2},{ybot} L {cx - w / 2 + 10},{ytop + 30} L {cx},{ytop} L {cx + w / 2 - 10},{ytop + 30} L {cx + w / 2},{ybot} Z",
           "#ffffff", op=.12)
    return g


def halo(cx, cy, r, n=7, rot=0.0, sc=1.0, col="#e8b64c"):
    """A ring of small Tally windows."""
    g = ""
    for i in range(n):
        a = rot + math.tau * i / n
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r * .35
        g += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({math.degrees(a) * .15:.0f})">'
              + R(-26 * sc, -16 * sc, 52 * sc, 32 * sc, "#fff8e0", rx=4, op=.85, stroke=col, sw=2.5, flt="glow")
              + R(-20 * sc, -8 * sc, 40 * sc, 3 * sc, col, op=.8) + R(-20 * sc, 0, 28 * sc, 3 * sc, col, op=.6) + "</g>")
    return g


def zen(x, gy, s, expr=None, rim=True):
    return F(SZ, SZ, x, gy, s, WL, expr or CALM)


def jfig(x, gy, s, expr=None):
    return F(JK, JK, x, gy, s, WL, expr or dict(eyes="normal", mouth="flat", brow="soft"))


def threads(cx, cy, n, seed, r0=380, col="#fff0b0", op=.7, w=2):
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        x0, y0 = cx + math.cos(a) * r0, cy + math.sin(a) * r0 * .9
        g += P(f"M {x0:.0f},{y0:.0f} Q {(x0 + cx) / 2 + rnd.uniform(-40, 40):.0f},{(y0 + cy) / 2 + rnd.uniform(-40, 40):.0f} {cx:.0f},{cy:.0f}",
               stroke=col, sw=w, op=op, flt="glow")
    return g


def inset(x, y, w, h, content, rot=0, border="#fff6d8"):
    cid = uid("ins")
    return (f'<g transform="translate({x},{y}) rotate({rot})"><defs><clipPath id="{cid}"><rect x="0" y="0" width="{w}" height="{h}"/></clipPath></defs>'
            f'<rect x="-6" y="-6" width="{w + 12}" height="{h + 12}" fill="#0a0614" stroke="{border}" stroke-width="3"/>'
            f'<g clip-path="url(#{cid})">{content}</g></g>')


# ---------------------------------------------------------------- P1
def p1():
    h = 760
    g = heart(h, 3701) + R(0, h * .86, W, h * .14, "#6a5a70", op=.9)
    g += column(400, 430, h * .9, 150, hs=.8, seed=2)
    g += rglow(400, 240, 260, "#fff6d8", .9)
    g += halo(400, 90, 190, 7, .4, 1.0)
    g += zen(400, 520, .5)
    g += speed_lines(400, 250, W, h, n=70, r0=200, color="#fff6d8", op=.4, seed=9)
    g += vignette(W, h, .45)
    return pt(h, g, zone="bottom", at=[(4, 86, 90)])


# ---------------------------------------------------------------- P2
def p2():
    h = 440
    g = mood_bg("dusk", h, 3702) + rglow(400, h * .5, 420, "#ffe9a8", .7)
    g += halo(400, h * .5, 330, 9, .2, 1.4) + halo(400, h * .5, 200, 6, 1.1, 1.1)
    g += particles(0, 0, W, h, n=40, color="#fff0b0", rmax=2.4, seed=5)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P3
def p3():
    h = 600
    g = heart(h, 3703)
    g += column(610, 190, h * .78, 130, hs=.7, seed=3)
    g += R(0, h * .84, W, h * .16, "#5a4a60")
    g += rglow(610, 150, 200, "#fff", .5)
    # doorway
    g += P(f"M 20,{h} L 20,150 Q 200,40 380,150 L 380,{h} Z", "#07040c")
    g += P(f"M 20,{h} L 20,150 Q 200,40 380,150 L 380,{h}", stroke=GLD, sw=5)
    g += shadow(200, h * .95, 120, .6)
    g += jfig(200, h * .96, .5)
    g += E(236, h * .62, 18, 12, "#d8a868", stroke="#6a4a24", sw=2)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = heart(h, 3704, .7)
    g += P(f"M 120,{h} L 160,0 L 640,0 L 680,{h} Z", "#cfe6ff", op=.35)
    s, zone = shot_close("miriam_crystal", h, dict(eyes="closed", mouth="flat"), WL, side=-1)
    g += s
    g += P(f"M 90,{h} L 300,0", stroke="#fff", sw=3, op=.4) + P(f"M 780,{h} L 560,0", stroke="#fff", sw=2, op=.4)
    g += R(0, 0, W, h, "#bfe0ff", op=.12)
    g += vignette(W, h, .5)
    return pt(h, g, zone="right")


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = heart(h, 3705)
    g += R(0, h * .82, W, h * .18, "#5a4a60")
    g += column(180, 330, h * .84, 110, hs=.6, seed=5)
    g += halo(560, 90, 130, 6, .8, .8)
    g += zen(560, 330, .32)
    g += shadow(130, h * .93, 50)
    g += jfig(300, h * .94, .26)
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 4, 44), (3, 20, 44)])


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = heart(h, 3706) + R(0, h * .6, W, h * .4, "#6a5a78", op=.85)
    g += threads(400, h * .7, 26, 6, r0=520, op=.55)
    g += shot_back("jonah", h, rim="#ffe3a0", x=260, s=1.3)[0]
    g += halo(600, 110, 140, 6, .6, .8) + zen(620, 300, .3)
    g += vignette(W, h, .45)
    return pt(h, g, zone="top", at=[(52, 3, 44), (52, 28, 44)])


# ---------------------------------------------------------------- P7
def p7():
    h = 720
    g = heart(h, 3707, .8) + rglow(560, 300, 340, "#fff6d8", .6)
    g += halo(560, 150, 220, 7, 2.0, 1.2)
    g += zen(560, h * 1.0, .72, dict(eyes="half", mouth="flat", brow="soft"))
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 6, 42)])


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = heart(h, 3708, .6) + rglow(540, 240, 300, "#fff6d8", .55)
    s, zone = shot_close(SZ, h, dict(eyes="half", mouth="smile", brow="soft"), WL, side=1)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(4, 40, 36)])


# ---------------------------------------------------------------- P9
def p9():
    h = 760
    g = mood_bg("sepia", h, 3709) + rglow(560, 200, 420, "#ffe0a0", .55)
    g += F_cap(h)
    g += inset(30, h - 250, 300, 210, mood_bg("sepia", 210, 3) + hd("severin", 150, 120, .75, dict(eyes="half", mouth="smirk"), GOLD))
    g += vignette(W, h, .55)
    return pt(h, g, zone="left", at=[(3, 4, 42)])


def F_cap(h):
    g = G(_capsize(.34), 600, h * .78)
    g += rglow(700, 90, 140, "#fff6d0", .9) + C(700, 90, 40, "#fff8e0", flt="glow")
    g += P("M 700,130 L 600,380", stroke="#fff0b0", sw=6, op=.5, flt="glow")
    return g


# ---------------------------------------------------------------- P10
def p10():
    h = 520
    g = mood_bg("dusk", h, 3710) + rglow(400, 200, 380, "#fff0c0", .5)
    s, z = shot_hand(h, "open", x=400, y=h * .45, s=3.0, glove=True, lit=WL)
    g += s + particles(0, 0, W, h, n=30, color="#ffe9b0", rmax=2.4, seed=10)
    g += vignette(W, h, .55)
    return pt(h, g)


# ---------------------------------------------------------------- P11
def p11():
    h = 760
    g = loc_pale(W, h, 3711) + dim(h, .3, "#2a1a10")
    rnd = random.Random(11)
    kids = []
    for i in range(13):
        x = 40 + i * 58 + rnd.uniform(-8, 8)
        y = h * .70 + (i % 3) * 22
        kids.append((x, y, .22 + (i % 3) * .05))
    g += sil(kids, "#1a1222", 300)
    for x, y, sc in kids:
        g += R(x + 12 * sc / .25 - 6, y - 60 * sc / .25 * .5, 7, 12, "#2a2230", stroke="#6a5a58", sw=1)
    g += mist(0, h * .6, W, 220, n=6, color="#8a7a9a", op=.25, seed=11)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(4, 3, 50), (4, 22, 50)])


# ---------------------------------------------------------------- P12
def p12():
    h = 680
    g = mood_bg("dusk", h, 3712) + dim(h, .3)
    pardon = R(0, 0, 300, 200, "#06101c") + win(10, 10, 280, 170, "TALLY", "#9ad0ff") + T(150, 110, "PARDON", 44, "#ffd56b", anchor="middle", flt="glow")
    lens = R(0, 0, 300, 200, "#0c0a18") + C(150, 100, 80, "#2a2a4a", stroke="#9ad0ff", sw=5) + C(150, 100, 40, "#9ad0ff", op=.3)
    for a in (0, 1.2, 2.4, 3.6, 5):
        lens += P(f"M 150,100 L {150 + math.cos(a) * 90:.0f},{100 + math.sin(a) * 90:.0f}", stroke="#fff", sw=2)
    watch = R(0, 0, 300, 200, "#0c0a18") + T(150, 115, "Watch him", 46, "#ff9a7a", anchor="middle", font="Georgia", flt="glow")
    g += inset(60, 50, 300, 200, pardon, -3) + inset(430, 150, 300, 200, lens, 2) + inset(120, 290, 300, 200, watch, -2)
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P13
def p13():
    h = 560
    g = mood_bg("dusk", h, 3713) + dim(h, .3)
    a = R(0, 0, 340, 170, "#06101c") + win(8, 8, 324, 154, "TALLY", "#9ad0ff") + T(170, 105, "Increase the draw.", 34, "#9ad0ff", anchor="middle", flt="glow")
    b = R(0, 0, 340, 170, "#10060c") + win(8, 8, 324, 154, "TALLY", "#ff9a7a") + T(170, 105, "Then exceed it.", 34, "#ff9a7a", anchor="middle", flt="glow")
    g += inset(50, 50, 340, 170, a, -2) + inset(400, 170, 340, 170, b, 3)
    g += rglow(400, 250, 300, "#ffd56b", .15) + vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 760
    g = mood_bg("white", h, 3714) + rglow(400, 80, 380, "#fff6d8", .9)
    g += G(_capsize(.3), 400, h * .98)
    for i in range(9):
        x = 100 + i * 75
        g += P(f"M {x},{h * .5:.0f} Q {(x + 400) / 2:.0f},{h * .25:.0f} 400,40", stroke="#fff6d8", sw=3, op=.6, flt="glow")
    g += particles(0, 0, W, h, n=40, color="#fff0b0", rmax=2.4, seed=14)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = mood_bg("dusk", h, 3715)
    g += P(f"M 520,0 L 470,{h * .35:.0f} L 540,{h * .6:.0f} L 500,{h}", stroke="#ffd56b", sw=22, op=.5, flt="blur6")
    g += P(f"M 520,0 L 470,{h * .35:.0f} L 540,{h * .6:.0f} L 500,{h}", stroke="#fff6d8", sw=6, flt="glow")
    s, zone = shot_bust("iona", h, dict(eyes="normal", mouth="grit", brow="angry"), WL, side=-1, s=1.5)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="right")


# ---------------------------------------------------------------- P16
def p16():
    h = 480
    g = mood_bg("dusk", h, 3716)
    s, z = shot_eyes(JK, h, dict(eyes="wide", mouth="flat", brow="worried"), WL)
    return pt(h, g + s + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P17
def p17():
    h = 520
    g = mood_bg("dusk", h, 3717) + rglow(400, 260, 300, "#9a7bff", .3)
    s, z = shot_hand(h, "fist", x=400, y=h * .45, s=3.2, lit=WL, skin="#e0c8b8")
    g += s + threads(400, h * .45, 14, 17, r0=420, col="#9a7bff", op=.5)
    return pt(h, g + vignette(W, h, .6))


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = loc_pipe_inside(W, h, 3718)
    g += rglow(400, h * .6, 260, "#ffd56b", .3)
    g += F("lily17", "lily4", 400, h * .86, .3, WL, SOFT)
    g += vignette(W, h, .55)
    return pt(h, g)


# ---------------------------------------------------------------- P19
def p19():
    h = 560
    g = mood_bg("warm", h, 3719) + dim(h, .35)
    g += win(80, 60, 640, 200, "FINAL TALLY", "#ffd56b")
    g += T(400, 150, "FINAL TALLY", 52, "#ffe9a8", anchor="middle", flt="glow") + tallybar(120, 180, 560, 74)
    g += T(400, 238, "74%  (STALLED)", 34, "#ff9a7a", anchor="middle", flt="glow")
    g += halo(400, 400, 300, 7, .5, 1.0)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P20
def p20():
    h = 580
    g = heart(h, 3720, .5)
    s, z = shot_close(JK, h, dict(eyes="normal", mouth="flat", brow="soft"), WL, side=-1)
    return pt(h, g + s + vignette(W, h, .5), zone="right")


# ---------------------------------------------------------------- P21
def p21():
    h = 1050
    g = heart(h, 3721)
    g += R(0, h * .86, W, h * .14, "#04020a", op=.95) + mist(0, h * .8, W, 260, n=8, color="#2a1a4a", op=.6, seed=21)
    g += deepwarden(400, h * 1.02, .75)
    g += E(400, h * .95, 420, 60, "#0a0618", op=.9)
    g += halo(400, 90, 180, 7, 1.0, .8)
    g += particles(0, 0, W, h, n=30, color="#c8a8ff", rmax=2.2, seed=21)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 2, 70)])


# ---------------------------------------------------------------- P22
def p22():
    h = 720
    g = heart(h, 3722)
    g += deepwarden(250, h * 1.05, .6)
    g += halo(600, 150, 140, 6, .3, .9) + zen(600, 470, .45)
    g += mist(0, h * .8, W, 200, n=6, color="#2a1a4a", op=.5, seed=22)
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = heart(h, 3723, .7)
    g += halo(560, 160, 200, 8, 3.1, 1.2)
    s, zone = shot_bust(SZ, h, dict(eyes="half", mouth="flat", brow="soft"), WL, side=1, s=1.3)
    g += s
    g += P("M 300,300 L 380,330", stroke="#e8b64c", sw=2, op=.6, flt="glow")
    g += R(250, 440, 120, 50, "#06101c", op=.85, stroke="#9ad0ff", sw=2, flt="glow") + T(310, 475, "BLINK", 28, "#9ad0ff", anchor="middle")
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(3, 4, 36), (3, 24, 40)])


# ---------------------------------------------------------------- P24
def p24():
    h = 760
    g = heart(h, 3724)
    dw = deepwarden(400, h * 1.05, .62)
    g += dw + G(repeat(dw, [(70, -12, 1), (-70, 8, 1)]), 0, 0, 1, op=.3)
    rnd = random.Random(24)
    for i in range(14):
        g += R(rnd.uniform(0, 700), rnd.uniform(60, h - 60), rnd.uniform(60, 200), 6, "#e8f4ff", op=.55)
    g += win(500, 70, 260, 60, "ADMIN", "#ffd56b") + T(630, 112, "BLINK STEP: DENIED", 24, "#ffd56b", anchor="middle")
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P25
def p25():
    h = 980
    g = heart(h, 3725)
    g += G(deepwarden(400, 0, .7), 400, 330, 1, rot=180) if False else ""
    dw = deepwarden(0, 0, .7)
    g += f'<g transform="translate(400,420) rotate(180)">{dw}</g>'
    for i in range(16):
        x = 90 + i * 40
        g += P(f"M {x},{h * .9:.0f} L {x + (400 - x) * .1:.0f},{h * .25:.0f}", stroke="#2a1a5a", sw=10, op=.7) + P(f"M {x},{h * .9:.0f} L {x + (400 - x) * .1:.0f},{h * .25:.0f}", stroke="#9a7bff", sw=2, op=.7)
    g += shot_impact(h, 400, 380, "#fff6d8")[0]
    g += mist(0, h * .7, W, 260, n=6, color="#2a1a4a", op=.5, seed=25)
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 86, 90)])


# ---------------------------------------------------------------- P26
def p26():
    h = 560
    g = mood_bg("dusk", h, 3726) + rglow(400, 200, 340, "#fff0c0", .5)
    s, z = shot_hand(h, "open", x=400, y=h * .5, s=3.0, ang=180, glove=True, lit=WL)
    g += s + halo(400, 110, 260, 8, .7, 1.0)
    return pt(h, g + vignette(W, h, .55))


# ---------------------------------------------------------------- P27
def p27():
    h = 560
    g = mood_bg("dusk", h, 3727) + rglow(560, 280, 300, "#9a7bff", .25)
    cx, cy = 520, 290
    g += C(cx, cy, 190, "#0a0614", stroke="#4a3a6a", sw=4)
    nodes = ["#2a2a3a"] * 7
    for i in range(8):
        a = -math.pi / 2 + math.tau * i / 8
        x, y = cx + math.cos(a) * 140, cy + math.sin(a) * 140
        if i == 0:
            g += C(x, y, 34, "#c8b8ff", flt="glow") + C(x, y, 18, "#fff", flt="glow")
            g += P(f"M {x - 50},{y - 20} Q {x},{y + 50} {x + 50},{y - 20} M {x - 50},{y + 20} Q {x},{y - 50} {x + 50},{y + 20}", stroke="#b8a8d8", sw=5)
        else:
            g += C(x, y, 28, "#16121f", stroke="#3a3350", sw=3)
    g += C(cx, cy, 36, "#0a0614", stroke="#4a3a6a", sw=3)
    return pt(h, g + vignette(W, h, .55), zone="left", at=[(3, 6, 38), (3, 30, 38)])


# ---------------------------------------------------------------- P28
def p28():
    h = 760
    g = heart(h, 3728)
    for k in range(3):
        g += P(f"M -20,{h * (.8 - k * .12):.0f} C 150,{h * (.4 - k * .05):.0f} 300,{h * .5:.0f} 470,{h * (.42 + k * .05):.0f}", stroke="#0c0820", sw=60 - k * 14)
        g += P(f"M -20,{h * (.8 - k * .12):.0f} C 150,{h * (.4 - k * .05):.0f} 300,{h * .5:.0f} 470,{h * (.42 + k * .05):.0f}", stroke="#9a7bff", sw=3, op=.6)
    g += halo(620, 220, 150, 7, 1.7, .9) + zen(630, 600, .5)
    for i in range(7):
        y = 280 + i * 40
        g += P(f"M 470,{y} L 340,{y + 60 - i * 8}", stroke="#fffbe8", sw=5, flt="glow") + P(f"M 440,{y - 20} L 380,{y + 30}", stroke="#ffd56b", sw=2)
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(3, 88, 60)])


# ---------------------------------------------------------------- P29
def p29():
    h = 740
    g = heart(h, 3729) + dim(h, .25, "#3a1008")
    g += deepwarden(260, h * 1.08, .6)
    g += halo(620, 80, 180, 7, .9, 1.0)
    for i, (tx, ty) in enumerate([(240, 380), (300, 480), (200, 560), (340, 330), (260, 620)]):
        g += P(f"M {620 + (i - 2) * 40},90 L {tx},{ty}", stroke="#fffbe8", sw=8, flt="glow")
        g += P(f"M {tx},{ty} q 20,-70 -10,-150", stroke="#9a7bff", sw=3, op=.8, flt="glow")
    g += particles(0, 0, W, h, n=24, color="#c8a8ff", rmax=2.4, seed=29)
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 90, 60)])


# ---------------------------------------------------------------- P30
def p30():
    h = 700
    g = mood_bg("violet", h, 3730)
    g += deepwarden_mask(400, h * .52, 1.25)
    g += rglow(400, h * .5, 330, "#9a7bff", .4)
    g += win(40, h - 150, 400, 100, "TIDECALL", "#9a7bff") + T(60, h - 80, "no Wracks in range.", 32, "#c8b8ff", flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P31
def p31():
    h = 720
    g = heart(h, 3731, .8) + rglow(560, 120, 300, "#fff6d8", .6)
    s, zone = shot_hero(SZ, SZ, h, dict(eyes="half", mouth="flat", brow="soft"), WL, x=580)
    g += halo(580, 90, 190, 7, 2.4, 1.0) + s + vignette(W, h, .5)
    return pt(h, g, zone=zone)


# ---------------------------------------------------------------- P32
def p32():
    h = 640
    g = mood_bg("dusk", h, 3732) + dim(h, .3) + deepwarden(400, h * 1.15, .45)
    rnd = random.Random(32)
    labels = ["GRAVITY: inverted", "BLINK STEP: disabled", "MERCY: removed", "FORM: denied", "ADMIN EDIT", "RULE 0: Keeper"]
    for i, t in enumerate(labels):
        x, y = rnd.uniform(20, 480), rnd.uniform(30, h - 120)
        g += f'<g transform="rotate({rnd.uniform(-10, 10):.0f} {x + 150:.0f} {y + 30:.0f})">' + win(x, y, 300, 62, "ADMIN", "#ffd56b") + T(x + 150, y + 52, t, 24, "#ffe9a8", anchor="middle") + "</g>"
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P33
def p33():
    h = 960
    g = heart(h, 3733) + shot_impact(h, 400, 460, "#e8d8ff")[0]
    g += deepwarden_mask(400, 400, .5)
    rnd = random.Random(33)
    for i in range(34):
        a = rnd.uniform(0, math.tau)
        r = rnd.uniform(120, 420)
        x, y = 400 + math.cos(a) * r, 460 + math.sin(a) * r * 1.1
        sz = rnd.uniform(14, 50)
        g += f'<g transform="translate({x:.0f},{y:.0f}) rotate({rnd.uniform(0, 360):.0f})">' + P(f"M 0,{-sz} L {sz * .6},{sz * .5} L {-sz * .5},{sz * .4} Z", "#14102a", stroke="#9a7bff", sw=2) + "</g>"
    for i in range(40):
        g += C(rnd.uniform(40, 760), rnd.uniform(60, h - 60), rnd.uniform(3, 9), "#1a1030", stroke="#9a7bff", sw=1.5)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 2, 80)])


# ---------------------------------------------------------------- P34
def p34():
    h = 780
    g = mood_bg("white", h, 3734) + R(0, 0, W, 110, "#cfe6ff", stroke="#fff6d8", sw=5, op=.8)
    g += speed_lines(400, h * .7, W, h, n=60, r0=120, color="#fff", op=.4, seed=34)
    j = jfig(400, 0, .45, dict(eyes="wide", mouth="open", brow="worried"))
    g += f'<g transform="translate(400,{h * .45}) rotate(180) translate(-400,0)">{j}</g>' if False else ""
    g += f'<g transform="translate(800,{h * .1 + 0}) rotate(180)">{jfig(400, 0, .45, dict(eyes="wide", mouth="open", brow="worried"))}</g>'
    g += repeat(P("M 0,0 L 20,30 L -10,40 Z", "#bfd0e8"), [(120, 500, 1.4), (680, 420, 1), (560, 650, 1.8), (200, 300, .8)])
    return pt(h, g + vignette(W, h, .45), zone="bottom", at=[(50, 88, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 740
    g = heart(h, 3735, .6) + R(0, h * .78, W, h * .22, "#8a9ab8", op=.8)
    s, z = shot_close(JK, h, dict(eyes="half", mouth="frown", brow="worried", tears=True), WL, side=0, tilt=-78)
    g += rglow(400, h * .5, 260, "#9a7bff", .3) + s
    g += particles(0, 0, W, h, n=26, color="#fff0b0", rmax=2.6, seed=35)
    return pt(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P36
def p36():
    h = 760
    g = loc_stairwell(W, h, 3736)
    gy = h * .93
    g += shadow(260, gy, 110) + shadow(560, gy, 110)
    g += F("dorian_armor", "dorian_armor", 250, gy, .52, FIRE, HARD)
    g += F("halloran", "halloran", 580, gy, .52, FIRE, HARD, flip=True)
    g += P("M 470,430 L 330,520", stroke="#c8d0e0", sw=6) + P("M 470,430 L 330,520", stroke="#fff", sw=2)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(3, 2, 42), (55, 14, 42)])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = loc_stairwell(W, h, 3737) + dim(h, .2, "#3a1008")
    s, zone = shot_bust("dorian_armor", h, HARD, FIRE, side=-1, s=1.5)
    g += s + shot_impact(h, 560, 300, "#ffd09a")[0]
    rnd = random.Random(37)
    for i in range(10):
        g += f'<g transform="translate({rnd.uniform(450, 760):.0f},{rnd.uniform(160, 460):.0f}) rotate({rnd.uniform(0, 360):.0f})">' + P("M 0,-30 L 8,20 L -6,16 Z", "#c8d0e0", stroke="#fff", sw=1.5) + "</g>"
    return pt(h, g + vignette(W, h, .5), zone="right", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = loc_stairwell(W, h, 3738) + dim(h, .35)
    g += hd("halloran", 340, h * .62, 1.5, dict(eyes="normal", mouth="grit", brow="angry"), FIRE, rot=-8)
    g += P(f"M 800,{h * .66:.0f} L 400,{h * .78:.0f} L 410,{h * .8:.0f} L 800,{h * .72:.0f} Z", "#c8d0e0", stroke="#fff", sw=2)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_stairwell(W, h, 3739) + dim(h, .3)
    s, zone = shot_close("dorian_armor", h, dict(eyes="half", mouth="frown", brow="soft"), FIRE, side=1)
    return pt(h, g + s + vignette(W, h, .5), zone=zone)


# ---------------------------------------------------------------- P40
def p40():
    h = 600
    g = loc_stairwell(W, h, 3740)
    g += rglow(570, h * .2, 300, "#fff6d8", .9) + R(520, h * .1, 100, h * .22, "#fff6d8", op=.9, flt="glow")
    g += shadow(300, h * .94, 80) + F("dorian_armor", "dorian_armor", 300, h * .94, .5, WL, FLAT)
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P41
def p41():
    h = 1000
    g = heart(h, 3741) + R(0, h * .84, W, h * .16, "#6a5a78", op=.9)
    g += threads(400, h * .9, 40, 41, r0=700, op=.6, w=3)
    g += f'<g transform="translate(330,{h * .93:.0f}) rotate(90)">{hd(JK, 0, 0, .6, dict(eyes="half", mouth="frown", brow="worried"), WL)}</g>'
    g += halo(570, 150, 190, 7, 1.0, 1.0) + zen(570, 560, .55)
    return pt(h, g + vignette(W, h, .5), zone="left", at=[(3, 4, 42), (3, 22, 42)])


# ---------------------------------------------------------------- P42
def p42():
    h = 760
    g = heart(h, 3742, .5) + dim(h, .3, "#10081e")
    g += f'<g transform="translate(400,{h * .6:.0f}) rotate(90)">{hd(JK, 0, 0, 1.2, dict(eyes="pin", mouth="open", brow="worried"), WL)}</g>'
    g += threads(400, h * .62, 70, 42, r0=760, op=.8, w=4)
    g += rglow(400, h * .62, 200, "#fff6d8", .6)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(2, 3, 96)])


def ring(cx, cy, col, n=8, crack=False, h=0):
    g = C(cx, cy, 200, "#0a0614", stroke=col, sw=5, flt="glow")
    for i in range(n):
        a = -math.pi / 2 + math.tau * i / n
        g += C(cx + math.cos(a) * 140, cy + math.sin(a) * 140, 32, col, flt="glow") + C(cx + math.cos(a) * 140, cy + math.sin(a) * 140, 14, "#fff")
    return g


# ---------------------------------------------------------------- P43
def p43():
    h = 520
    g = mood_bg("violet", h, 3743) + rglow(400, 260, 360, "#9a7bff", .5) + ring(400, 260, "#b898ff")
    g += speed_lines(400, 260, W, h, n=70, r0=230, color="#c8a8ff", op=.5, seed=43)
    return pt(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P44
def p44():
    h = 860
    g = mood_bg("violet", h, 3744)
    s, z = shot_eyes(JK, h, dict(eyes="wide", mouth="open", brow="worried", tears=True), WL)
    ghosts = ""
    for k, x, y, sc in (("maren", 110, 640, .5), ("otto", 400, 700, .5), ("imogen", 690, 640, .5), ("x_child", 250, 780, .4), ("x_citizen_m", 560, 790, .4)):
        ghosts += hd(k, x, y, sc, None, VIOL, rot=0)
    g += s + G(ghosts, 0, 0, 1, op=.4) + threads(400, 200, 30, 44, r0=420, col="#c8a8ff", op=.5)
    return pt(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 38, 92)])


# ---------------------------------------------------------------- P45
def p45():
    h = 660
    g = mood_bg("violet", h, 3745)
    s, z = shot_close(JK, h, dict(eyes="pin", mouth="grit", brow="worried", cracks=True), VIOL, side=0, tilt=12)
    g += s
    for i in range(7):
        x = 260 + i * 45
        g += P(f"M {x},{h * .3:.0f} l 14,40 l -12,36 l 16,50", stroke="#b898ff", sw=3, flt="glow")
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P46
def p46():
    h = 700
    g = heart(h, 3746, .8)
    s, z = shot_two(SZ, JK, h, dict(eyes="half", mouth="flat", brow="soft"), dict(eyes="pin", mouth="grit", brow="worried"), WL, swap=False)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 520
    g = mood_bg("violet", h, 3747) + R(0, h * .75, W, h * .25, "#6a5a78", op=.8)
    s, z = shot_hand(h, "fist", x=400, y=h * .52, s=3.0, lit=VIOL, skin="#d8c0b0")
    g += s
    for i in range(6):
        g += P(f"M {340 + i * 25},{h * .76:.0f} l 10,30 l -8,20", stroke="#b898ff", sw=3, flt="glow")
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P48
def p48():
    h = 460
    g = mood_bg("dusk", h, 3748) + dim(h, .3)
    g += win(60, 90, 680, 230, "FINAL TALLY", "#ffd56b") + T(400, 185, "FINAL TALLY", 50, "#ffe9a8", anchor="middle", flt="glow")
    g += tallybar(100, 220, 600, 74) + T(400, 295, "AWAITING SPARK", 32, "#ff9a7a", anchor="middle", flt="glow")
    g += R(0, 120, W, 4, "#fff", op=.25) + R(0, 260, W, 3, "#fff", op=.2)
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P49
def p49():
    h = 720
    g = heart(h, 3749, .6) + R(0, h * .8, W, h * .2, "#6a5a78", op=.8)
    g += column(660, 0, 300, 120, head=False, seed=49)
    s, z = shot_hand(h, "relaxed", x=300, y=h * .66, s=2.4, lit=WL, skin="#e0c8b8")
    g += s
    g += P(f"M 660,240 C 600,360 520,200 420,420 C 360,540 330,520 300,{h * .62:.0f}", stroke="#ffd56b", sw=5, flt="glow")
    g += P(f"M 660,240 C 600,360 520,200 420,420 C 360,540 330,520 300,{h * .62:.0f}", stroke="#fff6d8", sw=1.5)
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P50
def p50():
    h = 560
    g = mood_bg("dusk", h, 3750) + rglow(400, h * .5, 300, "#ffd56b", .15)
    s, z = shot_eyes(JK, h, dict(eyes="normal", mouth="flat", brow="soft", look=(4, 3), welling=True), WL)
    return pt(h, g + s + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P51
def p51():
    h = 520
    g = R(0, 0, W, h, "#0a0614")
    strips = [("june", None), ("iona", None), ("vesk", None), ("tom", None)]
    sh = 124
    for i, (k, _) in enumerate(strips):
        y = 4 + i * (sh + 3)
        left_head = i % 2 == 1
        cx = 150 if left_head else 650
        if k == "tom":
            from cast.tomorrow import tomorrow_bust
            c = G(tomorrow_bust(), cx, sh * .5 + 20, .26)
        else:
            c = hd(k, cx, sh * .5 + 10, .55, dict(eyes="normal", mouth="smile", brow="soft"), WL)
        g += inset(4, y, 792, sh, R(0, 0, 792, sh, "#18102a") + rglow(cx, 60, 160, "#9a7bff", .3) + c, 0, "#6a5a88")
    return pt(h, g, zone="top", at=[(3, 2, 56), (41, 25, 56), (3, 50, 56), (41, 75, 56)])


# ---------------------------------------------------------------- P52
def p52():
    h = 520
    g = mood_bg("dusk", h, 3752) + rglow(400, h * .5, 300, "#fff0c0", .2)
    s, z = shot_eyes(JK, h, dict(eyes="closed", mouth="flat", brow="soft"), WL)
    return pt(h, g + s + vignette(W, h, .6))


# ---------------------------------------------------------------- P53
def p53():
    h = 560
    g = mood_bg("white", h, 3753) + rglow(400, h * .45, 300, "#fff6d8", .6)
    s, z = shot_hand(h, "open", x=400, y=h * .5, s=3.0, lit=WL, skin="#e0c8b8")
    g += s + P(f"M 400,{h}  C 420,{h * .8:.0f} 380,{h * .7:.0f} 400,{h * .55:.0f}", stroke="#ffd56b", sw=4, flt="glow")
    g += particles(0, 0, W, h, n=24, color="#fff0b0", rmax=2.4, seed=53)
    return pt(h, g + vignette(W, h, .5))


# ---------------------------------------------------------------- P54
def p54():
    h = 460
    g = mood_bg("white", h, 3754) + rglow(400, h * .5, 280, "#fff6d8", .7)
    for r in (40, 90, 150, 220):
        g += E(400, h * .55, r, r * .25, "none", stroke="#ffe9a8", sw=2, op=.7 - r / 400)
    g += P(f"M 400,{h * .25:.0f} q -16,34 0,44 q 16,-10 0,-44 Z", "#e8f4ff", stroke="#9ad0ff", sw=2, flt="glow")
    return pt(h, g + vignette(W, h, .4))


# ---------------------------------------------------------------- P55
def p55():
    h = 500
    g = heart(h, 3755, .5)
    s, z = shot_close(JK, h, dict(eyes="normal", mouth="flat", brow="soft", welling=True), WL, side=0, tilt=-6)
    g += s + P(f"M 0,{h} L 140,0 L 260,0 L 150,{h} Z", "#cfe6ff", op=.3) + P(f"M 800,{h} L 640,0 L 520,0 L 660,{h} Z", "#cfe6ff", op=.3)
    g += R(0, 0, W, h, "#bfe0ff", op=.1)
    return pt(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P56
def p56():
    h = 700
    g = heart(h, 3756, .6) + R(0, h * .8, W, h * .2, "#5a4a60")
    g += P(f"M 480,{h} L 480,230 Q 620,110 760,230 L 760,{h} Z", "#fff6d8", op=.55, flt="blur6")
    g += shadow(620, h * .95, 100)
    g += F("solenne", "solenne", 620, h * .96, .5, WL, dict(eyes="normal", mouth="o", brow="worried"))
    g += f'<g transform="translate(150,{h * .88:.0f}) rotate(90)">{hd(JK, 0, 0, .3, dict(eyes="half", mouth="frown"), WL)}</g>'
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P57
def p57():
    h = 1250
    g = mood_bg("dusk", h, 3757) + rglow(400, h * .45, 420, "#9a7bff", .25)
    s, z = shot_close(JK, h, dict(eyes="closed", mouth="sob", brow="worried", tears=True), WL, side=0)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="bottom", at=[(10, 90, 80)])


# ---------------------------------------------------------------- P58
def p58():
    h = 700
    g = mood_bg("dusk", h, 3758) + hd("solenne", 560, h * .62, 1.1, dict(eyes="normal", mouth="smile", brow="worried", welling=True), WL)
    for pts_ in ("M 400,0 L 360,160 L 440,300 L 380,460 L 460,h", "M 360,160 L 180,220 L 100,380", "M 440,300 L 620,360 L 740,330", "M 380,460 L 260,560"):
        d = pts_.replace("h", str(h))
        g += P(d, stroke="#fff", sw=4, flt="glow") + P(d, stroke="#ff9a7a", sw=1.5)
    return pt(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 44), (4, 14, 44)])
