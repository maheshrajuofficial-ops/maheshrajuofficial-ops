"""Chapter 16: Tomorrow. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from cast.tomorrow import tomorrow as _tomorrow, tomorrow_bust as _tbust

JH = dict(hl=False, mouth="flat")
FI, DU, NI, RA = light_for("fire"), light_for("dusk"), light_for("night"), light_for("rain")
VI = VIOL
VIOLET = "#9a6cff"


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


def tom(x, ground, s, flip=False):
    g = G(_tomorrow(1), x, ground, s)
    return mirror(g, x) if flip else g


def hushat(x, ground, s, flip=False):
    g = G(hush(), x, ground - 965 * s, s)
    return mirror(g, x) if flip else g


def hud(x, y, w, lines, col="#c9a5ff", size=24, title=None):
    """In-world HUD window (art, not lettering)."""
    n = len(lines)
    hh = 24 + n * (size + 4) + (6 if title else 0)
    g = R(0, 0, w, hh, "#0a0612", op=.82, stroke=col, sw=2.5, rx=5) + R(4, 4, w - 8, hh - 8, "none", stroke=col, sw=1, op=.4)
    for i, ln in enumerate(lines):
        g += T(14, 12 + size + i * (size + 4), ln, size, "#fff" if i == 0 else col, font="VT323")
    return rglow(x + w / 2, y + hh / 2, w * .7, col, .18) + G(g, x, y)


def lantern_trap(x, y, s=1, sprung=False):
    g = R(-22, -46, 44, 46, "#2a1c0c", stroke="#0a0604", sw=2) + R(-26, -52, 52, 8, "#b8883a", stroke="#4a3010", sw=2)
    for i in range(-2, 3):
        g += P(f"M {i * 9} -44 L {i * 9} -2", stroke="#c8963c", sw=2.5)
    g += C(0, -24, 13, "#ffffff", op=.95) + rglow(0, -24, 90, "#f4f0ff", .55)
    for k in range(-3, 4):
        g += P(f"M 0 -52 Q {k * 20} {-110 - abs(k) * 4} {k * 30} -150", stroke="#f4f0ff", sw=1.6, op=.5)
    return G(g, x, y, s)


def vigil_row(places, lit=NI):
    return repeat(_ck.fig("x_vigil", "x_vigil", 0, 0, 1, None, rim=_rim(lit), lit=lit), places)


# ---------------------------------------------------------------- P1
def p1():
    h = 620
    g = loc_sluice_gate(W, h, seed=1) + dim(h, .4, "#04060e")
    # sluice tower with Solenne on top
    g += R(70, h * .36, 90, h * .5, "#1c1a28", stroke="#0a0812", sw=3) + R(60, h * .34, 110, 16, "#2a2638", stroke="#0a0812", sw=3)
    g += shadow(115, h * .34 + 4, 40, .5) + F("solenne", "solenne", 115, h * .34 + 2, .15, NI, dict(eyes="normal", mouth="flat"))
    # traps along the base + hidden Vigil
    for x, y, s in ((230, h * .84, .9), (330, h * .86, 1.0), (430, h * .85, .95), (540, h * .86, 1.0), (640, h * .84, .9)):
        g += lantern_trap(x, y, s)
    g += R(190, h * .86, 40, 34, "#2a2430", stroke="#0a0812", sw=2) + R(700, h * .84, 50, 40, "#2a2430", stroke="#0a0812", sw=2)
    g += vigil_row([(205, h * .93, .16), (720, h * .93, .17, True), (760, h * .96, .15)])
    g += mist(-40, h * .86, W + 80, 80, n=5, color="#5a4a8a", op=.25, seed=1)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(4, 3, 32), (46, 3, 50)])


# ---------------------------------------------------------------- P2
def p2():
    h = 600
    g = loc_rooftops(W, h, seed=2, towers=2, glow="#8a6aff")
    # far Pale pulse and tiny task-force lanterns
    g += R(430, h * .55, 370, 6, "#f4f0ff", op=.5, flt="blur4") + rglow(620, h * .56, 150, "#e8e0ff", .35)
    for i in range(7):
        g += C(480 + i * 42, h * .575, 3.2, "#ffffff", op=.9) + rglow(480 + i * 42, h * .575, 14, "#ffffff", .6)
    g += R(0, h * .84, W, h * .16, "#08060e")
    s, z = shot_bust("wren_tunic", h, dict(eyes="normal", mouth="flat", brow="flat", hl=False), NI, side=-1, s=1.55)
    return panel(h, g + s + vignette(W, h, .55), zone="right", at=[(48, 5, 48), (48, 33, 48)])


# ---------------------------------------------------------------- P3
def p3():
    h = 560
    g = loc_sluice_gate(W, h, seed=3, horizon=.8) + dim(h, .38, "#0a0414")
    g += shadow(400, h * .8, 70, .6) + hushat(400, h * .8, .22)
    g += P(f"M 330 {h * .46:.0f} L 470 {h * .72:.0f}", stroke="#b48cff", sw=5, op=.9, flt="blur4") + rglow(400, h * .6, 130, "#9a6cff", .55)
    g += T(400, h * .12, "SLUICE TWO", 30, "#cfc0ff", font="VT323", anchor="middle", op=0)
    g += particles(280, h * .4, 240, h * .4, n=14, color="#c9a5ff", rmax=2.2, seed=3)
    g += vignette(W, h, .6)
    return panel(h, g, zone="split", at=[(4, 4, 36), (60, 36), None])


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = loc_spill(W, h, seed=4) + R(0, 0, W, h, "#1a0a30", op=.25)
    gy = h * .9
    g += shadow(220, gy, 70) + F("wren_tunic", "wren_exile", 220, gy, .52, VI, dict(eyes="half", mouth="flat", hl=False))
    # Dread Veil: dark smoke wrapped around him
    g += G(mist(120, h * .3, 200, h * .6, n=6, color="#0a0414", op=.55, seed=4, rmin=40, rmax=90), 0, 0)
    g += hud(440, 250, 330, ["MONSTER FORM:  +1%/min", "HUMAN FORM + VEIL:  +0%/min"], "#c9a5ff", 25)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(44, 3, 52), (44, 17, 52)])


# ---------------------------------------------------------------- P5
def p5():
    h = 480
    g = loc_trunk_pipe(W, h, seed=5, horizon=.58)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = loc_trunk_pipe(W, h, seed=6, horizon=.5, mode="top")
    for x, y in ((120, h * .78), (640, h * .86), (330, h * .66)):
        g += mist(x - 60, y - 40, 120, 60, n=2, color="#b48cff", op=.35, seed=int(x), rmin=18, rmax=40)
    s, z = shot_back("wren_tunic", h, rim="#b48cff", x=300, s=1.5)
    g += s + rglow(300, h * .9, 220, "#9a6cff", .15)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 6, 40)])


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    g = ""
    cell = h / 3
    # strip 1: pipe crossing a drowned valley
    c1 = loc_spill(W, cell, seed=71, horizon=.55) + pipe_band(-40, cell * .55, W + 40, cell * .4, 46, bands=11)
    for x in (120, 360, 600):
        c1 += R(x - 12, cell * .45, 24, cell * .55, "#2a2432", stroke="#0c0812", sw=2)
    c1 += pipe_band(-40, cell * .55, W + 40, cell * .4, 46, bands=11)
    # strip 2: pipe through ruins
    c2 = loc_spill(W, cell, seed=72, horizon=.5) + pipe_band(-40, cell * .42, W + 40, cell * .62, 56, bands=11)
    c2 += R(300, cell * .1, 90, cell * .6, "#14101c", op=.9)
    c2 += pipe_band(380, cell * .5, W + 40, cell * .62, 56, bands=6)
    # strip 3: trunks converging
    c3 = loc_spill(W, cell, seed=73, horizon=.5)
    c3 += pipe_band(-40, cell * .15, 520, cell * .62, 40, bands=8) + pipe_band(-40, cell * .95, 520, cell * .66, 40, bands=8) + pipe_band(W + 40, cell * .2, 480, cell * .62, 40, bands=8)
    c3 += pipe_band(440, cell * .62, W - 80, cell * .8, 70, bands=3, glow=True)
    for i, c in enumerate((c1, c2, c3)):
        g += clipg(0, i * cell, W, cell - 4, G(c, 0, i * cell)) + R(0, i * cell + cell - 4, W, 4, "#05030a")
    g += vignette(W, h, .45)
    return panel(h, g, zone="split", at=[(4, 70, 52)])


# ---------------------------------------------------------------- P8
def p8():
    h = 1180
    g = loc_weeping_vents(W, h, seed=8, horizon=.6)
    # Jonah, a small silhouette on the near ridge
    g += R(0, h * .9, W, h * .1, "#05030a") + G(human_silhouette(150, "#05030a"), 120, h * .9 - 150 + 6, 1)
    g += rglow(120, h * .87, 90, "#9a6cff", .2)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 90, 40), (4, 3, 36)])


# ---------------------------------------------------------------- P9
def p9():
    h = 560
    g = loc_weeping_vents(W, h, seed=9, horizon=.6) + dim(h, .55, "#0a0414")
    s, z = shot_close("wren_tunic", h, dict(eyes="normal", mouth="flat", brow="soft", hl=False), VI, side=-1)
    return panel(h, g + s + vignette(W, h, .55), zone=z, at=[(54, 8, 42), (54, 40, 42)])


# ---------------------------------------------------------------- P10
def p10():
    h = 640
    g = loc_weeping_vents(W, h, seed=10, horizon=.66, surge=True)
    g += speed_lines(400, h * .6, W, h, n=70, r0=230, color="#c9a5ff", op=.28, seed=10)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 36)])


def face_blob(x, y, s=1, op=.5):
    g = E(0, 0, 34, 44, "#d8c8ff", op=.55, flt="blur4") + E(-11, -6, 6, 9, "#1a0a30") + E(11, -6, 6, 9, "#1a0a30") + E(0, 24, 8, 15, "#1a0a30") + FA(-34, -44, 68, 88)
    return G(g, x, y, s, op=op)


def banner(x, y, hgt=180, w=46, seed=1):
    from random import Random
    r = Random(seed)
    g = R(x - 2, y, 4, hgt, "#1a1420")
    d = f"M {x + 2} {y + 6} L {x + w} {y + 4 + r.uniform(0, 8):.0f} L {x + w - 8} {y + 30} L {x + w + 2} {y + 54} L {x + w - 14} {y + 70} L {x + 2} {y + 74} Z"
    return g + P(d, "#2f5a40", stroke="#0e1c14", sw=1.5)


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = mood_bg("violet", h, seed=11) + loc_weeping_vents(W, h, seed=11, horizon=.8, surge=True) + dim(h, .35)
    import random
    rnd = random.Random(11)
    for i in range(26):
        g += face_blob(rnd.uniform(40, 760), rnd.uniform(h * .12, h * .78), rnd.uniform(.7, 1.9), round(rnd.uniform(.15, .35), 2))
    g += mist(0, h * .2, W, h * .6, n=6, color="#7a4ac8", op=.35, seed=11)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P12
def p12():
    h = 680
    g = mood_bg("dusk", h, seed=12) + rglow(400, h * .4, 340, "#8a5cff", .3)
    g += face_blob(100, 120, 1.6, .25) + face_blob(700, 160, 1.9, .25) + face_blob(650, 520, 1.4, .2) + face_blob(120, 540, 1.5, .2)
    g += hd("wren_tunic", 400, 360, 2.2, dict(eyes="pin", mouth="grit", brow="worried", sweat=True, cracks=True), VI)
    s1, _ = shot_hand(h, "fist", x=110, y=h - 60, s=3.0, ang=-160, lit=VI, side=-1, sleeve="#5a5048")
    s2, _ = shot_hand(h, "fist", x=690, y=h - 60, s=3.0, ang=160, lit=VI, side=1, sleeve="#5a5048")
    g += s1 + s2 + vignette(W, h, .55)
    return panel(h, g, zone="split", at=[(4, 3, 40), (4, 12, 40)])


# ---------------------------------------------------------------- P13
def p13():
    h = 560
    g = loc_black_water(W, h, seed=13, horizon=.45) + rglow(400, h * .6, 420, "#6a5ad8", .3) + R(0, h * .85, W, h * .15, "#05030a")
    g += mist(-40, h * .5, W + 80, h * .35, n=8, color="#8a6ac8", op=.6, seed=13, rmin=90, rmax=200)
    g += E(430, h * .72, 90, 46, "#a090d8", op=.5, flt="blur14") + E(430, h * .7, 54, 36, "#c8b8f0", op=.45, flt="blur6")
    g += P(f"M 380 {h * .74:.0f} Q 420 {h * .6:.0f} 480 {h * .74:.0f}", stroke="#e8e0ff", sw=2, op=.5)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P14
def p14():
    h = 520
    g = loc_black_water(W, h, seed=14, horizon=.45) + dim(h, .3)
    gy = h * .82
    m = murmur(1.0, 1)
    cw = W / 3
    c1 = E(0, -80, 130, 60, "#a898d8", op=.5, flt="blur14") + E(-60, -50, 70, 40, "#a898d8", op=.45, flt="blur14") + E(70, -60, 60, 34, "#a898d8", op=.45, flt="blur14")
    c2 = G(m, 0, 0, .9, op=.45)
    c2 += "".join(E(x, -90 + y, 8, 12, "#10051e", stroke="#c8b8f0", sw=1.5) for x, y in ((-70, 6), (-20, -4), (30, 8), (80, -2)))
    c3 = G(m, 0, 0, .9) + rglow(10, -120, 60, "#b48cff", .9) + knot(10, -120, 12, "#c9a5ff", seed=14)
    for i, c in enumerate((c1, c2, c3)):
        g += clipg(i * cw + 4, 0, cw - 8, h, G(c, i * cw + cw / 2, gy, 1) + (rglow(i * cw + cw / 2, gy - 100, 150, "#8a5cff", .18)))
    g += R(cw - 4, 0, 8, h, "#05030a") + R(2 * cw - 4, 0, 8, h, "#05030a")
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P15
def p15():
    h = 620
    g = loc_black_water(W, h, seed=15, horizon=.4) + dim(h, .3, "#1a0a30") + R(0, h * .88, W, h * .12, "#05030a")
    g += shadow(330, h * .9, 200) + G(murmur(1.0, 1), 330, h * .9, 1.15)
    g += speed_lines(330, h * .6, W, h, n=24, r0=300, color="#c9a5ff", op=.12, seed=15)
    g += particles(0, 0, W, h, n=24, color="#c9a5ff", rmax=2.2, seed=15) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 10, 42)])


# ---------------------------------------------------------------- P16
def p16():
    h = 500
    g = loc_black_water(W, h, seed=16, horizon=.42) + R(0, h * .72, W, h * .28, "#0a0614")
    g += mist(-40, h * .55, W + 80, h * .3, n=8, color="#6a4aa8", op=.4, seed=16)
    pl = [(60, h * .92, .38), (170, h * .8, .3), (260, h * .9, .36, True), (350, h * .78, .28), (470, h * .93, .4), (560, h * .8, .3, True),
          (640, h * .9, .36), (730, h * .78, .28, True), (120, h * .74, .22), (420, h * .74, .22, True), (690, h * .73, .22)]
    g += repeat(murmur(1.0, 1), pl)
    g += G(wail(1), 520, h * .86, .32)
    g += particles(0, 0, W, h, n=20, color="#b48cff", rmax=2, seed=16) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 17, 40)])


# ---------------------------------------------------------------- P17
def p17():
    h = 600
    g = loc_weeping_vents(W, h, seed=17, horizon=.6) + dim(h, .55, "#0a0414")
    s, z = shot_close("wren_tunic", h, dict(eyes="half", mouth="flat", brow="sharp", hl=False), DU, side=1)
    return panel(h, g + s + vignette(W, h, .55), zone=z, at=[(4, 4, 44), (4, 34, 44), (4, 64, 44)])


# ---------------------------------------------------------------- P18
def p18():
    h = 560
    g = vgrad(W, h, [(0, "#0d0618"), (.6, "#24113e"), (1, "#08040f")]) + R(0, h * .7, W, h * .3, "#0a0614")
    g += R(0, h * .62, W, 7, "#f4f0ff", op=.7, flt="blur4") + rglow(400, h * .64, 400, "#e8e0ff", .35)
    g += repeat(murmur(1.0, 1), [(120, h * .9, .42), (230, h * .84, .34), (330, h * .92, .44), (440, h * .83, .33), (540, h * .9, .42), (650, h * .84, .34), (730, h * .92, .4)])
    g += G(wail(1), 180, h * .78, .2) + mist(-40, h * .66, W + 80, 80, n=5, color="#6a4aa8", op=.3, seed=18)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 46)])


# ---------------------------------------------------------------- P19
def p19():
    h = 640
    g = mood_bg("violet", h, seed=19) + R(0, h * .55, W, h * .45, "#0a0614")
    m = murmur(1.0, 1)
    rows = []
    for r, (y, s) in enumerate(((h * .64, .26), (h * .74, .34), (h * .87, .46), (h * 1.0, .6))):
        n = 7 - r
        gap = W / n
        rows += [(gap * (i + .5), y, s) for i in range(n)]
    g += repeat(m, rows)
    g += speed_lines(400, h * .5, W, h, n=18, r0=330, color="#9a6cff", op=.1, seed=19) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(60, 6, 36)])


# ---------------------------------------------------------------- P20
def p20():
    h = 500
    g = vgrad(W, h, [(0, "#0d0618"), (.5, "#2a1448"), (1, "#0a0614")]) + rglow(400, h * .55, 420, "#8a5cff", .25)
    g += P(f"M 0 {h * .58:.0f} " + "".join(f"L {x} {h * .55 + (x % 70) * .3:.0f} " for x in range(0, W + 40, 40)) + f"L {W} {h} L 0 {h} Z", "#12081e")
    sil = human_silhouette(70, "#0a0412")
    pl = []
    for r in range(5):
        y = h * (.6 + r * .06)
        for i in range(int(W / (26 + r * 4))):
            pl.append((14 + i * (26 + r * 4) + (r % 2) * 10, y, .5 + r * .08))
    g += repeat(sil, pl)
    for i, x in enumerate(range(60, 760, 70)):
        g += banner(x, h * .34 + (i % 3) * 14, 150, 40, seed=i)
    g += mist(-40, h * .58, W + 80, 90, n=6, color="#5a3a9a", op=.35, seed=20) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 40), (4, 14, 40)])


def vent_field(h, seed, mood_op=.3, army=True):
    g = loc_spill(W, h, seed=seed, horizon=.55) + R(0, 0, W, h, "#2a0a10", op=mood_op)
    if army:
        g += repeat(human_silhouette(60, "#0a0412"), [(30 + i * 34, h * .6 + (i % 3) * 6, .7) for i in range(24)])
    return g


def lantern_head(x, y, s, flare=1.0):
    """Tomorrow's bust, origin at the lantern."""
    return rglow(x, y, 260 * s * flare, "#8a4aff", .45 * flare) + G(_tbust(), x, y, s)


