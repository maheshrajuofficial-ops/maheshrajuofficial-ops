"""Chapter 34: The Day The Pale Fell. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, crowd, lake, MK, tom, unwept, ribbon, standard, FLAT, SOFT,
                           WORRY, WIDE, HARD, SMIRK, GOLDC, VIO, WHITE, plain)
from chapters.ch30 import J, JE, knot
from chapters.ch31 import steam, jag
from chapters.ch32 import rhand, clipg
import random

JK, JF = "wren_tunic", "wren_exile"
SMILE = dict(eyes="normal", mouth="smile", brow="soft")
PIN = dict(eyes="pin", mouth="open", brow="worried")
DEAD = dict(eyes="dead", mouth="flat", brow="flat")
HALF = dict(eyes="half", mouth="flat", brow="flat")
SHOUT = dict(eyes="normal", mouth="open", brow="angry")
CRY = dict(eyes="normal", mouth="frown", brow="worried", tears=True)


def lt(mood):
    return light_for(mood) or VIOL


def pt(*a, **k):
    return panel(*a, **k)


def wick_sil(h, x=400, base=None, s=1.0, col="#fff6dc"):
    """Distant Wick spire glow."""
    b = base if base is not None else h * .7
    g = rglow(x, b - 300 * s, 260 * s, "#ffe9b0", .55)
    g += P(f"M {x - 22 * s} {b} L {x - 7 * s} {b - 300 * s} L {x} {b - 340 * s} L {x + 7 * s} {b - 300 * s} L {x + 22 * s} {b} Z", col, op=.95, flt="glow")
    return g


def win(x, y, w, h, title="", col="#9ad0ff"):
    g = R(x, y, w, h, "#06101c", rx=6, op=.88, stroke=col, sw=3, flt="glow")
    g += R(x + 6, y + 6, w - 12, 22, col, op=.25)
    if title:
        g += T(x + 16, y + 24, title, 20, col, font="VT323")
    return g


def window_text(x, y, w, hh, lines, col="#9ad0ff", size=48):
    g = win(x, y, w, hh, "", col)
    n = len(lines)
    for i, (t, c, sz) in enumerate(lines):
        g += T(x + w / 2, y + 40 + (hh - 40) * (i + 1) / (n + 1) + sz * .3, t, sz, c, font="VT323", anchor="middle", flt="glow")
    return g


def tallybar(x, y, w, pct, col="#ffd56b"):
    g = R(x, y, w, 26, "#0a0a14", stroke=col, sw=2)
    g += R(x + 3, y + 3, (w - 6) * pct / 100, 20, col, op=.9, flt="glow")
    return g


def gold_rift(h, seed=1):
    rnd = random.Random(seed)
    g = ""
    pts = [(300, 0)]
    y = 0
    while y < h * .62:
        y += rnd.uniform(40, 80)
        pts.append((400 + rnd.uniform(-90, 90), y))
    d = "M " + " L ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    g += rglow(400, h * .3, 420, "#ffd56b", .55)
    g += P(d, stroke="#fff3c8", sw=26, op=.5, flt="blur14") + P(d, stroke="#fff8e0", sw=7, flt="glow")
    for a, b in pts[1:]:
        g += P(f"M {a:.0f},{b:.0f} L {a + rnd.uniform(-140, 140):.0f},{b + rnd.uniform(10, 70):.0f}", stroke="#ffe9a0", sw=3, op=.8)
    return g


def city_far(h, hy, seed=1, col="#120c1a", glow="#ffb860"):
    rnd = random.Random(seed)
    g = ""
    x = -20
    while x < W + 20:
        bw = rnd.uniform(30, 70)
        bh = rnd.uniform(40, 130)
        g += R(x, hy - bh, bw, bh + 600, col)
        if rnd.random() < .5:
            g += R(x + bw * .3, hy - bh * .6, 6, 9, glow, op=.8)
        x += bw - 2
    return g


def dome_arcs(cx, base, rx, ry, col="#9ab8ff", op=.7, n=5):
    g = ""
    for i in range(n):
        k = 1 - i * .14
        g += P(f"M {cx - rx * k:.0f},{base} A {rx * k:.0f},{ry * k:.0f} 0 0 1 {cx + rx * k:.0f},{base}", stroke=col, sw=3 - i * .3, op=op * (1 - i * .12), flt="glow")
    g += P(f"M {cx - rx:.0f},{base} A {rx:.0f},{ry:.0f} 0 0 1 {cx + rx:.0f},{base} Z", col, op=.08)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 700
    g = lake(h, 3401, "dusk", .5)
    g += dim(h, .15)
    g += hd("kit", 420, h * .84, .62, SOFT, lt("lake"))
    g += hd("solenne", 220, h * .72, 1.25, SMILE, lt("lake"))
    g += hd("moth", 610, h * .74, 1.0, dict(eyes="wide", mouth="o", brow="worried"), lt("lake"), flip=True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 34), (36, 3, 40), (56, 17, 40), (36, 30, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 620
    g = loc_war_room(W, h, 3402)
    L = lt("dusk")
    g += G(reuse("tom34", (), lambda: __import__("cast.tomorrow", fromlist=["tomorrow"]).tomorrow(1)), 700, h * .66, .33)
    xs = [(90, "iona", HARD), (225, "dorian", FLAT), (360, "jonah", SOFT), (495, "june", SOFT), (620, "solenne", SOFT)]
    for x, k, e in xs:
        g += hd(k if k != "jonah" else JK, x, h * .78, .5, JE(e) if k == "jonah" else e, L)
    g += R(0, h * .86, W, h * .14, "#1a1008", op=.9)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = loc_lanthorn(W, h, 3403)
    g += dim(h, .55, "#1a0e18")
    g += gold_rift(h, 3)
    g += city_far(h, h * .74, 4, "#0c0810")
    g += R(0, h * .74, W, h * .26, "#0a0710")
    g += speed_lines(400, h * .3, W, h, n=60, r0=200, color="#ffe9a0", op=.3, seed=3)
    g += vignette(W, h, .55)
    return pt(h, g, zone="bottom", at=[(8, 5, 30), (30, 66, 66)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = loc_lanthorn_street(W, h, 3404)
    g += dim(h, .3, "#2a1a08")
    g += rglow(400, 0, 500, "#ffd56b", .55)
    g += R(0, 0, W, h, "#ffd56b", op=.08)
    g += hd("x_citizen_f", 230, h * .78, 1.25, dict(eyes="wide", mouth="open", brow="worried"), lt("gold"), rot=-8)
    g += hd("x_citizen_m", 600, h * .84, 1.0, dict(eyes="wide", mouth="o", brow="worried"), lt("gold"), rot=7, flip=True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P5
def p5():
    h = 440
    g = mood_bg("gold", h, seed=3405)
    g += dim(h, .5, "#0a0610")
    g += rglow(400, h * .5, 380, "#ffd56b", .35)
    g += win(130, 110, 540, 220, "COUNTDOWN", "#ffd56b")
    g += T(400, 200, "4 DAYS", 76, "#8a7a50", font="VT323", anchor="middle", op=.6)
    g += P("M 250,185 L 550,195", stroke="#ff5a4a", sw=5, op=.8)
    g += T(400, 290, "NOW.", 100, "#fff3c8", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P6
def p6():
    h = 600
    g = loc_pale(W, h, seed=3406, horizon=.7)
    g += dim(h, .2, "#0a0618")
    g += dome_arcs(400, h * .7, 620, 430, "#b8c8ff", .8)
    g += repeat(R(0, 0, 3, 90, "#fff", op=.7), [(210, h * .3), (330, h * .22), (520, h * .26), (640, h * .36)])
    for i in range(4):
        g += P(f"M {120 + i * 180},{h * .5 - i * 14} l 40,-10 l -10,24 l 50,-6", stroke="#fff", sw=2.5, op=.7, flt="glow")
    g += sil([(80, h * .95, .5), (160, h * .96, .55), (650, h * .96, .55), (730, h * .95, .5)], "#0c0814")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P7
def p7():
    h = 600
    g = loc_lanthorn(W, h, 3407, .66)
    g += dim(h, .3, "#10142a")
    hy = h * .66
    # the dome, sinking: arcs cut off by the ground
    g += dome_arcs(400, hy + 60, 560, 330, "#b8c8ff", .6, n=3)
    g += R(0, hy + 40, W, h - hy, "#1c1424")
    g += R(0, hy + 40, W, 40, "#2a2038", op=.8)
    for i in range(6):
        x = 100 + i * 120
        g += P(f"M {x},{hy + 40} l 0,-{80 + (i % 3) * 30}", stroke="#b8c8ff", sw=3, op=.6, flt="glow")
    g += mist(0, hy, W, 60, n=5, color="#9aa8d8", op=.3, seed=7)
    g += particles(0, hy - 200, W, 220, n=30, color="#cfe0ff", rmax=2, seed=7)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P8
def p8():
    h = 1200
    g = loc_outer_ward(W, h, 3408, .52)
    hy = h * .52
    g += dim(h, .15, "#0a0620")
    g += wick_sil(h, 400, hy - 40, 1.7)
    g += city_far(h, hy + 10, 9, "#0e0a1a", "#ffd98a")
    # black tide and ground
    g += R(0, hy + 20, W, h - hy, "#07050f")
    g += P(f"M 0,{hy + 60} Q 200,{hy + 20} 400,{hy + 70} T 800,{hy + 50} L 800,{h} L 0,{h} Z", "#0b0716")
    rnd = random.Random(8)
    for i in range(26):
        y = hy + 80 + i * 24
        g += P(f"M {rnd.uniform(0, 600):.0f},{y} q 60,-8 {rnd.uniform(80, 220):.0f},0", stroke="#6a5aff", sw=2, op=.25)
    pl = []
    for i in range(46):
        t = rnd.random()
        y = hy + 90 + t * (h - hy - 160)
        pl.append((rnd.uniform(30, 770), y, .12 + .42 * t, rnd.random() < .5))
    pl.sort(key=lambda p: p[1])
    g += repeat(murmur(1, -1), pl[:30])
    g += repeat(wail(1), [(p[0], p[1], p[2] * .6, p[3]) for p in pl[30:38]])
    g += repeat(dirge(1), [(p[0], p[1], p[2] * .35, p[3]) for p in pl[38:42]])
    g += mist(-40, hy + 30, W + 80, 140, n=7, color="#4a3a8a", op=.3, seed=8, rmin=80, rmax=200)
    g += particles(0, 0, W, h, n=70, color="#c9a5ff", rmax=2.4, seed=8)
    g += vignette(W, h, .7)
    return pt(h, g, zone="top", at=[(5, 3, 52)])


# ---------------------------------------------------------------- P9
def p9():
    h = 700
    g = loc_rooftops(W, h, 3409, 3, "#ffe9b8")
    g += dim(h, .1, "#fff6e0")
    g += wick_sil(h, 250, h * .6, 1.6)
    s, _z = shot_hero("severin", "severin", h, dict(eyes="normal", mouth="flat", brow="flat"), lt("white"), x=590)
    g += s
    g += R(380, h * .86, 420, 22, "#d8d0c0", stroke="#6a6458", sw=3) + R(380, h * .88, 420, h, "#a8a090")
    for bx in range(400, 800, 50):
        g += R(bx, h * .7, 12, h * .16, "#c8c0b0", stroke="#6a6458", sw=2)
    g += R(380, h * .7, 420, 12, "#d8d0c0", stroke="#6a6458", sw=2)
    g += vignette(W, h, .4)
    return pt(h, g, zone="left", at=[(3, 6, 44), (3, 34, 44)])


# ---------------------------------------------------------------- P10
def p10():
    h = 680
    g = loc_lanthorn_street(W, h, 3410)
    g += dim(h, .3, "#10142a")
    L = lt("white")
    g += hd("x_citizen_f", 200, h * .78, 1.1, PIN, L)
    g += hd("x_citizen_m", 610, h * .8, 1.1, DEAD, L, flip=True)
    rnd = random.Random(10)
    for x0 in (200, 610):
        for i in range(5):
            xx = x0 + rnd.uniform(-60, 60)
            g += P(f"M {xx:.0f},{h * .66:.0f} C {xx + rnd.uniform(-50, 50):.0f},{h * .5:.0f} {400 + rnd.uniform(-80, 80):.0f},{h * .3:.0f} {400 + rnd.uniform(-30, 30):.0f},{h * .02:.0f}", stroke="#b48cff", sw=3.5, op=.8, flt="glow")
    g += rglow(400, 0, 260, "#b48cff", .5)
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P11
def p11():
    h = 520
    g = loc_lanthorn(W, h, 3411, .75)
    g += dim(h, .3, "#10142a")
    g += win(150, 60, 500, 170, "TALLY", "#ffd56b")
    g += T(400, 150, "FINAL TALLY — 41%", 50, "#fff3c8", font="VT323", anchor="middle", flt="glow")
    g += tallybar(190, 175, 420, 41)
    g += P("M 400,230 L 400,290", stroke="#ffd56b", sw=3, op=.7)
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom")


def tomo(x, gy, s, flip=False):
    from cast.tomorrow import tomorrow as _t
    g = G(reuse("tom34", (), lambda: _t(1)), x, gy, s)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


# ---------------------------------------------------------------- P12
def p12():
    h = 680
    g = loc_granary(W, h, 3412)
    g += dim(h, .25, "#10081c")
    g += T(40, 130, "NOW", 130, "#ffd56b", font="VT323", op=.9, flt="glow") + rglow(150, 100, 220, "#ffd56b", .35)
    g += crowd(34, 20, 780, h * .98, .9, 12, "#0c0812", rows=3)
    g += shadow(250, h * .8, 90)
    g += F(JK, JF, 250, h * .8, .5, lt("white"), JE())
    g += vignette(W, h, .5)
    return pt(h, g, zone="right", at=[(48, 6, 48), (48, 30, 48)])


# ---------------------------------------------------------------- P13
def p13():
    h = 600
    g = lake(h, 3413, "dusk")
    g += dim(h, .3)
    g += hd("vesk", 250, h * .62, 1.5, SOFT, lt("dusk"))
    g += hd("mags", 610, h * .74, 1.0, FLAT, lt("dusk"), flip=True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = R(0, 0, W, h, "#1a110a") + vgrad(W, h, [(0, "#2a1a10"), (1, "#0c0806")])
    g += R(0, 90, W, 130, "#5a3a20", stroke="#1a0e06", sw=4) + R(0, 96, W, 14, "#8a6038", op=.6)
    g += T(60, 180, "I. NO ONE IS SNUFFED.", 62, "#e8c890", font="VT323", op=.9)
    g += rglow(300, 160, 260, "#ffb060", .25)
    g += hd("vesk", 560, h * .74, 1.45, dict(eyes="normal", mouth="flat", brow="soft"), lt("dusk"))
    g += P("M 120,620 L 330,190", stroke="#6a4a2a", sw=10) + C(330, 188, 9, "#8a6a3a")
    g += vignette(W, h, .55)
    return pt(h, g, zone="left", at=[(3, 40, 40)], drop=())


# ---------------------------------------------------------------- P15
def p15():
    h = 760
    g = lake(h, 3415, "dusk", .45)
    g += dim(h, .25)
    g += crowd(30, 20, 780, h * .96, .8, 15, "#0c0812", rows=3)
    g += unwept([(120, 560, .28), (210, 580, .3), (620, 570, .3), (700, 560, .28), (540, 600, .3)])
    g += tomo(400, h * .9, .52)
    g += mist(0, h * .8, W, 120, n=5, color="#6a5aa8", op=.3, seed=15)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 46)])


# ---------------------------------------------------------------- P16
def p16():
    h = 500
    g = loc_spill(W, h, 3416, .55)
    g += city_far(h, h * .52, 16, "#1a1224", "#ffd98a") + wick_sil(h, 400, h * .52, .5)
    gy = h * .98
    ranks = [(x, h * (.78 + .03 * (i % 3)), .24, False) for i, x in enumerate(range(40, 780, 38))]
    g += unwept([(x, y, .22) for x, y, s, f in ranks[:12]])
    g += crowd(18, 30, 770, h * .9, .9, 16, "#0e0a14", rows=2)
    L = lt("white")
    for k, f, x, sc in (("solenne", "solenne", 250, .27), ("dorian_armor", "dorian_armor", 330, .27), ("iona", "iona", 470, .25), (JK, JF, 400, .3)):
        g += F(k, f, x, h * (.9 if k != JK else .94), sc, L, JE() if k == JK else None)
    g += hd("vesk", 60, h * .9, .22, SOFT, lt("dusk")) + hd("kit", 120, h * .93, .17, SOFT, lt("dusk"))
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 46)])


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_outer_ward(W, h, 3417, .58)
    g += sil([(90, h * .9, .75), (160, h * .93, .7), (640, h * .92, .72), (710, h * .9, .75), (250, h * .96, .8), (540, h * .96, .8)], "#120c1c")
    g += repeat(wail(1), [(400, h * .8, .6)])
    g += shadow(400, h * .8, 90)
    g += repeat(murmur(1, -1), [(110, h * .7, .3), (700, h * .72, .3, True)])
    g += sil([(330, h * .92, 1.0), (390, h * .93, 1.1), (440, h * .92, .75)], "#1c1424")
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P18
def p18():
    h = 700
    g = loc_outer_ward(W, h, 3418, .55)
    g += repeat(wail(1), [(560, h * .74, .75, True)])
    g += sil([(130, h * .93, 1.0), (190, h * .94, 1.1), (240, h * .93, .75)], "#1c1424")
    g += tomo(380, h * .95, .46)
    g += unwept([(430, h * .93, .42), (500, h * .94, .42), (310, h * .95, .4), (560, h * .96, .4)])
    g += shot_impact(h, 560, h * .6, "#c9b8ff")[0]
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 36)])


# ---------------------------------------------------------------- P19
def p19():
    h = 620
    g = loc_outer_ward(W, h, 3419, .6)
    g += repeat(murmur(1, -1), [(90, h * .72, .45), (190, h * .76, .5), (60, h * .8, .4)])
    g += G(reuse("hu34", (), lambda: hush()), 520, h * .95 - 965 * .55, .55)
    g += hd("x_child", 470, h * .62, .45, dict(eyes="dead", mouth="flat", brow="flat"), lt("violet"), rot=12)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 700
    g = lake(h, 3420, "night", .5)
    g += dim(h, .25)
    g += repeat(murmur(1, -1), [(560, h * .98, 1.05)])
    g += hd("x_citizen_f", 200, h * .68, 1.25, dict(eyes="closed", mouth="flat", brow="soft"), lt("lake"))
    g += mist(300, h * .3, 400, 260, n=6, color="#dfe8ff", op=.35, seed=20)
    g += particles(300, h * .3, 400, 300, n=30, color="#e8f0ff", rmax=2.5, seed=20)
    g += vignette(W, h, .5)
    return pt(h, g, zone="split", at=[(3, 3, 50), (3, 14, 50), None, None])


# ---------------------------------------------------------------- P21
def p21():
    h = 700
    g = loc_outer_ward(W, h, 3421, .62)
    g += sil([(80, h * .9, .5), (180, h * .93, .5), (680, h * .92, .5), (750, h * .9, .5)], "#120c1c")
    g += R(0, h * .82, 480, h * .2, "#2a2230", stroke="#0a0810", sw=3) + P(f"M 0,{h * .82} l 60,-24 l 40,12 l 80,-18 l 60,20 l 90,-8 l 150,18", "#2a2230", stroke="#0a0810", sw=3)
    s, _z = shot_hero("iona", "iona", h * .92, SHOUT, lt("dusk"), x=270)
    g += s
    g += vignette(W, h, .5)
    return pt(h, g, zone="right", at=[(52, 6, 44)])


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = loc_outer_ward(W, h, 3422, .6)
    g += dim(h, .25)
    L = lt("dusk")
    g += hd("x_vigil", 150, h * .72, 1.0, WIDE, L)
    g += hd("x_vigil", 360, h * .8, .75, WIDE, L, flip=True)
    g += hd("iona", 640, h * .72, 1.2, SMIRK, L, flip=True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 48), (50, 3, 46)])


# ---------------------------------------------------------------- P23
def p23():
    h = 760
    g = loc_outer_ward(W, h, 3423, .55, False)
    g += dim(h, .2, "#2a1020")
    g += rglow(400, h * .62, 560, "#ffc8a0", .55)
    L = lt("dawn")
    g += sil([(80, h * .93, .8), (160, h * .95, .85), (250, h * .94, .8), (560, h * .95, .85), (650, h * .94, .8), (740, h * .93, .8)], "#2a1c2c")
    g += shadow(400, h * .96, 110)
    g += F("solenne", "solenne", 400, h * .96, .62, L, dict(eyes="normal", mouth="frown", brow="soft"))
    g += particles(100, h * .3, 600, h * .6, n=50, color="#ffd8a0", rmax=3, seed=23)
    g += vignette(W, h, .45)
    return pt(h, g, zone="top", at=[(3, 3, 36), (3, 12, 36)])


# ---------------------------------------------------------------- P24
def p24():
    h = 620
    g = loc_lanthorn_street(W, h, 3424)
    g += dim(h, .2, "#2a1020")
    g += crowd(16, 20, 780, h * .98, 1.0, 24, "#241828", rows=2)
    g += hd("x_citizen_f", 300, h * .66, 1.35, dict(eyes="wide", mouth="o", brow="worried"), lt("dawn"))
    g += hd("solenne", 650, h * .8, .6, CRY, lt("dawn"), flip=True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(30, 3, 66)])


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = loc_lanthorn_street(W, h, 3425)
    g += dim(h, .35, "#2a1020") + rglow(400, h * .5, 400, "#ffc8a0", .35)
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="angry", tears=True), lt("dawn"), side=-1)
    g += s
    g += vignette(W, h, .5)
    return pt(h, g, zone="right")


def mkh(s, x, hy, op=None):
    """Maelstrom Knight placed so its head sits near (x, hy)."""
    return MK(s, x, hy - 20 * s + 965 * s, op)


def roll(x, y, s=1.0, glow=False):
    g = E(0, 0, 40, 26, "#c8884a", stroke="#6a3c18", sw=3) + P("M -22,-6 Q 0,-20 22,-6", stroke="#e8b878", sw=3, op=.8)
    g += P("M -10,-14 L -4,6 M 6,-16 L 10,4", stroke="#7a4a20", sw=2, op=.6)
    if glow:
        g = rglow(0, 0, 90, "#ffcf8a", .4) + g
    return G(g, x, y, s)


# ---------------------------------------------------------------- P26
def p26():
    h = 720
    g = loc_outer_ward(W, h, 3426, .56)
    g += repeat(dirge(1), [(630, h * .68, .55, True)])
    g += mkh(1.15, 560, h * .45)
    g += hd("x_citizen_f", 200, h * .8, 1.05, dict(eyes="wide", mouth="o", brow="worried"), lt("violet"))
    g += hd("x_child", 320, h * .9, .6, dict(eyes="wide", mouth="flat", brow="worried"), lt("violet"))
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P27
def p27():
    h = 620
    g = loc_lanthorn_street(W, h, 3427)
    g += dim(h, .25, "#10081c")
    g += crowd(14, 20, 780, h * .98, .75, 27, "#1c1424", rows=2)
    L = lt("dusk")
    for x, y, sc, fl in ((220, h * .74, 1.1, False), (560, h * .78, .95, True)):
        g += hd("x_citizen_f", x, y, sc, dict(eyes="normal", mouth="open", brow="angry"), L, flip=fl)
        lx = x + (110 if not fl else -110)
        g += P(f"M {lx},{y + 80} l 0,40", stroke="#3a2a1a", sw=4) + E(lx, y + 140, 16, 22, "#ffd98a", stroke="#6a4a1a", sw=2) + rglow(lx, y + 140, 110, "#ffb860", .55)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(30, 3, 66)])


# ---------------------------------------------------------------- P28
def p28():
    h = 680
    g = loc_tinder_market(W, h, 3428)
    g += dim(h, .35, "#1a0a2a")
    g += repeat(wail(1), [(120, h * .62, .4)])
    g += R(0, h * .86, W, h * .14, "#2a1a10", stroke="#0a0604", sw=3)
    g += hd("maren", 480, h * .66, 1.25, dict(eyes="normal", mouth="smile", brow="flat"), lt("violet"))
    g += P("M 400,520 q 80,40 160,0 l 6,30 q -86,36 -170,0 z", "#b4202a", op=.95)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P29
def p29():
    h = 520
    g = loc_tinder_alley(W, h, 3429)
    g += dim(h, .35, "#1a0a2a")
    g += shot_impact(h, 400, h * .45, "#b8a0ff")[0]
    g += repeat(wail(1), [(400, h * 1.08, 1.0)])
    g += vignette(W, h, .6)
    return pt(h, clipg(h, dutch(g, h, -6)), zone="top")


# ---------------------------------------------------------------- P30
def p30():
    h = 700
    g = loc_tinder_alley(W, h, 3430)
    g += dim(h, .3, "#1a0a2a")
    g += rglow(380, h * .5, 360, "#c9b8ff", .5)
    g += mkh(1.2, 330, h * .3)
    g += P(f"M 520,{h * .12} L 300,{h * .95}", stroke="#8a7a9a", sw=10) + P(f"M 530,{h * .1} l 60,40 l -30,50 z", "#cfd0e0", stroke="#4a3a5a", sw=3)
    rnd = random.Random(30)
    for i in range(18):
        a = rnd.uniform(0, 6.28)
        r0 = rnd.uniform(40, 200)
        g += P(f"M 400,{h * .6} l {math.cos(a) * r0:.0f},{math.sin(a) * r0:.0f}", stroke="#2a1a4a", sw=rnd.uniform(6, 16), op=.8)
    g += shot_impact(h, 400, h * .6, "#e8d8ff")[0]
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = loc_tinder_market(W, h, 3431)
    g += dim(h, .5, "#06061a")
    g += mkh(1.5, 520, h * .3)
    g += hd("maren", 190, h * .78, .85, dict(eyes="normal", mouth="flat", brow="soft"), lt("night"))
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P32
def p32():
    h = 640
    g = loc_tinder_market(W, h, 3432)
    g += dim(h, .35, "#1a0a2a")
    s, z = shot_close("maren", h, dict(eyes="wide", mouth="tiny", brow="soft", welling=True), lt("dusk"), side=1, tilt=5)
    g += s
    g += vignette(W, h, .5)
    return pt(h, g, zone="left")


# ---------------------------------------------------------------- P33
def p33():
    h = 640
    g = void_bg(W, h, 33) + dim(h, .2, "#06061a")
    g += rglow(400, h * .5, 420, "#7a5aff", .25)
    g += mkh(3.0, 400, h * .45)
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="top", at=[(3, 3, 44), (3, 76, 52)])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = loc_bakery(W, h, 3434, False)
    g += dim(h, .2, "#1a0a2a")
    g += rglow(600, h * .7, 200, "#ffcf8a", .4)
    g += rhand(500, h * .72, 1.5, 1, -90, "open", lt("dusk"), arm=300, sleeve="#6a7494")
    g += hd("maren", 250, h * .62, 1.45, dict(eyes="normal", mouth="smile", brow="soft"), lt("dusk"))
    g += roll(600, h * .7, 1.5, True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(30, 3, 66)])


# ---------------------------------------------------------------- P35
def p35():
    h = 1000
    g = void_bg(W, h, 35) + dim(h, .15, "#06061a")
    g += rglow(400, h * .55, 500, "#7a5aff", .22)
    g += mkh(2.6, 420, h * .22)
    g += rglow(400, h * .8, 220, "#ffcf8a", .45)
    g += roll(400, h * .82, 2.0, True)
    g += P(f"M 280,{h * .72} q 40,60 70,120 M 520,{h * .72} q -40,60 -70,120", stroke="#1a1030", sw=26, op=.9)
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="top", at=[(3, 3, 44), (3, 12, 44)])


# ---------------------------------------------------------------- P36
def p36():
    h = 560
    g = loc_bakery(W, h, 3436, False)
    g += dim(h, .3, "#1a0a2a")
    g += hd("maren", 300, h * .62, 1.5, dict(eyes="closed", mouth="smile", brow="soft"), lt("dusk"))
    for i, (x, y) in enumerate(((560, 190), (620, 130), (680, 210), (600, 270))):
        g += T(x, y, "♪", 70 - i * 6, "#ffe0a0", font="VT323", op=.8, flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(55, 40, 36)])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = loc_tinder_market(W, h, 3437)
    g += dim(h, .6, "#06061a")
    g += mkh(1.4, 400, h * .35)
    g += R(0, 0, W, h, "#000", op=.25)
    g += vignette(W, h, .7)
    return pt(h, clipg(h, dutch(g, h, 4)), zone="bottom")


# ---------------------------------------------------------------- P38
def p38():
    h = 680
    g = loc_rooftops(W, h, 3438, 4, "#7a5aff")
    g += dim(h, .3, "#1a0a2a")
    g += speed_lines(420, h * .5, W, h, n=50, r0=260, color="#c9b8ff", op=.25, seed=38)
    g += MK(.32, 440, h * .5)
    g += roll(500, h * .38, .6, True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 700
    g = vgrad(W, h, [(0, "#fff8e8"), (.6, "#e8c8a0"), (1, "#5a4a60")])
    g += rglow(400, h * .3, 480, "#ffffff", .8)
    g += wick_sil(h, 600, h * .72, 1.7)
    g += R(260, h * .72, 300, h, "#120c1a", stroke="#000", sw=3)
    for i in range(7):
        g += R(260 + i * 44, h * .72 - 10, 30, 14, "#120c1a")
    g += G(reuse("mk39", (), lambda: __import__("cast.hush_forms", fromlist=["x"]).maelstrom_knight(1)), 410, h * .72 - 965 * .55, .55)
    g += mist(0, h * .8, W, 120, n=5, color="#cdb8d8", op=.3, seed=39)
    g += vignette(W, h, .4)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P40
def p40():
    h = 640
    g = loc_lanthorn_street(W, h, 3440)
    g += dim(h, .3, "#10142a")
    L = lt("dusk")
    g += hd("x_citizen_m", 190, h * .72, 1.1, dict(eyes="wide", mouth="open", brow="worried"), L, rot=-6)
    g += hd("x_elder", 610, h * .76, 1.0, dict(eyes="wide", mouth="open", brow="worried"), L, rot=6, flip=True)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 44), (52, 14, 44)])


# ---------------------------------------------------------------- P41
def p41():
    h = 680
    g = loc_lanthorn_street(W, h, 3441)
    g += dim(h, .3, "#10142a")
    g += crowd(16, 20, 780, h * .98, .7, 41, "#1c1424", rows=2)
    g += R(150, h * .86, 500, 40, "#4a2e1a", stroke="#1a0e06", sw=3)
    g += hd("x_citizen_f", 400, h * .62, 1.3, SHOUT, lt("dusk"))
    g += E(468, h * .75, 16, 16, "#d8c8a0", stroke="#6a5a3a", sw=2)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 70)])


# ---------------------------------------------------------------- P42
def p42():
    h = 760
    g = loc_outer_ward(W, h, 3442, .5)
    g += dim(h, .2)
    g += R(260, h * .2, 280, h, "#120c1a", stroke="#000", sw=3)
    g += G(reuse("mk39", (), lambda: __import__("cast.hush_forms", fromlist=["x"]).maelstrom_knight(1)), 400, h * .2 - 965 * .35, .35)
    g += crowd(40, 10, 790, h * .97, 1.4, 42, "#0e0a16", rows=4)
    g += repeat(R(0, 0, 8, 70, "#0e0a16"), [(x, h * .84 - (i % 3) * 20) for i, x in enumerate(range(40, 780, 70))])
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 50)])


# ---------------------------------------------------------------- P43
def p43():
    h = 700
    g = void_bg(W, h, 43) + dim(h, .15, "#06061a")
    g += rglow(400, h * .4, 420, "#7a5aff", .3)
    g += hush_mask(400, h * .4, 4.2)
    g += vignette(W, h, .6)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = loc_wickworks(W, h, 3444)
    L = lt("white")
    g += hd("otto", 600, h * .64, 1.15, dict(eyes="wide", mouth="smile", brow="soft"), L, flip=True)
    g += hd("june", 240, h * .7, 1.3, dict(eyes="normal", mouth="smirk", brow="angry"), L)
    g += R(660, h * .75, 14, 130, "#7a7a82", stroke="#222", sw=2, rot=0) if False else ""
    g += vignette(W, h, .45)
    return pt(h, g, zone="top", at=[(52, 3, 44), (3, 3, 44)])


# ---------------------------------------------------------------- P45
def p45():
    h = 700
    g = vgrad(W, h, [(0, "#0a0610"), (1, "#1a1018")])
    g += rglow(400, h * .36, 360, "#ffe9b0", .7)
    for i in range(7):
        x0 = -60 + i * 140
        g += P(f"M {x0 - 40},{h} L {400 + (i - 3) * 8},{h * .36} L {400 + (i - 3) * 8 + 4},{h * .36} L {x0 + 60},{h} Z", "#6a4a24", stroke="#120a06", sw=3)
        g += P(f"M {x0 - 8},{h} L {400 + (i - 3) * 8},{h * .36}", stroke="#e8c078", sw=3, op=.5)
        for k in range(5):
            t = .3 + k * .16
            xx = x0 + (400 + (i - 3) * 8 - x0) * (1 - (1 - t)) * 0 + (400 + (i - 3) * 8 - x0 + 10) * t
            g += P(f"M {xx - 30 * (1 - t) - 4:.0f},{h - (h * .64) * t:.0f} l {60 * (1 - t) + 8:.0f},0", stroke="#120a06", sw=3, op=.8)
    g += R(0, h * .86, W, h * .14, "#120c10")
    g += repeat(human_silhouette(300, "#0a0608"), [(300, h * .96, .55), (360, h * .96, .5)])
    g += steam(h, 45, .3, .9, 6, .2, "#d8c8a0")
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 36), (3, 14, 50)])


# ---------------------------------------------------------------- P46
def p46():
    h = 1000
    g = vgrad(W, h, [(0, "#14100c"), (1, "#0a0806")])
    g += rglow(400, h * .42, 480, "#ffb860", .3)
    g += E(400, h * .42, 260, 260, "#4a3220", stroke="#120a06", sw=10)
    g += E(400, h * .42, 220, 220, "#14100c", stroke="#c8a058", sw=14)
    for a in range(0, 360, 60):
        r = math.radians(a)
        g += P(f"M 400,{h * .42} L {400 + math.cos(r) * 215:.0f},{h * .42 + math.sin(r) * 215:.0f}", stroke="#c8a058", sw=16)
    g += E(400, h * .42, 40, 40, "#c8a058", stroke="#120a06", sw=4)
    g += P(f"M 400,{h * .42} L 200,{h * .2}", stroke="#8a8a96", sw=26) + P(f"M 400,{h * .42} L 200,{h * .2}", stroke="#d8d8e0", sw=6, op=.6)
    g += hd("june", 200, h * .78, 1.35, dict(eyes="normal", mouth="grit", brow="angry"), lt("rain"))
    g += hd("otto", 610, h * .84, 1.05, dict(eyes="closed", mouth="grit", brow="worried"), lt("rain"), flip=True)
    g += steam(h, 46, .1, .9, 8, .22, "#d8c8a0")
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="split", at=[(3, 3, 44), (50, 3, 46)])


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = vgrad(W, h, [(0, "#1a1410"), (1, "#0a0806")])
    g += pipe_band(-40, h * .1, W + 40, h * .5, 140, bands=7)
    g += E(560, 330, 110, 110, "#e8dcc0", stroke="#3a2a1a", sw=8)
    for a in range(-210, 31, 30):
        r = math.radians(a)
        g += P(f"M {560 + math.cos(r) * 90:.0f},{330 + math.sin(r) * 90:.0f} l {math.cos(r) * 12:.0f},{math.sin(r) * 12:.0f}", stroke="#3a2a1a", sw=3)
    g += P("M 560,330 L 490,395", stroke="#c01e2a", sw=6) + E(560, 330, 9, 9, "#3a2a1a")
    g += steam(h, 47, .3, .95, 6, .25, "#d8c8a0")
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top", at=[(3, 3, 60)])


# ---------------------------------------------------------------- P48
def p48():
    h = 520
    g = vgrad(W, h, [(0, "#0a0610"), (1, "#1a1018")])
    g += rglow(400, h * .4, 380, "#ffd56b", .3)
    g += win(90, 50, 620, 190, "TALLY", "#ffd56b")
    g += T(400, 140, "FINAL TALLY — 47%", 56, "#fff3c8", font="VT323", anchor="middle", flt="glow")
    g += T(400, 182, "(draw rate: reduced)", 30, "#9ad0ff", font="VT323", anchor="middle")
    g += tallybar(130, 200, 540, 47)
    g += hd("june", 640, h * .86, .75, dict(eyes="normal", mouth="smirk", brow="soft"), lt("white"))
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 62, 40)])


# ---------------------------------------------------------------- P49
def p49():
    h = 700
    g = loc_rooftops(W, h, 3449, 3, "#ff8a40")
    g += dim(h, .1, "#fff6e0") + wick_sil(h, 120, h * .62, 1.4)
    g += hd("severin", 560, h * .66, 1.2, dict(eyes="normal", mouth="flat", brow="flat"), lt("white"))
    g += hd("hask", 220, h * .8, .95, dict(eyes="normal", mouth="flat", brow="worried"), lt("white"), flip=True)
    g += vignette(W, h, .45)
    return pt(h, g, zone="top", at=[(3, 3, 60)])


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = loc_crown_chamber(W, h, 3450)
    g += dim(h, .3, "#10142a")
    s, z = shot_bust("severin", h, dict(eyes="half", mouth="smile", brow="soft"), lt("dusk"), side=1, s=1.6)
    g += s
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 6, 46), (3, 24, 46)])


# ---------------------------------------------------------------- P51
def p51():
    h = 480
    g = loc_crown_chamber(W, h, 3451) + dim(h, .5, "#10142a")
    s, z = shot_eyes("severin", h, dict(eyes="half", mouth="flat", brow="flat"), lt("white"))
    g += s
    g += rglow(310, 190, 60, "#ffe9b0", .6) + rglow(490, 190, 60, "#ffe9b0", .6)
    g += vignette(W, h, .6)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P52
def p52():
    h = 740
    g = loc_lanthorn_street(W, h, 3452)
    g += dim(h, .1, "#fff6e0") + wick_sil(h, 400, h * .6, 1.8)
    L = lt("white")
    for x, k, f, sc in ((170, JK, JF, .52), (310, "dorian_armor", "dorian_armor", .5), (500, "solenne", "solenne", .5), (640, "iona", "iona", .52)):
        g += shadow(x, h * .93, 60)
        g += F(k, f, x, h * .93, sc, L, JE() if k == JK else None)
    g += vignette(W, h, .45)
    return pt(h, g, zone="top", at=[(3, 3, 60)])


# ---------------------------------------------------------------- P53
def p53():
    h = 600
    g = loc_lanthorn_street(W, h, 3453)
    g += dim(h, .4, "#10142a")
    s, z = shot_bust("dorian_armor", h, dict(eyes="normal", mouth="grit", brow="angry"), lt("dusk"), side=1, s=1.6)
    g += s
    g += P(f"M 150,{h} L 330,{h * .1}", stroke="#d8d8e8", sw=12) + P(f"M 150,{h} L 330,{h * .1}", stroke="#ff8a40", sw=3, op=.8, flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 4, 40)])


# ---------------------------------------------------------------- P54
def p54():
    h = 700
    g = vgrad(W, h, [(0, "#fff8e8"), (.6, "#e8c8a0"), (1, "#3a2a40")])
    g += wick_sil(h, 400, h * .85, 2.0)
    g += win(150, 70, 500, 90, "", "#ffd56b")
    g += T(400, 130, "FINAL TALLY — 52%", 46, "#7a5a18", font="VT323", anchor="middle")
    s, z = shot_back(JK, h, "#9ad0ff", x=400, s=1.5)
    g += s
    g += vignette(W, h, .4)
    return pt(h, g, zone="top", at=[(3, 24, 50)])


# ---------------------------------------------------------------- P55
def p55():
    h = 700
    g = loc_lanthorn_street(W, h, 3455) + dim(h, .35, "#10142a")
    s, z = shot_hero("iona", "iona", h, dict(eyes="normal", mouth="smirk", brow="angry"), lt("dusk"), x=560)
    g += s
    g += rglow(470, h * .45, 90, "#ffd98a", .5)
    g += vignette(W, h, .5)
    return pt(h, g, zone="left", at=[(3, 8, 44)])


# ---------------------------------------------------------------- P56
def p56():
    h = 520
    g = vgrad(W, h, [(0, "#ffffff"), (.5, "#f8ecd8"), (1, "#b8a890")])
    g += rglow(400, h * .35, 420, "#ffffff", .9)
    g += P(f"M 300,{h * .62} L 500,{h * .62} L 500,{h * .2} L 300,{h * .2} Z", "#fff3c8", stroke="#c8a850", sw=4, flt="glow")
    g += P(f"M 400,{h * .2} L 400,{h * .62}", stroke="#c8a850", sw=3)
    g += P(f"M 330,{h * .26} L 380,{h * .26} M 420,{h * .26} L 470,{h * .26}", stroke="#fff", sw=3, op=.8)
    g += P(f"M 0,{h} L 330,{h * .62} L 470,{h * .62} L 800,{h} Z", "#e8dcc8")
    g += P(f"M 120,{h} L 360,{h * .62} M 680,{h} L 440,{h * .62}", stroke="#b8a888", sw=2, op=.6)
    g += repeat(fig("x_auditor", "x_auditor", 0, 0, 1, None, lit=lt("white")), [(310, h * .64, .14), (350, h * .64, .14), (450, h * .64, .14), (490, h * .64, .14), (275, h * .66, .15), (525, h * .66, .15)])
    L = lt("white")
    for x, k, f, sc in ((300, JK, JF, .27), (370, "iona", "iona", .27), (440, "solenne", "solenne", .26), (510, "dorian_armor", "dorian_armor", .26)):
        g += F(k, f, x, h * .97, sc, L, JE() if k == JK else None)
    g += vignette(W, h, .3)
    return pt(h, g, zone="top", at=[(3, 3, 44), (3, 13, 44), (3, 23, 44)])
