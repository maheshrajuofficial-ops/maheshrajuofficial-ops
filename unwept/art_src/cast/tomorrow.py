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


def _rot(pts, deg, about=(0, 0)):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    return [(about[0] + (x - about[0]) * ca - (y - about[1]) * sa, about[1] + (x - about[0]) * sa + (y - about[1]) * ca) for x, y in pts]


def _dent(x, y, r, rot=0):
    """A dent in plate: a dark pocket with a lit lip on the lower edge."""
    return B.G(B.E(0, 0, r, r * .62, "#05030a", op=.55) + B.P(f"M {-r:.1f},{r * .1:.1f} Q 0,{r * .75:.1f} {r:.1f},{r * .1:.1f}", stroke="#c8c2e0", sw=1.4, op=.55)
               + B.P(f"M {-r:.1f},{-r * .1:.1f} Q 0,{-r * .7:.1f} {r:.1f},{-r * .1:.1f}", stroke="#05030a", sw=1.6, op=.7), x, y, 1, rot=rot)


def _leg(side, base, hi, gothic):
    """The viewer-left leg is old bronze, broad and flared; the viewer-right leg is newer, narrower, with a fused grey thigh plate
    from a third century. Different widths and positions give an asymmetric stance."""
    k, X = (1.26, -104) if side < 0 else (.9, 74)
    extra = []
    if side < 0:     # strapped shin guard (grey), a dented greave and a hanging mail apron
        extra.append(_plate(_rot([(-46, -150), (48, -176), (44, -246), (-50, -224)], 4), MID, MID_HI, corners=(0, 1, 2, 3), tension=.5)[0])
        extra.append(_rivets([(-34, -170), (36, -196), (-36, -218), (34, -232)], 3))
        extra.append(_dent(-12, -290, 14, 20) + _dent(22, -120, 9, -10))
        mail = _p([(-60, -540), (60, -540), (56, -430), (30, -404), (0, -420), (-30, -396), (-56, -426)], (0, 1), .4)
        extra.append(B.P(mail, "#2a2e3c", stroke=INK, sw=1.8) + B._clipg(mail, "".join(B.P(f"M -70,{y} l 140,0", stroke="#7a84a0", sw=1.1, op=.5) for y in range(-534, -400, 9)) + "".join(B.P(f"M {x},-540 l 0,140", stroke="#05030a", sw=1.2, op=.5) for x in range(-60, 61, 14))))
    else:
        extra.append(_plate(_rot([(-66, -520), (64, -560), (84, -470), (60, -424), (-60, -436)], -3), MID, MID_HI, corners=(0, 1, 2, 3, 4), tension=.5)[0])
        extra.append(_rivets([(-46, -500), (52, -520), (60, -460), (-40, -452)], 3.2) + _fuse([(-62, -432), (0, -424), (60, -428)], 1.6))
        extra.append(_dent(20, -300, 12, -15) + _dent(-18, -190, 8, 10) + _dent(10, -470, 10, 5))
    return B.G(_leg_raw(side, base, hi, gothic) + "".join(extra), X, 0, 1, sx=k)