# ---------------------------------------------------------------- P21
def p21():
    h = 780
    g = vent_field(h, 21, .35)
    gy = h * .94
    g += P(f"M 140 {gy:.0f} L 600 {gy - 6:.0f}", stroke="#05030a", sw=8) + P(f"M 140 {gy + 4:.0f} L 600 {gy:.0f}", stroke="#5a3a8a", sw=2, op=.6)
    g += shadow(420, gy, 220, .6) + tom(420, gy, .5)
    g += repeat(banner(0, 0, 120, 36, seed=3), [(60, h * .3, 1), (740, h * .34, 1, True)])
    g += particles(0, 0, W, h, n=30, color="#ffb35a", rmax=2.2, seed=21) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(52, 3, 30)])


# ---------------------------------------------------------------- P22
def p22():
    h = 420
    g = vgrad(W, h, [(0, "#0c0a16"), (.4, "#1a1228"), (1, "#05030a")]) + R(0, h * .3, W, h * .7, "#16101e")
    for i in range(10):
        y = h * .3 + (i / 10) ** 1.7 * h * .7
        g += P(f"M 0 {y:.0f} L {W} {y:.0f}", stroke="#0a0812", sw=1 + i * .6, op=.7)
    g += P(f"M 330 {h * .3:.0f} L 360 {h * .3:.0f} L 780 {h} L 520 {h} Z", "#05030a") + P(f"M 335 {h * .3:.0f} L 345 {h * .3:.0f} L 640 {h}", stroke="#8a5cff", sw=5, op=.7, flt="blur4")
    for i, (x, y) in enumerate(((420, 150), (470, 200), (530, 260), (600, 330), (500, 210))):
        g += C(x, y, 3, "#ffd9a0", op=.9) + C(x + 14, y - 8, 2, "#ff9a3a", op=.8)
    g += rglow(380, h * .3, 160, "#8a5cff", .4) + particles(300, 60, 400, 300, n=14, color="#ffb35a", rmax=2, seed=22) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P23
