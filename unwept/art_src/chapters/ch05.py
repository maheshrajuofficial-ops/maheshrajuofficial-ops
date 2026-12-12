"""Chapter 5: Exactly Sixty. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *

JH = dict(hl=False, mouth="flat")
JC = dict(hl=False, mouth="flat", cracks=True)
DA, DU, FI, WH, WA, GO, VI, CO = (light_for(m) for m in ("dawn", "dusk", "fire", "white", "warm", "gold", "violet", "white"))
DA = DA or DAWN
JW = "wren", "wren"  # Jonah in the Lanternhall coat


def crowd(h, ground, seed=1, n=14, x0=0, x1=800, col="#150e24", hmin=.5, hmax=.9, cols=None):
    """dark silhouettes standing on a ground line (one drawing per colour, repeated)"""
    rnd = random.Random(seed)
    cols = cols or [col]
    pl = {c: [] for c in cols}
    for i in range(n):
        s = rnd.uniform(hmin, hmax)
        pl[cols[i % len(cols)]].append((rnd.uniform(x0, x1), ground + rnd.uniform(-10, 40), s, rnd.random() < .5))
    out = ""
    for c, p in pl.items():
        p.sort(key=lambda q: q[1])
        out += repeat(human_silhouette(300, c), p)
    return out


def brass_lantern(x, y, s=1, flame=True):
    """a polished brass-cage lantern with clear glass and a real wick burning, origin at its base centre"""
    g = ""
    if flame:
        g += C(0, -62, 80, "#ffb04a", op=.35, flt="blur14")
    g += P("M -16 -118 Q 0 -146 16 -118", stroke="#c89a4a", sw=5)
    g += R(-24, -118, 48, 12, "#c89a4a", rx=4, stroke="#5a3a10", sw=2)
    g += R(-30, -106, 60, 96, "#ffe2a0" if flame else "#9ab8c8", rx=6, op=.45, stroke="#5a3a10", sw=2)
    for xx in (-30, -10, 10, 30):
        g += P(f"M {xx} -106 L {xx} -10", stroke="#c89a4a", sw=4)
    g += P("M -30 -58 L 30 -58", stroke="#c89a4a", sw=3)
    g += R(-34, -12, 68, 14, "#c89a4a", rx=4, stroke="#5a3a10", sw=2) + R(-6, -28, 12, 18, "#e8dcc0")
    if flame:
        g += P("M 0 -30 Q -14 -52 0 -84 Q 14 -52 0 -30 Z", "#ffcf6a", flt="glow") + P("M 0 -32 Q -6 -48 0 -66 Q 6 -48 0 -32 Z", "#fff4d0")
    return G(g, x, y, s)


def glass_window(x, y, w, lines, kind="screen", title=None, size=28):
    """a system-style window drawn into the art (for public readings and boards)"""
    return sys_window(x, y, w, lines, kind=kind, size=size, title=title)[0]


def shard(x, y, s=1, glow=1.0):
    """a pillar of white-gold crystal (the Wick-shard) on a dark stone pedestal, origin at the pedestal's foot"""
    g = C(0, -210, 220, "#fff0c0", op=.35 * glow, flt="blur30")
    g += R(-70, -90, 140, 90, "#1c1826", stroke="#3a3048", sw=3) + R(-84, -100, 168, 22, "#2a2434", stroke="#3a3048", sw=3)
    g += P("M -34 -100 L -46 -190 L -20 -330 L 6 -380 L 30 -300 L 46 -190 L 34 -100 Z", "#fff4d0", stroke="#fff", sw=2, op=.95, flt="glow")
    g += P("M -20 -100 L -22 -200 L -6 -320 M 12 -100 L 20 -210 L 6 -330", stroke="#ffd56b", sw=2, op=.7)
    g += P("M 6 -380 L 30 -300 L 46 -190 L 34 -100 L 10 -100 L 14 -200 Z", "#ffe29a", op=.6)
    return G(g, x, y, s)


# ---------------------------------------------------------------- P1
def p1():
    h = 560
    g = loc_kindle_gate(W, h, seed=1)
    g += crowd(h, h * .8, seed=4, n=16, x0=60, x1=740, col="#241c34", hmin=.55, hmax=.85, cols=["#241c34", "#1c2438"])
    g += mist(-100, h * .8, W + 200, 100, n=6, color="#f0d0c0", op=.22, seed=2)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(4, 4, 36), (4, 14, 46)])


# ---------------------------------------------------------------- P2
def p2():
    h = 540
    g = loc_kindle_gate(W, h, seed=2, horizon=.8)
    g += crowd(h, h * .84, seed=5, n=6, x0=40, x1=300, col="#241c34", hmin=.5, hmax=.6)
    g += E(580, h * .95, 120, 14, "#000", op=.5, flt="blur6")
    g += fig("june", "june", 580, h * .96, .5, dict(mouth="smile", brow="soft"), rim=DA["rim"], lit=DA)
    return panel(h, g + vignette(W, h, .45), zone="left", at=[(4, 6, 36), (4, 36, 40), (4, 66, 34)])


