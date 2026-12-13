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
    return G(_knight_raw() + FA(-46, -1022, 92, 148), 0, 965, k * s)


# ================================================================== THE DEEPWARDEN (Arc 3-4, Ch 29 and Ch 31+)
# Thirty-metre colossus of black tide and plating. Local frame: ground at y = 0, up is negative, about 1250 tall at s=1,
# x within +-420. The call shape is deepwarden(x, gy, s): feet at (x, gy), s scales about the feet.
DW_TIDE, DW_TIDE_HI = "#080716", "#2c2a5c"
DW_PLATE, DW_PLATE_HI = "#14122a", "#4a4478"
DW_BONE, DW_BONE_HI = "#e9e5ef", "#ffffff"
DW_STAR = "#e6d6ff"


def _dw_wavy(x0, x1, y, n, amp, up=True):
    """a scalloped crest line from x0 to x1 (list of points) for tide edges."""
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, y - (amp if i % 2 else 0) * (1 if up else -1)))
    return pts


def _dw_tendril(x0, y0, x1, y1, x2, y2, x3, y3, w0, seed, front=False):
    """a current-like tendril: long tapering ribbon of dark water with a faint violet thread and drifting bubbles."""
    c = B._bz((x0, y0), (x1, y1), (x2, y2), (x3, y3), 20)
    ws = [max(3, w0 * (1 - i / 19) ** .8) for i in range(20)]
    d = B._ribbon(c, ws)
    fill, gd = B._lg([(0, "#2a2866", 1), (.4, DW_TIDE_HI, 1), (1, "#05040c", 1)], 0, 0, 1, 1)
    pid, df = B._ref(d)
    o = gd + df + B._u(pid, fill)
    o += B._clipg(d, B._cres(d, -3, 0, VIO, op=.55, flt="glow", ref=pid) + B._cres(d, 2.5, 2.5, "#a8b4ff", op=.4, ref=pid), ref=pid)
    o += B._u(pid, stroke=INK, sw=2)
    th = ksp(c[2:-3], tension=.6)
    o += B.P(th, stroke="#8a7cff", sw=1.3, op=.55, flt="glow")
    rnd = random.Random(seed)
    for i in range(3):
        px, py = c[rnd.randint(8, 18)]
        o += B.C(px + rnd.uniform(-14, 14), py + rnd.uniform(-14, 14), rnd.uniform(1.6, 3.4), "#b8c4ff", op=.6)
    return o


def _dw_leg(side):
    x = side * 118
    top, w0, w1 = -430, 92, 128
    pts = [(x - w0, top), (x + w0, top), (x + w0 + 16, -250), (x + w1 + 8, -90), (x + w1 + 30, -10), (x + w1 - 20, 6), (x + w1 * .3, -22),
           (x, 4), (x - w1 * .3, -22), (x - w1 + 20, 6), (x - w1 - 30, -10), (x - w1 - 8, -90), (x - w0 - 16, -250)]
    d = _p(pts, (0, 1), .5)
    o = B._plate(d, DW_TIDE, DW_TIDE_HI, rim=VIO, rw=3.2, sw=2.6)
    # flowing current lines down the leg and foam crests at the foot
    cur = "".join(B.P(f"M {x + k * 34:.0f},{top + 30} C {x + k * 44:.0f},-300 {x + k * 30:.0f},-160 {x + k * 52:.0f},-14", stroke="#7a8cff", sw=1.4, op=.4) for k in (-2, -1, 0, 1, 2))
    o += B._clipg(d, cur)
    for k in range(4):
        yy = -70 - k * 62
        o += B.P(f"M {x - 100 + k * 8:.0f},{yy} q 30,-18 60,0 t 60,0 t 60,0", stroke="#9ab0ff", sw=1.6, op=.5 - k * .08)
    # a plated greave strapped across the shin
    g = _p([(x - 84, -250), (x + 84, -250), (x + 94, -322), (x + 80, -400), (x - 80, -400), (x - 94, -322)], (0, 1, 3, 4), .5)
    o += B._plate(g, DW_PLATE, DW_PLATE_HI, rim=VIO, rw=3, sw=2.2)
    o += B._seam(f"M {x - 86:.0f},-322 Q {x:.0f},-306 {x + 86:.0f},-322", VIO, 1.1, .7, .4)
    return o