def p23():
    h = 680
    g = vent_field(h, 23, .15)
    gy = h * .93
    g += shadow(580, gy, 160, .6) + tom(580, gy, .5) + shadow(190, gy, 70) + G(wail(1), 190, gy, .42)
    g += particles(0, 0, W, h, n=20, color="#c9a5ff", rmax=2.2, seed=23) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[dict(x=4, y=4, w=42, tail="b", tx=70)])


# ---------------------------------------------------------------- P24
def p24():
    h = 560
    g = vent_field(h, 24, .1, army=False) + dim(h, .4)
    s, z = shot_bust("wren_tunic", h, dict(eyes="wide", mouth="flat", brow="worried", sweat=True, hl=False), VI, side=1, s=1.5)
    g += s + G(mist(0, h * .1, W, h * .9, n=5, color="#05020c", op=.5, seed=24), 0, 0)
    g += P(f"M 0 {h} L 0 {h * .8:.0f} L 140 {h * .74:.0f} L 300 {h * .84:.0f} L 360 {h} Z", "#0a0612", stroke="#2a1a40", sw=2)
    return panel(h, g + vignette(W, h, .6), zone=z, at=[(4, 4, 40)])


# ---------------------------------------------------------------- P25
def p25():
    h = 600
    g = mood_bg("fire", h, seed=25) + rglow(400, h * .4, 380, "#8a4aff", .4)
    g += lantern_head(400, 250, .95, 1.4) + speed_lines(400, 250, W, h, n=20, r0=300, color="#c9a5ff", op=.14, seed=25) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P26
