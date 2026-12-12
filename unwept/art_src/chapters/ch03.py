"""Chapter 3 'Thirty Nights': the thirty-night survival run, the Hush evolution and the Pale. 59 panels, p1()..p59()."""
from chapter_kit import *  # noqa: F401,F403
from shots import *  # noqa: F401,F403
from locations import loc_spill, loc_black_water
from beasts import _ribcage, hush, murmur, wail, dirge, lament, crumb  # noqa: F401

JH = "wren_tunic"     # Jonah in the exile tunic (outside the Pale)
JF = "wren_exile"
GN = dict(cracks=True, glow="#b48cff", eyes="wide", mouth="grit", brow="sharp")   # Gnawling Jonah


def _m(x, ground, s, facing=-1):
    """A Murmur with its feet at (x, ground)."""
    return G(murmur(s, facing=facing), x, ground)


def _cr(x, ground, s=1, scared=False, mood=None):
    return G(crumb(s, scared=scared, mood=mood), x, ground)


def _rib(cx, cy, s=1):
    return G(_ribcage(0, 0), cx, cy, s)


def _lantern(x, y, s=1, rot=0, lit=False):
    return bottle_lantern(x, y, s, rot=rot, lit=lit)  # noqa: F405


def _tin_label(x, y, w, txt, size=14):
    return R(x, y, w, 60, "#d8c8a0", rx=4, stroke="#4a3a20", sw=2) + T(x + w / 2, y + 36, txt, size, "#3a2a14", anchor="middle")


def p1():
    h = 1100
    g = mood_bg("violet", h, seed=1) + loc_spill(W, h, seed=1, horizon=.45)
    g += rglow(W * .5, 900, 300, "#8a5cff", .22) + mist(-60, 640, W + 120, 420, n=9, color="#7a5aa8", op=.30, seed=3)
    s, z = shot_wide(JH, JF, h, GN, VIOL, x=380, s=.9, ground=1010)
    g += _lantern(560, 1000, 1.4)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(52, 4, 44), (52, 16, 44)])


def p2():
    h = 520
    g = mood_bg("dusk", h, seed=2) + rglow(400, 260, 220, "#c0c8d8", .10)
    g += _lantern(400, 330, 1.7)
    s, z = shot_hand(h, pose="hold", x=400, y=330, s=3.0)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p3():
    h = 560
    g = mood_bg("dusk", h, seed=3) + loc_spill(W, h, seed=3, horizon=.6)
    s, z = shot_bust(JH, h, dict(mouth="flat", look=(-4, 8)), None, side=1, s=1.4)
    g += _cr(190, 500, 1.5)
    g += _lantern(640, 500, 1.1, rot=-6)
    return panel(h, g + s + vignette(W, h, .6), zone="left", at=[(4, 6, 40)])


def p4():
    h = 600
    g = mood_bg("violet", h, seed=4) + loc_spill(W, h, seed=4, horizon=.35)
    g += R(0, 470, W, 130, "#140e1e") + R(0, 455, 300, 24, "#1e1628", rx=6)
    g += R(360, 300, 400, 230, "#d8c8a0", rx=6, stroke="#4a3a20", sw=3, extra='transform="rotate(-4 560 415)"')
    g += T(410, 352, "LIGHT", 26, "#2a1a10", font="Georgia", weight="bold")
    g += E(470, 330, 74, 38, "none", stroke="#2a1a10", sw=2)
    g += T(410, 440, "WAIL NEST — SKIP", 20, "#7a1a1a", font="Georgia")
    g += T(410, 490, "FOG — ???", 22, "#2a1a10", font="Georgia")
    g += P("M 690 280 L 720 470", stroke="#120a06", sw=5)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", look=(4, -4)), VIOL, x=250, s=.46, ground=490)
    return panel(h, g + s + vignette(W, h, .6), zone="right", at=[(52, 4, 44), (52, 14, 44)])