# ---------------------------------------------------------------- P3
def p3():
    h = 540
    g = mood_bg("fire", h, seed=3) + rglow(400, 250, 360, "#ffb04a", .45)
    g += brass_lantern(400, 330, 2.6)
    s, _ = shot_hand(h, "hold", x=400, y=h * 1.05, s=3.0, ang=180, skin="#e9d9d0", lit=FI)
    g += s
    g += particles(250, 60, 300, 300, n=22, color="#ffcf7a", rmax=2.6, seed=3)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 6, 34)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = loc_kindle_gate(W, h, seed=4)
    g += R(0, 0, W, h, "#10081a", op=.3)
    s, z = shot_two("june", "wren", h, dict(eyes="normal", mouth="tiny", blush=True, look=(-4, 2), brow="soft"), dict(eyes="wide", mouth="flat", hl=False), DA)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 26), (58, 3, 34), (4, 19, 42)])


# ---------------------------------------------------------------- P5
def p5():
    h = 560
    g = loc_kindle_gate(W, h, seed=5, horizon=.84) + R(0, 0, W, h, "#10081a", op=.35)
    g += hd("june", 600, 270, 1.5, dict(eyes="normal", mouth="tiny", blush=True, look=(-5, 1), brow="soft"), DA, flip=True)
    s, _ = shot_hand(h, "fist", x=210, y=h * .74, s=2.6, ang=-20, glove=True, skin="#e9d9d0", lit=DA)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 4, 38), (4, 28, 30), (56, 66, 38), (4, 60, 36), None])


# ---------------------------------------------------------------- P6
def p6():
    h = 1200
    g = loc_lanternhall(W, h, seed=6)
    g += crowd(h, h * .87, seed=6, n=14, x0=40, x1=760, col="#0a0812", hmin=.2, hmax=.3)
    g += particles(0, h * .3, W, h * .4, n=30, color="#fff0d0", rmax=2.2, seed=6, op=.5)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(4, 3, 46)])


# ---------------------------------------------------------------- P7
def p7():
    h = 600
    g = loc_academy_bridge(W, h, seed=7)
    navy, crim = human_silhouette(300, "#1c2438"), human_silhouette(300, "#3a0e18")
    far = human_silhouette(300, "#f0e4c0")
    g += repeat(navy, [(300, h * .72, .42, False), (470, h * .78, .55, True), (210, h * .9, .8, False), (600, h * .96, 1.0, True), (520, h * .7, .36, False), (380, h * .66, .3, True)])
    g += repeat(crim, [(350, h * .84, .65, False), (690, h * .8, .7, True), (140, h * .72, .46, False)])
    g += repeat(far, [(410, h * .6, .17, False)])
    g += rglow(410, h * .5, 60, "#fff0c0", .5)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 500
    g = vgrad(W, h, [(0, "#2a2c3e"), (.6, "#1c1e2e"), (1, "#0e101c")])
    rnd = random.Random(8)
    for i in range(18):  # fabric weave and folds
        x = rnd.uniform(-50, W)
        g += P(f"M {x:.0f} 0 Q {x + rnd.uniform(-90, 90):.0f} {h / 2:.0f} {x + rnd.uniform(-60, 60):.0f} {h}", stroke="#0a0c16", sw=rnd.uniform(3, 14), op=.35)
    for i in range(40):
        g += R(0, i * 14, W, 1, "#3a3c52", op=.25)
    # high collar edge along the top, with brass buttons below
    g += P(f"M 0 0 L {W} 0 L {W} 90 Q 500 150 330 110 Q 160 70 0 140 Z", "#161828", stroke="#3a3c52", sw=3)
    g += P("M 0 140 Q 160 70 330 110 Q 500 150 800 90", stroke="#4a4c66", sw=2, op=.8)
    for bx, by in ((660, 310), (660, 440)):
        g += C(bx, by, 26, "#c89a4a", stroke="#3a2610", sw=3) + C(bx - 7, by - 7, 9, "#ffe2a0", op=.8) + P(f"M {bx - 12} {by + 4} Q {bx} {by + 14} {bx + 12} {by + 4}", stroke="#5a3a10", sw=2)
    # the patch: grey, an unlit lantern
    g += R(110, 190, 270, 260, "#6a6c78", rx=8, stroke="#3a3c48", sw=4)
    g += R(122, 202, 246, 236, "none", rx=4, stroke="#2a2c38", sw=2, extra='stroke-dasharray="8 6"')
    cx, cy = 245, 320
    g += P(f"M {cx - 16} {cy - 80} Q {cx} {cy - 104} {cx + 16} {cy - 80}", stroke="#2a2c38", sw=7)
    g += R(cx - 38, cy - 78, 76, 16, "#2a2c38", rx=4) + R(cx - 44, cy - 62, 88, 112, "none", rx=8, stroke="#2a2c38", sw=7)
    g += P(f"M {cx - 22} {cy - 62} L {cx - 22} {cy + 50} M {cx + 22} {cy - 62} L {cx + 22} {cy + 50}", stroke="#2a2c38", sw=4)
    g += R(cx - 50, cy + 48, 100, 16, "#2a2c38", rx=4)
    g += R(0, 0, W, h, "#ffb35a", op=.06) + rglow(60, 440, 260, "#ffb35a", .22)
    return panel(h, g + vignette(W, h, .55), zone="right", at=[(52, 6, 44)])


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = loc_great_hall(W, h, seed=9)
    g += shard(400, h * .8, .9)
    navy = human_silhouette(300, "#1c2438")
    g += repeat(navy, [(90 + i * 62, h * .94 + (i % 2) * 6, .6 + (i % 3) * .03, i % 2 == 0) for i in range(4)] +
                [(510 + i * 62, h * .94 + (i % 2) * 6, .6, False) for i in range(3)])
    g += fig("x_instructor", "x_instructor", 510, h * .92, .38, None, rim=WH["rim"], lit=WH)
    g += fig("iona", "iona", 745, h * .92, .38, dict(mouth="flat", brow="soft"), rim=WH["rim"], lit=WH)
    g += R(0, h * .6, W, h * .4, "#08060e", op=.2)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P10
