"""Chapter 2 'Silt': Jonah (in Wren's exile body) in the Spill. 60 panels, p1()..p60()."""
from chapter_kit import *  # noqa: F401,F403
from shots import *  # noqa: F401,F403
from locations import loc_spill, loc_black_water

JH = "wren_tunic"     # Jonah's head in Wren's exile body
JF = "wren_exile"     # Jonah's figure in Wren's exile body


def _lit(mood):
    return light_for(mood)


def _m(x, ground, s, facing=-1):
    """A Murmur placed with its feet at (x, ground)."""
    return G(murmur(s, facing=facing), x, ground)


def p1():
    h = 600
    g = mood_bg("violet", h, seed=1) + rglow(W * .5, h * .45, 380, "#8a5cff", .30)
    g += mist(-60, 120, W + 120, 360, n=7, color="#7a5aa8", op=.30, seed=3)
    return panel(h, g, at=[(9, 20, 82)])


def p2():
    h = 640
    g = loc_black_water(W, h, seed=2, horizon=.42)
    g += R(40, 200, 380, 220, "#05030c", rx=14, op=.85, stroke="#8a5cff", sw=2)
    g += E(330, 320, 26, 12, "none", stroke="#b48cff", sw=2, op=.8) + E(330, 320, 56, 22, "none", stroke="#b48cff", sw=1.5, op=.45)
    s, z = shot_bust(JH, h, dict(mouth="flat", look=(-6, 0)), VIOL, side=1, s=1.3)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p3():
    h = 600
    g = loc_spill(W, h, seed=3, horizon=.6) + notes(360, 280, n=9, spread=230, seed=5)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half", look=(-4, -6)), None, x=520, s=.5, ground=h * .9)
    return panel(h, g + s + vignette(W, h, .7), zone="top")


def p4():
    h = 560
    g = loc_spill(W, h, seed=4, horizon=.4)
    g += R(90, 300, 620, 30, "#120a1e", rx=15, stroke="#4a2a7a", sw=2) + R(90, 300, 100, 30, "#8a5cff", rx=15, flt="glow")
    s, z = shot_hand(h, pose="relaxed", x=460, y=300, s=3.0, lit=VIOL)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p5():
    h = 600
    g = loc_spill(W, h, seed=5, horizon=.5)
    s, z = shot_close(JH, h, dict(mouth="flat", look=(-4, 2)), None, side=1)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


def p6():
    h = 640
    g = loc_spill(W, h, seed=6, horizon=.3)
    g += R(40, 260, 740, 260, "#c8a58c", rx=120, stroke="#3a2a3a", sw=3)
    g += cracks(400, 360, n=9, length=120, color="#8a5cff", seed=11, sw=2.2, spread=math.pi)
    g += E(330, 360, 44, 28, "#7a5aff", op=.55, flt="glow2")
    s, z = shot_hand(h, pose="open", x=400, y=340, s=3.0, lit=VIOL)
    return panel(h, g + s + vignette(W, h, .7), zone="top")


def p7():
    h = 600
    g = loc_black_water(W, h, seed=7, horizon=.45) + G(iron_tag(0, 0, .9), 560, 520)
    s, z = shot_bust(JH, h, dict(mouth="flat", brow="soft", look=(-4, 10)), _lit("lake"), side=-1, s=1.4)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p8():
    h = 480
    g = loc_spill(W, h, seed=8, horizon=.62)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat"), None, x=300, s=.33, ground=440)
    return panel(h, g + s + vignette(W, h, .5), zone="top")


def p9():
    h = 600
    g = mood_bg("screen", h, seed=9) + rglow(W * .72, h * .25, 140, "#6fb8ff", .25)
    g += R(0, 430, W, 170, "#0e1020") + R(0, 330, 220, 110, "#161a30", rx=10)
    g += phone(640, 400, 90, 150, screen="", rot=-8)
    s, z = shot_close("lily17", h, dict(eyes="wide", mouth="tiny", brow="worried", hl=False), MON, side=-1)
    return panel(h, g + s + vignette(W, h, .6), zone="right")