def _dw_skirt():
    """tide hanging from the waist between the legs: overlapping falls of black water, scalloped at the hems."""
    o = []
    for y, w, hx in ((-380, 230, 0), (-330, 190, 0)):
        pts = [(-w, y - 90), (w, y - 90), (w - 10, y)] + _dw_wavy(w - 10, -w + 10, y + 36, 6, 26, False)[:] + [(-w + 10, y)]
        d = _p(pts, (0, 1), .5)
        o.append(B._plate(d, DW_TIDE, DW_TIDE_HI, rim=VIO, rw=2.6, sw=2.2))
    o.append("".join(B.P(f"M {k * 54:.0f},-420 Q {k * 60 + 8:.0f},-360 {k * 50:.0f},-292", stroke="#6a78e8", sw=1.3, op=.4) for k in range(-3, 4)))
    return "".join(o)


def _dw_chest():
    """barrel chest of dark tide with carved plating; ribs read as curved bone-plates carrying violet constellations."""
    o = []
    # waist lames
    for y, w in ((-470, 150), (-520, 164)):
        o.append(_pl([(-w, y - 26), (w, y - 26), (w + 8, y + 18), (-w - 8, y + 18)], DW_PLATE, DW_PLATE_HI, corners=(0, 1, 2, 3), tension=.5)[0])
    body = [(-176, -900), (176, -900), (252, -810), (240, -700), (196, -590), (150, -520), (-150, -520), (-196, -590), (-240, -700), (-252, -810)]
    d = _p(body, (0, 1, 6, 5), .5)
    o.append(B._plate(d, DW_TIDE, DW_TIDE_HI, rim=VIO, rw=3.6, sw=3))
    pid, df = B._ref(d)
    inner = ""
    # sternum and ribs: five pairs of curved plates, shorter toward the waist
    ribs = ""
    for i in range(5):
        y = -840 + i * 62
        w = 206 - i * 18
        for sd in (-1, 1):
            rd = B._strand((sd * 14, y - 6), (sd * w * .5, y - 36), (sd * w * .95, y - 20), (sd * (w + 16), y + 46), 24 - i * 2, 7, 12)
            ribs += B._plate(rd, DW_PLATE, DW_PLATE_HI, rim=VIO, rw=2.2, sw=1.8, shade=(-4, -4))
    inner += ribs
    inner += B.P("M 0,-896 L 0,-530", stroke="#05030a", sw=6, op=.8) + B.P("M -3,-890 L -3,-540", stroke=DW_PLATE_HI, sw=1.4, op=.6)
    # constellations: three clusters joined by thin violet lines, stars with glow and a cross sparkle
    rnd = random.Random(31)
    for cx, cy, n in ((-120, -780, 6), (118, -736, 6), (-70, -610, 5), (80, -870, 4)):
        pts = [(cx + rnd.uniform(-58, 58), cy + rnd.uniform(-40, 40)) for _ in range(n)]
        pts.sort()
        inner += B.P("M " + " L ".join(f"{a:.0f},{b:.0f}" for a, b in pts), stroke=VIO, sw=1.2, op=.75, flt="glow")
        for k, (a, b) in enumerate(pts):
            r = 3.2 + (k % 3) * 1.2
            inner += B.C(a, b, r * 2.4, VIO, op=.35, flt="blur6") + B.C(a, b, r, DW_STAR, flt="glow")
            if k % 2 == 0:
                inner += B.P(f"M {a - r * 2.4:.1f},{b:.1f} L {a + r * 2.4:.1f},{b:.1f} M {a:.1f},{b - r * 2.4:.1f} L {a:.1f},{b + r * 2.4:.1f}", stroke="#fff", sw=.8, op=.8)
    o.append(df + B._clipg(d, inner, ref=pid))
    # tide running down from the chest: soft current lines
    return "".join(o)