def p26():
    h = 600
    g = vent_field(h, 26, .2, army=False) + dim(h, .3)
    s, z = shot_close("wren_tunic", h, dict(eyes="wide", mouth="tiny", brow="worried", hl=False), FI, side=-1)
    g += s + mist(240, h * .2, 500, h * .6, n=6, color="#05020c", op=.5, seed=26, rmin=40, rmax=120)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(56, 6, 36), (56, 56, 36)])


# ---------------------------------------------------------------- P27
def p27():
    h = 680
    g = mood_bg("fire", h, seed=27) + rglow(300, h * .35, 380, "#8a4aff", .35)
    g += lantern_head(250, 230, .85) + hd("wren_tunic", 600, 480, 1.2, dict(eyes="wide", mouth="flat", brow="worried", sweat=True, hl=False), FI)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(50, 3, 46), (50, 16, 46)])


# ---------------------------------------------------------------- P28
def p28():
    h = 540
    g = loc_spill(W, h, seed=28) + dim(h, .45)
    s, z = shot_eyes("wren_tunic", h, dict(eyes="normal", mouth="flat", sweat=True, hl=False), DU)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(48, 70, 44)])


# ---------------------------------------------------------------- P29
def p29():
    h = 760
    g = vent_field(h, 29, .15)
    gy = h * .94
    g += shadow(580, gy, 160, .6) + tom(580, gy, .56)
    import random
    rnd = random.Random(29)
    for i in range(7):
        g += face_blob(rnd.uniform(380, 780), rnd.uniform(h * .08, h * .5), rnd.uniform(.5, .9), .3)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[dict(x=3, y=3, w=40), dict(x=57, y=25, w=38, tail="b", tx=40), dict(x=57, y=38, w=38, tail="b", tx=40), dict(x=57, y=50, w=38, tail="b", tx=40), dict(x=3, y=60, w=44)])