def p10():
    h = 680
    g = loc_great_hall(W, h, seed=10, hy=.8) + R(0, 0, W, h, "#06060e", op=.35)
    g += shard(170, h * .9, 1.0)
    g += glass_window(40, 40, 360, ["OTTO WEXLEY", "TINDER", "Lv 6"], kind="screen", size=30)
    s, _ = shot_bust("otto", h, dict(mouth="smile", sweat=True, eyes="normal", brow="worried"), DU, side=1, s=1.45)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 66, 40)])


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = loc_great_hall(W, h, seed=11, hy=.78)
    navy = human_silhouette(300, "#1c2438")
    g += repeat(navy, [(60 + i * 40, h * .95, .62, i % 2 == 0) for i in range(5)] + [(610 + i * 44, h * .95, .62, i % 2 == 1) for i in range(5)])
    g += shard(400, h * .52, .6, glow=.7)
    g += E(400, h * .93, 80, 10, "#000", op=.5, flt="blur6")
    g += fig("solenne", "solenne", 400, h * .94, .5, dict(eyes="normal", mouth="flat"), rim=WH["rim"], lit=WH)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P12
def p12():
    h = 1000
    g = loc_great_hall(W, h, seed=12, hy=.8) + rglow(400, h * .35, 520, "#fff0c0", .5)
    g += speed_lines(400, h * .3, W, h * .6, n=60, r0=240, color="#ffe9a0", op=.4, seed=12)
    g += glass_window(60, 130, 680, ["SOLENNE HOLLOWAY", "BEACON", "Lv 63"], kind="gold", size=58)
    g += shard(400, h * .98, 1.3, glow=1.4)
    navy = human_silhouette(300, "#1c2438")
    g += repeat(navy, [(50 + i * 70, h * .98, .9, i % 2 == 0) for i in range(3)] + [(560 + i * 70, h * .98, .9, i % 2 == 1) for i in range(3)])
    g += fig("solenne", "solenne", 400, h * .99, .55, dict(eyes="normal", mouth="flat"), rim=GO["rim"], lit=GO)
    return panel(h, g + vignette(W, h, .45), zone="top", at=[(60, 2, 30), (3, 58, 34)])


# ---------------------------------------------------------------- P13
def p13():
    h = 540
    g = loc_great_hall(W, h, seed=13) + R(0, 0, W, h, "#10101e", op=.45)
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", look=(3, 0)), WH, side=-1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(54, 40, 42)])


# ---------------------------------------------------------------- P14
def p14():
    h = 520
    g = loc_great_hall(W, h, seed=14, hy=.7) + R(0, 0, W, h, "#06060e", op=.3)
    g += rglow(560, h * .3, 260, "#fff0c0", .35)
    s, z = shot_back("wren", h, rim=WH["rim"], x=250, s=1.5)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="right")


# ---------------------------------------------------------------- P15
def p15():
    h = 560
    g = mood_bg("white", h, seed=15) + rglow(400, 280, 380, "#ffe9a0", .55)
    g += shard(400, h * 1.0, 1.1, glow=1.5)
    g += P("M 400 -10 L 400 140", stroke="#fff", sw=0, op=0)
    s, _ = shot_hand(h, "open", x=290, y=h * .44, s=2.6, ang=-80, glove=True, skin="#1a1a22", lit=WH, side=1)
    g += s
    return panel(h, g + vignette(W, h, .35), zone="right", at=[None])


# ---------------------------------------------------------------- P16
def p16():
    h = 520
    g = mood_bg("violet", h, seed=16) + rglow(400, 200, 400, "#8a5cff", .3)
    s, z = shot_eyes("wren", h, dict(eyes="half", mouth="flat", hl=False, glow="#8a5cff"), VI)
    g += s
    return panel(h, g + vignette(W, h, .55), zone=z)


# ---------------------------------------------------------------- P17
def p17():
    h = 640
    g = loc_great_hall(W, h, seed=17) + R(0, 0, W, h, "#06060e", op=.4)
    g += glass_window(130, 40, 540, ["WREN CALLOWAY", "UNLIT", "— —"], kind="screen", size=38)
    s, z = shot_bust("wren", h, JH, WH, side=0, s=1.25)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(30, 38, 40)])