def _dw_pauldron(side):
    x = side * 260
    o = []
    for k, (rx, ry, dy, b, h) in enumerate(((112, 70, 0, DW_PLATE, DW_PLATE_HI), (104, 58, 52, DW_TIDE, DW_TIDE_HI), (92, 48, 98, DW_PLATE, DW_PLATE_HI))):
        y0 = -880 + dy
        pts = [(x - rx, y0 + 18), (x - rx * .8, y0 - ry * .7), (x - rx * .2, y0 - ry), (x + rx * .6, y0 - ry * .8), (x + rx, y0 + 14), (x + rx * .6, y0 + ry * .6), (x - rx * .4, y0 + ry * .7)]
        o.append(_pl(pts, b, h, corners=(0, 4), tension=.5)[0])
        o.append(B.P(f"M {x - rx * .9:.0f},{y0 + 16:.0f} Q {x:.0f},{y0 + ry:.0f} {x + rx * .9:.0f},{y0 + 16:.0f}", stroke=VIO, sw=1.3, op=.6, flt="glow"))
    # a breaking-wave crest rising off the top plate
    o.append(B._plate(_p([(x - 50, -940), (x + 30, -936), (x + side * 60, -1030), (x + side * 120, -1060), (x + side * 70, -1000)], (0, 1, 2)), DW_PLATE, DW_PLATE_HI, rim=VIO, sw=2))
    o.append(_studs([(x - 56, -912), (x + 40, -922), (x + 78, -880)], 3.6))
    return "".join(o)


def _dw_arm(side):
    """a long arm hanging forward of the hip: tide sleeve, plated vambrace, a big hand of dripping fingers."""
    x = side * 300
    o = []
    up = [(x - 64, -880), (x + 64, -880), (x + 74, -770), (x + 70, -650), (x - 70, -650), (x - 74, -770)]
    o.append(_pl(up, DW_TIDE, DW_TIDE_HI, corners=(0, 1, 3, 4), tension=.5)[0])
    fa = [(x - 66, -650), (x + 66, -650), (x + 78, -520), (x + 66, -400), (x - 66, -400), (x - 78, -520)]
    o.append(_pl(fa, DW_TIDE, DW_TIDE_HI, corners=(0, 1, 3, 4), tension=.5)[0])
    vb = [(x - 70, -560), (x + 70, -560), (x + 80, -470), (x + 72, -392), (x - 72, -392), (x - 80, -470)]
    o.append(_pl(vb, DW_PLATE, DW_PLATE_HI, corners=(0, 1, 3, 4), tension=.5)[0] + _studs([(x - 44, -520), (x + 44, -520), (x, -430)], 3.4))
    o.append(B._seam(f"M {x - 72:.0f},-470 Q {x:.0f},-452 {x + 72:.0f},-470", VIO, 1.2, .7, .4))
    # hand: palm of black water with five long drooping fingers that end in drips
    palm = _p([(x - 60, -394), (x + 60, -394), (x + 70, -330), (x + 40, -290), (x - 40, -290), (x - 70, -330)], (0, 1), .5)
    o.append(B._plate(palm, DW_PLATE, DW_PLATE_HI, rim=VIO, rw=2.4, sw=2.2))
    for k, fx in enumerate((-52, -26, 0, 26, 52)):
        ln = 120 + (18 if k in (1, 2, 3) else 0) - abs(k - 2) * 8
        f = B._strand((x + fx, -300), (x + fx * 1.15, -300 + ln * .4), (x + fx * 1.2 + side * 4, -300 + ln * .8), (x + fx * 1.25 + side * 8, -300 + ln), 22, 5, 10)
        o.append(B._plate(f, DW_TIDE, DW_TIDE_HI, rim=VIO, rw=1.8, sw=1.8, shade=(-3, -3)))
    o.append(B.E(x + 60, -150, 3, 6, "#9ab0ff", op=.7) + B.E(x - 40, -110, 2.4, 5, "#9ab0ff", op=.6))
    return "".join(o)


