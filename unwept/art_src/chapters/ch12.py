"""Chapter 12: Ice Lantern. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast import kit as _kit

JH = dict(hl=False, mouth="flat")
VI, RA, FI, NI, MO = light_for("violet"), light_for("rain"), light_for("fire"), light_for("night"), light_for("screen")
GO, DA, DU, CO = light_for("warm"), light_for("dawn"), light_for("dusk"), light_for("white")
SO = dict(eyes="normal", mouth="flat", brow="flat")


def _rim(lit):
    return (lit or {}).get("rim", "#9a7bff")


def F(key, fkey, x, ground, s, lit=None, expr=None, flip=False):
    g = _ck.fig(key, fkey, x, ground, s, expr, rim=_rim(lit), lit=lit)
    return mirror(g, x) if flip else g


def mirror(svg, cx=400):
    return f'<g transform="translate({2 * cx},0) scale(-1,1)">{svg}</g>'


def dim(h, op=.35, col="#0a0614"):
    return R(0, 0, W, h, col, op=op)


def shadow(x, y, rx, op=.5):
    return E(x, y, rx, rx * .14, "#000", op=op, flt="blur6")


def clipg(x, y, w, h, content):
    cid = uid("cl")
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def hud(x, y, w, h, lines, col="#9ad8ff", size=30):
    g = R(x, y, w, h, "#04101c", op=.78, stroke=col, sw=3, rx=6) + R(x + 8, y + 8, w - 16, h - 16, "none", stroke=col, sw=1, op=.4)
    for i, ln in enumerate(lines):
        g += T(x + 24, y + 12 + size + i * (size + 8), ln, size, col if i else "#ffffff", font="VT323")
    return g + rglow(x + w / 2, y + h / 2, w * .7, col, .15)


def paper(x, y, w, h, rot=0, col="#d8cfb4"):
    g = R(-w / 2 + 5, -h / 2 + 6, w, h, "#000", op=.45, flt="blur6") + R(-w / 2, -h / 2, w, h, col, stroke="#2a2018", sw=2)
    return G(g, x, y, 1, rot=rot)


def ribbon(pts, col="#b48cff", w=16):
    """Thick violet ribbon of mist through control points (list of (x,y), smooth)."""
    d = f"M {pts[0][0]} {pts[0][1]}"
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        d += f" Q {pts[i][0]} {pts[i][1]} {mx:.1f} {my:.1f}"
    d += f" L {pts[-1][0]} {pts[-1][1]}"
    return (P(d, stroke=col, sw=w * 2.4, op=.28, flt="blur14") + P(d, stroke=col, sw=w, op=.55, flt="blur6") +
            P(d, stroke="#efe6ff", sw=w * .28, op=.85))


def shrine(x, y, s=1, glow=0.0):
    """Gold-and-crystal Tally shrine, origin at its centre, about 200x300 at s=1."""
    g = R(-100, -150, 200, 300, "#2a2024", stroke="#0a0608", sw=5, rx=8) + R(-86, -136, 172, 272, "#b8883a", stroke="#4a3010", sw=4, rx=6)
    g += R(-72, -122, 144, 244, "#8a6224", op=.65, rx=4)
    for yy in (-122, 122):
        g += R(-96, yy - 4, 192, 8, "#ffd56b", op=.6)
    for sx in (-1, 1):
        for k in range(5):
            g += P(f"M {sx * 80} {-110 + k * 50} l {sx * 8} 14 l {-sx * 8} 14 Z", "#e8f4ff", stroke="#4a3010", sw=1.5, op=.85)
    g += P("M 0,-92 L 24,-60 L 20,0 L 50,30 L 42,84 L -42,84 L -50,30 L -20,0 L -24,-60 Z", "#ffe0a0", stroke="#4a3010", sw=3, op=.95)
    g += P("M 0,-92 L 0,84", stroke="#fff6d8", sw=2, op=.5)
    if glow:
        g += rglow(0, 0, 260, "#ffd56b", glow)
    return G(g, x, y, s)


def manor_wall(h, seed=1, tone=0):
    """Pale marble Holloway-manor wall and floor, dim."""
    g = vgrad(W, h, [(0, "#2c3040"), (.6, "#4a4e62"), (1, "#1a1c28")])
    for x in range(0, W, 160):
        g += R(x, 0, 3, h * .8, "#fff", op=.05)
    g += R(0, h * .82, W, h * .18, "#181a26")
    g += R(0, h * .82, W, 3, "#8a90a8", op=.4)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 520
    g = mood_bg("void", h, seed=1) + R(0, 0, W, h, "#000", op=.55)
    g += rglow(400, h * .78, 200, "#bfe6ff", .08)
    return panel(h, g, zone="top", at=[(10, 38, 80)])


def mausoleum(cx, base, s=1.0, col="#e4e6ee"):
    g = E(cx, base + 6, 300 * s, 16 * s, "#000", op=.4, flt="blur6")
    for i in range(4):
        g += R(cx - (300 - i * 20) * s, base - i * 14 * s, (600 - i * 40) * s, 14 * s, col if i % 2 else "#cfd2de", stroke="#7a7e90", sw=1.5)
    top = base - 56 * s
    g += R(cx - 240 * s, top - 250 * s, 480 * s, 250 * s, col, stroke="#7a7e90", sw=2)
    g += P(f"M {cx - 270 * s} {top - 250 * s} L {cx} {top - 360 * s} L {cx + 270 * s} {top - 250 * s} Z", "#d4d7e2", stroke="#7a7e90", sw=3)
    for k in range(5):
        px = cx - 200 * s + k * 100 * s
        g += R(px - 16 * s, top - 240 * s, 32 * s, 240 * s, "#f4f5fa", stroke="#8a8ea0", sw=1.5)
        g += R(px - 22 * s, top - 250 * s, 44 * s, 14 * s, "#d4d7e2", stroke="#8a8ea0", sw=1.5)
    g += R(cx - 38 * s, top - 190 * s, 76 * s, 190 * s, "#14141e", stroke="#6a6e80", sw=2)
    return g


# ---------------------------------------------------------------- P2
def p2():
    h = 640
    g = vgrad(W, h, [(0, "#4a4036"), (.5, "#8a7a68"), (1, "#2a2218")]) + rglow(400, h * .3, 420, "#f4ead0", .22)
    g += mausoleum(400, h * .66, 1.0)
    g += R(0, h * .66, W, h * .34, "#2a2218", op=.9)
    g += R(0, h * .66, W, 3, "#8a7a68", op=.4)
    cr = human_silhouette(160, "#e8e8ef")
    g += repeat(cr, [(80, h * .92, .5), (200, h * .95, .5, True), (590, h * .93, .5), (720, h * .91, .5, True), (300, h * .985, .4)])
    g += clipg(0, 0, W, h * .97, hd("solenne", 480, h * .97 - 150, .62, dict(eyes="normal", mouth="flat", brow="flat"), GO))
    g += rain(W, h, n=150, color="#f0e8d8", op=.3, seed=2)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P3
def p3():
    h = 600
    L = vgrad(400, h, [(0, "#10161e"), (.6, "#1c2432"), (1, "#080c12")]) + rain(400, h, n=110, color="#b8c8e6", op=.35, seed=3)
    L += R(0, h * .78, 400, h * .22, "#0e1218") + gravestone(80, h * .8, 1.6, "#2a3040")
    L += shadow(210, h * .92, 70)
    L += F("jonah11", "jonah11", 215, h * .92, .85, RA)
    L += F("lily4", "lily4", 290, h * .92, .85, RA)
    L += vignette(400, h, .6)
    Rr = vgrad(400, h, [(0, "#3a3a44"), (.6, "#6a6a78"), (1, "#202028")]) + rain(400, h, n=90, color="#f0f0f8", op=.3, seed=4)
    Rr += mausoleum(200, h * .66, .55) + R(0, h * .66, 400, h * .34, "#26222a", op=.9)
    Rr += clipg(0, 0, 400, h, hd("solenne", 210, h - 215, .95, dict(eyes="normal", mouth="flat", brow="flat"), RA))
    Rr += vignette(400, h, .6)
    g = clipg(0, 0, 398, h, L) + G(clipg(0, 0, 400, h, Rr), 400, 0) + R(396, 0, 8, h, "#000")
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 700
    g = vgrad(W, h, [(0, "#14101e"), (.6, "#2a2234"), (1, "#0a0810")]) + rglow(560, 200, 380, "#ffe0b0", .18)
    g += shadow(250, h, 160, .35)
    g += hd("solenne", 250, 560, 1.15, dict(eyes="normal", mouth="flat", brow="flat", look=(0, 2)), DU)
    # sleeve and hand resting on her head
    g += _kit.hand(270, 372, pose="open", side=1, s=1.15, ang=75, arm=360, sleeve="#f0f0f6", col="#e9e3ec", sk=_kit.skin_tones("#e9e3ec", _kit.norm_lit(DU)), L=_kit.norm_lit(DU))
    g += hd("cassius", 590, 330, 1.35, dict(eyes="normal", mouth="flat", brow="flat"), DU)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(4, 3, 42), (4, 22, 42)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = vgrad(W, h, [(0, "#14101e"), (.6, "#241c30"), (1, "#0a0810")]) + rglow(400, 100, 300, "#ffe0b0", .16)
    g += P(f"M 520 0 L 800 0 L 800 {h * .5} Q 650 {h * .3} 520 0 Z", "#e8e8f0", op=.22, flt="blur14")
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="tiny", brow="worried", welling=True, look=(0, -4)), GO, side=0, tilt=-4)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(48, 3, 48)])


# ---------------------------------------------------------------- P6
def p6():
    h = 1150
    g = manor_wall(h) + rglow(400, 560, 520, "#ffd56b", .22)
    # alcove arch
    g += R(190, 150, 420, 760, "#0e0c14", stroke="#8a90a8", sw=6, rx=0) + P("M 190 150 Q 400 40 610 150 Z", "#0e0c14", stroke="#8a90a8", sw=6)
    g += shrine(400, 540, 2.3, .5)
    g += shadow(400, 1130, 220, .5)
    g += G(back_head("solenne", rim="#ffd56b", cloth="#e8e8f0"), 330, 800, 1.35)
    g += shadow(640, 1060, 80)
    g += F("cassius", "cassius", 650, 1060, .7, GO)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(4, 2, 42), (46, 14, 24)])


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = mood_bg("violet", h, seed=7) + R(0, 0, W, h, "#000", op=.35)
    g += R(60, h * .5, 680, h * .5, "#b8883a", stroke="#4a3010", sw=6) + R(90, h * .54, 620, h * .42, "#8a6224", op=.6)
    g += P(f"M 400 {h * .5} L 460 {h * .6} L 450 {h * .8} L 520 {h * .9} L 280 {h * .9} L 350 {h * .8} L 340 {h * .6} Z", "#ffe0a0", stroke="#4a3010", sw=3, op=.35)
    g += rglow(400, h * .62, 300, "#ffd56b", .3)
    s, z = shot_hand(h, "open", x=400, y=h * .2, s=3.0, ang=0, skin="#ecdfe6", lit=VI)
    g += s
    g += ribbon([(400, h * .66), (330, h * .56), (470, h * .44), (560, h * .3), (500, h * .16), (640, h * .06)], w=26)
    g += particles(0, 0, W, h, n=30, color="#d8c0ff", rmax=2.5, seed=9)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 38), (58, 70, 36)])


# ---------------------------------------------------------------- P8
def p8():
    h = 760
    g = manor_wall(h) + R(0, 0, W, h, "#000", op=.35)
    g += shrine(400, 120, 1.0, .35)
    tiers = [("KINDLE", dict(eyes="normal", mouth="frown", brow="worried"), "#9ad8ff"),
             ("TAPER", dict(eyes="normal", mouth="flat", brow="soft"), "#9ad8ff"),
             ("LANTERN", dict(eyes="half", mouth="flat", brow="flat"), "#ffe0a0"),
             ("BEACON", dict(eyes="dead", mouth="flat", brow="flat"), "#ffe0a0")]
    ry0, rh = 250, 128
    for i, (name, ex, col) in enumerate(tiers):
        y = ry0 + i * (rh + 4)
        row = R(0, y, W, rh, "#0c0a14", op=.85) + rglow(130, y + rh / 2, 160, "#ffd56b", .18)
        row += hd("solenne", 130, y + rh * .42, .62, ex, GO)
        row += hud(300, y + 22, 400, 84, ["GRADE UP", f"[ {name} ]"], col=col, size=30)
        g += clipg(0, y, W, rh, row)
        g += R(0, y + rh, W, 4, "#000")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 2, 44), (4, 12, 44)])


# ---------------------------------------------------------------- P9
def p9():
    h = 720
    g = vgrad(W, h, [(0, "#3a3e50"), (.7, "#585c72"), (1, "#202230")])
    g += R(0, h * .78, W, h * .22, "#2a2c3a") + R(0, h * .78, W, 3, "#9aa0b8", op=.4)
    # bed left, white
    g += R(-20, h * .56, 270, h * .24, "#e8eaf2", stroke="#7a7e90", sw=2, rx=8) + R(-20, h * .5, 70, h * .3, "#d4d7e2", stroke="#7a7e90", sw=2, rx=8)
    # desk right with face-down portrait
    g += R(560, h * .66, 240, 10, "#c8c4cc", stroke="#6a6a78", sw=2) + R(580, h * .66, 8, h * .12, "#a8a4ac") + R(780, h * .66, 8, h * .12, "#a8a4ac")
    g += G(R(-36, -4, 72, 48, "#2a2230", stroke="#c8963c", sw=4) + R(-30, 0, 60, 6, "#5a5060", op=.5), 650, h * .66 - 40, 1, rot=-4)
    # mirror
    g += R(250, 200, 280, 400, "#8a90a8", stroke="#c8c4cc", sw=10, rx=6)
    refl = vgrad(280, 400, [(0, "#3a3e54"), (1, "#22242e")]) + R(0, 280, 280, 120, "#2a2c3a")
    refl += G(hd("solenne", 0, 0, 1.0, dict(eyes="dead", mouth="flat", brow="flat", hl=False), DU), 140, 210)
    g += clipg(250, 200, 280, 400, G(refl, 250, 200)) + P("M 270 560 L 350 210 L 392 210 L 312 590 Z", "#fff", op=.07)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 2, 46), (4, 12, 46), (50, 2, 46)])


# ---------------------------------------------------------------- P10
def p10():
    h = 640
    g = vgrad(W, h, [(0, "#2a2018"), (1, "#0c0806")]) + rglow(400, 300, 520, "#ffd8a0", .18)
    pg = paper(400, 330, 640, 520, -2, "#e8e0cc")
    for i in range(12):
        pg += P(f"M 70 {110 + i * 36} L 730 {110 + i * 36}", stroke="#8aa0c0", sw=1, op=.5)
    g += pg
    rows = ["CALLOWAY: 60.00 x5", "11 frames", "no attacks", "'It tripped'", "LANTERN - 44 ?"]
    for i, t in enumerate(rows):
        g += T(110, 172 + i * 62 + 0 * i, t, 46, "#1a2438", font="VT323", rot=-2, italic=True)
    g += P("M 110 520 L 520 515", stroke="#1a2438", sw=3, op=.5)
    s, z = shot_hand(h, "hold", x=640, y=360, s=2.2, ang=-18, skin="#ecdfe6", lit=DU)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", drop=(), at=[(50, 4, 46), (50, 14, 46)])


def bread(x, y, s=1, rot=0):
    g = E(0, 0, 34, 20, "#c88a48", stroke="#5a3410", sw=2.5) + E(-6, -6, 22, 9, "#e8b070", op=.7)
    g += P("M -14 -8 q 6 6 0 14 M 2 -12 q 6 8 0 18 M 16 -8 q 5 6 0 14", stroke="#7a4a1c", sw=2, op=.7)
    return G(g, x, y, s, rot=rot)


def sword(x0, y0, x1, y1, col="#cfd2da"):
    """Practice blade drawn as a straight steel line (a prop, not a body part)."""
    return P(f"M {x0} {y0} L {x1} {y1}", stroke="#14101c", sw=9) + P(f"M {x0} {y0} L {x1} {y1}", stroke=col, sw=5)


def score(x, y, txt, w=300, col="#ffe0a0"):
    return hud(x, y, w, 70, [txt], col=col, size=40)


def hl(lit, **k):
    return dict(JH, **k)


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = loc_training_yard(W, h, seed=11)
    gy = h * .78
    g += shadow(160, gy, 46) + shadow(430, gy, 46) + shadow(700, h * .72, 46)
    g += F("wren", "wren", 160, gy, .5, DA, JH)
    g += F("solenne", "solenne", 440, gy, .5, DA, SO)
    g += F("iona", "iona", 700, h * .72, .46, DA, dict(eyes="half", mouth="flat", brow="sharp"), flip=True)
    g += bread(120, gy - 220, .6)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 34), (36, 3, 58)])


# ---------------------------------------------------------------- P12
def p12():
    h = 700
    g = loc_training_yard(W, h, seed=12) + dim(h, .3, "#0a0614")
    s, z = shot_two("solenne", "wren", h, dict(eyes="normal", mouth="flat", brow="sharp"), dict(JH, eyes="normal"), DU, swap=False)
    g += s
    g += _kit.hand(600, h - 10, pose="hold", side=-1, s=1.5, ang=180, arm=200, sleeve="#1e2433", col="#ecdfe6", sk=_kit.skin_tones("#ecdfe6", _kit.norm_lit(DU)), L=_kit.norm_lit(DU), prop_under='<g transform="translate(0,70) rotate(180) translate(0,-70)">' + bread(0, 70, 1.3) + "</g>")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 38), (56, 3, 34), (4, 24, 38), (56, 24, 40)])


# ---------------------------------------------------------------- P13
def p13():
    h = 480
    g = loc_training_yard(W, h, seed=13, horizon=.45) + dim(h, .45, "#0a0614")
    s, z = shot_eyes("solenne", h, dict(eyes="normal", mouth="flat", brow="flat"), DU)
    return panel(h, g + s + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 440
    g = loc_training_yard(W, h, seed=14, horizon=.45, mist_on=False) + dim(h, .25, "#0a0614")
    gy = h * .94
    wr = F("solenne", "solenne", 0, gy, .62, DU, dict(eyes="normal", mouth="grit", brow="angry"))
    g += repeat(wr, [(300, 0, 1), (250, 0, 1)][:0] or [(330, 0, 1)])
    g += F("wren", "wren", 520, gy, .62, DU, JH, flip=True)
    g += speed_lines(430, h * .45, W, h, n=70, r0=120, color="#ffffff", op=.35, seed=3)
    g += P(f"M 330 {h * .4} L 460 {h * .3} M 340 {h * .5} L 470 {h * .52}", stroke="#fff", sw=4, op=.8)
    g += score(30, 10, "HOLLOWAY 4 - CALLOWAY 3", 420, "#9ad8ff")
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = loc_training_yard(W, h, seed=15) + dim(h, .15, "#0a0614")
    s, z = shot_bust("wren", h, dict(JH, eyes="normal"), DA, side=-1, s=1.45)
    g += s
    g += _kit.hand(150, h - 5, pose="hold", side=1, s=1.5, ang=180, arm=200, sleeve="#1e2433", col="#ecdfe6", sk=_kit.skin_tones("#ecdfe6", _kit.norm_lit(DA)), L=_kit.norm_lit(DA), prop_under='<g transform="translate(0,70) rotate(180) translate(0,-70)">' + bread(0, 70, 1.3) + "</g>")
    g += hud(440, 300, 320, 120, ["FINAL", "10 - 9"], col="#ffe0a0", size=50)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 40)])


# ---------------------------------------------------------------- P16
def p16():
    h = 640
    g = loc_training_yard(W, h, seed=16, horizon=.4) + dim(h, .5, "#0a0614")
    s, z = shot_bust("solenne", h, dict(eyes="half", mouth="flat", brow="flat", look=(1, 4)), DU, side=1, s=1.5)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_training_yard(W, h, seed=17) + dim(h, .1, "#0a0614")
    gy = h * .8
    sol = F("solenne", "solenne", 0, gy, .5, DU, dict(eyes="normal", mouth="grit", brow="angry"))
    g += repeat(sol, [(300, 0, 1), (360, 0, 1), (420, 0, 1)][:0] or [(380, 0, 1)])
    g += speed_lines(380, h * .5, W, h, n=50, r0=90, color="#fff", op=.28, seed=2)
    g += F("wren", "wren", 560, gy, .5, DU, JH, flip=True)
    g += shadow(110, h * .73, 40) + F("otto", "otto", 110, h * .73, .44, DU, dict(eyes="normal", mouth="smile", brow="soft"))
    g += R(0, h * .72, 220, 8, "#2a1c12")
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (58, 3, 36)])


# ---------------------------------------------------------------- P18
def p18():
    h = 600
    g = loc_training_yard(W, h, seed=18, horizon=.35) + dim(h, .45, "#0a0614")
    lit = _kit.norm_lit(DU)
    sk = _kit.skin_tones("#ecdfe6", lit)
    x, y = 280, 140
    g += _kit.hand(x, y, pose="hold", side=-1, s=2.6, ang=-20, col="#ecdfe6", sk=sk, L=lit, arm=400, sleeve="#e8e4ec")
    gx, gy = _kit.hand_grip(x, y, -1, 2.6, -20)
    g += sword(gx - 20, gy + 60, gx + 360, gy - 330)
    g += speed_lines(500, 260, W, h, n=50, r0=200, color="#fff", op=.25, seed=5)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P19
def p19():
    h = 680
    g = loc_kindle_gate(W, h, seed=19) + dim(h, .35, "#0a0614")
    s, z = shot_close("wren", h, dict(JH, eyes="normal", mouth="tiny", brow="soft"), DA, side=-1)
    g += s
    g += sword(780, 40, 330, 400, "#e8e8f0") + speed_lines(400, 330, W, h, n=40, r0=250, color="#fff", op=.22, seed=4)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 4, 40), (54, 24, 40), (56, 50, 38)])


# ---------------------------------------------------------------- P20
def p20():
    h = 760
    g = loc_training_yard(W, h, seed=20) + dim(h, .3, "#0a0614")
    s, z = shot_bust("solenne", h, dict(eyes="closed", mouth="flat", brow="flat"), DU, side=0, s=1.25)
    g += s
    fy = h - 255 * 1.25
    g += R(400 - 66, fy - 14, 132, 30, "#0a0810", stroke="#2a2438", sw=2, rx=4) + P(f"M 466 {fy} q 40 18 70 60", stroke="#0a0810", sw=8)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 2, 36), (4, 14, 36), (58, 14, 38)])


def notebook(w=640, hh=520, rows=None, x=400, y=330, rot=-2, size=44, y0=100, step=62, col="#1a2438"):
    pg = paper(x, y, w, hh, rot, "#e8e0cc")
    for i in range(int(hh / 36) - 1):
        pg += P(f"M {x - w / 2 + 30} {y - hh / 2 + 70 + i * 36} L {x + w / 2 - 30} {y - hh / 2 + 70 + i * 36}", stroke="#8aa0c0", sw=1, op=.5, extra=f'transform="rotate({rot} {x} {y})"')
    for i, t in enumerate(rows or []):
        pg += G(T(0, 0, t, size, col, font="VT323", italic=True), x - w / 2 + 50, y - hh / 2 + y0 + i * step, 1, rot=rot)
    return pg


# ---------------------------------------------------------------- P21
def p21():
    h = 760
    g = loc_training_yard(W, h, seed=21) + dim(h, .3, "#0a0614")
    s, z = shot_two("dorian", "otto", h, dict(eyes="wide", mouth="open", brow="worried"), dict(eyes="half", mouth="smirk", brow="soft"), DU, swap=False)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (50, 3, 44), (4, 20, 44)])


# ---------------------------------------------------------------- P22
def p22():
    h = 700
    g = loc_sluice_gate(W, h, seed=22) + R(0, 0, W, h, "#1a0a30", op=.55)
    g += rglow(400, h * .6, 420, "#8a5cff", .3)
    gy = h * .95
    hs = hush()
    g += repeat(hs, [(560, gy + 40, .78), (160, gy - 20, .5, True)])
    g += G(ribbon([(0, 0), (30, -60), (-20, -120)], w=12), 560, gy - 520, 1)
    g += particles(0, 0, W, h, n=36, color="#c9a5ff", rmax=2.4, seed=22) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 40), (40, 14, 56)])


# ---------------------------------------------------------------- P23
def p23():
    h = 640
    g = vgrad(W, h, [(0, "#2a2018"), (1, "#0c0806")]) + rglow(520, 320, 480, "#ffd8a0", .18)
    g += notebook(w=420, hh=560, rows=["10 - 9"] * 7 + [""], x=560, y=320, rot=-1, size=52, y0=100, step=62)
    g += vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 4, 44), (4, 22, 44)])


# ---------------------------------------------------------------- P24
def p24():
    h = 720
    g = loc_records_room(W, h, seed=24) + dim(h, .25, "#100606")
    pw = R(400, 130, 380, 270, "#0a1422", stroke="#9ad8ff", sw=3, op=.9) + rglow(400, 205, 260, "#9ad8ff", .25)
    inner = vgrad(380, 270, [(0, "#2a1210"), (1, "#0a0604")]) + rglow(190, 250, 200, "#ff7a1a", .3)
    inner += F("dorian", "dorian", 110, 255, .3, FI, dict(eyes="normal", mouth="grit", brow="angry")) + F("wren", "wren", 280, 255, .3, FI, JH, flip=True)
    pw += clipg(400, 130, 380, 270, G(inner, 400, 130))
    pw += T(414, 158, "FRAME 0212 / STAKEFIRE", 22, "#9ad8ff", font="VT323")
    g += pw + P("M 590 0 L 590 130", stroke="#9ad8ff", sw=2, op=.3)
    s, z = shot_back("solenne", h, rim="#ffb35a", x=260, s=1.6, cloth="#e8e8f0")
    g += s + vignette(W, h, .65)
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P25
def p25():
    h = 520
    g = vgrad(W, h, [(0, "#2a2018"), (1, "#0c0806")]) + rglow(400, 260, 480, "#ffd8a0", .2)
    g += notebook(w=700, hh=420, rows=["He moves eleven frames before a tell.", "-> He trusts tells.", "-> Give him a false one."], x=400, y=270, rot=-1, size=40, y0=110, step=80)
    g += P("M 560 410 L 700 380", stroke="#1a2438", sw=4, op=.7)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[])


# ---------------------------------------------------------------- P26
def p26():
    h = 620
    g = loc_training_yard(W, h, seed=26, horizon=.46) + R(0, h * .5, W, h * .5, "#d8c8d8", op=.1) + mist(-100, h * .6, W + 200, 160, n=8, color="#e8dce8", op=.3, seed=26)
    gy = h * .8
    g += F("iona", "iona", 100, h * .7, .42, DA, dict(eyes="half", mouth="flat", brow="sharp"))
    g += R(0, h * .72, 230, 7, "#2a1c12")
    g += F("otto", "otto", 230, h * .7, .4, DA, dict(eyes="normal", mouth="smile", brow="soft"))
    g += F("wren", "wren", 430, gy, .5, DA, JH) + bread(400, gy - 205, .5)
    g += F("solenne", "solenne", 640, gy, .5, DA, SO, flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 36)])


# ---------------------------------------------------------------- P27
def p27():
    h = 580
    g = loc_training_yard(W, h, seed=27, horizon=.4, mist_on=False) + dim(h, .15, "#0a0614")
    gy = h * .96
    g += F("solenne", "solenne", 290, gy, .66, DU, dict(eyes="normal", mouth="grit", brow="angry"))
    g += F("wren", "wren", 520, gy, .66, DU, JH, flip=True)
    g += P("M 380 250 l 30 -14 M 380 250 l 30 14 M 400 250 l 40 0 M 392 232 l 20 -30", stroke="#fff6d8", sw=3, op=.9) + rglow(400, 250, 80, "#fff6d8", .5)
    g += speed_lines(400, 250, W, h, n=40, r0=170, color="#fff", op=.2, seed=6)
    g += score(180, 8, "HOLLOWAY 6 - CALLOWAY 6", 450, "#9ad8ff") + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P28
def p28():
    h = 660
    g = loc_training_yard(W, h, seed=28, horizon=.42) + dim(h, .4, "#0a0614")
    s, z = shot_bust("solenne", h, dict(eyes="normal", mouth="open", brow="sharp"), DU, side=-1, s=1.55)
    g += s + sword(800, 130, 540, 330, "#e8e8f0")
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(50, 4, 46)])


# ---------------------------------------------------------------- P29
def p29():
    h = 620
    g = loc_training_yard(W, h, seed=29, horizon=.42) + dim(h, .4, "#0a0614")
    s, z = shot_close("wren", h, dict(JH, eyes="normal", brow="flat"), DA, side=1)
    g += s + sword(0, 130, 330, 330, "#e8e8f0") + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 700
    g = vgrad(W, h, [(0, "#0e1a2c"), (.6, "#1c2c48"), (1, "#080e1a")]) + rglow(400, 480, 420, "#9ad0ff", .3)
    g += R(0, h * .72, W, h * .28, "#2a3248") + R(0, h * .66, W, h * .1, "#3a4258", op=.7)
    g += hd("lily17", 400, 400, 1.55, dict(eyes="normal", mouth="flat", brow="worried", look=(0, 4)), MO)
    g += phone(400, 650, 130, 180, T(65, 40, "call me", 18, "#fff", font="Arial") + T(65, 62, "after your", 18, "#fff", font="Arial") + T(65, 84, "run?", 18, "#fff", font="Arial"), rot=-4)
    g += R(0, 0, W, h, "none", stroke="#ffffff", sw=14, op=.5) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = loc_training_yard(W, h, seed=31, horizon=.4) + dim(h, .3, "#0a0614")
    s, z = shot_hero("solenne", "solenne", h, dict(eyes="normal", mouth="flat", brow="sharp"), DU, x=250)
    g += s
    g += C(215, 300, 46, "none", stroke="#ff5a5a", sw=4, op=.9) + C(215, 300, 70, "none", stroke="#ff5a5a", sw=2, op=.4)
    g += hud(440, 380, 330, 130, ["JONAH // HUD", "TELL - overhead - 18f"], col="#ff8a7a", size=28)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 40)])


# ---------------------------------------------------------------- P32
def p32():
    h = 620
    g = loc_training_yard(W, h, seed=32) + dim(h, .15, "#0a0614")
    gy = h * .82
    g += F("solenne", "solenne", 180, gy, .55, DU, dict(eyes="normal", mouth="flat", brow="sharp"))
    ghost = F("wren", "wren", 0, gy, .55, DU, JH)
    g += G(ghost, 400, 0, 1, op=.22) + G(ghost, 450, 0, 1, op=.4) + G(ghost, 500, 0, 1)
    g += P(f"M 330 {h * .45} L 520 {h * .45}", stroke="#fff", sw=2, op=.3)
    g += T(560, 90, "11f", 40, "#9ad8ff", font="VT323") + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = loc_training_yard(W, h, seed=33, horizon=.3) + dim(h, .5, "#0a0614")
    lit = _kit.norm_lit(DU)
    sk = _kit.skin_tones("#ecdfe6", lit)
    x, y = 140, 170
    g += _kit.hand(x, y, pose="hold", side=1, s=2.6, ang=-88, col="#ecdfe6", sk=sk, L=lit, arm=400, sleeve="#e8e4ec")
    gx, gy = _kit.hand_grip(x, y, 1, 2.6, -88)
    g += sword(gx - 30, gy, 800, gy - 20) + rglow(780, gy - 20, 60, "#fff", .7)
    g += speed_lines(700, gy, W, h, n=40, r0=120, color="#fff", op=.3, seed=8) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P34
def p34():
    h = 700
    g = loc_training_yard(W, h, seed=34, horizon=.4) + dim(h, .35, "#0a0614")
    s, z = shot_bust("wren", h, dict(JH, eyes="wide"), DU, side=0, s=1.7)
    g += s + sword(0, 560, 410, 520, "#e8e8f0")
    g += E(412, 520, 46, 30, "#fff", op=.55, flt="blur14")
    imp, _ = shot_impact(h, 412, 520)
    g += imp + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P35
def p35():
    h = 400
    g = mood_bg("violet", h, seed=35)
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", glow="#b48cff"), VI)
    return panel(h, g + s + rglow(400, 190, 300, "#b48cff", .3), zone="bottom")


# ---------------------------------------------------------------- P36
def p36():
    h = 640
    g = mood_bg("violet", h, seed=36, texture=False)
    big = hd("solenne", 770, h / 2 - 36, 12, dict(eyes="normal", mouth="flat", brow="flat"), DU)
    g += clipg(0, 0, W, h, big)
    g += C(380, h / 2 - 20, 12, "#b48cff", flt="glow") + C(380, h / 2 - 20, 28, "#b48cff", op=.3, flt="blur6")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = loc_training_yard(W, h, seed=37, horizon=.42) + dim(h, .45, "#0a0614")
    s, z = shot_bust("wren", h, dict(JH, eyes="normal", look=(0, 1)), DA, side=1, s=1.5)
    return panel(h, g + s + vignette(W, h, .55), zone="left", at=[])


# ---------------------------------------------------------------- P38
def p38():
    h = 700
    g = loc_training_yard(W, h, seed=38) + dim(h, .3, "#0a0614")
    s, z = shot_two("iona", "otto", h, dict(eyes="half", mouth="flat", brow="sharp"), dict(eyes="wide", mouth="open", brow="worried"), DU, swap=False)
    g += s + hud(180, 8, 440, 70, ["HOLLOWAY 10 - CALLOWAY 7"], col="#ffe0a0", size=36)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 14, 42), (54, 14, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 600
    g = loc_training_yard(W, h, seed=39, horizon=.3) + dim(h, .5, "#0a0614")
    lit = _kit.norm_lit(DA)
    crushed = G(E(0, 0, 40, 12, "#c88a48", stroke="#5a3410", sw=2.5) + E(-6, -3, 26, 5, "#e8b070", op=.6), 0, 70, 1)
    for i, (dx, dy) in enumerate([(-40, 100), (30, 112), (-12, 126), (52, 90), (-56, 84)]):
        crushed += C(dx, dy, 4, "#c88a48")
    g += _kit.hand(400, 120, pose="fist", side=-1, s=2.8, ang=0, col="#ecdfe6", sk=_kit.skin_tones("#ecdfe6", lit), L=lit, prop_under=crushed, arm=300, sleeve="#e8e4ec")
    g += G(crushed, 400, 330, 1.6)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (58, 3, 36)])


# ---------------------------------------------------------------- P40
def p40():
    h = 680
    g = loc_training_yard(W, h, seed=40) + dim(h, .4, "#0a0614")
    g += hd("wren", 610, 310, .95, dict(JH, eyes="normal", look=(-3, 0)), DU)
    g += R(0, 0, W, h, "#0a0614", op=.0)
    s, z = shot_bust("solenne", h, dict(eyes="normal", mouth="tiny", brow="flat", look=(3, 0)), DU, side=-1, s=1.55)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 34), (56, 3, 36), (4, 22, 34)])


# ---------------------------------------------------------------- P41
def p41():
    h = 700
    g = vgrad(W, h, [(0, "#14101e"), (.6, "#2a2234"), (1, "#0a0810")]) + mist(-100, h * .7, W + 200, 160, n=6, color="#a8a0b8", op=.2, seed=41)
    g += hd("solenne", 285, 450, 1.45, dict(eyes="normal", mouth="flat", brow="sharp", look=(4, 0)), DU)
    g += hd("wren", 515, 450, 1.45, dict(JH, eyes="normal", look=(-4, 0)), DU, flip=True)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 17, 40)])


# ---------------------------------------------------------------- P42
def p42():
    h = 680
    g = loc_training_yard(W, h, seed=42, horizon=.45) + dim(h, .2, "#0a0614")
    s, z = shot_back("solenne", h, rim="#ffd0a0", x=300, s=1.5, cloth="#e8e8f0")
    g += s + F("wren", "wren", 640, h * .8, .38, DU, JH) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P43
def p43():
    h = 500
    g = loc_training_yard(W, h, seed=43, horizon=.4) + dim(h, .5, "#0a0614")
    s, z = shot_bust("solenne", h, dict(eyes="wide", mouth="flat", brow="flat", look=(2, 2)), DA, side=1, s=1.4)
    lit = _kit.norm_lit(DA)
    g += s + _kit.hand(700, h - 40, pose="open", side=1, s=1.6, ang=135, col="#ecdfe6", sk=_kit.skin_tones("#ecdfe6", lit), L=lit, arm=200, sleeve="#e8e4ec")
    return panel(h, g + vignette(W, h, .55), zone="left")


# ---------------------------------------------------------------- P44
def p44():
    h = 420
    g = loc_training_yard(W, h, seed=44, horizon=.4) + R(0, h * .84, W * .6, 8, "#2a1c12") + dim(h, .35, "#0a0614")
    s, z = shot_bust("iona", h, dict(eyes="half", mouth="frown", brow="sharp", look=(4, 1)), DU, side=-1, s=1.25)
    return panel(h, g + s + vignette(W, h, .55), zone="right")


# ---------------------------------------------------------------- P45
def p45():
    h = 720
    g = vgrad(W, h, [(0, "#1a1c2a"), (1, "#080a12")]) + R(0, 0, W, h, "#6a7a8a", op=.1)
    for x in range(0, W, 80):
        g += R(x, 0, 2, h, "#000", op=.25)
    g += R(210, 60, 380, 460, "#2a3040", stroke="#8a90a8", sw=10, rx=6)
    refl = vgrad(380, 460, [(0, "#1a1a30"), (1, "#0a0a18")]) + rglow(190, 230, 200, "#8a5cff", .3)
    refl += hd("wren", 190, 230, 1.3, dict(JH, eyes="normal", glow="#b48cff"), VI)
    plate = ""
    for k, (a, b, c) in enumerate([(-70, 60, 14), (-52, 82, 12), (-30, 98, 10), (30, 98, 10), (52, 82, 12), (70, 60, 14)]):
        pl = f"M {190 + a * 1.3} {230 + b * 1.3} l {c * 1.4} -{c * 1.6} l {c * 1.8} {c * .6} l -{c * 1.2} {c * 1.6} Z"
        plate += P(pl, "#0a0810", stroke="#8a5cff", sw=2, op=.95)
    refl += plate
    g += clipg(210, 60, 380, 460, G(refl, 210, 60))
    g += R(120, 560, 560, 40, "#d8dce8", stroke="#6a6e80", sw=3, rx=10) + R(120, 600, 560, 140, "#9a9eb0")
    lit = _kit.norm_lit(VI)
    sk = _kit.skin_tones("#e9e3ec", lit)
    g += _kit.hand(170, 730, pose="fist", side=1, s=1.8, ang=190, col="#e9e3ec", sk=sk, L=lit, arm=200, sleeve="#1e2433")
    g += _kit.hand(630, 730, pose="fist", side=-1, s=1.8, ang=-190, col="#e9e3ec", sk=sk, L=lit, arm=200, sleeve="#1e2433")
    g += vignette(W, h, .65)
    return panel(h, g, zone="top", at=[(60, 4, 30)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = mood_bg("screen", h, seed=46)
    g += hud(130, 40, 540, 540, ["[ STATUS ]", "NAME   JONAH REED", "LEVEL  49  (CAP)", "KNOTS  46", "UNDERTOW  72%", "NEXT   [ ??? ]", "Condition: [UNREADABLE]"], col="#9ad8ff", size=40)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[])


# ---------------------------------------------------------------- P47
def p47():
    h = 520
    g = mood_bg("screen", h, seed=47)
    g += R(40, 150, 720, 190, "#04101c", op=.85, stroke="#9ad8ff", sw=3) + rglow(400, 245, 420, "#9ad8ff", .2)
    g += T(70, 270, "Condition: ", 70, "#9ad8ff", font="VT323") + T(370, 270, "[UNREADABLE]", 70, "#ff8a7a", font="VT323")
    for i in range(6):
        g += R(380 + i * 52, 230 + (i % 3) * 14, 40, 6, "#04101c", op=.9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P48
def p48():
    h = 600
    g = mood_bg("violet", h, seed=48) + R(0, 0, W, h, "#000", op=.3)
    bx, by, bw, bh = 60, 260, 680, 70
    g += R(bx, by, bw, bh, "#08040f", stroke="#8a5cff", sw=3, rx=8)
    g += R(bx + 5, by + 5, (bw - 10) * .72, bh - 10, "#8a5cff", rx=5) + R(bx + 5, by + 5, (bw - 10) * .72, 18, "#d8c0ff", op=.4, rx=5)
    g += rglow(bx + bw * .72, by + bh / 2, 120, "#b48cff", .35)
    for frac, lab in ((.75, "75% - Knot-voices"), (1.0, "100% - ???")):
        mx = bx + 5 + (bw - 10) * frac
        g += P(f"M {mx} {by - 20} L {mx} {by + bh + 20}", stroke="#ffe0a0" if frac < 1 else "#ff8a7a", sw=3)
        g += T(mx - (230 if frac < 1 else 140), by - 30, lab, 30, "#ffe0a0" if frac < 1 else "#ff8a7a", font="VT323")
    g += T(bx + 5 + (bw - 10) * .72 - 30, by + bh + 56, "72%", 42, "#d8c0ff", font="VT323")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[])


# ---------------------------------------------------------------- P49
def p49():
    h = 680
    g = manor_wall(h) + R(0, 0, W, h, "#000", op=.3) + rglow(400, 330, 520, "#ffd56b", .22)
    g += R(250, 90, 300, 500, "#0e0c14", stroke="#8a90a8", sw=5) + P("M 250 90 Q 400 10 550 90 Z", "#0e0c14", stroke="#8a90a8", sw=5)
    g += shrine(400, 340, 1.55, .5)
    g += R(60, 100, 90, 480, "#14121c", stroke="#6a6e80", sw=3, op=.8) + R(650, 100, 90, 480, "#14121c", stroke="#6a6e80", sw=3, op=.8)
    g += E(400, 650, 150, 18, "#000", op=.5, flt="blur6")
    g += G(back_head("solenne", rim="#ffd56b", cloth="#e8e8f0"), 400, 560, .85)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P50
def p50():
    h = 620
    g = vgrad(W, h, [(0, "#1c1424"), (1, "#0a0810")]) + rglow(400, h * .75, 360, "#ffd56b", .3)
    g += R(40, h * .58, 720, h * .42, "#b8883a", stroke="#4a3010", sw=6) + R(70, h * .63, 660, h * .33, "#8a6224", op=.6)
    g += P(f"M 400 {h * .6} L 450 {h * .68} L 440 {h * .82} L 500 {h * .92} L 300 {h * .92} L 360 {h * .82} L 350 {h * .68} Z", "#ffe0a0", stroke="#4a3010", sw=3, op=.45)
    s, z = shot_hand(h, "open", x=370, y=h * .06, s=3.0, ang=6, skin="#ecdfe6", lit=GO)
    g += s + particles(0, h * .4, W, h * .3, n=14, color="#ffe0a0", rmax=2.2, seed=50) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 700
    g = mood_bg("violet", h, seed=51) + R(0, 0, W, h, "#000", op=.3)
    g += R(430, h * .72, 400, h * .3, "#b8883a", stroke="#4a3010", sw=6) + rglow(600, h * .78, 220, "#ffd56b", .3)
    s, z = shot_bust("solenne", h, dict(eyes="closed", mouth="flat", brow="soft"), VI, side=-1, s=1.45)
    g += s
    lit = _kit.norm_lit(VI)
    g += _kit.hand(590, h + 10, pose="open", side=-1, s=1.9, ang=170, col="#ecdfe6", sk=_kit.skin_tones("#ecdfe6", lit), L=lit, arm=200, sleeve="#e8e4ec")
    g += ribbon([(600, h * .74), (680, h * .55), (560, h * .38), (640, h * .2), (560, h * .06)], w=26)
    g += particles(0, 0, W, h, n=26, color="#d8c0ff", rmax=2.4, seed=51) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 44)])


# ---------------------------------------------------------------- P52
def p52():
    h = 760
    Lp = vgrad(400, h, [(0, "#3a3e54"), (1, "#1c1e2c")]) + R(0, h * .62, 400, h * .38, "#e8eaf2", stroke="#7a7e90", sw=2) + R(40, h * .5, 300, 90, "#f4f5fa", stroke="#7a7e90", sw=2, rx=30)
    Lp += hd("solenne", 190, h * .56, 1.15, dict(eyes="closed", mouth="flat", brow="soft"), CO, rot=-8, body=False)
    Lp += R(0, h * .72, 400, h * .28, "#d4d7e2", op=.95) + R(0, h * .72, 400, 4, "#7a7e90") + rglow(200, 300, 300, "#bfe6ff", .15)
    Rp = vgrad(400, h, [(0, "#0a0814"), (1, "#14101e")]) + R(40, 90, 320, 420, "#0a0612", stroke="#2a2438", sw=8)
    Rp += rglow(200, 300, 260, "#8a5cff", .45) + R(176, 90, 48, 420, "#d8c0ff", op=.5, flt="blur14") + R(190, 90, 20, 420, "#fff", op=.5)
    Rp += P("M 200 4 L 200 90", stroke="#8a5cff", sw=4)
    Rp += R(20, 500, 360, 20, "#2a2438") + R(0, 520, 400, 240, "#0e0a16")
    Rp += hd("wren", 200, 640, 1.0, dict(JH, eyes="normal", glow="#b48cff", look=(0, -3)), VI)
    g = clipg(0, 0, 398, h, Lp) + G(clipg(0, 0, 400, h, Rp), 402, 0) + R(398, 0, 6, h, "#000")
    return panel(h, g, zone="top", at=[(4, 3, 40), (54, 3, 40)])
