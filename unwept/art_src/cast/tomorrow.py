"""Creatures of Arc 2: Tomorrow, the First Unwept (Ch 16+), and Capsize (Ch 19).

tomorrow(s=1)      origin at the feet (centre), ~1300 units tall at s=1 (a 965-unit human reaches about 3/4 of its
                   height), x within about +-430 (sword and banners included). Faces the viewer.
                   A four-metre knight in mismatched Vigil plate from three centuries, fused together: bronze-brown
                   old plate on the viewer-left, blackened steel on the right, violet seams where the plates melted
                   into each other, a cracked iron lantern for a head burning violet, tattered green Vigil banners
                   for a cape, and the broken-tipped greatsword Homeward dragged point-down beside it.
tomorrow_bust()    close-up frame: origin at the lantern's centre, vb "-330 -280 660 600" (lantern, gorget, pauldrons,
                   chest).
capsize(s=1)       origin at the feet, ~2600 units tall, x within about +-1000. A malformed Hush the size of a
                   mountain: a hunched black mass, a cracked mask on the end of a drooping neck covered in dozens of
                   eye-slits, and complete silence (level dust, no mouth).
Both use beasts.py's rendering recipe (gradient plate, cel shadow, specular, violet rim, ink outline).
"""
import math, random
from art import *
import beasts as B
from cast.kit import spline as ksp, mix as kmix, light as klight

VIO, INK = B.VIO, B.INK

OLD, OLD_HI = "#3a2f2a", "#8a6e56"            # bronzed 14th-century plate
MID, MID_HI = "#262b38", "#6c7690"            # grey steel
NEW, NEW_HI = "#14151d", "#4c4e66"            # blackened 17th-century steel
GREEN, GREEN_D, GREEN_HI = "#2f5a40", "#14281c", "#5c8a64"
IRON, IRON_HI = "#1d1a24", "#58506c"


# ------------------------------------------------------------------ helpers
def _p(pts, corners=(), tension=.42):
    return ksp(pts, closed=True, tension=tension, corners=corners)


def _plate(pts, base, hi, corners=None, tension=.42, **kw):
    cs = tuple(range(len(pts))) if corners is None else corners
    d = _p(pts, cs, tension)
    kw.setdefault("rim", VIO)
    kw.setdefault("rw", 3.4)
    return B._plate(d, base, hi, **kw), d


def _rivets(pts, r=3.4, col="#7a7494"):
    return "".join(B.C(x, y, r, col, stroke=INK, sw=1.1) + B.C(x - r * .3, y - r * .3, r * .35, "#d8d2ee", op=.8) for x, y in pts)