def deepwarden_mask(cx, cy, s=1.0, glow=1.0):
    """The Deepwarden's whale-like mask of black lantern-glass: a long domed cranium over a heavy, down-curving jaw cut
    into glass facets, two violet eye-slits set low at the sides, a pale-violet rim and a blowhole crest that leaks light
    through cracks. About 330 wide, 440 tall at s=1; centre at (cx, cy)."""
    o = []
    skull = _p([(0, -210), (84, -196), (150, -130), (170, -40), (158, 50), (124, 130), (84, 194), (36, 226), (0, 232), (-36, 226), (-84, 194), (-124, 130), (-158, 50), (-170, -40), (-150, -130), (-84, -196)], (), .5)
    o.append(B.E(0, 10, 200, 240, VIO, op=.12 * glow, flt="blur30"))
    fill, gd = B._lg([(0, "#322a48", 1), (.45, "#1c1626", 1), (1, "#0e0a14", 1)], .2, 0, .8, 1)
    pid, df = B._ref(skull)
    o.append(gd + df + B._u(pid, fill))
    inner = ""
    # glass facets: planes meeting along the sagittal ridge, the brow, the cheek and the jaw line
    for poly, col in (("M -200,-240 L 0,-230 L -6,-60 L -60,-30 L -200,-40 Z", "#3a3054"),
                      ("M 0,-230 L 200,-240 L 200,-40 L 60,-30 L 6,-60 Z", "#271f3a"),
                      ("M -200,-40 L -60,-30 L -40,30 L -120,76 L -200,60 Z", "#2c2440"),
                      ("M 200,-40 L 60,-30 L 40,30 L 120,76 L 200,60 Z", "#191321"),
                      ("M -120,76 L -40,30 L 40,30 L 120,76 L 0,110 Z", "#150f1e"),
                      ("M -200,60 L -120,76 L 0,110 L -40,260 L -200,260 Z", "#241c34"),
                      ("M 200,60 L 120,76 L 0,110 L 40,260 L 200,260 Z", "#120d1a"),
                      ("M 0,110 L -40,260 L 40,260 Z", "#1a1424")):
        inner += B.P(poly, col)
    for seam in ("M 0,-230 L -6,-60 L -60,-30 L -200,-40", "M -6,-60 L 6,-60 L 60,-30 L 200,-40", "M -60,-30 L -40,30 L -120,76 L -200,60",
                 "M 60,-30 L 40,30 L 120,76 L 200,60", "M -40,30 L 40,30", "M -120,76 L 0,110 L 120,76", "M 0,110 L -40,260", "M 0,110 L 40,260", "M -6,-60 L 0,-200"):
        inner += B.P(seam, stroke="#8a78b8", sw=2.6, op=.6)
    # baleen: fine grooves down the jaw, glass-bright
    for k in range(-5, 6):
        if k == 0:
            continue
        x0 = k * 22
        inner += B.P(f"M {x0 * .9:.0f},96 Q {x0 * 1.02:.0f},150 {x0 * .7:.0f},{214 - abs(k) * 6:.0f}", stroke="#7a68a8", sw=2 - abs(k) * .1, op=.5)
    # hard speculars on the upper planes
    inner += B.P("M -150,-150 L -80,-204 L -30,-200 L -100,-120 Z", "#ffffff", op=.9)
    inner += B.P("M -166,-90 L -140,-124 L -120,-60 L -166,-50 Z", "#f4eeff", op=.5)
    inner += B.P("M 40,-200 L 100,-190 L 56,-150 Z", "#f4eeff", op=.45)
    inner += B.P("M -160,20 L -140,-4 L -126,52 L -154,52 Z", "#cdb8ff", op=.4)
    inner += B.P("M -90,150 L -56,126 L -40,190 L -76,196 Z", "#bba3f0", op=.28)
    # eye-slits: long violet wedges, a hot core
    for sd in (-1, 1):
        sl = _p([(sd * 112, -34), (sd * 40, -6), (sd * 34, 26), (sd * 106, 12)], (0, 1, 2, 3), .4)
        inner += B.E(sd * 76, -4, 70, 34, VIO, op=.35 * glow, flt="blur14")
        inner += B.P(sl, "#1a0a38", stroke="#05030a", sw=3)
        inner += B.P(sl, "#b48cff", op=.95 * glow, flt="glow") + B.P(f"M {sd * 104},-14 L {sd * 46},-2", stroke="#fff", sw=3.4, op=.95 * glow, flt="glow")
    # blowhole crest: cracked, light leaking through
    crack = "M 0,-206 L -8,-170 L 6,-140 L -4,-104 L 4,-72 L -2,-40"
    inner += B.P(crack, stroke="#05030a", sw=7) + B.P(crack, stroke=VIO, sw=4, op=.95 * glow, flt="glow2") + B.P(crack, stroke="#f4ecff", sw=1.6, op=glow)
    for br in ("M -4,-104 L -34,-92 L -46,-64", "M 6,-140 L 30,-130 L 40,-106", "M -8,-170 L -30,-176"):
        inner += B.P(br, stroke="#05030a", sw=4.4) + B.P(br, stroke=VIO, sw=2.2, op=.9 * glow, flt="glow") + B.P(br, stroke="#f4ecff", sw=.9, op=.8 * glow)
    jaw = "M -90,150 L -70,128 L -84,100"
    inner += B.P(jaw, stroke="#05030a", sw=4) + B.P(jaw, stroke=VIO, sw=2, op=.8 * glow, flt="glow")
    o.append(B._clipg(skull, inner, ref=pid))
    o.append(B._cres(skull, -8, 0, VIO, op=.7 * glow, flt="glow", ref=pid))
    o.append(B._u(pid, stroke="#05030a", sw=7) + B._u(pid, stroke="#b48cff", sw=2.6, op=.95))
    return G("".join(o), cx, cy, s)


