"""Chapter 15: Discrepancy. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck

JH = dict(hl=False, mouth="flat")
FI, DU, NI, CO, RA = light_for("fire"), light_for("dusk"), light_for("night"), light_for("white"), light_for("rain")
WARM = dict(GOLD, rim="#ffc070")
BLU = dict(COLD, rim="#7ac0ff")
CYAN = "#6ab8ff"


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def crowd(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def clipg(x, y, w, h, content):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def sh(x, y, rx=60):
    return E(x, y, rx, rx * .13, "#000", op=.5, flt="blur6")


def tint(h, col, op=.25):
    return R(0, 0, W, h, col, op=op)


def twin(x, y, w, hh, lines, col="#c9a5ff", size=26, rot=0, op=.9, bg="#0a0612"):
    """A floating in-world window with text lines."""
    g = R(0, 0, w, hh, bg, op=op, stroke=col, sw=3, rx=6) + R(5, 5, w - 10, hh - 10, "none", stroke=col, sw=1, op=.4)
    for i, ln in enumerate(lines):
        g += T(w / 2, 14 + size + i * (size + 4), ln, size, col if i else "#fff", font="VT323", anchor="middle")
    return G(rglow(x + w / 2, y + hh / 2, w * .8, col, .2) + "", 0, 0) + G(g, x, y, rot=rot)


def clip_(x, y, w, h, c):
    return clipg(x, y, w, h, c)


def smoke(h, n=6, seed=2, y0=None):
    return mist(0, (y0 if y0 is not None else h * .3), W, h * .6, n=n, color="#8a8a96", op=.3, seed=seed)


def tech_console(y, h):
    g = R(0, y, W, h - y, "#2a2e38") + R(0, y, W, 8, "#8a98ac", op=.6)
    for i in range(7):
        g += C(70 + i * 105, y + 40, 14, "#0c1018", stroke="#b8924a", sw=3) + P(f"M {70 + i * 105} {y + 40} l 8 -8", stroke="#ffcf8a", sw=3)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = loc_reading_room(W, h, seed=1, hy=.74)
    fy = h * .86
    g += F("x_auditor", "x_auditor", 150, fy, .3, BLU) + sh(150, fy, 40)
    g += R(40, fy - 70, 230, 70, "#2a2e38", rx=4, stroke="#0a0c10", sw=3) + R(60, fy - 100, 70, 32, "#0c1a2e", stroke="#6ab8ff", sw=2)
    g += F("hask", "hask", 650, fy, .34, BLU) + sh(650, fy, 44)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P2
def p2():
    h = 580
    g = loc_corridor(W, h, seed=2) + dim(h, .25, "#0a0614")
    g += crowd([(60 + i * 90, h * .66, .46) for i in range(8)], "#120e1a", 300)
    g += hd("solenne", 250, 360, 1.25, dict(eyes="normal", mouth="flat", brow="flat"), DU)
    g += hd("otto", 570, 380, 1.15, dict(eyes="wide", mouth="tiny", brow="worried", sweat=True, look=(-3, 0)), DU)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 4, 50)])


# ---------------------------------------------------------------- P3
def p3():
    h = 560
    g = loc_reading_room(W, h, seed=3, chair=False, halo=False) + dim(h, .35, "#0a0e1a")
    s, z = shot_bust("hask", h, dict(eyes="normal", mouth="flat"), BLU, side=1, s=1.5)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(4, 8, 44)])


# ---------------------------------------------------------------- P4
def p4():
    h = 600
    g = vgrad(W, h, [(0, "#8a98b0"), (1, "#cdd6e4")]) + R(0, h * .8, W, h * .2, "#6a7688")
    # big circular doorway with two heavy leaves closing
    g += C(560, 300, 250, "#0a0e18", stroke="#3a4658", sw=14) + R(310, 300, 500, 300, "#0a0e18")
    g += R(310, 50, 125, 520, "#aeb8c8", stroke="#4a5668", sw=6) + R(685, 50, 125, 520, "#aeb8c8", stroke="#4a5668", sw=6)
    g += R(425, 50, 8, 520, "#6a7688")
    g += rglow(560, 300, 260, "#ffffff", .25)
    s, z = shot_back("wren", h, rim="#9fd0ff", x=210, s=1.65)
    return panel(h, g + s + vignette(W, h, .5), zone="right", at=[(52, 6, 38)])


# ---------------------------------------------------------------- P5
def p5():
    h = 620
    g = loc_reading_room(W, h, seed=5, chair=True, halo=False, hy=.8) + dim(h, .3, "#0a0e1a")
    g += hd("wren", 400, 330, 1.35, dict(JH, eyes="half"), BLU)
    g += reading_halo(400, 360, r=170, n=12, spin=10, s=1.2)
    # lenses swing in front, closing like a flower
    g += reading_halo(400, 360, r=105, n=6, spin=30, s=1.1)
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P6
def p6():
    h = 480
    g = loc_reading_room(W, h, seed=6, chair=False, halo=False) + dim(h, .55, "#0a0614")
    s, z = shot_eyes("wren", h, dict(JH, eyes="half", look=(2, 0)), dict(BLU, rim="#9a7bff"))
    return panel(h, g + s + rglow(400, 200, 380, "#8a5cff", .18) + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 600
    g = loc_reading_room(W, h, seed=7, chair=False, halo=False) + dim(h, .3, "#0a0e1a")
    g += tech_console(h * .86, h)
    s, z = shot_two("hask", "x_auditor", h, dict(eyes="normal", mouth="flat"), dict(eyes="normal", mouth="tiny", brow="worried"), BLU, swap=False)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(52, 40, 40), (44, 4, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    g = loc_reading_room(W, h, seed=8, chair=False, halo=False) + dim(h, .35, "#0a0e1a")
    g += R(130, 60, 540, 220, "#04101e", op=.9, stroke="#6ab8ff", sw=4, rx=8) + rglow(400, 170, 420, CYAN, .22)
    g += T(400, 150, "WREN CALLOWAY", 44, "#bfe6ff", font="VT323", anchor="middle")
    g += T(400, 215, "UNLIT  --  --", 40, "#6ab8ff", font="VT323", anchor="middle")
    g += hd("wren", 400, 590, .8, dict(JH, eyes="half"), BLU)
    g += reading_halo(400, 520, r=130, n=8, s=.9)
    g += tech_console(h * .93, h)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(4, 44, 40), (56, 56, 40)])


# ---------------------------------------------------------------- P9
def p9():
    h = 440
    g = loc_reading_room(W, h, seed=9, chair=False, halo=False) + dim(h, .5, "#0a0e1a")
    s, z = shot_close("wren", h, dict(JH, eyes="half", brow="sharp"), dict(BLU, rim="#9fe0ff", amb="#6ab8ff", amb_t=.3), side=0)
    g += s + rglow(400, 220, 420, "#9fe0ff", .5) + tint(h, "#6ab8ff", .12)
    g += reading_halo(400, 230, r=230, n=10, s=1.1)
    return panel(h, g + vignette(W, h, .4), zone="top", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P10
def p10():
    h = 560
    g = loc_reading_room(W, h, seed=10, chair=False, halo=False) + dim(h, .55, "#1a0806")
    g += R(100, 60, 600, 400, "#04101e", op=.95, stroke="#6ab8ff", sw=4, rx=8)
    g += R(150, 110, 500, 300, "#07040e", stroke="#8a5cff", sw=3) + rglow(400, 260, 330, "#8a5cff", .35)
    g += T(190, 280, "[ UND-", 90, "#b48cff", font="VT323", flt="glow")
    # burning curled edges of the forged window
    import random
    rnd = random.Random(10)
    for i in range(34):
        side = i % 4
        t = rnd.random()
        x, y = (100 + 600 * t, 60) if side == 0 else (100 + 600 * t, 460) if side == 1 else (100, 60 + 400 * t) if side == 2 else (700, 60 + 400 * t)
        g += P(f"M {x:.0f} {y:.0f} q {rnd.uniform(-30, 30):.0f} {rnd.uniform(-30, 30):.0f} {rnd.uniform(-40, 40):.0f} {rnd.uniform(-40, 40):.0f}", stroke="#ffb35a", sw=rnd.uniform(4, 9), op=.9)
    g += particles(80, 40, 640, 440, n=30, color="#ffb35a", rmax=3, seed=10)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = loc_reading_room(W, h, seed=11, chair=False, halo=False) + dim(h, .4, "#0a0e1a")
    s, z = shot_bust("hask", h, dict(eyes="wide", mouth="grit", brow="sharp"), BLU, side=-1, s=1.6)
    g += s + rglow(260, 250, 200, "#bfe6ff", .35)
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(48, 8, 44), (48, 38, 44)])


# ---------------------------------------------------------------- P12
def p12():
    h = 640
    g = loc_reading_room(W, h, seed=12, chair=False, halo=False) + dim(h, .55, "#0a0614")
    g += R(0, h * .5, W, h * .5, "#242028") + R(0, h * .5, W, 10, "#4a4450")
    s, _ = shot_hand(h, "fist", x=300, y=h * .22, s=3.0, ang=0, glove=True, skin="#1c1a22", lit=BLU)
    g += s
    # inset: face with cracks forced back
    g += clipg(500, 20, 270, 240, R(500, 20, 270, 240, "#0a0614") + hd("wren", 640, 140, 1.0, dict(JH, eyes="half", cracks=True, brow="worried"), dict(BLU, rim="#9a7bff"))) + R(500, 20, 270, 240, "none", stroke="#c9a5ff", sw=4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P13
def p13():
    h = 660
    g = mood_bg("violet", h, seed=13) + dim(h, .3)
    g += hd("wren", 400, 340, 1.3, dict(JH, eyes="half", brow="worried", sweat=True), dict(BLU, rim="#9a7bff"))
    for i in range(7):
        a = i * .9
        g += knot(400 + math.cos(a) * 250, 330 + math.sin(a) * 140, r=16 + (i % 3) * 5, seed=i + 3)
    g += twin(230, 40, 340, 84, ["[ Forgery integrity: 41%...  33%... ]"], "#ff8a8a", 26)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 520
    g = loc_reading_room(W, h, seed=14, chair=False, halo=False) + dim(h, .5, "#0a0e1a")
    s, z = shot_close("wren", h, dict(JH, eyes="normal", brow="flat"), BLU, side=-1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(52, 18, 42), (52, 54, 42)])


# ---------------------------------------------------------------- P15
def p15():
    h = 700
    g = mood_bg("rain", h, seed=15)
    g += R(120, 40, 560, 430, "#04101e", op=.92, stroke="#6ab8ff", sw=4, rx=8) + rglow(400, 250, 400, CYAN, .2)
    g += T(400, 88, "Templates cached: 127", 38, "#bfe6ff", font="VT323", anchor="middle")
    names = ["OTTO WEXLEY", "DORIAN ASHGRAVE", "SOLENNE HOLLOWAY", "GARRICK", "MIRIAM VALE", "SEVERIN CROW", "IONA FELL", "TOBIAS REEVE", "HALE MARROW", "ANNA BRISK"]
    for i, n in enumerate(names):
        g += T(160, 130 + i * 32, f"{i + 1:03d}  {n}", 28, "#6ab8ff" if i > 3 else "#ffffff", font="VT323", op=1 - i * .07)
        g += T(640, 130 + i * 32, "LOCKED", 24, "#8a5cff", font="VT323", anchor="end", op=1 - i * .07)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P16
def p16():
    h = 560
    g = loc_reading_room(W, h, seed=16, chair=False, halo=False) + dim(h, .5, "#0a0e1a")
    s, z = shot_back("wren", h, rim="#9fd0ff", x=400, s=1.5)
    g += reading_halo(400, 300, r=230, n=12, s=1.2)
    return panel(h, g + s + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P17
def _tw(x, y, name, cls, lv, col, rot):
    return twin(x, y, 250, 80, [name, f"{cls}  Lv {lv}"], col, 24, rot=rot)


def p17():
    h = 760
    g = mood_bg("rain", h, seed=17) + rglow(400, 560, 420, "#8a5cff", .3)
    items = [("OTTO WEXLEY", "TINDER", 6, "#ffb35a", -8, 40, 40), ("DORIAN ASHGRAVE", "LANTERN", 39, "#6ab8ff", 6, 440, 70),
             ("SOLENNE HOLLOWAY", "BEACON", 63, "#ffd56b", -4, 200, 150), ("GARRICK", "LANTERN", 30, "#6ab8ff", 10, 520, 200),
             ("MIRIAM VALE", "LANTERN", 33, "#6ab8ff", -10, 30, 250), ("SEVERIN CROW", "BEACON", 58, "#ffd56b", 5, 300, 300),
             ("IONA FELL", "LANTERN", 41, "#6ab8ff", -6, 540, 340), ("HALE MARROW", "TINDER", 9, "#ffb35a", 8, 60, 380)]
    for nm, c, lv, col, r, x, y in items:
        g += _tw(x, y, nm, c, lv, col, r)
    g += hd("wren", 400, 700, .9, dict(JH, eyes="half"), dict(BLU, rim="#9a7bff"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P18
def p18():
    h = 560
    g = loc_reading_room(W, h, seed=18, chair=False, halo=False) + dim(h, .3, "#0a0e1a") + tech_console(h * .88, h)
    s, z = shot_close("x_auditor", h, dict(eyes="pin", mouth="open", brow="worried", sweat=True), BLU, side=-1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(46, 14, 50)])


# ---------------------------------------------------------------- P19
def p19():
    h = 620
    g = mood_bg("fire", h, seed=19) + rglow(400, 320, 480, "#ffffff", .35)
    g += reading_halo(400, 320, r=190, n=12, glow="#ffffff", spin=15, s=1.3)
    g += reading_halo(400, 320, r=190, n=12, glow="#ffffff", spin=0, s=1.3)
    for i in range(10):
        g += P(f"M {400 + math.cos(i * .63) * 250:.0f} {320 + math.sin(i * .63) * 180:.0f} a 250 180 0 0 1 60 30", stroke="#ffffff", sw=3, op=.5)
    g += hd("wren", 400, 360, .6, dict(JH, eyes="half"), dict(FI))
    g += smoke(h, 5, 19)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P20
def p20():
    h = 520
    g = loc_reading_room(W, h, seed=20, chair=False, halo=False) + dim(h, .45, "#0a0e1a")
    s, z = shot_eyes("hask", h, dict(eyes="wide", mouth="grit", brow="angry"), BLU)
    g += s
    for i in range(6):
        g += R(250 + (i % 3) * 110, 130 + (i // 3) * 60, 90, 44, "#6ab8ff", op=.28, stroke="#dff2ff", sw=1)
    g += tint(h, "#6ab8ff", .1) + vignette(W, h, .5)
    return panel(h, g, zone=z)


def shards(cx, cy, n=22, seed=1, col="#bfe6ff"):
    import random
    r = random.Random(seed)
    g = ""
    for i in range(n):
        a = r.uniform(0, math.tau)
        d = r.uniform(30, 260)
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * .8
        g += P(f"M {x:.0f} {y:.0f} l {r.uniform(-14, 14):.0f} {r.uniform(-18, 6):.0f} l {r.uniform(-4, 14):.0f} {r.uniform(6, 18):.0f} Z", col, op=.9, stroke="#fff", sw=1)
    return g


# ---------------------------------------------------------------- P21
def p21():
    h = 760
    g = loc_reading_room(W, h, seed=21, chair=True, halo=False, hy=.8) + dim(h, .35, "#0a0e1a")
    g += reading_halo(400, 380, r=190, n=12, spin=8, cracked=12, s=1.3)
    g += C(400, 380, 70, "#bfe6ff", op=.8, flt="glow") + shards(400, 380, 34, 21)
    s, _ = shot_impact(h, 400, 380, "#dff2ff")
    g += s + particles(0, 0, W, h, n=40, color="#bfe6ff", rmax=3, seed=21)
    return panel(h, g + vignette(W, h, .45), zone="bottom")


# ---------------------------------------------------------------- P22
def p22():
    h = 560
    g = loc_reading_room(W, h, seed=22, chair=False, halo=False) + dim(h, .4, "#0a0e1a")
    g += G(hd("hask", 0, 0, 1.0, dict(eyes="wide", mouth="grit", brow="angry"), BLU), 0, 0, 1)
    s = hd("hask", 470, 300, 1.55, dict(eyes="wide", mouth="grit", brow="angry"), BLU, rot=-12)
    g = g.replace(hd("hask", 0, 0, 1.0, dict(eyes="wide", mouth="grit", brow="angry"), BLU), "") if False else g
    g = loc_reading_room(W, h, seed=22, chair=False, halo=False) + dim(h, .4, "#0a0e1a") + s
    g += P("M 400 240 L 440 262 L 462 250 L 500 280", stroke="#ffffff", sw=3, op=.9) + rglow(450, 262, 70, "#bfe6ff", .5)
    g += particles(380, 220, 160, 100, n=10, color="#bfe6ff", rmax=3, seed=22)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 70, 30)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = loc_reading_room(W, h, seed=23, chair=True, halo=False, hy=.8) + dim(h, .5, "#0a0e1a")
    g += R(150, 40, 500, 150, "#04101e", op=.8, stroke="#3a5a7a", sw=3) + T(400, 130, "UNLIT  --  --", 46, "#6ab8ff", font="VT323", anchor="middle", op=.8)
    g += reading_halo(400, 400, r=170, n=10, droop=True, s=1.2)
    g += hd("wren", 400, 450, .7, dict(JH, eyes="half"), BLU)
    g += smoke(h, 9, 23, h * .1)
    return panel(h, g + vignette(W, h, .55), zone="bottom")


# ---------------------------------------------------------------- P24
def p24():
    h = 600
    g = loc_reading_room(W, h, seed=24, chair=False, halo=False) + dim(h, .45, "#0a0e1a")
    s, z = shot_close("wren", h, dict(JH, eyes="normal", mouth="flat"), BLU, side=-1)
    sc = max(2.2, min(3.2, h / 240))
    x, y = 250, h * .5 - 10 * sc
    g += s + P(f"M {x + 6 * sc:.0f} {y + 32 * sc:.0f} q 2 {14 * sc:.0f} -2 {28 * sc:.0f} q -6 -4 -2 -{28 * sc:.0f}", "#b01820", stroke="#6a0a10", sw=1)
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(52, 30, 42)])


# ---------------------------------------------------------------- P25
def p25():
    h = 600
    g = loc_reading_room(W, h, seed=25, chair=False, halo=False) + dim(h, .4, "#0a0e1a")
    s, z = shot_two("hask", "wren", h, dict(eyes="normal", mouth="grit", brow="angry"), dict(JH, eyes="half"), BLU)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(40, 4, 40), (58, 30, 36)])


# ---------------------------------------------------------------- P26
def p26():
    h = 620
    g = loc_reading_room(W, h, seed=26, chair=False, halo=False) + dim(h, .3, "#0a0e1a") + tech_console(h * .82, h)
    g += P("M 480 440 L 700 440 L 720 520 L 460 520 Z", "#f4f0e4", stroke="#2a2018", sw=2)
    g += T(590, 470, "INCONCLUSIVE", 24, "#2a2018", font="VT323", anchor="middle") + T(590, 498, "APPARATUS FAULT", 22, "#2a2018", font="VT323", anchor="middle")
    s, z = shot_bust("x_auditor", h, dict(eyes="normal", mouth="tiny", brow="worried", sweat=True, look=(3, 4)), BLU, side=-1, s=1.4)
    return panel(h, g + s + vignette(W, h, .5), zone="right", at=[(52, 4, 44), (52, 24, 44)])


# ---------------------------------------------------------------- P27
def p27():
    h = 500
    g = loc_reading_room(W, h, seed=27, chair=False, halo=False) + dim(h, .5, "#0a0e1a")
    s, z = shot_eyes("hask", h, dict(eyes="half", mouth="flat", brow="flat"), BLU)
    g += s + P("M 250 150 L 330 200 L 380 170 L 470 230 L 560 190", stroke="#fff", sw=4, op=.9) + rglow(400, 200, 200, "#bfe6ff", .2)
    return panel(h, g + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = loc_reading_room(W, h, seed=28, chair=False, halo=False) + dim(h, .45, "#0a0e1a")
    s, z = shot_two("hask", "wren", h, dict(eyes="normal", mouth="flat", brow="sharp"), dict(JH, eyes="half"), BLU, swap=True)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(4, 4, 42), (56, 22, 38), (4, 28, 42)])


# ---------------------------------------------------------------- P29
def p29():
    h = 760
    g = loc_reading_room(W, h, seed=29, chair=False, halo=False) + dim(h, .45, "#0a0e1a")
    s, z = shot_hero("hask", "hask", h, dict(eyes="normal", mouth="flat"), BLU, x=560)
    return panel(h, g + s + vignette(W, h, .5), zone="left", at=[(4, 6, 40), (4, 36, 42), (4, 54, 42)])


# ---------------------------------------------------------------- P30
def p30():
    h = 620
    g = loc_corridor(W, h, seed=30) + dim(h, .15, "#0a0614")
    fy = h * .96
    g += crowd([(40 + i * 70, h * .72, .5) for i in range(5)], "#120e1a", 300)
    g += F("x_student_m", "x_student_m", 110, h * .8, .42, DU) + F("otto", "otto", 690, fy, .5, DU, flip=True)
    g += F("wren", "wren", 340, fy, .55, DU, expr=dict(JH, eyes="half"))
    # cart of shattered lenses
    g += R(470, h * .74, 150, 60, "#2a2e38", stroke="#0a0c10", sw=3) + C(490, h * .8 + 40, 14, "#1a1a20") + C(600, h * .8 + 40, 14, "#1a1a20")
    for i in range(5):
        g += C(490 + i * 28, h * .74 - 6, 13, "#9fd0ff", op=.7) + P(f"M {484 + i * 28} {h * .74 - 12} l 10 12", stroke="#fff", sw=2)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(2, 3, 38), (56, 3, 42)])


def city_map(w, h, seed=1, glow=False, red=True):
    """Blueprint of the city: shrine dots, lines joining into 7 trunks that run to the Pale and a red basin."""
    import random
    r = random.Random(seed)
    g = R(0, 0, w, h, "#16345e") + R(0, 0, w, h, "none", stroke="#9fd0ff", sw=3, op=.6)
    for i in range(0, w, 40):
        g += R(i, 0, 1, h, "#6aa0e0", op=.18)
    for i in range(0, h, 40):
        g += R(0, i, w, 1, "#6aa0e0", op=.18)
    cx, cy = w * .32, h * .55
    col = "#c9a5ff" if glow else "#dff2ff"
    for k in range(7):
        a = math.radians(-60 + k * 20)
        ex, ey = w * .9, h * (.15 + k * .11)
        g += P(f"M {cx:.0f} {cy:.0f} Q {cx + 120:.0f} {cy + (ey - cy) * .2:.0f} {ex:.0f} {ey:.0f}", stroke=col, sw=4, op=.9, flt="glow" if glow else None)
        for j in range(8):
            t = r.uniform(.05, .35)
            hx = cx + (r.random() - .5) * w * .5
            hy = cy + (r.random() - .5) * h * .8
            g += P(f"M {hx:.0f} {hy:.0f} L {cx + (ex - cx) * t:.0f} {cy + (ey - cy) * t:.0f}", stroke=col, sw=1.2, op=.5)
    for i in range(70):
        x, y = cx + (r.random() - .5) * w * .5, cy + (r.random() - .5) * h * .8
        g += P(f"M {x:.0f} {y + 4:.0f} l 0 -8", stroke="#ffd56b", sw=3, op=.9)
    g += P(f"M {w * .68:.0f} 0 L {w * .68:.0f} {h}", stroke="#c9a5ff", sw=2, op=.5) + T(w * .68 + 8, 20, "THE PALE", 20, "#c9a5ff", font="VT323", op=.7)
    if red:
        g += E(w * .88, h * .5, w * .09, h * .16, "#8a1010", op=.55, stroke="#ff4a4a", sw=3) + T(w * .88, h * .5, "VENTS", 22, "#ff8a8a", font="VT323", anchor="middle")
    return g


# ---------------------------------------------------------------- P31
def p31():
    h = 560
    g = loc_corridor(W, h, seed=31) + dim(h, .35, "#0a0614")
    g += R(500, h * .5, 220, 80, "#2a2e38", op=.5, flt="blur6") + C(540, h * .62, 12, "#9fd0ff", op=.4, flt="blur6")
    s, z = shot_bust("solenne", h, dict(eyes="half", mouth="flat", brow="flat", look=(5, 1)), DU, side=-1, s=1.5)
    return panel(h, g + s + vignette(W, h, .5), zone="right")


# ---------------------------------------------------------------- P32
def p32():
    h = 440
    g = vgrad(W, h, [(0, "#14101c"), (1, "#2a1a14")])
    g += G(R(0, 0, 620, 340, "#efe6d0", stroke="#6a5a40", sw=4) + "".join(R(24, 60 + i * 38, 570, 1, "#b8a888", op=.7) for i in range(7)), 90, 50, rot=-2)
    g += G(T(310, 150, "Sweep apparatus failed.", 56, "#2a2018", font="serif", anchor="middle", weight="bold") + T(310, 230, "Calloway: first.", 56, "#2a2018", font="serif", anchor="middle", weight="bold") + P("M 280 244 q 100 12 220 -2", stroke="#7a1a1a", sw=5), 90, 50, rot=-2)
    g += rglow(400, 200, 400, "#ffcf8a", .15) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P33
def p33():
    h = 720
    g = loc_stairwell(W, h, seed=33)
    g += hd("wren", 250, 400, 1.45, dict(JH, eyes="closed", brow="worried"), DU, rot=-8)
    for i in range(8):
        a = i * .8
        g += knot(250 + math.cos(a) * 270, 380 + math.sin(a) * 200, r=14 + (i % 3) * 5, seed=i + 5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 3, 44), (52, 24, 44), (52, 66, 44), (52, 78, 44)])


# ---------------------------------------------------------------- P34
def p34():
    h = 700
    g = loc_dorm(W, h, seed=34, night=True) + dim(h, .55, "#0a0414") + tint(h, "#4a1a8a", .15)
    g += R(0, 0, W, 90, "#0c0810") + R(0, 0, 70, h, "#0c0810") + R(W - 70, 0, 70, h, "#0c0810")
    for i in range(8):
        g += R(i * 100, 0, 22, 100, "#1c1420")
    g += rglow(400, 520, 360, "#ffcf8a", .35)
    g += hd("mags", 590, 520, 1.15, dict(eyes="half", mouth="smirk"), WARM)
    g += hd("otto", 220, 520, 1.25, dict(eyes="wide", mouth="open", brow="worried"), WARM)
    g += R(300, 600, 200, 110, "#2a2630", stroke="#8a98ac", sw=4, rx=6) + T(400, 650, "THE HUSH SABOTAGED", 22, "#ffd56b", font="VT323", anchor="middle") + T(400, 678, "THE SWEEP!!", 26, "#ffd56b", font="VT323", anchor="middle")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(8, 2, 48), (50, 2, 40), (8, 22, 48)])


# ---------------------------------------------------------------- P35
def p35():
    h = 560
    g = loc_dorm(W, h, seed=35, night=True) + dim(h, .35, "#0a0414")
    g += hd("wren", 400, 380, 1.3, dict(JH, eyes="half", look=(0, -5)), NI, rot=-75)
    g += R(0, h * .84, W, h * .16, "#1a1218")
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P36
def p36():
    h = 760
    court = vgrad(500, 440, [(0, "#0a1024"), (1, "#2a2a3a")]) + R(0, 320, 500, 120, "#3a3640") + particles(0, 0, 500, 200, n=30, color="#fff", rmax=1.3, seed=36)
    court += F("june", "june", 250, 400, .24, NI, expr=dict(eyes="wide", mouth="open"))
    court += G(crumb(1), 262, 346, .12)
    g = R(0, 0, W, h, "#1c1620") + clipg(150, 60, 500, 440, G(court, 150, 60))
    g += R(150, 60, 500, 440, "none", stroke="#0c0810", sw=18) + R(395, 60, 10, 440, "#0c0810")
    g += rglow(400, 280, 300, "#7a9cff", .15)
    s, z = shot_back("wren", h, rim="#9fb0ff", x=190, s=1.7)
    g += s + R(0, 0, W, h, "#000", op=.15)
    return panel(h, g, zone="split", at=[(4, 3, 40), (64, 74, 30)])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = loc_cinder_lane(W, h, seed=37) + dim(h, .45, "#0a1024")
    s, z = shot_two("june", "wren", h, dict(eyes="normal", mouth="smirk", brow="sharp"), dict(JH, eyes="half"), NI)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(30, 4, 44)])


# ---------------------------------------------------------------- P38
def p38():
    h = 1100
    g = loc_wickworks(W, h, seed=38) + dim(h, .5, "#06040a")
    g += rglow(400, 600, 460, "#ffcf8a", .35)
    fy = 780
    g += F("june", "june", 230, fy, .8, WARM) + F("wren", "wren", 590, fy, .8, WARM, expr=JH)
    # workbench and blueprint in front
    g += R(0, fy - 70, W, h - fy + 70, "#3a2418", stroke="#120a06", sw=4) + R(0, fy - 70, W, 14, "#8a5a30")
    g += P(f"M 90 {fy + 10} L 710 {fy + 10} L 770 {fy + 260} L 30 {fy + 260} Z", "#1f4a86", stroke="#dff2ff", sw=4)
    g += clipg(60, fy + 20, 680, 230, G(city_map(680, 230, seed=38), 60, fy + 20))
    for i in range(1, 6):
        g += P(f"M {90 - i * 12} {fy + 10 + i * 42} L {710 + i * 12} {fy + 10 + i * 42}", stroke="#9fd0ff", sw=1, op=.4)
    g += R(480, fy + 190, 230, 54, "#0a1a32", stroke="#ffb35a", sw=3, op=.9) + T(595, fy + 214, "WICK-WORKS  MASTER CONDUIT SCHEMA", 17, "#ffb35a", font="VT323", anchor="middle") + T(595, fy + 236, "RESTRICTED: CONCORD EYES ONLY", 17, "#ff8a6a", font="VT323", anchor="middle")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 3, 40), (56, 12, 40), (3, 22, 40), (56, 30, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 460
    g = city_map(W, h, seed=39) + vignette(W, h, .4)
    g += R(0, 0, W, 90, "#04101e", op=.5)
    return panel(h, g, zone="top", at=[(3, 3, 40)])


# ---------------------------------------------------------------- P40
def p40():
    h = 560
    g = city_map(int(W * 1.4), int(h * 1.4), seed=40)
    g = G(g, -150, -100) + dim(h, .3, "#06040a")
    s, _ = shot_hand(h, "open", x=300, y=h * .3, s=3.2, ang=-40, skin="#e9c8b0", lit=WARM)
    g += s + R(0, 0, W, h, "none") + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P41
def p41():
    h = 440
    g = city_map(int(W * 2.2), int(h * 2.2), seed=41)
    g = G(g, -1000, -380) + dim(h, .2, "#200404") + rglow(400, 220, 330, "#ff3030", .35)
    g += T(400, 230, "VENTS - DO NOT SERVICE", 52, "#ff6a6a", font="VT323", anchor="middle", flt="glow")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P42
def p42():
    h = 620
    g = loc_wickworks(W, h, seed=42) + dim(h, .5, "#06040a")
    for k in range(3):
        g += G(R(0, 0, 330, 250, "#efe6d0", stroke="#6a5a40", sw=3) + "".join(R(14 + i * 20, 130 - (i * 37 % 90) * (1 if i % 5 == 3 else .3), 10, 100, "#2a2018", op=.7) for i in range(15)) + P("M 10 205 L 320 205", stroke="#7a1a1a", sw=2), 440 + k * 18, 90 + k * 120, rot=-4 + k * 3)
    g += P("M 450 130 l 40 -60 l 20 60 l 40 -90 l 20 90", stroke="#c02020", sw=4)
    g += hd("june", 220, 380, 1.25, dict(eyes="wide", mouth="open", brow="sharp"), WARM)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(3, 2, 44), (3, 18, 44)])


# ---------------------------------------------------------------- P43
def p43():
    h = 560
    g = loc_wickworks(W, h, seed=43) + dim(h, .55, "#06040a")
    fy = h * .94
    g += F("june", "june", 250, fy, .5, WARM) + F("wren", "wren", 560, fy, .5, WARM, expr=JH)
    g += R(60, fy - 50, 680, 50, "#3a2418") + rglow(400, fy - 60, 260, "#ffcf8a", .3)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P44
def p44():
    h = 560
    g = loc_wickworks(W, h, seed=44) + dim(h, .6, "#06040a")
    s, z = shot_close("june", h, dict(eyes="wide", mouth="flat", brow="worried", sweat=True), WARM, side=-1)
    return panel(h, g + s + vignette(W, h, .55), zone=z, at=[(52, 22, 44), (52, 50, 44)])


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = mood_bg("violet", h, seed=45)
    s, z = shot_eyes("wren", h, dict(JH, eyes="half", glow="#9a7bff"), dict(BLU, rim="#9a7bff"))
    g += s
    ins = R(540, 270, 220, 180, "#14101c") + rglow(650, 340, 120, "#ffffff", .8) + C(650, 360, 34, "#ffffff", flt="glow") + R(642, 380, 16, 40, "#6a5a40")
    hs, _ = shot_hand(h, "open", x=650, y=300, s=1.4, ang=180, skin="#e9c8b0", lit=WARM)
    g += clipg(540, 270, 220, 180, ins + hs) + R(540, 270, 220, 180, "none", stroke="#fff", sw=4)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P46
def p46():
    h = 520
    g = loc_wickworks(W, h, seed=46) + dim(h, .6, "#06040a")
    g += clipg(40, 60, 720, 400, G(city_map(720, 400, seed=46, glow=True), 40, 60)) + rglow(400, 260, 400, "#8a5cff", .2)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 460
    g = city_map(W, h, seed=47, red=False) + dim(h, .35, "#06040a")
    s, z = shot_hand(h, "relaxed", x=400, y=h * .15, s=3.0, ang=6, skin="#e9c8b0", lit=WARM)
    return panel(h, g + s + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P48
def p48():
    h = 620
    g = loc_wickworks(W, h, seed=48) + dim(h, .6, "#06040a")
    g += hd("wren", 260, 300, 1.35, dict(JH, eyes="half", look=(3, 0)), WARM)
    hs, _ = shot_hand(h, "open", x=600, y=h + 10, s=2.0, ang=190, glove=True, skin="#1c1a22", lit=WARM)
    g += hs
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(52, 4, 42), (52, 14, 30)])


# ---------------------------------------------------------------- P49
def p49():
    h = 560
    g = loc_wickworks(W, h, seed=49) + dim(h, .6, "#06040a")
    s, z = shot_bust("june", h, dict(eyes="half", mouth="flat", brow="soft", look=(0, 4)), WARM, side=1, s=1.5)
    g += s + G(crumb(1), 560, h * .8, .45) 
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P50
def p50():
    h = 660
    g = clipg(0, 0, W, h, G(city_map(int(W * 1.6), int(h * 1.6), seed=50), -700, -200)) + dim(h, .35, "#06040a")
    g += T(400, 420, "VENTS", 70, "#ff6a6a", font="VT323", anchor="middle", flt="glow")
    g += sh(430, 480, 70) + G(crumb(1), 430, 480, .9)
    g += hd("june", 170, 150, .95, dict(eyes="half", mouth="smile", brow="soft", look=(2, 5)), WARM)
    return panel(h, g + vignette(W, h, .5), zone="split", at=[(46, 4, 30), (46, 78, 46)])


# ---------------------------------------------------------------- P51
def p51():
    h = 480
    g = loc_wickworks(W, h, seed=51) + dim(h, .65, "#06040a")
    s, z = shot_eyes("wren", h, dict(JH, eyes="pin", brow="worried", sweat=True), WARM)
    return panel(h, g + s + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P52
def p52():
    h = 620
    g = loc_wickworks(W, h, seed=52) + dim(h, .6, "#06040a")
    s, z = shot_bust("june", h, dict(eyes="half", mouth="flat", brow="soft", look=(-5, 4)), WARM, side=-1, s=1.5)
    g += s + R(520, h * .55, 220, 46, "#1f4a86", rx=22, stroke="#dff2ff", sw=3) + E(630, h * .55 + 23, 14, 23, "#16345e", stroke="#dff2ff", sw=2)
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(52, 4, 44), (52, 22, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 560
    g = loc_wickworks(W, h, seed=53) + dim(h, .65, "#06040a")
    s, z = shot_close("wren", h, dict(JH, eyes="half", brow="soft", look=(-3, 3)), WARM, side=1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(4, 8, 46), (4, 32, 40), (4, 52, 46)])


# ---------------------------------------------------------------- P54
def p54():
    h = 700
    g = loc_rooftops(W, h, seed=54)
    for k in range(7):
        g += P(f"M {120 + k * 90} {h * .9:.0f} Q {300 + k * 40} {h * .75:.0f} 740 {h * .5 + (k - 3) * 12:.0f}", stroke="#c9a5ff", sw=3, op=.6, flt="glow")
    g += dim(h, .15, "#0a0614")
    s, z = shot_back("wren", h, rim="#b48cff", x=230, s=1.7)
    return panel(h, g + s + vignette(W, h, .5), zone="top")
