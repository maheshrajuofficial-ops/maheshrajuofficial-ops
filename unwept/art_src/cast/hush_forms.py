"""Evolved Hush forms (Arc 2+ creatures built on the beasts.py rendering recipe: gradient plate, cel shadow, specular,
violet rim, ink outline).

maelstrom_knight(s=1)   Jonah's evolved Hush form (Ch 23, Lv 75). FIGURE FRAME like beasts.hush(): x centred on 0, feet at
                        y = 965, 3.5 m against the Hush's 3 m (about 1.17 x as tall: the horn crest reaches y = -150 at s=1).
                        x within about +-430 (vortex mantle and the halberd blade included). Layered obsidian knight-plates, the
                        bone mask of the Hush ringed by a plated helm, a spiral horn crest sweeping back from the mask
                        (to the viewer-left, curling over), a halberd of compressed black water held in the viewer-right
                        fist, and a mantle that turns in a slow vortex behind and around him. The spiral sigil on his
                        chest glows violet. s scales about the feet.
"""
import math, random
from art import *
import beasts as B
from cast.kit import spline as ksp, mix as kmix

VIO, INK = B.VIO, B.INK
OBS, OBS_HI = "#0c0a14", "#3c3558"
MID, MID_HI = "#171428", "#524a78"
WATER, WATER_HI = "#0a0820", "#5a6cff"      # compressed black water: deep indigo with cold blue glints
SIG = "#c8a8ff"


# ------------------------------------------------------------------ helpers
def _p(pts, corners=(), tension=.45):
    return ksp(pts, closed=True, tension=tension, corners=corners)


def _pl(pts, base=OBS, hi=OBS_HI, corners=None, tension=.45, **kw):
    cs = tuple(range(len(pts))) if corners is None else corners
    d = _p(pts, cs, tension)
    kw.setdefault("rim", VIO)
    kw.setdefault("rw", 3.2)
    return B._plate(d, base, hi, **kw), d


def _studs(pts, r=3.2, col="#6a6490"):
    return "".join(B.C(x, y, r, col, stroke=INK, sw=1.0) + B.C(x - r * .3, y - r * .3, r * .35, "#d8d2ee", op=.8) for x, y in pts)


def _spiral(cx, cy, r0, r1, a0, a1, rx=1.0, ry=1.0, n=22):
    out = []
    for i in range(n):
        t = i / (n - 1)
        a = a0 + (a1 - a0) * t
        r = r0 + (r1 - r0) * t
        out.append((cx + math.cos(a) * r * rx, cy + math.sin(a) * r * ry))
    return out


# ------------------------------------------------------------------ the vortex mantle
def _vortex(front=False):
    """A cloak of dark water turning slowly around his shoulders: tapered spiral arms, some behind him and a few in front."""
    o = []
    cx, cy = 0, -700
    rnd = random.Random(23)
    arms = [(k * math.tau / 6 + .3, 1.5 + rnd.uniform(-.2, .3)) for k in range(6)]
    for j, (a0, turns) in enumerate(arms):
        if (j == 3) != front:
            continue
        pts = _spiral(cx, cy, 70 + 12 * j, 330 - 8 * j, a0, a0 + turns * math.pi, 1.0, 1.28, 24)
        ws = [(6 + 78 * math.sin(math.pi * (i / 23)) ** .8 * (1 - .15 * j / 6)) * (.28 if front else 1) for i in range(24)]
        d = B._ribbon(pts, ws)
        fill, gd = B._lg([(0, "#1a1442", .0), (.25, "#241a5a", .85), (.6, "#0c0a22", .95), (1, "#05040c", .9)], 0, 0, 1, 1)
        pid, df = B._ref(d)
        o.append(gd + df + B._u(pid, fill))
        o.append(B._clipg(d, B._cres(d, 3, 3, VIO, op=.5, flt="glow", ref=pid), ref=pid))
        # bright thread along the arm
        o.append(B.P(ksp(pts[3:-3], tension=.6), stroke="#7a8cff", sw=1.4, op=.55) + B.P(ksp(pts[6:-6], tension=.6), stroke="#e6d4ff", sw=.8, op=.6))
    return "".join(o)