@B._scoped
def _dw_raw():
    o = []
    o.append(B.E(0, 8, 420, 40, "#000000", op=.6, flt="blur14"))
    for rx, ry, op in ((330, 26, .38), (400, 34, .22), (250, 20, .5)):
        o.append(B.E(0, -2, rx, ry, "none", stroke="#6a7cff", sw=1.6, op=op))
    # tendrils behind: drifting up and out from the back of the shoulders
    seeds = [(-1, 0), (1, 0), (-1, 1), (1, 1), (-1, 2), (1, 2), (-1, 3), (1, 3)]
    for sd, k in seeds:
        o.append(_dw_tendril(sd * (150 + k * 40), -900 - k * 10, sd * (320 + k * 70), -1060 - k * 40, sd * (260 + k * 90), -1240 + k * 20, sd * (400 + k * 40), -1300 + k * 30, 54 - k * 8, 40 + k))
    o.append(B.E(0, -760, 260, 420, VIO, op=.08, flt="blur30"))
    o.append(_dw_leg(-1) + _dw_leg(1) + _dw_skirt())
    o.append(_dw_arm(-1) + _dw_arm(1))
    for sd in (-1, 1):     # trailing tide off the forearms, pooling toward the ground
        for k in range(3):
            o.append(_dw_tendril(sd * (330 + k * 34), -560 + k * 20, sd * (390 + k * 50), -380, sd * (350 + k * 70), -200, sd * (420 + k * 60), -40 - k * 6, 36 - k * 7, 91 + k * sd))
    o.append(_dw_chest())
    # throat and gorget under the mask
    o.append(_pl([(-110, -900), (110, -900), (90, -990), (-90, -990)], DW_PLATE, DW_PLATE_HI, corners=(0, 1, 2, 3), tension=.5)[0] + _studs([(-60, -940), (0, -946), (60, -940)], 3.4))
    o.append(_dw_pauldron(-1) + _dw_pauldron(1))
    # tendrils in front of the shoulders, curling forward over the arms
    for sd in (-1, 1):
        o.append(_dw_tendril(sd * 330, -880, sd * 420, -760, sd * 380, -640, sd * 430, -520, 40, 77 + sd, True))
    o.append(deepwarden_mask(0, -1090, .86))
    o.append(particles(-420, -1300, 840, 1300, n=22, color="#b8c4ff", rmax=2.2, seed=29, op=.5))
    return "".join(o)


def deepwarden(x=0, gy=965, s=1.0):
    """Thirty-metre colossus of black tide and plating (Arc 3-4). Feet at (x, gy); about 1250 tall at s=1; s scales about the feet."""
    return G(_dw_raw() + FA(-152, -1302, 304, 304), x, gy, s)