def _leg_raw(side, base, hi, gothic):
    x = 0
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
    """Skirt of overlapping lames from three centuries: uneven lengths (the viewer-left side hangs far lower), one lame fused to the thigh plate."""
    o = []
    rows = [(-580, 200, MID, MID_HI), (-622, 190, OLD, OLD_HI), (-664, 176, NEW, NEW_HI)]
    for y, w, b, h in rows:
        pts = [(-w - 18, y - 46), (w, y - 46), (w + 14, y), (w * .5, y + 24), (0, y + 30), (-w * .5, y + 56), (-w - 22, y + 50)]
        p, d = _plate(pts, b, h, corners=(0, 1, 2, 6), tension=.5)
        o.append(p)
        o.append(_rivets([(-w + 26, y - 20), (w - 26, y - 20), (0, y - 20)], 3))
    # long tassets hanging on the viewer-left only, from a different century, plus a short flared one on the right
    for k, (x, ln, b, h) in enumerate(((-176, 150, OLD, OLD_HI), (-122, 190, MID, MID_HI), (-68, 120, OLD, OLD_HI))):
        pts = [(x - 32, -560), (x + 32, -560), (x + 36, -560 + ln * .6), (x + 10, -560 + ln), (x - 30, -560 + ln * .9)]
        p, d = _plate(_rot(pts, 3 - k * 3, (x, -560)), b, h, corners=(0, 1, 3), tension=.5)
        o.append(p + _rivets([(x, -540)], 3))
    pts = [(120, -566), (186, -566), (210, -520), (190, -470), (130, -490)]
    o.append(_plate(pts, NEW, NEW_HI, corners=(0, 1, 2, 3, 4), tension=.5)[0] + _dent(164, -520, 10, -20))
    return "".join(o)


def _body_extras():
    """Volume over the torso: a barrel belly-plate, a riveted disc from another century on the viewer-right chest, scale lames and dents."""
    o = []
    belly = [(-138, -736), (138, -736), (150, -700), (134, -664), (-134, -664), (-150, -700)]
    p, d = _plate(belly, MID, MID_HI, corners=(0, 1, 3, 4), tension=.5)
    o.append(p + "".join(B.P(f"M {x},-732 Q {x * 1.04:.0f},-700 {x * 1.02:.0f},-668", stroke="#05030a", sw=2, op=.5) for x in (-100, -50, 0, 50, 100)) + _dent(-70, -704, 16, 8) + _dent(90, -690, 10, -14))
    o.append(B.G(_plate(_rot([(-50, -20), (50, -14), (48, 40), (-46, 44)], -6), OLD, OLD_HI, corners=(0, 1, 2, 3), tension=.5)[0] + _rivets([(-34, -2), (34, 0), (30, 28), (-32, 30)], 3), -70, -770))
    disc = B.C(96, -866, 48, "#1c1b26", stroke=INK, sw=2.4)
    o.append(B.C(96, -866, 48, "#2c3042", stroke=INK, sw=2.6) + B.C(96, -866, 40, "none", stroke=MID_HI, sw=1.4, op=.6) + B.C(96, -866, 12, "#0a0812", stroke=INK, sw=1.6)
             + _rivets([(96 + 36 * math.cos(a), -866 + 36 * math.sin(a)) for a in [k * math.tau / 7 for k in range(7)]], 2.6) + _fuse([(60, -846), (74, -868), (66, -890)], 1.4))
    o.append(_dent(-90, -880, 13, 15) + _dent(40, -790, 9, -20) + _dent(-30, -900, 8, 5))
    return "".join(o)


def _rags():
    """Banner rags knotted at the belt: three torn strips of Vigil green, the long one on the viewer-left."""
    return (_banner(-224, -640, 48, 360, 11, -10, None, False) + _banner(-56, -610, 40, 250, 13, 3, None, False) + _banner(156, -620, 44, 210, 12, 12, None, False))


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
FIST = (220, -482)           # centre of the viewer-right gauntlet (see _arm)
TIP = (540, -10)             # the broken tip, on the ground


def _sword_frame():
    ux, uy = TIP[0] - FIST[0], TIP[1] - FIST[1]
    ln = math.hypot(ux, uy)
    u = (ux / ln, uy / ln)
    guard = (FIST[0] + u[0] * 62, FIST[1] + u[1] * 62)
    ang = math.degrees(math.atan2(u[1], u[0])) - 90
    return u, guard, ang, math.hypot(TIP[0] - guard[0], TIP[1] - guard[1])