def p5():
    h = 460
    g = mood_bg("night", h, seed=5)
    g += R(90, 160, 620, 230, "#1e1a14", rx=8, stroke="#3a2a1a", sw=3)
    for i in range(30):
        cx, cy = 130 + (i % 10) * 56, 190 + (i // 10) * 70
        g += R(cx, cy, 46, 52, "none", rx=3, stroke="#c8b898", sw=2.5)
        if i in (4, 17):
            g += P(f"M {cx+6} {cy+8} L {cx+40} {cy+44} M {cx+40} {cy+8} L {cx+6} {cy+44}", stroke="#b04040", sw=4)
    g += T(400, 130, "GOAL: LIGHT. CONDITION: 30 NIGHTS.", 26, "#e8dcc0", anchor="middle", font="Georgia")
    return panel(h, g + vignette(W, h, .7), zone="bottom")


def p6():
    h = 600
    g = mood_bg("dusk", h, seed=6)
    g += R(520, 60, 240, 560, "#2a2238", stroke="#120c1c", sw=4)
    g += P("M 520 60 L 540 40 L 560 70 L 590 30 L 620 66 L 650 40 L 680 72 L 712 44 L 760 60", fill="#2a2238", stroke="#120c1c", sw=4)
    g += cracks(640, 300, n=8, length=90, color="#8a5cff", seed=6, sw=2.2, spread=math.pi)
    g += rglow(600, 250, 240, "#5a3aa0", .18)
    s = shot_back(JH, h, rim="#b48cff", x=330, s=1.3)[0]
    g += dutch(s, h, -22)
    return panel(h, g + vignette(W, h, .6), zone="left", at=[(48, 4, 46), (48, 16, 46), (48, 30, 46)])


def p7():
    h = 520
    g = loc_black_water(W, h, seed=7, horizon=.5)
    g += R(200, 240, 320, 210, "#2a2a34", stroke="#0a0a10", sw=4) + R(200, 300, 320, 150, "#05060f", op=.55)
    g += R(230, 270, 40, 40, "#0a0a10") + R(300, 270, 40, 40, "#0a0a10")
    g += P("M 120 470 L 300 300", stroke="#5a3a20", sw=7) + P("M 120 470 L 300 300", stroke="#8a6a50", sw=3)
    g += P("M 110 470 L 150 430 L 170 440 L 140 480 Z", "#6a3a20", op=.8)
    g += P("M 420 430 Q 440 380 470 400 Q 480 420 460 460 Z", "#5a8a6a", op=.6)
    g += R(560, 240, 130, 110, "#3a3a44", rx=6, stroke="#0a0a10", sw=3)
    g += C(625, 285, 22, "#c0c8d8", op=.85, stroke="#0a0a10", sw=2)
    g += T(625, 330, "VIGIL", 14, "#c0c8d8", anchor="middle", font="Georgia")
    return panel(h, g + vignette(W, h, .6), zone="top")


def p8():
    h = 560
    g = mood_bg("dusk", h, seed=8)
    g += R(170, 300, 460, 240, "#6a5a40", rx=12, stroke="#2a2010", sw=4)
    g += R(160, 262, 480, 44, "#8a7a54", rx=8, stroke="#2a2010", sw=4)
    g += _tin_label(260, 340, 280, "VIGIL RATIONS — Y281 — HARDTACK", 14)
    for i in range(8):
        g += R(190 + i * 52, 430, 40, 30, "#d8c8a0", rx=3, stroke="#4a3a20", sw=1.5, op=.85)
    s, z = shot_hand(h, pose="hold", x=610, y=420, s=2.6, ang=-20)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p9():
    h = 560
    g = mood_bg("dusk", h, seed=9) + R(0, 470, W, 90, "#16121e")
    g += R(60, 452, 20, 20, "#d8c8a0", rx=3, op=.8) + R(120, 462, 16, 12, "#d8c8a0", rx=2, op=.7) + R(700, 455, 18, 14, "#d8c8a0", rx=2, op=.7)
    s, z = shot_bust(JH, h, dict(mouth="grit", eyes="half", brow="soft"), None, side=-1, s=1.4)
    g += _cr(620, 490, 1.5, scared=False, mood="happy")
    return panel(h, g + s + vignette(W, h, .6), zone="right", at=[(52, 6, 44), (52, 22, 44), (6, 40, 40), (52, 74, 44)])


def p10():
    h = 440
    g = loc_spill(W, h, seed=10, horizon=.55)
    coat = P("M 250 180 Q 300 150 360 170 L 470 170 Q 520 190 530 260 L 540 360 Q 480 380 400 370 L 260 380 Q 230 300 250 180 Z",
             "#2f5a48", stroke="#0a1a14", sw=3)
    coat += P("M 360 170 Q 400 210 470 170", stroke="#0a1a14", sw=3) + P("M 400 215 L 400 370", stroke="#0a1a14", sw=2, op=.6)
    coat += P("M 260 230 Q 300 240 330 230", stroke="#8fc0a0", sw=2, op=.5)
    g += coat
    for x, y, r in ((300, 390, 60), (430, 396, 50), (560, 380, 40), (200, 370, 34)):
        g += E(x, y, r, r * .45, "#2a2630", stroke="#0a0a10", sw=2)
    return panel(h, g + vignette(W, h, .6), zone="top")


def _jitter(x, y, s=1, op=1.0):
    """A jittering Panic-Wrack: a knot of thin limbs with wide white eyes (origin at its centre)."""
    g = ""
    for i, a in enumerate((-2.4, -1.7, -1.0, -.2, .6, 1.3, 2.0, 2.7)):
        ex, ey = math.cos(a) * 60 * s, math.sin(a) * 50 * s - 10 * s
        g += P(f"M {x} {y} Q {x + ex * .5:.1f} {y + ey * .2:.1f} {x + ex:.1f} {y + ey:.1f}", stroke="#1a1228", sw=3 * s, op=op)
    g += C(x - 9 * s, y, 11 * s, "#f4f0ff", op=op) + C(x + 9 * s, y, 11 * s, "#f4f0ff", op=op)
    g += C(x - 9 * s, y, 4 * s, "#0a0812", op=op) + C(x + 9 * s, y, 4 * s, "#0a0812", op=op)
    return g


def p11():
    h = 560
    g = mood_bg("violet", h, seed=11) + loc_spill(W, h, seed=11, horizon=.5)
    g += mist(-80, 80, W + 160, 420, n=14, color="#8a5cc0", op=.45, seed=11)
    g += mist(-80, 300, W + 160, 300, n=10, color="#5a3a88", op=.35, seed=21)
    g += rglow(400, 300, 240, "#7a5aff", .10)
    return panel(h, g + vignette(W, h, .8), zone="top")


def p12():
    h = 620
    g = mood_bg("violet", h, seed=12) + mist(-80, 100, W + 160, 400, n=8, color="#6a4a98", op=.3, seed=12)
    g += G(lament(1.0), 400, 600)
    return panel(h, g + vignette(W, h, .8), zone="top")


def p13():
    h = 440
    g = mood_bg("dusk", h, seed=13)
    g += R(0, 0, 395, h, "#0c0a16") + R(405, 0, 395, h, "#0c0a16")
    g += G(lament(.22), 200, 330) + G(lament(.2), 200, 330)
    g += G(lament(.42), 600, 350)
    g += P("M 400 0 L 400 440", stroke="#2a2040", sw=3)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p14():
    h = 480
    g = mood_bg("dusk", h, seed=14) + mist(-60, 180, W + 120, 300, n=8, color="#6a4a98", op=.3, seed=14)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half"), None, x=400, s=.3, ground=440)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p15():
    h = 500
    g = mood_bg("dusk", h, seed=15)
    s, z = shot_eyes(JH, h, dict(mouth="flat", eyes="wide"), None)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom")


def p16():
    h = 540
    g = loc_spill(W, h, seed=16, horizon=.6) + mist(-60, 200, W + 120, 300, n=7, color="#7a5aa8", op=.3, seed=16)
    g += G(lament(.7), 610, 500)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="normal"), None, x=170, s=.36, ground=500)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(4, 4, 92), (4, 18, 92)])