# ---------------------------------------------------------------- P18
def p18():
    h = 520
    g = loc_great_hall(W, h, seed=18, hy=.78)
    g += R(300, 140, 520, 22, "#241e30", stroke="#3a3048", sw=3) + R(300, 162, 520, 60, "#14101c") + R(300, 110, 520, 30, "#1c1626", op=.9)
    for x in range(320, 800, 52):
        g += R(x, 136, 8, 28, "#2c2438")
    g += fig("dorian", "dorian", 640, 168, .24, dict(mouth="smirk", eyes="half"), rim=FI["rim"], lit=FI)
    navy = human_silhouette(300, "#1c2438")
    g += repeat(navy, [(60 + i * 58, h * .97 + (i % 3) * 5, .62 + (i % 2) * .05, i % 2 == 0) for i in range(13)])
    g += fig("wren", "wren", 400, h * .96, .36, JH, rim=WH["rim"], lit=WH)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(3, 3, 36), (60, 56, 36)])


# ---------------------------------------------------------------- P19
def p19():
    h = 560
    g = loc_great_hall(W, h, seed=19) + R(0, 0, W, h, "#10080a", op=.35)
    g += repeat(human_silhouette(300, "#2a1416"), [(120, h * .98, .9, False), (260, h * 1.0, 1.0, True)])
    s, z = shot_close("dorian", h, dict(eyes="half", mouth="smirk", brow="sharp"), FI, side=1)
    g += s
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(3, 4, 40), (3, 34, 38), (3, 54, 38)])


# ---------------------------------------------------------------- P20
def p20():
    h = 580
    g = loc_great_hall(W, h, seed=20, hy=.76)
    g += E(150, h * .94, 80, 10, "#000", op=.5, flt="blur6") + E(420, h * .94, 80, 10, "#000", op=.5, flt="blur6") + E(680, h * .94, 80, 10, "#000", op=.5, flt="blur6")
    g += fig("iona", "iona", 150, h * .95, .4, dict(mouth="frown", brow="worried"), rim=WH["rim"], lit=WH)
    g += fig("wren", "wren", 420, h * .95, .44, JH, rim=WH["rim"], lit=WH)
    g += fig("solenne", "solenne", 690, h * .95, .4, dict(eyes="half", mouth="flat", look=(-5, 0)), rim=WH["rim"], lit=WH)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(3, 3, 44), (3, 16, 44)])


def sill_items(x, y):
    """the cracked bottle lantern and the diary, as objects"""
    g = bottle_lantern(x, y, 1.0)
    g += R(x + 50, y - 34, 70, 36, "#4a3020", rx=3, stroke="#1a0e08", sw=2) + R(x + 54, y - 30, 8, 28, "#2a1a10") + P(f"M {x + 70} {y - 20} l 40 0 M {x + 70} {y - 12} l 34 0", stroke="#c89a4a", sw=1.5, op=.7)
    return g


# ---------------------------------------------------------------- P21
def p21():
    h = 460
    g = loc_dorm(W, h, seed=21)
    g += E(600, h * .96, 110, 12, "#000", op=.55, flt="blur6")
    g += fig("otto", "otto", 600, h * .97, .44, dict(mouth="open", eyes="wide", sweat=True), rim=WA["rim"], lit=WA)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 8, 44)])


# ---------------------------------------------------------------- P22
def p22():
    h = 820
    g = loc_dorm(W, h, seed=22) + R(0, 0, W, h, "#000", op=.15)
    s, z = shot_two("otto", "wren", h, dict(mouth="open", eyes="normal", brow="soft"), JH, WA, swap=False)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(3, 3, 24), (3, 10, 70)])


# ---------------------------------------------------------------- P23
def p23():
    h = 720
    g = loc_dorm(W, h, seed=23)
    g += sill_items(150, h * .66)
    g += E(300, h * .95, 70, 9, "#000", op=.5, flt="blur6") + E(560, h * .95, 70, 9, "#000", op=.5, flt="blur6")
    g += fig("wren", "wren", 300, h * .96, .38, JH, rim=WA["rim"], lit=WA)
    g += fig("otto", "otto", 580, h * .96, .38, dict(mouth="open", eyes="wide"), rim=WA["rim"], lit=WA)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(3, 3, 24), (6, 9, 80)])


# ---------------------------------------------------------------- P24
def p24():
    h = 580
    g = loc_dorm(W, h, seed=24, night=True)
    s, z = shot_bust("wren", h, dict(hl=False, eyes="half", mouth="flat"), WA, side=-1, s=1.45)
    g += s
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(3, 4, 40), (52, 8, 44)])


# ---------------------------------------------------------------- P25
def p25():
    h = 580
    g = mood_bg("night", h, seed=25) + rglow(400, 300, 300, "#8a5cff", .18)
    g += R(0, h * .78, W, h * .22, "#2a2018", stroke="#0a0710", sw=3)
    g += bottle_lantern(600, h * .78, 1.8)
    g += G(crumb(1.0), 600, h * .58, 1)
    s, _ = shot_hand(h, "open", x=670, y=h * .02, s=2.6, ang=15, glove=True, skin="#1a1a22", lit=NIGHT, side=1)
    g += s
    return panel(h, g + vignette(W, h, .55), zone="left", at=[(3, 5, 28), (3, 30, 52)])


