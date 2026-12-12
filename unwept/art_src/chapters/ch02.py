"""Chapter 2 'Silt': Jonah (in Wren's exile body) in the Spill. 60 panels, p1()..p60()."""
from chapter_kit import *  # noqa: F401,F403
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
    g = mood_bg("lake", h, seed=2) + rglow(330, 330, 240, "#b48cff", .18)
    g += R(60, 230, 330, 210, "#05030c", rx=14, op=.85, stroke="#8a5cff", sw=2)
    g += E(400, 340, 26, 12, "none", stroke="#b48cff", sw=2, op=.8) + E(400, 340, 56, 22, "none", stroke="#b48cff", sw=1.5, op=.45)
    g += hd(JH, 560, 430, 1.15, dict(mouth="flat", look=(-6, 0)), _lit("lake"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p3():
    h = 600
    g = mood_bg("dusk", h, seed=3) + rglow(W * .45, h * .4, 260, "#ffd56b", .10)
    g += notes(330, 300, n=9, spread=240, seed=5, col="#ffd56b")
    g += hd(JH, 470, 420, 1.2, dict(mouth="flat", eyes="half", look=(-6, -8)), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p4():
    h = 560
    g = mood_bg("dusk", h, seed=4) + rglow(W * .5, h * .55, 300, "#8a5cff", .22)
    g += R(90, 300, 620, 30, "#120a1e", rx=15, stroke="#4a2a7a", sw=2)
    g += R(90, 300, 620 * .04 * 4, 30, "#8a5cff", rx=15, flt="glow")
    g += C(90 + 620 * .16, 315, 10, "#e4d4ff", flt="glow2")
    g += P("M 420,140 Q 430,250 450,300", stroke="#2a1a3a", sw=18) + E(450, 300, 30, 22, "#2a1a3a")
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p5():
    h = 600
    g = mood_bg("dusk", h, seed=5)
    g += hd(JH, 520, 400, 1.3, dict(mouth="flat", look=(-4, 2)), None)
    g += rglow(470, 300, 200, "#8a5cff", .18)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p6():
    h = 640
    g = mood_bg("dusk", h, seed=6)
    arm = R(90, 230, 620, 230, "#c8a58c", rx=110, stroke="#3a2a3a", sw=3)
    g += arm + cracks(400, 345, n=9, length=120, color="#8a5cff", seed=11, sw=2.2, spread=math.pi)
    g += E(330, 340, 40, 26, "#7a5aff", op=.55, flt="glow2") + E(330, 340, 16, 10, "#d8c8ff", op=.9)
    g += P("M 300,360 Q 380,470 330,520", stroke="#1a0c24", sw=34) + E(330, 520, 40, 22, "#1a0c24")
    g += vignette(W, h, .75)
    return panel(h, g, zone="top")


def p7():
    h = 600
    g = mood_bg("lake", h, seed=7) + rglow(W * .5, h * .4, 280, "#5a6aff", .14)
    g += hd(JH, 420, 300, 1.3, dict(mouth="flat", brow="soft", look=(0, 8)), _lit("lake"))
    g += iron_tag(470, 540, 1.1, rot=-12)
    g += vignette(W, h, .65)
    return panel(h, g, zone="top")


def p8():
    h = 480
    g = loc_spill(W, h, seed=8, horizon=.62)
    g += fig(JH, JF, 300, 440, .30, expr=dict(mouth="flat"), lit=_lit("dusk"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


def p9():
    h = 600
    g = mood_bg("screen", h, seed=9) + rglow(W * .72, h * .25, 140, "#6fb8ff", .25)
    g += R(0, 430, W, 170, "#0e1020") + R(60, 340, 260, 110, "#161a30", rx=10)
    g += phone(600, 390, 90, 150, screen="", rot=-8)
    g += hd("lily17", 340, 300, 1.25, dict(eyes="wide", mouth="tiny", brow="worried", hl=False), _lit("screen"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p10():
    h = 640
    g = mood_bg("violet", h, seed=10) + rglow(W * .5, h * .4, 300, "#8a5cff", .25)
    g += hd(JH, 400, 300, 1.8, dict(cracks=True, brow="sharp", mouth="grit", glow="#b48cff"), _lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p11():
    h = 520
    g = mood_bg("violet", h, seed=11) + mist(-80, 180, W + 160, 300, n=8, color="#8a5cc0", op=.35, seed=11)
    g += _m(120, 400, .5, 1) + _m(230, 360, .45, 1)
    g += fig(JH, JF, 400, 470, .18, expr=dict(mouth="flat"), lit=_lit("violet"))
    g += _m(600, 400, .5, -1) + _m(690, 360, .45, -1) + _m(520, 350, .4, -1)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


def p12():
    h = 600
    g = mood_bg("dusk", h, seed=12)
    g += hd(JH, 400, 330, 1.5, dict(eyes="dead", mouth="flat", sweat=True), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="bottom")


def p13():
    h = 680
    g = mood_bg("violet", h, seed=13) + speed_lines(400, 360, W, h, n=70, r0=160, color="#b48cff", op=.35, seed=13)
    g += _m(120, 600, .55, 1) + _m(230, 560, .5, 1) + _m(40, 520, .45, 1)
    g += fig(JH, JF, 440, 640, .62, expr=dict(eyes="pin", mouth="open"), lit=_lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p14():
    h = 640
    g = mood_bg("violet", h, seed=14) + speed_lines(420, 320, W, h, n=60, r0=140, color="#e8e0f4", op=.3, seed=14)
    g += _m(230, 600, 1.05, 1) + mud_splash(380, 430, 150, seed=14)
    g += hd(JH, 520, 330, 1.25, dict(mouth="grit", eyes="pin", brow="angry"), _lit("violet"))
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


def p15():
    h = 560
    g = mood_bg("dusk", h, seed=15)
    g += hd(JH, 380, 300, 1.2, dict(mouth="flat", brow="flat", eyes="half"), None, rot=-22)
    g += mud_splash(560, 420, 90, seed=15)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top", at=[None])


def p16():
    h = 760
    g = mood_bg("night", h, seed=16)
    g += R(0, 0, W, 170, "#16141e") + R(0, 150, W, 16, "#2a2632")
    g += hd(JH, 400, 320, 1.0, dict(eyes="pin", mouth="flat", cracks=True), _lit("night"))
    g += R(0, 440, W, h - 440, "#050409", op=.6)
    g += vignette(W, h, .8)
    return panel(h, g, zone="bottom")


def p17():
    h = 720
    g = mood_bg("violet", h, seed=17) + rglow(W * .5, 80, 260, "#c9a5ff", .35)
    g += _m(130, 380, .42, 1) + _m(400, 330, .4, -1) + _m(640, 390, .38, 1)
    g += hd(JH, 400, 560, 1.0, dict(eyes="normal", look=(0, -6), mouth="flat"), _lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p18():
    h = 620
    g = mood_bg("dusk", h, seed=18)
    g += R(0, 0, W, h, "#000", op=.35)
    g += R(300, 0, 200, 230, "#0c0a14")
    g += E(360, 400, 30, 22, "#120a18") + C(348, 392, 4, "#fff") + C(372, 392, 4, "#fff")
    g += _m(230, 520, .5, -1) + _m(160, 520, .45, -1)
    g += hd(JH, 420, 180, 0.7, dict(eyes="pin"), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="bottom")


def p19():
    h = 600
    g = mood_bg("dusk", h, seed=19) + rglow(W * .5, h * .55, 220, "#8a5cff", .18)
    g += R(200, 200, 400, 200, "#0a0812", rx=60)
    g += P("M 360,340 q 20,-60 40,-90 q 6,-16 14,0 q 6,20 -2,60", fill="#1a1426", stroke="#8a5cff", sw=3)
    g += cracks(400, 360, n=6, length=60, color="#8a5cff", seed=19, sw=1.6, spread=math.tau)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p20():
    h = 600
    g = mood_bg("violet", h, seed=20)
    g += _m(330, 470, .8, 1) + R(560, 340, 60, 40, "#2a2330", rx=18) + C(600, 360, 6, "#c9a5ff", flt="glow")
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p21():
    h = 560
    g = mood_bg("dusk", h, seed=21) + silt_ground(W, h, h * .7, seed=21)
    g += R(380, 380, 260, 20, "#3a2a20", rx=4, stroke="#1a140e", sw=2)
    g += G(iron_tag(0, 0, 0.1), 0, 0) if False else ""
    g += hd(JH, 280, 320, 1.1, dict(mouth="flat", eyes="half", look=(4, 6)), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p22():
    h = 600
    g = mood_bg("violet", h, seed=22) + rglow(W * .6, h * .4, 240, "#8a5cff", .2)
    g += _m(560, 560, .9, -1)
    g += hd(JH, 300, 320, 1.4, dict(mouth="flat", brow="sharp", eyes="half", glow="#b48cff"), _lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p23():
    h = 640
    g = mood_bg("violet", h, seed=23) + speed_lines(400, 340, W, h, n=50, r0=140, color="#b48cff", op=.3, seed=23)
    g += _m(560, 600, 1.0, -1)
    g += G(fig(JH, JF, 260, 600, .58, expr=dict(mouth="flat", eyes="pin"), lit=_lit("violet")), 0, 0)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p24():
    h = 640
    g = mood_bg("violet", h, seed=24) + speed_lines(400, 340, W, h, n=40, r0=120, color="#e8e0f4", op=.3, seed=24)
    g += _m(420, 610, .95, -1)
    g += fig(JH, JF, 180, 600, .5, expr=dict(eyes="pin", mouth="grit"), lit=_lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p25():
    h = 560
    g = mood_bg("fire", h, seed=25) + rglow(W * .5, h * .5, 260, "#ff9a3a", .35)
    g += particles(0, 0, W, h, n=40, color="#ffb35a", rmax=2.2, seed=25)
    g += knot(400, 320, 70, color="#b78cff", seed=25)
    g += hd(JH, 400, 300, 0.9, dict(mouth="o", eyes="normal"), _lit("fire"), )
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p26():
    h = 1100
    g = mood_bg("dusk", h, seed=26)
    for i, y in enumerate((60, 330, 600, 870)):
        g += R(40, y, 720, 230, "#0e0b18", rx=12, stroke="#3a2a5a", sw=2)
        g += _m(200 + i * 40, y + 215, .22 + i * .02, 1 if i % 2 == 0 else -1)
        g += G(hd(JH, 0, 0, .55, dict(mouth="flat", eyes="pin"), None), 560, y + 120)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p27():
    h = 600
    g = mood_bg("dusk", h, seed=27)
    g += R(300, 430, 200, 120, "#1a1a22", rx=20) + R(280, 470, 240, 90, "#15151c", rx=12)
    g += hd(JH, 420, 260, 1.3, dict(mouth="flat", eyes="normal", look=(-3, 2)), None)
    g += fig(JH, JF, 620, 560, .0, None) if False else ""
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p28():
    h = 560
    g = mood_bg("dusk", h, seed=28) + rglow(W * .5, h * .45, 260, "#8a5cff", .14)
    g += R(0, 0, W, h, "#000", op=.2)
    return panel(h, g, zone="bottom", at=[(9, 10, 82)])


def p29():
    h = 620
    g = mood_bg("violet", h, seed=29)
    for i, r in enumerate((90, 180, 290, 420)):
        g += E(400, 300, r, r * .6, "none", stroke="#b48cff", sw=2.2, op=.8 - i * .15)
    g += hd(JH, 400, 360, 1.0, dict(mouth="open", eyes="wide", brow="sharp"), _lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p30():
    h = 720
    g = mood_bg("violet", h, seed=30) + mist(-50, 420, W + 100, 260, n=6, color="#7a5aa8", op=.3, seed=30)
    g += R(0, 560, W, 60, "#0a0710") + R(40, 600, 720, 120, "#07050b", rx=6)
    g += G(wail(.85), 400, 600)
    g += sys_window(-200, -200, 10, [""], kind="under") if False else ""
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p31():
    h = 420
    g = mood_bg("dusk", h, seed=31) + silt_ground(W, h, h * .72, seed=31)
    g += hd(JH, 400, 200, 0.85, dict(mouth="flat", eyes="half"), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p32():
    h = 640
    g = mood_bg("violet", h, seed=32) + silt_ground(W, h, h * .78, seed=32)
    g += R(60, 180, 130, 460, "#1c1428", rx=6, stroke="#3a2a5a", sw=2)
    g += G(wail(.8), 600, 610)
    g += hd(JH, 170, 480, 1.1, dict(mouth="flat", eyes="half", look=(4, 0)), _lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p33():
    h = 620
    g = mood_bg("dusk", h, seed=33)
    g += R(0, 0, W / 2 - 4, h, "#0b0814") + R(W / 2 + 4, 0, W / 2, h, "#0b0814")
    g += G(wail(.7), 230, 610) + hd(JH, 600, 330, 1.25, dict(mouth="flat", eyes="normal"), None)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p34():
    h = 600
    g = mood_bg("violet", h, seed=34) + rglow(W * .5, h * .4, 280, "#8a5cff", .18)
    g += hd(JH, 430, 320, 1.5, dict(mouth="flat", eyes="normal"), _lit("violet"))
    g += particles(0, 180, W, 300, n=20, color="#c9a5ff", rmax=1.6, seed=34)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p35():
    h = 560
    g = mood_bg("violet", h, seed=35) + rglow(W * .5, h * .5, 300, "#8a5cff", .18)
    chain = "".join(E(120 + i * 70, 300 + (i % 2) * 14, 22, 12, "none", stroke="#b48cff", sw=3) for i in range(9))
    g += chain
    return panel(h, g, zone="top", at=[(9, 24, 82)])


def p36():
    h = 560
    g = mood_bg("dusk", h, seed=36)
    g += hd(JH, 400, 300, 2.2, dict(mouth="flat", eyes="normal", brow="flat"), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p37():
    h = 640
    g = mood_bg("violet", h, seed=37) + speed_lines(400, 320, W, h, n=60, r0=140, color="#e8e0f4", op=.3, seed=37)
    g += R(160, 0, 250, 640, "#1c1428", rx=6) + mud_splash(380, 300, 230, seed=37)
    g += G(wail(.9), 620, 610)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


def p38():
    h = 640
    g = mood_bg("violet", h, seed=38) + rglow(W * .5, h * .5, 300, "#8a5cff", .15)
    g += G(wail(.85), 590, 610)
    g += fig(JH, JF, 200, 600, .5, expr=dict(eyes="pin", mouth="flat"), lit=_lit("violet"))
    g += R(40, 90, 330, 120, "#05030a", rx=10, op=.7, stroke="#8a5cff", sw=2)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top", at=[None, None, None])


def p39():
    h = 640
    g = mood_bg("violet", h, seed=39) + speed_lines(400, 320, W, h, n=50, r0=140, color="#e8e0f4", op=.3, seed=39)
    g += fig(JH, JF, 400, 560, .55, expr=dict(eyes="pin", mouth="grit"), lit=_lit("violet"))
    g += mud_splash(480, 380, 170, seed=39)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


def p40():
    h = 600
    g = mood_bg("violet", h, seed=40) + rglow(W * .5, h * .5, 300, "#8a5cff", .15)
    g += R(0, 500, W, 100, "#0a0710") + R(260, 480, 240, 40, "#0a0710", rx=6)
    g += G(wail(.8), 160, 580)
    g += fig(JH, JF, 500, 560, .5, expr=dict(eyes="wide", mouth="open"), lit=_lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p41():
    h = 720
    g = mood_bg("violet", h, seed=41) + rglow(W * .5, h * .4, 320, "#8a5cff", .18)
    g += R(0, 560, W, 160, "#07050b") + R(0, 520, 300, 60, "#0a0710") + R(480, 540, 320, 70, "#0a0710")
    g += G(wail(.8), 300, 560) + fig(JH, JF, 500, 300, .34, expr=dict(eyes="pin", mouth="grit"), lit=_lit("violet"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p42():
    h = 640
    g = mood_bg("violet", h, seed=42) + speed_lines(400, 300, W, h, n=50, r0=120, color="#e8e0f4", op=.3, seed=42)
    g += G(wail(.7), 220, 610) + hd(JH, 530, 340, 1.5, dict(eyes="dead", mouth="flat", glow="#b48cff"), _lit("violet"))
    g += rglow(400, 300, 220, "#b48cff", .25)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


def p43():
    h = 600
    g = loc_black_water(W, h, seed=43, horizon=.45)
    g += mud_splash(400, 360, 200, seed=43) + E(400, 470, 220, 40, "none", stroke="#8a5cff", sw=2, op=.5)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top")


def p44():
    h = 600
    g = loc_black_water(W, h, seed=44, horizon=.4)
    g += G(murmur_skull(), 400, 320, 1.6)
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p45():
    h = 640
    g = loc_black_water(W, h, seed=45, horizon=.35)
    g += fig(JH, JF, 400, 640, .42, expr=dict(eyes="half", mouth="flat"), lit=_lit("lake"))
    g += C(400, 430, 14, "#b48cff", flt="glow")
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p46():
    h = 640
    g = mood_bg("dusk", h, seed=46)
    g += R(40, 40, 720, 260, "#0e0b18", rx=12, stroke="#3a2a5a", sw=2)
    g += P("M 170,120 Q 260,260 380,220", stroke="#a08070", sw=26) + E(360, 240, 58, 40, "#a08070")
    g += hd(JH, 300, 440, 1.2, dict(mouth="flat", eyes="normal"), None)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p47():
    h = 620
    g = loc_black_water(W, h, seed=47, horizon=.42)
    g += E(400, 430, 110, 28, "#1c1428", op=.9)
    g += hd(JH, 400, 300, 1.2, dict(mouth="flat", eyes="half", look=(0, 8)), _lit("lake"))
    g += vignette(W, h, .6)
    return panel(h, g, zone="bottom")


def p48():
    h = 560
    g = mood_bg("dusk", h, seed=48)
    g += R(80, 40, 640, 480, "#e2d3b4", rx=6, stroke="#5a4a3a", sw=3, op=.85)
    g += P("M 120,120 H 680 M 120,220 H 680 M 120,320 H 680", stroke="#8a7a6a", sw=1.5, op=.7)
    g += P("M 140,360 Q 200,340 260,366 T 380,360", stroke="#4a3a2a", sw=2) + E(330, 260, 28, 6, "#4a3a2a", op=.4)
    return panel(h, g, zone="bottom")


def p49():
    h = 560
    g = mood_bg("dusk", h, seed=49)
    g += R(120, 180, 560, 300, "#c8a58c", rx=140, stroke="#3a2a3a", sw=3, op=.9)
    g += E(330, 330, 60, 40, "#4a3a2a", op=.85)
    g += hd(JH, 620, 260, 0.8, dict(mouth="flat", eyes="half"), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p50():
    h = 580
    g = mood_bg("dusk", h, seed=50)
    g += hd(JH, 400, 300, 1.1, dict(mouth="flat", eyes="half", brow="flat"), None)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p51():
    h = 1000
    g = loc_black_water(W, h, seed=51, horizon=.5)
    g += _m(180, 640, 1.0, 1) + mud_splash(180, 560, 140, seed=51)
    g += fig(JH, JF, 520, 700, .72, expr=dict(eyes="pin", mouth="grit"), lit=_lit("lake"))
    g += speed_lines(400, 500, W, h, n=40, r0=160, color="#e8e0f4", op=.2, seed=51)
    g += vignette(W, h, .5)
    return panel(h, g, zone="top", at=[None, None])


def p52():
    h = 600
    g = mood_bg("dusk", h, seed=52) + rglow(W * .5, h * .4, 320, "#ffd56b", .18)
    g += knot(400, 330, 90, color="#b78cff", seed=52)
    g += hd(JH, 400, 420, 0.9, dict(mouth="flat", eyes="half"), None)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p53():
    h = 1000
    g = mood_bg("violet", h, seed=53) + speed_lines(400, 420, W, h, n=70, r0=160, color="#b48cff", op=.3, seed=53)
    g += rglow(W * .5, h * .42, 380, "#8a5cff", .45)
    g += hd(JH, 400, 400, 1.7, dict(eyes="wide", mouth="grit", glow="#b48cff", cracks=True), _lit("violet"))
    g += P("M 210,520 L 260,470 L 290,560 Z M 560,520 L 610,430 L 600,600 Z", fill="#0a0710", stroke="#8a5cff", sw=2)
    g += vignette(W, h, .5)
    return panel(h, g, zone="bottom")


def p54():
    h = 560
    g = mood_bg("dusk", h, seed=54)
    g += hd(JH, 400, 300, 1.2, dict(mouth="flat", eyes="half", look=(0, 10)), None)
    g += R(420, 430, 220, 40, "#0a0710", rx=18, op=.8)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p55():
    h = 460
    g = mood_bg("violet", h, seed=55) + rglow(W * .5, h * .6, 200, "#8a5cff", .2)
    g += R(0, 360, W, 100, "#0c0a14")
    g += G(crumb(2.2, scared=True, mood=None), 400, 380)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p56():
    h = 620
    g = mood_bg("dusk", h, seed=56)
    g += P("M 560,300 Q 480,380 450,470 L 470,480 Q 500,400 580,350 Z", fill="#0a0710", stroke="#8a5cff", sw=2)
    g += R(0, 500, W, 120, "#0c0a14") + G(crumb(2.0, scared=True, mood=None), 330, 520)
    g += hd(JH, 620, 300, 1.0, dict(eyes="wide", mouth="open"), None)
    g += vignette(W, h, .6)
    return panel(h, g, zone="top")


def p57():
    h = 620
    g = mood_bg("dusk", h, seed=57)
    g += hd(JH, 380, 300, 1.4, dict(mouth="flat", eyes="half"), None)
    g += P("M 620,220 Q 560,320 540,380 L 555,392 Q 600,340 640,260 Z", fill="#0a0710", stroke="#8a5cff", sw=2)
    g += G(crumb(1.5, scared=True, mood=None), 560, 600)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p58():
    h = 460
    g = mood_bg("dusk", h, seed=58)
    for i, x in enumerate((0, 267, 534)):
        g += R(x + 6, 6, 254, 448, "#0c0a14", rx=6, stroke="#3a2a5a", sw=1.5)
        g += G(fig(JH, JF, 0, 0, 0.1) if False else "", x, 0)
    g += G(fig(JH, JF, 133, 400, .22, expr=dict(mouth="flat"), lit=_lit("dusk")), 0, 0)
    g += G(crumb(.5), 170, 420)
    g += G(fig(JH, JF, 400, 400, .22, expr=dict(mouth="flat"), lit=_lit("dusk")), 0, 0)
    g += G(crumb(.5), 440, 420)
    g += G(fig(JH, JF, 667, 400, .22, expr=dict(mouth="flat"), lit=_lit("dusk")), 0, 0)
    g += G(crumb(.5), 700, 420)
    return panel(h, g, zone="top")


def p59():
    h = 600
    g = mood_bg("dusk", h, seed=59)
    g += hd(JH, 380, 280, 1.3, dict(mouth="flat", eyes="half", look=(-3, 4)), None)
    g += G(crumb(1.7, scared=False, mood="curious"), 640, 560)
    g += vignette(W, h, .7)
    return panel(h, g, zone="top")


def p60():
    h = 560
    g = loc_spill(W, h, seed=60, horizon=.62)
    g += fig(JH, JF, 400, 480, .34, expr=dict(mouth="flat", brow="soft", eyes="normal"), lit=_lit("violet"))
    g += G(crumb(.42, scared=False, mood="happy"), 432, 330)
    g += rglow(400, 330, 200, "#b48cff", .12) + vignette(W, h, .6)
    return panel(h, g, zone="top")