def _homeward_blade():
    """Colossal greatsword Homeward, blade and guard (drawn BEHIND the arm): a slab two fists wide and longer than his leg, edges
    chipped, a fuller down the middle and the tip snapped off on a diagonal break; dragged point-down."""
    u, (bx, by), ang, L = _sword_frame()
    g = []
    K = 2.5
    blade = _p([(-40 * K, 0), (40 * K, 0), (46 * K, 140), (44 * K, L - 120), (38 * K, L - 56), (14 * K, L - 96), (4 * K, L - 40), (-6 * K, L - 74), (-24 * K, L - 4), (-42 * K, L - 70), (-46 * K, 160)],
               (0, 1, 4, 5, 6, 7, 8, 9), .5)
    g.append(B._plate(blade, "#2c3040", "#8a94b0", rim=VIO, rw=3.6, sw=2.6))
    g.append(B.P(f"M 0,18 L 0,{L - 130:.0f}", stroke="#05030a", sw=22, op=.55))
    g.append(B.P(f"M -5,18 L -5,{L - 130:.0f}", stroke="#c8cee6", sw=2, op=.5) + B.P(f"M 9,40 L 9,{L - 150:.0f}", stroke=VIO, sw=1.4, op=.5))
    # chips and notches along both edges
    g.append(B.P("M 104,100 l -16,9 l 16,10 M 108,230 l -15,8 l 15,10 M 110,350 l -14,8 l 14,9 M -106,170 l 15,8 l -15,10 M -108,300 l 15,7 l -15,9 M -104,420 l 14,8 l -14,8", stroke=INK, sw=3.2))
    g.append(_fuse([(-70, 300), (-30, 308), (14, 298), (52, 310), (80, 330)], 1.3, .8))
    g.append(B._glint(-70, 90, 150, -86, 3.2, .6) + B._glint(60, 220, 100, -84, 2.4, .4))
    g.append(_scratches(0, 200, 6, 21, 70, op=.5))
    # crossguard: a heavy bar with down-curved quillons, one of them bent
    g.append(B._plate(_p([(-176, -18), (176, -18), (190, 10), (120, 30), (-120, 30), (-186, 8)], (0, 1, 2, 5), .45), IRON, IRON_HI, rim=VIO, sw=2.6))
    g.append(_rivets([(-130, 6), (130, 6), (0, 6)], 3.6))
    return f'<g transform="translate({bx:.1f},{by:.1f}) rotate({ang:.2f})">{"".join(g)}</g>'


def _homeward_grip():
    """The leather-wrapped grip and pommel (drawn OVER the forearm so the sword hangs across his arm) and the fingers of the
    viewer-right gauntlet curled around the grip."""
    u, (bx, by), ang, L = _sword_frame()
    g = []
    g.append(B._plate(_p([(-17, -8), (17, -8), (17, -250), (-17, -250)], (0, 1, 2, 3), .3), "#2a1c18", "#6a4a3a", rim=VIO, rw=2.4, sw=2.2))
    g.append("".join(B.P(f"M -17,{y} L 17,{y + 10}", stroke="#05030a", sw=2.2, op=.75) for y in range(-236, -20, 18)))
    g.append(B._plate(_p([(-32, -250), (32, -250), (28, -290), (0, -306), (-28, -290)], (0, 1), .5), IRON, IRON_HI, rim=VIO, sw=2.4))
    g.append(B.C(0, -276, 8, "#0a0812", stroke=INK, sw=1.4))
    o = [f'<g transform="translate({bx:.1f},{by:.1f}) rotate({ang:.2f})">{"".join(g)}</g>']
    # fingers: four curled plates across the grip, over the fist
    fg = []
    for k in range(4):
        cx, cy = FIST[0] + u[0] * (-18 + k * 18), FIST[1] + u[1] * (-18 + k * 18)
        pts = [(-34, -9), (34, -9), (38, 0), (30, 9), (-34, 9), (-38, 0)]
        fg.append(B.G(_plate(pts, mix_hi(NEW, .05 + k * .02), NEW_HI, corners=(0, 1, 3, 4), tension=.5, sw=1.8)[0], cx - 4, cy, 1, rot=ang))
    # thumb across the top
    tx, ty = FIST[0] - u[0] * 34 - 8, FIST[1] - u[1] * 34
    fg.append(B.G(_plate([(-18, -10), (18, -12), (24, 2), (10, 12), (-20, 8)], mix_hi(NEW, .08), NEW_HI, corners=(0, 1, 3), tension=.5, sw=1.8)[0], tx, ty, 1, rot=ang + 20))
    o.append("".join(fg))
    return "".join(o)