def p17():
    h = 560
    g = loc_spill(W, h, seed=17, horizon=.55)
    g += G(lament(.9), 520, 560)
    g += P("M 240 360 L 480 430", stroke="#8a8a94", sw=12) + P("M 240 360 L 480 430", stroke="#c8c8d0", sw=4)
    s, z = shot_hand(h, pose="hold", x=240, y=360, s=2.6, ang=-20)
    imp, _ = shot_impact(h, cx=480, cy=430, col="#e8e0f4")
    return panel(h, g + imp + s + vignette(W, h, .6), zone="top")


def p18():
    h = 560
    g = mood_bg("violet", h, seed=18) + rglow(400, 280, 180, "#b48cff", .25)
    g += knot(400, 300, 46, color="#b78cff", seed=18, glow=True)
    g += particles(200, 120, 400, 300, n=30, color="#c9a5ff", rmax=2.2, seed=18)
    s, z = shot_close(JH, h, dict(mouth="grit", eyes="closed"), VIOL, side=1)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


def p19():
    h = 560
    g = mood_bg("dusk", h, seed=19) + R(0, 430, W, 130, "#15121e")
    for x in (120, 360, 620):
        g += R(x - 26, 300, 52, 140, "#2a2636", rx=4) + C(x, 280, 30, "#2a2636")
    for i, (x, op) in enumerate(((180, .25), (330, .45), (500, .7), (660, .95))):
        g += _jitter(x, 430 - (i % 2) * 20, 2.6, op=op)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p20():
    h = 520
    g = mood_bg("dusk", h, seed=20) + R(0, 390, W, 130, "#15121e")
    g += _jitter(170, 380, 2.4)
    g += P("M 140 300 L 220 420 M 230 290 L 180 360", stroke="#e8e0f4", sw=4, op=.8)
    s, z = shot_bust(JH, h, dict(mouth="grit", eyes="pin"), None, side=1, s=1.4)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


