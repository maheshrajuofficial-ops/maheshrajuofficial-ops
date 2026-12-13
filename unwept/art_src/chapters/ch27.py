"""Chapter 27: The Heir Who Lost. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast.tomorrow import tomorrow as _tomorrow
import random

VI = VIOL
NI = DA = GO = FI = CO = VI  # one lighting preset keeps the page small
DU = VI
RA = VI
BLANK = dict(eyes="normal", mouth="flat", brow="flat", hl=False)
SOFT = dict(eyes="normal", mouth="frown", brow="soft")
WIDE = dict(eyes="wide", mouth="open", brow="worried")
GOLDC = "#ffd56b"
BLUE = dict(rim="#6fb8ff", shade="#16244e", amb="#4a6aa8", amb_t=.25, key="#cfe6ff")
FIRE_BLUE = BLUE


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .12, "#000", op=op, flt="blur6")


def sil(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def crowd(n, x0, x1, y, hh=.5, seed=1, col="#150e1c", rows=1):
    rnd = random.Random(seed)
    pl = [(x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-4, 4), y + (i % rows) * 14 + rnd.uniform(-3, 3), hh) for i in range(n)]
    return sil(pl, col, 300)


def lake(h, seed, time="dusk", hz=.52):
    return loc_stillwater(W, h, seed=seed, horizon=hz, time=time)


def tom(x, ground, s, flip=False, op=None):
    g = G(reuse("tom27", (), lambda: _tomorrow(1)), x, ground, s, op=op)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def flame(x, yb, yt, w=60, col="#ff8a1a", op=1.0):
    g = rglow(x, (yb + yt) / 2, w * 3, col, .35 * op)
    g += P(f"M {x - w / 2},{yb} Q {x - w * .7},{(yb + yt) * .55} {x - w * .1},{yt + 40} Q {x},{yt - 30} {x + w * .15},{yt + 30} Q {x + w * .7},{(yb + yt) * .55} {x + w / 2},{yb} Z", col, op=.85 * op, flt="glow")
    g += P(f"M {x - w * .22},{yb} Q {x - w * .3},{(yb + yt) * .6} {x},{yt + 80} Q {x + w * .3},{(yb + yt) * .6} {x + w * .22},{yb} Z", "#ffe6a0", op=.9 * op)
    return g


def sword(x, y, ln=520, ang=0, fire=0.0):
    """Cinderbrand: a broad dark blade with ember cracks, black crossguard and grip. Origin at the pommel, blade along +x."""
    b = P(f"M 60,-10 L {ln},-14 L {ln + 40},0 L {ln},14 L 60,10 Z", "#3a3238", stroke="#0a0608", sw=3)
    b += P(f"M 70,0 L {ln + 20},0", stroke="#8a7a88", sw=2, op=.7)
    b += P(f"M 100,-6 L 150,2 L 230,-5 L 300,3 L 400,-4", stroke="#ff7a2a", sw=2, op=.5 + fire * .5, flt="glow")
    b += R(40, -34, 20, 68, "#14101a", rx=5, stroke="#3a3040", sw=2) + R(-20, -9, 62, 18, "#2a1a14", rx=6, stroke="#0a0604", sw=2) + E(-24, 0, 12, 12, "#1a1014", stroke="#3a3040", sw=2)
    g = b
    if fire:
        for i in range(7):
            fx = 140 + i * (ln - 160) / 6
            g += flame(fx, -6, -60 - 40 * fire - (i % 3) * 22, 36 + 8 * fire, op=min(1, fire))
    return G(g, x, y, 1, rot=ang)


DK = "dorian_armor"


def gb(x, y, s, expr=None, lit=None, rot=0, flip=False):
    """Dorian (scarred, loose hair) in plain gray inquiry clothes: his head with a gray tunic bust drawn under it."""
    body = (P("M -175,270 L -170,200 Q -120,150 -45,132 L 45,132 Q 120,150 170,200 L 175,270 Z", "#5a5a64", stroke="#26262e", sw=3)
            + P("M -40,132 L 0,196 L 40,132", "#44444e", stroke="#26262e", sw=2) + R(-24, 90, 48, 60, "#e8d2c0", op=.0)
            + P("M -30,56 L -30,140 Q 0,176 30,140 L 30,56 Z", "#e2cbb8", stroke="#9a7a66", sw=1.5))
    return G(body + hd(DK, 0, 0, 1, expr, lit, body=False), x, y, s, rot=rot, sx=(-s if flip else None))


def grayfig(x, ground, s, expr=None, lit=None):
    return '<g style="filter:grayscale(1) brightness(.85)">' + F(DK, DK, x, ground, s, lit, expr) + '</g>'


def hall(h, seed, hy=.5):
    return loc_tribunal(W, h, seed=seed, hy=hy)


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = hall(h, 1, .46)
    fy = h * .46
    for i, x in enumerate((290, 400, 510)):
        g += F("x_vigil", "x_vigil", x, fy + 8, .24, DU, BLANK)
    g += crowd(8, 20, 170, h * .72, .5, 3, "#120d18", 2) + crowd(8, 630, 785, h * .72, .5, 4, "#120d18", 2)
    g += rglow(150, h * .72, 90, "#ff6a4a", .1) + rglow(650, h * .72, 90, "#ff6a4a", .1)
    g += shadow(400, h * .93, 70) + grayfig(400, h * .95, .5, BLANK, DU)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P2
def p2():
    h = 600
    g = hall(h, 2, .5) + dim(h, .3)
    s, z = shot_bust("x_vigil", h, dict(eyes="half", mouth="flat", brow="flat"), DU, side=1, s=1.55)
    g += s
    pg = R(0, 0, 250, 300, "#e8dcc0", stroke="#6a5a40", sw=2)
    for i in range(10):
        pg += R(18, 30 + i * 24, 214 - (i % 3) * 30, 5, "#6a5a48", op=.7)
    g += G(pg, 130, 330, 1, rot=-6) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 44), (4, 22, 44)])


# ---------------------------------------------------------------- P3
def p3():
    h = 720
    g = hall(h, 3, .42) + dim(h, .25)
    g += crowd(5, 20, 300, h * .6, .5, 7, "#100b16", 1) + crowd(5, 560, 780, h * .62, .5, 8, "#100b16", 1)
    g += shadow(400, h * .98, 120)
    s, z = shot_hero("x_citizen_f", "x_citizen_f", h, dict(eyes="normal", mouth="grit", brow="angry", tears=True), DU, x=520)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 6, 42)])


# ---------------------------------------------------------------- P4
def p4():
    h = 700
    g = hall(h, 4, .4) + dim(h, .4)
    g += gb(400, h * .46, 2.5, BLANK, DU) + vignette(W, h, .6)
    return panel(h, g, zone="split", at=[(4, 3, 42), (54, 80, 38), None, None])


# ---------------------------------------------------------------- P5
def p5():
    h = 440
    g = hall(h, 5, .5) + dim(h, .3)
    g += rglow(400, h * .5, 200, "#c8905a", .2)
    g += R(330, h * .26, 140, h * .5, "#e8c890", op=.28, flt="blur14")
    g += shadow(400, h * .86, 60) + grayfig(400, h * .88, .34, BLANK, DU)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P6
def p6():
    h = 700
    g = loc_ashgrave_room(W, h, seed=6)
    g += E(560, h * .9, 220, 22, "#000", op=.35, flt="blur14")
    g += R(380, h * .6, 360, 30, "#d8d0e0", rx=8, op=.0)
    s, z = shot_bust("imogen", h, dict(eyes="dead", mouth="smile", brow="soft"), RA, side=1, s=1.45)
    g += s + R(0, 0, W, h, "#0a1030", op=.12) + vignette(W, h, .4)
    return panel(h, g, zone="left", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P7
def p7():
    h = 620
    g = loc_ashgrave_room(W, h, seed=7) + dim(h, .15, "#101830")
    g += hd("imogen", 580, h - 255 * 1.05 - 40, 1.05, dict(eyes="dead", mouth="smile", brow="soft"), RA) + E(220, h, 220, 40, "#000", op=.35, flt="blur14")
    g += gb(250, h - 255 * 1.55 + 30, 1.55, dict(eyes="normal", mouth="frown", brow="soft"), RA) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(48, 5, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = loc_ashgrave_room(W, h, seed=8) + dim(h, .25, "#101830")
    s, z = shot_close("imogen", h, dict(eyes="dead", mouth="smile", brow="soft"), RA, side=-1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 6, 42)])


# ---------------------------------------------------------------- P9
def p9():
    h = 500
    g = loc_ashgrave_room(W, h, seed=9) + dim(h, .45, "#101830")
    s, z = shot_eyes(DK, h, dict(eyes="normal", mouth="flat", brow="flat", welling=True, hl=True), RA)
    g += s
    g += P("M 452,150 Q 456,200 452,236", stroke="#cfe0ff", sw=5, op=.85, flt="glow") + E(452, 244, 5, 7, "#e8f0ff", op=.9)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P10
def p10():
    h = 640
    g = mood_bg("sepia", h, seed=10) + R(0, 0, W, h, "#6a4a22", op=.3)
    inner = loc_ashgrave_room(W, h, seed=10) + R(0, 0, W, h, "#7a5a2a", op=.55)
    inner += rglow(400, 200, 300, "#ffe0a0", .3)
    inner += hd("imogen", 520, 250, 2.0, dict(eyes="closed", mouth="open", brow="soft", blush=True), GO)
    inner += hd("dorian", 270, 420, 1.0, dict(eyes="normal", mouth="smile", brow="soft"), GO, body=False) + P("M 190,520 Q 270,480 350,520 L 360,640 L 180,640 Z", "#6a5a48", stroke="#2a2016", sw=3)
    medal = P("M -14,-60 L -6,-6 M 14,-60 L 6,-6", stroke="#a02a2a", sw=8) + E(0, 8, 24, 24, "#ffd56b", stroke="#8a6a1a", sw=3) + P("M -10,8 l 6,-8 l 4,10 l 6,-12 l 4,10", stroke="#8a6a1a", sw=2)
    inner += G(medal, 120, 540, 1.5)
    inner += R(0, 0, W, h, "#4a3010", op=.18) + vignette(W, h, .7)
    fr = R(30, 30, 740, h - 60, "#eadcb8", op=0) + R(26, 26, 748, h - 52, "none", stroke="#f0e2c0", sw=14)
    g += G(inner, 0, 0, 1) + fr
    return panel(h, g, zone="split", at=[(4, 4, 56), (4, 82, 56)])


def study(h, seed, night=True):
    return loc_white_study(W, h, seed=seed, night=night)


def paper(x, y, w, hh, rot=0, lines=8, col="#efe6cf"):
    g = R(0, 0, w, hh, col, stroke="#7a6a48", sw=3) + R(0, 0, w, 6, "#d8c8a0", op=.6)
    for i in range(lines):
        g += R(24, 40 + i * (hh - 70) / max(1, lines), w * (.5 + .4 * ((i * 7) % 3) / 3), 4, "#8a7a5a", op=.45)
    return G(g, x, y, 1, rot=rot)


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = study(h, 11)
    g += R(300, h * .28, 200, h * .6, "#5a4a3a", stroke="#1a1208", sw=4) + R(312, h * .3, 176, h * .56, "#2a1e14")
    g += rglow(400, h * .55, 160, "#ffe0a0", .25)
    g += shadow(400, h * .9, 80, .5) + F(DK, DK, 400, h * .9, .5, NI, BLANK)
    g += G(E(0, 0, 9, 9, "#ffd56b", stroke="#7a5216", sw=2) + P("M 0,8 l 0,18 l 8,0 M 0,18 l 6,0", stroke="#d8a530", sw=3), 436, h * .55, 1.2) + rglow(436, h * .55, 24, "#ffe08a", .6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P12
def p12():
    h = 560
    g = study(h, 12) + dim(h, .15, "#0a1030")
    s, z = shot_bust(DK, h, dict(eyes="normal", mouth="flat", brow="soft", look=(-3, 2)), NI, side=-1, s=1.5)
    g += s
    book = R(0, 0, 250, 330, "#f2eef4", stroke="#6a6078", sw=3) + R(0, 0, 26, 330, "#dcd4e0") + R(60, 110, 170, 70, "#e8dcc0", stroke="#8a7a58", sw=2) + R(74, 130, 140, 5, "#4a3a28") + R(74, 146, 120, 5, "#4a3a28") + E(60, 270, 16, 16, "none", stroke="#d8a830", sw=3)
    g += G(book, 470, 190, 1.1, rot=8) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P13
def p13():
    h = 480
    g = mood_bg("dusk", h, seed=13) + R(0, 0, W, h, "#d8ccb0", op=.12)
    pg = paper(40, 30, 720, h - 60, 0, 0, "#efe6cf")
    g += pg + R(40, 30, 720, 14, "#c8b890", op=.5) + rglow(400, 240, 360, "#fff0c8", .18)
    g += E(690, 400, 40, 40, "none", stroke="#d8a830", sw=4, op=.6) + P("M 668,400 l 44,0 M 690,378 l 0,44", stroke="#d8a830", sw=3, op=.6)
    s, z = shot_hand(h, "hold", x=40, y=h * .62, s=2.2, ang=-90, lit=NI, side=1)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(10, 20, 80)])


# ---------------------------------------------------------------- P14
def p14():
    h = 480
    g = mood_bg("dusk", h, seed=14) + rglow(400, 240, 280, "#fff0c8", .12)
    rnd = random.Random(14)
    for i in range(14):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(40, 140)
        x, y = 400 + math.cos(a) * r * 1.4, 220 + math.sin(a) * r * .8
        g += P(f"M {x:.0f},{y:.0f} l {rnd.uniform(-60, 60):.0f},{rnd.uniform(-50, 50):.0f} l {rnd.uniform(-40, 40):.0f},{rnd.uniform(20, 60):.0f} Z", "#efe6cf", stroke="#7a6a48", sw=2)
    s, z = shot_hand(h, "fist", x=400, y=h * .12, s=3.2, ang=0, lit=NI)
    g += s + speed_lines(400, 240, W, h, n=40, r0=130, color="#ffffff", op=.22, seed=14) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 500
    g = study(h, 15) + dim(h, .3, "#0a1030")
    s, z = shot_eyes(DK, h, dict(eyes="half", mouth="flat", brow="flat", look=(0, 4)), NI)
    g += s + R(0, h * .55, W, h * .45, "#efe6cf", op=.12) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P16
def p16():
    h = 560
    g = study(h, 16) + dim(h, .35, "#0a1030")
    s, z = shot_bust(DK, h, dict(eyes="dead", mouth="flat", brow="flat"), NI, side=1, s=1.6)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 8, 40)])


# ---------------------------------------------------------------- P17
def p17():
    h = 560
    g = study(h, 17) + dim(h, .3, "#0a1030")
    g += R(0, h * .72, W, h * .28, "#8a90a8", op=.6)
    slip = R(0, 0, 360, 190, "#f0e6c8", stroke="#7a6a48", sw=3) + R(0, 0, 360, 8, "#d8c8a0")
    slip += T(180, 62, "CALLOWAY, WREN", 40, "#2a1a10", anchor="middle", font="VT323") + T(180, 106, "SEALED.", 36, "#2a1a10", anchor="middle", font="VT323")
    slip += T(180, 152, "= THE SILENT CALAMITY", 34, "#8a1a1a", anchor="middle", font="VT323") + E(330, 160, 22, 22, "#9a1a1a", stroke="#4a0808", sw=3)
    g += G(shadow(0, 0, 0), 0, 0)
    g += E(420, h * .8, 200, 22, "#000", op=.4, flt="blur10") + G(slip, 220, 170, .95, rot=-9)
    for i in range(4):
        g += P(f"M {300 + i * 70},{60 + i * 6} l {-10 + i * 4},-40", stroke="#fff", sw=2, op=.25)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P18
def p18():
    h = 760
    g = mood_bg("violet", h, seed=18)
    def inset(x, y, w, hh, content, rot=0):
        cid = uid("in")
        return G(f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{w}" height="{hh}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>' + R(0, 0, w, hh, "none", stroke="#e8dcff", sw=5), x, y, 1, rot=rot)
    a = mood_bg("violet", 330, seed=3) + R(0, 0, 400, 330, "#000", op=.2) + G(hush("#a673ff", True), 150, 330 - 965 * .42, .42) + hd(DK, 330, 290, .75, dict(eyes="wide", mouth="open", brow="worried"), VI, rot=-70)
    b = loc_iron_door(400, 300, seed=5) + R(0, 0, 400, 300, "#1a0a30", op=.35) + G(hush("#a673ff", True), 250, 290 - 965 * .3, .3) + rglow(250, 160, 90, "#c9a5ff", .3)
    c = mood_bg("violet", 300, seed=9)
    for i, r in enumerate((40, 80, 120)):
        c += E(200, 150, r * 1.2, r * .5, "none", stroke="#ffd56b" if i % 2 else "#c9a5ff", sw=4, op=.85, flt="glow")
    c += rglow(200, 150, 120, "#ffd56b", .3) + speed_lines(200, 150, 400, 300, n=40, r0=40, color="#ffffff", op=.3, seed=18)
    g += inset(30, 30, 400, 330, a, -2) + inset(370, 250, 400, 300, b, 2) + inset(30, 560, 400, 170, c, -1)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(54, 84, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 760
    g = study(h, 19) + dim(h, .45, "#0a1030")
    s, z = shot_close(DK, h, dict(eyes="normal", mouth="flat", brow="flat", welling=True, hl=True), NI, side=-1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 6, 44), (52, 24, 44), (52, 44, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 760
    g = study(h, 20) + dim(h, .35, "#1a0a10")
    g += R(660, h * .2, 18, h * .6, "#3a2a20") + R(620, h * .3, 100, 10, "#3a2a20") + R(620, h * .5, 100, 10, "#3a2a20")
    g += rglow(300, h * .5, 280, "#ff3a2a", .12)
    s, z = shot_hero(DK, DK, h, dict(eyes="normal", mouth="flat", brow="sharp"), FI, x=190)
    g += s
    rnd = random.Random(20)
    for i in range(7):
        x, y = rnd.uniform(40, 360), rnd.uniform(h * .2, h * .8)
        g += P(f"M {x:.0f},{y:.0f} q 40,-20 80,6 l -6,18 q -40,-16 -76,-2 Z", "#8a1e22", stroke="#3a0608", sw=2) if i % 2 else P(f"M {x:.0f},{y:.0f} q 30,10 70,-8 l 6,16 q -34,22 -72,8 Z", "#dccfb8", stroke="#6a5a48", sw=2)
    g += sword(620, h * .86, 330, -80, .0) + speed_lines(200, h * .4, W, h, n=40, r0=240, color="#ff9a5a", op=.18, seed=20) + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 5, 44), (52, 14, 44), (52, 23, 44)])


def wick(h, seed):
    return loc_wickworks(W, h, seed=seed)


def tier_diagram(x, y, w, hh, col="#2a4a7a", label=True, size=22):
    """Six stacked tiers of the Wick, each narrower toward the summit (THE HEART)."""
    g = ""
    for i in range(6):
        t = i / 5
        ww = w * (1 - t * .62)
        y0 = y + hh - (i + 1) * hh / 6
        g += R(x + (w - ww) / 2, y0, ww, hh / 6 - 4, "none", stroke=col, sw=3)
        g += R(x + (w - ww) / 2 + 8, y0 + 8, ww - 16, 4, col, op=.5) + R(x + (w - ww) / 2 + 8, y0 + 18, (ww - 16) * .6, 3, col, op=.4)
    g += E(x + w / 2, y + 12, 16, 14, "none", stroke="#c03030", sw=3)
    if label:
        g += T(x + w / 2 + 28, y + 18, "THE HEART", size, "#a02020", font="VT323")
    return g


# ---------------------------------------------------------------- P21
def p21():
    h = 620
    g = wick(h, 21) + dim(h, .1, "#101828")
    mud = mud_splash(130, h * .7, 90, seed=3) + mud_splash(300, h * .75, 70, seed=4)
    g += R(480, h * .72, 300, 24, "#4a3a2a", stroke="#1a1008", sw=3) + R(500, h * .74, 14, h * .2, "#2a1c10") + R(750, h * .74, 14, h * .2, "#2a1c10")
    g += shadow(180, h * .93, 90) + shadow(330, h * .93, 80) + shadow(620, h * .93, 80)
    g += F("otto", "otto", 180, h * .98, .42, DU, dict(eyes="wide", mouth="open", brow="worried")) + F("x_student_f", "x_student_f", 330, h * .98, .4, DU, dict(eyes="normal", mouth="flat", brow="worried"))
    g += F("june", "june", 640, h * .98, .44, DU, dict(eyes="normal", mouth="flat", brow="soft"), True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 14, 54)])


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = wick(h, 22) + dim(h, .3, "#101828")
    g += hd("otto", 600, h - 255 * 1.05 - 20, 1.05, dict(eyes="normal", mouth="smile", brow="soft"), DU) + E(260, h, 220, 40, "#000", op=.35, flt="blur14")
    g += hd("june", 260, h - 255 * 1.55 + 20, 1.55, dict(eyes="closed", mouth="smile", brow="worried", welling=True), DU)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 38), (56, 22, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 560
    g = wick(h, 23) + dim(h, .4, "#101828")
    tube = R(-20, -40, 420, 80, "#9a7a4a", rx=14, stroke="#3a2a10", sw=3) + R(-20, -24, 420, 8, "#e8cf94", op=.6) + R(60, -40, 14, 80, "#6a4a22") + R(320, -40, 14, 80, "#6a4a22")
    g += G(tube, 180, 400, 1.0, rot=-14)
    s, z = shot_hand(h, "hold", x=330, y=300, s=2.4, ang=-95, lit=DU)
    g += s + hd("otto", 640, 230, .9, dict(eyes="wide", mouth="open", brow="worried"), DU) + hd("june", 560, 480, 0.001, None, DU)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (58, 40, 38), (4, 20, 40)])


# ---------------------------------------------------------------- P24
def p24():
    h = 1100
    g = loc_records_room(W, h, seed=24) + dim(h, .55, "#0a0818")
    g += rglow(400, h * .55, 420, "#ffcf7a", .3)
    s, z = shot_bust("june", h * .5, dict(eyes="normal", mouth="flat", brow="soft", look=(0, 4)), GO, side=-1, s=1.3)
    g += G(s, 0, 40, 1)
    sch = R(0, 0, 640, 560, "#e8ddc2", stroke="#6a5a3a", sw=4) + R(0, 0, 640, 560, "#6a8ab0", op=.1)
    sch += tier_diagram(150, 90, 340, 400, "#2a4a7a", True, 30)
    sch += T(320, 40, "THE WICK - CORE SCHEMATIC - SIX TIERS", 30, "#2a3a5a", anchor="middle", font="VT323") + T(320, 536, "RESTRICTED: HIGH TALLIER ONLY", 26, "#a02020", anchor="middle", font="VT323")
    sch += E(570, 70, 36, 36, "none", stroke="#a02020", sw=4)
    g += G(sch, 80, 500, 1.0, rot=-3) + shadow(400, 1080, 300, .5)
    g += rglow(110, 380, 140, "#ffcf7a", .5) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(48, 4, 46)])


# ---------------------------------------------------------------- P25
def p25():
    h = 600
    g = mood_bg("dusk", h, seed=25) + rglow(400, 300, 400, "#ffcf7a", .2)
    g += G(R(0, 0, 640, 520, "#e8ddc2", stroke="#6a5a3a", sw=4) + tier_diagram(170, 60, 300, 400, "#3a3a4a", False), 80, 50, 1.0, rot=2)
    for i in range(6):
        g += T(520, 440 - i * 66, f"{i + 1}", 34, "#a02020", font="VT323", anchor="middle")
    g += G(P("M 0,0 L 0,-120", stroke="#e0b030", sw=10) + P("M 0,0 L 0,10", stroke="#3a2a20", sw=10), 400, 100, 1, rot=-30)
    s, z = shot_hand(h, "hold", x=640, y=60, s=2.6, ang=150, lit=GO)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(4, 82, 56)])


# ---------------------------------------------------------------- P26
def p26():
    h = 620
    g = wick(h, 26) + dim(h, .35, "#102040") + rglow(560, h * .5, 340, "#6fb8ff", .35)
    g += R(480, h * .15, 230, h * .8, "#0a1020", op=.7) + R(500, h * .2, 190, h * .75, "#8ab8ff", op=.18)
    for x, s in ((470, .42), (700, .44), (590, .4)):
        g += F("x_auditor", "x_auditor", x, h * .95, s, BLUE, dict(eyes="normal", mouth="flat", brow="flat"))
    g += shadow(590, h * .95, 90) + F("hask", "hask", 590, h * .97, .52, BLUE, dict(eyes="normal", mouth="smirk", brow="sharp"))
    g += hd("june", 150, h - 255 * 1.35 + 40, 1.35, dict(eyes="wide", mouth="o", brow="worried", sweat=True), BLUE, flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 42), (4, 18, 42)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = mood_bg("night", h, seed=27) + R(0, h * .8, W, h * .2, "#0a0e1c")
    g += rglow(560, h * .25, 200, "#ffcf7a", .5) + speed_lines(560, h * .25, W, h, n=60, r0=30, color="#ffe9b0", op=.35, seed=27)
    g += E(560, h * .25, 22, 22, "#fff2c0", op=.9, flt="glow") + particles(480, h * .1, 160, 160, n=24, color="#ffe9b0", rmax=3, seed=27)
    wr = P("M 0,0 L 120,0", stroke="#9a9aa8", sw=14) + E(130, 0, 24, 18, "none", stroke="#9a9aa8", sw=10) + E(-4, 0, 12, 12, "none", stroke="#9a9aa8", sw=8)
    g += G(wr, 380, h * .33, 1, rot=-20) + P(f"M 200,{h * .45} Q 300,{h * .4} 360,{h * .34}", stroke="#fff", sw=2, op=.3)
    g += R(150, h * .86, 200, 16, "#2a3040") + E(250, h * .87, 70, 10, "#02030a")
    g += G(human_silhouette(300, "#050610"), 180, h * .82, .45, rot=35)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[(10, 82, 44)])


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = loc_pipe_inside(W, h, seed=28, glow="#8a6aff") + R(0, 0, W, h, "#4a2a8a", op=.15)
    g += mist(0, h * .3, W, h * .5, n=7, color="#9a7aff", op=.25, seed=28)
    g += G(R(-10, -20, 40, 200, "#9a7a4a", rx=10, stroke="#3a2a10", sw=3), 590, 400, 1, rot=12)
    g += E(300, h, 220, 30, "#000", op=.3, flt="blur14") + hd("june", 330, h - 255 * 1.5 + 30, 1.5, dict(eyes="pin", mouth="grit", brow="worried", sweat=True), VI, rot=-6)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, (4, 3, 40), (4, 18, 40)] if False else None)


# ---------------------------------------------------------------- P29
def p29():
    h = 560
    g = loc_pipe_inside(W, h, seed=29, glow="#6fb8ff", depth=16)
    for i, (x, y, s) in enumerate(((400, .5, .09), (372, .52, .08), (432, .52, .08), (350, .5, .1))):
        g += G(human_silhouette(300, "#02040a"), x, h * y + 90 * (s * 3), s * 3.2)
        g += E(x, h * y - 20, 10, 10, "#bfe0ff", op=.9, flt="glow")
    g += rglow(400, h * .46, 200, "#6fb8ff", .45) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P30
def p30():
    h = 620
    g = loc_outer_ward(W, h, seed=30, fire=True) + dim(h, .35, "#1a0a06")
    g += R(500, h * .72, 300, h * .28, "#0a0608") + P(f"M 540,{h * .8} l 0,{h * .16} M 590,{h * .8} l 0,{h * .16} M 640,{h * .8} l 0,{h * .16} M 690,{h * .8} l 0,{h * .16}", stroke="#3a3030", sw=7)
    g += R(520, h * .78, 220, 10, "#3a3030") + R(520, h * .95, 220, 10, "#3a3030")
    g += shadow(260, h * .84, 60) + F(DK, DK, 260, h * .85, .4, FI, BLANK) + dim(h, .0)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


def tube_obj(x, y, rot=0, s=1.0):
    t = R(-20, -34, 300, 68, "#9a7a4a", rx=12, stroke="#3a2a10", sw=3) + R(-20, -20, 300, 7, "#e8cf94", op=.6) + R(40, -34, 12, 68, "#6a4a22") + R(220, -34, 12, 68, "#6a4a22")
    return G(t, x, y, s, rot=rot)


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = loc_outer_ward(W, h, seed=31, fire=False) + dim(h, .35, "#08183a") + rglow(560, h * .5, 300, "#6fb8ff", .25)
    g += F("x_auditor", "x_auditor", 90, h * .96, .5, BLUE, dict(eyes="normal", mouth="flat", brow="flat")) + F("x_auditor", "x_auditor", 720, h * .96, .5, BLUE, dict(eyes="normal", mouth="flat", brow="flat"), True)
    g += hd("hask", 580, h - 255 * 1.05 - 60, 1.05, dict(eyes="normal", mouth="flat", brow="sharp"), BLUE) + E(560, h * .6, 40, 40, "#8ad0ff", op=.5, flt="glow")
    g += hd("june", 270, h - 255 * 1.55 + 20, 1.55, dict(eyes="pin", mouth="open", brow="angry", sweat=True), BLUE, rot=-8)
    g += R(150, h * .92, 500, 16, "#14101a", op=.8) + tube_obj(520, h * .9, 10, .5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (58, 4, 38)])


# ---------------------------------------------------------------- P32
def p32():
    h = 520
    g = loc_outer_ward(W, h, seed=32, fire=True) + dim(h, .45, "#1a0a06")
    g += crowd(3, 560, 740, h * .6, .28, 5, "#050408") + G(human_silhouette(300, "#050408"), 650, h * .66, .26) + rglow(650, h * .55, 90, "#6fb8ff", .3)
    s, z = shot_eyes(DK, h, dict(eyes="wide", mouth="flat", brow="soft", hl=True), FI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = mood_bg("fire", h, seed=33) + dim(h, .2, "#100404")
    g += rglow(420, h * .5, 360, "#ff7a1a", .4)
    g += sword(40, h * .62, 700, -14, 1.0)
    s, z = shot_hand(h, "hold", x=70, y=h * .4, s=2.2, ang=100, glove=True, lit=FI)
    g += s + speed_lines(420, h * .5, W, h, n=50, r0=160, color="#ffb35a", op=.3, seed=33) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P34
def p34():
    h = 700
    g = loc_outer_ward(W, h, seed=34, fire=True) + dim(h, .3, "#1a0a06")
    inner = ""
    for x, r in ((130, -18), (680, 22)):
        inner += G(F("x_auditor", "x_auditor", x, h * .96, .55, BLUE, dict(eyes="wide", mouth="open", brow="worried")), 0, 0, 1, rot=r)
    inner += F(DK, DK, 400, h * .98, .7, FI, dict(eyes="normal", mouth="grit", brow="angry"))
    inner += P(f"M 120,{h * .55} Q 400,{h * .15} 700,{h * .5}", stroke="#ffb03a", sw=44, op=.8, flt="glow") + P(f"M 140,{h * .55} Q 400,{h * .2} 680,{h * .5}", stroke="#fff0c0", sw=14, op=.9)
    inner += E(150, h * .45, 40, 40, "#ff8a2a", op=.7, flt="glow")
    g += dutch(inner, h, -5) + shot_impact(h, 400, h * .4, "#ffb35a")[0] + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P35
def p35():
    h = 560
    g = loc_outer_ward(W, h, seed=35, fire=True) + dim(h, .3, "#1a0a06") + rglow(200, h * .6, 260, "#ff7a1a", .3)
    s, z = shot_bust("hask", h, dict(eyes="wide", mouth="frown", brow="worried", sweat=True), FI, side=1, s=1.5)
    g += s + E(620, 250, 36, 36, "#8ad0ff", op=.35, flt="glow") + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 6, 44)])


# ---------------------------------------------------------------- P36
def p36():
    h = 580
    g = loc_outer_ward(W, h, seed=36, fire=True) + dim(h, .4, "#1a0a06")
    s, z = shot_close(DK, h, dict(eyes="dead", mouth="flat", brow="flat"), FI, side=1, tilt=2)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 8, 40), (4, 24, 40)])


# ---------------------------------------------------------------- P37
def p37():
    h = 700
    g = loc_outer_ward(W, h, seed=37, fire=False) + dim(h, .3, "#1a0a06")
    g += crowd(6, 480, 780, h * .6, .4, 9, "#0a0a18") + "".join(E(x, h * .5, 6, 6, "#8ad0ff", op=.9, flt="glow") for x in (500, 560, 640, 700, 740))
    for i in range(9):
        x = 40 + i * 90
        g += flame(x + (i % 2) * 20, h * .8, h * .22 + (i % 3) * 50, 100, op=.95)
    g += R(0, h * .78, W, h * .22, "#1a0a06", op=.6) + rglow(300, h * .6, 350, "#ff7a1a", .35)
    g += F(DK, DK, 220, h * .98, .62, FI, dict(eyes="normal", mouth="grit", brow="sharp"))
    g += hd("june", 150, h * .58, .55, dict(eyes="pin", mouth="open", brow="worried"), FI, rot=165) + tube_obj(320, h * .66, -50, .4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 6, 40)])


# ---------------------------------------------------------------- P38
def p38():
    h = 640
    g = loc_sewer_tunnel(W, h, seed=38) + dim(h, .3, "#08060e")
    g += hd(DK, 540, h - 255 * 1.2 - 10, 1.2, dict(eyes="normal", mouth="smirk", brow="flat", look=(-3, 0)), NI, rot=6)
    g += hd("june", 220, 250, 1.35, dict(eyes="normal", mouth="open", brow="angry"), NI, rot=172)
    g += speed_lines(400, h * .5, W, h, n=40, r0=300, color="#fff", op=.12, seed=38) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 40), (56, 60, 40), (56, 74, 40)] if False else None)


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_sewer_tunnel(W, h, seed=39, water=False) + dim(h, .45, "#08060e")
    g += R(330, 0, 140, h, "#bfa88a", op=.1) + P(f"M 330,0 L 470,0 L 560,{h} L 240,{h} Z", "#c8b08a", op=.08)
    for i in range(10):
        g += R(300, 60 + i * 56, 200, 8, "#3a2a20", stroke="#0a0604", sw=2)
    g += R(296, 0, 10, h, "#3a2a20") + R(494, 0, 10, h, "#3a2a20")
    s, z = shot_hand(h, "hold", x=400, y=h * .35, s=2.6, ang=0, glove=True, lit=NI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P40
def p40():
    h = 480
    g = loc_spill(W, h, seed=40, horizon=.55)
    g += rglow(400, h * .5, 360, "#ff9aa0", .3) + loc_pale(W, h * .6, seed=2, horizon=.6).replace("<svg", "<svg") * 0
    g += P(f"M 560,{h * .55} Q 500,{h * .7} 420,{h * .78} T 200,{h * .95}", stroke="#d8dcff", sw=34, op=.28, flt="blur14") + P(f"M 560,{h * .55} Q 500,{h * .7} 420,{h * .78} T 200,{h * .95}", stroke="#ffffff", sw=8, op=.35)
    g += E(240, h * .82, 90, 26, "#05040a") + P(f"M 160,{h * .84} l 20,-30 l 40,10 l 30,-24 l 50,26 Z", "#14101a", stroke="#05040a", sw=2)
    g += shadow(260, h * .82, 30) + F(DK, DK, 270, h * .82, .15, DA, BLANK) + F("june", "june", 308, h * .83, .13, DA, dict(eyes="normal", mouth="flat", brow="soft"))
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 3, 38), (58, 40, 38), (4, 20, 38)])


WK = "wren_tunic"
JX = dict(eyes="normal", mouth="flat", brow="soft", hl=False)


def still(h, seed, time="dusk"):
    g = lake(h, seed, time, .5)
    return g


def logs(h, xs):
    g = ""
    for x, y in xs:
        g += R(x - 50, y, 100, 18, "#3a2a1c", rx=8, stroke="#0a0604", sw=2) + "".join(E(x - 30 + i * 20, y + 4, 4, 3, "#9affb0", op=.8, flt="glow") for i in range(4))
    return g


# ---------------------------------------------------------------- P41
def p41():
    h = 560
    g = still(h, 41, "dusk")
    g += R(0, h * .72, W, 14, "#0a0608") + "".join(P(f"M {x},{h * .72:.0f} L {x + 6},{h * .66:.0f} L {x + 12},{h * .72:.0f} Z", "#2a1c14") for x in range(20, 800, 60))
    g += logs(h, [(560, h * .8), (660, h * .85), (440, h * .87)])
    g += crowd(5, 480, 780, h * .76, .24, 4, "#0a0610")
    g += rglow(150, h * .4, 100, "#ffb86a", .1)
    g += shadow(170, h * .98, 70) + F("kit", "kit", 170, h * .98, .5, VI, dict(eyes="wide", mouth="open", brow="worried"))
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(40, 4, 48)])


# ---------------------------------------------------------------- P42
def p42():
    h = 760
    g = still(h, 42, "dusk") + dim(h, .15)
    g += tom(560, h * .66, .42, op=None)
    g += crowd(7, 20, 330, h * .74, .5, 12, "#0a0610", 2) + crowd(7, 470, 790, h * .76, .5, 13, "#0a0610", 2)
    g += shadow(400, h * .97, 90) + F(DK, DK, 400, h * .98, .62, VI, dict(eyes="normal", mouth="flat", brow="flat"))
    g += hd("june", 450, h * .5, .55, dict(eyes="closed", mouth="flat", brow="soft"), VI, rot=-80, body=False)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P43
def p43():
    h = 600
    g = still(h, 43, "dusk") + R(0, 0, W, h, "#ffb060", op=.07)
    g += R(480, h * .3, 220, h * .5, "#1a1218", stroke="#0a0608", sw=3) + P(f"M 470,{h * .3} L 590,{h * .12} L 710,{h * .3} Z", "#120c12")
    g += speed_lines(520, h * .55, W, h, n=60, r0=200, color="#ffe9b0", op=.22, seed=43)
    g += P(f"M 520,{h * .6} Q 380,{h * .4} 230,{h * .62}", stroke="#ffe9a0", sw=30, op=.35, flt="blur10")
    g += rglow(230, h * .6, 220, "#ffe9a0", .5) + G(crumb(2.0), 230, h * .75, 1) + F("june", "june", 90, h * .98, .5, GO, dict(eyes="wide", mouth="smile", brow="soft")) if False else ""
    g += rglow(280, h * .6, 240, "#ffe9a0", .5) + G(crumb(2.2), 280, h * .78, 1) + "".join(E(150 - i * 40, h * .6 + i * 8, 14 - i * 2, 14 - i * 2, "#ffe9a0", op=.5 - i * .1, flt="glow") for i in range(4))
    g += vignette(W, h, .45)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P44
def p44():
    h = 620
    g = mood_bg("warm", h, seed=44) + rglow(300, 300, 400, "#ffe0a0", .2)
    s, z = shot_close("june", h, dict(eyes="closed", mouth="smile", brow="worried", tears=True, blush=True), GO, side=1)
    g += s
    sc = max(2.2, min(3.2, h / 240))
    cx, cy = 550 - 30 * sc, h * .5 - 10 * sc + 38 * sc
    g += rglow(cx, cy, 80, "#ffe9a0", .6) + G(crumb(1.0), cx, cy + 40, 1, rot=8) + vignette(W, h, .45)
    return panel(h, g, zone="left", at=[(4, 6, 42)])


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = still(h, 45, "dusk") + dim(h, .1)
    g += R(0, h * .62, W, h * .38, "#05060f", op=.7)
    for i in range(4):
        g += E(400, h * .84, 160 + i * 70, 18 + i * 8, "none", stroke="#a9b8ff", sw=2, op=.35 - i * .07)
    g += F("june", "june", 120, h * .62, .22, VI, dict(eyes="normal", mouth="flat", brow="soft"))
    g += hd(WK, 500, h * .56, 1.5, dict(eyes="wide", mouth="tiny", brow="soft", wet=True, hl=False), VI)
    g += R(0, h * .86, W, h * .14, "#05060f", op=.85) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 8, 36)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = still(h, 46, "dusk") + dim(h, .2) + rglow(400, h * .4, 300, "#ffe0a0", .15)
    g += hd(WK, 480, 260, 2.1, dict(eyes="closed", mouth="tiny", brow="soft", hl=False), GO)
    g += hd("june", 270, 440, 1.6, dict(eyes="closed", mouth="smile", brow="worried", tears=True), GO, rot=-10)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 3, 40)] if False else None)


# ---------------------------------------------------------------- P47
def p47():
    h = 720
    g = still(h, 47, "dusk") + dim(h, .2, "#1a0a06")
    g += tom(640, h * .5, .5) + crowd(8, 20, 330, h * .62, .5, 21, "#0a0610", 2) + crowd(6, 580, 790, h * .66, .45, 22, "#0a0610")
    g += G(back_head(WK, rim="#ff9a5a"), 110, h - 250 * .9, .9) if False else ""
    g += F(WK, "wren_exile", 150, h * .98, .5, FI, JX) + F("june", "june", 90, h * .98, .42, FI, dict(eyes="normal", mouth="flat", brow="worried"))
    g += shadow(480, h * .78, 70) + F(DK, DK, 480, h * .78, .46, FI, dict(eyes="normal", mouth="flat", brow="sharp")) + sword(570, h * .44, 260, -80, 1.0)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 30)])


# ---------------------------------------------------------------- P48
def p48():
    h = 600
    g = still(h, 48, "dusk") + dim(h, .3, "#0a0614")
    s, z = shot_two(WK, "june", h, dict(JX, eyes="normal", brow="sharp"), dict(eyes="wide", mouth="o", brow="worried"), VI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 40)])


# ---------------------------------------------------------------- P49
def p49():
    h = 820
    g = still(h, 49, "dusk") + dim(h, .35, "#1a0a06") + rglow(300, h * .5, 360, "#ff7a1a", .2)
    g += hd(WK, 620, h * .4, 1.1, dict(JX, eyes="normal", brow="soft"), FI, flip=True) + R(0, 0, W, h, "#0a0614", op=.2)
    g += hd(DK, 230, h * .62, 1.9, dict(eyes="normal", mouth="grit", brow="angry", welling=True), FI)
    bl = P("M 0,0 L 600,-8 L 660,0 L 600,8 Z", "#4a4250", stroke="#0a0608", sw=3) + P("M 20,0 L 600,0", stroke="#ff7a2a", sw=2, op=.8, flt="glow")
    g += G(bl, 130, h * .42, 1, rot=-6) + flame(330, h * .39, h * .3, 40, op=.8) + flame(430, h * .385, h * .31, 34, op=.7)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 15, 50)])


# ---------------------------------------------------------------- P50
def p50():
    h = 520
    g = still(h, 50, "dusk") + dim(h, .25, "#1a0a06")
    ring = []
    g += crowd(16, 10, 790, h * .62, .38, 31, "#0a0610", 2) + tom(400, h * .6, .32, op=.9)
    g += shadow(270, h * .86, 40) + F(WK, "wren_exile", 270, h * .88, .33, VI, JX) + shadow(530, h * .86, 40) + F(DK, DK, 530, h * .88, .33, FI, dict(eyes="normal", mouth="flat", brow="sharp"), True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P51
def p51():
    h = 640
    g = still(h, 51, "dusk") + dim(h, .35, "#1a0606")
    s, z = shot_bust(WK, h, dict(JX, eyes="half", brow="sharp"), FI, side=-1, s=1.6)
    g += s
    cx, cy = 230, h - 100 * 1.6
    g += rglow(cx, cy, 120, "#ff2a1a", .7) + E(cx, cy, 24, 24, "#ff4a2a", op=.9, flt="glow") + E(cx, cy, 11, 11, "#ffd0a0")
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 6, 40), (54, 22, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = loc_keep_field(W, h, seed=52, night=True) if False else still(h, 52, "dusk")
    g += dim(h, .3, "#1a0a06") + R(0, h * .86, W, h * .14, "#2a2430") + R(0, h * .86, W, 5, "#4a4250")
    g += sword(160, h * .92, 480, -3, 0.2) + P(f"M 300,{h * .86} q 10,-40 -4,-80 M 380,{h * .86} q -10,-30 6,-60", stroke="#ffb35a", sw=3, op=.4, flt="blur6")
    s, z = shot_hand(h, "open", x=560, y=h * .08, s=2.6, ang=-6, glove=True, lit=FI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 36)])


# ---------------------------------------------------------------- P53
def p53():
    h = 640
    g = still(h, 53, "dusk") + dim(h, .35, "#0a0614") + R(0, h * .8, W, h * .2, "#2a2430")
    g += hd(DK, 400, h * .72, 1.5, dict(eyes="closed", mouth="frown", brow="worried", tears=True), VI, rot=10)
    g += sword(30, h * .93, 360, -2, 0)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 54), (4, 16, 54)])


# ---------------------------------------------------------------- P54
def p54():
    h = 460
    g = still(h, 54, "dusk") + dim(h, .35, "#0a0614")
    s, z = shot_eyes(WK, h, dict(JX, eyes="half", brow="soft", welling=True, hl=True), VI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P55
def p55():
    h = 600
    g = still(h, 55, "dusk") + dim(h, .3, "#1a0a06")
    g += hd(WK, 190, 240, 1.3, dict(JX, eyes="normal", brow="soft"), FI) + R(0, h * .76, W, h * .24, "#1a1420", op=.7)
    g += sword(130, h * .8, 560, -4, 0)
    s, z = shot_hand(h, "hold", x=380, y=h * .62, s=1.8, ang=90, glove=False, lit=FI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 5, 42), (52, 19, 42)])


# ---------------------------------------------------------------- P56
def p56():
    h = 780
    g = still(h, 56, "dusk") + dim(h, .3, "#0a0614") + rglow(400, h * .5, 300, "#ff7a1a", .15)
    s, z = shot_hero(DK, DK, h, dict(eyes="normal", mouth="flat", brow="flat"), FI, x=400)
    g += s
    g += sword(210, h * .52, 400, 0, 0)
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 36)])


# ---------------------------------------------------------------- P57
def p57():
    h = 600
    g = still(h, 57, "dusk") + dim(h, .3, "#0a0614")
    s, z = shot_two(WK, DK, h, dict(JX, eyes="normal", brow="soft"), dict(eyes="normal", mouth="flat", brow="soft"), VI, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P58
def p58():
    h = 760
    g = loc_stillwater(W, h, seed=58, horizon=.4, time="night")
    g += R(0, h * .4, W, h * .6, "#05060f", op=.5)
    # reflection of the lake and Dorian's face
    g += shadow(220, h * .62, 40) + F(DK, DK, 220, h * .62, .3, NI, BLANK) + "<g opacity='.35'>" + f'<g transform="translate(0,{h * 1.24}) scale(1,-1)">' + F(DK, DK, 220, h * .62, .3, NI, BLANK) + "</g></g>"
    g += E(220, h * .68, 120, 14, "none", stroke="#a9b8ff", sw=2, op=.3) + R(0, h * .84, W, h * .16, "#120c14")
    g += hd("wren_tunic", 600, h * .9, .8, dict(eyes="closed", mouth="flat", brow="soft", hl=False), NI) + hd("june", 520, h * .96, .55, dict(eyes="closed", mouth="smile", brow="soft"), NI, rot=-18, body=False)
    g += rglow(500, h * .88, 40, "#ffe9a0", .5) + G(crumb(.5), 470, h * .98, 1)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(4, 3, 52), (4, 12, 52), (4, 21, 52), (4, 88, 60)] if False else None)
