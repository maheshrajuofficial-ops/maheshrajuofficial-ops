"""Chapter 30: The Wickmother. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, crowd, lake, tom, unwept, paper, sparks, JH, CALM, BLANK, FLAT, SOFT,
                           WORRY, WIDE, HARD, SMIRK, GOLDC, VIO, WHITE, ribbon, plain)
import random

VI = VIOL
JK, JF = "wren_tunic", "wren_exile"
BL = "#ffd56b"


def J(x, y, s, expr=None, lit=VI, rot=0, flip=False):
    e = dict(JH)
    e.update(expr or {})
    return hd(JK, x, y, s, e, lit, rot=rot, flip=flip)


def JE(expr=None):
    e = dict(JH)
    e.update(expr or {})
    return e


def knot(x, y, r=26, glow=170, op=1.0):
    """The First Knot: a fist-sized white-gold tangle of light."""
    g = rglow(x, y, glow, "#ffd56b", .75 * op)
    g += E(x, y, r, r * .88, "#fff3c8", stroke="#ffe08a", sw=3, flt="glow2")
    g += P(f"M {x - r * .8:.0f},{y:.0f} q {r * .5:.0f},{-r * 1.1:.0f} {r * 1.0:.0f},{-r * .2:.0f} q {r * .6:.0f},{r * .8:.0f} {r * .5:.0f},{r * .3:.0f}", stroke="#c8902a", sw=3, op=.8)
    g += P(f"M {x - r * .6:.0f},{y + r * .5:.0f} q {r * .7:.0f},{-r * 1.2:.0f} {r * 1.2:.0f},{-r * .5:.0f}", stroke="#fff", sw=2.5, op=.9)
    return g


def reliquary(x, y, s=1.0, open_=False, lit=True):
    """Lantern-shaped case of gold and crystal with the Knot inside. (x, y) = base centre."""
    g = shadow(0, 0, 90, .5)
    g += P("M -70,0 L 70,0 L 62,-22 L -62,-22 Z", "#b8892c", stroke="#5a3e0e", sw=3)
    g += P("M -52,-22 L 52,-22 L 60,-150 L -60,-150 Z", "#e8f4ff", op=.22, stroke="#f0d890", sw=3)
    for dx in (-52, 0, 52):
        g += P(f"M {dx},-22 L {dx * 1.15:.0f},-150", stroke="#d8a838", sw=5)
    g += P("M -66,-150 L 66,-150 L 40,-188 L -40,-188 Z", "#c8982c", stroke="#5a3e0e", sw=3)
    g += P("M -14,-188 q 14,-34 28,0", stroke="#d8a838", sw=6)
    if lit:
        g += knot(0, -88, 22, 150)
    return G(g, x, y, s)


def lamp_cap(x, y, s=1.0, col="#9affc8"):
    g = rglow(0, -6, 60, col, .55) + P("M -14,0 Q -14,-22 0,-24 Q 14,-22 14,0 Z", col, stroke="#2a6a4a", sw=1.5, flt="glow") + R(-3, 0, 6, 12, "#6a8a70")
    return G(g, x, y, s)


def raft(x, y, s=1.0, lamps=3, body=True):
    g = E(0, 14, 110, 14, "#000", op=.45, flt="blur6")
    for i in range(5):
        g += R(-96 + i * 4, -6 + i * 7, 192 - i * 8, 13, "#4a3a2e" if i % 2 else "#5a4838", rx=6, stroke="#1a120c", sw=2)
    g += E(-60, 2, 8, 6, "#8a7a5a", op=.5) + E(70, 8, 7, 5, "#8a7a5a", op=.5)
    if body:
        g += P("M -70,-6 Q -60,-34 0,-32 Q 62,-34 76,-6 Z", "#cfc6b0", stroke="#5a5040", sw=2.5)
        g += P("M -20,-30 L -16,-6 M 20,-30 L 16,-6 M -66,-14 L 72,-14", stroke="#8a806a", sw=2, op=.8)
    for i in range(lamps):
        g += lamp_cap(-80 + i * 80, -4 + (i % 2) * 6, .9)
    return G(g, x, y, s)


def ringripple(x, y, rx, n=3, col="#8a7ad8"):
    return "".join(E(x, y, rx * (1 + .4 * i), rx * (1 + .4 * i) * .14, "none", stroke=col, sw=1.2, op=.4 - .1 * i) for i in range(n))


# ---------------------------------------------------------------- P1
def p1():
    h = 600
    g = lake(h, 3, "dusk", .5)
    g += ringripple(400, h * .64, 160) + ringripple(240, h * .6, 90)
    g += raft(300, h * .6, .7) + raft(520, h * .66, .9) + raft(660, h * .58, .55)
    g += mist(0, h * .45, W, h * .15, n=5, color="#6a5a8a", op=.25, seed=4)
    # shore: the Unlit stand, the Unwept kneel behind
    g += unwept([(60, h * .99, .2), (130, h * .995, .2), (215, h * .99, .2), (600, h * .995, .2), (680, h * .99, .2), (750, h * .995, .2)])
    g += sil([(40, h * .9, .5), (110, h * .905, .5), (160, h * .9, .5), (640, h * .905, .5), (700, h * .9, .5)], "#0c0810")
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P2
def p2():
    h = 700
    g = lake(h, 5, "dusk", .45) + dim(h, .25)
    g += raft(560, h * .5, .55)
    s, zone = shot_two("kit", "moth", h, dict(eyes="dead", mouth="flat"), dict(eyes="closed", mouth="sob", tears=True), VI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(38, 3, 58)])


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = lake(h, 7, "dusk", .46) + dim(h, .2)
    g += raft(430, h * .58, .5) + raft(600, h * .52, .38) + ringripple(500, h * .66, 140)
    s, zone = shot_back(JK, h, rim="#9a7bff", x=270, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 4, 66), (30, 22, 66), (30, 36, 66)])


# ---------------------------------------------------------------- P4
def p4():
    h = 680
    g = lake(h, 9, "dusk", .4) + dim(h, .3, "#0a0614")
    s, zone = shot_two("vesk", JK, h, dict(eyes="normal", mouth="frown", brow="soft"), JE(dict(eyes="half", brow="worried", welling=True)), VI, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(3, 4, 50), (44, 26, 50)])


# ---------------------------------------------------------------- P5
def p5():
    h = 520
    g = lake(h, 11, "night", .5) + dim(h, .15, "#050812")
    g += ringripple(400, h * .6, 150) + ringripple(400, h * .6, 230)
    g += raft(330, h * .6, .38) + raft(470, h * .64, .46) + raft(430, h * .56, .26)
    g += rglow(400, h * .6, 260, "#9affc8", .18)
    g += tom(70, h * .62, .2, op=.8) + particles(0, h * .2, W, h * .5, n=26, color="#bfe8ff", rmax=1.6, seed=3)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(50, 4, 44)])


# ---------------------------------------------------------------- P6
def p6():
    h = 700
    g = loc_granary(W, h, seed=6, fires=2) + dim(h, .15)
    g += rglow(400, h * .62, 260, "#ffcf6a", .45)
    # Tomorrow crouches under the roof, behind the table, right side
    g += tom(700, h * .6, .22, flip=True, op=.7)
    lit = GOLD
    for key, x, sc, fl in (("dorian", 170, .55, False), ("vesk", 275, .5, False), (JK, 400, .5, False), ("iona", 525, .5, True), ("june", 625, .55, True)):
        yy = h * .56
        if key == JK:
            g += J(x, yy, sc, dict(eyes="half"), lit)
        else:
            g += hd(key, x, yy, sc, dict(eyes="normal", mouth="flat", brow="soft"), lit, flip=fl)
    g += R(60, h * .66, 680, 30, "#3a2414", stroke="#150c06", sw=3) + R(80, h * .68, 640, 130, "#2a190d", op=.95)
    g += R(60, h * .66, 680, 5, "#8a6030", op=.7)
    g += reliquary(400, h * .665, 1.0)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=None)


# ---------------------------------------------------------------- P7
def p7():
    h = 560
    g = vgrad(W, h, [(0, "#1a1008"), (1, "#0a0604")]) + rglow(400, h * .5, 420, "#ffd56b", .3)
    g += R(60, 120, 680, 300, "#9a7430", rx=10, stroke="#4a3208", sw=6)
    g += R(76, 136, 648, 268, "#c8a048", rx=6, op=.55)
    for i in range(0, 640, 40):
        g += P(f"M {90 + i},142 l 10,10 l -10,10", stroke="#6a4a14", sw=2, op=.5)
        g += P(f"M {90 + i},388 l 10,-10 l -10,-10", stroke="#6a4a14", sw=2, op=.5)
    g += P("M 76,136 L 724,136 L 724,404 L 76,404 Z", stroke="#fff0b8", sw=1.5, op=.4)
    g += T(400, 238, "THE FIRST YIELD", 54, "#2a1a06", anchor="middle", font="Cinzel, serif", weight="bold", ls=5)
    g += T(400, 238, "THE FIRST YIELD", 54, "#fff0b8", anchor="middle", font="Cinzel, serif", weight="bold", ls=5, op=.18)
    g += T(400, 306, "YEAR 1", 40, "#2a1a06", anchor="middle", font="Cinzel, serif", weight="bold", ls=8)
    g += T(400, 372, "SHE GAVE FIRST.", 46, "#2a1a06", anchor="middle", font="Cinzel, serif", weight="bold", ls=5)
    g += particles(0, 80, W, 380, n=16, color="#ffe9a0", rmax=2, seed=2)
    g += vignette(W, h, .75)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P8
def p8():
    h = 620
    g = loc_granary(W, h, seed=8, fires=2) + dim(h, .35) + rglow(560, h * .75, 300, "#ffcf6a", .35)
    s, zone = shot_bust("vesk", h, dict(eyes="normal", mouth="frown", brow="worried"), GOLD, side=-1, s=1.55)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P9
def p9():
    h = 500
    g = vgrad(W, h, [(0, "#1c1208"), (1, "#0a0604")]) + rglow(400, h * .6, 380, "#ffd56b", .35)
    g += R(0, h * .78, W, h * .22, "#2a190d") + R(0, h * .78, W, 4, "#8a6030", op=.6)
    g += reliquary(560, h * .86, 1.9)
    s, zone = shot_hand(h, "open", x=180, y=h * .38, s=2.6, ang=-20, lit=GOLD)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = loc_granary(W, h, seed=10, fires=2) + dim(h, .3) + rglow(400, h * .9, 320, "#ffcf6a", .3)
    s, zone = shot_two("iona", "dorian", h, dict(eyes="normal", mouth="flat", brow="soft"), dict(eyes="normal", mouth="frown", brow="worried"), GOLD, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=zone)


# ---------------------------------------------------------------- P11
def p11():
    h = 560
    g = vgrad(W, h, [(0, "#150e06"), (1, "#0a0604")]) + rglow(400, h * .85, 420, "#ffd56b", .5)
    g += notes(400, h * .45, n=7, spread=300, seed=5)
    s, zone = shot_close(JK, h, JE(dict(eyes="normal", welling=True)), GOLD, side=-1)
    g += s + knot(560, h * .85, 36, 220) + vignette(W, h, .55)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P12
def p12():
    h = 560
    g = vgrad(W, h, [(0, "#150e06"), (1, "#0a0604")]) + rglow(400, h * .55, 360, "#ffd56b", .4)
    g += P("M 250,470 L 250,200 Q 400,110 550,200 L 550,470 Z", "#e8f4ff", op=.14, stroke="#f0d890", sw=3)
    g += knot(400, 330, 40, 230)
    s, zone = shot_hand(h, "open", x=190, y=h * .55, s=2.8, ang=-70, glove=False, lit=GOLD)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P13
def p13():
    h = 620
    g = loc_granary(W, h, seed=13, fires=2) + dim(h, .35) + rglow(260, h * .9, 320, "#ffcf6a", .3)
    s, zone = shot_back(JK, h, rim="#ffd56b", x=250, s=1.45)
    g += s + tom(640, h * .8, .3, flip=True, op=.7) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = lake(h, 14, "night", .48) + dim(h, .2, "#050812")
    g += ringripple(300, h * .72, 150)
    g += rglow(330, h * .8, 280, "#ffd56b", .45)
    g += sil([(90, h * .66, .42), (140, h * .665, .42), (190, h * .66, .42)], "#0a0812")
    g += tom(700, h * .64, .22, flip=True, op=.8)
    s, zone = shot_back(JK, h, rim="#ffd56b", x=330, s=1.15)
    g += s + knot(330, h * .78, 30, 200, .8) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 520
    g = vgrad(W, h, [(0, "#150e06"), (1, "#0a0604")]) + rglow(400, h * .8, 460, "#ffd56b", .45)
    s, zone = shot_close(JK, h, JE(dict(eyes="closed", mouth="flat", brow="soft")), GOLD, side=0)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(60, 5), (55, 20, 40)])


# ---------------------------------------------------------------- P16
def memory_room(h, glow="#4aa3ff", seed=1):
    g = vgrad(W, h, [(0, "#1a1410"), (1, "#0c0806")])
    g += R(0, h * .72, W, h * .28, "#201610") + R(0, h * .72, W, 4, "#4a3a28", op=.6)
    # shelves + posters
    g += R(40, 60, 190, 14, "#3a2a1c") + R(40, 160, 190, 14, "#3a2a1c")
    rnd = random.Random(seed)
    for i in range(7):
        g += R(48 + i * 26, 60 - rnd.randint(30, 50), 20, 46, rnd.choice(["#5a3a2a", "#3a4a5a", "#6a5a3a"]), op=.8)
    g += R(600, 80, 130, 170, "#2a2030", stroke="#4a3a50", sw=2) + P("M 620,230 L 660,120 L 700,230", "#5a3a8a", op=.6)
    return g


def p16():
    h = 600
    g = memory_room(h, seed=16)
    ps = G(pixel_screen("title", 800, 526, ps=8), 210, 160, .475)
    g += monitor(210, 160, 380, 250, ps, glow="#ff9a4a")
    g += R(330, 430, 140, 10, "#1a1a1e") + R(300, 440, 200, 16, "#2a2a30")
    g += R(180, h * .72, 440, 22, "#4a3322", stroke="#150c06", sw=3)
    g += R(520, 100, 92, 70, "#ffe36a", stroke="#a88a20", sw=1.5)
    g += T(566, 128, "for jonah &", 14, "#4a3a08", anchor="middle", font="Caveat, cursive") + T(566, 148, "lily", 14, "#4a3a08", anchor="middle", font="Caveat, cursive") + T(566, 164, "(unfinished)", 12, "#4a3a08", anchor="middle", font="Caveat, cursive")
    g += R(220, h * .76, 200, 90, "#16120e", stroke="#2a2018", sw=2)
    g += mist(100, 100, 600, 400, n=4, color="#ff9a4a", op=.12, seed=2) + vignette(W, h, .7)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P17
def p17():
    h = 680
    g = memory_room(h, seed=17) + R(470, 240, 300, 200, "#0a1020", stroke="#0a0a0e", sw=8) + rglow(620, 340, 280, "#4aa3ff", .35)
    g += R(0, h * .84, W, h * .16, "#201610") + dim(h, .15)
    g += hd("miriam", 280, h * .48, 1.7, dict(eyes="half", mouth="frown", brow="worried"), dict(rim="#6ab8ff", amb="#3a6ab0", amb_t=.15))
    g += R(360, h * .9, 280, 20, "#4a3322")
    g += vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(48, 5, 48)])


# ---------------------------------------------------------------- P18
def p18():
    h = 520
    g = vgrad(W, h, [(0, "#1c1208"), (1, "#0a0604")]) + rglow(300, h * .4, 380, "#ff9a4a", .22)
    # chair back with an oatmeal cardigan draped over it
    g += R(430, 90, 260, 330, "#241a14", rx=40, stroke="#0a0604", sw=3)
    g += P("M 400,110 Q 420,60 560,70 Q 700,60 720,120 L 730,360 Q 640,390 560,380 Q 470,390 410,360 Z", "#d9c9a4", stroke="#7a6a48", sw=3)
    for i in range(10):
        g += P(f"M {430 + i * 28},{110 + (i % 3) * 6} L {436 + i * 28},360", stroke="#b8a680", sw=2, op=.6)
    g += R(480, 200, 22, 22, "#a89868", rx=11) + R(480, 260, 22, 22, "#a89868", rx=11)
    # desk with tablet, mug of pencils
    g += R(0, 400, 440, 120, "#3a2a1c") + R(0, 400, 440, 6, "#6a4a30", op=.7)
    g += R(60, 360, 220, 28, "#1a1a20", rx=4, stroke="#3a3a46", sw=2) + P("M 90,368 L 250,368", stroke="#4aa3ff", sw=2, op=.6)
    g += R(310, 330, 50, 70, "#6a4a30", rx=6)
    for i, a in enumerate((-8, 2, 10)):
        g += P(f"M {335 + i * 6},335 L {335 + i * 6 + a},280", stroke="#e8c84a", sw=5)
    g += particles(0, 0, W, h, n=18, color="#ffcf8a", rmax=1.6, seed=3, op=.5) + vignette(W, h, .65)
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = memory_room(h, "#4a8", seed=19)
    ps = G(pixel_screen("title", 800, 495, ps=8), 190, 90, .525)
    g += monitor(190, 90, 420, 260, ps, glow="#4aa3ff")
    g += T(400, 372, "untitled (for jonah & lily) - build 0.9", 22, "#b8d8ff", anchor="middle", op=.7)
    g += R(0, h * .72, W, h * .28, "#2a1c12") + R(0, h * .72, W, 5, "#6a4a30", op=.7)
    g += hd("miriam", 330, h * .86, 1.3, dict(eyes="closed", mouth="flat"), dict(rim="#6ab8ff"), rot=84)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(60, 62, 30)])


# ---------------------------------------------------------------- P20
def p20():
    h = 720
    g = R(0, 0, W, h, "#020204") + rglow(400, 200, 240, "#2a3a6a", .35)
    g += hd("miriam", 400, 220, 1.5, dict(eyes="closed", mouth="grit", brow="worried", tears=True), dict(rim="#3a4a8a"))
    g += R(0, 0, W, h, "#000", op=.35) + vignette(W, h, .95)
    return panel(h, g, zone="bottom", at=[(8, 52, 84)])


# ---------------------------------------------------------------- P21
def p21():
    h = 560
    g = vgrad(W, h, [(0, "#150e1c"), (1, "#0a0604")]) + rglow(400, h * .5, 360, "#ffd56b", .45)
    s, zone = shot_hand(h, "fist", x=400, y=h * .5, s=3.0, ang=0, lit=GOLD)
    g += s + knot(400, h * .5, 20, 160, .8)
    g += speed_lines(400, h * .5, W, h, n=50, r0=200, color="#ffd56b", op=.3, seed=21)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = mood_bg("violet", h, 22) + R(0, 0, W, h, "#05020c", op=.4)
    for i in range(26):
        x = 330 + (i % 7) * 18 + random.Random(i).uniform(-10, 10)
        y = 380 - i * 16
        g += E(x, y, 2.4, 6, "#d8c8ff", op=.8, flt="glow")
    g += G(human_silhouette(300, "#0a0614"), 400, 200, 1.0, rot=168)
    g += particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=2, seed=22) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P23
def p23():
    h = 700
    g = loc_cinders(W, h, seed=23, horizon=.5, sky="#3a1a3a") + R(0, 0, W, h * .5, "#5a2a5a", op=.25)
    g += rglow(400, h * .78, 380, "#ff6a2a", .55) + E(400, h * .8, 300, 40, "#ff5a1a", op=.5, flt="blur14")
    for x, y0 in ((120, 0), (360, 0), (610, 0)):
        g += P(f"M {x},{y0} L {x - 30},{h * .15:.0f} L {x + 20},{h * .2:.0f} L {x - 20},{h * .38:.0f} L {x + 10},{h * .44:.0f}", stroke="#ffb0a0", sw=4, flt="glow2")
    g += rain(W, h, n=140, color="#6a8ad8", op=.35, seed=23)
    g += sil([(120, h * .92, .6), (160, h * .93, .5), (640, h * .92, .6), (690, h * .93, .5), (400, h * .96, .55)], "#0c0608")
    g += particles(0, h * .4, W, h * .5, n=30, color="#ffb35a", rmax=2, seed=23) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P24
def slate(x, y, w, hh):
    g = R(x, y, w, hh, "#1c1c20", rx=8, stroke="#5a5048", sw=5)
    g += R(x + 20, y + 20, 90, 60, "none", stroke="#d8d0c0", sw=2, op=.8) + P(f"M {x + 30},{y + 40} L {x + 100},{y + 40} M {x + 30},{y + 58} L {x + 80},{y + 58}", stroke="#d8d0c0", sw=2, op=.8)
    g += R(x + 130, y + 20, 110, 80, "none", stroke="#d8d0c0", sw=2, op=.8) + P(f"M {x + 140},{y + 50} L {x + 230},{y + 50}", stroke="#d8d0c0", sw=2, op=.8)
    g += P(f"M {x + w - 80},{y + 100} l 20,-50 l 20,50 z M {x + w - 60},{y + 100} l 0,30", stroke="#ffd56b", sw=2.5, op=.9)
    g += P(f"M {x + 30},{y + 130} L {x + 150},{y + 130} M {x + 30},{y + 150} L {x + 120},{y + 150}", stroke="#d8d0c0", sw=2, op=.7)
    return g


def p24():
    h = 700
    g = vgrad(W, h, [(0, "#0c0a14"), (1, "#1c1410")]) + rglow(600, h * .5, 300, "#ffb35a", .3)
    g += slate(340, 80, 400, 220)
    g += sil([(70, h * .92, .55), (150, h * .93, .5), (740, h * .93, .55)], "#0a0608")
    g += hd("miriam", 230, h * .62, 1.45, dict(eyes="normal", mouth="flat", brow="soft"), NIGHT)
    g += G(human_silhouette(300, "#0a0608"), 560, h * .98, 1.15)
    g += rglow(520, h * .62, 80, "#ffb35a", .8) + P(f"M 512,{h * .6:.0f} l 16,0 l 4,24 l -24,0 z", "#ffcf6a", flt="glow")
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(30, 3, 60)])


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = vgrad(W, h, [(0, "#0c0a14"), (1, "#1c1410")]) + rglow(200, h * .6, 300, "#ffb35a", .35)
    s, zone = shot_two("severin", "miriam", h, dict(eyes="normal", mouth="flat", brow="soft"), dict(eyes="half", mouth="smile", brow="soft"), NIGHT, swap=False)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(3, 3, 44), (54, 3, 44)])


# ---------------------------------------------------------------- P26
def crystal(x, y, s=1.0, op=1.0):
    g = rglow(0, -60, 180, "#ffffff", .7 * op)
    for dx, hh, w in ((-18, 70, 14), (0, 110, 18), (20, 80, 14), (-34, 40, 10)):
        g += P(f"M {dx - w},0 L {dx - w * .4},{-hh} L {dx + w * .4},{-hh * .9} L {dx + w},0 Z", "#f4fbff", stroke="#bfe6ff", sw=2, op=.95, flt="glow")
    return G(g, x, y, s)


def basin(x, y, s=1.0):
    g = E(0, 0, 120, 30, "#2a2a30", stroke="#5a5a62", sw=3) + E(0, -6, 100, 22, "#0a0a10")
    g += P("M -120,0 Q -110,60 0,70 Q 110,60 120,0 Z", "#3a3a42", stroke="#5a5a62", sw=3)
    return G(g, x, y, s)


def p26():
    h = 640
    g = vgrad(W, h, [(0, "#2a2e3a"), (1, "#0a0c14")]) + rglow(520, h * .55, 360, "#ffffff", .5)
    g += R(0, h * .8, W, h * .2, "#1c1c22")
    g += sil([(300, h * .5, .55), (360, h * .5, .5), (440, h * .5, .55), (700, h * .5, .5), (620, h * .5, .5)], "#0a0a10")
    g += basin(520, h * .74, 1.3) + crystal(520, h * .72, 1.5)
    g += back_head("miriam", rim="#ffffff", cloth="#c8bca0").replace("<use", "<use") and G(back_head("miriam", rim="#dff", cloth="#c8bca0"), 190, h - 250 * 1.5, 1.5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 66), (30, 20, 66)])


# ---------------------------------------------------------------- P27
def p27():
    h = 520
    g = vgrad(W, h, [(0, "#2a2e3a"), (1, "#0a0c14")]) + rglow(400, h * .7, 360, "#ffffff", .55)
    g += crystal(400, h * .88, 2.0)
    s, zone = shot_hand(h, "open", x=400, y=h * .3, s=2.6, ang=180, lit=COLD)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P28
def p28():
    h = 640
    g = mood_bg("rain", h, 28) + R(0, 0, W, h, "#05060c", op=.45)
    g += hd("miriam", 170, h * .42, 1.3, dict(eyes="closed", mouth="flat", brow="soft"), COLD)
    rib = "M 220,330 C 380,300 420,480 560,400 S 740,350 800,380"
    g += P(rib, stroke="#ffd56b", sw=70, op=.35, flt="blur14") + P(rib, stroke="#fff0b8", sw=44, op=.95, flt="glow") + P(rib, stroke="#ffffff", sw=10, op=.8)
    g += f'<g opacity=".8">{hd("jonah11", 430, 400, .32, dict(eyes="normal", mouth="flat"), GOLD, body=False)}{hd("lily4", 600, 395, .32, dict(eyes="normal", mouth="smile"), GOLD, body=False)}</g>'
    g += particles(200, 250, 600, 300, n=30, color="#fff0b8", rmax=2.4, seed=28) + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = vgrad(W, h, [(0, "#2a2418"), (1, "#0c0a08")]) + rglow(400, h * .5, 360, "#ffd56b", .25)
    s, zone = shot_close("miriam", h, dict(eyes="half", mouth="flat", brow="soft"), GOLD, side=0)
    g += s
    tx, ty = 400 + 60, h * .5 + 70
    g += P(f"M {tx},{ty} q -9,14 0,22 q 9,-8 0,-22 z", "#cfe6ff", stroke="#fff", sw=1, op=.9)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P30
def p30():
    h = 460
    g = lake(h, 30, "night", .45) + dim(h, .25, "#050812")
    for dx, op in ((-14, .25), (12, .25), (-6, .4)):
        g += f'<g opacity="{op}">' + J(400 + dx, h * .66, 1.15, dict(eyes="wide", mouth="open", brow="worried"), VI, rot=14) + "</g>"
    g += J(400, h * .66, 1.15, dict(eyes="wide", mouth="open", brow="worried"), VI, rot=14)
    g += rglow(400, h * 1.0, 260, "#ffd56b", .35) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P31
def static(h, seed=31, n=40):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        y = rnd.uniform(0, h)
        g += R(0, y, W, rnd.uniform(2, 14), rnd.choice(["#ffffff", "#9affc8", "#ff6a8a", "#6a8aff"]), op=round(rnd.uniform(.08, .35), 2))
    return g


def p31():
    h = 600
    g = memory_room(h, seed=17) + R(0, h * .84, W, h * .16, "#201610")
    g += hd("miriam", 300, h * .5, 1.6, dict(eyes="half", mouth="frown", brow="worried"), dict(rim="#6ab8ff"))
    g += f'<g transform="translate(14,0)" opacity=".35">{hd("miriam", 300, h * .5, 1.6, dict(eyes="half", mouth="frown", brow="worried"), dict(rim="#ff6a8a"))}</g>'
    g += static(h) + R(0, h * .38, W, 22, "#000", op=.5)
    g += E(700, 70, 11, 11, "#ff2a2a", flt="glow2") + T(722, 80, "REC", 30, "#ff4a4a", font="VT323")
    g += vignette(W, h, .6)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P32
def p32():
    h = 760
    g = vgrad(W, h, [(0, "#f4f8ff"), (.6, "#c8d8f0"), (1, "#8aa0c8")]) + rglow(400, h * .5, 420, "#ffffff", .8)
    for i in range(14):
        a = i * 2 * math.pi / 14
        g += P(f"M 400,{h * .56:.0f} Q {400 + 300 * math.cos(a):.0f},{h * .56 + 200 * math.sin(a):.0f} {400 + 640 * math.cos(a):.0f},{h * .56 + 640 * math.sin(a):.0f}", stroke="#ffe9a0", sw=2, op=.6, flt="glow")
    g += f'<g opacity=".88">{hd("miriam_crystal", 400, h * .5, 1.7, dict(eyes="normal", mouth="flat", brow="soft"), COLD)}</g>'
    for i in range(8):
        g += P(f"M {260 + i * 40},{h * .96:.0f} l 14,-40 l 14,40 z", "#ffffff", op=.5)
    g += particles(0, 0, W, h, n=30, color="#ffffff", rmax=2.4, seed=32)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P33
def p33():
    h = 480
    g = vgrad(W, h, [(0, "#f4f8ff"), (1, "#a8bce0")]) + rglow(400, h * .4, 400, "#ffffff", .8)
    s, zone = shot_eyes("miriam_crystal", h, dict(eyes="normal", mouth="flat", brow="soft"), COLD)
    g += s
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P34
def p34():
    h = 660
    g = vgrad(W, h, [(0, "#f4f8ff"), (1, "#a8bce0")]) + rglow(260, h * .5, 400, "#ffffff", .8)
    s, zone = shot_bust("miriam_crystal", h, dict(eyes="half", mouth="smile", brow="soft"), COLD, side=-1, s=1.6)
    g += s + particles(0, 0, W, h, n=20, color="#ffffff", rmax=2, seed=34)
    return panel(h, g, zone="right", at=[(52, 12, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 560
    g = vgrad(W, h, [(0, "#e8eef8"), (1, "#8aa0c8")]) + rglow(400, h * .4, 400, "#ffffff", .7)
    s, zone = shot_close(JK, h, JE(dict(eyes="wide", mouth="open", brow="worried", welling=True)), COLD, side=1)
    g += s
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P36
def p36():
    h = 620
    g = vgrad(W, h, [(0, "#f4f8ff"), (1, "#a8bce0")]) + rglow(400, h * .5, 400, "#ffffff", .8)
    s, zone = shot_two("miriam_crystal", JK, h, dict(eyes="half", mouth="smile", brow="soft"), JE(dict(eyes="wide", brow="worried", welling=True)), COLD, swap=True)
    g += s
    return panel(h, g, zone=zone)


# ---------------------------------------------------------------- P37
def p37():
    h = 700
    g = vgrad(W, h, [(0, "#f4f8ff"), (1, "#8aa0c8")]) + rglow(400, h * .6, 500, "#ffffff", .8)
    g += R(0, h * .78, W, h * .22, "#c0d0ec", op=.6)
    g += G(human_silhouette(300, "#2a3450"), 200, h * .9, .9) + f'<g opacity=".85">{hd("miriam_crystal", 580, h * .55, .9, dict(eyes="normal", mouth="smile", brow="soft"), COLD)}</g>'
    g += particles(0, 0, W, h, n=24, color="#ffffff", rmax=2.4, seed=37)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P38
def p38():
    h = 700
    g = mood_bg("violet", h, 38)
    wx, wy, ww, wh = 150, 120, 500, 300
    g += rglow(400, 270, 320, "#8a5cff", .5)
    g += R(wx, wy, ww, wh, "#05030c", rx=10, stroke="#b48cff", sw=3, op=.95, flt="glow")
    g += R(wx, wy, ww, 50, "#1a1030", rx=10)
    g += T(400, wy + 34, "JONAH'S SECRET MENU (don't tell Lily)", 22, "#d8c8ff", anchor="middle", font="Caveat, cursive", weight="bold")
    for i, tx in enumerate(("> Cheat: infinite snacks", "> Skip: homework.exe", "> Hug Lily (hidden)", "> Pet the dog (locked)")):
        g += T(wx + 36, wy + 100 + i * 42, tx, 24, "#9a7bff", font="VT323", op=.85)
    s, zone = shot_hand(h, "open", x=400, y=h * .84, s=2.2, ang=0, lit=COLD)
    g += s + particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=2, seed=38) + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P39
def p39():
    h = 620
    g = vgrad(W, h, [(0, "#e8eef8"), (1, "#8aa0c8")]) + rglow(540, h * .45, 400, "#ffffff", .7)
    s, zone = shot_bust("miriam_crystal", h, dict(eyes="half", mouth="smile", brow="worried", welling=True), COLD, side=1, s=1.6)
    g += s
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P40
def p40():
    h = 620
    g = vgrad(W, h, [(0, "#e8eef8"), (1, "#8aa0c8")]) + rglow(400, h * .45, 400, "#ffffff", .7)
    s, zone = shot_close("miriam_crystal", h, dict(eyes="normal", mouth="frown", brow="worried", tears=True), COLD, side=0)
    g += s
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P41
def p41():
    h = 500
    g = vgrad(W, h, [(0, "#e8eef8"), (1, "#8aa0c8")]) + rglow(400, h * .4, 400, "#ffffff", .7)
    s, zone = shot_eyes(JK, h, JE(dict(eyes="normal", welling=True, brow="worried")), COLD)
    g += s
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P42
def p42():
    h = 560
    g = vgrad(W, h, [(0, "#f4f8ff"), (1, "#a8bce0")]) + rglow(560, h * .5, 400, "#ffffff", .8)
    s, zone = shot_hand(h, "open", x=300, y=h * .5, s=2.6, ang=-90, glove=False, lit=COLD)
    g += f'<g opacity=".8">{hd("miriam_crystal", 620, h * .5, .8, dict(eyes="half", mouth="smile", brow="worried"), COLD)}</g>' + s
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P43
def p43():
    h = 600
    g = R(0, 0, W, h, "#0a0a10") + f'<g opacity=".6">{hd("miriam_crystal", 400, h * .5, 1.6, dict(eyes="half", mouth="frown", brow="worried"), COLD)}</g>'
    g += static(h, 43, 90) + static(h, 44, 50)
    for i in range(7):
        y = i * h / 7
        g += R(0, y, W, h / 7 * .5, "#ffffff", op=.1 + .05 * i) 
    g += R(0, h * .4, W, h * .18, "#0a0a10", op=.8) + E(700, 70, 11, 11, "#3a0a0a")
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = lake(h, 44, "night", .4) + dim(h, .25, "#050812")
    g += J(330, h * .5, 1.7, dict(eyes="pin", mouth="open", brow="worried", sweat=True), GOLD, rot=-12)
    g += knot(560, h * .86, 40, 240)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P45
def p45():
    h = 520
    g = lake(h, 45, "dusk", .45) + dim(h, .2)
    g += repeat(human_silhouette(300, "#0a0812"), [(150, h * .9, 1.0), (270, h * .93, 1.05), (390, h * .9, 1.0), (520, h * .94, 1.05)])
    g += P(f"M 100,{h * .95:.0f} Q 300,{h * .9:.0f} 600,{h * .96:.0f}", stroke="#8a6a8a", sw=10, op=.2, flt="blur6")
    g += J(690, h * .72, .7, dict(eyes="half"), VI) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = lake(h, 46, "night", .4) + dim(h, .3, "#050812")
    g += J(260, h * .58, 1.7, dict(eyes="half", welling=True, brow="worried"), GOLD, rot=8)
    g += knot(250, h * .95, 38, 240)
    g += vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 10, 44)])


# ---------------------------------------------------------------- P47
def p47():
    h = 720
    g = lake(h, 47, "night", .5) + dim(h, .3, "#050812") + rglow(600, h * .8, 260, "#ffd56b", .25)
    s, zone = shot_hero("june", "june", h, dict(eyes="wide", mouth="o", brow="worried"), VI, x=250)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(50, 8, 42)])


# ---------------------------------------------------------------- P48
def gold_window(x, y, w, hh, rot=0, op=.9):
    g = R(0, 0, w, hh, "#fff0b8", rx=6, op=.18, stroke="#ffd56b", sw=4, flt="glow2")
    g += R(0, 0, w, 26, "#ffd56b", rx=6, op=.55)
    for i in range(4):
        g += R(14, 44 + i * (hh - 60) / 4, w * (.5 + .1 * (i % 3)), 8, "#ffe9a0", op=.5)
    return G(g, x, y, 1, rot=rot, op=op)


def p48():
    h = 640
    g = loc_spill(W, h, seed=48) + dim(h, .35, "#05030c")
    g += rglow(400, h * .2, 500, "#ffd56b", .45)
    g += P(f"M 0,{h * .3:.0f} L 800,{h * .22:.0f}", stroke="#fff6d0", sw=6, flt="glow2")
    for x, y, w, hh, r in ((40, 30, 220, 150, -4), (300, 10, 260, 170, 2), (580, 40, 190, 130, 5), (150, 220, 150, 100, -2), (480, 215, 160, 110, 3)):
        g += gold_window(x, y, w, hh, r)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P49
def p49():
    h = 560
    g = mood_bg("violet", h, 49) + rglow(400, h * .5, 400, "#ffd56b", .3)
    g += R(80, 80, 420, 280, "#05030c", rx=10, stroke="#b48cff", sw=3, op=.9) + R(80, 80, 420, 36, "#1a1030", rx=10)
    for i in range(5):
        g += R(100, 140 + i * 34, 220 - i * 10, 8, "#9a7bff", op=.5)
    g += gold_window(300, 160, 440, 270, 3, .95)
    g += T(520, 205, "ZENITH", 44, "#fff0b8", anchor="middle", font="Cinzel, serif", weight="bold", ls=8, rot=3, flt="glow")
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P50
def p50():
    h = 760
    g = loc_stillwater(W, h, seed=50, horizon=.62, time="dusk") + R(0, 0, W, h * .62, "#ffd56b", op=.12)
    g += rglow(400, h * .3, 420, "#fff0b8", .5)
    g += f'<g opacity=".82">{hd("severin", 400, h * .3, 2.3, dict(eyes="half", mouth="flat", brow="soft"), GOLD)}</g>'
    g += repeat(human_silhouette(300, "#0a0812"), [(120, h * .97, .8), (260, h * .98, .75), (560, h * .97, .8), (690, h * .98, .75)])
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P51
def p51():
    h = 600
    g = loc_stillwater(W, h, seed=51, horizon=.55, time="dusk") + dim(h, .3) + rglow(400, 0, 500, "#ffd56b", .4)
    s, zone = shot_bust("vesk", h, dict(eyes="normal", mouth="grit", brow="angry"), GOLD, side=-1, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P52
def p52():
    h = 760
    ch = 235
    g = R(0, 0, W, h, "#0a0806")
    cells = []
    # 1 crowd
    c = loc_lanthorn_street(400, ch, seed=52) + repeat(human_silhouette(300, "#0c0608"), [(60, ch * .98, .5), (140, ch * .99, .55), (230, ch * .98, .5), (320, ch * .99, .55)]) + R(0, 0, 400, ch, "#ffd56b", op=.1)
    cells.append((0, 0, c))
    # 2 Otto under bed
    c = R(0, 0, 400, ch, "#2a1c1c") + R(0, ch * .1, 400, 12, "#4a3028") + hd("otto", 200, ch * .62, .62, dict(eyes="wide", mouth="o", brow="worried"), GOLD)
    c += R(0, ch * .72, 400, ch * .1, "#5a3a3a") + R(0, ch * .82, 400, ch * .18, "#1a1010") + R(10, ch * .6, 20, ch * .4, "#3a2018") + R(370, ch * .6, 20, ch * .4, "#3a2018")
    cells.append((400, 0, c))
    # 3 Solenne window
    c = R(0, 0, 400, ch, "#1c1830") + R(40, 20, 320, ch * .96, "#2a3a6a", op=.5, stroke="#5a4a38", sw=10) + hd("solenne", 200, ch * .6, .7, dict(eyes="half", mouth="frown", brow="worried"), GOLD)
    cells.append((0, ch, c))
    # 4 Maren bakery
    c = loc_bakery(400, ch, seed=52) + hd("maren", 200, ch * .6, .72, dict(eyes="normal", mouth="smile", brow="soft"), GOLD)
    cells.append((400, ch, c))
    for i, (x, y, c) in enumerate(cells):
        cid = uid("c")
        g += f'<defs><clipPath id="{cid}"><rect x="3" y="3" width="394" height="{ch - 6}"/></clipPath></defs><g clip-path="url(#{cid})" transform="translate({x},{y})">{c}</g>'
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P53
def p53():
    h = 560
    g = loc_stillwater(W, h, seed=53, horizon=.7, time="dusk") + R(0, 0, W, h, "#ffd56b", op=.1)
    g += f'<g opacity=".7">{hd("severin", 400, h * .2, 1.5, dict(eyes="half", mouth="flat", brow="soft"), GOLD)}</g>'
    g += R(120, 380, 560, 90, "#05030c", rx=8, stroke="#ffd56b", sw=3, op=.92, flt="glow")
    g += T(400, 445, "FINAL TALLY - 9 DAYS", 56, "#ffe9a0", anchor="middle", font="VT323", flt="glow")
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P54
def p54():
    h = 500
    g = loc_stillwater(W, h, seed=54, horizon=.7, time="dusk") + R(0, 0, W, h, "#ffd56b", op=.1)
    s, zone = shot_eyes("severin", h, dict(eyes="normal", mouth="flat", brow="flat"), GOLD)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P55
def p55():
    h = 640
    g = vgrad(W, h, [(0, "#1c1810"), (1, "#0a0806")]) + rglow(400, h * .4, 380, "#ffd56b", .35)
    s, zone = shot_close("severin", h, dict(eyes="half", mouth="smile", brow="soft"), GOLD, side=0)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P56
def p56():
    h = 560
    g = lake(h, 56, "night", .4) + dim(h, .3, "#050812") + rglow(400, h * .5, 300, "#ffd56b", .2)
    g += tom(400, h * .75, .22, op=.8)
    for k, x, y, sc in (("dorian", 130, .78, .7), ("vesk", 270, .8, .7), ("june", 530, .8, .7), ("iona", 670, .78, .7)):
        g += hd(k, x, h * y, sc, dict(eyes="normal", mouth="flat", brow="worried"), VI)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P57
def p57():
    h = 760
    g = mood_bg("violet", h, 57) + R(0, 0, W, h, "#05020c", op=.4)
    tube = "M 330,80 L 470,80 L 470,640 Q 400,690 330,640 Z"
    g += P(tube, "#0a0618", stroke="#b48cff", sw=5, flt="glow")
    g += P("M 336,200 Q 370,170 400,200 T 464,200 L 464,640 Q 400,684 336,640 Z", "#7a4aff", op=.9, flt="glow")
    g += P("M 336,500 Q 370,478 400,500 T 464,500", stroke="#d8c8ff", sw=3, op=.6)
    for i in range(11):
        g += R(480, 80 + i * 56, 24 if i % 5 == 0 else 14, 3, "#d8c8ff", op=.8)
    g += R(300, 500, 28, 4, "#9a7bff") + T(250, 510, "22%", 32, "#9a7bff", anchor="end") + T(250, 214, "87%", 40, "#ffffff", anchor="end", flt="glow")
    g += speed_lines(400, 200, W, h, n=40, r0=260, color="#b48cff", op=.3, seed=57) + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P58
def p58():
    h = 780
    g = lake(h, 58, "night", .45) + dim(h, .15, "#050812")
    g += ringripple(400, h * .7, 300, 4, "#9a7bff") + rglow(400, h * .55, 420, "#9a7bff", .3)
    for x, y, w, hh, r in ((30, 20, 230, 150, -5), (300, 0, 240, 160, 2), (560, 30, 210, 140, 6), (160, 200, 140, 90, -3), (500, 190, 150, 95, 4)):
        g += gold_window(x, y, w, hh, r, .75)
    g += J(400, h * .62, 1.5, dict(eyes="half", brow="angry", glow="#9a7bff", cracks=True, mouth="grit"), VI)
    for i in range(7):
        x = 330 + i * 20
        g += P(f"M {x},{h * .74:.0f} l {6 + i % 3 * 4},-{40 + (i % 4) * 14} l 10,{38 + (i % 4) * 10} z", "#0a0814", stroke="#9a7bff", sw=1.5)
    g += knot(400, h * .86, 34, 260) + vignette(W, h, .55)
    return panel(h, g, zone="top")