def _droplets(seed=5, n=26):
    rnd = random.Random(seed)
    o = ""
    for _ in range(n):
        a = rnd.uniform(0, math.tau)
        r = rnd.uniform(150, 360)
        x, y = math.cos(a) * r, -700 + math.sin(a) * r * 1.2
        o += B.E(x, y, rnd.uniform(1.6, 4.2), rnd.uniform(2.4, 6), "#9ab0ff", op=rnd.uniform(.35, .8))
    return o


# ------------------------------------------------------------------ armour
def _leg(side):
    x = side * 72
    o = []
    sab = [(x - 50, -64), (x + 50, -64), (x + 56, -24), (x + side * 94, -3), (x - 60, 0), (x - 64, -30)]
    o.append(_pl(sab, corners=(0, 1, 3), tension=.5)[0])
    o.append(B.P(f"M {x - 50:.0f},-36 Q {x:.0f},-26 {x + 52:.0f},-36", stroke=INK, sw=2, op=.8))
    gv = [(x - 42, -64), (x + 42, -64), (x + 48, -200), (x + 52, -332), (x - 52, -332), (x - 48, -200)]
    p, d = _pl(gv, corners=(0, 1, 3, 4), tension=.5)
    o.append(p + B.P(f"M {x:.0f},-70 L {x:.0f},-326", stroke="#05030a", sw=2.4, op=.5) + B._glint(x - 26, -250, 150, -85, 2.6, .5) + _studs([(x - 32, -110), (x + 32, -110), (x - 38, -300), (x + 38, -300)]))
    pol = [(x - 56, -330), (x + 56, -330), (x + 62, -384), (x, -412), (x - 62, -384)]
    o.append(_pl(pol, MID, MID_HI, corners=(0, 1, 2, 4), tension=.5)[0])
    o.append(B._plate(_p([(x - 12, -400), (x + 12, -400), (x + side * 6, -468)], (0, 1, 2)), OBS, OBS_HI, rim=VIO, sw=1.8))   # a spike curling off the knee
    cu = [(x - 62, -380), (x + 62, -380), (x + 70, -454), (x + 76, -546), (x - 76, -546), (x - 70, -454)]
    o.append(_pl(cu, corners=(0, 1, 3, 4), tension=.5)[0] + _studs([(x - 48, -440), (x + 48, -440)]) + B._seam("M " + f"{x - 60:.0f},-500 L {x + 60:.0f},-494", VIO, 1.1, .7, .4))
    return "".join(o)


def _faulds():
    o = []
    for y, w, b, h in ((-560, 150, OBS, OBS_HI), (-604, 142, MID, MID_HI), (-646, 130, OBS, OBS_HI)):
        pts = [(-w, y - 44), (w, y - 44), (w + 12, y), (w * .5, y + 26), (0, y + 34), (-w * .5, y + 26), (-w - 12, y)]
        p, d = _pl(pts, b, h, corners=(0, 1, 2, 6), tension=.5)
        o.append(p + _studs([(-w + 24, y - 18), (w - 24, y - 18), (0, y - 18)], 2.8))
    return "".join(o)


def _torso():
    o = []
    # waist lames
    for y, w in ((-690, 108), (-724, 114)):
        o.append(_pl([(-w, y - 20), (w, y - 20), (w + 6, y + 14), (-w - 6, y + 14)], MID, MID_HI, corners=(0, 1, 2, 3), tension=.5)[0])
    # breastplate: broad chest narrowing to the waist, central ridge
    cp = [(-160, -884), (160, -884), (136, -800), (110, -740), (-110, -740), (-136, -800)]
    p, d = _pl(cp, corners=(0, 1, 3, 4), tension=.5)
    o.append(p)
    o.append(B.P("M 0,-882 L 0,-742", stroke="#05030a", sw=3, op=.7) + B._glint(-110, -850, 90, -65, 2.6, .5) + B._glint(70, -850, 60, -60, 2, .35))
    # the spiral sigil: a maelstrom, glowing
    sp = _spiral(0, -808, 4, 44, 0, 3.6 * math.pi, 1, 1, 26)
    sd = ksp(sp, tension=.6)
    o.append(B.P(sd, stroke=VIO, sw=7, op=.4, flt="blur6") + B.P(sd, stroke="#05030a", sw=5.5) + B.P(sd, stroke=VIO, sw=2.6, flt="glow") + B.P(sd, stroke="#f4ecff", sw=1))
    o.append(B._seam("M -130,-840 Q -60,-800 -112,-752", VIO, 1.1, .7, .4) + B._seam("M 130,-840 Q 60,-800 112,-752", VIO, 1.1, .7, .4))
    o.append(_studs([(-126, -860), (126, -860), (-100, -770), (100, -770)], 3.4))
    return "".join(o)


