"""Chapter 4 'Clipping Through Heaven': the Pale wall, the breach, Vigil custody and the first look at Lanthorn. 57 panels, p1()..p57()."""
from chapter_kit import *  # noqa: F401,F403
from shots import *  # noqa: F401,F403
from locations import loc_pale, loc_fields, loc_lanthorn
from beasts import murmur, wail, dirge, lament, crumb  # noqa: F401

JH = "wren_tunic"     # Jonah in the exile tunic (outside the Pale)
JF = "wren_exile"
BLANK = dict(mouth="flat", eyes="dead", hl=False)
HALF = dict(mouth="flat", eyes="half")
SOLD = "x_vigil"      # Vigil soldier
CROWD_DARK = "#1a1028"


def _m(x, ground, s, facing=-1):
    """A Murmur with its feet at (x, ground)."""
    return G(murmur(s, facing=facing), x, ground)


def _cr(x, ground, s=1, scared=False, mood=None):
    return G(crumb(s, scared=scared, mood=mood), x, ground)


def _crowd(xs, ground, s=1.0, col=CROWD_DARK):
    """Distant silhouettes of the crowd (feet at ground)."""
    return "".join(G(human_silhouette(260 * s, col), x, ground) for x in xs)


def _lantern(x, y, s=1, rot=0, lit=False):
    return bottle_lantern(x, y, s, rot=rot, lit=lit)  # noqa: F405


def p1():
    h = 1100
    g = loc_pale(W, h, seed=1, horizon=.84)
    g += rglow(W * .5, 300, 380, "#d8ccff", .20)
    g += _crowd([120, 240, 330, 470, 580, 690], 1010, 1.2)
    s, z = shot_wide(JH, JF, h, HALF, VIOL, x=400, s=.42, ground=1020)
    g += mist(200, 760, 400, 300, n=5, color="#5a4a80", op=.35, seed=3)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p2():
    h = 560
    g = mood_bg("violet", h, seed=2) + loc_pale(W, h, seed=2, horizon=.8)
    g += _crowd([60, 120, 190], 520, .9)
    g += _m(300, 530, 1.1, facing=1)
    s, z = shot_impact(h, cx=470, cy=250, col="#ffffff")
    g += s
    g += C(470, 250, 26, "#ffffff", op=.8, flt="glow2")
    for i in range(18):
        a = i * .7
        g += C(470 + math.cos(a) * (40 + i * 6), 250 + math.sin(a) * (30 + i * 4), 2.2, "#fff6d0", op=.9, flt="glow")
    return panel(h, g + vignette(W, h, .6), zone="top")


def p3():
    h = 560
    g = mood_bg("dusk", h, seed=3) + loc_pale(W, h, seed=3, horizon=.78)
    g += _crowd([70, 150, 640, 730], 540, .85)
    s, z = shot_back(JH, h, rim="#b48cff", x=400, s=1.3)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p4():
    h = 640
    g = mood_bg("dusk", h, seed=4) + loc_pale(W, h, seed=4, horizon=.72)
    g += R(0, 520, W, 120, "#2a3a2e", op=.55)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", look=(4, -4)), None, x=230, s=.55, ground=600)
    g += P("M 330 380 Q 480 150 640 330", stroke="#d8d0e8", sw=2.4, op=.7)
    g += C(640, 330, 9, "#8a8a92", stroke="#222", sw=2)
    g += C(702, 520, 8, "#8a8a92", stroke="#222", sw=2) + E(702, 530, 24, 6, "#000", op=.3)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom", at=[(56, 10, 38), (56, 26, 38)])


