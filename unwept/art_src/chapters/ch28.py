"""Chapter 28: Envoy Of Ice. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast.tomorrow import tomorrow as _tomorrow
import random

VI = VIOL
NI = DA = DU = GO = FI = CO = VI  # one lighting preset keeps the page small
JK, JF = "wren_tunic", "wren_exile"
DK = "dorian_armor"
JH = dict(hl=False, mouth="flat")
CALM = dict(JH, eyes="half", brow="soft")
BLANK = dict(JH, eyes="normal", brow="flat")
FLAT = dict(eyes="normal", mouth="flat", brow="flat")
SOFT = dict(eyes="normal", mouth="frown", brow="soft")
WORRY = dict(eyes="normal", mouth="frown", brow="worried")
WIDE = dict(eyes="wide", mouth="open", brow="worried")
HARD = dict(eyes="normal", mouth="grit", brow="angry")
SMIRK = dict(eyes="normal", mouth="smirk", brow="soft")
GOLDC = "#ffd56b"
ICE = "#8fd0ff"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def _canon(key, expr):
    e = expr or {}
    if key in (JK, "jonah"):
        return dict(JH, **{k: v for k, v in e.items() if k in ("eyes", "brow", "look", "welling", "tears")}) if e else BLANK
    return expr


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, _canon(key, expr), rim=_rim(lit), lit=lit)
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
    g = G(reuse("tom28", (), lambda: _tomorrow(1)), x, ground, s, op=op)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def MK(s, x, feet, op=None):
    from cast.hush_forms import maelstrom_knight
    return G(reuse("mk28", (), lambda: maelstrom_knight(1)), x, feet - 965 * s, s, op=op)


def refl(svg, x, gy, op=.35, blur=True):
    """Mirror image of a layer under a ground line gy (the water reflection)."""
    return f'<g opacity="{op}" transform="translate(0,{2 * gy}) scale(1,-1)">{svg}</g>'


def bellwether(x, ground, s=1.0):
    body = G(human_silhouette(300, "#1c1620"), 0, 0, 1)
    robe = P("M -52,-250 L 52,-250 L 84,0 L -84,0 Z", "#1c1620", stroke="#0a0610", sw=2)
    bell = P("M -46,-292 Q -46,-390 0,-400 Q 46,-390 46,-292 L 62,-276 L -62,-276 Z", "#a8723a", stroke="#3a2210", sw=3) + P("M -30,-370 Q -32,-320 -40,-292", stroke="#e8b878", sw=5, op=.7)
    dr = E(0, -150, 56, 56, "#3a2418", stroke="#0a0604", sw=3) + E(0, -150, 46, 46, "#8a6a4a", stroke="#2a1608", sw=2)
    return G(body + robe + bell + dr, x, ground, s)


def chamber(h, seed, dark=.0):
    g = loc_crown_chamber(W, h, seed=seed)
    return g + (dim(h, dark) if dark else "")


def table(h, y0, col="#e8e4f0"):
    """The white Concord table with the gold map, seen across the frame; top edge at y0."""
    g = P(f"M -20,{y0} L {W + 20},{y0} L {W + 60},{h} L -60,{h} Z", col, stroke="#9a94b0", sw=3)
    g += P(f"M 90,{y0 + 14} L {W - 90},{y0 + 14} L {W - 40},{h - 20} L 40,{h - 20} Z", "#c8a850", op=.55)
    for i in range(6):
        g += P(f"M {160 + i * 90},{y0 + 18} q 30,{(h - y0) * .3:.0f} {-40 + i * 20},{(h - y0) * .8:.0f}", stroke="#7a5a20", sw=2, op=.5)
    return g + R(0, y0 - 4, W, 6, "#fff", op=.45)


def seated(key, fkey, x, y0, s, lit, expr=None):
    """A figure seated behind a table whose top edge is y0: waist hidden by the table."""
    return F(key, fkey, x, y0 + 480 * s, s, lit, expr)


# ---------------------------------------------------------------- P1
def p1():
    h = 600
    g = chamber(h, 1, .25) + rglow(400, h * .5, 360, "#c8a870", .18)
    y0 = h * .66
    for x, k in ((130, "x_elder"), (250, "severin"), (400, "x_elder"), (520, "cassius"), (660, "x_elder")):
        g += seated(k, k, x, y0, .36, DU, FLAT if k != "cassius" else HARD)
    g += table(h, y0)
    g += shadow(150, h * .98, 60) + F("hask", "hask", 110, h * 1.02, .46, DU, FLAT)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (46, 8, 50)])


# ---------------------------------------------------------------- P2
def p2():
    h = 580
    g = chamber(h, 2, .4)
    for i, x in enumerate((90, 230, 650, 740)):
        g += F("x_elder", "x_elder", x, h * .86, .3, VI, WORRY)
    s, z = shot_two("cassius", "x_elder", h, dict(eyes="normal", mouth="grit", brow="flat"), WORRY, VI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 42), (54, 3, 42)])


# ---------------------------------------------------------------- P3
def p3():
    h = 620
    g = chamber(h, 3, .3)
    g += crowd(4, 540, 780, h * .75, .55, 2, "#120d18", 1)
    s, z = shot_bust("severin", h, dict(eyes="half", mouth="flat", brow="soft"), DU, side=-1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(56, 4, 40), (56, 30, 40), (56, 58, 40)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = chamber(h, 4, .35)
    s, z = shot_two("severin", "cassius", h, dict(eyes="half", mouth="flat", brow="soft"), dict(eyes="normal", mouth="grit", brow="flat", sweat=True), DU, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 46), (50, 3, 46)])


# ---------------------------------------------------------------- P5
def p5():
    h = 440
    g = chamber(h, 5, .35)
    g += R(0, h * .5, W, h * .5, "#e8e4f0", op=.9) + R(0, h * .5, W, 4, "#fff", op=.5)
    s, z = shot_hand(h, "fist", x=420, y=h * .22, s=2.8, ang=-8, lit=DU)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = loc_corridor(W, h, seed=6) + dim(h, .6, "#050812")
    blue = "#4fb8ff"
    g += shadow(150, h * .96, 80) + F("hask", "hask", 150, h * .97, .62, NI, FLAT)
    for i, x in enumerate((420, 560, 700)):
        gy = h * (.84 + i * .03)
        g += shadow(x, gy, 40) + F("x_vigil", "x_vigil", x, gy, .42, NI, FLAT)
        g += P(f"M {x - 60},{gy - 170} L {x - 20},{gy - 205}", stroke=blue, sw=5, flt="glow") + rglow(x - 40, gy - 190, 36, blue, .5)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(30, 2, 46), (30, 24, 46)])


# ---------------------------------------------------------------- P7
def p7():
    h = 520
    g = loc_spill(W, h, seed=7)
    g += mist(0, h * .5, W, 160, n=6, color="#8a6ab0", op=.25, seed=3)
    g += sil([(60 + i * 62, h * (.7 + (i % 3) * .035), .42) for i in range(12)], "#1a1230", 300)
    g += shadow(300, h * .92, 50) + F("solenne", "solenne", 300, h * .94, .34, VI, FLAT)
    g += F("iona", "iona", 450, h * .93, .33, VI, FLAT)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    g = loc_spill(W, h, seed=8) + dim(h, .5, "#050a1c")
    for i in range(7):
        x = 60 + i * 110
        y = h * (.78 + (i % 2) * .05)
        g += E(x, y, 46, 14, "#1a1a2a") + P(f"M {x - 44},{y} Q {x},{y - 34} {x + 44},{y}", "#2a2a40", stroke="#0a0a14", sw=2)
    g += rglow(560, h * .8, 200, "#ff8a3a", .25)
    s, z = shot_bust("solenne", h, dict(eyes="half", mouth="frown", brow="worried", welling=True), NI, side=-1, s=1.55)
    g += s + rglow(215, h * .72, 90, "#8fb8ff", .35)
    g += vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(54, 6, 42), (54, 24, 42)])


# ---------------------------------------------------------------- P9
def p9():
    h = 580
    g = loc_spill(W, h, seed=9) + dim(h, .5, "#100608")
    g += rglow(400, h * .85, 340, "#ff8a2a", .5)
    g += P(f"M 380,{h * .9} q 10,-50 20,-60 q 12,10 20,60 Z", "#ffb040", flt="glow") + E(400, h * .9, 40, 8, "#1a0c06")
    s, z = shot_two("solenne", "iona", h, dict(eyes="half", mouth="flat", brow="soft"), dict(eyes="normal", mouth="flat", brow="flat"), FI, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (52, 3, 44), (4, 22, 44)])


# ---------------------------------------------------------------- P10
def p10():
    h = 620
    g = loc_spill(W, h, seed=10) + dim(h, .35)
    s, z = shot_close("iona", h, dict(eyes="normal", mouth="frown", brow="soft"), DU, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 44), (4, 34, 44), (4, 60, 44)])


# ---------------------------------------------------------------- P11
def p11():
    h = 560
    g = lake(h, 11, "dawn", .5)
    g += mist(-60, h * .5, W + 120, 140, n=6, color="#e8b8a0", op=.25, seed=11)
    g += E(400, h * 1.0, 460, 90, "#120c14") + crowd(9, 120, 680, h * .98, .75, 11, "#0c0810", 2)
    g += vignette(W, h, .45)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 1200
    g = lake(h, 12, "dusk", .34) + rglow(400, h * .34, 500, "#ffb890", .2)
    hz = h * .34
    for i, y in enumerate((hz + 110, hz + 230, hz + 380, hz + 560)):
        for j in range(8 - i // 2):
            x = 50 + j * (110 + i * 6) + (i % 2) * 50
            r = 34 + i * 14
            g += E(x, y + r * .5, r, r * .3, "#1a1626") + P(f"M {x - r},{y + r * .5} Q {x},{y - r * .5} {x + r},{y + r * .5} Z", "#6a8a78", op=.85, stroke="#1a1626", sw=2)
    g += sil([(60 + i * 44, hz + 190, .22) for i in range(6)], "#0c0810", 300)
    g += P(f"M 0,{h * .72} Q 400,{h * .68} 800,{h * .73} L 800,{h} L 0,{h} Z", "#241a20")
    g += repeat(wail(1.0), [(170, h * .78, .6)]) + sil([(140, h * .78 - 200, .34), (195, h * .78 - 205, .3)], "#0c0810", 300)
    g += tom(570, h * .76, .55) + E(520, h * .76 - 110, 40, 22, "#6a4a30", stroke="#2a1a10", sw=3)
    g += bellwether(360, h * .87, .75)
    g += sil([(70 + i * 70, h * .95, .62) for i in range(4)], "#0c0810", 300) + sil([(500 + i * 70, h * .96, .62) for i in range(4)], "#0c0810", 300)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 3, 50)])


# ---------------------------------------------------------------- P13
def p13():
    h = 440
    g = loc_fields(W, h, seed=13) + dim(h, .3, "#1a0e24")
    g += R(0, h * .78, W, h * .22, "#2a1c1c") + P(f"M 60,{h * .8} L 740,{h * .72} L 740,{h * .86} L 60,{h * .92} Z", "#3a2a22", stroke="#120a08", sw=3)
    g += tom(250, h + 360, .78)
    g += E(560, h * .72, 14, 8, "#d8d0c0", stroke="#6a6258", sw=2) + P(f"M 552,{h * .72} q 8,-12 16,0", "#b8b0a0", stroke="#6a6258", sw=2)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 5, 44)])


# ---------------------------------------------------------------- P14
def p14():
    h = 600
    g = lake(h, 14, "dusk", .5) + tom(650, h * .6, .2)
    s, z = shot_two("iona", "x_vigil", h, dict(eyes="wide", mouth="o", brow="worried"), dict(eyes="wide", mouth="open", brow="worried", sweat=True), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (52, 3, 44)])


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = loc_keep_field(W, h, seed=15) + dim(h, .15, "#1a0e24")
    g += crowd(8, 20, 380, h * .66, .4, 6, "#0c0810", 2) + crowd(5, 620, 780, h * .66, .4, 7, "#0c0810", 1)
    s, z = shot_hero("kit", "kit", h, dict(eyes="normal", mouth="open", brow="angry"), DU, x=560)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 5, 44)])


# ---------------------------------------------------------------- P16
def p16():
    h = 600
    g = lake(h, 16, "dusk", .5)
    s, z = shot_two("solenne", "kit", h, FLAT, dict(eyes="normal", mouth="flat", brow="worried"), DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 46), (52, 3, 44), (4, 24, 44)])


# ---------------------------------------------------------------- P17
def p17():
    h = 620
    g = loc_granary(W, h, seed=17, fires=2)
    y0 = h * .66
    g += tom(90, h * .7, .4, flip=True)
    for x, k in ((330, JK), (450, "vesk"), (560, DK), (690, "june")):
        g += seated(k, JF if k == JK else k, x, y0, .44, GO, BLANK if k == JK else FLAT)
    g += hd("crumb" if False else "june", 0, 0, .0001)
    g += P(f"M -20,{y0} L {W + 20},{y0} L {W + 60},{h} L -60,{h} Z", "#3a2a22", stroke="#120a08", sw=3)
    g += R(0, y0 - 4, W, 5, "#b89870", op=.5)
    g += E(690, y0 - 170, 22, 16, "#c8a870", stroke="#3a2a22", sw=2)
    g += F("solenne", "solenne", 200, h * 1.12, .55, GO, FLAT, flip=False) if False else ""
    g += G(back_head("solenne", cloth="#e8e4d8"), 190, h - 255 * 1.1, 1.1) + G(back_head("iona", cloth="#2a4a3a"), 370, h - 255 * 1.0 + 20, 1.0)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P18
def p18():
    h = 580
    g = loc_granary(W, h, seed=18, fires=2) + dim(h, .3)
    s, z = shot_two("solenne", DK, h, FLAT, dict(eyes="normal", mouth="flat", brow="flat"), GO)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (54, 3, 42), (4, 20, 44), (54, 20, 42)])


# ---------------------------------------------------------------- P19
def p19():
    h = 560
    g = loc_granary(W, h, seed=19, fires=2) + dim(h, .3)
    s, z = shot_two("june", "iona", h, dict(eyes="normal", mouth="smile", brow="soft"), dict(eyes="half", mouth="smirk", brow="flat"), GO)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 46), (52, 3, 44)])


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = loc_granary(W, h, seed=20, fires=2) + dim(h, .35)
    s, z = shot_bust("solenne", h, FLAT, GO, side=1, s=1.5)
    g += s
    sc = R(180, h * .84, 440, 46, "#e8d098", rx=20, stroke="#7a5a20", sw=3) + R(176, h * .84 - 4, 22, 54, "#a8782a", rx=8) + R(602, h * .84 - 4, 22, 54, "#a8782a", rx=8)
    g += sc + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 42), (4, 28, 42)])


# ---------------------------------------------------------------- P21
def p21():
    h = 560
    g = loc_granary(W, h, seed=21, fires=3) + dim(h, .3)
    s, z = shot_close("vesk", h, dict(eyes="half", mouth="smirk", brow="flat"), FI, side=-1)
    g += s + mist(330, h * .35, 260, 200, n=6, color="#9a9088", op=.4, seed=21, rmin=30, rmax=70)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 6, 42)])


# ---------------------------------------------------------------- P22
def p22():
    h = 480
    g = loc_granary(W, h, seed=22, fires=2) + dim(h, .45)
    s, z = shot_eyes(JK, h, dict(eyes="normal", brow="flat", look=(2, 0)), GO)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P23
def p23():
    h = 560
    g = loc_granary(W, h, seed=23, fires=2) + dim(h, .4)
    s, z = shot_close("solenne", h, dict(eyes="half", mouth="frown", brow="soft", look=(-3, 1)), GO, side=-1, tilt=4)
    g += s + R(500, h * .72, 220, 30, "#e8d098", rx=14, op=.8) + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(56, 6, 40)])


# ---------------------------------------------------------------- P24
def p24():
    h = 600
    g = lake(h, 24, "night", .5)
    gy = h * .9
    a = F("solenne", "solenne", 250, gy, .5, NI, FLAT)
    b = F(JK, JF, 560, gy, .5, NI, BLANK, flip=True)
    g += refl(a + b, 0, gy, .25) + E(400, gy, 400, 18, "#0a1024", op=.55) + shadow(250, gy, 60) + a + b
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = lake(h, 25, "night", .45)
    gy = h * .78
    a = G(back_head("solenne"), 330, gy - 250 * 1.25, 1.25) if False else ""
    s1 = F("solenne", "solenne", 340, gy, .62, NI, FLAT)
    s2 = F(JK, JF, 470, gy, .62, NI, BLANK, flip=True)
    g += refl(s1 + s2, 0, gy, .3) + E(400, gy, 400, 16, "#0a1024", op=.55) + s1 + s2
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P26
def p26():
    h = 560
    g = lake(h, 26, "night", .5) + dim(h, .2)
    s, z = shot_two("solenne", JK, h, dict(eyes="half", mouth="frown", brow="soft", look=(-4, 0)), CALM, NI)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 46), (54, 3, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 480
    g = lake(h, 27, "night", .5)
    s, z = shot_back(JK, h, rim="#7a9cff", x=300, s=1.4)
    g += s + vignette(W, h, .5)
    g += G(back_head("solenne", rim="#7a9cff"), 560, h - 250 * 1.3, 1.3)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 480
    g = lake(h, 28, "night", .5) + dim(h, .3)
    s, z = shot_eyes(JK, h, dict(eyes="half", brow="soft", look=(-4, 0)), NI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P29
def p29():
    h = 640
    g = lake(h, 29, "night", .5) + dim(h, .25)
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="worried", welling=True, hl=True), NI, side=1)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 6, 42), (4, 34, 42)])


# ---------------------------------------------------------------- P30
def p30():
    h = 700
    g = lake(h, 30, "night", .45) + dim(h, .3)
    hy = h * .5
    g += hd(JK, 260, hy - 220, 1.3, CALM, NI)
    r = hd(JK, 400, hy + 220, 1.3, CALM, NI, flip=False)
    g += f'<g opacity=".7" transform="translate(0,{2 * hy}) scale(1,-1)">{hd(JK, 260, hy - 220, 1.3, CALM, NI)}</g>'
    g += f'<g opacity=".55" transform="translate(0,{hy * 2 + 0}) scale(1,-1)"></g>'
    g += MK(.3, 600, hy + 330, op=.6) + R(0, hy, W, 3, "#8fb0ff", op=.6)
    for i in range(6):
        g += P(f"M 150,{hy + 20 + i * 36} Q 400,{hy + 12 + i * 36} 650,{hy + 24 + i * 36}", stroke="#9ab8ff", sw=1.5, op=.25)
    g += vignette(W, h, .55)
    return panel(h, g, zone="split", at=[(52, 8, 44), (52, 30, 44)])


# ---------------------------------------------------------------- P31
def p31():
    h = 560
    g = lake(h, 31, "night", .5) + dim(h, .25)
    s, z = shot_two(JK, "solenne", h, CALM, dict(eyes="half", mouth="smile", brow="soft"), NI, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (54, 3, 42)])


# ---------------------------------------------------------------- P32
def p32():
    h = 440
    g = lake(h, 32, "night", .5) + dim(h, .5, "#04060e")
    s, z = shot_hand(h, "open", x=400, y=h * .22, s=2.8, ang=0, lit=NI)
    g += s + P(f"M 380,{h * .5} l 24,-10 l 18,10 l -6,18 l -26,4 Z", "#f0ead8", stroke="#8a826a", sw=2)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(10, 72, 50)])


# ---------------------------------------------------------------- P33
def p33():
    h = 620
    g = lake(h, 33, "night", .5) + dim(h, .3)
    s, z = shot_bust(JK, h, dict(eyes="half", brow="soft", look=(0, 2)), NI, side=-1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 6, 40), (54, 30, 40)])


# ---------------------------------------------------------------- P34
def p34():
    h = 540
    g = lake(h, 34, "night", .5) + dim(h, .45, "#04060e")
    s1, _ = shot_hand(h, "fist", x=400, y=h * .2, s=2.6, ang=0, lit=NI)
    s2, _ = shot_hand(h, "hold", x=420, y=h * .18, s=2.7, ang=0, skin="#d8b8a0", lit=NI, side=-1)
    g += s1 + s2 + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P35
def p35():
    h = 600
    g = loc_ashmere(W, h, seed=35, smoke=False) + dim(h, .6, "#04060e")
    g += R(300, h * .5, 200, h * .5, "#0a0608", stroke="#2a1a14", sw=4) + R(320, h * .56, 160, h * .44, "#030203")
    blue = "#4fb8ff"
    pl = [(250, h * .93, .6), (420, h * .96, .66), (580, h * .93, .6)]
    g += sil(pl, "#080610", 300)
    for x, y, sc in pl:
        g += P(f"M {x + 10},{y - 150 * sc} l 28,-22", stroke=blue, sw=4, flt="glow")
    g += vignette(W, h, .65)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P36
def p36():
    h = 460
    g = mood_bg("night", h, seed=36) + dim(h, .4, "#02040a")
    s, z = shot_hand(h, "hold", x=300, y=h * .3, s=2.8, ang=-20, lit=NI)
    g += s
    g += P(f"M 380,{h * .5} L 780,{h * .72} L 786,{h * .78} L 376,{h * .56} Z", "#7fd0ff", op=.9, flt="glow") + rglow(600, h * .64, 200, "#4fb8ff", .35)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(55, 5, 40)])


# ---------------------------------------------------------------- P37
def p37():
    h = 580
    g = lake(h, 37, "night", .5) + dim(h, .2)
    s, z = shot_close(JK, h, dict(eyes="wide", brow="worried", look=(5, 0)), NI, side=-1)
    g += s + P(f"M 520,{h * .18} L 780,{h * .18}", stroke="#8fb0ff", sw=1, op=0)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 4, 42), (54, 22, 42), (54, 44, 42), (54, 62, 42)])


# ---------------------------------------------------------------- P38
def p38():
    h = 520
    g = lake(h, 38, "night", .5) + dim(h, .3)
    for i in range(5):
        g += P(f"M {-20 + i * 30},{h * (.3 + i * .1)} L {W},{h * (.3 + i * .1) + 10}", stroke="#8a7aff", sw=2, op=.25)
    g += F("solenne", "solenne", 250, h * .95, .46, NI, dict(eyes="normal", mouth="grit", brow="angry"), flip=False)
    g += F(JK, JF, 560, h * .95, .46, NI, BLANK, op=None) if False else F(JK, JF, 560, h * .95, .46, NI, BLANK)
    g += E(560, h * .6, 90, 220, "#8a5cff", op=.2, flt="blur14")
    g += shot_impact(h, 400, h * .5, "#b8a8ff")[0] + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 620
    g = loc_granary(W, h, seed=39, fires=1) + dim(h, .65, "#04060e")
    g += R(0, h * .78, W, h * .22, "#0c0807")
    g += E(300, h * .86, 150, 26, "#1a1a2a") + hd("moth", 300, h * .8, 1.1, dict(eyes="closed", mouth="tiny", brow="soft"), NI, rot=-82)
    g += sil([(560, h * .8, 1.2)], "#04030a", 300)
    g += P(f"M 520,{h * .22} L 420,{h * .34}", stroke="#7fd0ff", sw=9, flt="glow") + rglow(440, h * .32, 120, "#4fb8ff", .4)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P40
def p40():
    h = 760
    g = loc_granary(W, h, seed=40, fires=1) + dim(h, .3, "#04060e")
    g += R(220, 0, 360, h, "#050308") + rglow(400, h * .5, 420, "#5a6aff", .25)
    g += MK(.85, 400, h * 1.02)
    g += shot_impact(h, 400, h * .5, "#9ab0ff")[0]
    for i in range(14):
        rr = random.Random(i)
        x, y = 150 + rr.random() * 500, 60 + rr.random() * 600
        g += P(f"M {x:.0f},{y:.0f} l {rr.uniform(14, 40):.0f},{rr.uniform(-10, 20):.0f} l -8,{rr.uniform(10, 24):.0f} Z", "#3a2418", op=.9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(6, 4, 30)])


# ---------------------------------------------------------------- P41
def p41():
    h = 560
    g = lake(h, 41, "night", .5) + dim(h, .3)
    g += MK(.7, 650, h * 1.02)
    g += P(f"M 500,{h * .5} C 380,{h * .3} 300,{h * .62} 190,{h * .4}", stroke="#7a9cff", sw=18, flt="glow", op=.9) + P(f"M 500,{h * .5} C 380,{h * .3} 300,{h * .62} 190,{h * .4}", stroke="#cfe0ff", sw=5)
    g += sil([(120, h * .98, .9)], "#05040a", 300)
    g += P(f"M 90,{h * .28} L 40,{h * .1}", stroke="#7fd0ff", sw=6, flt="glow") + rglow(60, h * .18, 60, "#4fb8ff", .4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 30)])


# ---------------------------------------------------------------- P42
def p42():
    h = 640
    g = loc_granary(W, h, seed=42, fires=1) + dim(h, .55, "#04060e")
    g += MK(.8, 230, h * 1.03)
    pl = [(560, h * .95, .8), (700, h * .93, .72)]
    g += sil(pl, "#05040a", 300)
    for x, y, sc in pl:
        g += P(f"M {x - 30},{y - 190 * sc} L {x - 100},{y - 215 * sc}", stroke="#7fd0ff", sw=6, flt="glow")
    hud = R(430, 40, 340, 110, "#06122a", rx=6, stroke="#4fb8ff", sw=2, op=.85)
    g += hud + T(445, 72, "SIPHON-BLADE:", 24, "#8fd0ff") + T(445, 100, "draws emotion from wounds.", 22, "#8fd0ff") + T(445, 128, "Do not get cut.", 22, "#ffb0b0")
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(5, 76, 90)])


# ---------------------------------------------------------------- P43
def p43():
    h = 600
    g = loc_granary(W, h, seed=43, fires=1) + dim(h, .5, "#04060e") + R(0, h * .72, W, h * .28, "#0c0807")
    g += E(400, h * .45, 230, 230, "#10082a", op=.55, flt="blur14") + E(400, h * .45, 150, 150, "#05020e", stroke="#7a5aff", sw=3, op=.95)
    for r in (190, 230, 270):
        g += E(400, h * .45, r, r * .35, "none", stroke="#7a5aff", sw=2, op=.35)
    g += G(sil([(0, 0, 1)], "#05040a", 260), 240, h * .86, 1, rot=88) + G(sil([(0, 0, 1)], "#05040a", 260), 560, h * .92, 1, rot=-88)
    g += P(f"M 150,{h * .8} l 40,-14", stroke="#7fd0ff", sw=5, flt="glow") + P(f"M 650,{h * .86} l -40,-14", stroke="#7fd0ff", sw=5, flt="glow")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P44
def p44():
    h = 600
    g = loc_granary(W, h, seed=44, fires=1) + dim(h, .5, "#04060e")
    g += sil([(600, h * .95, 1.0)], "#05040a", 300)
    g += P(f"M 200,{h * .44} L 640,{h * .5}", stroke="#ffffff", sw=16, flt="glow") + P(f"M 200,{h * .44} L 640,{h * .5}", stroke="#fff", sw=5) + rglow(200, h * .44, 130, "#ffffff", .5)
    g += F("solenne", "solenne", 130, h * 1.0, .62, CO, dict(eyes="normal", mouth="grit", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(40, 3, 40)])


# ---------------------------------------------------------------- P45
def p45():
    h = 700
    g = loc_granary(W, h, seed=45, fires=1) + dim(h, .5, "#04060e")
    g += R(190, 0, 420, h, "#050308") + R(172, 0, 28, h, "#1a1210") + R(600, 0, 28, h, "#1a1210") + sil([(300, h * .9, 1.0), (500, h * .92, 1.0)], "#02010a", 200)
    s, z = shot_hero("solenne", "solenne", h, dict(eyes="normal", mouth="grit", brow="angry"), CO, x=400)
    g += s + P(f"M 470,{h * .52} L 800,{h * .45}", stroke="#e8f0ff", sw=4, flt="glow")
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(2, 4, 32)])


# ---------------------------------------------------------------- P46
def p46():
    h = 720
    g = lake(h, 46, "night", .45) + dim(h, .3)
    g += tom(500, h * 1.4, .95)
    g += sil([(470, h * .55, .5)], "#05040a", 300)
    g += P(f"M 90,{h * .55} L 100,{h * .85} L 60,{h * .8} Z", "#3a2418") + R(60, h * .9, 240, 20, "#1a1210")
    g += F("kit", "kit", 140, h * .98, .5, NI, dict(eyes="normal", mouth="grit", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(2, 3, 36)])


# ---------------------------------------------------------------- P47
def p47():
    h = 640
    g = loc_granary(W, h, seed=47, fires=2) + dim(h, .35, "#04060e")
    g += sil([(470, h * .93, .5), (560, h * .95, .5), (650, h * .93, .5)], "#0c0a12", 300)
    for x in (470, 560, 650):
        g += P(f"M {x - 28},{h * .8} L {x + 28},{h * .83}", stroke="#a88a58", sw=3)
    g += shadow(250, h * .96, 80) + F(JK, JF, 250, h * .97, .62, NI, BLANK)
    g += hd("moth", 690, h * .3, .8, dict(eyes="half", mouth="tiny", brow="soft"), NI, rot=8)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(55, 3, 40), (4, 3, 36)])


# ---------------------------------------------------------------- P48
def p48():
    h = 620
    g = loc_granary(W, h, seed=48, fires=2) + dim(h, .4, "#04060e")
    g += hd("x_vigil", 600, h * .8, 1.0, dict(eyes="wide", mouth="open", brow="worried", sweat=True), NI, rot=6)
    s, z = shot_bust(JK, h, dict(eyes="half", brow="flat"), NI, side=-1, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(40, 3, 56), (40, 20, 56), (4, 3, 36)])


# ---------------------------------------------------------------- P49
def p49():
    h = 700
    g = loc_granary(W, h, seed=49, fires=2) + dim(h, .35, "#04060e")
    g += sil([(530, h * .95, .62), (620, h * .96, .62), (710, h * .95, .62)], "#0c0a12", 300)
    s, z = shot_hero("iona", "iona", h, dict(eyes="normal", mouth="grit", brow="angry"), GO, x=250)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(48, 4, 48)])


# ---------------------------------------------------------------- P50
def p50():
    h = 480
    g = mood_bg("dusk", h, seed=50) + dim(h, .5, "#04060e")
    s, z = shot_hand(h, "hold", x=300, y=h * .25, s=2.8, ang=-10, lit=DU)
    g += s + P(f"M 440,{h * .45} L 700,{h * .4} L 690,{h * .5} L 470,{h * .55} Z", "#6fc8ff", op=.8, flt="glow")
    g += P(f"M 560,{h * .44} l 14,-14 l 14,14 l -14,16 Z", "#ffd56b", op=.9)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P51
def p51():
    h = 560
    g = lake(h, 51, "dusk", .5) + dim(h, .15)
    pl = [(40 + i * 40, h * .9 + (i % 2) * 6, .3) for i in range(19) if abs(40 + i * 40 - 600) > 90]
    g += repeat(F("x_vigil", "x_vigil", 0, 0, 1, DU, FLAT), [(x, y, s) for x, y, s in pl])
    g += F("iona", "iona", 600, h * .97, .5, DU, dict(eyes="normal", mouth="grit", brow="angry"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 20, 50)])


# ---------------------------------------------------------------- P52
def p52():
    h = 520
    g = lake(h, 52, "dusk", .45) + dim(h, .2)
    g += sil([(60 + i * 38, h * .8, .5) for i in range(19)], "#0c0810", 300)
    for i in range(20):
        x = 40 + i * 38
        g += P(f"M {x},{h * .98} L {x},{h * .58}", stroke="#3a3040", sw=4) + P(f"M {x - 7},{h * .58} L {x},{h * .5} L {x + 7},{h * .58} Z", "#a8a0b8")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 40)])


# ---------------------------------------------------------------- P53
def p53():
    h = 600
    g = lake(h, 53, "dusk", .5) + dim(h, .3)
    s, z = shot_bust("iona", h, dict(eyes="normal", mouth="flat", brow="soft"), DU, side=1, s=1.55)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 42), (4, 28, 42), (4, 52, 42)])


# ---------------------------------------------------------------- P54
def p54():
    h = 700
    g = lake(h, 54, "dawn", .5) + mist(0, h * .55, W, 140, n=5, color="#f0c8b0", op=.2, seed=54)
    gy = h * .95
    g += shadow(200, gy, 80) + F("solenne", "solenne", 200, gy, .62, DA, FLAT)
    g += sil([(420, gy - 20, .5), (520, gy - 16, .5)], "#2a1c2a", 300)
    g += F(JK, JF, 640, gy, .5, DA, BLANK, flip=True) + F(DK, DK, 540, gy - 8, .48, DA, FLAT, flip=True)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(4, 2, 40), (52, 2, 42), (4, 14, 40), (4, 28, 40)])


# ---------------------------------------------------------------- P55
def p55():
    h = 460
    g = lake(h, 55, "dawn", .5) + dim(h, .2)
    s, z = shot_eyes("solenne", h, dict(eyes="normal", mouth="flat", brow="soft", look=(0, 2)), DA)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone=z)


# ---------------------------------------------------------------- P56
def p56():
    h = 560
    g = lake(h, 56, "dawn", .5) + dim(h, .3)
    s, z = shot_hand(h, "open", x=300, y=h * .25, s=2.8, lit=DA)
    g += s + E(300, h * .5, 120, 52, "#6a6a62", stroke="#2a2a28", sw=3) + P(f"M 220,{h * .48} Q 300,{h * .42} 380,{h * .48}", stroke="#8a8a80", sw=3, op=.7)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 6, 40), (54, 26, 40), (54, 46, 40)])


# ---------------------------------------------------------------- P57
def p57():
    h = 600
    g = lake(h, 57, "dawn", .5) + dim(h, .25)
    s, z = shot_close("solenne", h, dict(eyes="half", mouth="tiny", brow="soft", look=(0, 3), welling=True), DA, side=0)
    g += s + E(400, h * .98, 150, 60, "#6a6a62", stroke="#2a2a28", sw=3) + vignette(W, h, .45)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P58
def p58():
    h = 760
    g = loc_pale(W, h, seed=58) + mist(0, h * .5, W, 260, n=8, color="#c8b8e8", op=.35, seed=58)
    g += G(back_head("solenne", rim="#c8b8ff"), 560, h * .56, .45) if False else F("solenne", "solenne", 540, h * .66, .2, VI, FLAT)
    g += sil([(190, h * 1.02, 1.5)], "#06040c", 300)
    g += mist(0, h * .62, W, 160, n=6, color="#a898d0", op=.3, seed=59) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 3, 46), (30, 14, 46), (60, 90, 36)])
