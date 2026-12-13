"""Chapter 21: The Unlit. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
import random
from cast import kit as _kit

JH = dict(hl=False, mouth="flat")
VI, NI, DA, DU, GO, RA, CO, FI = VIOL, light_for("night"), light_for("dawn"), light_for("dusk"), light_for("warm"), light_for("rain"), light_for("white"), light_for("fire")
TIRED = dict(JH, eyes="half", brow="soft")
OBS = "#0b0812"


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


def gran(h, seed=1, fires=3, dm=.0):
    return loc_granary(W, h, seed=seed, fires=fires) + (dim(h, dm, "#0a0608") if dm else "")


def spill(h, seed=1, horizon=.62, day=True):
    g = loc_spill(W, h, seed=seed, horizon=horizon)
    if day:
        g += R(0, 0, W, h, "#8a6a9a", op=.10)
    return g + mist(-40, h * horizon - 10, W + 80, 140, n=5, color="#9a7ac0", op=.25, seed=seed, rmin=70, rmax=160)


def lay(key, x, y, s, lit=DU, expr=None, rot=78):
    return hd(key, x, y, s, expr or dict(JH, eyes="closed", brow="soft"), lit, rot=rot)


def ashcap(x, y, s=1.0, col="#8a8a92"):
    g = P("M -30,0 C -30,-30 -14,-42 0,-42 C 14,-42 30,-30 30,0 C 14,6 -14,6 -30,0 Z", col, stroke="#26242c", sw=2)
    g += P("M -12,-30 C -6,-36 6,-36 12,-30", stroke="#cfcfd8", sw=2, op=.6)
    g += P("M -9,2 L -7,34 L 7,34 L 9,2 Z", "#b8b4b0", stroke="#26242c", sw=2)
    return G(g, x, y, s)


def pipe(x, y, s=1.0, rot=0, smoke=True):
    g = P("M 0,0 C 30,0 50,6 66,16", stroke="#2a1c14", sw=7) + P("M 62,14 L 62,-14 L 92,-14 L 92,14 Z", "#3a2418", stroke="#150c08", sw=2)
    g += E(77, -14, 15, 4, "#ff8a2a", op=.8, flt="glow")
    return G(g, x, y, s, rot=rot)


def pipe_smoke(x, y, w=240, h=160, seed=3, op=.45):
    return mist(x - w / 2, y - h, w, h, n=5, color="#b8aab8", op=op, seed=seed, rmin=26, rmax=60)


def plate_hand(h, x, y, s=3.0, ang=0, pose="open", side=1, lit=VI, clipped=True):
    L = _kit.norm_lit(lit)
    sk = _kit.skin_tones("#17121f", L)
    hh = _kit.hand(x, y, pose=pose, side=side, s=s, ang=ang, col="#17121f", sk=sk, L=L, arm=1600 / s, sleeve="#1e2433")
    # obsidian plates along the wrist
    pl = ""
    for i in range(4):
        pl += P(f"M {-28 * s / 3 + i * 4:.1f},{-i * 22 * s / 3:.1f} l {56 * s / 3:.1f},{-8 * s / 3:.1f} l -{6 * s / 3:.1f},{-26 * s / 3:.1f} l -{52 * s / 3:.1f},{6 * s / 3:.1f} Z",
                OBS, stroke="#8a5cff", sw=2)
    out = G(pl, x, y - 4, 1, rot=ang) + hh
    return clipg(0, 0, W, h, out) if clipped else out


def knot_glow(x, y, r=30, seed=3):
    return rglow(x, y, r * 6, "#b78cff", .45) + knot(x, y, r, "#b78cff", seed)


def rubble_ground(h, top, seed=1):
    return silt_ground(W, h, int(top), seed=seed)


# ---------------------------------------------------------------- P1
def p1():
    h = 620
    g = spill(h, 1, .6)
    gy = h * .93
    g += shadow(380, gy, 90) + F("wren", "wren", 380, gy, .62, VI, dict(JH, eyes="half", brow="soft", mouth="frown"))
    g += G(crumb(1), 408, gy - 548, 1.0)
    g += rain(W, h, n=60, color="#b8a8d8", op=.2, seed=2) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 34)])


# ---------------------------------------------------------------- P2
def p2():
    h = 600
    g = spill(h, 2, .55)
    s, z = shot_back("wren", h, rim="#b48cff", x=300, s=1.5)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P3
def p3():
    h = 640
    g = spill(h, 3, .6)
    wr = [(90, h * .74, .6), (230, h * .7, .5, True), (560, h * .72, .55), (700, h * .78, .7, True)]
    g += repeat(G(human_silhouette(300, "#2a1c3a"), 0, 0, 1, op=.8), wr)
    g += mist(0, h * .55, W, 200, n=7, color="#b8a0d0", op=.4, seed=4, rmin=70, rmax=150)
    g += shadow(400, h * .94, 90) + F("wren", "wren", 400, h * .95, .62, VI, dict(JH, eyes="half", brow="soft", mouth="flat"))
    g += G(crumb(1), 428, h * .95 - 553, 1.0)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 42), (52, 14, 44)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = spill(h, 4, .5)
    s, z = shot_close("wren", h, dict(JH, eyes="half", brow="soft", mouth="flat"), VI, side=-1)
    g += s + G(crumb(1), 590, h * .66, 2.6) + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 40), (52, 40, 40)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = loc_ashmere(W, h, seed=5, horizon=.5)
    g += R(0, 0, W, h, "#ff7a1a", op=.06) + silt_ground(W, h, int(h * .72), seed=5)
    g += shadow(300, h * .88, 220, .6) + lay("wren", 300, h * .8, 1.1, FI, rot=84)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(56, 4, 38), (56, 18, 38)])


# ---------------------------------------------------------------- P6
def p6():
    h = 660
    g = loc_ashmere(W, h, seed=6, horizon=.46) + dim(h, .35)
    g += silt_ground(W, h, int(h * .78), seed=6)
    g += lay("wren", 400, h * .93, .9, DU, rot=84)
    ppl = [(130, h * .86, 1.9), (400, h * .8, 1.6, True), (670, h * .86, 1.9, True)]
    g += repeat(human_silhouette(300, "#1c1426"), ppl)
    for x, a in ((70, -12), (330, 8), (730, 10)):
        g += P(f"M {x} {h * .7:.0f} L {x + a * 6} {h * .06:.0f}", stroke="#150c10", sw=9)
        g += P(f"M {x + a * 6} {h * .06:.0f} q 22 -14 28 6", stroke="#150c10", sw=7)
    g += P("M 130 290 L 420 520", stroke="#2a1c24", sw=3, op=.8) + vignette(W, h, .6)
    return panel(h, g, zone="split", at=[(46, 4, 46)])


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = loc_ashmere(W, h, seed=7, horizon=.55) + dim(h, .45, "#04060e")
    s, z = shot_bust("kit", h, dict(eyes="normal", mouth="flat", brow="sharp"), NI, side=1, s=1.7)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 62, 44)])


# ---------------------------------------------------------------- P8
def p8():
    h = 1080
    g = gran(h, 8, 2, .3) + rglow(400, 420, 480, "#8a5cff", .18)
    g += hd("brannoch", 400, 470, 2.7, dict(eyes="half", mouth="open", brow="worried", tears=True, welling=True), VI)
    g += particles(0, 0, W, h, n=30, color="#ffb35a", rmax=2.2, seed=8) + vignette(W, h, .6)
    return panel(h, g, zone="bottom", at=[None, (6, 90, 40)])


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = loc_ashmere(W, h, seed=9, horizon=.5) + dim(h, .3)
    s, z = shot_two("kit", "wren", h, dict(eyes="wide", mouth="tiny", brow="worried"), dict(JH, eyes="closed", brow="soft"), DU)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 42), (4, 16, 42)])


# ---------------------------------------------------------------- P10
def p10():
    h = 600
    g = gran(h, 10, 3)
    g += repeat(F("x_citizen_f", "x_citizen_f", 0, 0, 1, FI), [(120, h * .88, .5), (640, h * .9, .55, True)])
    g += repeat(F("x_child", "x_child", 0, 0, 1, FI), [(300, h * .92, .42), (470, h * .9, .38, True), (730, h * .86, .4)])
    g += mist(0, h * .3, W, 200, n=6, color="#6a5a50", op=.35, seed=10, rmin=70, rmax=150) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = gran(h, 11, 2, .2)
    g += hd("wren", 240, h * .62, 1.5, dict(JH, eyes="half", brow="soft"), FI, rot=82)
    g += G(crumb(1), 330, h * .72, 1.5)
    g += hd("vesk", 590, h * .46, 1.3, dict(eyes="normal", mouth="flat", brow="flat"), FI)
    g += pipe(520, h * .6, 1.0, rot=-8) + pipe_smoke(600, h * .56, 260, 220, 11) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 36)])


# ---------------------------------------------------------------- P12
def p12():
    h = 640
    g = gran(h, 12, 2, .45)
    s, z = shot_bust("vesk", h, dict(eyes="normal", mouth="flat", brow="flat"), NI, side=-1, s=1.7)
    g += s + pipe_smoke(210, h * .5, 220, 200, 12) + vignette(W, h, .6)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P13
def p13():
    h = 480
    g = gran(h, 13, 2, .4)
    s, z = shot_eyes("vesk", h, dict(eyes="half", mouth="flat", brow="soft"), DU)
    g += s + pipe_smoke(600, h * .6, 200, 180, 13, .3) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 620
    g = gran(h, 14, 2, .3)
    s, z = shot_bust("wren", h, dict(JH, eyes="half", brow="soft", mouth="tiny", look=(-2, 1)), FI, side=-1, s=1.55)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(50, 8, 40)])


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = gran(h, 15, 2, .3)
    s, z = shot_two("vesk", "wren", h, dict(eyes="normal", mouth="flat", brow="flat"), dict(JH, eyes="half", brow="soft"), FI, swap=True)
    g += s + pipe_smoke(420, h * .5, 320, 260, 15, .4) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 30), (4, 14, 40), (56, 4, 40)])


# ---------------------------------------------------------------- P16
def p16():
    h = 680
    g = gran(h, 16, 3)
    g += repeat(F("x_citizen_m", "x_citizen_m", 0, 0, 1, FI), [(560, h * .78, .4), (690, h * .8, .35, True)])
    g += repeat(F("x_citizen_f", "x_citizen_f", 0, 0, 1, FI), [(470, h * .76, .34)])
    s, z = shot_back("wren", h, rim="#ffb35a", x=210, s=1.7)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(50, 4, 44), (50, 22, 44)])


# ---------------------------------------------------------------- P17
def p17():
    h = 480
    g = gran(h, 17, 1, .1)
    g += R(480, 40, 240, 220, "#1a1210") + P("M 520 240 L 520 120 M 560 240 L 560 60 M 600 240 L 600 90 M 640 240 L 640 50 M 680 240 L 680 110", stroke="#d8d0e8", sw=3, op=.7)
    g += repeat(F("x_child", "x_child", 0, 0, 1, FI), [(130, h * .94, .5), (290, h * .96, .46, True), (420, h * .92, .52), (610, h * .96, .5, True)])
    g += mist(0, h * .85, W, 100, n=5, color="#6a5a50", op=.35, seed=17, rmin=50, rmax=110) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P18
def p18():
    h = 600
    g = gran(h, 18, 2, .5)
    s, z = shot_close("moth", h, dict(eyes="wide", mouth="tiny", brow="soft"), NI, side=0)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 78, 40)])


# ---------------------------------------------------------------- P19
def p19():
    h = 620
    g = gran(h, 19, 2, .4)
    g += hd("x_citizen_m", 500, h * .5, 1.7, dict(eyes="wide", mouth="sob", brow="worried", tears=True, look=(3, 1)), FI, rot=-6)
    g += knot_glow(430, h * .66, 28, 19) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 6, 40)])


# ---------------------------------------------------------------- P20
def p20():
    h = 500
    g = gran(h, 20, 2, .4)
    s, z = shot_eyes("wren", h, dict(JH, eyes="half", brow="soft", look=(-4, 1)), FI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P21
def p21():
    h = 640
    g = gran(h, 21, 2, .1)
    g += R(0, 0, 0, 0, "#000")
    g += shadow(600, h * .94, 120) + F("brannoch", "brannoch", 600, h * .95, .62, FI, dict(eyes="half", mouth="open", brow="worried", tears=True))
    g += repeat(F("x_citizen_f", "x_citizen_f", 0, 0, 1, FI), [(140, h * .86, .4)])
    g += vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 44), (4, 20, 44)])


# ---------------------------------------------------------------- P22
def p22():
    h = 640
    g = gran(h, 22, 1, .5) + rglow(400, h * .45, 360, "#8a5cff", .3)
    rnd = random.Random(22)
    for _ in range(16):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(150, 330)
        x, y = 400 + math.cos(a) * r * 1.1, h * .45 + math.sin(a) * r * .8
        g += P(f"M {x:.0f} {y:.0f} q {rnd.uniform(-30, 30):.0f} {rnd.uniform(-40, 0):.0f} {rnd.uniform(-60, 60):.0f} {rnd.uniform(-50, 10):.0f}", stroke="#b8a0ff", sw=2, op=.35)
    s, z = shot_close("wren", h, dict(JH, eyes="half", brow="worried", mouth="frown", look=(2, 1)), VI, side=-1)
    g += s + particles(0, 0, W, h, n=30, color="#d8c8ff", rmax=2.4, seed=22) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 5, 44), (52, 30, 44)])


# ---------------------------------------------------------------- P23
def p23():
    h = 760
    g = gran(h, 23, 2, .45)
    L = _kit.norm_lit(FI)
    g += _kit.hand(400, 150, pose="hold", side=1, s=3.4, ang=-15, col="#a8704a", sk=_kit.skin_tones("#a8704a", L), L=L, arm=300)
    gx, gy = _kit.hand_grip(400, 150, 1, 3.4, -15, "hold")
    g += pipe(gx - 60, gy + 10, 1.6, rot=150) + pipe_smoke(gx, gy, 200, 200, 23, .4)
    g += particles(300, 300, 300, 300, n=18, color="#ffb35a", rmax=2.6, seed=23) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P24
def p24():
    h = 660
    g = gran(h, 24, 2, .3)
    g += hd("moth", 400, 230, 1.55, dict(eyes="wide", mouth="tiny", brow="worried"), FI)
    L = _kit.norm_lit(FI)
    sk = _kit.skin_tones("#c8aa98", L)
    g += ashcap(400, 470, 1.8)
    g += _kit.hand(330, 500, pose="open", side=-1, s=1.9, ang=165, col="#c8aa98", sk=sk, L=L, arm=170, sleeve="#8a7a68")
    g += _kit.hand(470, 500, pose="open", side=1, s=1.9, ang=-165, col="#c8aa98", sk=sk, L=L, arm=170, sleeve="#8a7a68")
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 4, 38)])


# ---------------------------------------------------------------- P25
def p25():
    h = 700
    g = gran(h, 25, 2, .5)
    s, z = shot_hand(h, "open", x=400, y=330, s=3.6, ang=0, skin="#e9e3ec", lit=FI)
    g += s + ashcap(400, 400, 2.4) + vignette(W, h, .6)
    return panel(h, g, zone="split", at=[None, (4, 40, 36), None, None])


# ---------------------------------------------------------------- P26
def p26():
    h = 660
    g = gran(h, 26, 2, .25)
    s, z = shot_two("moth", "wren", h, dict(eyes="wide", mouth="smile", brow="soft"), dict(JH, eyes="half", brow="soft", mouth="tiny"), FI)
    g += s + G(crumb(1), 650, h * .6, 1.3) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P27
def p27():
    h = 640
    g = gran(h, 27, 1, .1) + R(560, 60, 220, h * .75, "#ffd9a0", op=.25, flt="blur14")
    g += P("M 560 40 L 560 130 M 760 40 L 760 130", stroke="#2a1c14", sw=8)
    g += C(660, 300, 120, "#6a5a48", stroke="#2a1c14", sw=8) + C(660, 300, 82, "none", stroke="#a89878", sw=3, op=.7) + C(660, 300, 22, "#a89878", op=.8)
    g += F("x_citizen_m", "x_citizen_m", 460, h * .96, .62, GO)
    g += P("M 520 330 L 600 300", stroke="#2a1c14", sw=6)
    g += speed_lines(660, 300, W, h, n=26, r0=130, color="#ffd9a0", op=.25, seed=27) + vignette(W, h, .55)
    return panel(h, g, zone="left", at=[(4, 4, 36), (4, 44, 38)])


# ---------------------------------------------------------------- P28
def p28():
    h = 680
    g = gran(h, 28, 3, .15)
    g += repeat(human_silhouette(300, "#0a0608"), [(70, h * .95, 1.1), (190, h * .96, 1.0, True), (700, h * .95, 1.15, True)])
    g += F("kit", "kit", 300, h * .96, .72, FI, dict(eyes="wide", mouth="open", brow="angry"))
    g += F("brannoch", "brannoch", 560, h * .96, .7, FI, dict(eyes="wide", mouth="open", tears=True))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 44)])


def dg(x, y, s, op=None):
    return G(dirge(1), x, y, s, op=op)


def door_frame(h, w=150):
    """Dark granary doorway framing a view outside."""
    return (P(f"M 0 0 L {W} 0 L {W} {h} L 0 {h} Z M {w} {h * .12} L {w} {h} L {W - w} {h} L {W - w} {h * .12} Q {W / 2} {-h * .06} {w} {h * .12} Z",
              "#080505", extra='fill-rule="evenodd"'))


def stats_red(h):
    return R(0, 0, W, h, "#ff2a2a", op=.12) + R(0, 0, W, h, "none", stroke="#ff3a3a", sw=14, op=.35)


# ---------------------------------------------------------------- P29
def p29():
    h = 700
    g = loc_ashmere(W, h, seed=29, horizon=.5, smoke=True) + dim(h, .25, "#0a0e18")
    g += dg(400, h * .78, .85) + mist(100, h * .68, 600, 120, n=6, color="#8a8aa8", op=.4, seed=29, rmin=50, rmax=110)
    g += rain(W, h, n=150, color="#b8c8e6", op=.3, seed=29) + door_frame(h) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(55, 4, 40)])


# ---------------------------------------------------------------- P30
def p30():
    h = 660
    g = loc_ashmere(W, h, seed=30, horizon=.5) + R(0, 0, W, h, "#ff7a1a", op=.1) + silt_ground(W, h, int(h * .74), seed=30)
    g += dg(540, h * .8, .9)
    g += repeat(human_silhouette(300, "#0a0608"), [(90, h * .95, 1.0), (210, h * .97, .95, True), (330, h * .94, 1.0)])
    for i, y in enumerate((300, 360, 330)):
        g += P(f"M 340 {y + 120} L {430 + i * 20} {y + 60 - i * 30}", stroke="#ffb35a", sw=3, op=.8)
    g += P("M 120 120 L 200 70 M 130 128 L 210 76", stroke="#150c10", sw=9) + particles(300, 200, 300, 300, n=14, color="#ffb35a", rmax=2.4, seed=30)
    g += vignette(W, h, .55)
    return dutch_wrap(g, h)


def dutch_wrap(g, h, deg=-3):
    return panel(h, dutch(g, h, deg), zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P31
def p31():
    h = 700
    g = loc_ashmere(W, h, seed=31, horizon=.45) + dim(h, .3) + silt_ground(W, h, int(h * .66), seed=31)
    g += dg(400, h * .62, .55, .9)
    for i in range(5):
        g += E(400, h * .62, 120 + i * 110, 30 + i * 22, "none", stroke="#b8a8d8", sw=2, op=.35 - i * .06)
    g += repeat(human_silhouette(300, "#120c1a"), [(90, h * .9, .55), (180, h * .93, .5), (620, h * .91, .55, True), (720, h * .94, .5)])
    g += F("moth", "moth", 400, h * .94, .5, DU, dict(eyes="wide", mouth="o", brow="worried"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P32
def p32():
    h = 760
    g = gran(h, 32, 2, .3) + stats_red(h)
    s, z = shot_hero("wren", "wren", h, dict(JH, eyes="normal", brow="sharp", mouth="grit"), FI, x=300)
    g += s + plate_hand(h, 470, 560, 2.2, 8, "open", 1, VI)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 4, 44), (52, 24, 40), (52, 36, 40)])


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = gran(h, 33, 2, .35)
    g += shadow(400, h * .8, 130) + G(crumb(1, True), 400, h * .8, 4.6) + stats_red(h) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P34
def p34():
    h = 700
    g = loc_ashmere(W, h, seed=34, horizon=.5) + R(0, 0, W, h, "#ff7a1a", op=.07) + silt_ground(W, h, int(h * .72), seed=34)
    g += dg(400, h * .62, .4, .6)
    s, z = shot_back("wren", h, rim="#ffb35a", x=400, s=1.5)
    g += s + plate_hand(h, 650, 590, 2.6, 0, "open", 1, VI)
    L = _kit.norm_lit(VI)
    g += _kit.hand(150, 600, pose="relaxed", side=-1, s=2.2, ang=0, col="#e9e3ec", sk=_kit.skin_tones("#e9e3ec", L), L=L, arm=700, sleeve="#262a3a") + ashcap(150, 690, 1.1)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P35
def p35():
    h = 760
    g = loc_ashmere(W, h, seed=35, horizon=.5) + dim(h, .3) + silt_ground(W, h, int(h * .76), seed=35)
    g += dg(400, h * .7, 1.25) + rglow(400, h * .3, 300, "#8a5cff", .3)
    g += F("moth", "moth", 640, h * .97, .55, VI, dict(eyes="wide", mouth="tiny", brow="worried"))
    s, z = shot_back("wren", h, rim="#b48cff", x=250, s=1.5)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P36
def p36():
    h = 520
    g = mood_bg("violet", h, 36)
    s, z = shot_eyes("wren", h, dict(JH, eyes="normal", brow="sharp", mouth="flat", glow="#b48cff"), VI)
    g += s
    g += R(190, h - 120, 420, 70, "#08040f", stroke="#8a5cff", sw=3, rx=8, op=.9)
    g += T(400, h - 70, "COMMIT: frame 0", 42, "#e8dcff", font="VT323", anchor="middle", flt="glow")
    return panel(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P37
def p37():
    h = 520
    fw = 256
    frames = []
    d1 = vgrad(fw, h, [(0, "#0a0e18"), (1, "#05060a")]) + G(dirge(1), 128, h * .98, 1.0) + rain(fw, h, n=30, color="#b8c8e6", op=.25, seed=37)
    d1 += speed_lines(128, 60, fw, h, n=30, r0=90, color="#ffffff", op=.3, seed=2)
    d2 = vgrad(fw, h, [(0, "#0a0e18"), (1, "#05060a")]) + R(0, 0, fw, h, "#8a5cff", op=.1)
    d2 += G(dirge(1), 128, h * 1.2, 1.5, op=.6) + G(_ck.back_head("wren", rim="#b48cff"), 128, h - 250 * 1.3, 1.3)
    d3 = vgrad(fw, h, [(0, "#1a0a30"), (1, "#05030a")]) + rglow(128, 240, 160, "#b48cff", .6)
    d3 += G(dirge(1), 160, h * 1.9, 2.4) + speed_lines(128, 250, fw, h, n=40, r0=40, color="#e8dcff", op=.6, seed=4)
    d3 += plate_hand(fw, 80, 350, 2.4, -150, "open", 1, VI, clipped=False)
    for i, d in enumerate((d1, d2, d3)):
        g_ = clipg(0, 0, fw, h, d)
        frames.append(G(g_, i * (fw + 16), 0))
    g = R(0, 0, W, h, "#000") + "".join(frames)
    g += T(10, 40, "1", 34, "#e8dcff", font="VT323") + T(10 + fw + 16, 40, "2", 34, "#e8dcff", font="VT323") + T(10 + 2 * (fw + 16), 40, "3", 34, "#e8dcff", font="VT323")
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P38
def p38():
    h = 720
    g = mood_bg("violet", h, 38)
    g += G(dirge(1), 400, h * 2.1, 2.7) + rglow(400, h * .5, 380, "#e8dcff", .7)
    s, z = shot_impact(h, 400, h * .5, "#e0ccff")
    g += s + plate_hand(h, 400, 330, 4.2, -90, "fist", 1, VI)
    g += T(540, 640, "x27 (1/2)", 64, "#ffd8ff", font="VT323", flt="glow")
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 44)])


# ---------------------------------------------------------------- P39
def p39():
    h = 720
    g = mood_bg("violet", h, 39) + G(dirge(1), 400, h * 1.7, 1.9, rot=-6)
    g += tendrils(400, h * .5, 400, h * .1, 8, 300, "#0a0710", seed=39, w=(6, 14), sway=160, op=.9)
    g += speed_lines(400, h * .5, W, h, n=60, r0=200, color="#c9a5ff", op=.4, seed=39)
    g += plate_hand(h, 220, 540, 3.4, 20, "open", -1, VI) + plate_hand(h, 580, 540, 3.4, -20, "open", 1, VI)
    g += particles(0, 0, W, h, n=40, color="#e0ccff", rmax=3, seed=39)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[(4, 4, 40)])


# ---------------------------------------------------------------- P40
def p40():
    h = 700
    g = loc_ashmere(W, h, seed=40, horizon=.5) + R(0, 0, W, h, "#ff7a1a", op=.12) + silt_ground(W, h, int(h * .74), seed=40)
    g += mist(150, h * .6, 500, 220, n=9, color="#2a2430", op=.7, seed=40, rmin=60, rmax=130) + particles(150, h * .3, 500, 400, n=30, color="#ffb35a", rmax=2.4, seed=40)
    g += shadow(400, h * .94, 100) + F("wren", "wren", 400, h * .95, .7, FI, dict(JH, eyes="half", brow="flat", mouth="flat"))
    g += knot_glow(560, h * .66, 22, 40) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P41
def p41():
    h = 700
    g = gran(h, 41, 2, .35)
    g += repeat(human_silhouette(300, "#0a0608"), [(90, h * .8, 1.0), (230, h * .78, .95, True), (620, h * .8, 1.0), (730, h * .82, .95, True)])
    s, z = shot_hero("wren", "wren", h, dict(JH, eyes="half", brow="flat"), FI, x=330)
    g += s + hd("moth", 500, h * .82, 1.0, dict(eyes="wide", mouth="tiny", brow="worried", look=(2, 0)), FI)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(54, 4, 40)])


# ---------------------------------------------------------------- P42
def p42():
    h = 700
    g = gran(h, 42, 2, .3) + rglow(400, h * .35, 260, "#b78cff", .4)
    L = _kit.norm_lit(FI)
    sk = _kit.skin_tones("#c8aa98", L)
    g += _kit.hand(330, h * .3, pose="open", side=1, s=2.0, ang=-172, col="#c8aa98", sk=sk, L=L, arm=420, sleeve="#4a4038")
    g += _kit.hand(480, h * .28, pose="open", side=-1, s=2.0, ang=172, col="#c8aa98", sk=sk, L=L, arm=420, sleeve="#4a4038")
    g += hd("x_citizen_m", 210, h * .6, 1.6, dict(eyes="wide", mouth="open", brow="worried", tears=True, look=(3, -2)), FI, rot=10)
    g += hd("brannoch", 600, h * .62, 1.5, dict(eyes="wide", mouth="open", brow="worried", look=(-3, -2)), FI, rot=-8)
    g += knot_glow(400, h * .08, 22, 42) + vignette(W, h, .55)
    return panel(h, g, zone="split", at=[None, None])


# ---------------------------------------------------------------- P43
def p43():
    h = 700
    g = gran(h, 43, 2, .35)
    g += hd("wren", 230, h * .58, 1.7, dict(JH, eyes="normal", brow="flat", mouth="flat"), FI)
    g += plate_hand(h, 590, 250, 3.2, 0, "open", 1, VI) + knot_glow(590, 410, 30, 43)
    g += vignette(W, h, .55)
    return panel(h, g, zone="right", at=[(52, 62, 40)])


# ---------------------------------------------------------------- P44
def p44():
    h = 640
    g = gran(h, 44, 1, .6) + rglow(400, h * .5, 420, "#b78cff", .35)
    g += plate_hand(h, 400, 160, 4.2, 0, "open", 1, VI) + knot_glow(400, h * .55, 78, 44)
    g += particles(0, 0, W, h, n=26, color="#e0ccff", rmax=3, seed=44) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(52, 4, 44)])


# ---------------------------------------------------------------- P45
def p45():
    h = 640
    g = gran(h, 45, 2, .3)
    s, z = shot_two("x_citizen_m", "brannoch", h, dict(eyes="normal", mouth="tiny", brow="worried", look=(3, 0)), dict(eyes="half", mouth="flat", brow="soft", tears=True), FI)
    g += s + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40)])


# ---------------------------------------------------------------- P46
def p46():
    h = 420
    g = gran(h, 46, 2, .4)
    s, z = shot_bust("vesk", h, dict(eyes="half", mouth="flat", brow="sharp"), NI, side=1, s=1.25)
    g += s + pipe_smoke(560, h * .5, 200, 150, 46, .4) + vignette(W, h, .55)
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P47
def p47():
    h = 720
    g = gran(h, 47, 2, .3)
    g += repeat(human_silhouette(300, "#0a0608"), [(60, h * .86, 1.0), (750, h * .88, 1.0, True)])
    g += shadow(230, h * .94, 120) + F("vesk", "vesk", 230, h * .95, .72, FI, dict(eyes="normal", mouth="flat", brow="sharp"))
    g += shadow(580, h * .94, 100) + F("wren", "wren", 580, h * .95, .72, FI, dict(JH, eyes="half", brow="soft"))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(30, 3, 44), (30, 14, 44)])


# ---------------------------------------------------------------- P48
def p48():
    h = 600
    g = gran(h, 48, 1, .55)
    s, z = shot_close("vesk", h, dict(eyes="normal", mouth="flat", brow="sharp"), NI, side=-1)
    g += s + pipe_smoke(260, h * .5, 200, 160, 48, .3) + vignette(W, h, .6)
    return panel(h, g, zone="right", at=[(52, 8, 42)])


# ---------------------------------------------------------------- P49
def p49():
    h = 600
    g = gran(h, 49, 1, .45)
    s, z = shot_close("wren", h, dict(JH, eyes="normal", brow="flat", mouth="flat"), FI, side=1)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(4, 8, 40)])


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = gran(h, 50, 3, .1)
    rnd = random.Random(50)
    for row, (y, sc, n) in enumerate(((h * .74, .85, 7), (h * .86, 1.0, 6), (h * .98, 1.2, 5))):
        g += repeat(human_silhouette(300, "#0a0608"), [(rnd.uniform(30, 770), y, sc, rnd.random() < .5) for _ in range(n)])
    g += F("wren", "wren", 400, h * .99, .5, FI, dict(JH, eyes="half", brow="flat")) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P51
def p51():
    h = 600
    g = gran(h, 51, 2, .25)
    g += repeat(human_silhouette(300, "#0a0608"), [(110, h * .8, 1.0), (700, h * .8, 1.0, True), (610, h * .78, .9)])
    g += shadow(260, h * .93, 90) + F("vesk", "vesk", 260, h * .94, .6, FI, dict(eyes="half", mouth="flat", brow="flat"))
    g += shadow(480, h * .93, 90) + F("wren", "wren", 480, h * .94, .6, FI, dict(JH, eyes="half", brow="soft", look=(-3, 0)))
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None])


# ---------------------------------------------------------------- P52
def p52():
    h = 620
    g = gran(h, 52, 2, .4)
    s, z = shot_bust("vesk", h, dict(eyes="half", mouth="smirk", brow="flat"), FI, side=-1, s=1.6)
    g += s + hd("wren", 640, h * .78, .8, dict(JH, eyes="half", brow="worried"), FI) + pipe_smoke(230, h * .45, 200, 160, 52, .3)
    g += vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 40), (56, 14, 40)])


# ---------------------------------------------------------------- P53
def p53():
    h = 720
    g = gran(h, 53, 3, .15) + R(180, 70, 440, 340, "#2a2220", op=.85)
    g += G(human_silhouette(300, "#0a0808"), 380, 400, .85, op=.9) + E(440, 260, 40, 34, "#0a0808", op=.9) + ashcap(480, 300, .8, "#0a0808")
    g += P("M 190 100 L 610 100", stroke="#150c0a", sw=2, op=.5)
    g += T(400, 130, "THE GAMER", 56, "#e0d4c4", font="VT323", anchor="middle", op=.85)
    g += repeat(F("x_child", "x_child", 0, 0, 1, FI), [(160, h * .96, .55), (320, h * .98, .52, True), (500, h * .96, .55), (660, h * .98, .5, True)])
    g += particles(0, 0, W, h, n=36, color="#ffb35a", rmax=2.4, seed=53) + vignette(W, h, .55)
    return panel(h, g, zone="split", at=[None, (4, 42, 44)])


# ---------------------------------------------------------------- P54
def p54():
    h = 660
    g = gran(h, 54, 2, .35)
    g += hd("moth", 400, 310, 1.8, dict(eyes="wide", mouth="smile", brow="soft"), FI)
    g += E(400, 320, 105, 125, "#4a3a2e", stroke="#2a1c14", sw=4) + R(320, 296, 62, 9, "#05030a", rx=4) + R(420, 296, 62, 9, "#05030a", rx=4)
    g += P("M 340 400 Q 400 440 460 400", stroke="#2a1c14", sw=3, op=.5)
    g += ashcap(640, 560, 2.2) + vignette(W, h, .55)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P55
def p55():
    h = 700
    g = gran(h, 55, 2, .1) + rglow(400, h * .95, 420, "#ff8a2a", .45)
    s, z = shot_two("vesk", "wren", h, dict(eyes="half", mouth="smirk", brow="flat"), dict(JH, eyes="half", brow="soft", mouth="flat"), FI, swap=True)
    g += s + G(crumb(1), 450, h * .94, 1.6) + pipe_smoke(260, h * .5, 220, 180, 55, .35) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[(4, 3, 38), (4, 14, 40), (56, 3, 40), (4, 26, 42)])


# ---------------------------------------------------------------- P56
def p56():
    h = 780
    g = gran(h, 56, 1, .55) + rglow(400, h * .5, 300, "#ffb35a", .25)
    s, z = shot_hand(h, "open", x=400, y=360, s=3.8, ang=0, skin="#e9e3ec", lit=FI)
    g += s + ashcap(400, 430, 2.6) + vignette(W, h, .6)
    return panel(h, g, zone="split", at=[None, (4, 3, 42), (4, 50, 42), (4, 62, 42)])