# ---------------------------------------------------------------- P26
def p26():
    h = 440
    g = loc_dorm(W, h, seed=26, night=True) + R(0, 0, W, h, "#000", op=.3)
    s, z = shot_eyes("wren", h, dict(hl=True, eyes="wide", mouth="flat", look=(0, 2)), WA)
    return panel(h, g + s + vignette(W, h, .55), zone=z, at=[(4, 82, 40)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = vgrad(W, h, [(0, "#12101c"), (1, "#2a2230")])
    for x in (150, 400, 650):
        g += R(x - 22, 0, 44, h * .6, "#0e0a14", op=.7)
    g += R(0, h * .45, W, 3, "#0a0710", op=.8)
    g += E(420, h * .62, 330, 70, "#6a5a78", stroke="#0a0710", sw=3)
    g += hd("wren", 430, h * .56, 1.2, dict(hl=False, eyes="half", mouth="flat"), NIGHT, rot=-90)
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(3, 4, 30), (3, 14, 54)])


# ---------------------------------------------------------------- P28
def p28():
    h = 500
    g = loc_dorm(W, h, seed=28, night=True) + R(0, 0, W, h, "#000", op=.35)
    s, z = shot_close("wren", h, dict(hl=False, eyes="dead", mouth="flat"), NIGHT, side=1, tilt=-8)
    return panel(h, g + s + vignette(W, h, .55), zone=z, at=[(3, 6, 40)])


# ---------------------------------------------------------------- P29
def p29():
    h = 560
    g = loc_dorm(W, h, seed=29, night=True)
    s, z = shot_bust("otto", h, dict(mouth="smile", eyes="normal", blush=True, brow="soft"), WA, side=1, s=1.45)
    g += s
    return panel(h, g + vignette(W, h, .5), zone=z, at=[(3, 10, 44)])


# ---------------------------------------------------------------- P30
def p30():
    h = 760
    g = loc_dorm(W, h, seed=30, night=True)
    g += hd("otto", 640, h - 200, .8, dict(mouth="smile", blush=True), WA)
    g += hd("wren", 240, h - 255 * 1.3 + 30, 1.3, dict(hl=True, eyes="normal", mouth="tiny", look=(4, 0)), WA)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(52, 3, 30), (30, 24, 62), (84, 12, 14), (3, 3, 44)])


def paper(x, y, w, h, rot=0, col="#efe6d0"):
    """a sheet of exam paper (object), origin top-left before rotation about its centre"""
    g = R(0, 0, w, h, col, stroke="#7a6a50", sw=2) + R(4, 4, w - 8, h - 8, "none", stroke="#c8b898", sw=1)
    return G(g, x + w / 2, y + h / 2, 1, rot=rot, extra="") if False else f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot} {w / 2:.0f} {h / 2:.0f})">{g}</g>'


def pencil(x, y, ang=-30, s=1):
    g = R(0, -5, 190, 10, "#e8b830", stroke="#6a4a10", sw=1.5) + P("M 190 -5 L 230 0 L 190 5 Z", "#e8d0a0", stroke="#6a4a10", sw=1.5) + P("M 218 -1.5 L 230 0 L 218 1.5 Z", "#222") + R(-18, -5, 18, 10, "#d86a6a", stroke="#6a4a10", sw=1.5)
    return G(g, x, y, s, rot=ang)


# ---------------------------------------------------------------- P31
def p31():
    h = 640
    g = loc_exam_hall(W, h, seed=31)
    g += R(60, h * .8, 680, h * .2, "#4a3820", stroke="#0c0804", sw=3)
    names = ["CHARTER HISTORY", "WRACK CLASSIFICATION", "THRUM THEORY", "LATTICE MATHEMATICS", "VIGIL TACTICS"]
    for i, n in enumerate(names):
        px = 80 + i * 130
        g += paper(px, h * .8 - 12 + (i % 2) * 6, 120, h * .2 + 10, rot=(i - 2) * 3)
        g += T(px + 60, h * .8 + 30, n.split()[0], 15, "#3a2a18", anchor="middle", font="serif") + T(px + 60, h * .8 + 48, " ".join(n.split()[1:]), 15, "#3a2a18", anchor="middle", font="serif")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 36), (4, 12, 50)])


# ---------------------------------------------------------------- P32
def p32():
    h = 520
    g = mood_bg("dusk", h, seed=32)
    s, z = shot_eyes("wren", h, dict(hl=True, eyes="normal", mouth="flat", look=(-2, 3)), COLD)
    g += s
    g += R(0, 0, W, h, "#4aa3ff", op=.05)
    g += sys_window(30, 14, 330, ["Q1-Q40 @ 2.5 pts.", "No partial credit.", "TARGET: 24 correct."], kind="screen", size=22)[0]
    for (x, y, dx, dy) in ((560, 20, 1, 1), (770, 20, -1, 1), (560, 380, 1, -1), (770, 380, -1, -1)):
        g += P(f"M {x} {y} l {40 * dx} 0 M {x} {y} l 0 {40 * dy}", stroke="#6fb8ff", sw=3, op=.8)
    return panel(h, g + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P33
def p33():
    h = 640
    g = mood_bg("violet", h, seed=33) + rglow(400, 260, 400, "#8a5cff", .25)
    g += paper(80, 40, 640, 380, rot=-2)
    g += T(120, 110, "Q12. How does a Dread-Wrack hunt?", 30, "#2a2018", font="serif")
    g += T(140, 190, "(a)  It is invisible.", 34, "#2a2018", font="serif")
    g += T(140, 270, "(b)  It moves only when unobserved.", 34, "#2a2018", font="serif")
    g += E(300, 180, 190, 36, "none", stroke="#222", sw=4, op=.85)
    g += pencil(560, 330, ang=-35, s=1.0)
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 70, 66), (4, 84, 66)])