def p5():
    h = 520
    g = mood_bg("dusk", h, seed=5) + R(0, 0, W, h, "#e6dcff", op=.10)
    for i in range(40):
        x = 20 + i * 20
        g += P(f"M {x} 0 L {x + (i % 3 - 1) * 4} {h}", stroke="#ffffff", sw=1.2, op=.22)
    g += E(400, 460, 360, 80, "none", stroke="#dfe8ff", sw=12, op=.55, flt="glow2")
    g += E(400, 300, 300, 46, "none", stroke="#ffffff", sw=3, op=.45)
    g += R(0, 470, W, 50, "#140c20", op=.55)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p6():
    h = 600
    g = loc_pale(W, h, seed=6, horizon=.9)
    g += R(40, 40, 720, 520, "none", rx=6, stroke="#6fe0ff", sw=2.4, op=.7)
    g += T(64, 90, "PULSE: 360 FRAMES.", 24, "#8ff0ff")
    g += T(64, 122, "REFRESH: FRAMES 358-360", 24, "#8ff0ff")
    g += T(64, 154, "DENSITY 0%", 24, "#ff8a9a")
    pts = []
    for i in range(60):
        x = 80 + i * 11
        y = 330 if not (30 <= i <= 33) else 470
        pts.append(f"{x} {y + (12 if i % 2 else -12)}")
    g += P("M " + " L ".join(pts), stroke="#8ff0ff", sw=2.2, op=.85)
    for i in range(0, 12):
        g += R(80 + i * 56, 500, 40, 10, "#6fe0ff", op=.35 if i < 5 else .15)
    g += R(360, 260, 72, 280, "#000", op=.35)
    return panel(h, g + vignette(W, h, .5), zone="bottom")


def p7():
    h = 520
    g = mood_bg("sepia", h, seed=7) + R(0, 0, W, h, "#4a3a28", op=.25)
    g += R(160, 70, 480, 340, "#2a2016", rx=6, stroke="#6a5a40", sw=4)
    # the pixel lantern-boy slipping through a pixel barrier
    for i in range(6):
        g += R(430, 110 + i * 46, 36, 36, "#8ab0d8", op=.75)
    for i in range(6):
        if i in (2, 3):
            continue
        g += R(430, 110 + i * 46, 36, 36, "#aaa", op=.2)
    px = 300
    for (cx, cy, c) in ((0, 0, "#ffd56b"), (1, 0, "#ffd56b"), (0, 1, "#ffb84a"), (1, 1, "#ffb84a"), (0, 2, "#5a3a20"), (1, 2, "#5a3a20")):
        g += R(px + cx * 26, 240 + cy * 26, 26, 26, c)
    g += R(px - 26, 186, 26, 26, "#ffd56b", op=.5)
    g += R(px, 290, 52, 26, "#2a1a10")
    g += T(400, 120, "MOM'S GAME", 20, "#d8c8a0", anchor="middle", font="Georgia")
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p8():
    h = 560
    g = mood_bg("dusk", h, seed=8) + R(0, 0, W, h, "#0c0a16", op=.4)
    s, z = shot_close(JH, h, BLANK, None, side=1)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p9():
    h = 600
    g = mood_bg("violet", h, seed=9) + rglow(400, 280, 260, "#7a5aff", .18)
    g += R(60, 70, 680, 300, "#0a0816", rx=8, stroke="#8ff0ff", sw=2.2, op=.92)
    lines = ("HUMAN FOLD (minimum Wrack-matter)", "BLINK STEP (8 m, 3 invulnerable frames)", "GAP (3 frames)")
    for i, ln in enumerate(lines):
        g += T(100, 130 + i * 62, ln, 26, "#c8f6ff")
    g += E(680, 300, 46, 46, "none", stroke="#8ff0ff", sw=3, op=.7)
    g += P("M 680 300 L 706 280", stroke="#8ff0ff", sw=3)
    g += R(0, 470, W, 130, "#080612", op=.6)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p10():
    h = 600
    g = mood_bg("dusk", h, seed=10) + loc_fields(W, h, seed=10, horizon=.7)
    s, z = shot_bust(JH, h, HALF, None, side=-1, s=1.4)
    g += _lantern(200, h - 40, 1.1, rot=-6)
    g += _cr(200, h - 110, .9, scared=True)
    return panel(h, g + s + vignette(W, h, .6), zone=z, at=[(54, 8, 40), (54, 22, 40)])