def _pauldron(side):
    x = side * 208
    o = []
    for k, (rx, ry, dy, b, h) in enumerate(((84, 54, 0, OBS, OBS_HI), (78, 44, 36, MID, MID_HI), (70, 38, 68, OBS, OBS_HI))):
        pts = [(x - rx, dy - 856 + 14), (x - rx * .8, dy - 856 - ry * .7), (x - rx * .2, dy - 856 - ry), (x + rx * .6, dy - 856 - ry * .8), (x + rx, dy - 856 + 10),
               (x + rx * .6, dy - 856 + ry * .6), (x - rx * .4, dy - 856 + ry * .7)]
        p, d = _pl(pts, b, h, corners=(0, 4), tension=.5)
        o.append(p)
        o.append(B.P(f"M {x - rx * .9:.0f},{dy - 856 + 12:.0f} Q {x:.0f},{dy - 856 + ry:.0f} {x + rx * .9:.0f},{dy - 856 + 12:.0f}", stroke=VIO, sw=1.2, op=.6, flt="glow"))
    # a breaking-wave spike curling off the top plate
    o.append(B._plate(_p([(x - 30, -916), (x + 20, -912), (x + side * 34, -990), (x + side * 78, -1010), (x + side * 40, -960)], (0, 1, 2)), OBS, OBS_HI, rim=VIO, sw=1.8))
    o.append(_studs([(x - 40, -876), (x + 30, -888), (x + 56, -852)], 3.2))
    return "".join(o)


def _arm(side):
    x = side * 236
    o = []
    up = [(x - 50, -872), (x + 50, -872), (x + 56, -800), (x + 44, -724), (x - 44, -724), (x - 56, -800)]
    o.append(_pl(up, corners=(0, 1, 3, 4), tension=.5)[0])
    o.append(_pl([(x - 58, -728), (x + 58, -728), (x + 52, -684), (x - 52, -684)], MID, MID_HI, corners=(0, 1, 2, 3), tension=.5)[0])
    fa = [(x - 46, -690), (x + 46, -690), (x + 52, -620), (x + 44, -556), (x - 44, -556), (x - 52, -620)]
    o.append(_pl(fa, corners=(0, 1, 3, 4), tension=.5)[0] + _studs([(x - 30, -660), (x + 30, -660), (x - 28, -584), (x + 28, -584)], 3))
    fx, fy = x, -500
    fist = [(fx - 50, fy - 40), (fx + 50, fy - 40), (fx + 56, fy + 18), (fx + 36, fy + 62), (fx - 36, fy + 62), (fx - 56, fy + 18)]
    o.append(_pl(fist, MID, MID_HI, corners=(0, 1, 3, 4), tension=.5)[0])
    for k in range(3):
        o.append(B.P(f"M {fx - 36 + k * 36:.0f},{fy + 2:.0f} L {fx - 36 + k * 36:.0f},{fy + 54:.0f}", stroke="#05030a", sw=2.4, op=.7))
    o.append(B._seam(f"M {x - 30:.0f},-560 L {x + 30:.0f},-560", VIO, 1.1, .7, .4))
    return "".join(o)


def _gorget():
    p, d = _pl([(-96, -888), (96, -888), (84, -946), (-84, -946)], MID, MID_HI, corners=(0, 1, 2, 3), tension=.5)
    return p + _studs([(-60, -918), (0, -922), (60, -918)], 3)