# ---------------------------------------------------------------- P34
def p34():
    h = 680
    g = loc_exam_hall(W, h, seed=34) + R(0, 0, W, h, "#000", op=.35)
    g += paper(40, h * .5, 400, h * .5, rot=2)
    eqs = ["F = k q1 q2 / r^2", "w = 2 pi f = 6.2832", "T = 1/f = 0.1592 s", "E = h f  =  4.14e-15", "dV/dt = -R C  V = 3.7", "A = pi r^2 = 28.27"]
    for i, e in enumerate(eqs):
        g += T(64, h * .5 + 56 + i * 44, e, 26, "#2a2018", font="serif")
    g += P(f"M 64 {h * .5 + 232} l 150 0", stroke="#b22", sw=2, op=.8) + T(300, h * .5 + 226, "3.7", 26, "#b22", font="serif")
    s, z = shot_bust("wren", h, dict(hl=False, eyes="half", mouth="flat", look=(-3, 5)), GO, side=1, s=1.3)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 46), (4, 14, 46)])


# ---------------------------------------------------------------- P35
def p35():
    h = 680
    g = loc_exam_hall(W, h, seed=35)
    def row(key, x, y, s, expr):
        return hd(key, x, y, s, expr, GO) + R(x - 100 * s, y + 85 * s, 200 * s, 120, "#4a3820", stroke="#0c0804", sw=2) + R(x - 100 * s, y + 85 * s, 200 * s, 6, "#6a5430")
    g += row("x_student_f", 640, 330, .55, dict(sweat=True, eyes="pin", mouth="grit"))
    g += row("x_student_m", 170, 340, .6, dict(sweat=True, eyes="wide", mouth="frown"))
    g += row("solenne", 420, 300, .62, dict(eyes="normal", mouth="flat", look=(0, 1)))
    g += row("x_student_m", 410, 430, .8, dict(sweat=True, eyes="pin", mouth="grit"))
    g += R(250, h * .84, 300, h * .16, "#efe6d0", stroke="#7a6a50", sw=2) + R(258, h * .84 - 8, 300, h * .16, "#e6dcc4", stroke="#7a6a50", sw=2) + R(266, h * .84 - 16, 300, h * .16, "#efe6d0", stroke="#7a6a50", sw=2)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 44)])


# ---------------------------------------------------------------- P36
def p36():
    h = 580
    g = loc_corridor(W, h, seed=36)
    g += E(210, h * .92, 70, 9, "#000", op=.5, flt="blur6") + E(580, h * .92, 70, 9, "#000", op=.5, flt="blur6")
    g += fig("x_student_lantern", "x_student_lantern", 90, h * .86, .32, None, rim=GO["rim"], lit=DU)
    g += fig("x_student_lantern", "x_student_lantern", 330, h * .86, .32, None, rim=GO["rim"], lit=DU)
    g += fig("dorian", "dorian", 210, h * .93, .42, dict(mouth="smirk", eyes="half"), rim=GO["rim"], lit=GO)
    g += fig("wren", "wren", 590, h * .93, .42, dict(hl=False, eyes="half", mouth="flat", look=(0, 5)), rim=GO["rim"], lit=GO)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 3, 24)])


# ---------------------------------------------------------------- P37
def p37():
    h = 560
    g = loc_corridor(W, h, seed=37)
    ghost = fig("wren", "wren", 330, h * 1.0, .72, dict(hl=False, eyes="half", mouth="flat"), rim=GO["rim"], lit=GO)
    g += G(ghost, 0, 0, 1, op=.28)
    s, z = shot_hero("wren", "wren", h, dict(hl=False, eyes="half", mouth="flat", look=(0, 5)), GO, x=470)
    g += s
    g += speed_lines(200, h * .5, 400, h, n=40, r0=140, color="#ffe9a0", op=.3, seed=37)
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 10, 30)])


# ---------------------------------------------------------------- P38
def p38():
    h = 560
    g = loc_corridor(W, h, seed=38)
    g += R(470, 0, 150, h * .95, "#3a3448", stroke="#14101c", sw=4) + R(470, 0, 30, h * .95, "#fff", op=.08)
    g += E(400, h * .95, 110, 10, "#000", op=.5, flt="blur6")
    d = fig("dorian", "dorian", 400, h * .95, .62, dict(eyes="wide", mouth="open", sweat=True), rim=FI["rim"], lit=GO)
    g += G(d, 0, 0, 1)
    imp, _ = shot_impact(h, cx=470, cy=h * .35, col="#ffe9a0")
    g += imp
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 70, 34)])


# ---------------------------------------------------------------- P39
def p39():
    h = 600
    g = loc_corridor(W, h, seed=39) + R(0, 0, W, h, "#000", op=.2)
    g += crowd(h, h * .74, seed=39, n=12, x0=0, x1=800, col="#1c2438", hmin=.4, hmax=.55)
    g += repeat(human_silhouette(300, "#0a0812"), [(660, h * .7, .38, False)])
    s, z = shot_bust("dorian", h, dict(eyes="normal", mouth="grit", brow="angry", blush=True, look=(2, -4)), GO, side=-1, s=1.5)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="right", at=[(52, 5, 44)])


