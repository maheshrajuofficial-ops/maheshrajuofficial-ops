"""Jonah Reed (11): the boy who holds perfectly still so his little sister doesn't fall apart.

Look: black hair (rain-plastered when wet), his mother's warm brown eyes and the same deadpan he will have at 24,
a black suit a size too large (sleeves reach the knuckles), a white shirt with a collar that gapes round his thin neck
and a slightly crooked black tie.
Signature default expression: blank, lips pressed, eyes holding everything in (a faint pink rim under the lids).
Figure: standing very straight, one hand held a little out and down for Lily's, the other a small fist.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#efd9c8"
HAIR, HAIR_HI = "#121217", "#4a4e68"
IRIS = "#6b4a36"
BROW = "#17151b"
SUIT, SUIT_IN = "#16161c", "#0b0b10"
SHIRT = "#e8e8ee"
TIE = "#1b1b23"
SHOE = "#15151a"

PROFILE = dict(name="Jonah Reed (11)", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, suit=SUIT, shirt=SHIRT),
               notes="Default = lips pressed, soft flat brows, eyes holding it in. Tie is a little crooked. "
                     "Figure: viewer-right hand held out and down for Lily, viewer-left a small fist.")

FACE_ARCH["jonah11"] = dict(pts=[(0, -78), (33.5, -72), (48.5, -53), (51.5, -26), (51, -1), (49, 18), (43.5, 37), (32.5, 52.5),
                                 (17, 63), (0, 67.5)], eye_y=9, ix=9.5, brow=-8, nose=37, mouth=51.5,
                            ear=(50, -2, 30), neck=16.5, cheek=(47.5, 24), jaw=(33, 52))
FACE = dict(arch="jonah11", width=1.0, jaw=1.0, length=1.0)
# adult Jonah's sleepy almond eye, softened and rounded for a child
EYE = dict(w=29, hu=13.6, hl=8.8, slant=.5, r=12.8, lid=.09, lash=3.4, crease=4.4, flick=4.4, lashes=2)


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    kw.setdefault("exp", .7)
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


# ------------------------------------------------------------------ hair
def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = spline([(-50, 26), (-58, 0), (-61, -42), (-53, -82), (-30, -104), (0, -110), (30, -104), (53, -82),
                        (61, -42), (58, 0), (50, 26), (34, 16), (0, 8), (-34, 16)], closed=True)
    H["nape"] = [_cl((-44, 4), (-56, 40), 24, .08, -.1, wet=W), _cl((44, 4), (56, 40), 24, .08, -.1, wet=W)]
    H["front"] = spline([(-58, -20), (-62, -52), (-53, -82), (-30, -104), (0, -110), (30, -104), (53, -82), (62, -52),
                         (58, -20), (45, -44), (0, -54), (-45, -44)], closed=True)
    if W:   # rain-plastered: flatter, heavy clumps lying over the skull
        H["top"] = [_cl((-14, -100), (-52, -70), 30, .2, .08, wet=W, belly=.5), _cl((10, -102), (56, -72), 30, .2, .08, wet=W, belly=.5),
                    _cl((-40, -86), (-66, -46), 22, .2, .1, wet=W), _cl((42, -86), (67, -46), 22, .2, .1, wet=W)]
        H["tuft"] = [_cl((14, -102), (30, -118), 14, -.2, .4, wet=W)]
    else:
        H["top"] = [_cl((-8, -94), (-52, -62), 30, .16, .1, wet=W, belly=.5), _cl((10, -94), (56, -60), 30, .16, .1, wet=W, belly=.5),
                    _cl((-40, -80), (-67, -44), 23, .2, .14, wet=W, belly=.5), _cl((41, -81), (68, -45), 23, .2, .14, wet=W, belly=.5)]
        H["tuft"] = [_cl((4, -102), (22, -128), 14, -.3, .6, wet=W, belly=.5)]
    H["bangs"] = [_cl((-37, -64), (-53, -9), 23, .1, .05, wet=W), _cl((-22, -70), (-35, -14), 22, .07, .1, wet=W),
                  _cl((-8, -72), (-14, -2), 20, .03, .1, wet=W), _cl((6, -72), (14, -12), 21, .03, .08, wet=W),
                  _cl((20, -70), (35, -4), 21, .08, .0, wet=W), _cl((35, -64), (51, -12), 22, .1, .0, wet=W)]
    H["side"] = [_cl((-51, -50), (-57, 12), 18, .06, -.1, wet=W, belly=.4), _cl((52, -50), (58, 12), 18, .06, -.1, wet=W, belly=.4)]
    H["loose"] = [_cl((-28, -48), (-32, -2), 4.2, .06, -.1, wet=W), _cl((40, -50), (44, 0), 4, .06, .1, wet=W),
                  _cl((-60, -6), (-70, 22), 6, .1, -.3, wet=W)]
    H["flow"] = (2, -112)
    return H


def _hair_back(Hh, hr, L, X, occl=()):
    back = mix(hr["s"], hr["o"], .55)
    ln = mix(LINE, hr["o"], .3)
    allp = [Hh["dome"]] + [c.d for c in Hh["nape"]]
    o = [outline(allp, 1.5), P(Hh["dome"], back),
         hair_layer(Hh["nape"], mix(hr["b"], hr["s"], .6), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1), line=ln),
         rim_light(allp, L, occl=occl, op=.8, half=10)]
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["top"] + Hh["tuft"] + Hh["side"] + Hh["bangs"]
    allc = pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in pieces]
    ln = mix(LINE, hr["o"], .3)
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.15), P(Hh["front"], hr["b"])]
    o.append(hair_layer(Hh["top"] + Hh["tuft"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4.5), span=(.4, 1), line=ln))
    o.append(hair_layer(Hh["side"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3.5, 4.5), span=(.2, 1), line=ln))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 3.5), span=(.3, 1), line=ln))
    o.append(hair_layer(Hh["loose"], hr["b"], .8, 0, span=(.1, 1)))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .5), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>"
             + R(-90, -140, 180, 210, f"url(#{gid})"))
    ring = angel_ring(0, -36, 54, 50, 204, 336, 17, 16, 4.0, mix(hr["b"], hr["ring"], .7), flow=Hh["flow"], seed=7, op=.9, jag=.6)
    ring += angel_ring(-14, -36, 46, 48, 216, 296, 6, 9, 2.0, light(hr["ring"], .3), flow=Hh["flow"], seed=4, op=.75, band=False)
    o.append(clip_to(mass, shade + ring))
    for c in Hh["side"] + Hh["bangs"]:
        o.append(clump_strands(c, hr["strand"], (-.25,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["side"] + Hh["top"], light(hr["h"], .5), seed=5, op=.85))
        o.append(wet_tips(Hh["bangs"] + Hh["side"], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ face
def _rain_skin(F, seed=4):
    """Rain on the face without tear-like tracks: beads on the cheeks, nose, chin and a wet sheen along the jaw."""
    rnd = random.Random(seed)
    o = [tline([(-47, 30), (-45, 42), (-41, 52)], 1.5, "#eef4ff", op=.5), tline([(46, 28), (44, 41), (40, 51)], 1.4, "#eef4ff", op=.45),
         tline([(-8, 60), (-7.6, 66)], 1.2, "#eef4ff", op=.55), E(-2.5, F["nose"] - 8, 2.4, 1.4, "#ffffff", op=.5, flt="blur2")]
    for (x, y) in ((-39, 36), (38, 42), (-30, 50), (27, 29), (8, 60), (-44, 12), (45, 10)):
        o.append(droplet(x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), rnd.uniform(1.3, 2.2)))
    return "".join(o)


def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .32, .32, .3, .65),
             crescent(fd, (9, 2), sk["s"], .8)]
    for s in (-1, 1):
        inner.append(E(s * (F["ix"] + 16), F["eye_y"] - 13, 16, 5, sk["s"], op=.2 if s < 0 else .34, flt="blur2"))
    inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 8} H -80 Z",
                         hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["o"], (2.5, 6), .55)))
    for s in (-1, 1):
        inner.append(E(s * 31, F["eye_y"] + 23, 14, 8, "#f08a7c", op=.3, flt="blur6"))
        # holding it in: a faint pink rim under each eye
        inner.append(E(s * (F["ix"] + 14), F["eye_y"] + 12, 15, 4.4, "#e98a86", op=.32, flt="blur2"))
    inner.append(E(1, F["nose"] + 1, 5, 3.2, "#f08a7c", op=.24, flt="blur2"))
    # the chin tightens under the pressed lips
    inner.append(E(0, 63, 8, 3, sk["s"], op=.25, flt="blur2"))
    if X.get("blush"):
        inner.append(blush(F, sk, 1.0, 5))
    if X.get("wet"):
        inner.append(_rain_skin(F))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _pressed(F, sk, L, w=1.0):
    """Lips pressed together, corners tucked down a hair; a small shadow dimple under the lower lip."""
    my = F["mouth"]
    ln = mix(LINE, sk["o"], .25)
    o = [tline([(-9 * w, my - .4), (-4 * w, my + .9), (0, my + .8), (4.5 * w, my + .8), (9 * w, my - .2)], 2.0, ln),
         tline([(-9.8 * w, my - .8), (-10.4 * w, my + 1.4)], .9, ln, op=.7), tline([(9.6 * w, my - .6), (10.2 * w, my + 1.6)], .9, ln, op=.7),
         E(0, my + 5.4, 4.6 * w, 1.9, sk["s"], op=.55, flt="blur2"),
         tline([(-4 * w, my + 3.2), (0, my + 3.9), (4 * w, my + 3.2)], 1.6, mix(sk["blush"], sk["s"], .5), op=.4),
         tline([(-3.4, my + 9), (0, my + 9.8), (3.4, my + 9)], 2.0, sk["s"], op=.5)]
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), nose(F, sk, L, .62, bridge=False)]
    if X["mouth"] == "pressed":
        o.append(_pressed(F, sk, L))
    else:
        o.append(mouth(X["mouth"], F, sk, L, .9))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"] if X["mouth"] != "pressed" else "flat", F, .9, 1)
        o.append(sludge(cx - 1, cy + 1, 24, side=1))
    return "".join(o)


def _brows(F, X, Pm, L, over_hair):
    col = tint(BROW, L, .4)
    sh = brow_pair(F, Pm, X["brow"] or "soft", col, 2.7, .94, 9)
    return f'<g opacity=".45">{sh}</g>' if over_hair else sh


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
    if X.get("sweat"):
        o.append(sweat(-46, -8, .9))
    return "".join(o)


# ------------------------------------------------------------------ suit
def _drops(rnd_seed, spots, col="#e6efff"):
    rnd = random.Random(rnd_seed)
    o = []
    for (cx, cy, rx, ry, n) in spots:
        for _ in range(n):
            o.append(droplet(cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry), rnd.uniform(1.2, 2.2), col))
    return "".join(o)


def _jacket_half(nw, sw=116, sy=133, tr=92, bot=154, figure=False):
    """Right half of the jacket silhouette (shoulders sag past his own: too big). bust=True merges the arms."""
    half = [(nw + 1, tr - 10), (nw + 6, tr + 3), (sw * .42, tr + 22), (sw * .74, sy - 7), (sw * .93, sy + 2), (sw + 2, sy + 20)]
    if figure:
        half += [(sw - 20, 190), (sw - 26, 245), (sw - 24, 310), (sw - 20, 368), (sw - 18, 394)]
    else:
        half += [(sw + 6, sy + 48), (sw + (bot - sw) * .5, 205), (bot, 270)]
    return half


def _bust_shape(nw):
    half = _jacket_half(nw)
    bot = half[-1][0]
    full = [(-x, y) for x, y in half[::-1]] + half
    n = len(full)
    return spline(full + [(bot, 278), (-bot, 278)], closed=True, corners=(0, n - 1, n, n + 1))


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .4)])}</defs>" + R(-200, 170, 400, 110, f"url(#{gid})"))


def _suit_tones(L, X):
    jt = cloth_tones(SUIT, L, .16 if not X.get("wet") else .3)
    return jt


def _neck_layers(F, sk, L, X, nsvg, nd):
    """back = inside of the collars behind the neck; front = the oversized shirt collar leaves."""
    st = cloth_tones(SHIRT, L, .2)
    jt = cloth_tones(SUIT, L, .16)
    o = dict(neck=nsvg)
    back = [P(spline([(-44, 80), (-26, 66), (0, 62), (26, 66), (44, 80), (50, 108), (-50, 108)], closed=True), SUIT_IN, stroke=LINE, sw=1.7),
            # the shirt collar band stands up behind the neck, far too wide for it
            P(spline([(-34, 78), (-20, 68), (0, 65), (20, 68), (34, 78), (36, 100), (-36, 100)], closed=True), st["s"], stroke=LINE, sw=1.3)]
    o["back"] = "".join(back)
    f = []
    leaves = []
    for s_ in (-1, 1):
        pts = [(s_ * 5, 102), (s_ * 12, 86), (s_ * 22, 80), (s_ * 32, 94), (s_ * 38, 114), (s_ * 22, 108), (s_ * 10, 110)]
        d = spline(pts, closed=True, corners=(4,), tension=.8)
        leaves.append(d)
        f.append(P(d, st["b"], stroke=LINE, sw=1.7))
        f.append(clip_to(d, crescent(d, (5, 4) if s_ > 0 else (-2, 5), st["s"], .85) + tline([(s_ * 14, 84), (s_ * 28, 84), (s_ * 38, 96)], 1.4, st["h"], op=.6)
                         + tline([(s_ * 10, 98), (s_ * 22, 106), (s_ * 36, 108)], 3, st["o"], op=.5)))
        f.append(seam([(s_ * 12, 88), (s_ * 26, 82), (s_ * 37, 96)], light(st["b"], .2), .7, "2.4 2", .5))
    f.append(rim_light(leaves, L, occl=[nd], op=.7, half=0))
    # the crooked tie knot, tucked under the collar leaves
    tc = cloth_tones(TIE, L, .3)
    knot = spline([(-9, 100), (9, 98), (11, 118), (5, 126), (-7, 124), (-11, 116)], closed=True, corners=(0, 1, 3, 4), tension=.6)
    f_knot = [P(knot, tc["b"], stroke=LINE, sw=1.6), clip_to(knot, crescent(knot, (5, 3), tc["s"], .9) + tline([(-6, 106), (-1, 122)], 1.2, tc["h"], op=.6)
                                                       + tline([(-9, 111), (9, 112)], 1.0, tc["o"], op=.8))]
    f.append(G(G("".join(f_knot), 0, -112), 0, 112, rot=-9))
    o["front"] = "".join(f)
    return o


def _tie_blade(L, y0, y1, X):
    tc = cloth_tones(TIE, L, .3)
    d = spline([(-6, y0), (6, y0 - 1), (13, y0 + 36), (11, y1 - 12), (0, y1), (-12, y1 - 12), (-13, y0 + 34)], closed=True, corners=(0, 1, 4), tension=.7)
    o = [P(d, tc["b"], stroke=LINE, sw=1.6), clip_to(d, crescent(d, (6, 3), tc["s"], .9) + tline([(-3, y0 + 8), (-4, y1 - 16)], 2.4, tc["h"], op=.5)
                                              + tline([(8, y0 + 10), (8, y1 - 18)], 2.6, tc["o"], op=.6))]
    return G("".join(o), 0, 0, rot=-5, extra="") if False else "".join(o), d


def _bust_torso(F, sk, L, X):
    bd = _bust_shape(F["neck"])
    jt = _suit_tones(L, X)
    st = cloth_tones(SHIRT, L, .2)
    o = [outline(bd, 1.3), P(bd, jt["b"])]
    # shirt in the V of the jacket
    vee = spline([(-24, 90), (24, 90), (14, 168), (2, 236), (-2, 236), (-14, 168)], closed=True, corners=(0, 1, 3, 4), tension=.6)
    shirt = [P(vee, st["b"]), clip_to(vee, tline([(-18, 100), (-8, 180), (-2, 236)], 12, st["s"], op=.7) + tline([(14, 110), (8, 190)], 10, st["o"], op=.35)),
             tline([(0, 126), (0, 236)], 1.0, st["o"], op=.6)]
    blade, bd_ = _tie_blade(L, 118, 300, X)
    det = []
    for s_ in (-1, 1):
        lap = spline([(s_ * 24, 90), (s_ * 44, 104), (s_ * 56, 128), (s_ * 52, 160), (s_ * 40, 194), (s_ * 8, 236), (s_ * 1, 236), (s_ * 16, 168), (s_ * 22, 122)],
                     closed=True, corners=(0, 5, 6), tension=.7)
        det.append(P(lap, jt["b"], stroke=LINE, sw=1.7) + clip_to(lap, crescent(lap, (5, 4) if s_ > 0 else (-3, 5), jt["s"], .9) + tline([(s_ * 28, 100), (s_ * 44, 130), (s_ * 36, 180)], 3.6, jt["h"], op=.35)))
        det.append(seam([(s_ * 26, 96), (s_ * 46, 112), (s_ * 50, 150), (s_ * 36, 188)], light(jt["b"], .22), .7, "2.6 2", .6))
    det_front = (crescent(bd, (24, 6), jt["s"], .9)
                 + tline([(-98, 150), (-112, 215), (-118, 278)], 16, jt["s"], op=.8) + tline([(100, 150), (114, 215), (120, 278)], 18, jt["o"], op=.55)
                 # fabric dragged from the over-large shoulders
                 + fold_fan((-92, 140), 90 - 40, 4, 40, 28, jt["h"], 2.2, seed=2, op=.35) + fold_fan((94, 140), 90 + 40, 4, 40, 28, jt["h"], 2.2, seed=3, op=.3)
                 + fold((-60, 150), (-50, 230), 3, jt["s"], .1, .8) + fold((62, 154), (52, 232), 3, jt["o"], -.1, .6)
                 + fold((-44, 238), (-46, 280), 2.6, jt["s"], .05, .6))
    o.append(clip_to(bd, det_front + clip_to(vee, "".join(shirt)) + blade))
    o.append(clip_to(bd, "".join(det)))
    # breast pocket (viewer right) with a folded edge, one button below the V
    pk = spline([(46, 206), (80, 203), (80, 214), (46, 217)], closed=True, tension=.3)
    o.append(clip_to(bd, P(pk, jt["s"], stroke=LINE, sw=1.2) + tline([(46, 206), (80, 203)], 1.4, jt["h"], "even", op=.5)))
    o.append(clip_to(bd, E(0, 240, 5, 5, jt["h"], op=.5) + C(0, 240, 4.2, jt["b"], stroke=LINE, sw=1.1) + C(-1.2, 239, 1.1, light(jt["h"], .2), op=.8)))
    if X.get("wet"):
        o.append(clip_to(bd, _drops(3, [(-88, 150, 18, 20, 7), (92, 152, 18, 20, 7), (-110, 220, 10, 40, 5), (112, 224, 10, 40, 5)])
                         + tline([(-76, 136), (-90, 160)], 1.4, "#cfdcf8", op=.5) + tline([(82, 138), (96, 162)], 1.4, "#cfdcf8", op=.45)))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o)


# ------------------------------------------------------------------ head
def _expr(expr):
    """Signature default: pressed lips, soft flat brows, normal eyes held steady. Keys the caller passes win."""
    given = expr or {}
    X = norm_expr(expr, mouth="pressed", brow="soft")
    if given.get("brow") is None and ("brow" in given or any(given.get(k) for k in ("tears", "welling", "sweat"))):
        X["brow"] = "worried" if (given.get("tears") or given.get("welling")) else "soft"
    return X


def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(**FACE)
    Pm = eye_params("sleepy", **EYE)
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"], 34, 108, scm=2)
    ears = [ear(s_, F, sk, L, .86) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, X, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"], torso=_bust_torso(F, sk, L, X) if body else "")
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, E(-ex - 5, et + 4, 9, 8, "#ff8a86", op=.28, flt="blur2") + E(ex + 5, et + 4, 9, 8, "#ff8a86", op=.28, flt="blur2")))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_brows(F, X, Pm, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~67, hair top ~-110. body=True draws the oversized suit bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["neck"] + H["torso"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure (drawn in head-frame units, then scaled)
HS = 1.12          # head scale in the figure frame
HY = 138.0         # figure-frame y of the head origin (face centre)
GROUND = (965 - HY) / HS
HEM = 394


def _place(svg, rot=0.0, pivot=(0, 56)):
    t = f"translate(0,{HY}) scale({HS})"
    if rot:
        t += f" translate({pivot[0]},{pivot[1]}) rotate({rot}) translate({-pivot[0]},{-pivot[1]})"
    return f'<g transform="{t}">{svg}</g>'


def _ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _jacket_d(nw):
    half = _jacket_half(nw, figure=True)
    full = [(-x, y) for x, y in half[::-1]] + half
    n = len(full)
    hx = half[-1][0]
    hem = [(hx + 2, HEM + 8), (hx * .5, HEM + 12), (0, HEM + 11), (-hx * .5, HEM + 12), (-hx - 2, HEM + 8)]
    return spline(full + hem, closed=True, corners=(0, n - 1, n, n + len(hem) - 1, n + len(hem)))


def _sleeve(sh, el, wr, side, L, X, cuff_ext=22):
    """Oversized jacket sleeve: the cuff hangs over the hand to the knuckles."""
    jt = _suit_tones(L, X)
    t = vnorm(vsub(wr, el))
    end = vadd(wr, vmul(t, cuff_ext))
    out = [(0, 22), (.3, 27), (.8, 25), (1.0, 23.5), (1.3, 23.5), (1.8, 22), (2, 21.4)]
    inn = [(0, 22), (.3, 26), (.8, 23.5), (1.0, 22), (1.3, 22.5), (1.8, 21.4), (2, 20.8)]
    S = limb([sh, el, end], out, inn, side)
    d = S["d"]
    tt = S["tangent"](1.9)
    c = S["axis"](1.9)
    n = vperp(tt)
    cuff = [vadd(c, vmul(n, -23)), c, vadd(c, vmul(n, 23))]
    inner = [crescent(d, (8, 2), jt["s"], .95),
             fold_fan(el, _ang(sh, el) + 90 + side * 20, 4, 28, 30, jt["s"] if side < 0 else jt["o"], 2.2, seed=6 + side, op=.7),
             zfolds(S["axis"](1.15), S["axis"](1.9), 3, 16, jt["o"], 2.2, seed=3 + side, op=.7),
             fold(vadd(S["axis"](.3), (side * 4, 0)), vadd(S["axis"](.85), (side * 5, 3)), 2.2, jt["h"], .1, .35),
             tline([vadd(p, vmul(tt, -4.5)) for p in cuff], 1.1, jt["h"], "even", op=.6),
             tline([vadd(p, vmul(tt, -9)) for p in cuff], 1.0, jt["o"], "even", op=.9)]
    # follow the jacket's shoulder line so the arm drops out of it without a step
    reg = f"M 0,92 L {side * 20},92 L {side * 49},115 L {side * 108},135 L {side * 119},154 L {side * 420},154 L {side * 420},900 L 0,900 Z"
    body = P(d, jt["b"], stroke=LINE, sw=2.0) + clip_to(d, "".join(inner))
    body += clip_to(d, seam([(side * 101, 134), (side * 96, 160), (side * 91, 192)], light(jt["b"], .22), .8, "2.6 2", .6))
    return clip_to(reg, body), d


def _trouser(hip, kn, an, side, L, X):
    pt = _suit_tones(L, X)
    out = [(0, 33), (.4, 29), (1.0, 23.6), (1.3, 22.4), (1.7, 23.6), (1.9, 26.4), (2, 28)]
    inn = [(0, 37), (.4, 28), (1.0, 21.6), (1.3, 21), (1.7, 23), (1.9, 26), (2, 27.6)]
    A = limb([hip, kn, an], out, inn, side)
    d = A["d"]
    ax = A["axis"]
    det = [crescent(d, (10, 0), pt["s"], .9),
           tline([vadd(ax(.2), (side * -1, 0)), vadd(ax(1.0), (side * -1, 0)), vadd(ax(1.9), (side * -1, 0))], 2.0, pt["h"], "even", op=.5),  # pressed crease
           fold(vadd(ax(.1), (-side * 16, 0)), vadd(ax(.6), (-side * 9, 0)), 3, pt["s"], .1, .6),
           fold(vadd(kn, (-side * 12, -22)), vadd(kn, (side * 10, 8)), 2.6, pt["o"], .12, .7),
           zfolds(ax(1.5), ax(1.97), 4, 24, pt["o"], 2.6, seed=8 + side, op=.8),
           tline([vadd(ax(1.97), (-24, -6)), vadd(ax(1.97), (0, -3)), vadd(ax(1.97), (24, -6))], 1.0, pt["h"], "even", op=.5)]
    return P(d, pt["b"], stroke=LINE, sw=2.0) + clip_to(d, "".join(det)), d, A


def _shoe(x, y, side, s, L):
    base = shoe(x, y, side, "shoe", SHOE, s, L, sole="#08080b")
    tg = cloth_tones("#26262e", L, .6)
    ex = [tline([(8, 12), (16, 14), (22, 20)], 3.2, tg["h"], op=.6), tline([(10, 12.6), (14, 13.4)], 1.4, "#ffffff", op=.5)]
    return base + f'<g transform="translate({x:.1f},{y:.1f}) scale({side * s:.3f},{s:.3f})">{"".join(ex)}</g>'


def _body(L, X, sk):
    jt = _suit_tones(L, X)
    st = cloth_tones(SHIRT, L, .2)
    nw = 16.5
    o = []
    # --- legs: long trousers pooling over polished shoes, feet together, toes slightly out
    stance = {-1: dict(hip=(-30, 345), kn=(-29, 540), an=(-27, 690)), 1: dict(hip=(30, 345), kn=(29, 540), an=(27, 690))}
    legs = []
    sh_svg = []
    for side in (-1, 1):
        st_ = stance[side]
        sh_svg.append(_shoe(st_["an"][0] + side * 2, GROUND - 36 * 1.3, side, 1.3, L))
    o.append("".join(sh_svg))
    for side in (-1, 1):
        st_ = stance[side]
        svg, d, A = _trouser(st_["hip"], st_["kn"], st_["an"], side, L, X)
        o.append(svg)
        legs.append(d)
    o.append(rim_light(legs, L, op=.85, up=.2, half=0))
    # --- jacket
    jd = _jacket_d(nw)
    tor = [outline(jd, 1.3), P(jd, jt["b"])]
    vee = spline([(-24, 90), (24, 90), (13, 168), (2, 236), (-2, 236), (-13, 168)], closed=True, corners=(0, 1, 3, 4), tension=.6)
    blade, _ = _tie_blade(L, 118, 300, X)
    det = [crescent(jd, (24, 5), jt["s"], .95), soft_light(jd, L, (-130, 120, 260, 300), .12, .3, .1, .6)]
    det += [P(vee, st["b"]), clip_to(vee, tline([(-18, 100), (-8, 180), (-2, 236)], 12, st["s"], op=.7) + tline([(14, 110), (8, 190)], 10, st["o"], op=.35)), blade]
    for s_ in (-1, 1):
        lap = spline([(s_ * 24, 90), (s_ * 44, 104), (s_ * 56, 128), (s_ * 52, 160), (s_ * 40, 194), (s_ * 8, 236), (s_ * 1, 236), (s_ * 16, 168), (s_ * 22, 122)],
                     closed=True, corners=(0, 5, 6), tension=.7)
        det.append(P(lap, jt["b"], stroke=LINE, sw=1.7) + clip_to(lap, crescent(lap, (5, 4) if s_ > 0 else (-3, 5), jt["s"], .9) + tline([(s_ * 28, 100), (s_ * 44, 130), (s_ * 36, 180)], 3.6, jt["h"], op=.35)))
        det.append(seam([(s_ * 26, 96), (s_ * 46, 112), (s_ * 50, 150), (s_ * 36, 188)], light(jt["b"], .22), .7, "2.6 2", .6))
        # the jacket front below the button hangs open and straight
        e = [(s_ * 2, 236), (s_ * 12, 290), (s_ * 16, 350), (s_ * 17, HEM + 8)]
        det.append(tline(e, 1.8, LINE, "even"))
        det.append(fold((s_ * 52, 250), (s_ * 58, 330), 3.4, jt["s"] if s_ < 0 else jt["o"], s_ * .05, .6))
        det.append(fold((s_ * 82, 190), (s_ * 90, 290), 3.0, jt["s"] if s_ < 0 else jt["o"], -s_ * .05, .55))
        det.append(fold((s_ * 30, 300), (s_ * 36, HEM), 2.6, jt["s"] if s_ < 0 else jt["o"], s_ * .04, .5))
    det.append(C(0, 240, 4.2, jt["b"], stroke=LINE, sw=1.1) + C(-1.2, 239, 1.1, light(jt["h"], .2), op=.8))
    pk = spline([(46, 206), (80, 203), (80, 214), (46, 217)], closed=True, tension=.3)
    det.append(P(pk, jt["s"], stroke=LINE, sw=1.2) + tline([(46, 206), (80, 203)], 1.4, jt["h"], "even", op=.5))
    pf = spline([(-84, 296), (-46, 294), (-45, 316), (-84, 318)], closed=True, tension=.3)   # flap pockets
    pf2 = spline([(84, 296), (46, 294), (45, 316), (84, 318)], closed=True, tension=.3)
    det.append(P(pf, jt["s"], stroke=LINE, sw=1.2) + P(pf2, jt["s"], stroke=LINE, sw=1.2) + tline([(-84, 297), (-46, 295)], 1.4, jt["h"], "even", op=.5) + tline([(84, 297), (46, 295)], 1.4, jt["h"], "even", op=.5))
    det.append(tline([(-112, HEM + 2), (0, HEM + 6), (112, HEM + 2)], 1.3, jt["h"], "even", op=.4))
    if X.get("wet"):
        det.append(_drops(5, [(-90, 160, 20, 30, 6), (92, 160, 20, 30, 6), (-90, 300, 14, 80, 6), (92, 300, 14, 80, 6), (0, HEM - 20, 50, 14, 5)]))
    tor.append(clip_to(jd, "".join(det)))
    return dict(torso="".join(tor), jd=jd, nw=nw, stance=stance, legs="".join(o))


def _arms(L, X, sk):
    """Viewer-right: hand held a little out and down for Lily. Viewer-left: a small fist at his side."""
    shR, wrR = (100, 134), (130, 362)
    elR = ik2(shR, wrR, 118, 114, bend=-1)
    shL, wrL = (-100, 134), (-112, 352)
    elL = ik2(shL, wrL, 118, 114, bend=1)
    slR, dR = _sleeve(shR, elR, wrR, 1, L, X)
    slL, dL = _sleeve(shL, elL, wrL, -1, L, X)
    angR = _ang(elR, wrR) + 2
    angL = _ang(elL, wrL) - 2
    hR = hand(wrR[0], wrR[1], "hold", 1, .92, angR, SKIN, sk=sk, L=L)
    hL = hand(wrL[0], wrL[1], "fist", -1, .92, angL, SKIN, sk=sk, L=L)
    return hL + slL, hR + slR, dL, dR


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): an 11-year-old standing very straight in a suit a size too big; viewer-right hand
    out and down (for his sister), viewer-left a small fist. Returns (svg, 0.74)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    Hp = _head_parts(X, L, body=False)
    sk = Hp["sk"]
    B = _body(L, X, sk)
    aL, aR, dL, dR = _arms(L, X, sk)
    body = [Hp["nback"], Hp["neck"], B["legs"], B["torso"], aL, aR, Hp["nfront"],
            rim_light([B["jd"]], L, op=.9, half=0, occl=[dL, dR])]
    svg = _place(Hp["back"], 0) + _place("".join(body)) + _place(Hp["face"], 0)
    return svg, 0.74