def p10():
    h = 380
    g = loc_spill(W, h, seed=10, horizon=.5)
    s, z = shot_eyes(JH, h, dict(cracks=True, brow="sharp", mouth="grit", glow="#b48cff", eyes="wide"), VIOL)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom")


def p11():
    h = 520
    g = loc_spill(W, h, seed=11, horizon=.55) + mist(-80, 180, W + 160, 300, n=8, color="#8a5cc0", op=.35, seed=11)
    g += _m(120, 400, .5, 1) + _m(230, 360, .45, 1) + _m(600, 400, .5, -1) + _m(690, 360, .45, -1) + _m(520, 350, .4, -1)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat"), None, x=400, s=.2, ground=420)
    return panel(h, g + s + vignette(W, h, .5), zone="top")


def p12():
    h = 600
    g = loc_spill(W, h, seed=12, horizon=.5)
    s, z = shot_close(JH, h, dict(eyes="dead", mouth="flat", sweat=True), None, side=0)
    return panel(h, g + s + vignette(W, h, .7), zone=z)


def p13():
    h = 680
    g = loc_spill(W, h, seed=13, horizon=.45) + speed_lines(400, 340, W, h, n=60, r0=150, color="#b48cff", op=.3, seed=13)
    g += _m(100, 600, .55, 1) + _m(210, 560, .5, 1) + _m(20, 520, .45, 1)
    s, z = shot_hero(JH, JF, h, dict(eyes="pin", mouth="open"), VIOL, x=470)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p14():
    h = 640
    g = loc_spill(W, h, seed=14, horizon=.35) + speed_lines(420, 320, W, h, n=50, r0=130, color="#e8e0f4", op=.3, seed=14)
    g += _m(200, 600, 1.05, 1) + mud_splash(330, 430, 150, seed=14)
    s, z = shot_bust(JH, h, dict(mouth="grit", eyes="pin", brow="angry"), VIOL, side=1, s=1.4)
    imp, _ = shot_impact(h, cx=400, cy=300, col="#e8e0f4")
    return panel(h, g + imp + s + vignette(W, h, .5), zone=z)


def p15():
    h = 560
    g = loc_spill(W, h, seed=15, horizon=.55) + mud_splash(560, 420, 90, seed=15)
    s, z = shot_bust(JH, h, dict(mouth="flat", brow="flat", eyes="half"), None, side=-1, s=1.2)
    return panel(h, g + dutch(s, h, -18) + vignette(W, h, .7), zone="top")


def p16():
    h = 760
    g = mood_bg("night", h, seed=16) + R(0, 0, W, 170, "#16141e") + R(0, 150, W, 16, "#2a2632")
    s, z = shot_close(JH, h, dict(eyes="pin", mouth="flat", cracks=True), NIGHT, side=-1)
    return panel(h, g + s + R(0, 440, W, h - 440, "#050409", op=.6) + vignette(W, h, .8), zone=z)


def p17():
    h = 720
    g = loc_spill(W, h, seed=17, horizon=.5) + rglow(W * .5, 80, 260, "#c9a5ff", .35)
    g += _m(130, 380, .42, 1) + _m(400, 330, .4, -1) + _m(640, 390, .38, 1)
    s, z = shot_wide(JH, JF, h, dict(eyes="normal", mouth="flat"), None, x=400, s=.34, ground=680)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p18():
    h = 380
    g = loc_spill(W, h, seed=18, horizon=.4) + R(0, 0, W, h, "#000", op=.35)
    g += _m(230, 300, .5, -1) + _m(170, 300, .45, -1)
    s, z = shot_eyes(JH, h, dict(eyes="pin"), None)
    return panel(h, g + s + vignette(W, h, .7), zone="bottom")


def p19():
    h = 600
    g = loc_spill(W, h, seed=19, horizon=.7) + rglow(W * .5, h * .55, 220, "#8a5cff", .18)
    g += cracks(400, 360, n=6, length=60, color="#8a5cff", seed=19, sw=1.6, spread=math.tau)
    s, z = shot_hand(h, pose="open", x=400, y=300, s=3.4, lit=VIOL)
    return panel(h, g + s + vignette(W, h, .7), zone="top")