def _statue(x, y, s=1, col="#2a2636"):
    return R(x - 26 * s, y - 120 * s, 52 * s, 130 * s, col, rx=4) + C(x, y - 140 * s, 28 * s, col)


def _dots(pts, col="#8ad8ff"):
    return "".join(C(x, y, 7, col, op=.9, flt="glow2") + C(x, y, 2.5, "#ffffff") for x, y in pts)


def p21():
    h = 560
    g = mood_bg("dusk", h, seed=21) + R(0, 430, W, 130, "#15121e")
    g += _statue(600, 430, 1.4) + _statue(170, 430, 1.1)
    g += _dots([(120, 300), (300, 250), (520, 220), (700, 330), (360, 380)])
    s, z = shot_bust(JH, h, dict(mouth="flat", brow="sharp", look=(-10, 0)), None, side=-1, s=1.2)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p22():
    h = 540
    g = mood_bg("dusk", h, seed=22) + R(0, 420, W, 120, "#15121e")
    pts = [(120, 300), (300, 250), (520, 220), (700, 330), (360, 380), (200, 180)]
    g += P("M " + " L ".join(f"{x} {y}" for x, y in pts), stroke="#8ad8ff", sw=2, op=.7)
    g += _dots(pts) + _statue(600, 430, 1.2)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p23():
    h = 560
    g = mood_bg("dusk", h, seed=23) + R(0, 440, W, 120, "#15121e")
    g += _cr(190, 480, 1.4, scared=False, mood="curious")
    s, z = shot_bust(JH, h, dict(mouth="flat", look=(6, 0)), None, side=1, s=1.3)
    return panel(h, g + s + vignette(W, h, .6), zone="left", at=[(4, 6, 40), (4, 22, 40), (50, 6, 46)])


def p24():
    h = 520
    g = mood_bg("dusk", h, seed=24) + R(0, 410, W, 110, "#15121e")
    g += _statue(620, 410, 1.2)
    g += G(crumb(1.4, scared=True), 240, 470)
    g += mist(-60, 280, W + 120, 240, n=6, color="#5a4a78", op=.25, seed=24)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 4, 46), (52, 16, 44)])


def p25():
    h = 600
    g = mood_bg("violet", h, seed=25) + R(0, 450, W, 150, "#15121e")
    g += _statue(120, 450, 1.1)
    g += P("M 500 470 L 640 360", stroke="#8a8a94", sw=10) + P("M 500 470 L 640 360", stroke="#c8c8d0", sw=3)
    g += _jitter(610, 370, 2.6)
    imp, _ = shot_impact(h, cx=620, cy=380, col="#e8e0f4")
    s, z = shot_hand(h, pose="hold", x=500, y=470, s=2.8, ang=-35)
    return panel(h, g + imp + s + vignette(W, h, .6), zone="top")


def p26():
    h = 540
    g = mood_bg("dusk", h, seed=26) + rglow(330, 380, 120, "#b48cff", .25)
    g += knot(330, 380, 40, color="#b78cff", seed=26, glow=True)
    g += G(crumb(1.2, scared=False, mood="sulk"), 640, 500)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="half", look=(4, 6)), None, side=-1, s=1.2)
    return panel(h, g + s + vignette(W, h, .6), zone="right", at=[(4, 4, 40), (4, 18, 42), (52, 58, 44), (52, 76, 44)])