# ---------------------------------------------------------------- P40
def p40():
    h = 560
    g = mood_bg("fire", h, seed=40) + R(0, 0, W, h, "#000", op=.25)
    s, z = shot_close("dorian", h, dict(eyes="normal", mouth="grit", brow="angry", glow="#ff7a2a", blush=True), FI, side=0)
    g += s + particles(100, 40, 600, 500, n=34, color="#ff9a3a", rmax=3, seed=40)
    return panel(h, g + vignette(W, h, .55), zone="bottom", at=[(25, 82, 50)])


def board(x, y, w, h, rows, hi=None):
    """a slate results board with rows of white chalk text; hi = row index to underline"""
    g = R(x, y, w, h, "#1c2028", rx=6, stroke="#6a5a3a", sw=8) + R(x + 8, y + 8, w - 16, h - 16, "none", stroke="#3a4050", sw=2)
    g += T(x + w / 2, y + 44, "ENTRANCE RESULTS", 30, "#d8d4c0", anchor="middle", font="serif")
    for i, r in enumerate(rows):
        yy = y + 100 + i * 52
        if hi == i:
            g += R(x + 14, yy - 34, w - 28, 46, "#ffe9a0", op=.14)
        g += T(x + 24, yy, r, 19, "#e8e4d0", font="serif")
    return g


# ---------------------------------------------------------------- P41
def p41():
    h = 680
    g = loc_atrium(W, h, seed=41)
    g += board(30, 40, 740, 340, ["HOLLOWAY, SOLENNE   100.00 100.00 100.00 100.00 100.00", "ASHGRAVE, DORIAN   91.50 88.00 93.00 90.50 89.00",
                                  "WEXLEY, OTTO   64.50 67.00 62.00 70.50 65.00", "CALLOWAY, WREN   60.00 60.00 60.00 60.00 60.00"], hi=3)
    g += crowd(h, h * .86, seed=41, n=8, x0=0, x1=800, col="#14101c", hmin=.3, hmax=.4)
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 68, 42), (52, 82, 42)])


# ---------------------------------------------------------------- P42
def p42():
    h = 560
    g = loc_atrium(W, h, seed=42) + R(0, 0, W, h, "#06060e", op=.4)
    g += R(480, 120, 300, 220, "#1c2028", stroke="#6a5a3a", sw=6) + R(490, 270, 280, 36, "#ffe9a0", op=.2)
    s, z = shot_close("solenne", h, dict(eyes="pin", mouth="flat", look=(4, 2)), WH, side=-1)
    return panel(h, g + s + vignette(W, h, .5), zone=z)


# ---------------------------------------------------------------- P43
def p43():
    h = 560
    g = loc_atrium(W, h, seed=43)
    g += E(220, h * .95, 90, 10, "#000", op=.5, flt="blur6")
    g += fig("wren", "wren", 220, h * .96, .5, dict(hl=False, eyes="normal", mouth="flat"), rim=WH["rim"], lit=WH)
    sh = (R(0, -9, 560, 18, "#f4f0e0", rx=9, stroke="#b8a468", sw=2) + R(0, -9, 70, 18, "#d8b860", rx=6, stroke="#8a6a20", sw=2) +
          P("M 550 -40 Q 590 -40 596 0 Q 590 40 550 40 L 534 14 L 534 -14 Z", "#d8b860", stroke="#8a6a20", sw=2) + C(566, 0, 12, "#fff4d0", flt="glow"))
    g += G(sh, 330, h * .52, 1, rot=2) + R(330, h * .52 + 12, 470, 10, "#000", op=.25, flt="blur6")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(60, 8, 30)])


# ---------------------------------------------------------------- P44
def p44():
    h = 600
    g = loc_atrium(W, h, seed=44) + R(0, 0, W, h, "#06060e", op=.4)
    g += hd("solenne", 215, h - 280, 1.4, dict(eyes="normal", mouth="flat"), WH)
    g += hd("wren", 585, h - 280, 1.4, dict(hl=False, eyes="normal", mouth="flat"), WH, flip=True)
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(4, 3, 30), (62, 3, 32)])


# ---------------------------------------------------------------- P45
def p45():
    h = 520
    g = mood_bg("dusk", h, seed=45) + rglow(400, 260, 300, "#fff0c0", .25)
    gd = (P("M 120 0 Q 20 -90 -60 0 Q 20 90 120 0 Z", "#d8b860", stroke="#8a6a20", sw=4) + C(30, 0, 36, "#fff4d0", flt="glow") +
          P("M 120 -20 L 420 -14 L 420 14 L 120 20 Z", "#f4f0e0", stroke="#b8a468", sw=3) + R(-130, -16, 110, 32, "#2a2030", rx=8))
    g += G(gd, 190, 270, 1.2, rot=-8)
    return panel(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P46
def p46():
    h = 560
    g = loc_atrium(W, h, seed=46) + R(0, 0, W, h, "#06060e", op=.45)
    s, z = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="flat"), WH, side=1)
    return panel(h, g + s + vignette(W, h, .5), zone=z, at=[(4, 12, 40), (4, 40, 40)])


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = loc_atrium(W, h, seed=47)
    g += E(560, h * .72, 50, 6, "#000", op=.5, flt="blur4")
    g += fig("solenne", "solenne", 560, h * .72, .3, dict(eyes="normal", mouth="flat"), rim=WH["rim"], lit=WH)
    s, _ = shot_back("wren", h, rim=WH["rim"], x=190, s=1.7)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(30, 4, 50)])


