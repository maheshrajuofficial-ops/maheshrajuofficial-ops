"""Chapter 2: Silt. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import beasts as _b

H = dict(cracks=True, mouth="flat", hl=False)   # Jonah in Wren's silt body


def J(**k):
    d = dict(H)
    d.update(k)
    return d


V = VIOL


def glass(x, y, w, h, col="#8a5cff", op=.55):
    """a floating black-glass window frame"""
    return (R(x, y, w, h, "#05030c", rx=10, op=.78) + R(x, y, w, h, "none", rx=10, stroke=col, sw=2.4, op=op)
            + R(x - 6, y - 6, w + 12, h + 12, "none", rx=14, stroke=col, sw=1, op=.25, flt="blur6"))


def gauge(x, y, filled, n=10, cw=44, ch=40, col="#b78cff"):
    g = ""
    for i in range(n):
        f = i < int(filled)
        part = i == int(filled) and filled % 1 > 0
        g += R(x + i * (cw + 8), y, cw, ch, col if f else "#1a1230", rx=4, stroke=col, sw=2, op=1 if f else .6)
        if part:
            g += R(x + i * (cw + 8), y, cw * (filled % 1), ch, col, rx=4)
    return g


def rebar(x1, y1, x2, y2, w=9):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    L = math.hypot(x2 - x1, y2 - y1)
    g = R(0, -w / 2, L, w, "#4a4650", rx=2, stroke=LINE, sw=1.5) + R(0, -w / 2, L, 2.5, "#9a96a6", op=.7)
    for i in range(int(L // 22)):
        g += P(f"M {i * 22 + 6} {-w / 2} l 8 {w}", stroke="#2a2630", sw=2)
    g += P(f"M {L} {-w / 2} l 10 {w * .5} l -10 {w * .5} Z", "#8a8696")
    return G(g, x1, y1, 1, rot=ang)


def crack_view(h, seed, actors="", tilt=0):
    """looking up through a crack in the rubble: sky/actors seen through an irregular hole"""
    rnd = random.Random(seed)
    sky = mood_bg("violet", h, seed) + mist(0, h * .2, W, h * .5, n=6, color="#9a6ac0", op=.4, seed=seed)
    cx, cy = W * .5, h * .46
    pts = []
    n = 14
    for i in range(n):
        a = i / n * math.tau
        rx = 320 + rnd.uniform(-40, 40) if i % 2 else 250 + rnd.uniform(-30, 30)
        ry = 110 + rnd.uniform(-20, 20) if i % 2 else 80 + rnd.uniform(-10, 10)
        pts.append((cx + math.cos(a) * rx, cy + math.sin(a) * ry))
    hole = "M " + " L ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + " Z"
    frame = f"M 0 0 H {W} V {h} H 0 Z " + hole
    rub = P(frame, "#05040a", extra='fill-rule="evenodd"')
    rub += P(hole, stroke="#3a2c52", sw=3)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(0, h)
        rub += P(f"M {x:.0f} {y:.0f} l {rnd.uniform(-30, 30):.0f} {rnd.uniform(-20, 20):.0f}", stroke="#1c1428", sw=rnd.uniform(1, 3), op=.7)
    return dutch(sky + actors + rub, h, tilt) if tilt else sky + actors + rub


def hud_box(x, y, w, h, col="#7dffb0", label=None):
    g = ""
    c = 22
    for (ax, ay, sx, sy) in ((x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)):
        g += P(f"M {ax} {ay + sy * c} V {ay} H {ax + sx * c}", stroke=col, sw=3)
    if label:
        g += T(x, y - 8, label, 26, col)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = mood_bg("violet", h, seed=2) + mist(-100, 100, W + 200, 400, n=8, color="#7a4ad0", op=.35, seed=3)
    g += glass(70, 70, 660, 500, "#8a5cff", .7) + rglow(400, 320, 380, "#8a5cff", .16)
    g += particles(0, 0, W, h, n=36, color="#e0ccff", rmax=2, seed=4)
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P2
def p2():
    h = 640
    g = mood_bg("lake", h, seed=5) + glass(60, 90, 440, 360, "#8a5cff", .7)
    for i in range(4):
        g += E(330, 250, 20 + i * 26, 10 + i * 12, "none", stroke="#c9a5ff", sw=2.2 - i * .4, op=.8 - i * .17)
    s, _ = shot_hand(h, "open", x=520, y=80, s=2.6, ang=22, skin="#cfc6d8", lit=V)
    g += s + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P3
def p3():
    h = 620
    g = loc_spill(W, h, seed=6)
    s, z = shot_bust("wren_tunic", h, J(look=(2, -4), eyes="half"), V, side=-1, s=1.45)
    for i in range(7):
        g += note_glyph(520 + i * 30 + (i % 2) * 14, 140 + i * 38, .9, "#ffd56b").replace("<g", f'<g opacity="{.9 - i * .11:.2f}"', 1)
    g += rglow(600, 260, 200, "#ffd56b", .15)
    return panel(h, g + s + vignette(W, h, .6), zone="right")


# ---------------------------------------------------------------- P4
def p4():
    h = 640
    g = mood_bg("dusk", h, seed=7) + rglow(400, 470, 420, "#8a5cff", .22)
    g += gauge(104, 420, 4, cw=50, ch=64) + T(104, 400, "UNDERTOW", 30, "#c9a5ff") + T(696, 400, "4%", 30, "#c9a5ff", anchor="end")
    g += particles(0, 0, W, h, n=28, color="#c9a5ff", rmax=2, seed=8)
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P5
def p5():
    h = 600
    g = mood_bg("dusk", h, seed=9) + rglow(400, 300, 400, "#8a5cff", .18)
    g += rglow(240, 150, 200, "#c9a5ff", .2) + rglow(560, 330, 200, "#c9a5ff", .2)
    g += mist(-100, 380, W + 200, 260, n=6, color="#6a4aa0", op=.3, seed=2)
    g += particles(0, 0, W, h, n=30, color="#c9a5ff", rmax=2, seed=9)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(6, 30, 40)])


# ---------------------------------------------------------------- P6
def p6():
    h = 700
    g = mood_bg("dusk", h, seed=10) + rglow(400, 300, 380, "#8a5cff", .14)
    # tunic sleeve pulled back (cloth), wrist emerging with mud-sealed cracks
    g += P("M 120 -20 L 600 -20 L 540 190 C 480 230 300 230 240 190 Z", "#4a4036", stroke=LINE, sw=2)
    g += P("M 240 190 C 300 230 480 230 540 190", stroke="#2a221c", sw=10)
    s, _ = shot_hand(h, "relaxed", x=390, y=210, s=3.1, ang=0, skin="#bdb2c8", lit=V)
    g += s
    g += cracks(390, 230, n=9, length=120, color="#b98cff", seed=4, spread=math.pi * .9, base=math.pi * .05)
    g += E(396, 250, 30, 14, "#1a0f24", op=.9) + E(396, 248, 14, 5, "#7a5aa8", op=.7, flt="blur6")
    g += particles(300, 200, 200, 200, n=10, color="#c9a5ff", rmax=2.4, seed=2)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 640
    g = mood_bg("lake", h, seed=11) + rglow(300, 300, 320, "#6a7aff", .16)
    g += iron_tag(250, 300, 1.15, rot=-9)
    d = R(-80, -110, 160, 220, "#3a2c20", rx=10, stroke=LINE, sw=3) + R(-70, -100, 140, 200, "#4a3a2a", rx=8)
    d += R(-82, -20, 12, 40, "#7a4a2a", rx=3) + R(60, -30, 16, 60, "#6a3a1a", rx=3)
    d += P("M -50 -60 Q 0 -80 50 -60 M -50 -20 Q 0 0 50 -20", stroke="#2a1c12", sw=3, op=.6)
    g += G(d, 570, 360, 1.3, rot=14)
    g += mud_splash(570, 520, 100, seed=3, col="#0a070e")
    g += particles(0, 0, W, h, n=18, color="#a9b8ff", rmax=2, seed=3)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[None, None])


# ---------------------------------------------------------------- P8
def p8():
    h = 460
    g = loc_spill(W, h, seed=12, horizon=.6)
    s, z = shot_wide("wren_tunic", "wren_exile", h, J(), V, x=250, s=.32, ground=h * .88)
    return panel(h, g + s + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = mood_bg("screen", h, seed=13) + R(0, h * .72, W, h * .28, "#0a1020")
    g += R(60, h * .66, 680, 60, "#1a2440", rx=14) + R(60, h * .7, 680, 160, "#0e1630")
    g += rglow(470, 440, 300, "#6fb8ff", .3)
    g += hd("lily17", 420, 280, 2.1, dict(look=(0, 3), brow="worried", mouth="tiny", welling=True), MON, rot=3)
    # inset: Jonah walking, circular flash
    cid = uid("in")
    g += f'<defs><clipPath id="{cid}"><circle cx="150" cy="150" r="130"/></clipPath></defs>'
    ins = loc_spill(W, 300, seed=13) + fig("wren_tunic", "wren_exile", 150, 270, .25, J(), rim="#b48cff", lit=V)
    g += f'<g clip-path="url(#{cid})">{G(ins, 0, 0, 1)}</g>' + C(150, 150, 130, "none", stroke="#c9a5ff", sw=3, op=.8)
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[None, (44, 8, 50)])


# ---------------------------------------------------------------- P10
def p10():
    h = 640
    g = loc_spill(W, h, seed=14) + rglow(400, 330, 340, "#8a5cff", .3)
    s, z = shot_close("wren_tunic", h, J(brow="angry", mouth="grit", glow="#b48cff", eyes="pin"), dict(V, rim="#c9a5ff"), side=0)
    g += s + particles(0, 0, W, h, n=30, color="#d8b8ff", rmax=2.4, seed=5) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(60, 80, 30)])


# ---------------------------------------------------------------- P11
def p11():
    h = 500
    g = loc_spill(W, h, seed=15, horizon=.55)
    gy = h * .86
    ms = murmur(1.0, -1)
    g += repeat(ms, [(120, gy - 30, .5, True), (250, gy - 70, .42, True), (690, gy - 20, .55), (560, gy - 80, .4), (790, gy - 90, .38)])
    s, _ = shot_wide("wren_tunic", "wren_exile", h, J(), V, x=400, s=.3, ground=gy)
    g += s + mist(-100, gy - 90, W + 200, 160, n=7, color="#7a5ab0", op=.3, seed=4)
    return panel(h, g + vignette(W, h, .65), zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 600
    g = loc_spill(W, h, seed=16)
    s, z = shot_bust("wren_tunic", h, J(sweat=True, eyes="half", look=(3, 0)), None, side=-1, s=1.5)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


# ---------------------------------------------------------------- P13
def p13():
    h = 640
    g = loc_spill(W, h, seed=17, horizon=.5)
    g += R(0, h * .66, W, 6, "#3a3048", op=.6)
    for i in range(6):
        g += P(f"M {i * 150 + 20} {h} L {i * 150 + 90} {h * .62}", stroke="#2a2038", sw=3, op=.6)
    g += repeat(murmur(1.0, 1), [(120, h * .78, .85), (-20, h * .86, 1.0), (260, h * .7, .5), (-70, h * .74, .7)])
    s, _ = shot_wide("wren_tunic", "wren_exile", h, J(eyes="pin", sweat=True), V, x=560, s=.62, ground=h * .94)
    g += s + speed_lines(560, h * .5, W, h, n=60, r0=300, color="#c9a5ff", op=.25, seed=3)
    g += mist(-100, h * .7, W + 200, 160, n=6, color="#6a3ab0", op=.3, seed=6)
    return panel(h, dutch(g, h, -4) + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P14
def p14():
    h = 640
    g = loc_spill(W, h, seed=18) + R(0, 0, W, h, "#000", op=.25)
    g += G(murmur(1.0, 1), 470, h * .98, 1.5) if False else ""
    g += repeat(murmur(1.0, 1), [(300, h * .98, 1.7)])
    g += mud_splash(250, 300, 190, seed=7, col="#07040c", hl="#b48cff")
    s, _ = shot_bust("wren_tunic", h, J(eyes="wide", brow="worried", mouth="o"), V, side=-1, s=1.3)
    g += s + shot_impact(h, 250, 300, "#ffffff")[0] + vignette(W, h, .5)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P15
def p15():
    h = 600
    g = loc_spill(W, h, seed=19) + mud_splash(180, 560, 130, seed=9, col="#07040c", hl="#b48cff")
    s, _ = shot_close("wren_tunic", h, J(look=(-3, 5), eyes="half", brow="flat"), None, side=-1, tilt=-14)
    g += s + speed_lines(250, 300, W, h, n=30, r0=330, color="#ffffff", op=.15, seed=2)
    return panel(h, g + vignette(W, h, .55), zone="right", at=[(52, 12, 40)])


# ---------------------------------------------------------------- P16
def p16():
    h = 600
    g = mood_bg("night", h, seed=20) + R(0, 0, W, h, "#02030a", op=.5)
    s, _ = shot_eyes("wren_tunic", 520, J(eyes="normal", brow="flat"), dict(NIGHT, rim="#b48cff"))
    g += G(s, 0, 40)
    slab = P(f"M -20 -10 L {W + 20} -10 L {W + 20} 190 L 560 215 L 380 170 L 180 205 L -20 170 Z", "#0a0910", stroke="#2a2438", sw=3)
    slab += P("M 120 190 l 30 40 l -20 60 M 600 210 l -20 50", stroke="#07060b", sw=14)
    g += slab
    g += P(f"M -20 {h} L -20 470 L 200 500 L 420 470 L 700 505 L {W + 20} 470 L {W + 20} {h} Z", "#050409")
    g += P("M 430 -10 l -14 80 l 24 60 l -10 60", stroke="#8a5cff", sw=3, op=.7, flt="glow")
    g += mist(-100, 300, W + 200, 220, n=5, color="#4a3a90", op=.25, seed=2)
    return panel(h, g + vignette(W, h, .8), zone="bottom")


# ---------------------------------------------------------------- P17
def p17():
    h = 600
    act = repeat(murmur(1.0, -1), [(250, 330, .42), (560, 300, .38, True), (420, 260, .3)])
    g = crack_view(h, 21, act)
    return panel(h, g + vignette(W, h, .7), zone="bottom")


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    rat = P("M 0 0 q 10 -24 34 -20 q 16 -2 24 10 q -12 14 -30 12 q -18 4 -28 -2 Z", "#0a0710", stroke="#6a4a9a", sw=1.5)
    rat += C(46, -10, 2.5, "#ffd56b") + P("M -4 4 q -24 6 -34 -6", stroke="#0a0710", sw=3)
    act = repeat(murmur(1.0, 1), [(300, 360, .5), (440, 330, .45)]) + repeat(rat, [(560, 330, 1.2)])
    act += P("M 520 300 l 14 -10 M 536 320 l 16 0", stroke="#ffd56b", sw=2, op=.6)
    g = crack_view(h, 22, act, tilt=-6)
    return panel(h, g + vignette(W, h, .7), zone="bottom")


# ---------------------------------------------------------------- P19
def p19():
    h = 600
    g = loc_spill(W, h, seed=23, horizon=.4)
    g += E(400, 380, 300, 90, "#07040c") + E(400, 360, 230, 50, "#14102a", op=.8)
    g += P("M 300 400 C 290 330 340 300 400 300 C 470 300 520 340 500 400 Z", "#0d0818", stroke="#3a2c52", sw=3)
    for i in range(7):
        g += P(f"M {330 + i * 22} 390 q {-10 + i * 4} -60 {i * 4} -90", stroke="#6a4a9a", sw=3, op=.7)
    s, _ = shot_hand(h, "open", x=410, y=170, s=2.6, ang=180, skin="#5a4a6a", lit=V, side=1)
    g += G(s, 0, 0, 1, op=.4) + rglow(400, 330, 160, "#8a5cff", .3)
    g += particles(250, 200, 300, 250, n=20, color="#c9a5ff", rmax=2.4, seed=3)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P20
def p20():
    h = 640
    g = loc_spill(W, h, seed=24, horizon=.55) + R(0, 0, W, h, "#0a2a1a", op=.12)
    rat = P("M 0 0 q 10 -24 34 -20 q 16 -2 24 10 q -12 14 -30 12 q -18 4 -28 -2 Z", "#0a0710", stroke="#6a4a9a", sw=1.5)
    g += repeat(rat, [(220, h * .7, 1.4)])
    g += repeat(murmur(1.0, -1), [(560, h * .78, .85)])
    hud = hud_box(300, h * .36, 520 - 60, h * .46, "#7dffb0", "MURMUR") + hud_box(150, h * .5, 150, 110, "#ffcf6a", "PREY")
    hud += R(100, h * .86, 600, 14, "#0a2a1a", stroke="#7dffb0", sw=2) + R(100, h * .86, 240, 14, "#7dffb0", op=.8) + R(340, h * .86, 120, 14, "#ffcf6a", op=.8) + R(460, h * .86, 180, 14, "#ff7a7a", op=.8)
    hud += T(100, h * .86 - 8, "WIND-UP 24f", 22, "#7dffb0") + T(340, h * .86 - 8, "LUNGE", 22, "#ffcf6a") + T(460, h * .86 - 8, "RECOVERY 36f", 22, "#ff7a7a")
    hud += T(500, h * .36 + 30, "CORE EXPOSED", 24, "#ff7a7a", anchor="middle")
    g += hud + R(0, 0, W, h, "none", stroke="#7dffb0", sw=3, op=.2) + vignette(W, h, .7)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P21
def p21():
    h = 620
    g = loc_spill(W, h, seed=25, horizon=.4)
    g += P(f"M 0 {h} L 80 400 L 220 440 L 360 380 L 520 450 L 700 410 L {W} {h} Z", "#0a0710", stroke="#2a2038", sw=3)
    g += rebar(150, 470, 560, 150, 12)
    s, _ = shot_hand(h, "fist", x=560, y=120, s=2.2, ang=34, skin="#cfc6d8", lit=V, side=-1)
    g += s + particles(100, 300, 500, 300, n=24, color="#8a7aa8", rmax=2.5, seed=3, flt=None)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P22
def p22():
    h = 700
    g = loc_spill(W, h, seed=26)
    s, z = shot_hero("wren_tunic", "wren_exile", h, J(brow="sharp", eyes="half"), V, x=560)
    return panel(h, g + s + vignette(W, h, .6), zone="left")


# ---------------------------------------------------------------- P23
def p23():
    h = 600
    g = loc_spill(W, h, seed=27, horizon=.5)
    gy = h * .92
    ghost = fig("wren_tunic", "wren_exile", 330, gy, .6, J(), rim="#b48cff", lit=V)
    g += G(ghost, 0, 0, 1, op=.25) + G(ghost, 50, 0, 1, op=.15)
    g += fig("wren_tunic", "wren_exile", 430, gy, .6, J(), rim="#b48cff", lit=V)
    g += repeat(murmur(1.0, 1), [(260, gy, 1.2)])
    g += speed_lines(420, h * .5, W, h, n=70, r0=260, color="#c9a5ff", op=.35, seed=4) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(40, 8, 30)])


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = mood_bg("violet", h, seed=28)
    g += repeat(murmur(1.0, 1), [(380, h * .98, 1.9)])
    g += rglow(470, 440, 120, "#b48cff", .6)
    g += rebar(120, 80, 440, 430, 16)
    s, _ = shot_hand(h, "fist", x=110, y=30, s=2.0, ang=-36, skin="#cfc6d8", lit=V, side=1)
    g += s + shot_impact(h, 450, 430, "#c9a5ff")[0] + vignette(W, h, .55)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = mood_bg("fire", h, seed=29) + loc_spill(W, h, seed=29, horizon=.6).replace('<', '<', 1) * 0
    s, z = shot_bust("wren_tunic", h, J(mouth="open", eyes="half", look=(3, 0)), FIRE, side=-1, s=1.5)
    g += s + knot(560, 360, 30, "#b78cff", 5)
    for i in range(6):
        g += note_glyph(520 + i * 38, 180 - (i % 3) * 30, 1.1, "#ffd56b")
    g += rglow(560, 360, 220, "#ffd56b", .25) + vignette(W, h, .5)
    return panel(h, g, zone="right", at=[(52, 8, 44), (52, 20, 40)])


# ---------------------------------------------------------------- P26
def p26():
    h = 1200
    g = mood_bg("dusk", h, seed=30)
    cells = [
        (0, 0, 800, 270, "bait"), (0, 280, 800, 270, "dodge"), (0, 560, 800, 270, "stab"), (0, 840, 800, 360, "gnaw")]
    ms = murmur(1.0, 1)
    for i, (x, y, w, ch, kind) in enumerate(cells):
        cid = uid("mc")
        sk = 36 if i % 2 else -36
        poly_ = f"M {x - 10} {y} L {W + 10} {y + sk * (0 if i == 0 else .5)} L {W + 10} {y + ch} L {x - 10} {y + ch - sk * .5} Z"
        cell = loc_spill(W, ch + 80, seed=30 + i, horizon=.5)
        gy = ch * .88
        if kind == "bait":
            cell += fig("wren_tunic", "wren_exile", 620, gy, .22, J(brow="sharp"), rim="#b48cff", lit=V) + repeat(ms, [(220, gy, .5)])
        elif kind == "dodge":
            cell += fig("wren_tunic", "wren_exile", 520, gy, .22, J(), rim="#b48cff", lit=V) + repeat(ms, [(330, gy, .62)]) + speed_lines(400, ch / 2, W, ch, n=40, r0=200, color="#c9a5ff", op=.3, seed=2)
        elif kind == "stab":
            cell += repeat(ms, [(380, gy, .8)]) + rglow(430, gy - 100, 80, "#b48cff", .7) + rebar(200, 20, 410, gy - 100, 10)
        else:
            cell += G(hd("wren_tunic", 250, 170, 1.15, J(mouth="open", eyes="half"), V), 0, 0, 1) + knot(500, 160, 24, "#b78cff", 3)
            cell += sys_window(520, 40, 230, ["Lv 5"], kind="under", size=26) if False else ""
        g += f'<defs><clipPath id="{cid}"><path d="{poly_}"/></clipPath></defs><g clip-path="url(#{cid})">{G(cell, 0, y, 1)}</g>'
        g += P(poly_, stroke="#c9a5ff", sw=3, op=.7)
        g += sys_window(560, y + 30, 190, [f"Lv {i + 2}"], kind="under", size=26)[0]
        g += T(60, y + ch - 20, f"Knots {2 + i * 3}", 28, "#ffd56b")
    for i in range(10):
        g += note_glyph(80 + (i * 83) % 700, 120 + i * 105, 1.2, "#ffd56b")
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P27
def p27():
    h = 620
    g = loc_spill(W, h, seed=31)
    head_ = E(460, 560, 330, 160, "#1c1a24", stroke="#3a3648", sw=3) + E(460, 540, 280, 120, "#2a2734")
    head_ += P("M 360 520 q 40 -30 80 0 M 500 520 q 40 -30 80 0", stroke="#0a0910", sw=8) + P("M 450 560 q 20 30 40 0", stroke="#0a0910", sw=6)
    head_ += P("M 300 480 l 40 40 l -20 50", stroke="#07060b", sw=5)
    s, _ = shot_bust("wren_tunic", h, J(eyes="half", look=(3, 0)), V, side=-1, s=1.4)
    g += s + head_ + rebar(330, 600, 700, 470, 12)
    return panel(h, g + vignette(W, h, .6), zone="right")


# ---------------------------------------------------------------- P28
def p28():
    h = 720
    g = loc_spill(W, h, seed=32) + rglow(400, 330, 330, "#8a5cff", .35)
    s, _ = shot_back("wren_tunic", h, rim="#b48cff", x=400, s=1.7)
    g += s + particles(0, 0, W, h, n=36, color="#c9a5ff", rmax=2.2, seed=6) + vignette(W, h, .6)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P29
def p29():
    h = 560
    g = loc_spill(W, h, seed=33, horizon=.6)
    for i in range(7):
        g += E(520, 250, 60 + i * 70, 30 + i * 36, "none", stroke="#d8b8ff", sw=5 - i * .5, op=.65 - i * .08)
    s, _ = shot_wide("wren_tunic", "wren_exile", h, J(eyes="wide"), V, x=180, s=.34, ground=h * .9)
    g += s + vignette(W, h, .6)
    return panel(h, dutch(g, h, 2), zone="top", at=[(30, 82, 50)])


# ---------------------------------------------------------------- P30
def p30():
    h = 760
    g = mood_bg("violet", h, seed=34) + mist(-100, 300, W + 200, 300, n=8, color="#7a4ad0", op=.3, seed=5)
    by = h * .8
    g += P(f"M -20 {by} Q 400 {by - 80} {W + 20} {by} L {W + 20} {by + 60} L -20 {by + 60} Z", "#120c1c", stroke="#3a2c52", sw=3)
    g += R(0, by + 60, W, h, "#05040a")
    g += wail(1.45).replace("<g", "<g", 1) if False else G(wail(.92), 460, by - 14, 1)
    g += rglow(330, by - 450, 100, "#b48cff", .35) + mist(-100, by - 20, W + 200, 100, n=6, color="#6a4aa0", op=.3, seed=7)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(6, 4, 60)])


def pillar(x, w, h, top=0):
    g = R(x, top, w, h, "#1c1626", stroke="#3a2c52", sw=3) + R(x + 6, top, 10, h, "#3a3050", op=.7)
    g += R(x - 14, top + h - 40, w + 28, 40, "#150f1e") + P(f"M {x + w * .4} {top + 60} l 12 40 l -10 30 l 8 40", stroke="#0a0710", sw=3)
    return g


def wail_at(hx, hy, s=1.0, rot=0):
    """Wail positioned so its masked head sits at (hx, hy)"""
    return G(wail(s), hx + 156 * s, hy + 506 * s, 1, rot=rot)


# ---------------------------------------------------------------- P31
def p31():
    h = 420
    g = loc_spill(W, h, seed=35)
    g += hd("wren_tunic", 260, 230, 1.5, J(eyes="half", brow="flat"), V) + vignette(W, h, .6)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P32
def p32():
    h = 640
    g = mood_bg("violet", h, seed=36) + loc_spill(W, h, seed=36, horizon=.6)
    g += wail_at(600, 120, 1.15) + rglow(600, 120, 140, "#b48cff", .3)
    g += hd("wren_tunic", 330, 380, 1.5, J(eyes="normal", look=(4, 0)), V)
    g += pillar(-10, 190, h) + pillar(560, 20, h) * 0
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(48, 5, 30), (48, 16, 30)])


# ---------------------------------------------------------------- P33
def p33():
    h = 600
    g = mood_bg("dusk", h, seed=37)
    cid1, cid2 = uid("sp"), uid("sp")
    L = f"M 0 0 L 470 0 L 330 {h} L 0 {h} Z"
    Rp = f"M 470 0 L {W} 0 L {W} {h} L 330 {h} Z"
    left = mood_bg("violet", h, 3) + wail_at(190, 330, 2.0) + rglow(190, 300, 260, "#b48cff", .25)
    right = loc_spill(W, h, seed=38) + hd("wren_tunic", 600, 320, 1.9, J(eyes="normal"), V)
    g += (f'<defs><clipPath id="{cid1}"><path d="{L}"/></clipPath><clipPath id="{cid2}"><path d="{Rp}"/></clipPath></defs>'
          f'<g clip-path="url(#{cid1})">{left}</g><g clip-path="url(#{cid2})">{right}</g>')
    g += P("M 470 0 L 330 " + str(h), stroke="#ffffff", sw=5, op=.9)
    return panel(h, g + vignette(W, h, .5), zone="split")


# ---------------------------------------------------------------- P34
def p34():
    h = 500
    g = loc_spill(W, h, seed=39)
    s, _ = shot_eyes("wren_tunic", h, J(), V)
    g += s
    for i in range(6):
        g += P(f"M 830 {160 + i * 24} q -120 {-12 + i * 5} -300 {-30 + i * 14}", stroke="#c9a5ff", sw=5, op=.18)
    g += mist(300, 100, 600, 300, n=5, color="#9a7ac8", op=.25, seed=3)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P35
def p35():
    h = 600
    g = mood_bg("violet", h, seed=40)
    for side in (0, 1):
        for i in range(9):
            x = 40 + side * 720
            y = -20 + i * 75
            g += E(x, y, 20, 32, "none", stroke="#8a5cff", sw=6, op=.8, rot=0 if i % 2 else 90) + E(x, y, 20, 32, "none", stroke="#d8b8ff", sw=1.5, op=.7, rot=0 if i % 2 else 90)
    g += rglow(400, 300, 300, "#8a5cff", .25)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P36
def p36():
    h = 620
    g = loc_spill(W, h, seed=41) + rglow(400, 300, 320, "#8a5cff", .18)
    s, z = shot_close("wren_tunic", h, J(eyes="half", brow="flat"), V, side=1)
    return panel(h, g + s + vignette(W, h, .6), zone=z)


# ---------------------------------------------------------------- P37
def p37():
    h = 640
    g = loc_spill(W, h, seed=42, horizon=.6)
    g += pillar(120, 120, h) * 0
    g += wail_at(520, 260, 1.5) + shot_impact(h, 380, 300, "#ffffff")[0]
    rnd = random.Random(8)
    for _ in range(18):
        x, y = rnd.uniform(60, 700), rnd.uniform(80, 560)
        r = rnd.uniform(14, 44)
        g += P(f"M {x:.0f} {y:.0f} l {r:.0f} {-r * .4:.0f} l {r * .3:.0f} {r:.0f} l {-r:.0f} {r * .3:.0f} Z", "#1c1626", stroke="#3a2c52", sw=2)
    g += rglow(380, 300, 200, "#e8d8ff", .35) + vignette(W, h, .5)
    return panel(h, g, zone="top", at=[(60, 80, 30)])


# ---------------------------------------------------------------- P38
def p38():
    h = 620
    g = loc_underpass_bridge(W, h, seed=43)
    dy = h * .52
    g += wail_at(60, dy - 520 * .5 - 20, .5)
    s, _ = shot_wide("wren_tunic", "wren_exile", h, J(look=(5, 0)), V, x=250, s=.42, ground=dy + 6)
    g += s + C(500, dy + 10, 50, "none", stroke="#ffcf6a", sw=3, op=.9)
    g += hud_box(20, 60, 230, 190, "#7dffb0", "NECK SWING COVERS RECOVERY")
    g += mist(-100, dy + 120, W + 200, 140, n=5, color="#5a3a90", op=.25, seed=4)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P39
def p39():
    h = 640
    g = loc_underpass_bridge(W, h, seed=44, deck=.62)
    g += wail_at(100, 150, .85)
    flier = fig("wren_tunic", "wren_exile", 0, 190, .42, J(eyes="wide"), rim="#b48cff", lit=V)
    g += G(flier, 440, 230, 1, rot=62)
    g += mud_splash(390, 270, 120, seed=3, col="#07040c", hl="#b48cff")
    g += speed_lines(440, 230, W, h, n=50, r0=200, color="#ffffff", op=.3, seed=5) + vignette(W, h, .5)
    return panel(h, g, zone="bottom", at=[(40, 4, 40), None])


# ---------------------------------------------------------------- P40
def p40():
    h = 640
    g = loc_underpass_bridge(W, h, seed=45, deck=.86)
    g += wail_at(250, 40, .9, rot=-14) + P("M 560 560 l 60 8 l 30 -8 M 620 540 l 50 -20", stroke="#c9a5ff", sw=3, op=.4)
    s, _ = shot_hero("wren_tunic", "wren_exile", h, J(eyes="wide", brow="worried"), V, x=640)
    g += s + P("M 560 600 q 60 20 120 10", stroke="#c9a5ff", sw=4, op=.4)
    return panel(h, dutch(g, h, 3) + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P41
def p41():
    h = 520
    g = loc_underpass_bridge(W, h, seed=46, deck=.4, gap=True)
    g += wail_at(250, 200, .4, rot=24)
    rnd = random.Random(9)
    for _ in range(14):
        x, y = rnd.uniform(260, 560), rnd.uniform(160, 480)
        r = rnd.uniform(10, 30)
        g += P(f"M {x:.0f} {y:.0f} l {r:.0f} {-r * .4:.0f} l {r * .3:.0f} {r:.0f} l {-r:.0f} {r * .3:.0f} Z", "#1c1626", stroke="#3a2c52", sw=2)
    g += fig("wren_tunic", "wren_exile", 520, 150, .2, J(), rim="#b48cff", lit=V) + rebar(480, 80, 440, 150, 6)
    g += mud_splash(300, 500, 120, seed=2, col="#05040a", hl="#6a4a9a")
    return panel(h, g + vignette(W, h, .55), zone="top")


# ---------------------------------------------------------------- P42
def p42():
    h = 680
    g = mood_bg("violet", h, seed=47)
    g += G(wail(1.7), 560, 460 + 300 * 1.7, 1) + rglow(450, 440, 150, "#b48cff", .8)
    g += shot_impact(h, 450, 440, "#d8b8ff")[0]
    g += rebar(250, 230, 450, 440, 16)
    g += hd("wren_tunic", 190, 170, 1.4, J(glow="#b48cff", eyes="wide", mouth="flat"), dict(V, rim="#d8b8ff"), rot=-8)
    g += T(620, 250, "x2", 120, "#ffd84d", font="Bangers", stroke="#000", sw=8, rot=-8, anchor="middle")
    return panel(h, g + vignette(W, h, .5), zone="bottom", at=[(8, 80, 30)])


# ---------------------------------------------------------------- P43
def p43():
    h = 620
    g = loc_black_water(W, h, seed=48, horizon=.35)
    g += mud_splash(400, 400, 300, seed=11, col="#0a0e24", hl="#9aaaff")
    g += E(400, 420, 220, 60, "none", stroke="#b8c8ff", sw=4, op=.6) + E(400, 420, 320, 90, "none", stroke="#8a9aff", sw=2, op=.4)
    g += repeat(fig("wren_tunic", "wren_exile", 0, 0, .16, J(eyes="wide"), rim="#b48cff", lit=V), [(330, 380)])
    g += G(wail(.35), 480, 440, 1, rot=30) + particles(0, 0, W, h, n=40, color="#d8e0ff", rmax=3, seed=3)
    return panel(h, g + vignette(W, h, .5), zone="top")


# ---------------------------------------------------------------- P44
def p44():
    h = 600
    g = loc_black_water(W, h, seed=49, horizon=.4)
    for i in range(4):
        g += E(400, 380, 80 + i * 60, 14 + i * 8, "none", stroke="#8a9aff", sw=2, op=.5 - i * .1)
    g += G(_b._wail_mask(), 400, 340, 3.0, op=.85) + rglow(400, 340, 160, "#b48cff", .3)
    g += particles(250, 150, 300, 300, n=30, color="#e8e0ff", rmax=2.5, seed=4)
    return panel(h, g + vignette(W, h, .6), zone="top", at=[(52, 10, 36)])


# ---------------------------------------------------------------- P45
def p45():
    h = 640
    g = loc_black_water(W, h, seed=50, horizon=.5)
    s, _ = shot_bust("wren_tunic", h, J(eyes="wide", look=(2, 2)), V, side=-1, s=1.45)
    g += s
    g += R(0, h * .74, W, h * .26, "#05060c", op=.92) + E(230, h * .74, 190, 10, "none", stroke="#8a9aff", sw=2, op=.6) + E(230, h * .74, 120, 6, "none", stroke="#b8c8ff", sw=2, op=.5)
    hs, _ = shot_hand(h, "hold", x=560, y=h + 60, s=2.0, ang=180, skin="#cfc6d8", lit=V, side=-1)
    g += hs + knot(556, h * .6, 34, "#b78cff", 7) + vignette(W, h, .5)
    return panel(h, g, zone="right")


# ---------------------------------------------------------------- P46
def p46():
    h = 620
    g = loc_spill(W, h, seed=51)
    s, _ = shot_close("wren_tunic", h, J(mouth="open", eyes="half", glow="#b48cff"), FIRE, side=-1)
    g += s + knot(470, 380, 28, "#b78cff", 4) + rglow(470, 380, 160, "#ffd56b", .3)
    cid = uid("ci")
    ins = mood_bg("dusk", 300, 3) + R(20, 0, 140, 130, "#2a4a2a", stroke=LINE, sw=3)
    hs, _ = shot_hand(300, "hold", x=90, y=110, s=1.1, ang=0, skin="#e9cfc0", lit=None)
    ins += P("M 20 40 l 140 0 M 20 80 l 140 0", stroke="#1a3a1a", sw=3, op=.6) + hs
    g += f'<defs><clipPath id="{cid}"><circle cx="640" cy="170" r="130"/></clipPath></defs><g clip-path="url(#{cid})">{G(ins, 550, 40, 1.3)}</g>' + C(640, 170, 130, "none", stroke="#fff", sw=4, op=.9)
    return panel(h, g + vignette(W, h, .5), zone="top", at=[None, None, (50, 55, 44)])


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = loc_black_water(W, h, seed=52, horizon=.4)
    gy = h * .72
    g += fig("wren_tunic", "wren_exile", 420, gy, .36, J(look=(0, 4), eyes="half"), rim="#9aaaff", lit=V)
    g += E(420, gy + 30, 160, 70, "#0a0910", stroke="#2a2438", sw=3) + P("M 300 gy l 0 0".replace("gy", str(int(gy))), stroke="none")
    g += R(0, gy + 22, W, h, "#05060c", op=.75) + E(420, gy + 24, 140, 8, "none", stroke="#8a9aff", sw=2, op=.5)
    g += R(404, gy - 40, 26, 20, "#7a4a2a", rx=3, op=.9) + C(417, gy - 30, 18, "#ffd56b", op=.25, flt="blur6")
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P48
def p48():
    h = 760
    g = R(0, 0, W, h, "#1a140c") + R(30, 30, 740, h - 60, "#b9a37a", rx=10) + R(30, 30, 740, h - 60, "none", rx=10, stroke="#5a4020", sw=6)
    rnd = random.Random(12)
    for _ in range(14):
        g += E(rnd.uniform(60, 740), rnd.uniform(60, h - 60), rnd.uniform(20, 90), rnd.uniform(14, 50), "#6a4a28", op=.12, flt="blur14")
    g += P(f"M 400 30 L 400 {h - 30}", stroke="#5a4020", sw=2, op=.4)
    return panel(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = R(0, 0, W, h, "#b9a37a") + R(0, 0, W, h, "#1a140c", op=.2)
    for i in range(8):
        g += P(f"M 60 {120 + i * 46} q 160 {-6 + (i % 3) * 6} 330 -2 t 340 4", stroke="#4a3418", sw=3, op=.35 if i < 6 else .75)
    g += E(300, 450, 70, 20, "#4a3418", op=.3, flt="blur6")
    hs, _ = shot_hand(h, "relaxed", x=330, y=-30, s=2.6, ang=-12, skin="#9a8a8a", lit=V, side=1)
    g += hs + R(0, 0, W, h, "#000", op=.18) + vignette(W, h, .5)
    return panel(h, g, zone="bottom")


# ---------------------------------------------------------------- P50
def p50():
    h = 640
    g = mood_bg("dusk", h, seed=53) + loc_spill(W, h, seed=53, horizon=.55)
    s, _ = shot_bust("wren_tunic", h, J(eyes="normal", brow="flat", look=(-3, -1)), V, side=1, s=1.6)
    d = R(-60, -80, 120, 160, "#4a3a2a", rx=8, stroke=LINE, sw=3) + R(-50, -70, 100, 140, "#5a4a3a", rx=6)
    g += s + G(d, 150, 540, .8, rot=-10) + vignette(W, h, .6)
    return panel(h, g, zone="left", at=[(6, 6, 40), (6, 22, 40)])


# ---------------------------------------------------------------- P51
def p51():
    h = 1100
    g = loc_black_water(W, h, seed=54, horizon=.45)
    g += mist(-100, 300, W + 200, 400, n=8, color="#6a4aa0", op=.3, seed=6)
    g += mud_splash(400, 560, 280, seed=13, col="#0a0e24", hl="#9aaaff")
    g += repeat(murmur(1.0, -1), [(400, 600, 1.7)])
    g += rglow(400, 460, 120, "#b48cff", .5) + rebar(560, h - 180, 420, 470, 14)
    s, _ = shot_back("wren_tunic", h, rim="#b48cff", x=400, s=1.8)
    g += s + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[None, (60, 90, 30)])


# ---------------------------------------------------------------- P52
def p52():
    h = 620
    g = mood_bg("fire", h, seed=55)
    s, _ = shot_close("wren_tunic", h, J(mouth="open", eyes="half", glow="#b48cff"), FIRE, side=-1)
    g += s + knot(560, 330, 44, "#b78cff", 9) + rglow(560, 330, 260, "#ffd56b", .35)
    for i in range(8):
        g += note_glyph(450 + i * 40, 120 + (i % 4) * 60, 1.5, "#ffd56b")
    return panel(h, g + vignette(W, h, .5), zone="right", at=[None, (50, 62, 46)])


# ---------------------------------------------------------------- P53
def p53():
    h = 1100
    g = mood_bg("violet", h, seed=56) + rglow(400, 450, 520, "#8a5cff", .5)
    g += shot_impact(h, 400, 450, "#c9a5ff")[0]
    g += hd("wren_tunic", 400, 420, 3.0, J(glow="#b48cff", eyes="pin", mouth="grit", brow="angry"), dict(V, rim="#e0ccff"), body=False)
    for sx in (-1, 1):
        x = 400 + sx * 250
        g += P(f"M {x - sx * 200} 760 Q {x + sx * 40} 700 {x + sx * 120} 800 L {x + sx * 90} 960 L {x - sx * 200} 1000 Z", "#0a0810", stroke="#b48cff", sw=3)
        g += P(f"M {x - sx * 150} 800 Q {x + sx * 20} 760 {x + sx * 90} 830", stroke="#6a5aa0", sw=3, op=.8)
        g += P(f"M {x + sx * 120} 800 l {sx * 40} -70 l {-sx * 10} 80 Z", "#0a0810", stroke="#b48cff", sw=2)
    g += cracks(400, 700, n=8, length=160, color="#d8b8ff", seed=3)
    g += particles(0, 0, W, h, n=50, color="#d8b8ff", rmax=3, seed=7)
    return panel(h, g + vignette(W, h, .6), zone="bottom")


# ---------------------------------------------------------------- P54
def p54():
    h = 600
    g = loc_spill(W, h, seed=57, horizon=.4) + rglow(400, 300, 300, "#8a5cff", .25)
    hs, _ = shot_hand(h, "open", x=400, y=60, s=3.4, ang=0, skin="#16121e", lit=dict(V, rim="#d8b8ff"), side=1)
    g += hs + cracks(400, 160, n=8, length=90, color="#d8b8ff", seed=5, spread=math.pi, base=0)
    return panel(h, g + vignette(W, h, .6), zone="top")


# ---------------------------------------------------------------- P55
def p55():
    h = 420
    g = loc_spill(W, h, seed=58, horizon=.3)
    g += E(400, 340, 280, 50, "#0a0910", stroke="#2a2438", sw=3) + E(400, 312, 230, 30, "#1c1a24")
    g += G(crumb(2.8, True), 400, 330, 1) + rglow(400, 290, 120, "#8a5cff", .2) + vignette(W, h, .6)
    return panel(h, g, zone="top", at=[(50, 30, 40)])


# ---------------------------------------------------------------- P56
def p56():
    h = 640
    g = loc_spill(W, h, seed=59)
    s, _ = shot_close("wren_tunic", h, J(mouth="open", eyes="half", glow="#b48cff"), V, side=-1)
    g += s + E(580, 590, 200, 30, "#0a0910") + G(crumb(2.2, True), 580, 590, 1)
    return panel(h, g + vignette(W, h, .55), zone="right", at=[(48, 10, 30)])


# ---------------------------------------------------------------- P57
def p57():
    h = 600
    g = loc_spill(W, h, seed=60, horizon=.35) + E(590, 540, 200, 30, "#0a0910")
    g += G(crumb(2.4, True), 590, 540, 1)
    hs, _ = shot_hand(h, "open", x=580, y=-60, s=3.2, ang=0, skin="#16121e", lit=dict(V, rim="#d8b8ff"), side=1)
    g += hs + rglow(590, 450, 140, "#8a5cff", .2) + vignette(W, h, .6)
    return panel(h, g, zone="left")


# ---------------------------------------------------------------- P58
def p58():
    h = 420
    g = R(0, 0, W, h, "#05040a")
    cells = [(0, 70, 200), (275, 120, 210), (550, 90, 230)]
    fg = fig("wren_tunic", "wren_exile", 0, 0, .27, J(), rim="#b48cff", lit=V)
    for i, (x, jx, cx) in enumerate(cells):
        cid = uid("c")
        cell = loc_spill(260, h, seed=61 + i, horizon=.55) + fig("wren_tunic", "wren_exile", jx, h * .88, .27, J(), rim="#b48cff", lit=V) + E(cx, h * .88, 28, 5, "#000", op=.5) + G(crumb(.8), cx, h * .88, 1)
        g += f'<defs><clipPath id="{cid}"><rect x="{x}" y="0" width="250" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{G(cell, x, 0, 1)}</g>'
    return panel(h, g, zone="top", at=[(10, 4, 80)])


# ---------------------------------------------------------------- P59
def p59():
    h = 640
    g = loc_spill(W, h, seed=64)
    s, _ = shot_bust("wren_tunic", h, J(look=(3, 5), eyes="half"), V, side=-1, s=1.5)
    g += s + E(600, 580, 130, 22, "#0a0910") + G(crumb(2.0), 600, 580, 1) + vignette(W, h, .55)
    return panel(h, g, zone="top")


# ---------------------------------------------------------------- P60
def p60():
    h = 480
    g = loc_spill(W, h, seed=65, horizon=.55)
    gy = h * .86
    s, _ = shot_wide("wren_tunic", "wren_exile", h, J(), V, x=380, s=.36, ground=gy)
    g += s + G(crumb(.5), 408, gy - 262, 1)
    g += mist(-100, gy - 60, W + 200, 140, n=7, color="#8a6ac0", op=.35, seed=3) + vignette(W, h, .55)
    return panel(h, g, zone="top", at=[None, (60, 10, 30)])