def _ground_groove():
    x0 = TIP[0] - 4
    o = B.P(f"M {x0},-6 C {x0 + 40},0 {x0 + 110},8 {x0 + 240},4", stroke="#05030a", sw=18, op=.7) + B.P(f"M {x0},-10 C {x0 + 40},-5 {x0 + 110},3 {x0 + 240},-1", stroke="#4a4066", sw=2.4, op=.5)
    o += B.P(f"M {x0 + 20},-14 L {x0 + 32},-32 L {x0 + 48},-10 M {x0 + 90},-8 L {x0 + 100},-26 L {x0 + 118},-6 M {x0 + 170},-4 L {x0 + 178},-20 L {x0 + 196},-2", "#2a2438", stroke=INK, sw=1.6)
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
    o.append(_homeward_blade())
    o.append(_leg(-1, OLD, OLD_HI, True) + _leg(1, NEW, NEW_HI, False))
    o.append(_rags())
    o.append(_fauld())
    o.append(_arm(-1) + _torso(close) + _body_extras())
    o.append(_gorget())
    o.append(_pauldron(-1, close) + _pauldron(1, close) + _helm_trophy())
    o.append(_arm(1) + _homeward_grip() + _hip_gauntlet())
    o.append(G(_lantern(close), 0, -1146))
    # violet spill from the lantern onto the shoulders and gorget
    o.append(B.E(0, -960, 190, 70, VIO, op=.22, flt="blur30"))
    o.append(particles(-120, -1420, 240, 260, n=14, color="#c9a5ff", rmax=2.4, seed=16, op=.7))
    return "".join(o)


def tomorrow(s=1):
    """Tomorrow, the First Unwept. Origin at the feet (centre); ~1300 tall at s=1."""
    return G(_tomorrow_raw(False) + FA(-62, -1392, 124, 248), 0, 0, s)


def tomorrow_bust():
    """Close-up: origin at the lantern's centre; use vb '-330 -280 660 600'."""
    raw = _tomorrow_raw(True)
    return G(f'<g>{B._clipg("M -600,-1500 H 600 V -640 H -600 Z", raw)}</g>' + FA(-62, -1392, 124, 248), 0, 1146, 1)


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
    """The mask: beasts.hush_mask's black lantern-glass and glow language, cracked down the centre, slewed a little off true and covered in eye-slits."""
    mk = B.hush_mask(0, 0, 1, glow=True, crack=True)
    dark, core = _eye_slits(11)
    outline_d = "M 0,-47 C 19,-47 32,-33 32,-8 C 32,17 22,40 0,63 C -22,40 -32,17 -32,-8 C -32,-33 -19,-47 0,-47 Z"
    sl = (B._clipg(outline_d, B.P(dark, "#160828", stroke=INK, sw=.5) + B.P(core, stroke=VIO, sw=1.5, flt="glow") + B.P(core, stroke="#ffffff", sw=.5, op=.9)))
    # a split that has slid: the right half sits a little lower, with a dark gap in the crack
    gap = B.P("M -1,-47 L -4,-33 L 2,-24 L -2,-8 L 3,6 L -2,22 L 2,38 L -1,52 L 0,63", stroke="#05030a", sw=2.6, op=.9) + B.P("M -1,-47 L -4,-33 L 2,-24 L -2,-8 L 3,6 L -2,22 L 2,38 L -1,52 L 0,63", stroke="#f4ecff", sw=.6, flt="glow")
    return G(mk + sl + gap, cx, cy, sc, rot=-3)



