"""Chapter 20: Beyond The Pale, Again. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
import random
from figures import prop
from cast.tomorrow import capsize as _capsize

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
BRASS = "#c8963c"
TIRED = dict(JH, eyes="half", brow="soft")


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


def crowd(places, col="#150e1c", hh=300):
    return repeat(human_silhouette(hh, col), places)


def ward(h, seed=1, horizon=.62, fire=False):
    return loc_outer_ward(W, h, seed=seed, horizon=horizon, fire=fire)


def crater(h, seed=1, horizon=.55, glow=.35, rainy=True):
    """Outer Ward crater at dawn: ruins, pale dawn glow, silt floor, drifting mist and black rain."""
    hy = h * horizon
    g = ward(h, seed, horizon, False)
    g += R(0, 0, W, h, "#c07a6a", op=.10) + rglow(W * .5, hy - 20, 460, "#ffb88a", glow)
    g += silt_ground(W, h, int(hy + 50), seed=seed + 3)
    g += mist(-40, hy + 10, W + 80, 130, n=5, color="#9a8aa8", op=.22, seed=seed, rmin=60, rmax=150)
    if rainy:
        g += rain(W, h, n=int(h * .16), color="#9aa8c8", op=.25, seed=seed)
    return g


def ground_bg(h, seed=1, glow=.3):
    """Close silt ground with dawn glow for tight shots."""
    g = vgrad(W, h, [(0, "#1a1426"), (.6, "#3a2a3a"), (1, "#0a0710")]) + rglow(W * .6, h * .3, 420, "#ffb88a", glow)
    g += silt_ground(W, h, int(h * .62), seed=seed)
    return g + rain(W, h, n=int(h * .1), color="#9aa8c8", op=.22, seed=seed)


def vigils(places, lit=DA):
    return repeat(F("x_vigil", "x_vigil", 0, 0, 1, lit), places)


def holdhand(h, pose, x, y, s, ang, kind, lit=None, glove=False, side=1):
    from cast import kit
    L = kit.norm_lit(lit)
    sk = kit.skin_tones("#e9e3ec", L)
    gx, gy = kit.hand_grip(x, y, side, s, ang, pose)
    p = prop(kind, gx, gy, s * 1.4, rot=ang + 180) if kind else ""
    return clipg(0, 0, W, h, p + kit.hand(x, y, pose=pose, side=side, s=s, ang=ang, col="#e9e3ec", sk=sk, L=L, glove=glove, arm=1600 / s, sleeve="#262a3a"))


def lay_jonah(x, y, s, lit=DA, expr=None, rot=78):
    """Jonah collapsed on his side: head and shoulders rotated onto the ground."""
    return hd("wren", x, y, s, expr or dict(JH, eyes="closed", brow="soft", cracks=False), lit, rot=rot)


# ---------------------------------------------------------------- P1
def p1():
    h = 540
    hy = h * .55
    g = crater(h, 1, .55, .4)
    g += G(reuse("cap20", (), lambda: _capsize(1)), 400, hy + 60, .17, op=.55)
    g += mist(60, hy - 90, 680, 200, n=7, color="#bba8c0", op=.45, seed=5, rmin=70, rmax=170)
    g += rain(W, h, n=140, color="#c0c8e0", op=.35, seed=9) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 36), (58, 70, 36)])


# ---------------------------------------------------------------- P2
def p2():
    h = 640
    g = ground_bg(h, 2, .35)
    g += mud_splash(400, h * .78, 300, seed=3)
    for i, (x, y, r) in enumerate(((120, 520, 24), (640, 560, 30), (700, 470, 18), (210, 600, 20))):
        g += P(f"M {x} {y} l {r} -{r * .5:.0f} l {r * .5:.0f} {r:.0f} l -{r * 1.1:.0f} {r * .3:.0f} Z", "#e9e6ee", stroke="#2a2030", sw=2, op=.9)
    g += shadow(380, h * .78, 250, .6) + lay_jonah(380, h * .52, 1.6, FI, dict(JH, eyes="closed", brow="soft", sludge=True))
    g += particles(0, 0, W, h, n=30, color="#ffb35a", rmax=2.2, seed=7) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=None)


# ---------------------------------------------------------------- P3
def p3():
    h = 600
    g = mood_bg("dusk", h, 3) + rglow(400, h * .5, 380, "#8a6aff", .25)
    rnd = random.Random(3)
    for _ in range(9):
        x, y = rnd.uniform(60, 740), rnd.uniform(60, h - 60)
        g += P(f"M {x:.0f} {y:.0f} l {rnd.uniform(-60, 60):.0f} {rnd.uniform(-30, 30):.0f} l {rnd.uniform(-60, 60):.0f} {rnd.uniform(-30, 30):.0f}", stroke="#b8a8ff", sw=1.5, op=.4)
    g += R(0, int(h * .45), W, 3, "#b8a8ff", op=.3) + R(0, int(h * .62), W, 2, "#b8a8ff", op=.2) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 480
    g = ground_bg(h, 4, .3)
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", brow="soft", mouth="tiny"), DA)
    return panel(h, g + s + vignette(W, h, .55), zone="bottom")


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    hy = h * .52
    g = crater(h, 5, .52, .4)
    g += vigils([(70 + i * 82, hy + 80 + (i % 2) * 18, .34 + (i % 2) * .03, i % 2 == 0) for i in range(10)])
    g += shadow(400, h * .93, 90) + F("solenne", "solenne", 400, h * .94, .7, DA, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 36), (60, 3, 36)])


# ---------------------------------------------------------------- P6
def p6():
    h = 700
    g = crater(h, 6, .5, .45)
    g += shadow(260, h * .9, 130) + F("solenne", "solenne", 260, h * .92, .68, DA, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += dim(h, .08) + vignette(W, h, .55)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P7
def p7():
    h = 560
    g = ground_bg(h, 7, .3)
    g += holdhand(h, "hold", 420, 90, 3.4, 8, "rapier", DA)
    g += R(0, 0, W, h, "#000", op=.05) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P8
def p8():
    h = 600
    g = crater(h, 8, .5, .4)
    s, z = shot_close("solenne", h, dict(eyes="wide", mouth="tiny", brow="worried"), DA, side=-1)
    g += s
    from cast import kit
    L = kit.norm_lit(DA)
    g += kit.hand(640, 400, pose="open", side=1, s=2.2, ang=160, col="#e9e3ec", sk=kit.skin_tones("#e9e3ec", L), L=L, arm=300, sleeve="#e8e4ec")
    return panel(h, g + vignette(W, h, .55), zone="right", at=[(52, 6, 44), (52, 18, 44)])


# ---------------------------------------------------------------- P9
def p9():
    h = 620
    g = vgrad(W, h, [(0, "#d8a080"), (.4, "#6a4a5a"), (1, "#1a1226")]) + mist(0, h * .5, W, 200, n=5, color="#9a8aa8", op=.25, seed=9)
    g += R(0, h * .72, W, h, "#0a0710", op=.8)
    s, z = shot_close("wren", h, dict(JH, eyes="half", brow="soft", mouth="tiny"), DA, side=1, tilt=-10)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(6, 8, 40)])


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = crater(h, 10, .5, .45)
    s, z = shot_bust("solenne", h, dict(eyes="wide", mouth="tiny", brow="worried", welling=True), DA, side=-1, s=1.7)
    return panel(h, g + s + vignette(W, h, .55), zone="right")


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = crater(h, 11, .5, .35) + dim(h, .2)
    s, z = shot_two("june", "x_vigil", h, dict(eyes="pin", mouth="open", brow="angry", tears=True), dict(eyes="normal", mouth="grit"), DA, swap=False)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P12
def p12():
    h = 680
    g = crater(h, 12, .5, .35)
    g += repeat(F("x_auditor", "x_auditor", 0, 0, 1, DA), [(110, h * .62, .42), (230, h * .64, .46), (570, h * .64, .46), (690, h * .62, .42, True)])
    g += shadow(400, h * .94, 100) + F("hask", "hask", 400, h * .95, .72, DA, dict(eyes="normal", mouth="flat"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 3, 30)])


# ---------------------------------------------------------------- P13
def p13():
    h = 560
    g = crater(h, 13, .52, .5)
    g += R(0, 0, W, h, "#0a0614", op=.15)
    s, z = shot_bust("hask", h, dict(eyes="half", mouth="flat", brow="sharp"), DA, side=-1, s=1.5)
    return panel(h, g + s + vignette(W, h, .5), zone="right")


# ---------------------------------------------------------------- P14
def p14():
    h = 680
    g = crater(h, 14, .5, .35)
    g += shadow(230, h * .93, 100) + F("iona", "iona", 230, h * .94, .72, DA, dict(eyes="half", mouth="flat", brow="sharp"))
    g += shadow(610, h * .9, 60) + F("x_vigil", "x_vigil", 610, h * .91, .5, DA, flip=True)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(30, 4, 30), (52, 4, 42)])


def emitter(x, y, s=1, glow="#e8e0ff", h=380, on=True):
    """Brass Pale emitter pylon, base at (x, y)."""
    g = P("M -34 0 L -20 -%d L 20 -%d L 34 0 Z" % (h, h), "#8a6a2c", stroke="#2a1a08", sw=3)
    g += P("M -10 0 L -6 -%d L 6 -%d L 10 0 Z" % (h, h), "#d8b060", op=.55)
    for k in range(1, 7):
        g += R(-30 + k * 2.2, -h * k / 7, 60 - k * 4.4, 8, "#5a4018", stroke="#2a1a08", sw=1.5)
    g += R(-26, -h - 22, 52, 24, "#b8863a", stroke="#2a1a08", sw=2.5)
    if on:
        g += C(0, -h - 40, 18, glow, op=.95) + C(0, -h - 40, 50, glow, op=.4, flt="blur14")
    g += R(-44, -8, 88, 16, "#3a2810", stroke="#1a1008", sw=2)
    return G(g, x, y, s)


def pale_wall(x0, x1, ytop, ybase, op=.6):
    """Curtain of white light standing on the ground."""
    cid = uid("pw")
    g = f'<defs><linearGradient id="{cid}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="{op}"/><stop offset="1" stop-color="#cfc4ff" stop-opacity="0"/></linearGradient></defs>'
    g += f'<rect x="{x0}" y="{ytop}" width="{x1 - x0}" height="{ybase - ytop}" fill="url(#{cid})"/>'
    for i in range(10):
        xx = x0 + (x1 - x0) * (i + .5) / 10
        g += R(xx - 3, ytop + (ybase - ytop) * .3, 6, (ybase - ytop) * .7, "#fff", op=.18, flt="blur6")
    return g


# ---------------------------------------------------------------- P15
def p15():
    h = 500
    g = ground_bg(h, 15, .3)
    s, z = shot_eyes("iona", h, dict(eyes="half", mouth="flat", brow="sharp"), DA)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P16
def p16():
    h = 620
    g = vgrad(W, h, [(0, "#1a1226"), (.5, "#3a2a3a"), (1, "#0a0710")]) + rglow(400, 230, 380, "#ffd56b", .45)
    for r in (150, 105):
        g += E(400, 170, r, r * .38, "none", stroke="#ffd56b", sw=3, op=.6)
    g += R(260, 60, 280, 190, "#ffe9a8", op=.10, stroke="#ffd56b", sw=3)
    from cast import kit
    L = kit.norm_lit(DA)
    g += kit.hand(400, 330, pose="open", side=1, s=3.4, ang=180, col="#201c26", sk=kit.skin_tones("#201c26", L), L=L, glove=True, arm=400, sleeve="#2a2430")
    g += vignette(W, h, .55)
    return panel(h, g, zone="split", at=[None])


# ---------------------------------------------------------------- P17
def p17():
    h = 520
    g = rglow(400, 200, 400, "#ffd56b", .25) + ground_bg(h, 17, .1)
    g = ground_bg(h, 17, .1) + rglow(620, 90, 330, "#ffd56b", .3)
    s, z = shot_bust("iona", h, dict(eyes="half", mouth="flat", brow="sharp"), GO, side=-1, s=1.6)
    return panel(h, g + s + vignette(W, h, .55), zone="right")


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = crater(h, 18, .5, .3) + dim(h, .15)
    g += vigils([(120, h * .62, .4), (690, h * .64, .44, True)])
    s, z = shot_close("dorian", h, dict(eyes="dead", mouth="tiny", brow="soft", hl=False), DA, side=0, tilt=72)
    g += s.replace("", "") + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (52, 82, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 560
    g = crater(h, 19, .5, .45)
    g += vigils([(50, h * .75, .42), (130, h * .72, .4), (680, h * .74, .42, True), (760, h * .76, .44, True)])
    g += shadow(400, h * .9, 70) + F("iona", "iona", 400, h * .91, .5, DA, dict(eyes="half", mouth="flat", brow="sharp"))
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P20
def p20():
    h = 760
    g = crater(h, 20, .45, .5)
    g += shadow(400, h * .93, 150) + lay_jonah(400, h * .95, 1.0, DA)
    s, z = shot_hero("iona", "iona", h, dict(eyes="half", mouth="flat", brow="sharp"), DA, x=400)
    g = g + s + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(66, 8, 28)])


# ---------------------------------------------------------------- P21
def p21():
    h = 640
    g = ground_bg(h, 21, .1) + rglow(400, 210, 300, "#ffd27a", .5)
    g += G(prop("glaive", 0, 0), 400, 760, 1.5)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P22
def p22():
    h = 760
    g = mood_bg("violet", h, 22)
    s, z = shot_close("iona", h, dict(eyes="half", mouth="grit", brow="sharp", welling=True), VI, side=0)
    g += s

    def inset(x, y, w, hh, rot, body):
        return G(R(0, 0, w, hh, "#e8e0cc", stroke="#2a2030", sw=4) + body, x, y, 1, rot=rot)
    g += inset(30, 40, 240, 90, -4, T(12, 36, "Acceptable losses: 300", 24, "#2a2030") + P("M 12 60 L 220 60", stroke="#8a7a60", sw=2))
    g += inset(540, 60, 230, 90, 5, P("M 14 56 q 30 -34 50 0 t 60 0 t 60 -4", stroke="#2a2030", sw=3) + T(12, 22, "CALLOWAY, WREN", 20, "#7a1a1a"))
    g += clipg(40, 560, 230, 170, repeat(F("x_vigil", "x_vigil", 0, 0, 1, VI), [(130, 760, .2)]) + rglow(130, 640, 100, "#a673ff", .4))
    g += R(40, 560, 230, 170, "none", stroke="#e8e0ff", sw=4) + R(540, 560, 220, 170, "#10081c", stroke="#e8e0ff", sw=4)
    g += G(hush("#a673ff", False), 650, 590, .16) 
    g += vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(30, 10, 40), (30, 10, 40)][:0] or None)


# ---------------------------------------------------------------- P23
def p23():
    h = 700
    g = ground_bg(h, 23, .25) + R(0, 0, W, h, "#000", op=.1)
    g += lay_jonah(400, h * .86, .9, DA, dict(JH, eyes="half", brow="soft"), ) if False else ""
    g += shadow(400, h * .92, 150) + lay_jonah(400, h * .84, 1.0, DA, dict(JH, eyes="half", brow="worried"))
    g += G(prop("glaive", 0, 0), 330, 360, 1.0, rot=90) if False else ""
    g += P("M 200 120 L 330 150 L 600 190", stroke="#2a2a30", sw=10) + P("M 200 120 L 330 150", stroke="#55555f", sw=3)
    g += speed_lines(450, 330, W, h, n=40, r0=120, color="#ffffff", op=.25, seed=3)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(60, 12, 32)])


# ---------------------------------------------------------------- P24
def p24():
    h = 620
    hy = h * .62
    g = ward(h, 24, .62) + R(0, 0, W, h, "#d08a6a", op=.12) + rglow(400, hy - 30, 520, "#ffcf9a", .55)
    g += silt_ground(W, h, int(hy + 40), seed=24)
    g += pale_wall(0, W, 90, int(hy + 40), .55)
    for x, s in ((90, .5), (270, .45), (520, .42), (720, .5)):
        g += emitter(x, hy + 55 + (x % 3) * 10, s)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 44), None])


# ---------------------------------------------------------------- P25
def p25():
    h = 700
    g = ground_bg(h, 25, .4) + pale_wall(0, W, 120, 480, .35)
    g += emitter(560, 640, 1.5, h=300)
    from cast import kit
    L = kit.norm_lit(DA)
    g += kit.hand(449, 345, pose="fist", side=1, s=2.4, ang=-90, col=BRASS, sk=kit.skin_tones(BRASS, L), L=L, glove=True, arm=62, sleeve=None)
    g += shadow(200, h * .95, 90) + F("iona", "iona", 200, h * .96, .55, DA, dict(eyes="half", mouth="grit", brow="angry"))
    g += speed_lines(449, 400, W, h, n=36, r0=160, color="#fff", op=.25, seed=5) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P26
def p26():
    h = 520
    g = loc_spill(W, h, 26, .55) + pale_wall(0, 250, 40, int(h * .7), .6) + pale_wall(550, W, 40, int(h * .7), .6)
    g += emitter(125, h * .78, .6) + emitter(675, h * .78, .6)
    g += R(250, 0, 300, h, "#8a5cff", op=.08)
    return panel(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P27
def p27():
    h = 720
    g = loc_spill(W, h, 27, .55) + R(0, 0, W, h, "#d08a6a", op=.12)
    g += pale_wall(0, 190, 40, int(h * .75), .6) + pale_wall(610, W, 40, int(h * .75), .6)
    s, z = shot_two("iona", "wren", h, dict(eyes="half", mouth="flat", brow="sharp"), dict(JH, eyes="half", brow="soft"), DA, swap=True)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 36)])


# ---------------------------------------------------------------- P28
def p28():
    h = 600
    g = loc_spill(W, h, 28, .6) + R(0, 0, W, h, "#d08a6a", op=.14) + rglow(560, 200, 340, "#ffcf9a", .4)
    s, z = shot_close("iona", h, dict(eyes="half", mouth="frown", brow="soft"), DA, side=1, tilt=-4)
    return panel(h, g + s + vignette(W, h, .55), zone="left", at=[(4, 8, 40)])


def spill_dawn(h, seed=1, hz=.6):
    return loc_spill(W, h, seed, hz) + R(0, 0, W, h, "#d08a6a", op=.14) + rglow(560, h * .3, 380, "#ffcf9a", .35)


# ---------------------------------------------------------------- P29
def p29():
    h = 600
    g = spill_dawn(h, 29)
    s, z = shot_bust("wren", h, dict(JH, eyes="half", brow="worried", mouth="tiny"), DA, side=-1, s=1.55)
    return panel(h, g + s + vignette(W, h, .5), zone="right", at=[(52, 6, 42), (52, 40, 42)])


# ---------------------------------------------------------------- P30
def p30():
    h = 620
    g = spill_dawn(h, 30) + dim(h, .1)
    s, z = shot_two("june", "wren", h, dict(eyes="pin", mouth="sob", brow="worried", tears=True), dict(JH, eyes="half", brow="worried"), DA, swap=False)
    g += s + speed_lines(250, h * .5, W, h, n=40, r0=240, color="#fff", op=.18, seed=30) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 4, 34), (4, 8, 30)])


# ---------------------------------------------------------------- P31
def p31():
    h = 600
    g = vgrad(W, h, [(0, "#14183a"), (.5, "#2a2250"), (1, "#05060f")]) + rglow(400, 260, 320, "#8a8aff", .25)
    from cast import kit
    L = kit.norm_lit(DA)
    g += G(prop("notebook", 0, 0), 420, 330, 4.2, rot=-8)
    g += kit.hand(330, 290, pose="hold", side=1, s=3.4, ang=-80, col="#e9e3ec", sk=kit.skin_tones("#e9e3ec", L), L=L, arm=320, sleeve="#1e2433")
    g += particles(0, 0, W, h, n=18, color="#ffb35a", rmax=2, seed=31) + vignette(W, h, .55)
    return panel(h, g, zone="bottom", at=[(8, 62, 40), (8, 62, 40)][:0] or None)


# ---------------------------------------------------------------- P32
def p32():
    h = 600
    g = spill_dawn(h, 32)
    s, z = shot_bust("june", h, dict(eyes="wide", mouth="tiny", brow="worried", welling=True), DA, side=1, s=1.5)
    g += s + G(prop("notebook", 0, 0), 560, h - 40, 2.4, rot=-10)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 8, 40)])


# ---------------------------------------------------------------- P33
def p33():
    h = 600
    g = spill_dawn(h, 33)
    s, z = shot_close("wren", h, dict(JH, eyes="half", brow="soft", mouth="smile"), DA, side=-1)
    return panel(h, g + s + vignette(W, h, .55), zone="right", at=[(52, 10, 42), (52, 40, 42)])


# ---------------------------------------------------------------- P34
def p34():
    h = 600
    g = spill_dawn(h, 34)
    s, z = shot_bust("wren", h, dict(JH, eyes="normal", brow="soft", mouth="tiny"), DA, side=-1, s=1.4)
    g += s + G(crumb(1, False, "happy"), 400, h - 255 * 1.4 + 150, 1.7)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P35
def p35():
    h = 560
    g = spill_dawn(h, 35)
    s, z = shot_close("june", h, dict(eyes="closed", mouth="sob", brow="worried", tears=True), DA, side=1)
    return panel(h, g + s + vignette(W, h, .55), zone="left", at=[(4, 10, 40)])


# ---------------------------------------------------------------- P36
def p36():
    h = 700
    g = loc_spill(W, h, 36, .55) + R(0, 0, W, h, "#d08a6a", op=.12)
    g += pale_wall(0, 190, 40, int(h * .6), .6) + pale_wall(610, W, 40, int(h * .6), .6) + emitter(100, h * .62, .5)
    g += shadow(400, h * .8, 100) + F("solenne", "solenne", 400, h * .82, .55, DA, dict(eyes="normal", mouth="flat", brow="worried"))
    s, z = shot_back("wren", h, DA["rim"], x=180, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P37
def p37():
    h = 460
    g = spill_dawn(h, 37)
    gy = h * .9
    g += shadow(230, gy, 80) + F("wren", "wren", 230, gy, .42, DA, dict(JH, eyes="half", brow="soft"))
    g += shadow(570, gy, 80) + F("solenne", "solenne", 570, gy, .42, DA, dict(eyes="normal", mouth="flat", brow="worried"), flip=True)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(34, 6, 32)])


# ---------------------------------------------------------------- P38
def p38():
    h = 700
    g = spill_dawn(h, 38) + pale_wall(560, W, 40, int(h * .66), .5)
    s, z = shot_hero("solenne", "solenne", h, dict(eyes="half", mouth="flat", brow="soft"), DA, x=250)
    return panel(h, g + s + vignette(W, h, .5), zone="right")


# ---------------------------------------------------------------- P39
def p39():
    h = 560
    g = spill_dawn(h, 39)
    s, z = shot_bust("solenne", h, dict(eyes="normal", mouth="tiny", brow="worried", look=(4, 0)), DA, side=-1, s=1.6)
    return panel(h, g + s + vignette(W, h, .5), zone="right", at=[(52, 10, 42), (52, 36, 42)])


# ---------------------------------------------------------------- P40
def p40():
    h = 680
    g = mood_bg("violet", h, 40) + loc_spill(W, h, 40, .5)[:0]
    g = loc_spill(W, h, 40, .5) + R(0, 0, W, h, "#6a3aff", op=.12)
    s, z = shot_back("wren", h, VIOL["rim"], x=400, s=1.5)
    g += s + R(0, 0, 110, h, "#fff", op=.55, flt="blur30") + pale_wall(0, 140, 0, h, .9)
    g += speed_lines(60, h * .5, W, h, n=36, r0=200, color="#fff", op=.2, seed=40) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 4, 40)])


# ---------------------------------------------------------------- P41
def p41():
    h = 680
    g = crater(h, 41, .5, .3) + pale_wall(560, W, 40, int(h * .55), .45)
    g += repeat(F("x_auditor", "x_auditor", 0, 0, 1, DA), [(90, h * .66, .4), (200, h * .68, .44)])
    g += shadow(280, h * .93, 90) + F("hask", "hask", 280, h * .94, .62, DA, dict(eyes="normal", mouth="flat"))
    g += shadow(600, h * .93, 90) + F("iona", "iona", 600, h * .94, .66, DA, dict(eyes="half", mouth="smirk", brow="sharp"), flip=True)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 40), (56, 3, 40)])


# ---------------------------------------------------------------- P42
def p42():
    h = 640
    g = loc_lanthorn(W, h, 42) + R(0, 0, W, h, "#d08a6a", op=.12) + rglow(300, h * .3, 360, "#ffd56b", .3)
    g += R(0, h * .86, W, h, "#2a2630") + R(0, h * .84, W, 8, "#d8d8e0") + R(0, h * .76, W, 5, "#b8b8c4", op=.8)
    for x in range(30, W, 60):
        g += R(x, h * .76, 8, h * .1, "#c0c0cc", op=.85)
    s, z = shot_bust("severin", h + 120, dict(eyes="half", mouth="flat", brow="sharp", glow="#ffd56b"), GO, side=1, s=1.4)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(4, 6, 40)])


# ---------------------------------------------------------------- P43
def p43():
    h = 640
    g = loc_crown_chamber(W, h, 43)
    g += R(40, 40, 290, 150, "#fff3c8", op=.92, stroke="#d8a830", sw=4) + rglow(185, 115, 220, "#ffd56b", .25)
    g += T(60, 90, "Strand opened the Pale.", 22, "#4a3208") + T(60, 124, "The Calamity escaped.", 22, "#4a3208")
    s, z = shot_bust("severin", h, dict(eyes="half", mouth="smirk", brow="flat", glow="#ffd56b"), GO, side=1, s=1.5)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(4, 38, 40), (4, 56, 40), (56, 38, 36), (4, 74, 44)])


def gold_win(x, y, w, hh, rot=0, op=.85):
    return G(R(0, 0, w, hh, "#ffe9a8", op=op * .35, stroke="#ffd56b", sw=3) + R(10, 12, w - 20, 6, "#ffd56b", op=.7) + R(10, 30, w - 40, 5, "#ffd56b", op=.5) + R(10, 46, w - 30, 5, "#ffd56b", op=.5) + rglow(w / 2, hh / 2, w * .8, "#ffd56b", .2), x, y, 1, rot=rot)


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = loc_lanthorn(W, h, 44) + R(0, 0, W, h, "#1a1226", op=.55)
    for x, y, w, hh, r in ((40, 250, 200, 110, -5), (560, 230, 210, 120, 4), (250, 330, 170, 100, 2), (610, 380, 170, 100, -3), (30, 420, 150, 90, 5)):
        g += gold_win(x, y, w, hh, r, .8)
    g += rglow(400, 200, 400, "#ffd56b", .15) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(8, 4, 60)])


# ---------------------------------------------------------------- P45
def p45():
    h = 600
    g = loc_lanthorn_street(W, h, 45) + R(0, 0, W, h, "#10081c", op=.4)
    g += gold_win(250, 40, 300, 160, 0, .8) + rglow(400, 120, 420, "#ffd56b", .25)
    g += crowd([(60 + i * 62, h * .88 + (i % 3) * 14, .55 - (i % 3) * .05) for i in range(13)], "#0c0814", 300)
    g += repeat(F("x_citizen_m", "x_citizen_m", 0, 0, 1, GO), [(200, h * .93, .4), (590, h * .94, .42, True)])
    return panel(h, g + vignette(W, h, .55), zone="bottom")


# ---------------------------------------------------------------- P46
def p46():
    h = 700
    g = loc_corridor(W, h, 46) + R(0, 0, W, h, "#08040f", op=.5) + gold_win(280, 30, 240, 120, 0, .8)
    hh = lambda k, x, y, s, e, fl=False: hd(k, x, y, s, e, GO, flip=fl)
    g += hh("fennick", 410, h * .56, .7, dict(eyes="wide", mouth="tiny", brow="worried"))
    g += hh("x_child", 560, h * .6, .6, dict(eyes="wide", mouth="tiny", brow="worried"), True) + hh("x_child", 250, h * .6, .6, dict(eyes="wide", mouth="tiny", brow="worried"))
    g += hh("mags", 640, h * .74, 1.0, dict(eyes="half", mouth="frown", brow="worried"), True)
    g += hh("otto", 170, h * .74, 1.1, dict(eyes="wide", mouth="tiny", brow="worried", welling=True))
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 30), (58, 3, 38)])


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = loc_corridor(W, h, 47) + R(0, 0, W, h, "#08040f", op=.55) + rglow(500, 100, 300, "#ffd56b", .2)
    s, z = shot_close("otto", h, dict(eyes="normal", mouth="grit", brow="angry", tears=True), GO, side=1)
    return panel(h, g + s + vignette(W, h, .55), zone="left", at=[(4, 10, 40)])


# ---------------------------------------------------------------- P48
def p48():
    h = 680
    g = spill_dawn(h, 48, .55)
    g += R(540, 100, 90, h * .75, "#2a2030", stroke="#10081c", sw=3) + R(530, 90, 110, 24, "#3a2a40")
    g += mist(0, h * .6, W, 160, n=4, color="#9a8aa8", op=.2, seed=48)
    g += shadow(330, h * .84, 190, .6) + lay_jonah(330, h * .7, 1.3, DA, dict(JH, eyes="closed", brow="soft"), rot=-14)
    g += G(crumb(1, False, "sleepy"), 330, h * .98, 1.4)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P49
def p49():
    h = 560
    g = mood_bg("violet", h, 49) + R(0, 0, W, h, "#000", op=.35)
    rnd = random.Random(49)
    for i in range(7):
        a = rnd.uniform(0, 6.28)
        g += C(400 + 170 * math.cos(a), 280 + 90 * math.sin(a), rnd.uniform(14, 24), "#8a5cff", op=.55, flt="blur6")
    g += C(400, 280, 120, "#fff0b0", op=.5, flt="blur30") + C(400, 280, 62, "#fffbe8", stroke="#ffd56b", sw=4) + C(400, 280, 36, "#ffffff")
    g += P("M 400 280 q -90 -60 -190 -50 M 400 280 q 90 -50 190 -60 M 400 280 q 20 90 -10 190", stroke="#ffd56b", sw=2.5, op=.6)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def sepia_veil(h, op=.35):
    return R(0, 0, W, h, "#6a4a22", op=op)


# ---------------------------------------------------------------- P50
def p50():
    h = 700
    g = loc_crown_chamber(W, h, 50) + sepia_veil(h, .45)
    SE = GO
    els = ["x_elder", "cassius", "x_elder", "x_elder", "x_elder", "x_elder"]
    pos = [(110, 300), (225, 250), (330, 225), (470, 225), (575, 250), (690, 300)]
    for k, (x, y) in zip(els, pos):
        g += hd(k, x, y, .55, dict(eyes="half", mouth="flat"), SE, flip=x > 400)
    g += hd("severin", 400, 215, .62, dict(eyes="half", mouth="flat", brow="sharp"), SE)
    g += E(400, 470, 330, 120, "#d8d8e0", stroke="#8a8a98", sw=5) + E(400, 470, 250, 85, "none", stroke="#d8a830", sw=4, op=.9)
    for a in range(0, 360, 45):
        g += P(f"M 400 470 L {400 + 250 * math.cos(math.radians(a)):.0f} {470 + 85 * math.sin(math.radians(a)):.0f}", stroke="#d8a830", sw=2.5, op=.7)
    g += sepia_veil(h, .22) + vignette(W, h, .6)
    return panel(h, g, zone="split", at=[(4, 3, 40), (4, 78, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 520
    g = loc_crown_chamber(W, h, 51) + sepia_veil(h, .5)
    s, z = shot_bust("cassius", h, dict(eyes="normal", mouth="frown", brow="worried"), GO, side=-1, s=1.6)
    return panel(h, g + s + vignette(W, h, .6), zone="right")


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = loc_crown_chamber(W, h, 52) + sepia_veil(h, .45)
    s, z = shot_close("severin", h, dict(eyes="half", mouth="flat", brow="flat"), GO, side=1)
    return panel(h, g + s + vignette(W, h, .6), zone="left", at=[(4, 8, 44), (4, 48, 44)])


# ---------------------------------------------------------------- P53
def p53():
    h = 440
    g = vgrad(W, h, [(0, "#2a2016"), (1, "#10080a")]) + E(400, h * .9, 400, 120, "#d8d8e0", op=.5, stroke="#d8a830", sw=4)
    from cast import kit
    L = kit.norm_lit(GO)
    g += kit.hand(400, 130, pose="fist", side=1, s=3.0, ang=180, col="#d8c0a8", sk=kit.skin_tones("#d8c0a8", L), L=L, arm=400, sleeve="#5a5048")
    g += rglow(400, h * .9, 260, "#ffd56b", .3) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P54
def p54():
    h = 700
    g = vgrad(W, h, [(0, "#3a2a14"), (.6, "#6a4a22"), (1, "#1a1008")]) + rglow(400, h * .4, 420, "#ffd56b", .3)
    g += R(0, h * .72, W, h, "#2a1a0c") + R(60, h * .66, 680, 24, "#8a6a30", stroke="#2a1a08", sw=3)
    s, z = shot_bust("cassius", h, dict(eyes="dead", mouth="flat", brow="flat", hl=False), GO, side=0, s=1.55)
    g += s
    g += P("M 400 560 C 480 470 470 380 560 300 S 700 140 760 40", stroke="#a673ff", sw=7, op=.9, flt="glow") + P("M 400 560 C 480 470 470 380 560 300 S 700 140 760 40", stroke="#ffd56b", sw=2.5)
    g += sepia_veil(h, .12) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P55
def p55():
    h = 600
    g = spill_dawn(h, 55)
    g += R(560, 0, 140, h, "#2a2030", stroke="#10081c", sw=3)
    s, z = shot_close("wren", h, dict(JH, eyes="wide", brow="worried", mouth="open", sweat=True), DA, side=-1)
    g += s + G(crumb(1, False, "curious"), 560, h * .93, 1.6)
    return panel(h, g + vignette(W, h, .55), zone="right", at=[(52, 6, 44), (52, 30, 44)])


# ---------------------------------------------------------------- P56
def p56():
    h = 480
    g = ground_bg(h, 56, .35)
    s, z = shot_hand(h, "fist", x=400, y=h * .15, s=3.6, ang=0, lit=DA)
    return panel(h, g + s + vignette(W, h, .55), zone="bottom")


# ---------------------------------------------------------------- P57
def p57():
    h = 520
    hy = h * .55
    g = loc_spill(W, h, 57, .55) + R(0, 0, W, h, "#d08a6a", op=.12)
    g += rglow(400, 80, 300, "#fff0c0", .35)
    g += P(f"M 392 {hy - 200} L 400 {hy - 330} L 408 {hy - 200} Z", "#fff8e6", op=.9, flt="glow2")
    g += pale_wall(0, W, hy - 60, hy + 20, .45)
    g += G(back_head("wren", DA["rim"]), 400, h - 250 * .45, .45) + G(crumb(1, False, "happy"), 430, h - 250 * .45 + 70, .4)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 40), (4, 14, 40), (4, 24, 30)][:0] or None)