def p27():
    h = 600
    g = mood_bg("violet", h, seed=27)
    for x in (80, 240, 400, 560, 720):
        g += P(f"M {x - 60} 300 Q {x} 200 {x + 60} 300 L {x + 60} 480 L {x - 60} 480 Z", "#1e1830", stroke="#0a0812", sw=3)
    g += R(0, 470, W, 130, "#15121e")
    g += G(wail(.5), 230, 560) + G(wail(.5), 400, 590, flip=None) if False else G(wail(.5), 230, 560) + G(wail(.5), 600, 560)
    g += G(wail(.5), 400, 500)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 4, 92), (4, 16, 92)])


def p28():
    h = 540
    g = mood_bg("dusk", h, seed=28) + R(0, 360, W, 180, "#15121e") + R(0, 280, 240, 120, "#1e1830", rx=8)
    g += R(360, 380, 90, 40, "#d8c8a0", rx=4, stroke="#4a3a20", sw=2)
    s, z = shot_hand(h, pose="hold", x=400, y=340, s=2.8)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(4, 4, 92), (4, 16, 92)])


def p29():
    h = 480
    g = mood_bg("dusk", h, seed=29) + mist(-60, 160, W + 120, 300, n=7, color="#5a4a78", op=.25, seed=29)
    g += R(0, 380, W, 100, "#15121e")
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half"), None, x=400, s=.28, ground=440)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p30():
    h = 600
    g = mood_bg("violet", h, seed=30) + R(0, 480, W, 120, "#15121e")
    g += speed_lines(330, 300, W, h, n=70, r0=120, color="#b48cff", op=.35, seed=30)
    g += G(wail(.7), 560, 520, sx=-0.7)
    s, z = shot_hero(JH, JF, h, GN, VIOL, x=300)
    return panel(h, g + s + vignette(W, h, .6), zone="right", at=[(4, 4, 92)])


def _ghost_text(x, y, txt, size=28):
    return T(x, y, txt, size, "#c9a5ff", anchor="middle", font="Georgia", op=.55)


def p31():
    h = 560
    g = mood_bg("violet", h, seed=31) + R(0, 470, W, 90, "#15121e")
    g += _ghost_text(200, 260, "×3.0", 34) + _ghost_text(520, 200, "×3.0", 26) + _ghost_text(610, 330, "×3.0", 22)
    g += mist(-40, 120, W + 80, 380, n=6, color="#6a4a98", op=.2, seed=31)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="half", brow="soft"), VIOL, side=1, s=1.3)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


def p32():
    h = 560
    g = mood_bg("dusk", h, seed=32) + loc_spill(W, h, seed=32, horizon=.45)
    g += G(_ribcage(0, 0), 400, 400, 1.3)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat"), None, x=400, s=.22, ground=520)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(4, 4, 92), (4, 16, 92)])


def p33():
    h = 560
    g = mood_bg("violet", h, seed=33) + R(0, 470, W, 90, "#15121e")
    g += G(_ribcage(0, 0), 400, 330, 1.1)
    g += _lantern(330, 520, 1.3, lit=True)
    g += _cr(330, 450, .6, scared=False, mood="happy")
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="closed"), None, x=500, s=.3, ground=500)
    return panel(h, g + s + vignette(W, h, .7), zone="top", at=[(4, 4, 92), (4, 16, 92)])


def p34():
    h = 540
    g = mood_bg("dusk", h, seed=34) + R(0, 0, W, h, "#2a2220")
    g += rglow(400, 270, 300, "#5a4a3a", .15)
    g += R(40, 60, 720, 420, "#c8b898", rx=160, op=.92, stroke="#5a4a3a", sw=3)
    g += T(400, 118, "GLITCH LOG", 30, "#3a2a20", anchor="middle", font="Georgia", weight="bold")
    for i, (n, t) in enumerate(((9, "old man, empty drawer"), (14, "woman humming"), (22, "don't tell Father"), (27, "child, green sleeve"), (31, "someone counting coins, crying"))):
        g += T(120, 160 + i * 36, f"#{n:02d}  {t}", 18, "#3a2a20", font="Georgia")
    g += cracks(400, 420, n=6, length=60, color="#3a2a20", seed=34, sw=1.6, spread=math.pi)
    return panel(h, g + vignette(W, h, .5), zone="bottom")