def p20():
    h = 600
    g = loc_spill(W, h, seed=20, horizon=.55)
    g += _m(300, 520, .9, 1) + E(560, 500, 30, 20, "#4a3a2a") + C(585, 490, 5, "#fff", flt="glow")
    g += R(40, 40, 720, 4, "#8a5cff", op=.6) + R(40, 40, 4, 140, "#8a5cff", op=.6)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p21():
    h = 560
    g = loc_spill(W, h, seed=21, horizon=.7) + R(380, 380, 260, 20, "#3a2a20", rx=4, stroke="#1a140e", sw=2)
    s, z = shot_hand(h, pose="hold", x=470, y=390, s=2.6)
    return panel(h, g + s + vignette(W, h, .7), zone="top")


def p22():
    h = 600
    g = loc_spill(W, h, seed=22, horizon=.5) + _m(600, 560, .9, -1)
    s, z = shot_close(JH, h, dict(brow="sharp", mouth="flat", eyes="half", glow="#b48cff"), VIOL, side=-1)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p23():
    h = 640
    g = loc_spill(W, h, seed=23, horizon=.4) + speed_lines(400, 340, W, h, n=50, r0=140, color="#b48cff", op=.3, seed=23)
    g += _m(580, 600, 1.0, -1)
    s, z = shot_hero(JH, JF, h, dict(mouth="flat", eyes="pin"), VIOL, x=280)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p24():
    h = 640
    g = loc_spill(W, h, seed=24, horizon=.45) + _m(420, 610, .95, -1)
    s, z = shot_bust(JH, h, dict(eyes="pin", mouth="grit"), VIOL, side=-1, s=1.2)
    imp, _ = shot_impact(h, cx=420, cy=520, col="#e8e0f4")
    return panel(h, g + imp + s + vignette(W, h, .6), zone=z)


def p25():
    h = 560
    g = loc_spill(W, h, seed=25, horizon=.6) + rglow(W * .5, h * .5, 260, "#ff9a3a", .3)
    g += particles(0, 0, W, h, n=30, color="#ffb35a", rmax=2.2, seed=25) + knot(400, 320, 70, color="#b78cff", seed=25)
    s, z = shot_hand(h, pose="hold", x=400, y=330, s=2.2, lit=FIRE)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom")


def p26():
    h = 1100
    g = R(0, 0, W, h, "#06040c")
    for i, y in enumerate((60, 330, 600, 870)):
        g += G(loc_spill(720, 230, seed=26 + i, horizon=.5), 40, y)
        g += R(40, y, 720, 230, "none", rx=12, stroke="#3a2a5a", sw=2)
        g += _m(200 + i * 40, y + 215, .22 + i * .02, 1 if i % 2 == 0 else -1)
        g += fig(JH, JF, 560, y + 215, .2, expr=dict(mouth="flat", eyes="pin"))
    return panel(h, g + vignette(W, h, .7), zone="top")


def p27():
    h = 600
    g = loc_spill(W, h, seed=27, horizon=.6)
    g += E(200, 470, 120, 30, "#14101c") + R(150, 380, 100, 90, "#2a2430", rx=10) + E(200, 360, 40, 50, "#3a3440")
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="normal", look=(-3, 2)), None, side=1, s=1.4)
    return panel(h, g + s + vignette(W, h, .7), zone=z)


def p28():
    h = 560
    g = loc_spill(W, h, seed=28, horizon=.5) + rglow(W * .5, h * .45, 260, "#8a5cff", .14) + R(0, 0, W, h, "#000", op=.2)
    return panel(h, g, zone="bottom", at=[(9, 10, 82)])