# ---------------------------------------------------------------- P30
def p30():
    h = 460
    g = mood_bg("fire", h, seed=30) + rglow(400, 190, 360, "#8a4aff", .5)
    g += lantern_head(400, 190, 1.35, 1.2)
    import random
    rnd = random.Random(30)
    for i in range(16):
        g += face_blob(400 + rnd.uniform(-34, 34), 190 + rnd.uniform(-40, 30), rnd.uniform(.22, .35), .85)
    g += vignette(W, h, .5)
    return panel(h, g, zone="split", at=[(4, 3, 30), (4, 60, 36)])


# ---------------------------------------------------------------- P31
def p31():
    h = 480
    g = mood_bg("dusk", h, seed=31) + R(0, h * .75, W, h * .25, "#0a0612")
    s, z = shot_eyes("wren_tunic", h, dict(eyes="normal", mouth="flat", brow="sharp", hl=False), VI)
    return panel(h, g + s + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P32
def p32():
    h = 520
    g = mood_bg("violet", h, seed=32) + rglow(400, h * .5, 320, "#9a6cff", .4)
    s, z = shot_hand(h, "fist", x=300, y=h * .35, s=3.4, ang=-10, lit=VI)
    g += s
    for i in range(6):
        g += P(f"M {250 + i * 18} {h * .5:.0f} q 10 -30 {i * 4} -70", stroke="#c9a5ff", sw=3, op=.7, flt="blur4")
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 30, 40)])


def tide(h, seed=1, y=None):
    y = y if y is not None else h * .9
    return mist(-60, y - 90, W + 120, 150, n=9, color="#05020c", op=.8, seed=seed, rmin=90, rmax=220)


# ---------------------------------------------------------------- P33
def p33():
    h = 1100
    g = loc_weeping_vents(W, h, seed=33, horizon=.45, surge=True) + dim(h, .25)
    gy = h * .94
    g += R(0, gy - 10, W, h - gy + 10, "#0a0612")
    g += tide(h, 33, gy) + shadow(190, gy, 150, .7) + hushat(190, gy, .62) + rglow(190, gy - 300, 260, "#9a6cff", .4)
    g += shadow(600, gy, 200, .7) + tom(600, gy, .6, flip=True)
    g += speed_lines(190, gy - 300, W, h, n=60, r0=220, color="#9a6cff", op=.18, seed=33) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 50), (4, 12, 52)])


# ---------------------------------------------------------------- P34
def p34():
    h = 640
    g = vent_field(h, 34, .12)
    gy = h * .94
    g += shadow(560, gy, 170, .6) + tom(560, gy, .5) + shadow(170, gy, 90) + hushat(170, gy, .48)
    g += hud(300, 24, 340, ["TELL: ...", "analyzing..."], "#c9a5ff", 26) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P35
def p35():
    h = 640
    g = vent_field(h, 35, .1, army=False)
    g += tom(430, h * 1.5, .85) + rglow(430, h * .2, 260, "#8a4aff", .3)
    for i, (a, b) in enumerate(((120, 380), (300, 140), (150, 300))):
        g += P(f"M {80 + i * 40} {a} Q 300 {b} {420 + i * 30} {a + 220}", stroke="#d8c8ff", sw=5 - i, op=.5 - i * .1, flt="blur4")
    g += hud(20, 330, 330, ["COMMIT: NONE.", "COMMIT: NONE.", "COMMIT: NONE."], "#c9a5ff", 26) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30)])


# ---------------------------------------------------------------- P36
def p36():
    h = 600
    g = vent_field(h, 36, .1, army=False)
    gy = h * .94
    g += shadow(600, gy, 190, .6) + tom(600, gy, .5) + shadow(220, gy, 90) + hushat(250, gy, .55)
    g += P(f"M 330 {h * .55:.0f} l 90 -30 M 335 {h * .6:.0f} l 90 -30 M 340 {h * .65:.0f} l 90 -30", stroke="#c9a5ff", sw=4, op=.9, flt="blur4")
    g += T(450, h * .4, "0", 90, "#ffffff", font="Bangers", anchor="middle", stroke="#000", sw=6) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (50, 14, 46), (4, 14, 44)])