def p35():
    h = 520
    g = mood_bg("dusk", h, seed=35)
    g += R(0, 0, W, 90, "#16121e") + E(400, 60, 380, 60, "#0c0a16", op=.6)
    for x in (120, 290, 510, 680):
        g += P(f"M {x - 90} 520 Q {x} 60 {x + 90} 520", stroke="#2a2236", sw=10, op=.6)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="normal", brow="flat"), None, side=0)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p36():
    h = 560
    g = loc_black_water(W, h, seed=36, horizon=.55)
    g += R(280, 60, 240, 440, "#1a1628", stroke="#0a0812", sw=4) + C(400, 180, 90, "#2a2240", stroke="#0a0812", sw=4)
    g += C(400, 180, 60, "none", stroke="#8a5cff", sw=4, op=.7) + P("M 400 120 L 400 240 M 340 180 L 460 180", stroke="#8a5cff", sw=3, op=.6)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat"), None, x=400, s=.26, ground=500)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p37():
    h = 620
    g = loc_black_water(W, h, seed=37, horizon=.42)
    g += R(0, 60, W, 260, "#1a1428") + R(60, 90, 140, 220, "#2a2240", rx=6) + R(330, 90, 140, 220, "#2a2240", rx=6) + R(600, 90, 140, 220, "#2a2240", rx=6)
    for x in (130, 400, 670):
        g += C(x, 120, 22, "#8a5cff", op=.6, flt="glow2") + C(x, 120, 6, "#e8d8ff")
    for i in range(14):
        g += C(60 + i * 56, 380, 8, "#8a5cff", op=.6, flt="glow2")
    return panel(h, g + vignette(W, h, .5), zone="top")


def p38():
    h = 600
    g = mood_bg("fire", h, seed=38) + R(40, 40, 720, 500, "#2a1a14", rx=10, stroke="#5a3a20", sw=4)
    for i, x in enumerate((130, 240, 350, 460, 570, 680, 400)):
        y = 170 if i < 6 else 350
        g += P(f"M {x - 36} {y + 20} L {x - 20} {y - 20} L {x} {y - 6} L {x + 20} {y - 30} L {x + 36} {y + 20} Z", "#c9a050", stroke="#3a2a10", sw=2)
        g += E(x, y + 20, 22, 26, "#ff7a1a", op=.9, flt="glow2") + E(x, y + 20, 10, 14, "#ffe08a")
    g += P("M 40 470 Q 400 420 760 470 L 760 540 L 40 540 Z", "#3a2a18", op=.8)
    return panel(h, g + vignette(W, h, .5), zone="top")


def p39():
    h = 600
    g = mood_bg("violet", h, seed=39) + R(40, 40, 720, 520, "#1e1430", rx=10, stroke="#3a2a5a", sw=4)
    g += E(400, 220, 46, 56, "#9a7ad0") + P("M 340 290 Q 400 260 460 290 L 500 470 L 300 470 Z", "#3a2a5a")
    g += E(420, 430, 28, 16, "#c8c0d8") + P("M 380 430 Q 420 412 460 430", stroke="#c8c0d8", sw=6)
    for i in range(10):
        a = -0.9 + i * 0.2
        g += P(f"M 400 200 Q {400 + math.cos(a) * 220} {200 + math.sin(a) * 60 + 100} {400 + math.cos(a) * 380} {200 + math.sin(a) * 160 + 120}", stroke="#5a6aa8", sw=6, op=.35)
    g += R(0, 500, W, 100, "#0c0814", op=.6)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p40():
    h = 1000
    g = mood_bg("dusk", h, seed=40)
    g += R(0, 0, W, 420, "#2a1e3a") + E(400, 80, 500, 120, "#4a3a6a", op=.4, flt="blur14")
    g += rglow(400, 400, 260, "#e8e0ff", .25) + P("M 400 260 L 400 980", stroke="#e8e0ff", sw=40, op=.5, flt="glow2")
    g += P("M 400 260 L 400 980", stroke="#ffffff", sw=18, op=.85)
    g += E(400, 380, 28, 36, "#f4f0ff", op=.85, flt="glow2") + E(400, 380, 14, 20, "#ffffff")
    g += P("M 400 280 Q 395 320 400 340", stroke="#1a1228", sw=4) + P("M 395 230 L 402 268", stroke="#c9a5ff", sw=3)
    g += mist(-60, 700, W + 120, 300, n=8, color="#8a7aa8", op=.3, seed=40)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p41():
    h = 540
    g = mood_bg("dusk", h, seed=41) + R(0, 0, W, 40, "#0c0a16", op=.6)
    g += R(160, 490, 480, 30, "#1e1830", rx=10, stroke="#8a5cff", sw=2) + R(160, 490, 150, 30, "#8a5cff", rx=10, op=.5)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="normal", look=(0, -10)), None, side=0)
    return panel(h, g + s + vignette(W, h, .6), zone="top", at=[(60, 4, 36), (4, 86, 30)])