def p11():
    h = 600
    g = mood_bg("violet", h, seed=11) + loc_pale(W, h, seed=11, horizon=.82)
    g += _crowd([50, 130, 220, 620, 700], 600, 1.0)
    g += _m(390, 620, 1.25, facing=1)
    s, z = shot_hero(JH, JF, h, dict(mouth="flat", eyes="pin", brow="sharp"), VIOL, x=560)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


def p12():
    h = 560
    g = mood_bg("violet", h, seed=12) + loc_pale(W, h, seed=12, horizon=.8)
    g += G(wail(1.0), 640, 540) + G(wail(.8), 520, 520)
    s, z = shot_bust(JH, h, dict(mouth="grit", eyes="wide", brow="sharp"), VIOL, side=-1, s=1.5)
    return panel(h, g + s + vignette(W, h, .6), zone="right")


def p13():
    h = 520
    g = mood_bg("violet", h, seed=13) + mist(-60, 140, W + 120, 340, n=8, color="#6a4a98", op=.3, seed=13)
    s, z = shot_eyes(JH, h, dict(mouth="grit", eyes="wide", brow="sharp"), VIOL)
    g += G(wail(.6), 640, 470, flt="blur3")
    return panel(h, g + s + vignette(W, h, .6), zone="bottom")


def p14():
    h = 480
    g = mood_bg("violet", h, seed=14)
    for i, lab in enumerate(("FRAME 1", "FRAME 2", "FRAME 3")):
        y = 20 + i * 150
        g += R(20, y, 760, 136, "#120a20", rx=4, stroke="#4a3a6a", sw=2)
        g += T(36, y + 24, lab, 18, "#8a7aa8")
        g += R(120 + i * 60, y + 30, 330, 96, "#c8c0ff", op=.12 + i * .08, flt="blur6")
        g += R(360, y + 40, 60, 80, "#6a4a88", op=.6)
    s, z = shot_wide(JH, JF, 480, dict(mouth="grit", eyes="pin"), VIOL, x=290, s=.22, ground=430)
    return panel(h, g + vignette(W, h, .6), zone="right")


def p15():
    h = 560
    g = mood_bg("violet", h, seed=15) + loc_fields(W, h, seed=15, horizon=.62)
    g += G(wail(1.1), 620, 520)
    g += shot_impact(h, cx=360, cy=300, col="#e6dcff")[0]
    g += C(360, 300, 60, "#ffffff", op=.55, flt="glow2")
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p16():
    h = 560
    g = mood_bg("fire", h, seed=16) + R(0, 0, W, h, "#120404", op=.4)
    s, z = shot_close(JH, h, dict(mouth="grit", eyes="half", brow="soft"), FIRE, side=1)
    g += P("M 180 420 Q 260 380 330 430 Q 240 470 180 420 Z", "#2a1a14", op=.85)
    g += P("M 220 420 q 20 -40 5 -90 q 14 40 40 0", stroke="#8a7a86", sw=3, op=.5)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p17():
    h = 520
    g = loc_fields(W, h, seed=17, horizon=.62)
    g += rglow(W * .6, 140, 400, "#ffe0a0", .45)
    g += R(0, 0, W, h, "#ffd58a", op=.10)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="closed", brow="soft"), GOLD, x=320, s=.28, ground=470)
    return panel(h, g + s + vignette(W, h, .5), zone="top")


def p18():
    h = 1000
    g = loc_lanthorn(W, h, seed=18, horizon=.66)
    g += rglow(W * .5, 380, 260, "#fff8e0", .55)
    g += T(W * .5, h * .14, "LANTHORN", 72, "#6a3a50", anchor="middle", font="Georgia", weight="bold")
    g += T(W * .5, h * .14 + 46, "THE WICK", 30, "#8a5a60", anchor="middle", font="Georgia")
    g += vignette(W, h, .35)
    return panel(h, g, zone="bottom")