# ---------------------------------------------------------------- P48
def p48():
    h = 520
    g = loc_atrium(W, h, seed=48) + R(0, 0, W, h, "#06060e", op=.3)
    s, z = shot_back("wren", h, rim=WH["rim"], x=560, s=1.6)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="left", at=[(4, 6, 46)])


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = loc_dorm(W, h, seed=49, night=True)
    g += R(10, h * .5, 300, 160, "#3a3048", rx=6, stroke="#0a0710", sw=3)
    g += hd("otto", 150, h * .52, .75, dict(eyes="closed", mouth="open", sweat=False), NIGHT, rot=-90)
    g += R(190, h * .56, 110, 78, "#d8d0b8", rx=3, stroke="#5a4a30", sw=2, extra='transform="rotate(-6 245 560)"')
    s, _ = shot_back("wren", h, rim=NIGHT["rim"], x=560, s=1.45)
    g += s
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(52, 3, 34)])


# ---------------------------------------------------------------- P50
def p50():
    h = 560
    g = mood_bg("night", h, seed=50) + rglow(560, 250, 300, "#ffb04a", .3) + rglow(240, 300, 220, "#8a5cff", .25)
    g += R(0, h * .8, W, h * .2, "#2a2018", stroke="#0a0710", sw=3)
    g += bottle_lantern(220, h * .8, 1.7) + G(crumb(.8), 220, h * .62, 1)
    g += brass_lantern(580, h * .8, 2.3)
    return panel(h, g + vignette(W, h, .55), zone="top", at=[(4, 4, 44), (50, 4, 46)])


# ---------------------------------------------------------------- P51
def p51():
    h = 600
    g = vgrad(W, h, [(0, "#04060e"), (.6, "#14183a"), (1, "#3a2a50")]) + particles(0, 0, W, h * .5, n=50, color="#fff", rmax=1.4, seed=51)
    g += P(f"M 380 {h} L 392 0 L 408 0 L 420 {h} Z", "#fff8e0", op=.7, flt="blur6") + rglow(400, h * .4, 320, "#fff0c0", .4)
    g += G(hd("wren", 0, 0, 1, dict(hl=False, eyes="half", mouth="flat"), NIGHT), 400, 330, 1.7, op=.5)
    g += R(396, 0, 8, h, "#0a0810") + R(0, h * .55, W, 8, "#0a0810") + R(0, 0, W, h, "none", stroke="#0a0810", sw=26)
    g += P("M 0 40 L 800 560", stroke="#fff", sw=2, op=.12)
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(4, 80, 50)])


# ---------------------------------------------------------------- P52
def p52():
    h = 620
    g = loc_crown_chamber(W, h, seed=52)
    return panel(h, g, zone="top", at=[(4, 4, 30)])


# ---------------------------------------------------------------- P53
def p53():
    h = 600
    g = mood_bg("dusk", h, seed=53) + R(0, h * .55, W, h * .45, "#1a1420")
    g += paper(190, 70, 520, 440, rot=-2)
    g += T(220, 130, "NULL RETURNED", 34, "#2a2018", font="serif", weight="bold")
    g += T(220, 175, "CALLOWAY, WREN", 28, "#2a2018", font="serif") + T(220, 215, "ARTICLE IX INVOKED", 28, "#7a1a1a", font="serif")
    g += R(240, 250, 150, 170, "#d8d0b8", stroke="#7a6a50", sw=2) + G(hd("wren", 0, 0, 1, dict(hl=False, mouth="flat"), None, body=False), 315, 335, .38, op=.6)
    g += T(220, 470, "Entrance scores: 60.00 x5", 26, "#2a2018", font="serif")
    s, _ = shot_hand(h, "open", x=150, y=h * .5, s=2.4, ang=-78, glove=True, skin="#f4f4f8", lit=COLD, side=1)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="top", at=[None])


# ---------------------------------------------------------------- P54
def p54():
    h = 640
    g = mood_bg("dusk", h, seed=54) + rglow(400, 300, 380, "#fff0c0", .15)
    g += paper(120, 220, 560, 300, rot=0)
    g += T(150, 290, "NULL RETURNED  /  CALLOWAY, WREN", 26, "#2a2018", font="serif")
    g += R(150, 330, 330, 40, "#ffe9a0", op=.5) + T(160, 360, "Entrance scores: 60.00 x5", 28, "#2a2018", font="serif")
    robe = (P("M 560 0 L 800 0 L 800 220 Q 700 190 620 220 Z", "#f0ecf0", stroke="#b8b0b8", sw=3) + P("M 590 20 L 760 20 M 600 70 L 770 60 M 620 120 L 790 110", stroke="#d8a830", sw=3) +
            C(700, 110, 18, "none", stroke="#d8a830", sw=3))
    g += robe
    s, _ = shot_hand(h, "relaxed", x=400, y=h * .22, s=2.4, ang=0, glove=True, skin="#f4f4f8", lit=COLD, side=1)
    g += s
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(10, 72, 60), (10, 85, 40)])