def p42():
    h = 560
    g = mood_bg("dusk", h, seed=42) + loc_spill(W, h, seed=42, horizon=.5)
    s = shot_back(JH, h, rim="#b48cff", x=400, s=1.4)[0]
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p43():
    h = 560
    g = mood_bg("violet", h, seed=43) + R(0, 470, W, 90, "#15121e")
    g += G(wail(.8), 300, 520, op=.45) + mist(-60, 360, W + 120, 200, n=6, color="#8a5cc0", op=.3, seed=43)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half"), VIOL, x=560, s=.3, ground=500)
    return panel(h, g + s + vignette(W, h, .6), zone="left", at=[(4, 4, 46), (4, 18, 46), (52, 4, 44)])


def p44():
    h = 560
    g = mood_bg("dusk", h, seed=44) + R(0, 0, W, 300, "#f0f0ff", op=.12) + rglow(560, 120, 220, "#ffffff", .4)
    g += G(_ribcage(0, 0), 400, 520, 1.0)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half", look=(-4, 4)), None, x=400, s=.36, ground=440)
    g += _cr(470, 430, .8, scared=False, mood="happy")
    return panel(h, g + s + vignette(W, h, .5), zone="top", at=[(4, 4, 46), (4, 16, 46), (52, 4, 44), (4, 60, 46)])


def p45():
    h = 500
    g = mood_bg("dusk", h, seed=45)
    s, z = shot_close(JH, h, dict(mouth="grit", eyes="dead", brow="flat"), None, side=-1)
    return panel(h, g + s + vignette(W, h, .6), zone="right", at=[(52, 6, 44), (52, 20, 44), (52, 36, 40)])


def p46():
    h = 500
    g = mood_bg("dawn", h, seed=46) + rglow(400, 520, 360, "#ffd0a0", .45)
    g += R(0, 380, W, 120, "#2a1e3a", op=.5)
    return panel(h, g + vignette(W, h, .4), zone="top")


def p47():
    h = 1000
    g = mood_bg("violet", h, seed=47)
    g += E(400, 620, 320, 200, "#05040a", op=.9, flt="blur14")
    g += P("M 150 980 Q 250 600 400 560 Q 560 600 650 980", fill="#0a0812", op=.9)
    g += P("M 400 300 L 400 560", stroke="#b48cff", sw=6, op=.7) + E(400, 540, 120, 60, "#7a5aff", op=.4, flt="glow2")
    g += speed_lines(400, 560, W, h, n=90, r0=160, color="#b48cff", op=.4, seed=47)
    s = shot_back(JH, h, rim="#b48cff", x=400, s=2.8)[0]
    return panel(h, g + s + vignette(W, h, .5), zone="top")


def p48():
    h = 560
    g = loc_black_water(W, h, seed=48, horizon=.45)
    g += G(hush(seam="#a673ff", with_mist=True), 400, 520 - 965 * .5, .5)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(4, 4, 46), (52, 4, 44)])