# ---------------------------------------------------------------- P37
def p37():
    h = 520
    g = mood_bg("dusk", h, seed=37)
    s, z = shot_eyes("wren_tunic", h, dict(eyes="half", mouth="flat", brow="sharp", hl=False), VI)
    g += s
    # black glass mask edge framing the eyes
    g += P(f"M 0 0 L {W} 0 L {W} {h * .22:.0f} Q 400 {h * .08:.0f} 0 {h * .26:.0f} Z", "#1c1626", stroke="#b48cff", sw=3, op=.95)
    g += P(f"M 0 {h} L {W} {h} L {W} {h * .84:.0f} Q 400 {h * .92:.0f} 0 {h * .8:.0f} Z", "#1c1626", stroke="#b48cff", sw=3, op=.95)
    g += P(f"M 120 {h * .2:.0f} l 60 40 M 640 {h * .18:.0f} l -50 50", stroke="#b48cff", sw=2, flt="glow") + P(f"M 60 {h * .1:.0f} l 150 -10 l -40 24 Z", "#ffffff", op=.8) + P(f"M 600 {h * .9:.0f} l 130 -14 l -50 -20 Z", "#d8c8ff", op=.6) + vignette(W, h, .6)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P38
def p38():
    h = 640
    g = vent_field(h, 38, .1, army=False)
    gy = h * .94
    g += shadow(220, gy, 170, .6) + tom(220, gy, .55, flip=True)
    g += G(hushat(560, gy, .5), 0, 0, 1, rot=0)
    for i in range(10):
        g += P(f"M {430 + i * 12} {h * .42 + (i % 4) * 22:.0f} l {16 + i * 3} {-10 + i * 4} l -6 14 Z", "#1a1824", stroke="#9a6cff", sw=1.5)
    s, z = shot_impact(h, 450, h * .45, "#ffffff")
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(52, 3, 40)])


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_weeping_vents(W, h, seed=39, horizon=.45, surge=True) + dim(h, .2)
    gy = h * .9
    g += P(f"M 520 {gy:.0f} L 560 60 L 800 40 L 800 {gy:.0f} Z", "#2c2630", stroke="#0c0812", sw=4) + P("M 640 140 l -30 60 l 30 40 l -20 60 l 40 70", stroke="#000", sw=6) + P("M 640 140 l -30 60 l 30 40 l -20 60 l 40 70", stroke="#b48cff", sw=2, op=.8)
    g += mist(480, h * .3, 320, h * .6, n=6, color="#7a4ac8", op=.55, seed=39)
    g += R(0, gy, W, h - gy, "#0a0612") + shadow(400, gy + 4, 150, .6)
    g += G(hushat(0, 0, .5), 380, gy + 40, 1, rot=78)
    g += speed_lines(520, gy - 100, W, h, n=30, r0=160, color="#c9a5ff", op=.2, seed=39) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 44), (4, 12, 40)])


# ---------------------------------------------------------------- P40
def p40():
    h = 680
    g = vent_field(h, 40, .15, army=False)
    sil = human_silhouette(90, "#0a0412")
    g += repeat(sil, [(40 + i * 46, h * .64 + (i % 2) * 8, .9) for i in range(17)])
    for i in range(0, 17, 2):
        g += P(f"M {50 + i * 46} {h * .5:.0f} l 12 -50", stroke="#8a8a9a", sw=3)
    gy = h * .95
    g += shadow(300, gy, 170, .6) + tom(300, gy, .55)
    g += vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(54, 6, 34)])


# ---------------------------------------------------------------- P41
def p41():
    h = 720
    g = mood_bg("rain", h, seed=41) + R(0, h * .85, W, h * .15, "#0a0612")
    g += shadow(580, h * .93, 120) + hushat(580, h * .93, .6)
    g += hud(20, h * .42, 420, ["THE WINDOW: unusable.", "Release: dawn only.", "Options:", "GRAVEWELL", "(UNDIGESTED - UNSTABLE)"], "#ffcf6a", 24)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[(3, 3, 46), (3, 20, 46)])


# ---------------------------------------------------------------- P42
def p42():
    h = 700
    g = mood_bg("rain", h, seed=42) + R(0, h * .85, W, h * .15, "#0a0612")
    gy = h * .92
    g += C(500, gy - 260, 300, "#05020c", op=.9) + C(500, gy - 260, 300, "none", stroke="#9a6cff", sw=4, op=.8) + rglow(500, gy - 260, 330, "#8a4aff", .5)
    g += tom(500, gy, .42) + shadow(160, gy, 90) + hushat(170, gy, .44)
    g += cracks(500, gy, n=9, length=300, color="#b98cff", seed=42, spread=math.pi, base=math.pi) + cracks(170, gy, n=5, length=160, color="#b98cff", seed=43, spread=math.pi, base=math.pi)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 30), (50, 3, 46)])


# ---------------------------------------------------------------- P43
def p43():
    h = 680
    g = mood_bg("violet", h, seed=43)
    gy = h * .8
    g += tom(500, gy + 120, .5)
    sil = human_silhouette(90, "#0a0412")
    g += repeat(sil, [(40 + i * 40, h * .72, .9) for i in range(8)])
    g += E(130, h * .74, 180, 50, "#05020c", op=.8)
    g += G(hushat(0, 0, .5), 170, h * .98, 1)
    g += P(f"M 0 {h * .8:.0f} Q 400 {h * .9:.0f} {W} {h * .78:.0f} L {W} {h} L 0 {h} Z", "#05020c", op=.9) + mist(-40, h * .75, W + 80, 100, n=5, color="#7a4ac8", op=.4, seed=43)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 3, 50)])