def p19():
    h = 600
    g = mood_bg("dusk", h, seed=19)
    g += rglow(400, 300, 300, "#fff4d0", .35)
    g += E(400, 300, 300, 160, "#2a1a20", op=.6)
    g += C(300, 300, 150, "#2a2030")
    g += C(300, 300, 116, "#fff6de", stroke="#1a1020", sw=2)
    g += P("M 224 300 L 376 300 M 300 224 L 300 376", stroke="#ffe8b0", sw=2, op=.6)
    g += C(340, 290, 20, "#b8e0ff", op=.45, flt="glow")
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p20():
    h = 560
    g = mood_bg("dusk", h, seed=20) + loc_lanthorn(W, h, seed=20, horizon=.7) + R(0, 0, W, h, "#0c0a16", op=.35)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="half", look=(-5, 0)), None, side=1, s=1.4)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


def p21():
    h = 600
    g = mood_bg("dusk", h, seed=21) + loc_fields(W, h, seed=21, horizon=.6)
    g += fig(SOLD, SOLD, 300, 560, .40, dict(mouth="open", brow="sharp", eyes="wide"), rim="#8fd8a8")
    g += fig(SOLD, SOLD, 560, 580, .42, dict(mouth="open", brow="angry", eyes="wide"), rim="#8fd8a8")
    return panel(h, g + vignette(W, h, .6), zone="right", at=[(4, 8, 42)])


IONA = "iona"
AUD = "x_auditor"


def p22():
    h = 560
    g = mood_bg("dusk", h, seed=22) + loc_fields(W, h, seed=22, horizon=.66)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="half", brow="soft"), None, side=-1, s=1.4)
    g += fig(SOLD, SOLD, 620, 560, .40, dict(mouth="open", brow="sharp", eyes="wide"), rim="#8fd8a8")
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p23():
    h = 600
    g = mood_bg("rain", h, seed=23) + rain(W, h, n=120, color="#b8c8e6", op=.3, seed=23)
    g += loc_fields(W, h, seed=23, horizon=.7)
    s, z = shot_two(SOLD, JH, h, dict(mouth="flat", brow="sharp", eyes="wide"), dict(mouth="flat", eyes="half"), RAIN, swap=True)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p24():
    h = 580
    g = mood_bg("dusk", h, seed=24) + loc_fields(W, h, seed=24, horizon=.66)
    g += fig(SOLD, SOLD, 240, 580, .38, dict(mouth="grit", brow="sharp", eyes="wide"), rim="#8fd8a8")
    g += fig(SOLD, SOLD, 360, 580, .38, dict(mouth="grit", brow="angry", eyes="wide"), rim="#8fd8a8")
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="dead", hl=False), None, side=1, s=1.25)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


def p25():
    h = 780
    g = mood_bg("dusk", h, seed=25)
    g += R(0, 0, W, h, "#1a1622") + R(0, 0, W, 60, "#100c16")
    g += R(60, 60, 680, 620, "#2a2630", stroke="#120e18", sw=4)
    for i in range(7):
        g += R(80 + i * 96, 90, 80, 20, "#3a3440", rx=2, op=.8)
    g += C(400, 120, 28, "#ffd56b", op=.85, flt="glow2")
    g += R(170, 390, 460, 16, "#5a4a3a", rx=4)
    g += R(200, 406, 40, 150, "#3a3038") + R(560, 406, 40, 150, "#3a3038")
    s, z = shot_bust(JH, h, HALF, None, side=-1, s=1.35)
    g += _lantern(640, 520, .8)
    return panel(h, g + s + vignette(W, h, .6), zone="right")


def p26():
    h = 560
    g = mood_bg("dusk", h, seed=26) + R(0, 0, W, h, "#1a1622")
    g += R(0, 0, 800, h, "#241e2a") + R(260, 0, 280, h, "#0a0810")
    g += fig(SOLD, SOLD, 150, 560, .36, dict(mouth="flat", brow="sharp", eyes="normal"), rim="#8fd8a8")
    g += fig(SOLD, SOLD, 640, 560, .36, dict(mouth="flat", brow="sharp", eyes="normal"), rim="#8fd8a8")
    s, z = shot_wide(IONA, IONA, h, dict(mouth="flat", brow="sharp", eyes="normal"), None, x=400, s=.42, ground=560)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p27():
    h = 900
    g = mood_bg("night", h, seed=27) + loc_fields(W, h, seed=27, horizon=.72)
    s, z = shot_hero(IONA, IONA, h, dict(mouth="grit", brow="sharp", eyes="normal"), NIGHT, x=400)
    return panel(h, g + s + vignette(W, h, .6), zone="right", at=[(4, 90, 36)])


