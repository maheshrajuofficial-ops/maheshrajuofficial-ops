"""Chapter 33: Solenne's Knot. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch29 import (F, dim, shadow, sil, crowd, lake, MK, JH, CALM, BLANK, FLAT, SOFT,
                           WORRY, WIDE, HARD, SMIRK, GOLDC, VIO, WHITE, ribbon, paper, plain)
from chapters.ch30 import J, JE, knot
from chapters.ch31 import steam, bubbles, jag
from chapters.ch32 import rhand, clipg, pt, count
import random

VI = VIOL
JK, JF = "wren_tunic", "wren_exile"
CO = COLD
E_N = dict(eyes="normal", mouth="flat", brow="flat")
E_S = dict(eyes="normal", mouth="frown", brow="soft")
E_W = dict(eyes="normal", mouth="frown", brow="worried")
E_G = dict(eyes="wide", mouth="open", brow="worried")
E_SH = dict(eyes="normal", mouth="open", brow="angry")
E_HD = dict(eyes="half", mouth="flat", brow="flat")
E_GR = dict(eyes="normal", mouth="grit", brow="angry")
E_SOB = dict(eyes="closed", mouth="sob", brow="worried", tears=True)


def lt(mood):
    return light_for(mood) or VI


def ghand(x, y, s=1.4, side=1, ang=180, pose="open", lit=None, glove=False, skin="#e9e3ec", arm=None, sleeve="#262a3a"):
    """Hand insert; a sleeved forearm runs off the panel opposite the fingers (arm=0 hides it)."""
    from cast import kit
    arm = 1600 / s if arm is None else arm

    def mk():
        L = kit.norm_lit(lit)
        sk = kit.skin_tones(skin, L)
        return kit.hand(0, 0, pose=pose, side=side, s=s, ang=ang, col=skin, sk=sk, L=L, glove=glove, arm=arm, sleeve=sleeve)
    return f'<g transform="translate({x},{y})">' + reuse("gh33", (pose, side, s, ang, skin, str(lit), glove, arm, sleeve), mk) + '</g>'


def chip(x, y, s=1.0, rot=0, cord=True):
    """A shard of black lantern-glass on a cord, violet light in its edge."""
    g = ""
    if cord:
        g += P("M 0,-8 Q -60,-120 -150,-200 M 0,-8 Q 70,-110 140,-190", stroke="#5a4a3a", sw=4)
    g += rglow(0, -4, 34, "#9a7bff", .45)
    g += P("M -22,10 L -26,-10 L -8,-26 L 18,-22 L 28,-2 L 14,16 Z", "#1c1626", stroke="#b48cff", sw=2)
    g += P("M -8,-26 L 18,-22 L 6,-4 L -10,-6 Z", "#3c3256") + P("M 18,-22 L 28,-2 L 14,16 L 6,-4 Z", "#120d1a") + P("M -22,10 L -10,-6 L 6,-4 L 14,16 Z", "#2a2238")
    g += P("M -26,-10 L -8,-26 L 18,-22 L 28,-2 L 14,16 L -22,10 Z", stroke="#b48cff", sw=1.4, flt="glow")
    g += P("M -10,-6 L 6,-4 L 14,16 M 6,-4 L 18,-22", stroke="#7a68a8", sw=.9, op=.7)
    g += P("M -7,-22 L 12,-20 L 5,-9 Z", "#ffffff", op=.9) + P("M 8,4 L 12,11", stroke="#b48cff", sw=1.4, flt="glow")
    return G(g, x, y, s, rot=rot)


def sphere(x, y, r=60, warm=True, inner=True):
    g = rglow(x, y, r * 2.6, "#e8f0ff", .55)
    g += E(x, y, r, r, "#dfe8ff", op=.5, stroke="#ffffff", sw=2.5, flt="glow")
    if warm:
        g += E(x, y, r * .5, r * .5, "#ffd8a0", flt="blur8") + E(x, y, r * .22, r * .22, "#fff6e0", flt="glow")
    g += P(f"M {x - r * .6:.0f},{y - r * .5:.0f} Q {x - r * .2:.0f},{y - r * .95:.0f} {x + r * .4:.0f},{y - r * .8:.0f}", stroke="#fff", sw=max(2, r * .06), op=.8)
    return g


def frame(x, gy, s=1.0, glow=True, broken=False):
    """Brass and crystal siphon frame: two posts, crossbars, crystal nodes, tubes. Feet at gy; ~560 tall at s=1."""
    g = ""
    for dx in (-110, 110):
        g += R(dx - 12, -560, 24, 560, "#8a6a30", stroke="#2a1a08", sw=3) + R(dx - 12, -560, 7, 560, "#d8b060", op=.6)
        g += E(dx, -540, 22, 22, "#bfe0ff", op=.8, stroke="#fff", sw=2, flt="glow" if glow else None)
    g += R(-130, -580, 260, 30, "#8a6a30", stroke="#2a1a08", sw=3) + R(-130, -580, 260, 8, "#d8b060", op=.6)
    g += R(-130, -20, 260, 24, "#8a6a30", stroke="#2a1a08", sw=3)
    for yy in (-440, -250):
        g += R(-110, yy, 220, 14, "#6a4e20", stroke="#2a1a08", sw=2)
    for k in range(5):
        xx = -80 + k * 40
        if broken and k % 2:
            continue
        g += P(f"M {xx},-580 Q {xx + 30},-690 {xx + 70 * (1 if k % 2 else -1)},-760", stroke="#bfe0ff", sw=7, op=.7) + P(f"M {xx},-580 Q {xx + 30},-690 {xx + 70 * (1 if k % 2 else -1)},-760", stroke="#fff", sw=2, op=.7)
    if glow:
        g += rglow(0, -300, 200, "#c8d8ff", .35)
    return G(g, x, gy, s)


def chest_ribbons(x, y, n=7, ln=220, s=1.0, seed=1, up=True):
    rnd = random.Random(seed)
    g = ""
    for i in range(n):
        a = -90 + rnd.uniform(-60, 60)
        g += ribbon(x + rnd.uniform(-14, 14) * s, y + rnd.uniform(-10, 10) * s, ln * rnd.uniform(.6, 1.1) * s, a, "#e0d0ff" if i % 2 else "#b8a0ff", 4 * s + 1, .9)
    return g


def cham(h, seed=1, tint=.0):
    g = loc_siphon_chamber(W, h, seed)
    if tint:
        g += dim(h, tint)
    return g


def crown_room(h, seed=1):
    return loc_crown_chamber(W, h, seed)


def pale_bg(h, seed=1, hz=.7, night=True):
    g = loc_pale(W, h, seed=seed, horizon=hz)
    if night:
        g += dim(h, .35, "#04030c")
    return g


def inner_tint(h, col="#c9d6ff", op=.1):
    return R(0, 0, W, h, col, op=op)


# ---------------------------------------------------------------- P1
def p1():
    h = 640
    g = cham(h, 331)
    g += fig("cassius", "cassius", 110, h * .96, .42, E_N, rim="#bfe6ff", lit=CO)
    g += fig("hask", "hask", 600, h * .98, .52, E_N, rim="#bfe6ff", lit=CO)
    # shackles of light
    g += E(300, h * .96, 140, 18, "#000", op=.35, flt="blur8")
    g += hd("solenne", 300, h * .74, 1.0, dict(eyes="normal", mouth="flat", brow="flat"), CO, rot=-3)
    for dx in (-70, 70):
        g += E(300 + dx, h * .93, 24, 9, "none", stroke="#d8f0ff", sw=4, flt="glow") + P(f"M {300 + dx},{h * .93} L {300 + dx * 2.2},{h}", stroke="#d8f0ff", sw=2.5, op=.8, flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 36), (40, 3, 56)])


# ---------------------------------------------------------------- P2
def p2():
    h = 520
    g = cham(h, 332, .45)
    g += rglow(400, h * .5, 300, "#9a7bff", .18)
    g += ghand(400, h * .58, 3.4, 1, 180, "open", lt("dusk"), sleeve="#f0ead8")
    g += chip(420, h * .52, 2.0)
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="top", at=[(3, 4, 54)])


# ---------------------------------------------------------------- P3
def p3():
    h = 520
    g = cham(h, 333, .5)
    s, zone = shot_close("solenne", h, dict(eyes="normal", mouth="flat", brow="flat"), lt("dusk"), side=-1)
    g += s
    g += chip(660, h * .34, 1.3)
    g += ghand(560, h * .84, 2.6, 1, 180, "open", lt("dusk"), sleeve="#e8e4ec")
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="right", at=[(52, 40, 44)])


# ---------------------------------------------------------------- P4
def p4():
    h = 560
    g = cham(h, 334, .5)
    s, zone = shot_two("hask", "cassius", h, E_N, dict(eyes="normal", mouth="flat", brow="soft"), lt("dusk"))
    g += s + chip(400, h * .72, 1.4, rot=-12, cord=False) + vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 50)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = cham(h, 335, .5)
    s, zone = shot_bust("cassius", h, dict(eyes="half", mouth="flat", brow="flat"), lt("dusk"), side=-1, s=1.6)
    g += s
    g += ghand(620, h * .74, 2.0, 1, 180, "open", lt("dusk"), glove=True, sleeve="#f0ead8")
    g += chip(640, h * .7, 1.3, cord=False)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="right", at=[(52, 5, 44), (52, 24, 44)])


# ---------------------------------------------------------------- P6
def p6():
    h = 480
    g = cham(h, 336, .6)
    s, zone = shot_hand(h, "fist", x=400, y=h * .5, s=3.4, ang=0, glove=True, skin="#2a2630", lit=lt("dusk"))
    g += s + P(f"M 360,{h * .3} Q 300,{h * .1} 250,0 M 440,{h * .3} Q 520,{h * .1} 560,0", stroke="#5a4a3a", sw=4)
    g += vignette(W, h, .65)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    g = cham(h, 337)
    g += fig("hask", "hask", 140, h * .95, .42, E_N, rim="#bfe6ff", lit=CO)
    g += frame(520, h * .95, .9)
    g += fig("solenne", "solenne", 520, h * .94, .58, dict(eyes="half", mouth="grit", brow="worried"), rim="#bfe6ff", lit=CO)
    for dy in (-380, -300, -230):
        g += R(430, h * .95 + dy * .9 * 0.55 - 6, 180, 8, "#8a6a30", op=.9)
    g += chest_ribbons(520, h * .95 - 380, 9, 240, .9, 7)
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top", at=[(2, 3, 38), (2, 14, 38)])


# ---------------------------------------------------------------- P8
def p8():
    h = 560
    g = cham(h, 338, .55)
    s, zone = shot_close("solenne", h, dict(eyes="normal", mouth="grit", brow="worried", welling=True), lt("dusk"), side=-1)
    g += s + ghand(640, h * .86, 2.4, 1, 180, "fist", lt("dusk"), sleeve="#e8e4ec")
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="right")


# ---------------------------------------------------------------- P9
def p9():
    h = 600
    g = lake(h, 339, "dusk", .55)
    g += rain(W, h, n=70, color="#b8c8e6", op=.25, seed=9)
    s, zone = shot_two("fennick", JK, h, dict(eyes="wide", mouth="open", brow="worried", sweat=True), JE(dict(eyes="normal", brow="flat")), lt("lake"), swap=False)
    g += s + paper(400, h * .7, 70, 90, rot=-14)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(48, 3, 48)])


# ---------------------------------------------------------------- P10
def p10():
    h = 520
    g = mood_bg("dusk", h, 340) + rglow(400, h * .5, 360, "#ffd890", .14)
    g += ghand(230, h * .94, 2.4, 1, 180, "hold", lt("dusk")) + ghand(570, h * .94, 2.4, -1, 180, "hold", lt("dusk"))
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    g = lake(h, 341, "dusk", .55) + dim(h, .3)
    g += shadow(170, h * .95, 70, .5) + fig(JK, JF, 170, h * .95, .5, JE(dict(eyes="normal", brow="flat")), rim="#9a7bff", lit=VI)
    g += hd("dorian", 600, h * .76, .95, dict(eyes="normal", mouth="frown", brow="angry"), VI)
    g += hd("iona", 760, h * .86, .75, E_S, VI)
    g += paper(220, h * .72, 50, 50, rot=30, col="#c8bca0")
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(36, 3, 48), (36, 26, 56)])


# ---------------------------------------------------------------- P12
def p12():
    h = 520
    g = pale_bg(h, 342, .72)
    g += shadow(260, h * .9, 40, .6) + fig(JK, JF, 260, h * .9, .3, JE(dict(eyes="normal", brow="flat")), rim="#9a7bff", lit=VI)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


def jar(x, y, w, hh, cols=("#b48cff", "#e8dcff"), tangle=6, seed=1, bright=False):
    """Big glass vessel with tangled ribbons of light inside. (x, y) = centre."""
    rnd = random.Random(seed)
    g = rglow(x, y, w * 1.2, cols[0], .45)
    g += R(x - w / 2, y - hh / 2, w, hh, "#9ab0ff", rx=w * .3, op=.14, stroke="#d8e4ff", sw=3)
    for i in range(tangle):
        pts = [(x + rnd.uniform(-w * .38, w * .38), y + rnd.uniform(-hh * .4, hh * .4)) for _ in range(4)]
        d = f"M {pts[0][0]:.0f},{pts[0][1]:.0f} C {pts[1][0]:.0f},{pts[1][1]:.0f} {pts[2][0]:.0f},{pts[2][1]:.0f} {pts[3][0]:.0f},{pts[3][1]:.0f}"
        g += P(d, stroke=cols[i % 2], sw=rnd.uniform(3, 7), op=.85, flt="glow")
    if bright:
        g += P(f"M {x - w * .3:.0f},{y + hh * .2:.0f} C {x:.0f},{y - hh * .5:.0f} {x + w * .1:.0f},{y + hh * .4:.0f} {x + w * .3:.0f},{y - hh * .2:.0f}", stroke="#fff6c8", sw=7, flt="glow")
    g += R(x - w / 2 - 6, y - hh / 2 - 14, w + 12, 18, "#6a5a8a", rx=6, stroke="#2a2040", sw=2)
    g += P(f"M {x - w * .36:.0f},{y - hh * .42:.0f} L {x - w * .36:.0f},{y + hh * .3:.0f}", stroke="#fff", sw=3, op=.4)
    return g


def plate(x, y, w, lines, size=17, hh=None):
    hh = hh or (len(lines) * size * 1.1 + 14)
    g = R(x - w / 2, y, w, hh, "#b8913c", rx=4, stroke="#4a3410", sw=2.5) + R(x - w / 2 + 3, y + 3, w - 6, 5, "#fff0b0", op=.35)
    for i, ln in enumerate(lines):
        g += T(x, y + 8 + size + i * size * 1.1 - 4, ln, size, "#2a1c06", font="VT323", anchor="middle")
    return g


def seam_line(x0, y0, x1, y1, wd=26):
    g = P(f"M {x0},{y0} L {x1},{y1}", stroke="#04020a", sw=wd)
    g += P(f"M {x0},{y0} L {x1},{y1}", stroke="#ffffff", sw=4, op=.9, flt="glow")
    g += P(f"M {x0 - 3},{y0} L {x1 - 3},{y1}", stroke="#9a7bff", sw=wd + 10, op=.3, flt="blur6")
    return g


# ---------------------------------------------------------------- P13
def p13():
    h = 560
    g = pale_bg(h, 343, .74)
    s, zone = shot_back(JK, h, "#9a7bff", x=210, s=1.35)
    g += s
    g += sys_window(430, 70, 330, ["REFRESH: STAGGERED", "Gap: 0 frames"], "mon", 24)[0]
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="bottom")


# ---------------------------------------------------------------- P14
def p14():
    h = 600
    g = pale_bg(h, 344, .78, night=False) + dim(h, .15)
    rnd = random.Random(14)
    for i in range(9):
        x = 40 + i * 85 + rnd.uniform(-20, 20)
        g += P(f"M {x:.0f},{h * .75:.0f} L {x + rnd.uniform(-20, 20):.0f},{rnd.uniform(0, h * .3):.0f}", stroke="#ffd56b", sw=rnd.uniform(3, 8), op=.55, flt="glow")
    g += E(400, h * .06, 160, 40, "#fff0b8", op=.5, flt="blur14")
    g += R(0, h * .78, W, h * .22, "#07040e", op=.9) + R(0, h * .78, W, 4, "#c9b8ff", op=.4)
    g += shadow(150, h * .96, 40, .5) + fig(JK, JF, 150, h * .97, .26, JE(dict(eyes="normal", brow="soft")), rim="#9a7bff", lit=VI)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P15
def p15():
    h = 640
    g = R(0, 0, W, h, "#04101e") + rglow(400, h * .5, 420, "#2a6ab8", .22)
    rnd = random.Random(15)
    cols = 8
    for r in range(9):
        for c in range(cols):
            x0, y0 = c * 100, r * 72
            # seam: diagonal gap where block index offset
            lit = (c + r) % 2 == 0
            col = "#3a9aff" if lit else "#1a5aa0"
            if abs((c * 100 + 50) - (r * 90 + 40) * 1.0 - 60) < 80:
                col = "#05080e"
            g += R(x0 + 3, y0 + 3, 94, 66, col, op=.5, stroke="#6fb8ff", sw=1.2)
    g += seam_line(120, 0, 640, h, 26)
    g += P("M 120,0 L 640,h".replace("h", str(h)), stroke="#ff5a6a", sw=2, op=.8)
    g += T(60, 40, "SEG 14  F+2", 22, "#6fb8ff", font="VT323") + T(560, 120, "SEG 15  F+0", 22, "#ff8a9a", font="VT323")
    g += T(560, h - 60, "GAP: 2 FRAMES", 26, "#ff8a9a", font="VT323", flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P16
def p16():
    h = 680
    g = pale_bg(h, 346, .74, night=False) + dim(h, .35)
    g += seam_line(470, h * .1, 560, h * .95, 40)
    g += speed_lines(300, h * .5, W, h, n=70, r0=260, color="#c9b8ff", op=.45, seed=16)
    c = shadow(300, h * .93, 70, .55) + fig(JK, JF, 300, h * .93, .62, JE(dict(eyes="normal", brow="angry")), rim="#9a7bff", lit=VI)
    g += dutch(c, h, -6) if False else c
    g += vignette(W, h, .5)
    return pt(h, g, zone="right", at=[(58, 4, 38), (58, 20, 38), (3, 3, 38)] if False else None)


# ---------------------------------------------------------------- P17
def p17():
    h = 560
    g = loc_spill(W, h, 347) + dim(h, .35)
    g += R(0, 0, 250, h, "#ece6ff", op=.35, flt="blur14") + seam_line(240, 0, 255, h * .6, 16)
    g += shadow(480, h * .9, 90, .55)
    g += G(fig(JK, JF, 0, 0, .45, JE(dict(eyes="closed", brow="worried")), rim="#9a7bff", lit=VI), 480, h * .9, 1, rot=78)
    g += particles(0, h * .5, W, h * .5, n=24, color="#8a7acc", seed=17)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P18
def p18():
    h = 640
    g = loc_sewer_tunnel(W, h, 348) + dim(h, .3)
    g += rglow(200, h * .6, 260, "#ffcf7a", .35)
    g += hd("otto", 200, h * .7, 1.0, dict(eyes="wide", mouth="open", brow="worried"), GOLD)
    g += paper(120, h * .93, 220, 150, rot=-8, col="#d8ccae")
    g += hd("fennick", 420, h * .86, .6, E_S, GOLD)
    g += shadow(650, h * .93, 50, .5) + fig(JK, JF, 650, h * .93, .4, JE(dict(eyes="half", brow="flat")), rim="#9a7bff", lit=VI)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top", at=[(3, 3, 42), (54, 3, 42), (3, 24, 42)])


# ---------------------------------------------------------------- P19
def p19():
    h = 580
    g = mood_bg("warm", h, 349) + dim(h, .2)
    g += G(R(-220, -210, 440, 420, "#d8ccae", stroke="#3a2a1a", sw=4), 560, h * .52, 1, rot=-3)
    mp = R(-200, -190, 400, 380, "none", stroke="#6a5a3a", sw=2, op=.6)
    mp += R(-150, -130, 300, 100, "#c4b690", stroke="#3a2a1a", sw=3) + T(0, -70, "ARCHIVE OF BURDENS", 22, "#3a1a10", font="VT323", anchor="middle") + T(0, -48, "(vault)", 20, "#3a1a10", font="VT323", anchor="middle")
    mp += R(-150, 10, 300, 100, "#b8a67a", stroke="#3a2a1a", sw=3) + T(0, 66, "SIPHON CHAMBER", 22, "#8a1a20", font="VT323", anchor="middle")
    mp += P("M 0,-30 L 0,10", stroke="#8a1a20", sw=3) + P("M -170,150 L -170,60 L -150,60", stroke="#3a2a1a", sw=2.5, op=.7)
    g += G(mp, 560, h * .52, 1, rot=-3)
    g += rhand(610, h * .75, 1.6, 1, 170, "open", GOLD, arm=700, sleeve="#e8e4ec")
    g += rglow(120, h * .6, 260, "#ffcf7a", .2)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="left", at=[(2, 4, 36)])


# ---------------------------------------------------------------- P20
def p20():
    h = 480
    g = loc_sewer_tunnel(W, h, 350) + dim(h, .5)
    s, zone = shot_eyes(JK, h, JE(dict(eyes="normal", brow="soft")), lt("dusk"))
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P21
def p21():
    h = 680
    g = loc_pipe_inside(W, h, 351)
    s, zone = shot_back(JK, h, "#9a7bff", x=400, s=.9)
    g += s + vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P22
def p22():
    h = 1200
    g = loc_archive_of_burdens(W, h, 352)
    g += shadow(400, h * .93, 40, .6) + fig(JK, JF, 400, h * .93, .24, JE(dict(eyes="wide", brow="soft")), rim="#9a7bff", lit=VI)
    g += rglow(400, h * .5, 200, "#fff", .06)
    return pt(h, g, zone="top", at=[(3, 2, 40), (3, 9, 40)])


# ---------------------------------------------------------------- P23
def p23():
    h = 680
    g = loc_archive_of_burdens(W, h, 353, cx=.5, vy=.46)
    g += shadow(400, h * .8, 50, .6) + fig(JK, JF, 400, h * .8, .4, JE(dict(eyes="normal", brow="soft")), rim="#9a7bff", lit=VI)
    g += R(0, h * .86, W, h * .14, "#0a0814") + R(0, h * .86, W, 5, "#5a4a78")
    g += plate(135, h * .89, 250, ["ASHGRAVE, IMOGEN —", "DIRECTED (TOTAL)."], 17)
    g += plate(400, h * .89, 260, ["PYRE LEGION FIELD YIELD —", "STILLWATER — Y312."], 17)
    g += plate(665, h * .89, 250, ["HOLLOWAY, CASSIUS —", "LOST, HARVEST Y312."], 17)
    g += vignette(W, h, .45)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P24
def p24():
    h = 640
    g = loc_archive_of_burdens(W, h, 354) + dim(h, .45)
    g += jar(400, h * .5, 300, 380, ("#ffd56b", "#b48cff"), 14, 24, bright=True)
    g += plate(400, h * .82, 480, ["PYRE LEGION FIELD YIELD — STILLWATER — Y312."], 20)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 44)])


def knight(s, x, feet, flip=False):
    g = MK(s, x, feet)
    return f'<g transform="translate({2 * x},0) scale(-1,1)">{g}</g>' if flip else g


def auditors(places, rim="#bfe6ff", lit=None):
    return "".join(fig("x_auditor", "x_auditor", x, gy, s, dict(), rim=rim, lit=lit or CO) for x, gy, s in places)


def blade(x, y, ln=160, rot=0, s=1.0):
    g = P(f"M 0,0 L {ln},-6 L {ln + 26},0 L {ln},6 Z", "#d8e8ff", stroke="#6a7aa8", sw=2, flt="glow") + R(-40, -5, 40, 10, "#3a3a50")
    g += P(f"M 10,0 L {ln},0", stroke="#9a7bff", sw=3, op=.8, flt="glow")
    return G(g, x, y, s, rot=rot)


# ---------------------------------------------------------------- P25
def p25():
    h = 620
    g = loc_archive_of_burdens(W, h, 355) + dim(h, .5)
    g += jar(400, h * .46, 330, 400, ("#ffc850", "#ff5a6a"), 16, 25)
    g += plate(400, h * .8, 500, ["ASHGRAVE, IMOGEN — DIRECTED (TOTAL)."], 20)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top", at=[(3, 3, 44)])


# ---------------------------------------------------------------- P26
def p26():
    h = 640
    g = loc_archive_of_burdens(W, h, 356) + dim(h, .35)
    g += jar(130, h * .5, 150, 200, ("#b48cff", "#e8dcff"), 6, 26) + jar(300, h * .56, 120, 170, ("#ffc850", "#fff0b0"), 5, 27)
    s, zone = shot_hand(h, "open", x=560, y=h * .66, s=3.0, ang=-20, lit=VI)
    g += s + vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 3, 54), (3, 17, 54)])


# ---------------------------------------------------------------- P27
def p27():
    h = 600
    g = loc_archive_of_burdens(W, h, 357, vy=.4) + dim(h, .3)
    g += R(300, h * .62, 200, h * .38, "#2a2040", stroke="#5a4a78", sw=3) + E(400, h * .62, 100, 18, "#3a3052")
    g += sphere(400, h * .46, 100)
    g += plate(400, h * .8, 400, ["HOLLOWAY, SOLENNE —", "Y300–Y312 — DIRECTED (CUMULATIVE)."], 19)
    g += vignette(W, h, .5)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P28
def p28():
    h = 700
    g = loc_archive_of_burdens(W, h, 358) + dim(h, .5)
    g += hd(JK, 400, h * .3, 1.3, JE(dict(eyes="half", brow="soft")), lt("white") or CO)
    g += sphere(400, h * .68, 130)
    # tiny memories inside
    g += E(370, h * .7, 14, 22, "#fff", op=.8) + R(350, h * .74, 60, 10, "#e8e8f4", op=.8) + P(f"M 440,{h * .64} l 6,40 l 8,-40 z", "#2a2030", op=.8)
    g += ghand(285, h * .9, 2.4, -1, 180, "open", CO, sleeve="#e8e4ec") + ghand(515, h * .9, 2.4, 1, 180, "open", CO, sleeve="#e8e4ec")
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="right", at=[(60, 5, 36)])


# ---------------------------------------------------------------- P29
def p29():
    h = 720
    g = cham(h, 359)
    g += frame(400, h * .83, .85)
    g += fig("solenne", "solenne", 400, h * .82, .5, dict(eyes="half", mouth="frown", brow="worried"), rim="#bfe6ff", lit=CO)
    g += chest_ribbons(400, h * .82 - 330, 8, 200, .9, 29)
    g += fig("cassius", "cassius", 650, h * .94, .44, E_N, rim="#bfe6ff", lit=CO)
    g += fig("hask", "hask", 190, h * .94, .44, E_N, rim="#bfe6ff", lit=CO)
    g += auditors([(80, h * .98, .34), (270, h * .985, .36), (540, h * .98, .36), (740, h * .985, .34)])
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P30
def p30():
    h = 560
    g = cham(h, 360, .55)
    s, zone = shot_close("solenne", h, dict(eyes="half", mouth="tiny", brow="worried", welling=True), lt("dusk"), side=1)
    g += s + chest_ribbons(250, h * .9, 5, 160, 1.0, 30)
    g += vignette(W, h, .6)
    return pt(h, g, zone="left", at=[(3, 30, 40)])


# ---------------------------------------------------------------- P31
def p31():
    h = 440
    g = vgrad(W, h, [(0, "#1c1c28"), (1, "#5a5a6c")]) + dim(h, .2)
    rnd = random.Random(31)
    for i in range(7):
        x = 90 + i * 100
        g += R(x - 20, 0, 40, h, "#8a8a9c", op=.35) + R(x - 20, 0, 6, h, "#fff", op=.2)
    for i in range(9):
        a = rnd.uniform(0, 6.283)
        ln = rnd.uniform(120, 330)
        pts = "M 400,200 "
        x, y = 400, 200
        for k in range(5):
            x += math.cos(a) * ln / 5 + rnd.uniform(-18, 18)
            y += math.sin(a) * ln / 5 * .8 + rnd.uniform(-18, 18)
            pts += f"L {x:.0f},{y:.0f} "
        g += P(pts, stroke="#06060c", sw=5) + P(pts, stroke="#ffffff", sw=1.5, op=.7)
    g += particles(150, 200, 500, 240, n=26, color="#e8e8f4", rmax=2.4, seed=31)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P32
def p32():
    h = 720
    g = cham(h, 361, .15)
    g += R(220, 0, 360, h * .3, "#fff", op=.7, flt="blur14") + rglow(400, 0, 400, "#fff", .6)
    rnd = random.Random(32)
    for i in range(14):
        x, y = rnd.uniform(150, 650), rnd.uniform(0, h * .6)
        g += P(f"M {x:.0f},{y:.0f} l {rnd.uniform(14, 40):.0f},{rnd.uniform(-10, 20):.0f} l {rnd.uniform(-10, 10):.0f},{rnd.uniform(20, 40):.0f} z", "#8a8a9c", stroke="#2a2a38", sw=2)
    g += speed_lines(400, h * .5, W, h, n=70, r0=240, color="#c9b8ff", op=.35, seed=32)
    g += shadow(400, h * .93, 150, .6) + knight(.5, 400, h * .93)
    g += sphere(385, h * .55, 28)
    g += particles(0, h * .5, W, h * .5, n=30, color="#6a7aff", seed=32)
    g += vignette(W, h, .45)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P33
def p33():
    h = 560
    g = cham(h, 362, .3)
    g += auditors([(430, h * .93, .4), (560, h * .96, .42), (690, h * .93, .4)])
    for x, y in ((470, .66), (600, .68), (730, .66)):
        g += blade(x, h * y, 100, -20, .8)
    g += hd("hask", 190, h * .72, 1.35, dict(eyes="normal", mouth="flat", brow="angry"), CO)
    g += E(190 - 20, h * .72 - 14, 40, 40, "#6fb8ff", op=.15, flt="blur8")
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top", at=[(3, 3, 44)] if False else None)


# ---------------------------------------------------------------- P34
def p34():
    h = 720
    g = cham(h, 363, .35)
    g += R(0, h * .78, W, h * .22, "#04040a", op=.5)
    # gravewell
    for rx in (210, 150, 90):
        g += E(150, h * .88, rx, rx * .2, "none", stroke="#5a6cff", sw=3, op=.6)
    g += E(150, h * .88, 80, 16, "#06060f", op=.9)
    g += sil([(120, h * .9, .22), (190, h * .91, .22)], "#12101c", 300)
    # lash
    g += P(f"M 430,{h * .45} C 360,{h * .2} 250,{h * .3} 190,{h * .2}", stroke="#0a0820", sw=18) + P(f"M 430,{h * .45} C 360,{h * .2} 250,{h * .3} 190,{h * .2}", stroke="#5a6cff", sw=4, op=.8, flt="glow")
    g += blade(150, h * .2, 90, 200, .9)
    # window x27
    g += auditors([(630, h * .8, .4)])
    g += E(630, h * .5, 70, 70, "none", stroke=GOLDC, sw=4, flt="glow") + T(630, h * .5 + 16, "×27", 56, GOLDC, font="VT323", anchor="middle", flt="glow")
    g += shadow(400, h * .9, 110, .6) + knight(.42, 400, h * .9)
    g += speed_lines(400, h * .5, W, h, n=40, r0=300, color="#fff", op=.2, seed=34)
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P35
def p35():
    h = 720
    g = cham(h, 364, .45)
    g += P(f"M 200,0 L 600,0 L 540,{h * .86} L 260,{h * .86} Z", "#ffffff", op=.8, flt="blur8") + P(f"M 300,0 L 500,0 L 480,{h * .86} L 320,{h * .86} Z", "#ffffff", op=.9)
    g += E(400, h * .88, 180, 28, "#fff", op=.8, flt="blur8")
    g += shadow(400, h * .9, 100, .6) + knight(.38, 400, h * .9)
    s, zone = shot_hand(h, "open", x=140, y=h * .22, s=2.8, ang=-30, glove=True, skin="#2a2630", lit=CO)
    g += s + vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="right", at=[(62, 4, 34), (62, 20, 34)])


# ---------------------------------------------------------------- P36
def p36():
    h = 700
    g = cham(h, 365, .35)
    g += P(f"M 60,0 L 440,0 L 400,{h} L 100,{h} Z", "#ffffff", op=.65, flt="blur8")
    g += rglow(250, h * .5, 300, "#ffb870", .35)
    g += knight(.55, 250, h * 1.0)
    g += steam(h, 36, .1, .8, 7, .35, "#c8c8d8")
    g += sys_window(470, 80, 310, ["NOONFALL — continuous.", "No commit."], "mon", 24)[0]
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="bottom")


# ---------------------------------------------------------------- P37
def p37():
    h = 620
    g = cham(h, 366, .3)
    g += frame(590, h * .95, .95)
    g += rglow(500, h * .5, 300, "#fff", .5)
    rnd = random.Random(37)
    for i in range(22):
        x, y = rnd.uniform(380, 780), rnd.uniform(60, h * .8)
        g += P(f"M {x:.0f},{y:.0f} l {rnd.uniform(10, 34):.0f},{rnd.uniform(-8, 10):.0f} l {rnd.uniform(-8, 6):.0f},{rnd.uniform(14, 34):.0f} z", "#dff0ff", stroke="#fff", sw=1.5, op=.85)
    g += shadow(230, h * .95, 110, .6) + knight(.5, 230, h * .95)
    g += speed_lines(500, h * .5, W, h, n=50, r0=200, color="#fff", op=.4, seed=37)
    g += vignette(W, h, .45)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P38
def p38():
    h = 720
    g = cham(h, 367, .35)
    g += frame(650, h * .95, .8, True, True)
    g += chest_ribbons(400, h * .6, 9, 260, 1.0, 38)
    g += shadow(400, h * .93, 140, .6) + knight(.52, 350, h * .93)
    g += G(fig("solenne", "solenne", 0, 0, .27, dict(eyes="closed", mouth="flat", brow="worried"), rim="#bfe6ff", lit=CO), 395, h * .64, 1, rot=82)
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P39
def p39():
    h = 600
    g = cham(h, 368, .5)
    s, zone = shot_close("cassius", h, dict(eyes="wide", mouth="flat", brow="flat"), lt("dusk"), side=-1)
    g += s + ghand(600, h * .86, 2.4, 1, 180, "open", lt("dusk"), glove=True, sleeve="#f0ead8") + chip(610, h * .8, 1.3, cord=False)
    g += rglow(700, h * .3, 200, "#ffffff", .1)
    g += vignette(W, h, .6)
    return pt(h, clipg(h, g), zone="right")


# ---------------------------------------------------------------- P40
def p40():
    h = 680
    g = cham(h, 369, .4)
    g += shadow(260, h * 1.0, 170, .6) + knight(.62, 250, h * 1.02)
    g += auditors([(660, h * .95, .3)]) + fig("cassius", "cassius", 560, h * .96, .3, E_N, rim="#bfe6ff", lit=CO)
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="right", at=[(54, 4, 42), (54, 22, 42)])


# ---------------------------------------------------------------- P41
def p41():
    h = 520
    g = mood_bg("dusk", h, 371) + R(0, 0, W, h, "#06040e", op=.4)
    g += sphere(400, h * .5, 120) + particles(0, 0, W, h, n=30, color="#ffe8c0", seed=41)
    g += vignette(W, h, .6)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P42
def p42():
    h = 480
    g = cham(h, 372, .6)
    s, zone = shot_hand(h, "hold", x=400, y=h * .5, s=3.4, ang=0, glove=True, skin="#2a2630", lit=lt("dusk"))
    g += s + chip(400, h * .55, 1.8, cord=True)
    g += vignette(W, h, .65)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P43
def p43():
    h = 600
    g = cham(h, 373, .55)
    s, zone = shot_close("cassius", h, dict(eyes="wide", mouth="frown", brow="worried", welling=True), lt("dusk"), side=1)
    g += s + vignette(W, h, .6)
    return pt(h, g, zone="left", at=[(3, 30, 40)])


# ---------------------------------------------------------------- P44
def p44():
    h = 520
    g = cham(h, 374, .4)
    g += auditors([(120, h * .97, .42), (260, h * .98, .44), (700, h * .97, .42)])
    for x, y in ((140, .62), (280, .64), (720, .62)):
        g += blade(x, h * y, 90, -30, .75)
    g += hd("hask", 480, h * .8, 1.25, dict(eyes="normal", mouth="grit", brow="angry"), CO, rot=-4)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P45
def p45():
    h = 640
    g = cham(h, 375, .3)
    g += hd("solenne", 170, h * .72, 1.25, dict(eyes="half", mouth="grit", brow="worried", welling=True), CO, rot=-8)
    g += rglow(420, h * .5, 280, "#fff", .9) + speed_lines(420, h * .5, W, h, n=80, r0=100, color="#fff", op=.6, seed=45)
    g += ghand(330, h * .6, 2.2, 1, 80, "open", CO)
    g += G(fig("hask", "hask", 0, 0, .34, dict(eyes="wide", mouth="open", brow="worried"), rim="#bfe6ff", lit=CO), 640, h * .72, 1, rot=-35)
    g += blade(520, h * .38, 100, -40, .8)
    g += vignette(W, h, .45)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P46
def p46():
    h = 680
    g = cham(h, 376, .65)
    g += particles(0, 0, W, h, n=40, color="#6a7aff", seed=46) + mist(0, h * .4, W, h * .5, n=6, color="#2a2a5a", op=.4, seed=46)
    s, zone = shot_two("solenne", JK, h, dict(eyes="half", mouth="frown", brow="worried"), JE(dict(eyes="half", brow="soft")), lt("night"), swap=True)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P47
def p47():
    h = 560
    g = cham(h, 377, .6)
    g += sphere(300, h * .55, 90)
    g += ghand(190, h * .9, 2.6, -1, 180, "open", CO, sleeve="#e8e4ec") + ghand(410, h * .9, 2.6, 1, 180, "open", CO, sleeve="#e8e4ec")
    g += ghand(560, h * .5, 2.2, 1, 90, "open", lt("dusk"), sleeve="#5a5048")
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="right", at=[(58, 6, 38), (58, 28, 38)])


# ---------------------------------------------------------------- P48
def p48():
    h = 740
    g = cham(h, 378, .6)
    g += rglow(230, h * .95, 320, "#ffe8c0", .45)
    g += hd("solenne", 230, h * .62, 1.45, dict(eyes="half", mouth="frown", brow="worried", welling=True), CO, rot=-6)
    g += hd(JK, 610, h * .68, 1.1, JE(dict(eyes="normal", brow="soft")), lt("dusk"))
    g += vignette(W, h, .5)
    return pt(h, g, zone="top", at=[(3, 2, 48), (50, 2, 46), (3, 13, 48), (50, 15, 46)])


# ---------------------------------------------------------------- P49
def p49():
    h = 640
    g = cham(h, 379, .55)
    g += hd("solenne", 400, h * .27, 1.1, dict(eyes="closed", mouth="tiny", brow="worried", welling=True), CO)
    g += sphere(400, h * .66, 64)
    g += ghand(300, h * .8, 2.2, -1, 180, "open", CO, sleeve="#e8e4ec") + ghand(500, h * .8, 2.2, 1, 180, "open", CO, sleeve="#e8e4ec")
    for i in range(7):
        x = 330 + i * 23
        g += P(f"M {x},{h * .64} C {x + (i - 3) * 20},{h * .5} {x - (i - 3) * 10},{h * .42} {400 + (i - 3) * 8},{h * .38}", stroke="#fff0d0", sw=5, op=.85, flt="glow")
    g += vignette(W, h, .5)
    return pt(h, g, zone="bottom")


# ---------------------------------------------------------------- P50
def memcard(x, y, w, hh, rot, bg, inner):
    cid = uid("mc")
    g = f'<defs><clipPath id="{cid}"><rect x="{-w / 2}" y="{-hh / 2}" width="{w}" height="{hh}" rx="10"/></clipPath></defs>'
    g += R(-w / 2, -hh / 2, w, hh, bg) + f'<g clip-path="url(#{cid})">{inner}</g>' + R(-w / 2, -hh / 2, w, hh, "none", rx=10, stroke="#fff6e0", sw=4)
    return G(g, x, y, 1, rot=rot)


def p50():
    h = 880
    g = vgrad(W, h, [(0, "#1a1022"), (1, "#3a1a28")]) + rglow(400, h * .5, 520, "#ffd8a0", .3)
    W2, H2 = 250, 250
    cards = [
        (140, 140, -4, "#ffd6a0", rglow(0, 0, 160, "#fff0c8", .9) + hd("lily17", 0, 20, .8, dict(eyes="closed", mouth="smile", brow="soft"), GOLD)),
        (400, 130, 3, "#e8ecff", R(-125, 40, 250, 80, "#fff") + R(-90, 0, 180, 60, "#d8dce8", stroke="#8a90a8", sw=3) + hd("solenne", 0, 30, .5, E_N, CO)),
        (660, 140, -3, "#b8c0d0", hd("solenne", 0, 10, 1.0, dict(eyes="normal", mouth="flat", brow="flat"), CO)),
        (140, 410, 3, "#c8a888", hd("solenne", 0, 70, .9, E_N, GOLD) + ghand(88, 125, 1.8, 1, 180, "open", GOLD, glove=True, sleeve="#f0ead8")),
        (400, 420, -2, "#101820", hd("cassius", 0, 10, 1.0, dict(eyes="normal", mouth="flat", brow="angry"), CO)),
        (660, 410, 4, "#1a2a48", E(0, 40, 100, 70, "#e8f0ff", op=.5) + hd("solenne", 0, 20, .7, dict(eyes="closed", mouth="frown", brow="worried"), NIGHT)),
        (140, 690, -3, "#3a2a30", sil([(-70, 100, .4), (-20, 104, .4), (30, 100, .4), (80, 104, .4)], "#0e0a10", 300) + hd("wren", 0, -30, .6, dict(eyes="normal", mouth="frown", brow="worried"), VI)),
        (400, 700, 2, "#fff0d8", E(0, 0, 90, 90, "none", stroke="#d8a830", sw=6, flt="glow") + E(0, 0, 50, 50, "none", stroke="#d8a830", sw=4)),
        (660, 690, -3, "#202030", hush_mask(0, 0, 1.0) if False else rglow(0, 0, 150, "#9a7bff", .6) + hd("june", 0, 10, 1.0, dict(eyes="wide", mouth="open", brow="worried"), VI)),
    ]
    for x, y, r, bg, inner in cards:
        g += memcard(x, y, W2, H2, r, bg, inner)
    g += vignette(W, h, .35)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P51
def p51():
    h = 720
    g = cham(h, 380, .55) + rglow(400, h * .4, 400, "#ffd8a0", .2)
    s, zone = shot_close("solenne", h, dict(eyes="normal", mouth="sob", brow="worried", tears=True), CO, side=0)
    g += s + vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P52
def p52():
    h = 1100
    g = cham(h, 381, .5) + rglow(400, h * .4, 420, "#ffd8a0", .18)
    g += hd(JK, 520, h * .86, 1.6, JE(dict(eyes="half", brow="soft")), lt("dusk"))
    g += hd("solenne", 340, h * .46, 2.3, dict(eyes="closed", mouth="sob", brow="worried", tears=True), CO, rot=-4)
    g += ghand(170, h * .98, 2.6, -1, 180, "hold", lt("dusk"), sleeve="#5a5048")
    g += ghand(690, h * .98, 2.6, 1, 180, "hold", CO, sleeve="#5a5048")
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top", at=[(30, 2, 62), (4, 14, 36)])


# ---------------------------------------------------------------- P53
def p53():
    h = 780
    g = cham(h, 382, .6) + rglow(400, h * .6, 360, "#ffd8a0", .15)
    g += hd("solenne", 290, h * .7, 1.5, dict(eyes="closed", mouth="sob", brow="worried", tears=True), CO, rot=10)
    g += hd(JK, 530, h * .64, 1.7, JE(dict(eyes="half", brow="flat")), lt("dusk"))
    g += ghand(415, h * .56, 2.0, 1, 180, "open", lt("dusk"), sleeve="#e8e4ec")
    g += vignette(W, h, .5)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P54
def p54():
    h = 600
    g = cham(h, 383, .6)
    g += hd("solenne", 400, h * .92, 1.3, dict(eyes="half", mouth="frown", brow="worried", tears=True), CO)
    rnd = random.Random(54)
    for i in range(6):
        y = h * .18 + rnd.uniform(0, h * .3)
        g += R(rnd.uniform(120, 560), y, rnd.uniform(60, 200), 3, "#ffd56b", op=.6, flt="glow")
    g += rglow(400, h * .3, 260, "#ffd56b", .22)
    g += vignette(W, h, .55)
    return pt(h, clipg(h, g), zone="top")


# ---------------------------------------------------------------- P55
def p55():
    h = 540
    g = cham(h, 384, .6) + rglow(400, h * .5, 340, "#ff9a7a", .35) + rglow(400, h * .5, 200, "#ffd890", .5)
    s, zone = shot_hand(h, "open", x=400, y=h * .62, s=3.2, ang=0, lit=GOLD)
    g += s
    g += particles(0, 0, W, h, n=40, color="#ffd0a0", seed=55)
    g += vignette(W, h, .55)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P56
def p56():
    h = 680
    g = cham(h, 385, .3)
    g += rglow(240, h * .5, 400, "#ffb8a0", .5)
    for r in (120, 220, 330, 450):
        g += E(240, h * .52, r, r * .9, "none", stroke="#ffc8a0", sw=8, op=.5 - r / 1200, flt="glow")
    g += G(auditors([(0, 0, .34)]), 560, h * .86, 1, rot=-20) + G(auditors([(0, 0, .34)]), 690, h * .8, 1, rot=-28) + G(auditors([(0, 0, .34)]), 620, h * .58, 1, rot=-50)
    g += ghand(310, h * .55, 1.6, 1, 270, "open", DAWN, arm=95, sleeve="#e8e4ec")
    g += shadow(200, h * .96, 90, .5) + fig("solenne", "solenne", 200, h * .96, .55, dict(eyes="normal", mouth="open", brow="angry", tears=True), rim="#ffc8a0", lit=DAWN)
    g += vignette(W, h, .4)
    return pt(h, clipg(h, g), zone="top", at=[(50, 3, 46)])


# ---------------------------------------------------------------- P57
def p57():
    h = 600
    g = loc_spill(W, h, 386) + R(0, 0, W, h, "#ffb88a", op=.22) + rglow(650, h * .6, 420, "#ffd0a0", .5)
    g += R(0, 0, 220, h, "#ece6ff", op=.4, flt="blur14") + seam_line(215, 0, 235, h * .75, 14)
    g += shadow(330, h * .8, 30, .5) + fig(JK, JF, 330, h * .8, .22, JE(dict(eyes="normal", brow="flat")), rim="#ffc8a0", lit=DAWN)
    g += shadow(390, h * .83, 30, .5) + fig("solenne", "solenne", 390, h * .83, .22, E_N, rim="#ffc8a0", lit=DAWN)
    g += speed_lines(360, h * .6, W, h, n=40, r0=300, color="#ffe0c0", op=.2, seed=57)
    g += vignette(W, h, .4)
    return pt(h, g, zone="top")


# ---------------------------------------------------------------- P58
def p58():
    h = 760
    g = lake(h, 387, "dawn", .5)
    g += count(400, 330, 60).replace("FINAL TALLY — 7 DAYS", "5 DAYS") if False else (rglow(400, 330, 280, GL if False else "#ffd56b", .2) + T(400, 346, "5 DAYS", 66, "#ffd56b", font="VT323", anchor="middle", flt="glow"))
    g += hd("solenne", 200, h * .8, 1.2, dict(eyes="normal", mouth="smile", brow="soft", welling=True), DAWN)
    g += hd(JK, 600, h * .83, 1.1, JE(dict(eyes="half", brow="soft")), DAWN)
    g += vignette(W, h, .4)
    return pt(h, g, zone="top", at=[(2, 1, 46), (52, 1, 44), (2, 11, 46), (52, 12, 44), (2, 22, 46), (52, 25, 44)])