def p49():
    h = 560
    g = mood_bg("dusk", h, seed=49) + mist(-60, 180, W + 120, 360, n=7, color="#5a4a78", op=.25, seed=49)
    g += _lantern(400, 470, 1.6, lit=True)
    g += _cr(400, 430, .9, scared=False)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p50():
    h = 620
    g = mood_bg("rain", h, seed=50) + rain(W, h, n=60, color="#b8c8e6", op=.25, seed=50)
    g += E(400, 600, 280, 40, "#05040a", op=.9, flt="blur6")
    g += P("M 120 610 Q 260 570 400 600 Q 540 630 680 600", stroke="#0a0812", sw=24, op=.8)
    s, z = shot_hero(JH, JF, h, dict(mouth="flat", eyes="half"), None, x=400)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p51():
    h = 560
    g = mood_bg("dusk", h, seed=51)
    g += _lantern(400, 560, 1.3, lit=True) + _cr(400, 500, .7, scared=False)
    s, z = shot_hand(h, pose="open", x=400, y=290, s=3.0)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p52():
    h = 540
    g = mood_bg("lake", h, seed=52)
    for i, x in enumerate((0, 150, 300, 480, 640)):
        g += R(x, 300 + (i % 2) * 40, 170, 300, "#141028", stroke="#0a0812", sw=2)
    g += P("M 60 300 Q 300 180 720 260", stroke="#2a2238", sw=12, op=.9)
    g += speed_lines(430, 330, W, h, n=40, r0=120, color="#b48cff", op=.3, seed=52)
    g += G(murmur(0, facing=1) if False else _cr(0, 0, 1), 0, 0)
    g += P("M 300 350 Q 380 250 480 300", stroke="#2a1450", sw=4, op=.8)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat"), VIOL, x=430, s=.3, ground=420)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p53():
    h = 1000
    g = mood_bg("violet", h, seed=53) + R(0, 620, W, 380, "#0a0814")
    g += rglow(400, 520, 420, "#ffffff", .55) + E(400, 560, 340, 380, "#ffffff", op=.85, flt="blur14")
    g += E(400, 560, 260, 300, "#f4f8ff", op=.95)
    g += repeat(_jitter(0, 0, .5, op=.9), [(x, 640 + (i % 3) * 30, .8 + (i % 4) * .08) for i, x in enumerate(range(40, 780, 46))])
    g += speed_lines(400, 520, W, h, n=80, r0=230, color="#ffffff", op=.25, seed=53)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 92), (4, 16, 92)])


def p54():
    h = 560
    g = mood_bg("violet", h, seed=54) + rglow(400, 240, 240, "#ffffff", .3)
    pos = [(60 + i * 90 + (j % 2) * 40, 300 + j * 60, .55 + (i % 3) * .05, (i + j) % 2 == 0) for j in range(3) for i in range(8)]
    g += repeat(murmur_skull(), pos)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p55():
    h = 560
    g = mood_bg("violet", h, seed=55) + mist(-60, 120, W + 120, 400, n=12, color="#8a6ac0", op=.4, seed=55)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="half"), VIOL, side=1, s=1.3)
    g += mist(200, 200, 400, 340, n=6, color="#c0b0e0", op=.35, seed=56)
    g += _lantern(260, 560, .9, lit=True)
    return panel(h, g + s + vignette(W, h, .6), zone="left", at=[(4, 4, 46), (4, 18, 46)])


def p56():
    h = 560
    g = mood_bg("violet", h, seed=56) + mist(-60, 120, W + 120, 360, n=8, color="#8a6ac0", op=.35, seed=56)
    g += G(wail(1.2), 260, 560)
    g += _cr(560, 500, .4, scared=True)
    return panel(h, g + vignette(W, h, .6), zone="right")


def p57():
    h = 560
    g = mood_bg("dusk", h, seed=57) + R(440, 0, 360, h, "#e8ecf8", op=.8) + rglow(600, 280, 200, "#ffffff", .5)
    g += P("M 480 0 Q 450 280 500 560", stroke="#ffffff", sw=18, op=.7, flt="glow2")
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half"), None, x=260, s=.4, ground=520)
    return panel(h, g + s + vignette(W, h, .5), zone="top", at=[(52, 4, 44), (52, 16, 44)])


def p58():
    h = 480
    g = mood_bg("dusk", h, seed=58) + rglow(400, 240, 300, "#ffffff", .25)
    s, z = shot_eyes(JH, h, dict(mouth="flat", eyes="normal"), COLD)
    g += P("M 0 120 Q 400 60 800 120", stroke="#ffffff", sw=8, op=.4, flt="glow2")
    return panel(h, g + s + vignette(W, h, .6), zone="bottom", at=[(4, 4, 46), (4, 16, 46)])


def p59():
    h = 480
    g = mood_bg("white", h, seed=59) + rglow(400, 200, 260, "#ffffff", .4)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="half", look=(-3, 4)), COLD, side=-1)
    return panel(h, g + s + vignette(W, h, .5), zone="right", at=[(52, 10, 44), (52, 24, 44)])