# ---------------------------------------------------------------- P44
def p44():
    h = 620
    g = vgrad(W, h, [(0, "#e8e0ff"), (.6, "#a898d8"), (1, "#3a2a58")]) + rglow(400, h * .4, 400, "#ffffff", .6)
    g += hd("maren", 330, 300, 2.3, dict(eyes="pin", mouth="sob", tears=True, brow="worried"), light_for("white"))
    g += R(0, 0, W, h, "#0a0412", op=.18)
    g += G(hush_mask(0, 0, 1.2, True, True), 650, 520, 1) + cracks(650, 520, n=6, length=90, color="#ffffff", seed=44)
    g += vignette(W, h, .45)
    return panel(h, g, zone="bottom")


def net_of_light(cx, cy, top, n=9, w=170):
    g = ""
    for i in range(n):
        x = cx - w + i * (2 * w / (n - 1))
        g += P(f"M {x:.0f} {cy:.0f} Q {(x + cx) / 2:.0f} {(cy + top) / 2:.0f} {cx} {top}", stroke="#f4f0ff", sw=2.4, op=.85)
    for k in range(1, 5):
        t = k / 5
        y = cy + (top - cy) * t
        half = w * (1 - t)
        g += P(f"M {cx - half:.0f} {y:.0f} Q {cx} {y + 26:.0f} {cx + half:.0f} {y:.0f}", stroke="#f4f0ff", sw=1.8, op=.7)
    return g + rglow(cx, (cy + top) / 2, w, "#ffffff", .3)


# ---------------------------------------------------------------- P45
def p45():
    h = 560
    g = mood_bg("dusk", h, seed=45) + rglow(560, 380, 360, "#8a4aff", .35)
    g += G(lantern_head(0, 0, .95), 560, 360, 1, rot=10)
    g += R(0, h * .9, W, h * .1, "#05030a") + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[dict(x=4, y=5, w=46), dict(x=4, y=30, w=46)])


# ---------------------------------------------------------------- P46
def p46():
    h = 640
    g = mood_bg("rain", h, seed=46) + R(0, h * .88, W, h * .12, "#0a0612")
    g += C(400, h * .6, 260, "none", stroke="#9a6cff", sw=3, op=.4) + C(400, h * .6, 190, "none", stroke="#9a6cff", sw=2, op=.3)
    g += dutch(shadow(400, h * .9, 140) + hushat(400, h * .92, .6), h, -7) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 6, 34)])


# ---------------------------------------------------------------- P47
def p47():
    h = 520
    g = loc_weeping_vents(W, h, seed=47, horizon=.55) + dim(h, .15)
    pts = [(700, h * .9), (610, h * .82), (640, h * .72), (520, h * .76), (470, h * .66), (350, h * .72), (300, h * .62), (170, h * .7), (90, h * .6)]
    d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    g += P(d, stroke="#9a6cff", sw=14, op=.5, flt="blur6") + P(d, stroke="#ffffff", sw=3.5)
    for x, y in pts:
        g += rglow(x, y, 26, "#c9a5ff", .8)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, (4, 4, 30)])


# ---------------------------------------------------------------- P48
def p48():
    h = 680
    g = vent_field(h, 48, .15, army=False)
    sil = human_silhouette(90, "#0a0412")
    g += repeat(sil, [(300 + i * 44, h * .6, .8) for i in range(12)]) + repeat(banner(0, 0, 110, 34, seed=5), [(340, h * .46, 1), (520, h * .46, 1), (700, h * .46, 1)])
    gy = h * .95
    g += shadow(220, gy, 170, .6) + tom(220, gy, .55, flip=True) + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 42), (52, 24, 42)])


# ---------------------------------------------------------------- P49
def p49():
    h = 620
    g = loc_pale(W, h, seed=49, horizon=.6) + R(0, 0, W, h, "#1a0a30", op=.25) + loc_spill(W, 1, 1, .5)[:0]
    gy = h * .92
    g += shadow(300, gy, 110) + G(hushat(0, 0, .55), 300, gy, 1, rot=0) + mist(-40, h * .6, W + 80, 100, n=5, color="#6a4aa8", op=.3, seed=49)
    g += hud(440, 380, 330, ["MONSTER FORM: 14 min"], "#c9a5ff", 26) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 3, 46)])


# ---------------------------------------------------------------- P50
def p50():
    h = 600
    g = loc_spill(W, h, seed=50) + dim(h, .5, "#0a0414")
    g += hd("wren_tunic", 400, 330, 2.1, dict(eyes="half", mouth="grit", brow="worried", sweat=True, cracks=True, hl=False), VI)
    g += G(hush_mask(0, 0, 1.0, True, True), 470, 390, 1, rot=-12)
    for x, y, rr in ((150, 560, 70), (650, 570, 80)):
        g += E(x, y, rr, rr * .5, "#0a0812", stroke="#9a6cff", sw=2.5)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P51
def p51():
    h = 600
    g = loc_sluice_gate(W, h, seed=51) + dim(h, .4, "#04060e")
    for x, y, s in ((120, h * .86, .9), (260, h * .88, 1.0), (560, h * .88, 1.0), (690, h * .86, .9)):
        g += lantern_trap(x, y, s)
    g += vigil_row([(70, h * .95, .2), (740, h * .95, .2, True)])
    g += shadow(410, h * .88, 70, .6) + hushat(410, h * .88, .26) + rglow(410, h * .78, 130, "#9a6cff", .6)
    g += particles(300, h * .5, 220, h * .4, n=14, color="#c9a5ff", rmax=2.2, seed=51) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None, (4, 3, 40)])