def p28():
    h = 520
    g = mood_bg("rain", h, seed=28) + rain(W, h, n=80, color="#b8c8e6", op=.3, seed=28)
    s, z = shot_close(IONA, h, dict(mouth="o", brow="soft", eyes="wide"), RAIN, side=-1)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p29():
    h = 520
    g = mood_bg("dusk", h, seed=29) + R(0, 0, W, h, "#1a1420")
    g += P("M 150 80 L 600 500", stroke="#4a4a52", sw=16) + P("M 150 80 L 600 500", stroke="#7a7a84", sw=6, op=.7)
    g += C(150, 80, 40, "#d8a050", op=.9, flt="glow2")
    s, z = shot_hand(h, pose="hold", x=460, y=340, s=3.0, ang=-30, lit=dict(rim="#ffd56b", shade="#2a1a10", amb="#c8963c", amb_t=.16, key="#fff4d8"))
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p30():
    h = 520
    g = mood_bg("dusk", h, seed=30) + loc_fields(W, h, seed=30, horizon=.66)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="dead", hl=False), None, side=-1, s=1.4)
    return panel(h, g + s + vignette(W, h, .6), zone=z, at=[(52, 6, 40), (52, 20, 40)])


def p31():
    h = 560
    g = mood_bg("dusk", h, seed=31)
    s, z = shot_two(IONA, JH, h, dict(mouth="flat", brow="sharp", eyes="half"), dict(mouth="flat", eyes="dead", hl=False), None)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(52, 4, 42)])


def p32():
    h = 560
    g = mood_bg("dusk", h, seed=32) + loc_fields(W, h, seed=32, horizon=.66)
    s, z = shot_two(IONA, JH, h, dict(mouth="smirk", brow="soft", eyes="half"), dict(mouth="flat", eyes="half"), None)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom", at=[(4, 6, 42), (52, 40, 42)])


def p33():
    h = 620
    g = mood_bg("dusk", h, seed=33) + R(0, 0, W, h, "#141220")
    g += R(0, 470, W, 150, "#1a1826")
    g += fig(AUD, AUD, 400, 620, .46, dict(mouth="flat", eyes="normal"), rim="#7ac8ff")
    return panel(h, g + vignette(W, h, .6), zone="top")


def p34():
    h = 520
    g = mood_bg("dusk", h, seed=34) + R(0, 0, W, h, "#0c0a16", op=.4)
    s, z = shot_close(AUD, h, dict(mouth="flat", eyes="normal"), COLD, side=0)
    g += rglow(400, 240, 180, "#7ac8ff", .25)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p35():
    h = 540
    g = mood_bg("dusk", h, seed=35) + loc_fields(W, h, seed=35, horizon=.6)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="dead", hl=False), None, side=-1, s=1.4)
    return panel(h, g + s + vignette(W, h, .6), zone="right", at=[(52, 6, 40), (52, 24, 40)])


def p36():
    h = 560
    g = mood_bg("dusk", h, seed=36) + R(0, 0, W, h, "#1a1622")
    g += fig(IONA, IONA, 230, 560, .48, dict(mouth="grit", brow="sharp", eyes="normal"), rim="#ffd56b")
    g += fig(AUD, AUD, 580, 560, .46, dict(mouth="flat", eyes="normal"), rim="#7ac8ff")
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 6, 40), (52, 22, 40), (4, 40, 40)])


def p37():
    h = 560
    g = mood_bg("fire", h, seed=37) + rglow(400, 250, 260, "#ff9a3a", .35)
    g += R(170, 90, 460, 300, "none", rx=10, stroke="#ffd56b", sw=5, op=.9, flt="glow")
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 2, 40)])