def p29():
    h = 620
    g = loc_spill(W, h, seed=29, horizon=.6)
    for i, r in enumerate((90, 180, 290, 420)):
        g += E(400, 300, r, r * .6, "none", stroke="#b48cff", sw=2.2, op=.8 - i * .15)
    s, z = shot_close(JH, h, dict(mouth="open", eyes="wide", brow="sharp"), VIOL, side=0)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p30():
    h = 720
    g = loc_black_water(W, h, seed=30, horizon=.5) + mist(-50, 420, W + 100, 260, n=6, color="#7a5aa8", op=.3, seed=30)
    g += R(0, 520, W, 60, "#0a0710") + R(40, 580, 720, 140, "#07050b", rx=6)
    g += G(wail(.85), 400, 600)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p31():
    h = 420
    g = loc_spill(W, h, seed=31, horizon=.55) + R(560, 0, 140, 420, "#1c1428", rx=6) + G(wail(.35), 700, 400)
    s, z = shot_hand(h, pose="hold", x=490, y=260, s=2.4)
    return panel(h, g + s + vignette(W, h, .7), zone="top")


def p32():
    h = 640
    g = loc_spill(W, h, seed=32, horizon=.45) + R(60, 180, 130, 460, "#1c1428", rx=6, stroke="#3a2a5a", sw=2)
    g += G(wail(.8), 620, 610)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="half", look=(4, 0)), VIOL, side=-1)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p33():
    h = 380
    g = loc_spill(W, h, seed=33, horizon=.5) + G(wail(.5), 170, 380)
    s, z = shot_eyes(JH, h, dict(eyes="normal", mouth="flat"), None)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom")


def p34():
    h = 600
    g = loc_spill(W, h, seed=34, horizon=.5) + rglow(W * .5, h * .4, 280, "#8a5cff", .18)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="normal"), VIOL, side=0)
    g += particles(0, 180, W, 300, n=20, color="#c9a5ff", rmax=1.6, seed=34)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p35():
    h = 560
    g = loc_spill(W, h, seed=35, horizon=.5) + rglow(W * .5, h * .5, 300, "#8a5cff", .18)
    g += "".join(E(120 + i * 70, 300 + (i % 2) * 14, 22, 12, "none", stroke="#b48cff", sw=3) for i in range(9))
    s, z = shot_hand(h, pose="fist", x=400, y=320, s=2.8, lit=VIOL)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p36():
    h = 560
    g = loc_spill(W, h, seed=36, horizon=.5)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="normal", brow="flat"), None, side=0)
    return panel(h, g + s + vignette(W, h, .7), zone=z)


def p37():
    h = 640
    g = loc_spill(W, h, seed=37, horizon=.45) + R(160, 0, 250, 640, "#1c1428", rx=6) + mud_splash(380, 300, 230, seed=37)
    g += G(wail(.9), 620, 610)
    imp, _ = shot_impact(h, cx=380, cy=300, col="#e8e0f4")
    return panel(h, g + imp + vignette(W, h, .5), zone="bottom")


def p38():
    h = 640
    g = loc_spill(W, h, seed=38, horizon=.4) + rglow(W * .5, h * .5, 300, "#8a5cff", .15)
    g += G(wail(.85), 590, 610)
    s, z = shot_wide(JH, JF, h, dict(eyes="pin", mouth="flat"), None, x=260, s=.5, ground=600)
    g += R(40, 60, 330, 120, "#05030a", rx=10, op=.7, stroke="#8a5cff", sw=2)
    return panel(h, g + s + vignette(W, h, .6), zone="bottom")


def p39():
    h = 640
    g = loc_spill(W, h, seed=39, horizon=.45) + speed_lines(400, 320, W, h, n=50, r0=140, color="#e8e0f4", op=.3, seed=39)
    s, z = shot_hero(JH, JF, h, dict(eyes="pin", mouth="grit"), VIOL, x=400)
    g += mud_splash(480, 380, 170, seed=39)
    return panel(h, g + dutch(s, h, -12) + vignette(W, h, .5), zone=z)


def p40():
    h = 600
    g = loc_spill(W, h, seed=40, horizon=.6) + rglow(W * .5, h * .5, 300, "#8a5cff", .15)
    g += R(0, 500, W, 100, "#0a0710") + R(260, 480, 240, 40, "#0a0710", rx=6)
    g += G(wail(.8), 160, 580)
    s, z = shot_wide(JH, JF, h, dict(eyes="wide", mouth="open"), None, x=520, s=.42, ground=580)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p41():
    h = 720
    g = loc_black_water(W, h, seed=41, horizon=.45) + rglow(W * .5, h * .4, 320, "#8a5cff", .18)
    g += R(0, 560, W, 160, "#07050b") + R(0, 520, 300, 60, "#0a0710") + R(480, 540, 320, 70, "#0a0710")
    g += G(wail(.8), 300, 560) + fig(JH, JF, 500, 300, .34, expr=dict(eyes="pin", mouth="grit"), lit=_lit("violet"))
    imp, _ = shot_impact(h, cx=400, cy=400, col="#e8e0f4")
    return panel(h, g + imp + vignette(W, h, .6), zone="top")