# ------------------------------------------------------------------ head and horn crest
def _horn():
    """Spiral horn crest: rises from the crown of the helm, sweeps back (to the viewer-left) and curls over into a tight spiral."""
    c = B._bz((14, -1092), (-20, -1170), (-160, -1186), (-200, -1112), 14)
    sp = _spiral(-176, -1100, 40, 8, -.3, -.3 + 2.6 * math.pi, 1, 1, 18)
    # the curl continues the sweep: join the bezier end to the spiral start
    pts = c + sp[1:]
    ws = [52 - 40 * i / (len(pts) - 1) for i in range(len(pts))]
    ws[:3] = [26, 40, 48]
    d = B._ribbon(pts, [max(4, w) for w in ws])
    o = B._plate(d, OBS, OBS_HI, rim=VIO, rw=3, sw=2.2)
    # growth rings across the horn
    rings = ""
    for i in range(3, len(pts) - 3, 3):
        x, y = pts[i]
        a, b = pts[i - 1], pts[i + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l, dx / l
        w = ws[i] / 2
        rings += f"M {x + nx * w:.1f},{y + ny * w:.1f} L {x - nx * w:.1f},{y - ny * w:.1f} "
    o += B._clipg(d, B.P(rings, stroke="#05030a", sw=1.6, op=.55))
    o += B._seam(ksp(pts[3:-4], tension=.6), VIO, 1.2, .8, .45)
    return o


def _helm_and_mask():
    o = []
    cy = -1012
    # plated hood/helm behind the mask: crown plates and cheek fins
    helm = _p([(-70, cy + 10), (-66, cy - 56), (-40, cy - 96), (0, cy - 108), (40, cy - 96), (66, cy - 56), (70, cy + 10), (52, cy + 70), (0, cy + 110), (-52, cy + 70)], (), .5)
    o.append(B._plate(helm, OBS, OBS_HI, rim=VIO, rw=3.4, sw=2.4))
    for k, (dy, w) in enumerate(((-86, 40), (-62, 54), (-38, 64))):
        o.append(B.P(f"M {-w},{cy + dy} Q 0,{cy + dy - 14} {w},{cy + dy}", stroke="#05030a", sw=2.2, op=.6) + B.P(f"M {-w + 4},{cy + dy - 3} Q 0,{cy + dy - 17} {w - 4},{cy + dy - 3}", stroke=OBS_HI, sw=1.2, op=.7))
    for sd in (-1, 1):     # swept-back cheek fins
        fin = _p([(sd * 62, cy - 30), (sd * 108, cy - 52), (sd * 140, cy - 20), (sd * 100, cy + 4), (sd * 64, cy + 36)], (0, 2, 3), .5)
        o.append(B._plate(fin, MID, MID_HI, rim=VIO, sw=1.9))
    # the mask itself, at 1.5x
    o.append(B.hush_mask(0, cy, 1.5, glow=True))
    return "".join(o)


# ------------------------------------------------------------------ halberd of compressed black water
def _halberd():
    """Held in the viewer-right fist. Pole of dense dark water standing on the ground, a crescent axe-blade that curls like a
    breaking wave, a spike on top; drops fall from the edge."""
    o = []
    x = 238
    top, bot = -1180, -6
    pole = f"M {x - 11},{top} L {x + 11},{top} L {x + 9},{bot} L {x - 9},{bot} Z"
    fill, gd = B._lg([(0, "#1c2060", 1), (.35, WATER, 1), (1, "#05040e", 1)], 0, 0, 1, 0)
    pid, df = B._ref(pole)
    o.append(gd + df + B._u(pid, fill) + B._clipg(pole, B.P(f"M {x - 5},{top} L {x - 5},{bot}", stroke=WATER_HI, sw=2, op=.7) + B.P(f"M {x + 4},{top} L {x + 4},{bot}", stroke=VIO, sw=1.2, op=.5)
                                                    + "".join(B.P(f"M {x - 10},{y} Q {x},{y + 6} {x + 10},{y}", stroke="#7a8cff", sw=1, op=.5) for y in range(top + 40, bot, 70)), ref=pid)
             + B._u(pid, stroke=INK, sw=2.2))
    # axe blade: a crescent wave curling toward the viewer-right
    blade = _p([(x + 8, -1124), (x + 70, -1146), (x + 150, -1112), (x + 190, -1040), (x + 172, -962), (x + 120, -930), (x + 138, -982), (x + 126, -1034), (x + 80, -1068), (x + 10, -1052)], (0, 9), .5)
    bf, bg = B._lg([(0, "#3a4cc0", 1), (.3, "#161a58", 1), (.7, WATER, 1), (1, "#05040e", 1)], 0, 0, 1, 1)
    bid, bd = B._ref(blade)
    o.append(bg + bd + B._u(bid, bf))
    inner = B.P(f"M {x + 20},-1100 Q {x + 120},-1110 {x + 170},-1020", stroke=WATER_HI, sw=2.4, op=.85) + B.P(f"M {x + 30},-1076 Q {x + 110},-1090 {x + 150},-1010", stroke="#9ab0ff", sw=1.1, op=.7)
    inner += "".join(B.P(f"M {x + 40 + k * 18},{-1072 - k * 8} q 22,-6 34,14", stroke="#7a8cff", sw=1, op=.55) for k in range(4))
    o.append(B._clipg(blade, inner, ref=bid) + B._clipg(blade, B._cres(blade, -4, 0, VIO, op=.8, flt="glow", ref=bid), ref=bid) + B._u(bid, stroke=INK, sw=2.2))
    o.append(B.P(f"M {x + 124},-936 L {x + 132},-896", stroke="#9ab0ff", sw=2.2, op=.7))
    for dx, dy, r in ((126, -916, 3.4), (140, -880, 2.6), (118, -860, 2)):
        o.append(B.E(x + dx, dy, r, r * 1.6, "#9ab0ff", op=.75))
    # spike on top and a counter-hook below the blade
    sp = _p([(x - 10, top + 6), (x + 10, top + 6), (x, top - 96)], (0, 1, 2), .5)
    o.append(B._plate(sp, WATER, "#4a5cd8", rim=VIO, sw=2))
    hook = _p([(x + 8, -1010), (x + 60, -1000), (x + 78, -960), (x + 40, -980), (x + 8, -984)], (0, 2), .5)
    o.append(B._plate(hook, WATER, "#4a5cd8", rim=VIO, sw=1.8))
    # collar/binding where the water is gripped
    o.append(B.P(f"M {x - 14},-1030 H {x + 14}", stroke=INK, sw=8) + B.P(f"M {x - 13},-1030 H {x + 13}", stroke=MID_HI, sw=5))
    o.append(B.E(x, bot + 2, 28, 7, "#5a6cff", op=.25, flt="blur6"))
    return "".join(o)


# ------------------------------------------------------------------ public
@B._scoped
def _knight_raw():
    o = []
    o.append(B.E(0, 6, 360, 36, "#000000", op=.55, flt="blur14"))
    # water ring spreading on the ground, slowly turning
    for rx, ry, op in ((250, 22, .35), (330, 30, .22), (190, 16, .45)):
        o.append(B.E(0, 0, rx, ry, "none", stroke="#6a7cff", sw=1.6, op=op))
    o.append(B.E(0, -8, 150, 16, VIO, op=.14, flt="blur14"))
    o.append(_vortex(False))
    o.append(B.E(0, -760, 190, 360, VIO, op=.07, flt="blur30"))
    o.append(_halberd())
    o.append(_leg(-1) + _leg(1))
    o.append(_faulds())
    o.append(_arm(-1) + _torso() + _arm(1))
    o.append(_gorget())
    o.append(_pauldron(-1) + _pauldron(1))
    o.append(_horn())
    o.append(_helm_and_mask())
    o.append(_vortex(True))
    o.append(_droplets())
    o.append(particles(-300, -1200, 600, 1200, n=16, color="#b8c4ff", rmax=2.2, seed=23, op=.55))
    return "".join(o)


def maelstrom_knight(s=1):
    """Jonah's Maelstrom Knight (Ch 23). Figure frame: x centred on 0, feet at y = 965 (3.5 m; 1.17 x the Hush), horn crest at about
    y = -150 at s = 1. s scales about the feet."""
    k = 3.5 / 3.0 * 965 / 1130          # drawn 1130 tall; map to 3.5/3 of the Hush's 965-unit height
    return G(_knight_raw(), 0, 965, k * s)