def p38():
    h = 480
    g = mood_bg("dusk", h, seed=38) + R(0, 0, W, h, "#0c0a16", op=.3)
    return panel(h, g + vignette(W, h, .8), zone="top")


def p39():
    h = 520
    g = mood_bg("dusk", h, seed=39) + R(0, 0, W, h, "#0c0a16", op=.4)
    s, z = shot_close(AUD, h, dict(mouth="flat", eyes="half"), COLD, side=0)
    g += rglow(400, 240, 180, "#7ac8ff", .15)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom", at=[(4, 4, 42)])


def p40():
    h = 560
    g = mood_bg("dusk", h, seed=40) + loc_fields(W, h, seed=40, horizon=.6)
    g += fig(AUD, AUD, 260, 560, .40, dict(mouth="flat", eyes="normal"), rim="#7ac8ff")
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(52, 4, 40)])


def p41():
    h = 660
    g = mood_bg("gold", h, seed=41) + rglow(400, 240, 260, "#ffd56b", .25)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="half", look=(0, 4)), GOLD, side=1, s=1.4)
    return panel(h, g + s + vignette(W, h, .6), zone="left", at=[(4, 6, 40), (4, 20, 40), (4, 38, 40)])


def p42():
    h = 620
    g = mood_bg("violet", h, seed=42) + R(0, 0, W, h, "#1a1028", op=.4)
    g += R(120, 110, 560, 380, "#e8dcc0", rx=4, stroke="#3a2a14", sw=3, extra='transform="rotate(-3 400 300)"')
    g += T(150, 160, "THE LANTERN HERALD", 30, "#2a1a10", font="Georgia", weight="bold")
    g += T(150, 210, "SNUFFED BOY WALKS BACK", 26, "#2a1a10", font="Georgia")
    g += T(150, 250, "FROM THE SPILL", 26, "#2a1a10", font="Georgia")
    g += T(150, 320, "'THE FLUKE OF THE FRINGE'", 24, "#7a1a1a", font="Georgia")
    g += _crowd_hands(h)
    return panel(h, g + vignette(W, h, .6), zone="bottom", at=[(4, 4, 40), (52, 66, 40), (4, 82, 40)])


def _crowd_hands(h):
    return "".join(G(human_silhouette(230, "#14101e"), x, h) for x in (80, 260, 560, 720))


def p43():
    h = 560
    g = mood_bg("dusk", h, seed=43) + loc_fields(W, h, seed=43, horizon=.6)
    g += _crowd([40, 110, 180, 250, 560, 640, 710], 560, 1.0)
    s, z = shot_wide(JH, JF, h, HALF, None, x=400, s=.36, ground=540)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(4, 6, 40), (52, 34, 40), (4, 56, 40)])


def p44():
    h = 520
    g = mood_bg("dusk", h, seed=44) + loc_fields(W, h, seed=44, horizon=.6)
    g += _crowd([60, 200, 600, 740], 520, .9)
    g += R(0, 0, W, 60, "#000", op=.2)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 6, 40)])


def p45():
    h = 620
    g = mood_bg("dusk", h, seed=45) + loc_fields(W, h, seed=45, horizon=.6)
    g += _crowd([120, 280, 540, 680], 600, .95)
    s, z = shot_bust("june", h, dict(mouth="sob", eyes="wide", tears=True, brow="worried"), None, side=-1, s=1.3)
    return panel(h, g + s + vignette(W, h, .6), zone=z, at=[(4, 4, 40)])


def p46():
    h = 560
    g = mood_bg("dusk", h, seed=46) + loc_fields(W, h, seed=46, horizon=.6)
    s, z = shot_impact(h, cx=400, cy=280, col="#ffffff")
    g += s
    g += fig("june", "june", 420, 560, .42, dict(mouth="sob", eyes="wide", tears=True, brow="worried"), rim="#ffb35a")
    g += fig(JH, JF, 280, 560, .40, dict(mouth="grit", eyes="wide"), rim="#b48cff")
    return panel(h, g + vignette(W, h, .6), zone="top")