def p42():
    h = 380
    g = loc_spill(W, h, seed=42, horizon=.5) + rglow(400, 190, 220, "#b48cff", .25)
    s, z = shot_eyes(JH, h, dict(eyes="dead", mouth="flat", glow="#b48cff"), VIOL)
    return panel(h, g + s + vignette(W, h, .5), zone="bottom")


def p43():
    h = 600
    g = loc_black_water(W, h, seed=43, horizon=.45) + mud_splash(400, 360, 200, seed=43)
    g += E(400, 470, 220, 40, "none", stroke="#8a5cff", sw=2, op=.5)
    return panel(h, g + vignette(W, h, .5), zone="top")


def p44():
    h = 600
    g = loc_black_water(W, h, seed=44, horizon=.4)
    g += E(400, 300, 120, 150, "#ece6f4", op=.95, flt="glow2")
    g += E(360, 280, 30, 36, "#05030a") + E(440, 280, 30, 36, "#05030a") + E(400, 380, 52, 64, "#05030a")
    g += E(400, 300, 170, 200, "none", stroke="#b48cff", sw=2, op=.4)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


def p45():
    h = 640
    g = loc_black_water(W, h, seed=45, horizon=.35) + C(400, 430, 14, "#b48cff", flt="glow")
    s, z = shot_bust(JH, h, dict(eyes="half", mouth="flat"), _lit("lake"), side=1, s=1.2)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


def p46():
    h = 640
    g = loc_spill(W, h, seed=46, horizon=.6) + R(200, 200, 400, 300, "#3a5a3a", rx=60, stroke="#1a2a1a", sw=3)
    g += R(360, 180, 80, 20, "#2a3a2a", rx=6)
    s, z = shot_hand(h, pose="hold", x=400, y=330, s=2.0, skin="#f0d2bc")
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p47():
    h = 620
    g = loc_black_water(W, h, seed=47, horizon=.42) + E(400, 430, 110, 28, "#1c1428", op=.9)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", eyes="half", look=(0, 8)), _lit("lake"), x=400, s=.42, ground=440)
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p48():
    h = 560
    g = loc_spill(W, h, seed=48, horizon=.6) + R(80, 40, 640, 480, "#e2d3b4", rx=6, stroke="#5a4a3a", sw=3, op=.85)
    g += P("M 120,120 H 680 M 120,220 H 680 M 120,320 H 680", stroke="#8a7a6a", sw=1.5, op=.7)
    g += P("M 140,360 Q 200,340 260,366 T 380,360", stroke="#4a3a2a", sw=2) + E(330, 260, 28, 6, "#4a3a2a", op=.4)
    return panel(h, g, zone="bottom")


def p49():
    h = 560
    g = loc_spill(W, h, seed=49, horizon=.6) + R(120, 180, 560, 300, "#e2d3b4", rx=6, stroke="#5a4a3a", sw=3, op=.85)
    g += E(330, 330, 60, 40, "#4a3a2a", op=.6)
    s, z = shot_hand(h, pose="relaxed", x=330, y=340, s=3.0)
    return panel(h, g + s + vignette(W, h, .7), zone="top")


def p50():
    h = 580
    g = loc_spill(W, h, seed=50, horizon=.5)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="half", brow="flat"), None, side=0)
    return panel(h, g + s + vignette(W, h, .7), zone=z)