# ---------------------------------------------------------------- P52
def p52():
    h = 640
    g = loc_sluice_gate(W, h, seed=52) + dim(h, .4, "#04060e")
    gy = h * .92
    g += shadow(500, gy, 90) + hushat(500, gy, .42)
    g += net_of_light(500, gy, h * .08, 9, 190)
    g += lantern_trap(300, gy, 1.0) + lantern_trap(700, gy, 1.0) + vigil_row([(80, gy, .24)]) + speed_lines(500, h * .5, W, h, n=24, r0=300, color="#ffffff", op=.14, seed=52)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, dict(x=4, y=4, w=38, tail="b", tx=40)])


# ---------------------------------------------------------------- P53
def p53():
    h = 720
    g = loc_sluice_gate(W, h, seed=53) + dim(h, .45, "#04060e")
    g += P(f"M 640 0 L 520 {h * .5:.0f}", stroke="#ffffff", sw=10, op=.6, flt="blur6") + P(f"M 600 40 L 520 {h * .5:.0f}", stroke="#ffffff", sw=3, op=.9)
    s, z = shot_hero("solenne", "solenne", h, dict(eyes="normal", mouth="grit", brow="sharp"), light_for("white"), x=480)
    g += dutch(s, h, -9)
    g += vignette(W, h, .5)
    return panel(h, g, zone="left", at=[dict(x=3, y=4, w=34, tail="r", tx=60), None])


# ---------------------------------------------------------------- P54
def p54():
    h = 560
    g = mood_bg("violet", h, seed=54) + rglow(400, h * .5, 360, "#8a5cff", .3)
    g += G(hush_mask(0, 0, 1.0, True, False), 400, h * .55, 3.0)
    g += P(f"M 0 {h * .2:.0f} L 520 {h * .5:.0f}", stroke="#ffffff", sw=18, op=.7, flt="blur6") + P(f"M 0 {h * .2:.0f} L 520 {h * .5:.0f}", stroke="#ffffff", sw=5)
    g += P(f"M 560 {h * .42:.0f} l 40 -30 l 14 30 l -30 20 Z", "#f4efe6", stroke="#2a2430", sw=2) + particles(480, h * .3, 260, 160, n=10, color="#ffffff", rmax=2.4, seed=54)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P55
def p55():
    h = 600
    g = vgrad(W, h, [(0, "#0c0a16"), (1, "#05030a")]) + R(0, h * .5, W, h * .5, "#14101c")
    for i in range(7):
        for j in range(6):
            g += E(60 + i * 120 + (j % 2) * 55, h * .56 + j * 52, 52, 18, "#1c1626", stroke="#0a0812", sw=2)
    g += R(260, h * .66, 280, 130, "#05030a", stroke="#5a5470", sw=5)
    for i in range(7):
        g += R(272 + i * 38, h * .68, 6, 100, "#3a3448")
    g += clipg(260, 0, 280, h * .66 + 40, shadow(400, h * .78, 90) + hushat(400, h * .94, .4)) + rglow(400, h * .75, 150, "#9a6cff", .5)
    for i in range(9):
        g += P(f"M {330 + i * 14} {h * .15 + (i % 3) * 20:.0f} q {(i - 4) * 18} 60 {(i - 4) * 28} 150", stroke="#f4f0ff", sw=2.4, op=.8)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None, (4, 3, 30)])


# ---------------------------------------------------------------- P56
def p56():
    h = 520
    g = vgrad(W, h, [(0, "#14101c"), (1, "#05030a")])
    for i in range(7):
        for j in range(6):
            g += E(60 + i * 120 + (j % 2) * 55, 60 + j * 90, 56, 30, "#1c1626", stroke="#0a0812", sw=2)
    s, z = shot_hand(h, "hold", x=400, y=h * .28, s=3.2, ang=0, glove=True, lit=NI)
    g += s + P("M 420 270 l 50 -40 l 18 44 l -36 34 Z", "#f4efe6", stroke="#2a2430", sw=2) + rglow(450, 280, 80, "#b48cff", .4)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P57
def p57():
    h = 480
    g = mood_bg("violet", h, seed=57) + rglow(560, h * .75, 220, "#9a6cff", .4)
    s, z = shot_eyes("solenne", h, dict(eyes="normal", mouth="flat", brow="sharp"), light_for("violet"))
    g += s + G(P("M -26,2 L -2,-22 L 32,-12 L 38,14 L 6,26 Z", "#1c1626", stroke="#b48cff", sw=2.2)
               + P("M -2,-22 L 32,-12 L 12,2 L -10,0 Z", "#3c3256") + P("M 32,-12 L 38,14 L 6,26 L 12,2 Z", "#120d1a") + P("M -26,2 L -10,0 L 12,2 L 6,26 Z", "#2a2238")
               + P("M -26,2 L -2,-22 L 32,-12 L 38,14 L 6,26 Z", stroke="#b48cff", sw=1.4, flt="glow")
               + P("M 2,-18 L 24,-11 L 10,-6 Z", "#ffffff", op=.9), 580, h * .78, 1, rot=8) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P58
def p58():
    h = 720
    g = loc_sewer_tunnel(W, h, seed=58) + dim(h, .4)
    g += R(0, h * .86, W, h * .14, "#05030a")
    g += hd("wren_tunic", 260, 470, 1.7, dict(eyes="half", mouth="open", brow="worried", sweat=True, hl=False), VI, rot=-8)
    g += G(hush_mask(0, 0, .8, True, True), 330, 540, 1, rot=-6) + vignette(W, h, .55)
    return panel(h, g, zone="split", at=[dict(x=40, y=4, w=56), dict(x=52, y=36, w=44), dict(x=52, y=52, w=44)])