def _fuse(pts, w=1.8, op=1.0):
    """glowing violet seam where two plates melted together; pts through a polyline."""
    return B._seam(ksp(pts, tension=.6) if False else "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts), VIO, w, op, .45)


def _scratches(x, y, n, seed, ln=40, col="#05030a", op=.55):
    rnd = random.Random(seed)
    d = ""
    for _ in range(n):
        ax, ay = x + rnd.uniform(-ln, ln), y + rnd.uniform(-ln, ln)
        a = rnd.uniform(-.5, .5) + 1.0
        d += f"M {ax:.1f},{ay:.1f} l {math.cos(a) * rnd.uniform(10, 26):.1f},{math.sin(a) * rnd.uniform(10, 26):.1f} "
    return B.P(d, stroke=col, sw=1.2, op=op)


# ------------------------------------------------------------------ banners (the cape)
def _banner(x0, y0, w, length, seed, sway=0.0, pal=None, emblem=True):
    """One hanging banner of Vigil green, torn into pointed strips at the bottom, folded down its length."""
    rnd = random.Random(seed)
    xr = x0 + w
    n = 5 + int(w // 36)
    hem = []
    for i in range(n + 1):
        t = i / n
        x = x0 + w * t + sway * 1.0
        ln = length * (1 - (rnd.uniform(0, .14) if i % 2 else rnd.uniform(.12, .3) * 1.0))
        hem.append((x + sway * ln / length, y0 + ln))
    pts = [(x0, y0), (xr, y0 - 4)] + [(xr + sway * .6, y0 + length * .5)] + hem[::-1] + [(x0 + sway * .6, y0 + length * .5)]
    cs = tuple(range(3, 3 + n + 1))
    d = ksp(pts, closed=True, tension=.5, corners=cs)
    GH, GB, GD = pal or (GREEN_HI, GREEN, GREEN_D)
    fill, gd = B._lg([(0, GH, 1), (.3, GB, 1), (1, GD, 1)])
    pid, df = B._ref(d)
    o = gd + df + B._u(pid, fill)
    inner = ""
    for k in range(max(1, int(w // 22))):           # long folds
        fx = x0 + w * (k + .5) / max(1, w // 22)
        inner += B.P(f"M {fx:.1f},{y0:.1f} C {fx + 4 + sway * .3:.1f},{y0 + length * .3:.1f} {fx - 5 + sway * .6:.1f},{y0 + length * .65:.1f} {fx + sway:.1f},{y0 + length:.1f}",
                     stroke=GD, sw=5 + (k % 2) * 3, op=.55)
        inner += B.P(f"M {fx - 5:.1f},{y0:.1f} C {fx - 1 + sway * .3:.1f},{y0 + length * .3:.1f} {fx - 9 + sway * .6:.1f},{y0 + length * .65:.1f} {fx - 4 + sway:.1f},{y0 + length:.1f}",
                     stroke=GH, sw=2, op=.35)
    # faded gold lantern emblem and a hole or two
    ex, ey = x0 + w / 2 + sway * .2, y0 + length * .3
    if w > 90 and emblem:
        inner += B.C(ex, ey, w * .2, "none", stroke="#a8884a", sw=3, op=.45) + B.P(f"M {ex - 8:.1f},{ey + 12:.1f} L {ex - 5:.1f},{ey - 10:.1f} L {ex + 5:.1f},{ey - 10:.1f} L {ex + 8:.1f},{ey + 12:.1f} Z", "#a8884a", op=.4)
    inner += B.E(x0 + w * .3, y0 + length * .5, 10, 22, "#05030a", op=.75) + B.E(x0 + w * .7 + sway * .5, y0 + length * .72, 7, 15, "#05030a", op=.75)
    o += B._clipg(d, inner, ref=pid)
    o += B._clipg(d, B._cres(d, -4, 0, VIO, op=.55, flt="glow", ref=pid), ref=pid)
    o += B._u(pid, stroke=INK, sw=2.2)
    return o


# ------------------------------------------------------------------ body parts
def _sabaton(x, y, side, base, hi, gothic):
    """Foot plate; x = foot centre, y = ground."""
    if gothic:       # long pointed toe
        pts = [(x - 60, y - 70), (x + 60, y - 70), (x + 68, y - 22), (x + side * 100, y - 4), (x + side * 72, y), (x - 70, y), (x - 76, y - 24)]
    else:            # broad round toe
        pts = [(x - 58, y - 70), (x + 58, y - 70), (x + 70, y - 26), (x + side * 82, y - 6), (x + 50, y), (x - 66, y), (x - 74, y - 26)]
    p, d = _plate(pts, base, hi, corners=(0, 1), tension=.5)
    p += B.P(f"M {x - 64:.0f},{y - 40:.0f} Q {x:.0f},{y - 28:.0f} {x + 66:.0f},{y - 40:.0f}", stroke=INK, sw=2, op=.8)
    return p


def _leg(side, base, hi, gothic):
    x = side * 78
    o = []
    # greave
    gp = [(x - 50, -80), (x + 50, -80), (x + 56, -230), (x + 62, -340), (x - 62, -340), (x - 56, -230)]
    p, d = _plate(gp, base, hi, corners=(0, 1, 3, 4), tension=.5)
    o.append(_sabaton(x, 0, side, base, hi, gothic))
    o.append(p)
    o.append(B.P(f"M {x - 3:.0f},-84 L {x:.0f},-336", stroke="#05030a", sw=2.2, op=.45))      # ridge
    o.append(_rivets([(x - 36, -120), (x + 36, -120), (x - 42, -300), (x + 42, -300)], 3.2))
    # knee cop
    kp = [(x - 66, -336), (x + 66, -336), (x + 74, -392), (x, -418), (x - 74, -392)]
    k, kd = _plate(kp, mix_hi(base, .1), hi, corners=(0, 1, 2, 4), tension=.5)
    o.append(k)
    if gothic:       # spike on the old poleyn
        o.append(B._plate(_p([(x - 14, -400), (x + 14, -400), (x + side * 4, -480)], (0, 1, 2)), base, hi, rim=VIO, sw=1.8))
    o.append(B.C(x, -378, 10, "#0a0812", stroke=INK, sw=1.4) + B.C(x - 2, -380, 4, "#7a7494", op=.6))
    # cuisse
    cp = [(x - 70, -392), (x + 70, -392), (x + 80, -470), (x + 86, -566), (x - 86, -566), (x - 80, -470)]
    c, cd = _plate(cp, base, hi, corners=(0, 1, 3, 4), tension=.5)
    o.append(c)
    o.append(_rivets([(x - 50, -440), (x + 50, -440)], 3))
    return "".join(o)


def mix_hi(c, t):
    return kmix(c, "#ffffff", t)


def _fauld():
    """Skirt of overlapping lames from three centuries: uneven lengths, one lame fused to the thigh plate."""
    o = []
    rows = [(-580, 190, MID, MID_HI), (-620, 182, OLD, OLD_HI), (-660, 172, NEW, NEW_HI)]
    for y, w, b, h in rows:
        pts = [(-w, y - 46), (w, y - 46), (w + 14, y), (w * .5, y + 24), (0, y + 30), (-w * .5, y + 24), (-w - 14, y)]
        p, d = _plate(pts, b, h, corners=(0, 1, 2, 6), tension=.5)
        o.append(p)
        o.append(_rivets([(-w + 26, y - 20), (w - 26, y - 20), (0, y - 20)], 3))
    return "".join(o)


def _torso(close=False):
    o = []
    # left: bronze old breastplate, right: black newer one, fused along a diagonal violet seam
    lp = [(-150, -940), (0, -952), (0, -690), (-112, -690), (-128, -790)]
    rp = [(0, -952), (150, -940), (126, -790), (112, -690), (0, -690)]
    a, ad = _plate(lp, OLD, OLD_HI, corners=(0, 1, 2, 3, 4), tension=.5)
    b, bd = _plate(rp, NEW, NEW_HI, corners=(0, 1, 2, 3, 4), tension=.5)
    o.append(a)
    o.append(b)
    # a third century: a grey steel plate riveted over the lower left, with a rose of stamped rings
    mp = [(-120, -780), (-14, -800), (-8, -700), (-112, -694)]
    m, md = _plate(mp, MID, MID_HI, corners=(0, 1, 2, 3), tension=.5)
    o.append(m)
    o.append(_rivets([(-104, -770), (-24, -788), (-98, -708), (-18, -708)], 3.2))
    # central ridge, tasset line and fused seams
    o.append(B.P("M 0,-950 L 3,-690", stroke="#05030a", sw=3, op=.7))
    o.append(_fuse([(-128, -790), (-60, -842), (0, -850), (80, -880), (140, -900)], 1.8))
    o.append(_fuse([(-14, -800), (-8, -700)], 1.5, .9))
    o.append(B.P("M 20,-910 C 70,-880 96,-840 104,-780", stroke="#6a648c", sw=1.4, op=.5))
    o.append(B._glint(-100, -900, 52, -70, 2.4, .5) + B._glint(60, -920, 40, -50, 2, .4))
    o.append(_scratches(-70, -860, 5, 3) + _scratches(70, -780, 5, 5))
    # a hollow dent where a spear once went in, leaking violet
    o.append(B.E(76, -826, 14, 22, "#0a0812", op=.8) + B.E(76, -826, 8, 14, VIO, op=.55, flt="blur6"))
    if close:
        o.append(_rivets([(-60, -930), (60, -930), (-120, -820), (120, -820)], 3.6))
    return "".join(o)


def _pauldron(side, close=False):
    x = side * 205
    if side < 0:     # old: big domed bronze with a ridge spike
        base, hi = OLD, OLD_HI
        pts = [(x - 96, -870), (x - 80, -960), (x - 10, -1000), (x + 60, -962), (x + 78, -880), (x + 20, -840), (x - 50, -842)]
    else:            # newer: three stacked lames
        base, hi = NEW, NEW_HI
        pts = [(x - 76, -884), (x - 52, -962), (x + 20, -1000), (x + 86, -960), (x + 100, -870), (x + 40, -830), (x - 30, -842)]
    o = []
    p, d = _plate(pts, base, hi, corners=(), tension=.5, sw=2.4)
    o.append(p)
    # lame lines
    for k in range(1, 4):
        yk = -820 - k * 40 - 8
        o.append(B.P(f"M {x - 70 * (1 - k * .1):.0f},{yk + 6:.0f} Q {x + 4:.0f},{yk - 14:.0f} {x + 86 * (1 - k * .08):.0f},{yk + 6:.0f}", stroke="#05030a", sw=2, op=.55))
    if side < 0:
        o.append(B._plate(_p([(x - 22, -990), (x + 22, -984), (x - 2, -1070)], (0, 1, 2)), base, hi, rim=VIO, sw=1.8))
    o.append(_rivets([(x - 40, -930), (x + 30, -950), (x + 60, -900)], 3.4))
    o.append(_fuse([(x - side * 70, -846), (x - side * 20, -834), (x + side * 44, -842)], 1.4, .8))
    return "".join(o)


def _arm(side, hold=False):
    """Plate arm: vambrace and rerebrace, couter, gauntlet. The right (viewer-right) fist holds the sword grip."""
    x = side * 214
    base, hi = (OLD, OLD_HI) if side < 0 else (NEW, NEW_HI)
    o = []
    # upper arm
    up = [(x - 50, -860), (x + 50, -860), (x + 56, -790), (x + 44, -716), (x - 44, -716), (x - 56, -790)]
    o.append(_plate(up, base, hi, corners=(0, 1, 3, 4), tension=.5)[0])
    o.append(_plate([(x - 56, -722), (x + 56, -722), (x + 50, -684), (x - 50, -684)], MID, MID_HI, corners=(0, 1, 2, 3), tension=.5)[0])   # couter
    fa = [(x - 44, -690), (x + 44, -690), (x + 50, -620), (x + 42, -540), (x - 42, -540), (x - 50, -620)]
    o.append(_plate(fa, base, hi, corners=(0, 1, 3, 4), tension=.5)[0])
    o.append(_rivets([(x - 30, -660), (x + 30, -660), (x - 28, -566), (x + 28, -566)], 3))
    # gauntlet fist
    fx, fy = x + side * 6, -482
    fist = [(fx - 48, fy - 40), (fx + 48, fy - 40), (fx + 54, fy + 20), (fx + 34, fy + 64), (fx - 34, fy + 64), (fx - 54, fy + 20)]
    f, fd = _plate(fist, mix_hi(base, .06), hi, corners=(0, 1, 3, 4), tension=.5)
    o.append(f)
    for k in range(3):
        o.append(B.P(f"M {fx - 36 + k * 36:.0f},{fy + 4:.0f} L {fx - 36 + k * 36:.0f},{fy + 56:.0f}", stroke="#05030a", sw=2.4, op=.7))
    o.append(_fuse([(x - 30, -544), (x, -538), (x + 30, -544)], 1.3, .8))
    return "".join(o)


def _gorget():
    p, d = _plate([(-92, -950), (92, -950), (84, -1000), (-84, -1000)], MID, MID_HI, corners=(0, 1, 2, 3), tension=.5)
    return p + _rivets([(-60, -975), (0, -978), (60, -975)], 3)


# ------------------------------------------------------------------ the lantern head
def _lantern(close=False, flame=True):
    """Cracked iron lantern, local frame origin at its centre (0,0). ~230 tall, ~200 wide, burning violet."""
    o = []
    # outer glow
    o.append(B.E(0, -10, 190, 200, VIO, op=.28, flt="blur30"))
    body = _p([(-66, -120), (66, -120), (92, -30), (98, 40), (70, 112), (-70, 112), (-98, 40), (-92, -30)], (0, 1, 4, 5), .5)
    # glass interior: white-hot core fading to violet, bright
    fill, gd = B._rg([(0, "#ffffff", 1), (.22, "#f0e4ff", 1), (.55, VIO, 1), (1, "#4a2a8a", 1)], .5, .55, .7)
    pid, df = B._ref(body)
    o.append(gd + df + B._u(pid, fill))
    inner = ""
    inner += B.E(0, 30, 70, 100, "#ffffff", op=.5, flt="blur14")
    # flame tongues inside
    inner += B.P("M 0,100 C -40,60 -36,0 -14,-34 C -18,-6 -4,6 6,-44 C 12,-12 34,-6 28,50 C 46,10 40,-30 26,-60 C 62,-14 60,66 22,104 Z", "#ffffff", op=.55, flt="blur2")
    # missing / cracked panes: dark gaps with ragged shards
    inner += B.P("M -82,-20 L -60,-30 L -56,24 L -80,40 Z", "#0a0614", op=.35)
    o.append(B._clipg(body, inner, ref=pid))
    # iron frame: top ring, bottom ring, four ribs, cross bands
    ribs = ""
    for xs in (-84, -40, 0, 40, 84):
        ribs += f"M {xs * .7:.0f},-118 C {xs * 1.08:.0f},-40 {xs * 1.12:.0f},30 {xs * .78:.0f},110 "
    o.append(B.P(ribs, stroke=INK, sw=14))
    o.append(B.P(ribs, stroke=IRON, sw=10))
    o.append(B.P(ribs, stroke=IRON_HI, sw=2, op=.7, extra='transform="translate(-3,0)"'))
    for y, w in ((-118, 70), (-40, 96), (112, 72)):
        o.append(B.P(f"M {-w},{y} Q 0,{y + 12} {w},{y}", stroke=INK, sw=16) + B.P(f"M {-w},{y} Q 0,{y + 12} {w},{y}", stroke=IRON, sw=12) + B.P(f"M {-w + 6},{y - 3} Q 0,{y + 8} {w - 6},{y - 3}", stroke=IRON_HI, sw=2, op=.7))
    # base plate and cap
    o.append(B._plate(_p([(-78, 108), (78, 108), (86, 134), (-86, 134)], (0, 1, 2, 3), .4), IRON, IRON_HI, rim=VIO, sw=2.4))
    cap = B._plate(_p([(-80, -122), (80, -122), (46, -160), (0, -176), (-46, -160)], (0, 1, 4), .5), IRON, IRON_HI, rim=VIO, sw=2.4)
    o.append(cap)
    o.append(B.C(0, -190, 16, "none", stroke=INK, sw=12) + B.C(0, -190, 16, "none", stroke=IRON, sw=8) + B.C(-3, -194, 15, "none", stroke=IRON_HI, sw=1.6, op=.6))
    # vents: flame licks out of the cap
    if flame:
        o.append(B.P("M -30,-160 C -44,-196 -26,-216 -34,-250 C -10,-222 -8,-196 -16,-168 Z", VIO, op=.85, flt="glow"))
        o.append(B.P("M 14,-164 C 6,-204 30,-226 22,-262 C 44,-232 46,-198 30,-168 Z", VIO, op=.85, flt="glow"))
        o.append(B.P("M -6,-164 C -14,-206 2,-232 -2,-276 C 18,-236 14,-200 6,-166 Z", "#ffffff", op=.7, flt="glow"))
    # cracks: a big jagged one down the left pane and a smaller one right, glowing from inside
    for cr in ("M -62,-118 L -50,-80 L -66,-52 L -48,-10 L -70,30 L -56,70 L -64,108",
               "M 54,-110 L 62,-70 L 48,-40 L 66,0 L 50,44 L 60,90"):
        o.append(B.P(cr, stroke=INK, sw=5) + B.P(cr, stroke="#f4ecff", sw=1.8, flt="glow"))
    # soot, dents, a shard of glass catching light
    o.append(B._glint(-70, -60, 44, -80, 2.6, .7) + B._glint(72, 20, 34, -70, 2.2, .5))
    if close:
        o.append(B.P("M -28,60 L -12,40 L 6,60 Z", "#ffffff", op=.7) + _scratches(0, 100, 4, 8, 60, op=.4))
    return "".join(o)


def _helm_trophy():
    """A great-helm from another century, fused onto the viewer-right pauldron like an epaulette; its eye slit still burns."""
    x, y = 262, -1002
    p, d = _plate([(x - 46, y + 30), (x - 50, y - 24), (x - 20, y - 56), (x + 24, y - 54), (x + 50, y - 20), (x + 46, y + 30)], MID, MID_HI, corners=(), tension=.5)
    return (p + B.P(f"M {x - 40},{y - 6} L {x + 40},{y - 4}", stroke="#05030a", sw=6)
            + B.P(f"M {x - 36},{y - 6} L {x + 36},{y - 4}", stroke=VIO, sw=2.4, flt="glow") + B.P(f"M {x},{y - 52} L {x},{y + 28}", stroke="#05030a", sw=2.4, op=.7)
            + _fuse([(x - 40, y + 30), (x, y + 38), (x + 44, y + 30)], 1.5))


def _hip_gauntlet():
    """An empty gauntlet fused to the viewer-left hip plate, fingers hanging."""
    x, y = -176, -590
    o = [_plate([(x - 30, y - 10), (x + 30, y - 10), (x + 26, y + 40), (x - 26, y + 40)], OLD, OLD_HI, corners=(0, 1), tension=.5)[0]]
    for k in range(4):
        o.append(_plate([(x - 28 + k * 17, y + 36), (x - 14 + k * 17, y + 36), (x - 12 + k * 17, y + 82), (x - 22 + k * 17, y + 88)], OLD, OLD_HI, corners=(0, 1), tension=.4, sw=1.6)[0])
    return "".join(o)


# ------------------------------------------------------------------ sword
def _homeward():
    """Colossal greatsword, held pommel-up in the viewer-right fist and dragged point-down: broken tip on the ground,
    a groove ploughed behind it."""
    o = []
    bx, by = 250, -420          # guard centre
    tx, ty = 500, -10           # broken tip
    ang = math.degrees(math.atan2(ty - by, tx - bx)) - 90
    L = math.hypot(tx - bx, ty - by)
    g = []
    # blade (local: +y toward the tip): long fuller, notched edges, snapped diagonal tip
    K = 1.9
    blade = _p([(-40 * K, 0), (40 * K, 0), (44 * K, 200), (42 * K, L - 80), (34 * K, L - 18), (10 * K, L - 70), (-8 * K, L - 6), (-34 * K, L - 40), (-46 * K, 220)], (0, 1, 4, 5, 6, 7), .5)
    g.append(B._plate(blade, "#2c3040", "#8a94b0", rim=VIO, rw=3.4, sw=2.4))
    g.append(B.P(f"M 0,12 L 0,{L - 90:.0f}", stroke="#05030a", sw=12, op=.55))
    g.append(B.P(f"M -3,12 L -3,{L - 90:.0f}", stroke="#c8cee6", sw=1.6, op=.5))
    g.append(B.P("M 82,100 l -12,8 l 12,8 M 84,210 l -12,7 l 12,9 M -84,160 l 12,7 l -12,9 M -80,300 l 12,6 l -12,8", stroke=INK, sw=2.8))
    g.append(_fuse([(-60, 300), (-30, 306), (8, 298), (44, 306), (60, L - 90)], 1.2, .8))   # soldiers' hands fused into the steel
    g.append(B._glint(-60, 80, 120, -86, 3, .6))
    # guard and grip and pommel (above the hand), local -y is toward the pommel
    g.append(B._plate(_p([(-130, -14), (130, -14), (140, 6), (60, 24), (-60, 24), (-140, 6)], (0, 1, 2, 5), .45), IRON, IRON_HI, rim=VIO, sw=2.4))
    g.append(B._plate(_p([(-14, -16), (14, -16), (14, -230), (-14, -230)], (0, 1, 2, 3), .3), "#2a1c18", "#6a4a3a", rim=VIO, rw=2.4, sw=2))
    g.append("".join(B.P(f"M -14,{y} L 14,{y + 8}", stroke="#05030a", sw=2, op=.7) for y in range(-210, -30, 22)))
    g.append(B._plate(_p([(-26, -230), (26, -230), (22, -262), (0, -274), (-22, -262)], (0, 1), .5), IRON, IRON_HI, rim=VIO, sw=2.2))
    o.append(f'<g transform="translate({bx},{by}) rotate({ang:.2f})">{"".join(g)}</g>')
    return "".join(o)


def _ground_groove():
    o = B.P("M 500,-6 C 560,0 640,8 800,4", stroke="#05030a", sw=16, op=.7) + B.P("M 500,-10 C 560,-5 640,3 800,-1", stroke="#4a4066", sw=2.4, op=.5)
    o += B.P("M 520,-14 L 532,-30 L 548,-10 M 590,-8 L 600,-24 L 618,-6 M 680,-4 L 688,-18 L 706,-2", "#2a2438", stroke=INK, sw=1.6)
    return o


# ------------------------------------------------------------------ public: Tomorrow
@B._scoped
def _tomorrow_raw(close=False):
    o = []
    o.append(B.E(60, 6, 440, 30, "#000000", op=.55, flt="blur14"))
    o.append(_ground_groove())
    # banners behind the body: shoulder-hung, tattered
    o.append(_banner(-300, -950, 120, 790, 2, -14))
    o.append(_banner(-160, -930, 100, 860, 3, -4))
    o.append(_banner(62, -930, 100, 840, 4, 6))
    o.append(_banner(170, -950, 130, 720, 6, 22))
    o.append(_banner(-70, -900, 140, 520, 5, 0))
    # dark mass behind the torso (the fused ribs) so no gap shows between plates
    o.append(B.P(_p([(-120, -700), (120, -700), (140, -940), (-140, -940)], (0, 1, 2, 3), .4), "#0a0812"))
    o.append(_homeward())
    o.append(_leg(-1, OLD, OLD_HI, True) + _leg(1, NEW, NEW_HI, False))
    o.append(_fauld())
    o.append(_arm(-1) + _torso(close))
    o.append(_gorget())
    o.append(_pauldron(-1, close) + _pauldron(1, close) + _helm_trophy())
    o.append(_arm(1) + _hip_gauntlet())
    o.append(G(_lantern(close), 0, -1146))
    # violet spill from the lantern onto the shoulders and gorget
    o.append(B.E(0, -960, 190, 70, VIO, op=.22, flt="blur30"))
    o.append(particles(-120, -1420, 240, 260, n=14, color="#c9a5ff", rmax=2.4, seed=16, op=.7))
    return "".join(o)


def tomorrow(s=1):
    """Tomorrow, the First Unwept. Origin at the feet (centre); ~1300 tall at s=1."""
    return G(_tomorrow_raw(False), 0, 0, s)


def tomorrow_bust():
    """Close-up: origin at the lantern's centre; use vb '-330 -280 660 600'."""
    raw = _tomorrow_raw(True)
    return G(f'<g>{B._clipg("M -600,-1500 H 600 V -640 H -600 Z", raw)}</g>', 0, 1146, 1)


# ------------------------------------------------------------------ public: Capsize
def _eye_slits(seed, n=34):
    """Dozens of eye-slits scattered over the mask: dark gashes with a violet core. Returns (dark path, core path) in mask units (mask ~64 x 110)."""
    rnd = random.Random(seed)
    dark = core = ""
    placed = []
    tries = 0
    while len(placed) < n and tries < 600:
        tries += 1
        y = rnd.uniform(-40, 52)
        hw = 29 * (1 - ((y + 8) / 66) ** 2) ** .6 if abs(y + 8) < 60 else 0
        x = rnd.uniform(-hw + 4, hw - 4)
        if abs(x) < 3.5:
            continue
        ln = rnd.uniform(5, 15)
        if any((x - px) ** 2 + (y - py) ** 2 < 36 for px, py in placed):
            continue
        placed.append((x, y))
        lean = rnd.uniform(-.35, .35) + (-.18 if x > 0 else .18)
        x2, y2 = x + math.sin(lean) * ln, y + math.cos(lean) * ln
        w = rnd.uniform(1.0, 2.2)
        dark += f"M {x:.1f},{y:.1f} C {x + w:.1f},{y + ln * .3:.1f} {x2 + w:.1f},{y2 - ln * .3:.1f} {x2:.1f},{y2:.1f} C {x2 - w:.1f},{y2 - ln * .3:.1f} {x - w:.1f},{y + ln * .3:.1f} {x:.1f},{y:.1f} Z "
        core += f"M {x:.1f},{y + 1:.1f} L {x2:.1f},{y2 - 1:.1f} "
    return dark, core


def _capsize_mask(cx, cy, sc):
    """The mask: beasts.hush_mask's bone and glow language, cracked down the centre, slewed a little off true and covered in eye-slits."""
    mk = B.hush_mask(0, 0, 1, glow=True, crack=True)
    dark, core = _eye_slits(11)
    outline_d = "M 0,-47 C 19,-47 32,-33 32,-8 C 32,17 22,40 0,63 C -22,40 -32,17 -32,-8 C -32,-33 -19,-47 0,-47 Z"
    sl = (B._clipg(outline_d, B.P(dark, "#160828", stroke=INK, sw=.5) + B.P(core, stroke=VIO, sw=1.5, flt="glow") + B.P(core, stroke="#ffffff", sw=.5, op=.9)))
    # a split that has slid: the right half sits a little lower, with a dark gap in the crack
    gap = B.P("M -1,-47 L -4,-33 L 2,-24 L -2,-8 L 3,6 L -2,22 L 2,38 L -1,52 L 0,63", stroke="#05030a", sw=5, op=.9)
    return G(mk + sl + gap, cx, cy, sc, rot=-3)


@B._scoped
def _capsize_raw():
    o = []
    # dust, level and still: this thing makes no sound
    o.append(B.E(0, 14, 1100, 60, "#000000", op=.6, flt="blur30"))
    for y, w, op in ((-8, 1000, .2), (-26, 820, .15)):
        o.append(B.R(-w, y - 8, 2 * w, 8, "#6a4eb0", op=op * .6, flt="blur6") + B.P(f"M {-w},{y} L {w},{y}", stroke="#a58ae0", sw=1.4, op=op))
    # the mountain: a craggy, lopsided mass (a hump on the viewer-left shoulder), outline jittered so it reads as rock
    rnd = random.Random(7)
    prof = [(-940, 0), (-880, -240), (-800, -520), (-840, -860), (-700, -1160), (-560, -1380), (-420, -1500), (-300, -1640), (-160, -1760),
            (20, -1800), (200, -1740), (360, -1580), (520, -1360), (600, -1080), (740, -740), (860, -380), (940, 0)]
    pts = [(x + (rnd.uniform(-26, 26) if 0 < i < len(prof) - 1 else 0), y + (rnd.uniform(-22, 22) if 0 < i < len(prof) - 1 else 0)) for i, (x, y) in enumerate(prof)]
    pts += [(480, 26), (-480, 26)]
    body = _p(pts, (0, len(prof) - 1, len(prof), len(prof) + 1), .38)
    o.append(B._flesh(body, base="#0d0915", hi="#3a2c56", rim=VIO, sw=3, shade=(-30, -26), spec_op=.4, oil=False))
    inner = ""
    for x0, x1 in ((-380, -700), (-180, -330), (0, 40), (190, 340), (390, 700), (-560, -820)):
        c = B._bz((x0 * .6, -1700), (x0 * .9, -1250), (x1 * .96, -600), (x1, 0), 12)
        inner += B.P(B._ribbon(c, [10 + 70 * math.sin(math.pi * i / 11) ** .8 for i in range(12)]), "#03020a", op=.55)
        c = B._bz((x0 * .6 - 30, -1700), (x0 * .9 - 30, -1250), (x1 * .96 - 40, -600), (x1 - 30, 0), 12)
        inner += B.P(B._ribbon(c, [2 + 14 * math.sin(math.pi * i / 11) for i in range(12)]), "#5a4a8a", op=.28)
    inner += B.E(0, -300, 640, 160, VIO, op=.12, flt="blur30")
    o.append(B._clipg(body, inner))
    # arms: the viewer-left one long, dragging a fist on the ground; the viewer-right one short and folded in
    for side, drop in ((-1, 0), (1, 420)):
        ax = side * 780
        top = -1220 + drop * .4
        arm = _p([(ax - side * 80, top), (ax + side * 150, top + 90), (ax + side * 250, -700 + drop), (ax + side * 280, -240), (ax + side * 130, -150), (ax - side * 30, -260), (ax - side * 90, -720 + drop)], (), .5)
        o.append(B._flesh(arm, base="#0f0a18", hi="#40325e", rim=VIO if side > 0 else None, top_rim=False, sw=2.6, shade=(-14, -12), spec_op=.35, oil=False))
        hand = _p([(ax + side * 130, -170), (ax + side * 330, -150), (ax + side * 360, -40), (ax + side * 250, 10), (ax + side * 60, 8), (ax - side * 20, -60)], (), .5)
        o.append(B._flesh(hand, base="#0b0713", hi="#30244a", rim=VIO if side > 0 else None, sw=2.4, shade=(-10, -10), spec_op=.3, oil=False))
        for k in range(4):
            fx = ax + side * (80 + k * 62)
            o.append(B.P(f"M {fx},-120 C {fx + side * 6},-80 {fx + side * 10},-40 {fx + side * 8},4", stroke="#05030a", sw=3, op=.7))
    # torn drapes of the mantle, front and back layers, ragged bottoms
    dp = ("#4a3a78", "#120c20", "#05030a")
    for i, (x0, w, y0, ln, sd) in enumerate(((-620, 190, -1280, 1000, 31), (-400, 170, -1480, 1260, 32), (-190, 210, -1640, 1480, 33), (60, 190, -1640, 1500, 34),
                                             (260, 180, -1480, 1280, 35), (430, 190, -1260, 1020, 36))):
        o.append(B.G(_banner(x0, y0, w, ln, sd, (-1) ** i * 18, dp, False), 0, 0, 1) if False else _banner(x0, y0, w, ln, sd, (-1) ** i * 18, dp, False))
    # neck: hunched down into the shoulders, dark skull behind the mask
    o.append(B.E(0, -1990, 440, 440, "#0a0610", stroke=INK, sw=3))
    o.append(B._clipg(_p([(-440, -2430), (440, -2430), (440, -1700), (-440, -1700)], (), .5), B.E(-80, -2060, 420, 400, "#2a1e44", op=.3, flt="blur14")))
    o.append(B.E(0, -2000, 620, 640, VIO, op=.1, flt="blur30"))
    # the mask, huge, with dozens of eye-slits
    o.append(_capsize_mask(0, -1990, 10))
    # hanging threads of glow from the slits, and still, level dust
    o.append(particles(-800, -2500, 1600, 800, n=22, color="#c9a5ff", rmax=3, seed=19, op=.55))
    return "".join(o)


def capsize(s=1):
    """Capsize: a mountain-sized malformed Hush. Origin at the feet (centre); ~2600 tall at s=1; x within about +-1000."""
    return G(_capsize_raw(), 0, 0, s)