def p51():
    h = 1000
    g = loc_black_water(W, h, seed=51, horizon=.5) + _m(180, 640, 1.0, 1) + mud_splash(180, 560, 140, seed=51)
    s, z = shot_back(JH, h, rim="#b48cff", x=460, s=1.6)
    g += speed_lines(400, 500, W, h, n=40, r0=160, color="#e8e0f4", op=.2, seed=51)
    return panel(h, g + s + vignette(W, h, .5), zone="top")


def p52():
    h = 600
    g = loc_spill(W, h, seed=52, horizon=.5) + rglow(W * .5, h * .4, 320, "#ffd56b", .18)
    g += knot(400, 330, 90, color="#b78cff", seed=52)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p53():
    h = 1000
    g = loc_spill(W, h, seed=53, horizon=.45) + rglow(W * .5, h * .42, 380, "#8a5cff", .45)
    s, z = shot_close(JH, h, dict(eyes="wide", mouth="grit", glow="#b48cff", cracks=True), VIOL, side=0)
    imp, _ = shot_impact(h, cx=400, cy=h * .42, col="#b48cff")
    plates = P("M 180,640 L 250,560 L 290,700 Z M 620,640 L 560,560 L 520,700 Z", fill="#0a0710", stroke="#8a5cff", sw=2)
    return panel(h, g + imp + s + plates + vignette(W, h, .5), zone=z)


def p54():
    h = 560
    g = loc_spill(W, h, seed=54, horizon=.55) + R(420, 430, 220, 40, "#0a0710", rx=18, op=.8)
    s, z = shot_bust(JH, h, dict(mouth="flat", eyes="half", look=(0, 10)), None, side=-1, s=1.4)
    return panel(h, g + s + vignette(W, h, .7), zone=z)


def p55():
    h = 460
    g = loc_spill(W, h, seed=55, horizon=.6) + rglow(W * .5, h * .6, 200, "#8a5cff", .2) + R(0, 360, W, 100, "#0c0a14")
    g += G(crumb(2.2, scared=True, mood=None), 400, 380)
    return panel(h, g + vignette(W, h, .6), zone="top")


def p56():
    h = 620
    g = loc_spill(W, h, seed=56, horizon=.6) + G(crumb(2.0, scared=True, mood=None), 330, 520)
    s, z = shot_hand(h, pose="open", x=540, y=300, s=2.6, skin="#2a2430")
    return panel(h, g + s + vignette(W, h, .6), zone="top")


def p57():
    h = 620
    g = loc_spill(W, h, seed=57, horizon=.6)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="half"), None, side=-1)
    g += G(crumb(1.5, scared=True, mood=None), 600, 560)
    return panel(h, g + s + vignette(W, h, .7), zone=z)


def p58():
    h = 460
    g = R(0, 0, W, h, "#06040c")
    for i, x in enumerate((6, 273, 540)):
        g += G(loc_spill(254, 448, seed=58 + i, horizon=.6), x, 6)
        g += R(x, 6, 254, 448, "none", rx=6, stroke="#3a2a5a", sw=1.5)
    g += fig(JH, JF, 133, 400, .22, expr=dict(mouth="flat")) + G(crumb(.5), 170, 420)
    g += fig(JH, JF, 400, 400, .22, expr=dict(mouth="flat")) + G(crumb(.5), 440, 420)
    g += fig(JH, JF, 667, 400, .22, expr=dict(mouth="flat")) + G(crumb(.5), 700, 420)
    return panel(h, g + vignette(W, h, .5), zone="top")


def p59():
    h = 600
    g = loc_spill(W, h, seed=59, horizon=.55)
    s, z = shot_close(JH, h, dict(mouth="flat", eyes="half", look=(-3, 4)), None, side=-1)
    g += G(crumb(1.7, scared=False, mood="curious"), 640, 560)
    return panel(h, g + s + vignette(W, h, .7), zone="right")


def p60():
    h = 560
    g = loc_spill(W, h, seed=60, horizon=.62) + rglow(400, 330, 200, "#b48cff", .12)
    s, z = shot_wide(JH, JF, h, dict(mouth="flat", brow="soft", eyes="normal"), _lit("violet"), x=400, s=.34, ground=480)
    return panel(h, g + s + G(crumb(.42, scared=False, mood="happy"), 436, 232) + vignette(W, h, .6), zone="top")