def _torn(x0, w, y0, ln, seed, lean=0.0, pal=("#4a3a78", "#120c20", "#05030a")):
    """One torn mass of mantle: a wide slab with ragged sides, a few deep tears and a bottom edge of uneven tongues (not a comb of
    equal spikes), cut by dark folds and trailed by a couple of long thin shreds."""
    rnd = random.Random(seed)
    xr = x0 + w
    pts = [(x0, y0), (xr, y0 - 8)]
    for f in (.3, .62, .86):
        pts.append((xr + lean * f * .5 + rnd.uniform(-.12, .12) * w, y0 + ln * f * rnd.uniform(.85, 1.0)))
    nb = rnd.randint(5, 7)
    depths = [rnd.choice((.5, .62, .78, .92, 1.0)) for _ in range(nb)]
    for i in range(nb):
        t = 1 - i / (nb - 1)
        x = x0 + w * t + lean * .55 + rnd.uniform(-.1, .1) * w
        y = y0 + ln * depths[i] * (1 - .08 * (i % 2))
        if i % 3 == 1:                      # a tear: a deep V notch between two tongues
            pts.append((x + w * .05, y - ln * .22))
        pts.append((x, y))
    for f in (.84, .56, .28):
        pts.append((x0 + lean * f * .5 + rnd.uniform(-.1, .1) * w, y0 + ln * f * rnd.uniform(.85, 1.0)))
    d = _p(pts, tuple(range(2, len(pts))), .35)
    fill, gd = B._lg([(0, pal[0], 1), (.35, pal[1], 1), (1, pal[2], 1)])
    pid, df = B._ref(d)
    o = gd + df + B._u(pid, fill)
    inner = ""
    for k in range(3):                      # deep folds that follow the hang of the cloth
        fx = x0 + w * rnd.uniform(.15, .85)
        inner += B.P(f"M {fx:.1f},{y0:.1f} C {fx + rnd.uniform(-20, 20):.1f},{y0 + ln * .3:.1f} {fx + rnd.uniform(-34, 34):.1f},{y0 + ln * .6:.1f} {fx + lean * .5 + rnd.uniform(-20, 20):.1f},{y0 + ln * rnd.uniform(.7, 1.0):.1f}",
                     stroke="#030208", sw=rnd.uniform(14, 34), op=.5)
        inner += B.P(f"M {fx - 12:.1f},{y0:.1f} C {fx - 8:.1f},{y0 + ln * .3:.1f} {fx - 18:.1f},{y0 + ln * .6:.1f} {fx - 10:.1f},{y0 + ln * .8:.1f}", stroke="#6a5aa0", sw=2.4, op=.3)
    inner += B.E(x0 + w * rnd.uniform(.3, .7), y0 + ln * rnd.uniform(.35, .6), rnd.uniform(12, 24), rnd.uniform(24, 50), "#030208", op=.7)   # a hole
    o += B._clipg(d, inner, ref=pid)
    o += B._clipg(d, B._cres(d, -4, 0, VIO, op=.5, flt="glow", ref=pid), ref=pid)
    o += B._u(pid, stroke=INK, sw=2.4)
    for k in range(2):                      # long shreds hanging from the lowest tongues
        i = max(range(nb), key=lambda j: depths[j] - .01 * j * k)
        bx = x0 + w * (1 - i / (nb - 1)) + lean * .55
        by = y0 + ln * depths[i]
        o += B.P(B._strand((bx, by - 6), (bx + rnd.uniform(-24, 24), by + 60), (bx + rnd.uniform(-30, 30), by + 130), (bx + rnd.uniform(-40, 40), by + 210), 11 - 3 * k, 1, 12), pal[1], stroke=INK, sw=1.2, op=.95)
    return o