def p47():
    h = 560
    g = mood_bg("dusk", h, seed=47) + R(0, 0, W, h, "#140c20", op=.3)
    s, z = shot_close("june", h, dict(mouth="sob", eyes="closed", tears=True, brow="worried"), None, side=1)
    return panel(h, g + s + vignette(W, h, .6), zone=z, at=[(4, 4, 40), (4, 20, 40)])


def p48():
    h = 520
    g = mood_bg("dusk", h, seed=48) + loc_fields(W, h, seed=48, horizon=.6)
    s, z = shot_hand(h, pose="open", x=400, y=260, s=2.0, ang=0, lit=None)
    g += fig(JH, JF, 400, 520, .30, dict(mouth="flat", eyes="dead", hl=False), rim="#b48cff")
    return panel(h, g + vignette(W, h, .6), zone="top")


def p49():
    h = 540
    g = mood_bg("dusk", h, seed=49) + loc_fields(W, h, seed=49, horizon=.6)
    s, z = shot_two("june", JH, h, dict(mouth="sob", eyes="closed", tears=True, brow="worried"), dict(mouth="flat", eyes="dead", hl=False), None)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(52, 4, 40), (52, 22, 40), (4, 40, 40), (4, 60, 40)])


def p50():
    h = 540
    g = mood_bg("dusk", h, seed=50) + loc_fields(W, h, seed=50, horizon=.6)
    s, z = shot_bust("june", h, dict(mouth="smile", eyes="normal", blush=True), None, side=-1, s=1.4)
    g += _lantern(640, h - 80, .9, rot=6)
    return panel(h, g + s + vignette(W, h, .6), zone=z, at=[(54, 6, 40)])


def p51():
    h = 520
    g = mood_bg("dusk", h, seed=51) + R(0, 0, W, h, "#1a1622")
    g += _lantern(400, 340, 2.3, rot=-4)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(52, 4, 40)])


def p52():
    h = 540
    g = mood_bg("dusk", h, seed=52) + loc_fields(W, h, seed=52, horizon=.6)
    s, z = shot_bust("june", h, dict(mouth="smile", eyes="half", blush=True), None, side=1, s=1.3)
    return panel(h, g + s + vignette(W, h, .6), zone=z, at=[(4, 4, 40)])


def p53():
    h = 380
    g = mood_bg("dusk", h, seed=53) + R(0, 0, W, h, "#140c20", op=.3)
    g += G(crumb(.6, scared=False, mood="happy"), 400, 300)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 4, 40)])


def p54():
    h = 480
    g = mood_bg("dusk", h, seed=54) + loc_fields(W, h, seed=54, horizon=.6)
    s, z = shot_hand(h, pose="open", x=300, y=260, s=2.6, ang=0, lit=None, side=-1)
    g += _cr(460, 470, .8, scared=False)
    return panel(h, g + s + vignette(W, h, .6), zone="right")


def p55():
    h = 400
    g = mood_bg("dusk", h, seed=55) + R(0, 0, W, h, "#140c20", op=.25)
    s, z = shot_eyes("june", h, dict(mouth="flat", eyes="half", brow="soft"), None)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom", at=[(4, 4, 40), (4, 18, 40)])


def p56():
    h = 680
    g = mood_bg("dusk", h, seed=56) + loc_fields(W, h, seed=56, horizon=.6)
    s, z = shot_bust(IONA, h, dict(mouth="flat", brow="soft", eyes="half"), None, side=-1, s=1.4)
    return panel(h, g + s + vignette(W, h, .6), zone=z, at=[(54, 4, 40), (54, 26, 40)])


def p57():
    h = 960
    g = loc_lanthorn(W, h, seed=57, horizon=.6)
    g += rglow(W * .5, 380, 260, "#fff8e0", .5)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half"), None, x=260, s=.42, ground=h - 60)
    s2, z2 = shot_wide("june", "june", h, dict(mouth="smile", eyes="normal"), None, x=520, s=.34, ground=h - 60)
    return panel(h, g + s + s2 + vignette(W, h, .5), zone="top", at=[(4, 4, 40), (4, 16, 40), (52, 42, 40)])
