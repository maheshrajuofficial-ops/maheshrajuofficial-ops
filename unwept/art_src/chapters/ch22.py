"""Chapter 22: Civilization Speedrun. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
import random
from cast import kit as _kit

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
CALM = dict(JH, eyes="half", brow="soft")
CY = "#6ad8ff"
TIERS = ["WATER", "SANITATION", "FOOD", "POWER", "LIFTING", "DEFENSE"]


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .14, "#000", op=op, flt="blur6")


def clipg(x, y, w, h, content):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def sil(places, col="#120c1a", hh=300):
    return repeat(human_silhouette(hh, col), places)


def ash(h, seed=1, horizon=.52, tint=None, top=.74, ground=True, dm=0.0):
    g = loc_ashmere(W, h, seed=seed, horizon=horizon)
    if tint:
        g += R(0, 0, W, h, tint[0], op=tint[1])
    if dm:
        g += dim(h, dm)
    if ground:
        g += silt_ground(W, h, int(h * top), seed=seed)
    return g


def J(x, gy, s, lit=DU, expr=None, flip=False):
    return F("wren", "wren", x, gy, s, lit, expr or CALM, flip)


# ---- tech tree HUD
def hnode(x, y, label, state=0, w=100, hh=32):
    col = CY if state == 2 else ("#7ae0a0" if state == 1 else "#5a6a88")
    g = R(x - w / 2, y - hh / 2, w, hh, col, rx=4, op=.16 + .12 * (state == 2), stroke=col, sw=2)
    g += T(x, y + 7, label, 20, col if state != 0 else "#8a98b8", anchor="middle", flt="glow" if state == 2 else None)
    if state == 1:
        g += T(x + w / 2 - 12, y - hh / 2 - 3, "+", 16, "#7ae0a0")
    return g


def chain(x0, y0, dx, dy, active, w=100, fade=True):
    pts = [(x0 + i * dx, y0 + i * dy) for i in range(6)]
    g = ""
    for i in range(5):
        g += P(f"M {pts[i][0]:.0f},{pts[i][1]:.0f} L {pts[i + 1][0]:.0f},{pts[i + 1][1]:.0f}", stroke=CY, sw=2, op=.55 if i < active else .25)
    for i, (x, y) in enumerate(pts):
        g += hnode(x, y, TIERS[i] if w > 90 else TIERS[i][:5], 1 if i < active else (2 if i == active else 0), w)
    return g


def icon(kind, x, y, s=1.0, col=CY):
    g = ""
    if kind == 0:
        g = P("M 0,-40 C 24,-6 30,6 30,16 C 30,34 -30,34 -30,16 C -30,6 -24,-6 0,-40 Z", col, op=.35, stroke=col, sw=3)
    elif kind == 1:
        g = R(-34, -6, 68, 40, col, op=.25, stroke=col, sw=3) + P("M -40,-6 L 0,-34 L 40,-6", stroke=col, sw=3)
    elif kind == 2:
        g = P("M -34,4 C -34,-30 -14,-38 0,-38 C 14,-38 34,-30 34,4 Z", col, op=.3, stroke=col, sw=3) + R(-9, 4, 18, 34, col, op=.3, stroke=col, sw=3)
    elif kind == 3:
        for a in (0, 120, 240):
            g += P("M 0,0 L 0,-44", stroke=col, sw=7, rot=a) if False else G(P("M 0,0 L 6,-44 L -6,-44 Z", col, op=.4, stroke=col, sw=2), 0, 0, 1, rot=a)
        g += C(0, 0, 6, col)
    elif kind == 4:
        g = C(0, -22, 14, "none", stroke=col, sw=3) + P("M 0,-8 L 0,26", stroke=col, sw=3) + R(-20, 26, 40, 16, col, op=.3, stroke=col, sw=3)
    else:
        g = P("M 0,-40 L 34,-26 L 30,12 C 24,28 8,36 0,40 C -8,36 -24,28 -30,12 L -34,-26 Z", col, op=.28, stroke=col, sw=3)
    return G(g, x, y, s)


def tier_panel(h, n, mood, seed, extra=""):
    """Tech-tree close-up: big tier title over a dimmed Ashmere."""
    g = ash(h, seed, .5, dm=.62, ground=False) + rglow(400, h * .55, 420, CY, .12)
    g += R(60, h * .30, 680, h * .50, "#0a1a2a", rx=10, op=.55, stroke=CY, sw=2)
    g += chain(130, h * .72, 108, -14, n - 1, w=104)
    g += icon(n - 1, 150, h * .43, 1.5)
    g += T(210, h * .47, f"TIER {n}:", 46, CY, anchor="start", flt="glow")
    g += T(210, h * .56, TIERS[n - 1], 64, "#e8fbff", anchor="start", flt="glow")
    return g + extra + vignette(W, h, .55)


def barrel(x, y, w=130, hh=190, col="#4a3020"):
    g = P(f"M {x - w / 2},{y} L {x - w / 2 - 8},{y + hh / 2} L {x - w / 2},{y + hh} L {x + w / 2},{y + hh} L {x + w / 2 + 8},{y + hh / 2} L {x + w / 2},{y} Z", col, stroke="#150c08", sw=3)
    for fy in (.2, .5, .8):
        g += R(x - w / 2 - 8, y + hh * fy, w + 16, 8, "#2a2a30", op=.9)
    return g


def hill_graves(h, hy, seed=3):
    rnd = random.Random(seed)
    g = P(f"M 0,{hy + 30} Q 200,{hy - 50} 420,{hy + 20} L 420,{hy + 80} L 0,{hy + 80} Z", "#0c0a14")
    for i in range(14):
        x = rnd.uniform(20, 380)
        y = hy + 10 - (1 - abs(x - 200) / 200) * 40 + rnd.uniform(0, 30)
        g += P(f"M {x:.0f},{y + 24:.0f} L {x:.0f},{y:.0f} M {x - 8:.0f},{y + 8:.0f} L {x + 8:.0f},{y + 8:.0f}", stroke="#4a3a5a", sw=3)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 660
    g = loc_ashmere(W, h, seed=1, horizon=.56) + R(0, 0, W, h, "#a890c8", op=.16)
    roof = P(f"M -20,{h * .86:.0f} L {W + 20},{h * .86:.0f} L {W + 20},{h} L -20,{h} Z", "#120d16", stroke="#3a2c44", sw=2)
    roof += repeat(P("M 0,0 L 0,30", stroke="#2a2030", sw=5), [(x, h * .88) for x in range(10, 400, 46)])
    g += roof
    g += shadow(200, h * .86, 70, .6) + J(200, h * .86, .43, DA, CALM)
    g += chain(300, h * .70, 78, -44, 0, w=104)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P2
def p2():
    h = 560
    g = tier_panel(h, 1, "lake", 2)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P3
def p3():
    h = 680
    g = ash(h, 3, .46, dm=.2, top=.7)
    g += hill_graves(h, h * .48, 3)
    g += E(400, h * .72, 330, 36, "#0a0a14") + E(400, h * .72, 300, 20, "#2a2a3a", op=.7)
    ppl = [(120, h * .82, .34), (250, h * .8, .3, True), (500, h * .8, .3), (650, h * .84, .36, True)]
    g += repeat(F("x_citizen_m", "x_citizen_m", 0, 0, 1, RA), ppl)
    g += repeat(F("x_child", "x_child", 0, 0, 1, RA), [(380, h * .85, .3), (570, h * .83, .26, True)])
    g += shadow(150, h * .97, 100, .5) + F("vesk", "vesk", 120, h * .98, .62, RA, dict(eyes="normal", mouth="flat", brow="flat"))
    g += rain(W, h, n=70, color="#b8c8e6", op=.25, seed=3) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(34, 6, 50)])


# ---------------------------------------------------------------- P4
def p4():
    h = 660
    g = ash(h, 4, .44, dm=.35, top=.68)
    bx, by = 400, 230
    g += barrel(bx, by, 160, 300)
    # cutaway layers
    g += R(bx - 66, by + 30, 132, 240, "#0a0a10", op=.95, rx=4)
    for i, (col, y0, y1) in enumerate((("#cfc8d4", 40, 90), ("#8a7a68", 90, 150), ("#1a1618", 150, 210), ("#c8b8a0", 210, 230))):
        g += R(bx - 66, by + y0 + 30, 132, y1 - y0, col, op=.9)
    g += R(bx - 74, by - 14, 148, 14, "#b8a890", rx=4)
    g += P(f"M {bx - 20},{by - 150} Q {bx - 10},{by - 60} {bx - 8},{by - 14}", stroke="#12121e", sw=14, op=.95) + P(f"M {bx - 20},{by - 150} Q {bx - 10},{by - 60} {bx - 8},{by - 14}", stroke="#4a4a66", sw=2, op=.6)
    g += barrel(bx - 220, by + 160, 90, 140) + barrel(bx + 230, by + 170, 90, 130)
    g += shadow(150, h * .98, 90) + J(150, h * .98, .62, RA, dict(CALM, eyes="normal"))
    g += shadow(650, h * .98, 80) + F("kit", "kit", 655, h * .98, .6, RA, dict(eyes="normal", mouth="flat", brow="sharp"), flip=True)
    g += rain(W, h, n=50, color="#b8c8e6", op=.2, seed=4) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 34), (64, 4, 34)])


# ---------------------------------------------------------------- P5
def p5():
    h = 660
    g = mood_bg("lake", h, 5) + loc_granary(W, h, seed=5, fires=2) * 0 + dim(h, .2)
    g += ash(h, 5, .4, dm=.5, top=.7)
    bx = 400
    g += barrel(bx, 110, 170, 260)
    g += R(bx - 12, 360, 24, 20, "#2a2a30")
    g += P(f"M {bx},{380} L {bx},{470}", stroke="#cfe8ff", sw=3, op=.8)
    for yy in (430, 470):
        g += P(f"M {bx - 5},{yy} q 5,12 10,0 q -5,-14 -5,-18 Z", "#cfe8ff", op=.8)
    jar = P(f"M {bx - 56},{480} C {bx - 70},{520} {bx - 60},{590} {bx - 30},{600} L {bx + 30},{600} C {bx + 60},{590} {bx + 70},{520} {bx + 56},{480} Z", "#6a3a28", stroke="#1a0c08", sw=3)
    jar += E(bx, 480, 56, 11, "#cfe8ff", op=.8, stroke="#1a0c08", sw=3)
    g += jar + rglow(bx, 480, 120, "#cfe8ff", .25)
    g += hd("x_citizen_f", 130, 520, 1.0, dict(eyes="wide", mouth="o"), RA) + hd("x_child", 670, 540, 1.0, dict(eyes="wide", mouth="o"), RA)
    g += hd("kit", 85, 250, .7, dict(eyes="wide", mouth="tiny", brow="worried"), RA) * 0
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 6, 34), (4, 6, 34)])


# ---------------------------------------------------------------- P6
def p6():
    h = 460
    g = ash(h, 6, .5, dm=.35, top=.8)
    s, z = shot_bust("moth", h, dict(eyes="wide", mouth="tiny", brow="soft"), DU, side=1, s=1.5)
    cup = P("M 0,0 L 70,0 L 60,70 L 10,70 Z", "#7a6a58", stroke="#1a1410", sw=3) + E(35, 0, 35, 8, "#cfe8ff", op=.8, stroke="#1a1410", sw=2)
    g += s + G(cup, 395, 330, 1.0, rot=-8) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 20, 42)])


# ---------------------------------------------------------------- P7
def p7():
    h = 660
    g = ash(h, 7, .46, dm=.4, top=.7)
    g += rglow(400, h * .68, 260, "#cfe8ff", .22)
    g += barrel(400, h * .58, 120, 150)
    g += R(340, h * .56, 120, 8, "#cfe8ff", op=.5)
    g += "".join(rglow(x, h * .8, 40, "#ffb35a", .6) + P(f"M {x},{h * .8 + 8:.0f} q 4,-14 0,-24 q -4,10 0,24 Z", "#ffcf6a", flt="glow") for x in (300, 500, 260, 540))
    rows = [(110 + i * 90, h * .88, .78 + (i % 2) * .08, i % 2) for i in range(9)]
    g += repeat(human_silhouette(300, "#0e0a14"), [(x, y, s, bool(f)) for x, y, s, f in rows])
    g += shadow(400, h * .96, 300, .4) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 4, 44), (52, 4, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = tier_panel(h, 2, "dusk", 8)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P9
def p9():
    h = 700
    g = ash(h, 9, .42, dm=.2, top=.58)
    g += P(f"M 0,{h * .6:.0f} L {W},{h * .72:.0f} L {W},{h} L 0,{h} Z", "#0c0810")
    # canal strip uphill, latrine trench downhill
    g += P(f"M 0,{h * .5:.0f} Q 200,{h * .54:.0f} 420,{h * .56:.0f}", stroke="#3a3a66", sw=10, op=.7)
    g += E(600, h * .86, 150, 22, "#050308") + E(600, h * .85, 150, 14, "#1a1220")
    g += repeat(human_silhouette(250, "#14101c"), [(540, h * .89, .5), (610, h * .9, .55, True), (670, h * .89, .5)])
    g += E(600, h * .9, 220, 24, "#07050b", op=.0) + P(f"M 430,{h * .88:.0f} q 170,16 340,0 L 340,{h} L 430,{h} Z", "#07050b", op=.0)
    g += P("M 160,380 L 520,500", stroke="#9a8ac8", sw=3, op=.7) + P("M 520,500 l -18,-6 M 520,500 l -8,-16", stroke="#9a8ac8", sw=3, op=.7)
    g += shadow(180, h * .95, 100) + J(180, h * .95, .66, DU, dict(CALM, eyes="normal"))
    g += shadow(400, h * .94, 80) + F("brannoch", "brannoch", 380, h * .94, .58, DU, dict(eyes="half", mouth="smile", brow="soft"), flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 38), (52, 4, 40)])


# ---------------------------------------------------------------- P10
def p10():
    h = 680
    g = ash(h, 10, .4, dm=.45, top=.72)
    g += P(f"M 180,{h * .66:.0f} L 620,{h * .66:.0f} L 590,{h * .9:.0f} L 210,{h * .9:.0f} Z", "#1c1620", stroke="#3a2c44", sw=3)
    g += E(400, h * .66, 220, 26, "#4a4a70", op=.8, stroke="#2a2030", sw=3) + E(400, h * .66, 200, 18, "#12121e")
    for x, y in ((360, h * .66), (420, h * .65), (470, h * .67), (390, h * .64)):
        g += E(x, y, 14, 6, "#e8e8f0", op=.8)
    s, z = shot_hand(h, "open", x=400, y=h * .22, s=2.2, ang=8, skin="#e9e3ec", lit=DU)
    g += s
    g += shadow(150, h * .98, 90) + J(110, h * .99, .62, DU, dict(CALM, eyes="normal")) * 0
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 44), (52, 4, 44)])


# ---------------------------------------------------------------- P11
def p11():
    h = 600
    g = ash(h, 11, .42, dm=.4, top=.74)
    g += hd("x_elder", 170, 250, 1.35, dict(eyes="normal", mouth="flat", brow="worried"), DU)
    g += hd("x_citizen_m", 450, 330, 1.1, dict(eyes="wide", mouth="tiny", brow="worried"), DU)
    g += hd("x_child", 670, 300, 1.2, dict(eyes="wide", mouth="o"), DU)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P12
def p12():
    h = 680
    g = ash(h, 12, .42, dm=.35, top=.7)
    g += P(f"M 60,{h * .64:.0f} L 360,{h * .64:.0f} L 340,{h * .8:.0f} L 80,{h * .8:.0f} Z", "#1c1620", stroke="#3a2c44", sw=3) + E(210, h * .64, 150, 18, "#12121e", stroke="#4a4a70", sw=2)
    ppl = [(130 + i * 70, h * .92 - i * 12, .5 - i * .035, bool(i % 2)) for i in range(7)]
    g += repeat(F("x_citizen_m", "x_citizen_m", 0, 0, 1, DU), ppl[:4]) + repeat(F("x_citizen_f", "x_citizen_f", 0, 0, 1, DU), [(x + 30, y - 6, s * .95, f) for x, y, s, f in ppl[4:]])
    g += shadow(630, h * .98, 110) + F("vesk", "vesk", 630, h * .98, .78, DU, dict(eyes="half", mouth="flat", brow="flat"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(6, 4, 40), (6, 22, 40)])


# ---------------------------------------------------------------- P13
def p13():
    h = 680
    g = ash(h, 13, .44, dm=.4, top=.7)
    board = R(60, 120, 300, 360, "#3a2418", rx=6, stroke="#150c08", sw=4)
    for r in range(8):
        for c in range(6):
            if r * 6 + c < 38:
                board += P(f"M {90 + c * 44},{160 + r * 38} l 0,26", stroke="#cfc0a8", sw=3, op=.8)
    g += board
    s, z = shot_bust("vesk", h, dict(eyes="half", mouth="flat", brow="soft"), RA, side=1, s=1.6)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 44), (4, 52, 44)])


# ---------------------------------------------------------------- P14
def p14():
    h = 520
    g = tier_panel(h, 3, "dusk", 14)
    return panel(h, g, zone="bottom")


def ashcap(x, y, s=1.0, col="#8a8a92"):
    g = P("M -30,0 C -30,-30 -14,-42 0,-42 C 14,-42 30,-30 30,0 C 14,6 -14,6 -30,0 Z", col, stroke="#26242c", sw=2)
    g += P("M -9,2 L -7,34 L 7,34 L 9,2 Z", "#b8b4b0", stroke="#26242c", sw=2)
    return G(g, x, y, s)


def logs(x0, y, n, w=520, seed=1, glow=False):
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        yy = y + i * 46
        g += R(x0, yy, w, 36, "#2a1c14", rx=16, stroke="#0c0604", sw=3) + R(x0 + 8, yy + 4, w - 16, 5, "#4a3424", rx=3, op=.7)
        for k in range(int(w / 60)):
            cx = x0 + 30 + k * 60 + rnd.uniform(-10, 10)
            if glow and rnd.random() < .5:
                g += rglow(cx, yy - 6, 36, "#8affc8", .5) + C(cx, yy - 6, 8, "#d8ffe8", flt="glow")
            else:
                g += ashcap(cx, yy + 2, .5)
    return g


# ---------------------------------------------------------------- P15
def p15():
    h = 700
    g = loc_granary(W, h, seed=15, fires=0) + dim(h, .35, "#02040a")
    g += R(0, h * .78, W, h * .22, "#0a0806")
    g += logs(250, h * .5, 3, 500, 15, True) + logs(300, h * .72, 2, 450, 16, True)
    g += rglow(500, h * .5, 300, "#8affc8", .15)
    g += shadow(140, h * .93, 90) + J(140, h * .93, .62, NI, dict(CALM, eyes="normal"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 4, 44), (52, 20, 44)])


# ---------------------------------------------------------------- P16
def p16():
    h = 680
    g = ash(h, 16, .44, dm=.4, top=.7)
    s, z = shot_two("kit", "wren", h, dict(eyes="half", mouth="smirk", brow="soft"), CALM, DU, swap=True)
    cage = R(430, h * .78, 220, 120, "#2a2430", op=.35, stroke="#8a8aa0", sw=3)
    for i in range(1, 8):
        cage += P(f"M {430 + i * 27},{h * .78:.0f} l 0,120", stroke="#8a8aa0", sw=3)
    g += s + cage + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 44), (6, 4, 40)])


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_granary(W, h, seed=17, fires=2) + dim(h, .3)
    g += logs(60, h * .46, 3, 680, 17, False)
    g += repeat(F("x_citizen_f", "x_citizen_f", 0, 0, 1, DU), [(130, h * .94, .5), (480, h * .94, .5, True)])
    g += repeat(F("x_child", "x_child", 0, 0, 1, DU), [(300, h * .95, .36), (660, h * .94, .38, True)])
    g += repeat(R(-26, -10, 52, 24, "#6a5a48", rx=6, stroke="#1a1410", sw=2) + "".join(ashcap(i * 14 - 14, -12, .3) for i in range(3)), [(130, h * .8), (480, h * .8), (300, h * .87, .8)])
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P18
def p18():
    h = 520
    return panel(h, tier_panel(h, 4, "violet", 18), zone="bottom")


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = loc_weeping_vents(W, h, seed=19) + R(0, 0, W, h, "#4a2a6a", op=.15)
    for i, (x, y) in enumerate(((120, h * .62), (400, h * .56), (660, h * .64))):
        g += P(f"M {x},{y + 120} L {x},{y - 60}", stroke="#150c10", sw=8)
        g += P(f"M {x},{y - 60} q 80,-18 170,6 l -10,60 q -80,-18 -160,-6 Z", "#6a2a3a", stroke="#150c10", sw=2, op=.9)
    for i in range(16):
        yy = 80 + i * 36
        g += P(f"M {-20 + i * 10},{yy} q 200,-20 420,{(i % 3) * 8}", stroke="#d8c8ff", sw=1.6, op=.22)
    g += mist(-40, h * .6, W + 80, 140, n=6, color="#9a7ac0", op=.3, seed=19)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 720
    g = ash(h, 20, .5, dm=.15, top=.78)
    g += P(f"M 300,{h * .8:.0f} L 340,{h * .3:.0f} L 460,{h * .3:.0f} L 500,{h * .8:.0f} Z", "none", stroke="#2a1c14", sw=14)
    for a in (0, 90, 180, 270):
        blade = P("M 0,0 L 0,-250", stroke="#2a1c14", sw=10) + P("M 8,-60 L 90,-70 L 90,-240 L 8,-250 Z", "#7a2a3a", stroke="#150c10", sw=3, op=.9)
        g += G(blade, 400, h * .3, 1, rot=a + 18)
    g += C(400, h * .3, 18, "#3a2418", stroke="#150c10", sw=3)
    g += shadow(180, h * .97, 90) + J(170, h * .97, .55, DU, dict(CALM, eyes="normal"))
    g += shadow(640, h * .97, 90) + F("brannoch", "brannoch", 640, h * .97, .55, DU, dict(eyes="wide", mouth="open", brow="soft", tears=True), flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 4, 36)])


# ---------------------------------------------------------------- P21
def p21():
    h = 520
    g = ash(h, 21, .3, dm=.55, top=.5)
    g += E(400, 340, 260, 90, "#3a3a44", stroke="#14141a", sw=4) + E(400, 310, 260, 90, "#6a6a76", stroke="#14141a", sw=4) + E(400, 310, 40, 14, "#14141a")
    g += P("M 200,330 Q 400,420 600,330 L 640,470 L 160,470 Z", "#8a8a92", op=.9)
    g += "".join(ashcap(300 + i * 60, 300 + (i % 2) * 20, .35, "#6a6a72") for i in range(5))
    g += mist(250, 250, 300, 120, n=4, color="#b8b8c0", op=.3, seed=21, rmin=20, rmax=50)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P22
def p22():
    h = 680
    g = ash(h, 22, .4, dm=.4, top=.74)
    g += P(f"M 520,{h * .72:.0f} C 520,{h * .42:.0f} 780,{h * .42:.0f} 780,{h * .72:.0f} Z", "#5a3a2a", stroke="#150c08", sw=3) + R(580, h * .58, 140, 70, "#05030a", rx=30) + rglow(650, h * .62, 140, "#ff8a2a", .55)
    s, z = shot_two("wren", "kit", h, dict(CALM, eyes="normal"), dict(eyes="half", mouth="flat", brow="sharp"), DU)
    g += s
    g += E(300, h * .9, 60, 28, "#7a7a82", stroke="#1a1a20", sw=3) + P(f"M 230,{h * .92:.0f} L 400,{h * .98:.0f}", stroke="#5a3a28", sw=10)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 40), (52, 18, 40), (52, 32, 40), (4, 4, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 520
    return panel(h, tier_panel(h, 5, "dusk", 23), zone="bottom")


# ---------------------------------------------------------------- P24
def p24():
    h = 1100
    g = ash(h, 24, .4, dm=.25, top=.8)
    fx = 400
    g += P(f"M {fx - 200},{h * .88:.0f} L {fx - 40},{h * .12:.0f} L {fx + 40},{h * .12:.0f} L {fx + 200},{h * .88:.0f}", stroke="#2a1c14", sw=18)
    g += P(f"M {fx - 120},{h * .5:.0f} L {fx + 120},{h * .5:.0f}", stroke="#2a1c14", sw=12)
    g += C(fx, h * .13, 30, "#3a3a44", stroke="#14141a", sw=6) + P(f"M {fx - 24},{h * .13:.0f} L {fx - 24},{h * .4:.0f}", stroke="#8a8a92", sw=6)
    g += P(f"M {fx + 24},{h * .13:.0f} L {fx + 24},{h * .58:.0f} L 640,{h * .86:.0f}", stroke="#8a8a92", sw=6)
    g += R(fx - 90, h * .4, 180, 130, "#5a5a66", rx=6, stroke="#14141a", sw=4) + P(f"M {fx - 80},{h * .45:.0f} l 160,0 M {fx - 80},{h * .5:.0f} l 160,0", stroke="#3a3a44", sw=2)
    g += shadow(650, h * .96, 100) + F("kit", "kit", 650, h * .96, .62, DU, dict(eyes="wide", mouth="open", brow="sharp"), flip=True)
    g += shadow(150, h * .96, 90) + J(150, h * .96, .6, DU, dict(CALM, eyes="normal"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 44), (4, 14, 40), (52, 26, 44)])


# ---------------------------------------------------------------- P25
def p25():
    h = 520
    return panel(h, tier_panel(h, 6, "dusk", 25), zone="bottom")


def stakes(places, col="#3a2418"):
    return repeat(P("M -6,0 L 0,-60 L 6,0 Z", col, stroke="#0c0604", sw=2), places)


# ---------------------------------------------------------------- P26
def p26():
    h = 700
    g = ash(h, 26, .42, dm=.25, top=.55)
    for i, y in enumerate((.62, .74, .88)):
        g += P(f"M -20,{h * y:.0f} Q 400,{h * (y + .05):.0f} {W + 20},{h * y:.0f}", stroke="#030206", sw=34, op=.95)
    g += stakes([(x, h * .64 + (x - 400) ** 2 / 4000) for x in range(40, 780, 54)], "#4a3020")
    g += sil([(120, h * .76, .6), (300, h * .8, .6, True), (520, h * .79, .6), (700, h * .75, .55, True)], "#120c1a")
    g += shadow(150, h * .97, 90) + J(130, h * .98, .66, DU, dict(CALM, eyes="normal"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(40, 4, 52), (40, 20, 52)])


# ---------------------------------------------------------------- P27
def p27():
    h = 700
    g = ash(h, 27, .42, dm=.5, top=.6) + R(0, 0, W, h, "#3a1a6a", op=.15)
    g += P(f"M -20,{h * .78:.0f} Q 400,{h * .84:.0f} {W + 20},{h * .78:.0f}", stroke="#030206", sw=60, op=.95)
    g += stakes([(x, h * .76) for x in (250, 310, 370, 430, 490, 550)], "#4a3020")
    g += wail(.75).replace("<g", "<g", 1) if False else G(wail(1), 400, h * .8, .75)
    g += sil([(100, h * .6, .5), (190, h * .62, .5, True), (700, h * .6, .5)], "#120c1a")
    g += shadow(640, h * .98, 90) + F("kit", "kit", 640, h * .98, .6, NI, dict(eyes="wide", mouth="open", brow="sharp"), flip=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 30), (4, 16, 40), (4, 30, 44)])


# ---------------------------------------------------------------- P28
def p28():
    h = 560
    g = ash(h, 28, .5, tint=("#c89aa0", .14), top=.8)
    for i, y in enumerate((.6, .68)):
        g += P(f"M -20,{h * y:.0f} Q 400,{h * (y + .04):.0f} {W + 20},{h * y:.0f}", stroke="#030206", sw=24, op=.9)
    g += stakes([(x, h * .59) for x in range(60, 760, 70)], "#4a3020")
    s, z = shot_back("wren", h, rim="#ffc8a0", x=400, s=1.3)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top")


def lay(key, x, y, s, lit=DU, expr=None, rot=78):
    return hd(key, x, y, s, expr or dict(JH, eyes="closed", brow="soft"), lit, rot=rot)


def vflip(svg, y):
    return f'<g transform="translate(0,{2 * y:.0f}) scale(1,-1)">{svg}</g>'


def lake_band(top, h, op=.9):
    g = R(0, top, W, h - top, "#05030c")
    g += R(0, top, W, h - top, "#3a2a6a", op=.18)
    g += "".join(R(60 + (i * 137) % 600, top + 14 + (i * 53) % max(20, int(h - top - 20)), 120 + (i * 29) % 100, 2, "#b8a0ff", op=.25) for i in range(8))
    return g


# ---------------------------------------------------------------- P29
def p29():
    h = 700
    g = loc_granary(W, h, seed=29, fires=1) + dim(h, .35, "#0a0618")
    for i in range(5):
        g += P(f"M {120 - i * 14},{h * .64 + i * 34:.0f} L {680 + i * 14},{h * .64 + i * 34:.0f} L {680 + i * 14},{h * .64 + i * 34 + 34:.0f} L {120 - i * 14},{h * .64 + i * 34 + 34:.0f} Z", "#1a1420", stroke="#3a2c44", sw=2)
    g += lay("wren", 420, h * .63, .95, VI) + G(crumb(1), 450, h * .66, .8)
    g += mist(-40, h * .55, W + 80, 220, n=8, color="#9a6ad8", op=.4, seed=29, rmin=70, rmax=150)
    g += particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=2, seed=29) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P30
def p30():
    h = 720
    g = ""
    bh = h / 3
    for i, (mh, wl) in enumerate(((.8, 0), (.4, 0), (.08, .2))):
        sub = R(0, 0, W, bh, "#0d0818") + rglow(400, bh * .5, 380, "#4a2a8a", .25)
        sub += P(f"M 0,{bh * .8:.0f} L {W},{bh * .8:.0f} L {W},{bh} L 0,{bh} Z", "#14101c")
        sub += lay("wren", 540, bh * .7, .45, VI)
        if wl:
            sub += R(0, bh * .78, W, bh * .22, "#05030c", op=.95) + R(0, bh * .78, W, 2, "#b8a0ff", op=.5)
        sub += mist(-40, bh * (.78 - mh), W + 80, bh * (mh + .1), n=7, color="#9a6ad8", op=.4 - i * .1, seed=30 + i, rmin=40, rmax=90)
        sub += vignette(W, bh, .5) + R(0, bh - 3, W, 3, "#000")
        g += G(clipg(0, 0, W, bh, sub), 0, i * bh)
    return panel(h, g, zone="top", at=[(4, 2, 40)])


# ---------------------------------------------------------------- P31
def p31():
    h = 1100
    hy = h * .55
    sky = loc_ashmere(W, hy * 2, seed=31, horizon=.5, smoke=True)
    top = clipg(0, 0, W, hy, sky)
    g = top + R(0, hy, W, h - hy, "#05030c")
    refl = clipg(0, hy, W, h - hy, vflip(clipg(0, 0, W, hy, sky), hy))
    g += refl + R(0, hy, W, h - hy, "#08040f", op=.35) + R(0, hy, W, 3, "#c8b0ff", op=.5)
    g += rglow(400, hy, 500, "#d8b0e8", .15)
    g += mist(-40, hy - 40, W + 80, 120, n=8, color="#b090d8", op=.28, seed=31, rmin=90, rmax=170)
    g += P(f"M 0,{h * .9:.0f} Q 400,{h * .84:.0f} {W},{h * .9:.0f} L {W},{h} L 0,{h} Z", "#07050b")
    g += sil([(90 + i * 90, h * .94, .75 + (i % 3) * .1, bool(i % 2)) for i in range(9)], "#0a0610")
    g += R(0, 0, W, h, "#ffc0a0", op=.05) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P32
def p32():
    h = 680
    g = ash(h, 32, .4, dm=.3, ground=False) + lake_band(h * .62, h)
    s, z = shot_bust("kit", h, dict(eyes="half", mouth="tiny", brow="worried"), VI, side=-1, s=1.5)
    g += s
    for r in (30, 60, 95):
        g += E(560, h * .78, r * 1.8, r * .35, "none", stroke="#c8b0ff", sw=2, op=.6 - r / 200)
    hs, _ = shot_hand(h, "open", x=560, y=h * .46, s=2.2, ang=0, skin="#e9d3c5", lit=VI)
    g += hs + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P33
def p33():
    h = 620
    hy = h * .5
    g = ash(h, 33, .42, dm=.3, ground=False)
    g += lake_band(hy, h) + clipg(0, hy, W, h - hy, vflip(clipg(0, hy - 120, W, 120, ash(h, 33, .42, dm=.3, ground=False)), hy)) * 0
    g += R(0, hy, W, 3, "#c8b0ff", op=.4)
    g += repeat(G(wail(1), 0, 0, 1), [(150, hy + 4, .22), (330, hy + 2, .2, True), (520, hy + 4, .24), (680, hy + 2, .2, True)])
    g += P(f"M 0,{h * .92:.0f} Q 400,{h * .86:.0f} {W},{h * .92:.0f} L {W},{h} L 0,{h} Z", "#07050b")
    g += shadow(150, h * .99, 90) + F("vesk", "vesk", 130, h * .99, .5, VI, dict(eyes="normal", mouth="flat", brow="flat"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P34
def p34():
    h = 560
    hy = h * .56
    g = ash(h, 34, .42, tint=("#9a6aa8", .12), ground=False) + lake_band(hy, h)
    g += R(0, hy, W, 2, "#c8b0ff", op=.4) + P(f"M 0,{hy + 10:.0f} Q 300,{hy - 10:.0f} 800,{hy + 14:.0f} L 800,{h} L 0,{h} Z", "#07050b", op=0)
    s, z = shot_wide("wren", "wren", h, CALM, DU, x=300, s=.34, ground=hy + 10)
    g += E(300, hy + 14, 60, 8, "#000", op=.5) + s + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P35
def p35():
    h = 700
    g = ash(h, 35, .4, dm=.4, ground=False) + lake_band(h * .52, h)
    face = hd("wren", 400, h * .3, 1.25, dict(CALM, eyes="normal"), VI, body=True)
    g += clipg(0, h * .52, W, h, vflip(clipg(0, 0, W, h * .52, hd("wren", 400, h * .3, 1.25, dict(CALM, eyes="normal"), VI)), h * .52) ) * 0
    g += clipg(0, 0, W, h * .52, face)
    g += clipg(0, h * .52, W, h * .48, G(vflip(face, h * .52), 0, 0, 1, op=.35, flt="blur2"))
    g += R(0, h * .52, W, 2, "#c8b0ff", op=.5) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P36
def p36():
    h = 480
    g = ash(h, 36, .4, dm=.5)
    s, z = shot_eyes("wren", h, dict(CALM, eyes="normal"), DU)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(30, 70, 55)])


# ---------------------------------------------------------------- P37
def p37():
    h = 680
    g = ash(h, 37, .42, dm=.4, top=.74)
    s, z = shot_two("kit", "wren", h, dict(eyes="half", mouth="tiny", brow="soft"), CALM, DU)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 3, 40)])


# ---------------------------------------------------------------- P38
def p38():
    h = 700
    g = ash(h, 38, .44, dm=.3, top=.7)
    g += repeat(P("M 0,0 L 40,0", stroke="#c8b0ff", sw=3, op=.5), [(560, 300 + i * 50) for i in range(5)])
    s, z = shot_close("kit", h, dict(eyes="wide", mouth="open", brow="sharp"), DU, side=1, tilt=6)
    g += s + speed_lines(250, 350, W, h, n=50, r0=260, color="#c8b0ff", op=.3, seed=38) + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 6, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = ash(h, 39, .3, dm=.5, ground=False) + R(0, h * .62, W, h * .38, "#0c0810")
    g += R(60, 180, 680, 110, "#3a2418", rx=10, stroke="#150c08", sw=5) + R(60, 200, 680, 6, "#5a3a28", op=.7)
    g += T(400, 262, "STILLWATER", 78, "#14080a", anchor="middle", font="Inter", weight="bold", ls=6) + T(400, 260, "STILLWATER", 78, "#d8b888", anchor="middle", font="Inter", weight="bold", ls=6, op=.85)
    hs, _ = shot_hand(h, "fist", x=640, y=h * .5, s=2.0, ang=-20, skin="#c8a890", lit=DU)
    g += hs + P("M 600,420 l -80,-60", stroke="#cfd0d8", sw=6) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P40
def p40():
    h = 600
    g = ash(h, 40, .42, dm=.4)
    s, z = shot_bust("wren", h, dict(JH, eyes="half", brow="flat", mouth="flat"), DU, side=-1, s=1.55)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 6, 44), (52, 24, 44)])


# ---------------------------------------------------------------- P41
def p41():
    h = 1200
    hy = h * .5
    g = loc_ashmere(W, h, seed=41, horizon=.42, smoke=True) + R(0, 0, W, h, "#c8a0b0", op=.08)
    g += lake_band(h * .56, h) * 0 + E(400, h * .66, 320, 90, "#05030c") + E(400, h * .66, 320, 90, "none", stroke="#c8b0ff", sw=2, op=.5) + E(400, h * .64, 200, 30, "#8a6ad8", op=.15)
    g += repeat(P("M 0,0 L 14,-150 L 28,0 Z", "#150c10") + P("M 14,-150 L 14,-160", stroke="#150c10", sw=3), [(110, h * .5, .8)])
    for x, y, sc in ((120, h * .5, 1.0), (680, h * .58, .85)):
        g += P(f"M {x - 24},{y + 100 * sc:.0f} L {x - 8},{y:.0f} L {x + 8},{y:.0f} L {x + 24},{y + 100 * sc:.0f}", stroke="#2a1c14", sw=6)
        for a in (10, 100, 190, 280):
            g += G(P("M 0,0 L 0,-80 L 28,-80 L 28,-20 Z", "#7a2a3a", stroke="#150c10", sw=2, op=.9), x, y, sc, rot=a)
    for i in range(6):
        g += P(f"M {-20 + i * 10},{h * .86 + i * 14:.0f} Q 400,{h * (.8 + i * .01):.0f} {W + 20},{h * .86 + i * 14:.0f}", stroke="#030206", sw=18, op=.9) if i < 2 else ""
    g += repeat(P("M 0,0 L 14,-34 L 28,0 Z", "#8a6aa8", op=.7), [(x, h * .73 + (x % 17)) for x in range(100, 700, 52)]) * 0
    g += rglow(250, h * .78, 140, "#8affc8", .3) + R(210, h * .76, 80, 40, "#4affb0", op=.2, rx=6)
    g += sil([(60 + i * 62, h * .94, .6 + (i % 3) * .08, bool(i % 2)) for i in range(12)], "#0a0610")
    for x in (180, 620):
        g += R(x, h * .82, 90, 36, "#6a2a3a", rx=3, op=.9) + P(f"M {x},{h * .82:.0f} l 0,-30 l 0,0", stroke="#150c10", sw=4)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split")


# ---------------------------------------------------------------- P42
def p42():
    h = 680
    g = loc_dorm(W, h, seed=42, night=True)
    g += bottle_lantern(120, h * .36, 1.2)
    g += R(40, h * .66, 720, h * .34, "#12101c", op=.9)
    s, z = shot_bust("otto", h, dict(eyes="half", mouth="flat", brow="worried"), NI, side=1, s=1.45)
    g += s + R(380, h * .72, 250, 110, "#0a1a2a", rx=6, stroke=CY, sw=2, op=.9)
    g += T(505, h * .78, "OPERATION:", 24, CY, anchor="middle") + T(505, h * .78 + 28, "BRING WREN HOME", 24, "#e8fbff", anchor="middle")
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 44)])


def ribbon(h, hy, col="#c8b8ff", op=.5):
    g = P(f"M {W * .46},{hy} L {W * .54},{hy} L {W * .95},{h} L {W * .05},{h} Z", col, op=op * .5)
    g += P(f"M {W * .46},{hy} L {W * .05},{h} M {W * .54},{hy} L {W * .95},{h}", stroke="#e8e0ff", sw=2, op=op)
    return g


def crewcoat(key, x, gy, s, lit, flip=False):
    return F(key, key, x, gy, s, lit, dict(eyes="normal", mouth="tiny", brow="worried"), flip)


# ---------------------------------------------------------------- P43
def p43():
    h = 680
    g = loc_dorm(W, h, seed=43, night=True) + dim(h, .6, "#02030a")
    g += R(0, 0, W, h * .2, "#05050a") + "".join(R(i * 110, 0, 40, h * .2, "#14101c") for i in range(8))
    g += rglow(400, h * .75, 360, "#ffcf6a", .35) + bottle_lantern(400, h * .86, .8, lit=True)
    e = dict(eyes="normal", mouth="flat", brow="worried")
    g += hd("otto", 150, h * .74, .8, dict(e, mouth="open"), GO) + hd("fennick", 330, h * .8, .75, dict(e, mouth="flat"), GO)
    g += hd("mags", 520, h * .8, .75, dict(e, brow="sharp"), GO, flip=True) + hd("x_student_f", 680, h * .74, .8, e, GO, flip=True)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 44), (52, 3, 44), (4, 20, 44)])


# ---------------------------------------------------------------- P44
def p44():
    h = 560
    g = loc_corridor(W, h, seed=44) + dim(h, .5, "#02030a")
    g += shadow(400, h * .86, 40) + F("otto", "otto", 400, h * .88, .3, NI, dict(eyes="normal", mouth="tiny", brow="worried"))
    g += rglow(400, h * .6, 120, "#ffcf6a", .15) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P45
def p45():
    h = 700
    g = loc_wickworks(W, h, seed=45) + dim(h, .15, "#0a1220")
    s, z = shot_bust("june", h, dict(eyes="normal", mouth="flat", brow="soft"), CO, side=-1, s=1.45)
    g += s + R(60, h * .86, 360, 30, "#2a2030") + R(120, h * .8, 120, 40, "#e8d8c0", rx=3, stroke="#3a2a20", sw=2)
    g += shadow(650, h * .96, 70) + F("otto", "otto", 650, h * .97, .55, CO, dict(eyes="normal", mouth="tiny", brow="worried"), flip=True)
    g += vignette(W, h, .4)
    return panel(h, g, zone="top", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = loc_wickworks(W, h, seed=46) + dim(h, .4, "#0a0814")
    s, z = shot_close("june", h, dict(eyes="half", mouth="flat", brow="soft"), DU, side=-1)
    pas = R(0, 0, 90, 56, "#c8a040", rx=6, stroke="#5a4010", sw=3) + C(16, 28, 7, "#5a4010")
    g += s + G(pas, 590, h * .72, 1.0, rot=-8) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 4, 42)])


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = loc_wickworks(W, h, seed=47) + dim(h, .5, "#0a0814")
    pas = R(-60, 0, 120, 76, "#c8a040", rx=8, stroke="#5a4010", sw=3) + C(-34, 38, 9, "#5a4010") + R(-40, 20, 80, 4, "#8a6a20")
    hs, _ = shot_hand(h, "open", x=400, y=h * .12, s=2.6, ang=0, skin="#f0dccd", lit=DU)
    g += hs + G(pas, 410, h * .62, 1.0, rot=-6) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P48
def p48():
    h = 640
    g = loc_wickworks(W, h, seed=48) + dim(h, .4, "#0a0814")
    s, z = shot_bust("june", h, dict(eyes="half", mouth="flat", brow="soft"), DU, side=1, s=1.5)
    g += s + R(90, h * .78, 280, 100, "#6a4a38", rx=4, stroke="#1a0c08", sw=3) + R(100, h * .8, 260, 8, "#cfc0a8", op=.5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P49
def p49():
    h = 680
    g = loc_wickworks(W, h, seed=49) + dim(h, .45, "#0a0814")
    s, z = shot_close("june", h, dict(eyes="half", mouth="smile", brow="soft"), DU, side=0)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 14, 40), (4, 26, 40)])


# ---------------------------------------------------------------- P50
def scaffold(h, y0, y1):
    g = ""
    for x in range(60, 780, 120):
        g += P(f"M {x},{y0} L {x},{y1}", stroke="#2a2018", sw=12)
    for y in (y0 + (y1 - y0) * .35, y0 + (y1 - y0) * .7):
        g += P(f"M 40,{y:.0f} L 760,{y:.0f}", stroke="#3a2c20", sw=10)
    g += P(f"M 60,{y1} L 180,{y0} M 300,{y1} L 420,{y0} M 540,{y1} L 660,{y0}", stroke="#2a2018", sw=7)
    return g


def p50():
    h = 700
    g = loc_outer_ward(W, h, seed=50, fire=False) + dim(h, .3, "#02030a")
    g += scaffold(h, h * .2, h * .85)
    ppl = [(x, h * .9, s, f) for x, s, f in ((130, .46, 0), (330, .44, 1), (520, .45, 0), (690, .46, 1))]
    g += shadow(400, h * .91, 330, .5)
    for (x, y, s, f), k in zip(ppl, ("otto", "fennick", "mags", "x_student_f")):
        g += crewcoat(k, x, y, s, NI, bool(f))
    g += rglow(400, h * .62, 120, "#ffcf6a", .3) + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P51
def p51():
    h = 660
    g = loc_outer_ward(W, h, seed=51, fire=False) + dim(h, .45, "#02030a")
    s, z = shot_two("otto", "x_vigil", h, dict(eyes="pin", mouth="tiny", brow="worried"), dict(eyes="half", mouth="flat", brow="flat"), NI, swap=True)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 3, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 680
    g = loc_spill(W, h, seed=52, horizon=.55) + dim(h, .25, "#0a0618")
    g += scaffold(h, h * .0, h * .5) * 0
    g += P(f"M 0,0 L 260,0 L 230,{h} L 0,{h} Z", "#0a0806", op=.95) + P(f"M {W},0 L 560,0 L 590,{h} L {W},{h} Z", "#0a0806", op=.95)
    g += P("M 40,0 L 40,%d M 200,0 L 200,%d M 600,0 L 600,%d M 750,0 L 750,%d" % ((h,) * 4), stroke="#2a2018", sw=12)
    g += shadow(400, h * .97, 280, .5)
    g += crewcoat("otto", 330, h * .98, .62, VI) + crewcoat("mags", 520, h * .98, .56, VI, True)
    g += mist(0, h * .6, W, 200, n=7, color="#9a7ac0", op=.3, seed=52) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44), (52, 3, 40), (4, 22, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 680
    g = loc_spill(W, h, seed=53, horizon=.5) + dim(h, .45, "#06020e")
    g += mist(-40, h * .4, W + 80, 360, n=12, color="#6a4a9a", op=.4, seed=53, rmin=100, rmax=200)
    g += rglow(400, h * .84, 90, "#ffcf6a", .55) + shadow(400, h * .93, 100, .5)
    for x, s, f in ((350, .22, 0), (400, .24, 1), (445, .22, 0), (385, .2, 1)):
        g += crewcoat("otto", x, h * .93, s, VI, bool(f)) if x == 400 else crewcoat("fennick", x, h * .93, s, VI, bool(f))
    g += particles(0, 0, W, h, n=40, color="#c9a5ff", rmax=2, seed=53) + vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(4, 4, 30), (52, 4, 40)])


# ---------------------------------------------------------------- P54
def p54():
    h = 700
    hy = h * .5
    g = loc_spill(W, h, seed=54, horizon=.5) + dim(h, .4, "#06020e") + ribbon(h, hy)
    s, z = shot_bust("otto", h, dict(eyes="wide", mouth="tiny", brow="worried"), VI, side=-1, s=1.5)
    g += s + rglow(560, h * .62, 140, "#ffcf6a", .45) + bottle_lantern(560, h * .55, 1.3, lit=True)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 44), (52, 22, 44)])


# ---------------------------------------------------------------- P55
def p55():
    h = 600
    g = loc_spill(W, h, seed=55, horizon=.5) + dim(h, .55, "#06020e") + rglow(400, h * .5, 300, "#ffcf6a", .3)
    g += bottle_lantern(400, h * .3, 2.0, lit=True)
    hs, _ = shot_hand(h, "hold", x=400, y=h * .08, s=2.6, ang=0, skin="#f0dccd", lit=GO)
    g += hs + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P56
def p56():
    h = 460
    hy = h * .42
    g = loc_spill(W, h, seed=56, horizon=.42) + dim(h, .35, "#06020e") + ribbon(h, hy, op=.4)
    g += E(400, hy + 2, 70, 6, "#02010a") + E(400, hy + 1, 70, 6, "none", stroke="#e8e0ff", sw=1.5, op=.7) + rglow(400, hy, 90, "#c8b8ff", .25)
    for i, k in enumerate(("otto", "fennick", "mags", "x_student_f")):
        g += crewcoat(k, 380 + (i % 2) * 36, h * (.8 - i * .06), .17 - i * .02, VI)
    g += rglow(400, h * .62, 40, "#ffcf6a", .5) + vignette(W, h, .6)
    return panel(h, g, zone="split")