def _long_arm(side, reach=1.0, seed=41):
    """A long jointed limb: heavy shoulder, a high elbow, a forearm that angles out and down, and a hand with five long fingers that
    drag on the ground. Same flesh recipe as the body."""
    rnd = random.Random(seed)
    S = (side * 690, -1180)
    E_ = (side * (830 + 40 * reach), -640)
    Wr = (side * (900 + 70 * reach), -150)
    up = B._bz(S, (S[0] + side * 90, S[1] + 160), (E_[0] + side * 30, E_[1] - 160), E_, 14)
    fo = B._bz(E_, (E_[0] + side * 20, E_[1] + 160), (Wr[0] - side * 10, Wr[1] - 170), Wr, 14)
    o = []
    o.append(B._flesh(B._ribbon(up, [250 - 110 * (i / 13) + 40 * math.sin(math.pi * i / 13) for i in range(14)]), base="#0f0a18", hi="#40325e", rim=VIO if side > 0 else None, top_rim=False, sw=2.6, shade=(-14, -12), spec_op=.35, oil=False))
    o.append(B._flesh(B._ribbon(fo, [124 - 54 * (i / 13) + 26 * math.sin(math.pi * i / 13) for i in range(14)]), base="#0f0a18", hi="#40325e", rim=VIO if side > 0 else None, top_rim=False, sw=2.6, shade=(-12, -10), spec_op=.35, oil=False))
    o.append(B.E(E_[0], E_[1], 74, 70, "#0d0814", stroke=INK, sw=2.4))      # elbow knuckle
    # palm on the ground and five long fingers trailing outward
    palm = _p([(Wr[0] - side * 48, Wr[1] - 20), (Wr[0] + side * 60, Wr[1] - 6), (Wr[0] + side * 78, Wr[1] + 70), (Wr[0] - side * 36, Wr[1] + 120), (Wr[0] - side * 64, Wr[1] + 60)], (), .5)
    o.append(B._flesh(palm, base="#0b0713", hi="#30244a", rim=VIO if side > 0 else None, sw=2.4, shade=(-10, -10), spec_op=.3, oil=False))
    for k in range(5):
        y0_ = Wr[1] + 10 + k * 22
        x0_ = Wr[0] + side * 40
        xe = x0_ + side * rnd.uniform(130, 200) * reach
        ye = 4 - k * 1.5
        f = B._strand((x0_, y0_), (x0_ + side * 60, y0_ + rnd.uniform(-10, 10)), (xe - side * 50, ye - rnd.uniform(10, 40)), (xe, ye), 30 - k * 2, 5, 12)
        o.append(B.P(f, "#0b0713", stroke=INK, sw=2.2) + B.P(f, "none", stroke="#3a2c5a", sw=1.0, op=.4))
    o.append(B.E(Wr[0] + side * 40, 6, 190, 16, "#000000", op=.4, flt="blur6"))
    return "".join(o)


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
    # arms: two long limbs, jointed and hanging far past the body, forearms and long-fingered hands dragging along the ground
    o.append(_long_arm(-1, 1.0, 41))
    o.append(_long_arm(1, .86, 43))
    # torn drapes of the mantle: irregular masses of different lengths and widths, overlapping, some with long dangling shreds
    for x0, w, y0, ln, sd, lean in ((-700, 230, -1250, 980, 31, -30), (-520, 150, -1420, 1180, 32, -16), (-340, 260, -1620, 1330, 33, 10), (-60, 170, -1650, 1500, 34, -6),
                                    (80, 240, -1620, 1220, 35, 20), (300, 190, -1500, 1380, 36, 8), (470, 250, -1290, 960, 37, 26)):
        o.append(_torn(x0, w, y0, ln, sd, lean))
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
    return G(_capsize_raw() + FA(-232, -2652, 464, 604), 0, 0, s)
