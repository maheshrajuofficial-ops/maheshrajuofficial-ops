"""Otto Wexley (16): Wren's roommate, a big soft loud fanboy who feels everything at full volume (future
founder of the Order of the Hush).

One look (VARIANTS = [None]): round face, thick round glasses that sit a little crooked, curly chestnut hair
with one curl that always sticks up, permanently flushed cheeks, a charcoal-navy Lanternhall coat worn open over
a cream shirt, a satchel stuffed with notebooks, and a handmade pin (black circle, white finger over lips).
Signature default: a beaming open smile with sparkling eyes. Signature pose: an overstuffed notebook hugged to the
chest with the viewer-left arm, the other hand mid-gesture explaining a theory.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#f0d2bd"
HAIR, HAIR_HI = "#6e4426", "#c48a52"
IRIS = "#5e7a4a"
BROW = "#5a3818"
COAT = "#1e2538"
SHIRT = "#efe4cc"
BRASS, BRASS_D, BRASS_HI = "#c9a14a", "#6e5018", "#f6dc8c"
SATCHEL = "#7a4e2a"
PAPER = "#f2ead6"
BOOK = "#3f6e6a"
TROUSER = "#262d42"
SHOE = "#3a2a26"
FRAME = "#3a2a22"
BLUSH = "#ff6a7a"

PROFILE = dict(name="Otto Wexley", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, coat=COAT, satchel=SATCHEL, blush=BLUSH),
               notes="Glasses sit slightly crooked (viewer-right side lower). One curl sticks up at the crown. Hush pin on "
                     "the viewer-right chest. Notebook hugged by the viewer-left arm; satchel on the viewer-right hip.")

FACE = dict(arch="round", width=1.06, jaw=1.0, length=1.0)
EYE = dict(w=27, hu=13.2, hl=8.6, slant=0, r=11.8, lid=0, lash=3.0, crease=4.4, flick=3.0, lashes=2)
GLASS_TILT = 3.6


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


def _soft(cx, cy, rx, ry, col, op):
    gid = uid("sg")
    return f"<defs>{rad(gid, [(0, col, op), (.55, col, op * .55), (1, col, 0)])}</defs>" + E(cx, cy, rx, ry, f"url(#{gid})")


def _cloth(L, base=COAT):
    t = cloth_tones(base, L, .12)
    t["h"] = mix(t["b"], "#8fa0c8", .22)
    return t


def _brass(L):
    b = tint(BRASS, L, .45)
    return dict(b=b, s=mix(tint(BRASS_D, L, .45), L["shade"], .15), h=mix(tint(BRASS_HI, L, .3), L["key"], .2), o=mix(tint(BRASS_D, L, .4), "#000000", .35))


# ------------------------------------------------------------------ hair
def _cloud(cx, cy, rx, ry, a0, a1, n, amp, seed=1):
    """Points along an elliptical arc (degrees, a0 -> a1, standard math angles with y up) with alternating
    bumps, so a spline through them gives a scalloped, curly outline."""
    rnd = random.Random(seed)
    pts = []
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n)
        r = 1 + amp * (1 if k % 2 == 0 else -.55) * rnd.uniform(.8, 1.15)
        pts.append((cx + math.cos(a) * rx * r, cy - math.sin(a) * ry * r))
    return pts


def _swirl(cx, cy, r, rot=0.0, turns=1.15, flip=1):
    """A little curl: spiral polyline for a thin tapered line."""
    pts = []
    for k in range(9):
        t = k / 8
        a = math.radians(rot) + flip * t * turns * math.tau
        rr = r * (1 - .72 * t)
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return pts


def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = spline(_cloud(0, -38, 72, 76, 192, -12, 16, .06, 3) + [(58, 14), (40, 30), (0, 22), (-40, 30), (-58, 14)], closed=True)
    H["nape"] = [_cl((-52, 0), (-66, 30), 26, .1, .3, wet=W, belly=.5), _cl((52, 0), (66, 30), 26, .1, .3, wet=W, belly=.5)]
    H["front"] = spline(_cloud(0, -46, 66, 64, 186, -6, 16, .06, 5) + [(60, -22), (46, -44), (22, -55), (0, -49), (-22, -55), (-46, -44), (-60, -22)], closed=True)
    H["tufts"] = [_cl((-40, -86), (-62, -80), 24, .16, .4, wet=W, belly=.5), _cl((42, -88), (64, -80), 24, .16, .4, wet=W, belly=.5),
                  _cl((-16, -106), (-26, -126), 20, .2, .5, wet=W, belly=.5), _cl((22, -104), (40, -120), 20, .2, .5, wet=W, belly=.5)]
    # the curl that always sticks up
    H["cowlick"] = [_cl((2, -104), (14, -138), 20, -.3, -.8, wet=W, belly=.6)]
    H["side"] = [_cl((-52, -50), (-66, 14), 28, .1, .45, wet=W, belly=.55), _cl((-50, -48), (-57, 24), 20, .05, -.3, wet=W, belly=.5),
                 _cl((52, -50), (67, 12), 27, .1, .45, wet=W, belly=.55), _cl((50, -48), (58, 22), 19, .05, -.3, wet=W, belly=.5)]
    H["bangs"] = [_cl((-30, -60), (-44, -23), 25, .1, .6, wet=W, belly=.5), _cl((-14, -64), (-22, -26), 22, .05, .5, wet=W, belly=.5),
                  _cl((2, -64), (4, -30), 19, -.05, .6, wet=W, belly=.5), _cl((18, -64), (28, -26), 22, .05, -.5, wet=W, belly=.5),
                  _cl((34, -58), (48, -22), 25, .1, -.6, wet=W, belly=.5)]
    H["loose"] = [_cl((-24, -44), (-27, -22), 4.2, .1, .8, wet=W), _cl((-58, 4), (-70, 34), 7, .1, .8, wet=W)]
    H["flow"] = (2, -100)
    return H


def _hair_back(Hh, hr, L, occl=()):
    back = mix(hr["s"], hr["o"], .55)
    ds = [Hh["dome"]] + [c.d for c in Hh["nape"]]
    return "".join([outline(ds, 1.5), P(Hh["dome"], back),
                    hair_layer(Hh["nape"], mix(hr["b"], hr["s"], .75), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1)),
                    rim_light(ds, L, occl=occl, op=.8, half=10)])


def _curls(hr):
    """Curl marks across the crown and sides: thin dark spirals with a soft light arc beside each."""
    spots = [(-40, -84, 8, 20), (-18, -96, 9, 90), (10, -100, 8, 200), (34, -92, 9, 300), (52, -72, 8, 40), (-56, -64, 8, 160),
             (-34, -62, 7, 250), (26, -70, 7, 10), (58, -40, 7, 100), (-60, -34, 7, 30), (-8, -78, 6, 330), (46, -50, 6, 190)]
    o, hi = [], []
    for x, y, r, rot in spots:
        o.append(tline(_swirl(x, y, r, rot), 2.0, hr["o"], "tail", op=.8))
        hi.append(tline(_swirl(x - 1.6, y - 2.6, r * .8, rot + 40, .55), 2.2, hr["ring"], "lens", op=.8))
    return "".join(o) + "".join(hi)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["tufts"] + Hh["cowlick"] + Hh["side"] + Hh["bangs"]
    allc = pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in pieces]
    ln = mix(LINE, hr["o"], .3)
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.2), P(Hh["front"], hr["b"])]
    o.append(hair_layer(Hh["tufts"] + Hh["cowlick"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4.5), span=(.4, 1), line=ln))
    o.append(hair_layer(Hh["side"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3.5, 4.5), span=(.2, 1), line=ln))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 3.5), span=(.3, 1), line=ln))
    o.append(hair_layer(Hh["loose"], hr["b"], .8, 0, span=(.1, 1)))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .35), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -150, 180, 220, f"url(#{gid})"))
    ring = angel_ring(0, -40, 56, 54, 204, 336, 15, 13, 3.4, mix(hr["b"], hr["ring"], .6), flow=Hh["flow"], seed=7, op=.75, jag=.6)
    o.append(clip_to(mass, shade + ring + _curls(hr)))
    for c in Hh["side"] + Hh["bangs"]:
        o.append(clump_strands(c, hr["strand"], (-.25,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["side"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["side"], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ glasses
def _glasses(F, L, X):
    """Thick round glasses, a touch crooked (the viewer-right lens sits lower). Lens glint on each lens."""
    fr = tint(FRAME, L, .4)
    hi = mix(fr, "#c8a888", .45)
    ey = F["eye_y"] + 2
    r = 19.6
    cx = F["ix"] + 14.4
    o = []
    for s in (-1, 1):
        x = s * cx
        gid = uid("gl")
        o.append(f"<defs>{lin(gid, [(0, '#bfe4ff', .16), (1, '#ffffff', .05)])}</defs>" + C(x, ey, r - 1.2, f"url(#{gid})"))
        o.append(C(x, ey, r, "none", stroke=LINE, sw=5.8))
        o.append(C(x, ey, r, "none", stroke=fr, sw=4.0))
        o.append(clip_to(f"M {x - r - 3:.1f},{ey - r - 3:.1f} h {2 * r + 6:.1f} v {r * 1.05:.1f} h {-2 * r - 6:.1f} Z",
                         C(x, ey, r, "none", stroke=hi, sw=1.4, op=.75)))
        o.append(C(x, ey, r - 2.2, "none", stroke=LINE, sw=.8, op=.6))
        gl = (P(f"M {x - 12:.1f},{ey - 6:.1f} L {x - 6:.1f},{ey - 13:.1f} L {x - 3:.1f},{ey - 13:.1f} L {x - 10:.1f},{ey - 3:.1f} Z", "#ffffff", op=.8)
              + P(f"M {x - 12.6:.1f},{ey + 1.6:.1f} L {x - 4:.1f},{ey - 9:.1f} L {x - 2.6:.1f},{ey - 8.4:.1f} L {x - 11:.1f},{ey + 3.4:.1f} Z", "#ffffff", op=.5))
        o.append(gl)
    bridge = f"M {-cx + r - 1:.1f},{ey - 3:.1f} Q 0,{ey - 9:.1f} {cx - r + 1:.1f},{ey - 3:.1f}"
    o.append(P(bridge, stroke=LINE, sw=4.6) + P(bridge, stroke=fr, sw=2.8))
    # temple arms run back over the hair above the ears
    for s in (-1, 1):
        a = [(s * (cx + r - .6), ey - 4), (s * 50, ey - 5), (s * 56, ey - 3)]
        o.append(tline(a, 3.4, LINE, "even") + tline(a, 2.0, fr, "even"))
    # tilt about the bridge so the viewer-right lens sits lower
    return f'<g transform="rotate({GLASS_TILT} 0 {ey})">{"".join(o)}</g>'


# ------------------------------------------------------------------ face
def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65), crescent(fd, (9, 2), sk["s"], .8)]
    for s in (-1, 1):
        inner.append(_soft(s * (F["ix"] + 18), F["eye_y"] - 14, 18, 7, sk["s"], .3 if s < 0 else .45))
    inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 12} H -80 Z", hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["o"], (2.5, 6), .55)))
    # permanently flushed: big warm cheeks, nose and chin tint
    for s in (-1, 1):
        inner.append(_soft(s * (F["ix"] + 23), F["eye_y"] + 24, 19, 13, BLUSH, .5))
    inner.append(_soft(1, F["nose"] + 1, 8, 5, BLUSH, .42))
    inner.append(_soft(0, F["chin_y"] - 4, 10, 6, BLUSH, .16))
    if X.get("blush"):
        inner.append(blush(F, sk, 1.1, 4))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _beam(F, sk, L, w=1.0, big=False):
    """Beaming open smile: wide D-shaped mouth, upper teeth, tongue, dimples."""
    my = F["mouth"] - 2
    ln = mix(LINE, sk["o"], .3)
    top = [(-18 * w, my - 5.4), (-9 * w, my - 1.6), (0, my - .8), (9 * w, my - 1.6), (18 * w, my - 5.4)]
    dep = 12.5 if big else 11
    bot = [(15.4 * w, my + 3.4), (7 * w, my + dep - 1.4), (0, my + dep), (-7 * w, my + dep - 1.4), (-15.4 * w, my + 3.4)]
    shape = spline(top + bot, closed=True, corners=(0, len(top) - 1))
    inside = mix("#2a0c14", L["shade"], .2)
    tongue = mix(mix("#d0606c", sk["o"], .3), L["shade"], .08)
    teeth = spline([(-18.6 * w, my - 6.4), (-9 * w, my - 2.6), (0, my - 1.8), (9 * w, my - 2.6), (18.6 * w, my - 6.4), (16 * w, my - 1),
                    (8 * w, my + 2.2), (0, my + 3), (-8 * w, my + 2.2), (-16 * w, my - 1)], closed=True)
    inner = (P(shape, inside) + E(0, my + dep - 1.6, 9 * w, 4.6, tongue) + E(-2, my + dep - 3.6, 3.6 * w, 1.2, light(tongue, .25), op=.6)
             + P(teeth, "#fbf7f3") + tline([(-15 * w, my + .6), (0, my + 2.6), (15 * w, my + .6)], 1.1, mix("#c9bfc4", L["shade"], .15), op=.7)
             + tline([(0, my - 1.6), (0, my + 2.6)], .8, mix("#c9bfc4", L["shade"], .15), op=.7))
    o = [clip_to(shape, inner), P(shape, stroke=ln, sw=1.3), tline(top, 2.2, LINE, "brush")]
    for s in (-1, 1):   # dimples
        o.append(tline([(s * 20.4 * w, my - 8.6), (s * 22 * w, my - 4.6), (s * 20.8 * w, my - 1.2)], 1.2, ln, op=.8))
    return "".join(o)


def _sparkle(x, y, s=1.0):
    return P(f"M {x:.1f},{y - 3.2 * s:.1f} L {x + .9 * s:.1f},{y - .9 * s:.1f} L {x + 3.2 * s:.1f},{y:.1f} L {x + .9 * s:.1f},{y + .9 * s:.1f} "
             f"L {x:.1f},{y + 3.2 * s:.1f} L {x - .9 * s:.1f},{y + .9 * s:.1f} L {x - 3.2 * s:.1f},{y:.1f} L {x - .9 * s:.1f},{y - .9 * s:.1f} Z", "#ffffff", op=.95)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), nose(F, sk, L, .78, bridge=False)]
    if X["eyes"] == "normal" and not X.get("welling") and X.get("hl", True):   # sparkling eyes
        for s in (-1, 1):
            o.append(_sparkle(s * (F["ix"] + Pm["w"] * .5) - 4.5, F["eye_y"] + 1.6, .85))
    if X["mouth"] in ("beam", "smile"):
        o.append(_beam(F, sk, L, 1.0, X.get("_big", False)))
    else:
        o.append(mouth(X["mouth"], F, sk, L, 1.0))
    if X.get("sludge"):
        cx, cy = mouth_corner("smile" if X["mouth"] == "beam" else X["mouth"], F, 1.0, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _brows(F, X, Pm, L, over_hair):
    col = tint(BROW, L, .4)
    kind = X["brow"] or "soft"
    gap = 8.6
    sh = brow_pair(F, Pm, kind, col, 3.5, .96, gap)
    sh = f'<g transform="rotate({GLASS_TILT * .3} 0 {F["eye_y"]})">{sh}</g>'
    return f'<g opacity=".5">{sh}</g>' if over_hair else sh


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
    if X.get("sweat"):
        o.append(sweat(-46, -20, .9))
    return "".join(o)


# ------------------------------------------------------------------ details
def _button(x, y, s=1.0, L=None):
    """Brass lantern button."""
    g_ = _brass(L or LIT_DEFAULTS)
    b = g_["b"]
    g = (P("M -3,-6 Q 0,-9 3,-6 Z", b, stroke=LINE, sw=.9) + P("M -4,-5.8 L 4,-5.8 L 4.8,3.8 L -4.8,3.8 Z", b, stroke=LINE, sw=1.0)
         + P("M -1.8,-3.8 L 1.8,-3.8 L 2.2,2 L -2.2,2 Z", "#ffe9a8") + P("M -5,3.8 L 5,3.8 L 4,6.4 L -4,6.4 Z", g_["s"], stroke=LINE, sw=.9)
         + P("M -3.2,-5 L -3.8,3", stroke=g_["h"], sw=1, op=.9))
    return G(g, x, y, s)


def _hush_pin(x, y, s=1.0, rot=0, L=None):
    """The handmade pin: a black circle, a white finger over lips."""
    L = L or LIT_DEFAULTS
    g = (C(0, 0, 9.4, "#d8d0c4", stroke=LINE, sw=1.2) + C(0, 0, 8.2, "#14101a", stroke=LINE, sw=.8)
         + P("M -2.2,-7 Q -2.2,-8.6 0,-8.6 Q 2.2,-8.6 2.2,-7 L 2.2,.6 L -2.2,.6 Z", "#f6f1e8", stroke="#6b6560", sw=.6)
         + P("M -5,3.2 Q -2.4,1 0,2.4 Q 2.4,1 5,3.2 Q 2.4,6.4 0,6 Q -2.4,6.4 -5,3.2 Z", "#e6dcd2", stroke="#6b6560", sw=.6)
         + P("M -4.4,3.2 Q 0,4.2 4.4,3.2", stroke="#9a6a70", sw=.7) + P("M -7,-3 Q -7.6,2 -4.8,6", stroke="#ffffff", sw=.8, op=.35))
    return G(g, x, y, s, rot=rot)


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .4)])}</defs>" + R(-200, 180, 400, 100, f"url(#{gid})"))


def _neck_layers(F, sk, L, X, nsvg, nd):
    """Pieces around the neck shared by bust and figure: back = coat collar inside, neck, front = cream shirt
    collar with the unbuttoned coat collar flaring open over it."""
    ct = _cloth(L)
    st = cloth_tones(SHIRT, L, .35)
    g_ = _brass(L)
    o = dict(neck=nsvg)
    o["back"] = P(spline([(-36, 74), (-22, 66), (0, 63), (22, 66), (36, 74), (40, 98), (-40, 98)], closed=True), ct["o"], stroke=LINE, sw=1.6)
    f = []
    # shirt: open collar, two soft points over the coat
    sh = spline([(-26, 82), (-12, 98), (0, 106), (12, 98), (26, 82), (36, 104), (22, 132), (0, 140), (-22, 132), (-36, 104)], closed=True, corners=(0, 4))
    f.append(P(sh, st["b"], stroke=LINE, sw=1.6))
    f.append(clip_to(sh, crescent(sh, (6, 3), st["s"], .8) + tline([(-18, 100), (0, 112), (18, 100)], 3, st["s"], "even", op=.6)))
    for s_ in (-1, 1):
        lf = spline([(s_ * 12, 98), (s_ * 28, 88), (s_ * 40, 104), (s_ * 34, 124), (s_ * 18, 116)], closed=True, corners=(0, 2))
        f.append(P(lf, st["b"], stroke=LINE, sw=1.5) + clip_to(lf, crescent(lf, (6, 3), st["s"], .85) + tline([(s_ * 18, 100), (s_ * 34, 108)], 1.2, st["o"], op=.5)))
    # open coat collar (stand collar folded outward), brass piping
    for s_ in (-1, 1):
        cl = spline([(s_ * 28, 70), (s_ * 40, 74), (s_ * 58, 96), (s_ * 62, 118), (s_ * 40, 140), (s_ * 36, 112), (s_ * 28, 92)], closed=True, corners=(0, 3, 4))
        f.append(P(cl, ct["b"], stroke=LINE, sw=1.9))
        f.append(clip_to(cl, crescent(cl, (6, 3) if s_ > 0 else (-2, 5), ct["s"], .9) + tline([(s_ * 30, 78), (s_ * 46, 90), (s_ * 55, 112)], 3, ct["h"], "even", op=.55)))
        f.append(seam([(s_ * 31, 76), (s_ * 44, 82), (s_ * 56, 100), (s_ * 58, 118)], g_["b"], 1.2, None, .9))
    f.append(rim_light([sh], L, occl=[nd], op=.7, half=0))
    o["front"] = "".join(f)
    return o


def _bust_torso(F, sk, L, X):
    """Coat over the bust silhouette: open V over the cream shirt, brass lantern buttons below, the Hush pin, a
    satchel strap, and the corner of the notebook hugged at the bottom."""
    B = bust_base(F, sk, L, "round", skin=False)
    bd = B["body_d"]
    ct = _cloth(L)
    st = cloth_tones(SHIRT, L, .35)
    g_ = _brass(L)
    o = [outline(bd, 1.3), P(bd, ct["b"])]
    # shirt in the opening
    op_ = spline([(-30, 84), (30, 84), (8, 200), (3, 280), (-3, 280), (-8, 200)], closed=True, corners=(0, 1), tension=.5)
    sh = [crescent(bd, (22, 6), ct["s"], .95), soft_light(bd, L, (-180, 90, 360, 200), .07, .3, .05, .7)]
    ax = B["arm_x"]
    sh.append(tline([(ax + 8, 150), (ax - 2, 206), (ax - 4, 278)], 1.5, LINE, op=.9))
    sh.append(fold_fan((ax - 3, 174), 122, 3, 32, 26, ct["s"], 2.4, seed=4, op=.6))
    sh.append(tline([(-96, 140), (-120, 190)], 6, ct["h"], op=.3))
    sh.append(P(op_, st["b"]) + clip_to(op_, crescent(op_, (6, 3), st["s"], .9) + tline([(-10, 120), (-4, 200)], 6, st["s"], op=.4)))
    # coat fronts: edges of the opening, brass buttons below the open throat
    for s_ in (-1, 1):
        e = [(s_ * 33, 88), (s_ * 22, 140), (s_ * 8, 200), (s_ * 2, 280)]
        sh.append(tline(e, 1.9, LINE, "even") + seam([(x - s_ * 5, y) for x, y in e], light(ct["b"], .25), .9, "3 2.2", .7))
        sh.append(tline([(x - s_ * 2, y + 1) for x, y in e], 5, ct["o"], op=.45))
    o.append(clip_to(bd, "".join(sh)))
    for y in (200, 240):
        o.append(_button(0, y, .9, L))
    # satchel strap from the viewer-left shoulder, across to the lower right
    lw = tint(SATCHEL, L, .5)
    st_ = [(-92, 118), (-40, 170), (30, 236), (66, 280)]
    o.append(clip_to(bd, tline(st_, 17, LINE, "even") + tline(st_, 14, lw, "even") + tline([(x - 2, y - 4) for x, y in st_], 1.5, light(lw, .3), "even", op=.7)
                     + seam([(x + 3, y + 4) for x, y in st_], light(lw, .4), 1, "3 3", .7)))
    o.append(_hush_pin(62, 160, 1.2, -10, L))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o), B


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(**FACE)
    Pm = eye_params("round", **EYE)
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, 25, 24, 118, scm=5)
    ears = [ear(s_, F, sk, L, 1.0) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=clip_to("M -200,-200 H 200 V 114 H -200 Z", NL["neck"]), nfront=NL["front"])
    out["torso"] = _bust_torso(F, sk, L, X)[0] if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, _soft(-ex - 5, et + 4, 11, 10, BLUSH, .45) + _soft(ex + 5, et + 4, 11, 10, BLUSH, .45)))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_glasses(F, L, X))
    o.append(_brows(F, X, Pm, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


def _expr(expr):
    """Signature default: a beaming open smile, bright eyes, happily raised brows. Keys the caller passes win."""
    given = expr or {}
    X = norm_expr(expr, mouth="beam", brow="soft")
    if given.get("brow") is None and ("brow" in given or any(given.get(k) for k in ("tears", "welling", "sweat"))):
        X["brow"] = "worried" if (given.get("tears") or given.get("welling") or given.get("sweat")) else "soft"
    X["_big"] = X["mouth"] == "beam" and given.get("mouth") is None and given.get("eyes") in (None, "normal")
    return X


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~70, hair top ~-114 (cowlick to -142). body=True draws the bust to y=270.
    part: "all" | "back" (hair behind the head) | "front" (everything else)."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
def _lf(a, b, t):
    return a + (b - a) * t


def _hf(J, svg):
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _set_in(T, side, content):
    """Clip a sleeve below the shoulder line (extended far both ways so a forearm crossing the chest is kept)."""
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    k = (D[1] - A[1]) / (D[0] - A[0]) if abs(D[0] - A[0]) > 1e-3 else 0
    ya = A[1] + k * (-1000 - A[0])
    yb = A[1] + k * (1000 - A[0])
    ya, yb = min(ya, A[1] + 60), min(yb, A[1] + 60)
    return clip_to(f"M -1000,{ya:.1f} L 1000,{yb:.1f} L 1000,2400 L -1000,2400 Z", content)


def _across(S, u, wo, wi, side):
    a, n = S["axis"](u), vperp(S["tangent"](u))
    return vadd(a, vmul(n, -side * wo)), vadd(a, vmul(n, side * wi))


def _scribbles(x0, y0, x1, y1, n, col, seed=1):
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        y = y0 + (y1 - y0) * (k + .5) / n
        xe = x1 - rnd.uniform(0, (x1 - x0) * .4)
        o.append(f"M {x0:.1f},{y:.1f} L {xe:.1f},{y + rnd.uniform(-.8, .8):.1f}")
    return P("".join(o), stroke=col, sw=1.0, op=.7)


def _notebook(L, w=132, h=172):
    """The overstuffed notebook, local frame: centre (0,0). Teal cloth cover, black elastic band, cream page block
    bulging at the right and bottom, loose sheets with sketches poking out of the top."""
    ct = cloth_tones(BOOK, L, .25)
    pt = cloth_tones(PAPER, L, .3)
    ink = mix(LINE, pt["o"], .35)
    o = []
    x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
    # sheets poking out of the top (behind the cover)
    for k, (dx, ang, hh, wd) in enumerate(((-34, -9, 40, 50), (10, 4, 50, 56), (40, 13, 34, 40))):
        g = (P(f"M {-wd / 2:.1f},0 L {wd / 2:.1f},0 L {wd / 2:.1f},{-hh:.1f} L {-wd / 2:.1f},{-hh - 2:.1f} Z", pt["b"], stroke=LINE, sw=1.4)
             + clip_to(f"M {-wd / 2:.1f},0 L {wd / 2:.1f},0 L {wd / 2:.1f},{-hh:.1f} L {-wd / 2:.1f},{-hh - 2:.1f} Z",
                       crescent(f"M {-wd / 2:.1f},0 L {wd / 2:.1f},0 L {wd / 2:.1f},{-hh:.1f} L {-wd / 2:.1f},{-hh - 2:.1f} Z", (5, 4), pt["s"], .8)
                       + _scribbles(-wd / 2 + 6, -hh + 8, wd / 2 - 6, -6, 4 if k != 1 else 2, ink, 3 + k)
                       + (C(0, -hh * .5 - 2, 9, "none", stroke=ink, sw=1.0, op=.8) + tline([(0, -hh * .5 - 8), (0, -hh * .5 + 1)], 2.2, ink, "even", op=.8) if k == 1 else "")))
        o.append(G(g, dx, y0 + 8, 1, rot=ang))
    # page block: shows on the right and the bottom
    blk = f"M {x0 + 6:.1f},{y0 + 5:.1f} L {x1 + 7:.1f},{y0 + 3:.1f} L {x1 + 9:.1f},{y1 + 7:.1f} L {x0 + 8:.1f},{y1 + 8:.1f} Z"
    o.append(P(blk, pt["b"], stroke=LINE, sw=1.6) + clip_to(blk, tline([(x1 + 3.4, y0 + 6), (x1 + 4.6, y1 + 6)], 1.0, pt["o"], op=.6)
                                                           + tline([(x0 + 10, y1 + 3.4), (x1 + 4, y1 + 4.4)], 1.0, pt["o"], op=.6)
                                                           + tline([(x1 + 6, y0 + 6), (x1 + 7.4, y1 + 6)], 1.0, pt["o"], op=.5)
                                                           + crescent(blk, (9, 8), pt["s"], .7)))
    cov = f"M {x0:.1f},{y0 + 3:.1f} Q {x0 - 1:.1f},{y0:.1f} {x0 + 6:.1f},{y0:.1f} L {x1:.1f},{y0 - 1:.1f} L {x1 + 1:.1f},{y1:.1f} L {x0 + 5:.1f},{y1 + 1:.1f} Q {x0 - 1:.1f},{y1 + 1:.1f} {x0:.1f},{y1 - 5:.1f} Z"
    o.append(P(cov, ct["b"], stroke=LINE, sw=2.0))
    det = [crescent(cov, (6, 6), ct["s"], .85), soft_light(cov, L, (x0, y0, w, h), .25, .3, .2, .7),
           P(f"M {x0:.1f},{y0:.1f} L {x0 + 14:.1f},{y0:.1f} L {x0 + 14:.1f},{y1 + 2:.1f} L {x0:.1f},{y1 + 2:.1f} Z", ct["s"], op=.8),   # spine
           tline([(x0 + 14, y0), (x0 + 14, y1)], 1.4, LINE, "even", op=.8), tline([(x0 + 17, y0 + 4), (x0 + 17, y1 - 4)], 1.1, ct["h"], "even", op=.5),
           tline([(x1 - 40, y0), (x1 - 40, y1 + 1)], 13, LINE, "even"), tline([(x1 - 40, y0), (x1 - 40, y1 + 1)], 10.6, "#1a1620", "even"),
           tline([(x1 - 42.6, y0), (x1 - 42.6, y1)], 1.3, "#5a5668", "even", op=.7),
           # cloth weave
           P("".join(f"M {x0 + 22:.1f},{y0 + 10 + k * 14:.1f} H {x1 - 4:.1f}" for k in range(11)), stroke=ct["s"], sw=.7, op=.35)]
    o.append(clip_to(cov, "".join(det)))
    # the Hush doodle on the cover: a hand-inked circle, finger over lips
    o.append(_hush_pin(-6, -38, 1.5, -8, L))
    # a label scrap and a bookmark ribbon
    o.append(P(f"M {x0 + 28:.1f},{y1 - 34:.1f} L {x0 + 74:.1f},{y1 - 36:.1f} L {x0 + 75:.1f},{y1 - 14:.1f} L {x0 + 29:.1f},{y1 - 13:.1f} Z", pt["b"], stroke=LINE, sw=1.1)
             + P("".join(f"M {x0 + 33:.1f},{y1 - 28 + k * 6:.1f} L {x0 + 69 - k * 5:.1f},{y1 - 29.4 + k * 6:.1f}" for k in range(3)), stroke=ink, sw=1.0, op=.8))
    o.append(P(f"M {x1 - 18:.1f},{y1:.1f} L {x1 - 18:.1f},{y1 + 24:.1f} L {x1 - 12:.1f},{y1 + 18:.1f} L {x1 - 6:.1f},{y1 + 24:.1f} L {x1 - 6:.1f},{y1:.1f} Z", "#b8452e", stroke=LINE, sw=1.2))
    return "".join(o)


def _satchel(L, w=118, h=96):
    """Stuffed satchel, local frame: centre (0,0). Rounded leather body, a buckled flap that cannot quite close, and
    pages and a rolled sketch sticking out the top."""
    ct = cloth_tones(SATCHEL, L, .3)
    pt = cloth_tones(PAPER, L, .3)
    g_ = _brass(L)
    ink = mix(LINE, pt["o"], .35)
    o = []
    x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
    for dx, ang, hh, wd, k in ((-26, -14, 34, 38, 0), (4, 6, 42, 44, 1), (30, 18, 30, 30, 2)):
        sh = f"M {-wd / 2:.1f},4 L {wd / 2:.1f},4 L {wd / 2:.1f},{-hh:.1f} L {-wd / 2:.1f},{-hh - 2:.1f} Z"
        o.append(G(P(sh, pt["b"], stroke=LINE, sw=1.3) + clip_to(sh, crescent(sh, (5, 4), pt["s"], .8) + _scribbles(-wd / 2 + 5, -hh + 7, wd / 2 - 5, -2, 3, ink, 9 + k)), dx, y0 + 18, 1, rot=ang))
    body = spline([(x0, y0 + 14), (x0 + 6, y0 + 4), (x1 - 6, y0 + 4), (x1, y0 + 14), (x1 + 4, y1 - 16), (x1 - 8, y1), (x0 + 8, y1), (x0 - 4, y1 - 16)], closed=True, corners=(0, 3, 5, 6), tension=.6)
    o.append(P(body, ct["b"], stroke=LINE, sw=2.0))
    o.append(clip_to(body, crescent(body, (8, 6), ct["s"], .9) + soft_light(body, L, (x0, y0, w, h), .22, .3, .1, .7)
                     + fold((x0 + 14, y0 + 40), (x0 + 22, y1 - 6), 3.4, ct["s"], .08, .6) + fold((x1 - 16, y0 + 46), (x1 - 24, y1 - 8), 3.4, ct["o"], -.08, .55)
                     + seam([(x0 + 6, y1 - 6), (x0 + 24, y1 - 2), (x1 - 24, y1 - 2), (x1 - 6, y1 - 6)], light(ct["b"], .3), .9, "3 2.4", .7)))
    flap = spline([(x0 - 2, y0 + 12), (x0 + 5, y0 + 1), (x1 - 5, y0 + 1), (x1 + 2, y0 + 12), (x1 + 1, y0 + 44), (x1 - 40, y0 + 54), (0, y0 + 62), (x0 + 40, y0 + 54), (x0 - 1, y0 + 44)],
                  closed=True, corners=(0, 3, 4, 8), tension=.7)
    o.append(P(flap, mix(ct["b"], ct["h"], .18), stroke=LINE, sw=2.0))
    o.append(clip_to(flap, crescent(flap, (7, 6), ct["s"], .9) + tline([(x0 + 8, y0 + 8), (0, y0 + 6), (x1 - 8, y0 + 8)], 3, ct["h"], "lens", op=.55)
                     + seam([(x0 + 6, y0 + 10), (x0 + 6, y0 + 42), (x0 + 40, y0 + 51), (0, y0 + 57), (x1 - 40, y0 + 51), (x1 - 6, y0 + 42), (x1 - 6, y0 + 10)], light(ct["b"], .32), .9, "3 2.4", .75)))
    # strap + brass buckle
    sx = 0
    o.append(R(sx - 7, y0 + 42, 14, 34, ct["s"], rx=2, stroke=LINE, sw=1.4) + R(sx - 10, y0 + 52, 20, 15, g_["b"], rx=2.4, stroke=LINE, sw=1.5)
             + R(sx - 6, y0 + 55.4, 12, 8.2, ct["o"], rx=1.4) + tline([(sx - 8.4, y0 + 53.4), (sx + 8, y0 + 53.4)], 1.2, g_["h"], "even", op=.9))
    return "".join(o)


def _fig_body(J, X, L, sk):
    H = J["H"]
    ct = _cloth(L)
    st = cloth_tones(SHIRT, L, .35)
    tr = cloth_tones(TROUSER, L, .15)
    g_ = _brass(L)
    px, py = J["pit"]
    shL, shR = J["sh"][-1], J["sh"][1]
    o = []
    hem_y = J["crotch"][1] + H * .5
    T = torso_shape(J, ease=8, k=1.1, waist_k=1.22, hem_y=hem_y, hem_flare=9)
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    # --- legs and shoes
    legs = []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=1.14, ease=6, hem=21, flare=0)
        legs.append(TL["d"])
        kn = J["knee"][side]
        det = [crescent(TL["d"], (9, 0), tr["s"], .9), tline([vadd(TL["axis"](.2), (-side * 5, 0)), vadd(TL["axis"](.9), (-side * 4, 0))], 5, tr["h"], "lens", op=.35),
               fold(vadd(kn, (-12, -20)), vadd(kn, (11, -2)), 2.4, tr["o"], .12, .8), fold(vadd(kn, (10, -10)), vadd(kn, (-8, 14)), 2.0, tr["s"], -.1, .6),
               zfolds(TL["axis"](1.6), TL["axis"](1.9), 2, 12, tr["o"], 2.2, seed=4 + side, op=.7)]
        o.append(P(TL["d"], tr["b"], stroke=LINE, sw=2) + clip_to(TL["d"], "".join(det)))
        gy = 965 + (H * .025 if side != J["weight"] else 0)
        o.append(shoe(J["ankle"][side][0] + side * 3, gy - 36 * 1.3, side, "shoe", SHOE, 1.3, L, sole="#17110f"))
    o.append(rim_light(legs, L, op=.9, up=.15, half=J["hip"][1][0]))
    # --- satchel strap: from the viewer-left shoulder across the chest to the satchel on the viewer-right hip
    sat_c = (J["pelvis"][1][0] + 36, J["pelvis"][1][1] + 6)
    lw = tint(SATCHEL, L, .5)
    strap = [(shL[0] + 24, shL[1] - 12), (px - 34, py + 56), (cx_w + 20, wy - 40), (sat_c[0] - 30, sat_c[1] - 34)]
    # --- coat
    body = [P(T["d"], ct["b"]), crescent(T["d"], (22, 4), ct["s"], .9), soft_light(T["d"], L, (-150, 190, 300, 300), .06, .25, .1, .6)]
    op_ = spline([(px - 30, py - 30), (px + 30, py - 30), (cx_w + 14, py + 70), (cx_w + 2, py + 118), (cx_w - 2, py + 118), (cx_w - 14, py + 70)], closed=True, corners=(0, 1, 3, 4), tension=.5)
    body.append(P(op_, st["b"]) + clip_to(op_, crescent(op_, (6, 3), st["s"], .9) + tline([(px - 6, py + 20), (cx_w - 3, py + 110)], 6, st["s"], op=.5)
                + fold((px + 10, py + 30), (cx_w + 6, py + 90), 2.2, st["o"], -.1, .5)))
    for sd in (-1, 1):
        e = [(px + sd * 30, py - 26), (_lf(px, cx_w, .5) + sd * 22, py + 40), (cx_w + sd * 10, py + 90), (cx_w + sd * 3, py + 118), (cx_w + sd * 1.5, wy + 20), (cx_h + sd * 1.5, hem_y)]
        body.append(tline(e, 1.9, LINE, "even") + tline([(x - sd * 3, y) for x, y in e[1:]], 5, ct["o"], op=.5) + seam([(x - sd * 6.5, y + 1) for x, y in e[2:]], light(ct["b"], .25), .9, "3 2.2", .7))
    # belly: soft form shadow underneath, tension creases around the middle button
    body.append(_soft(cx_w - 4, wy + 14, 56, 38, ct["h"], .28) + tline([(cx_w - 46, wy + 52), (cx_w, wy + 62), (cx_w + 50, wy + 52)], 7, ct["o"], "lens", op=.55))
    body.append(fold((cx_w - 3, wy + 6), (cx_w - 34, wy - 4), 2.2, ct["o"], .2, .75) + fold((cx_w - 3, wy + 8), (cx_w - 33, wy + 22), 2.2, ct["o"], -.2, .75)
                + fold((cx_w + 3, wy + 6), (cx_w + 34, wy - 4), 2.2, ct["o"], -.2, .6) + fold((cx_w + 3, wy + 8), (cx_w + 33, wy + 22), 2.2, ct["o"], .2, .6))
    body.append(fold((px - 40, py + 70), (cx_w - 38, wy - 20), 2.6, ct["s"], .08, .7) + fold((px + 44, py + 66), (cx_w + 40, wy - 18), 2.6, ct["o"], -.08, .6)
                + fold((cx_h - 36, wy + 70), (cx_h - 50, hem_y - 6), 3.0, ct["s"], .05, .7) + fold((cx_h + 38, wy + 70), (cx_h + 50, hem_y - 6), 3.0, ct["o"], -.05, .6))
    # hip pockets: flap seams
    for sd in (-1, 1):
        pe = J["pelvis"][sd]
        a = (pe[0] - sd * 26, pe[1] + 4)
        body.append(seam([a, (a[0] + sd * 34, a[1] + 6), (a[0] + sd * 34, a[1] + 8)], light(ct["b"], .28), 1.0, None, .8)
                    + tline([a, (a[0] + sd * 36, a[1] + 8)], 1.4, ct["o"], "even", op=.8))
    body.append(tline([(T["left"][-1][0] - 2, hem_y - 5), (cx_h - 1, hem_y - 4), (T["right"][-1][0] + 2, hem_y - 5)], 2.6, ct["o"], "even", op=.6))
    o.append(outline(T["d"], 1.3) + P(T["d"], ct["b"]) + clip_to(T["d"], "".join(body)) + P(T["d"], stroke=LINE, sw=2.1))
    # satchel strap (over the coat) and pin
    o.append(clip_to(T["d"], tline(strap, 14, LINE, "even") + tline(strap, 11.4, lw, "even") + tline([(x - 2.4, y - 3) for x, y in strap], 1.3, light(lw, .3), "even", op=.7)
                     + seam([(x + 3, y + 3) for x, y in strap], light(lw, .4), 1, "3 3", .7)))
    for y in (py + 136, py + 176, wy + 16, wy + 56):
        o.append(_button(_lf(cx_w, cx_h, max(0, (y - wy) / (hem_y - wy))) + 2, y, .82, L))
    o.append(_hush_pin(px + 68, py + 54, 1.0, -10, L))
    # --- satchel on the viewer-right hip
    o.append(G(_satchel(L), sat_c[0] - 4, sat_c[1] + 40, .94, rot=7))
    # --- notebook hugged to the chest
    nb_c = (cx_w - 10, py + 132)
    o.append(G(_notebook(L), nb_c[0], nb_c[1], .88, rot=-5))
    # --- arms
    hs_ = .96
    elL, wrL = (shL[0] + 20, shL[1] + 176), (cx_w + 30, py + 184)
    elR, wrR = (shR[0] + 50, shR[1] + 132), (shR[0] + 62, shR[1] + 8)
    SL = {-1: sleeve(shL, elL, wrL, -1, k=1.0, ease=3.2, cuff=13.5), 1: sleeve(shR, elR, wrR, 1, k=1.0, ease=3.2, cuff=13.5)}
    for side in (-1, 1):
        S = SL[side]
        el = elL if side < 0 else elR
        lay = [P(S["d"], ct["b"], stroke=LINE, sw=2.0),
               clip_to(S["d"], crescent(S["d"], (8, 2), ct["s"], .92) + tline([S["axis"](.15), S["axis"](.9), S["axis"](1.3)], 5, ct["h"], "lens", op=.35)
                       + fold_fan(vadd(el, (-side * 6, -5)), -90 + side * 55 if side > 0 else -90 - 55, 3, 22, 34, ct["o"], 2.0, seed=40 + side, op=.6)
                       + fold(S["axis"](1.15), S["axis"](1.5), 2.0, ct["s"], .1, .7))]
        c0, c1 = _across(S, 1.8, 14.4, 13.6, side)
        lay.append(tline([c0, c1], 3.0, ct["o"], "even", op=.8) + tline([vadd(c0, (0, 3)), vadd(c1, (0, 3))], 1.4, g_["b"], "even", op=.95))
        lay.append(C(*lerp(c0, c1, .5), 2.2, g_["b"], stroke=LINE, sw=.8))
        if side > 0:
            lay.append(rim_light([S["d"]], L, op=.9, up=.15, half=px))
        o.append(_set_in(T, side, "".join(lay)))
    angL = _ang(elL, wrL)
    o.append(hand(wrL[0], wrL[1], "hold", -1, hs_, angL, SKIN, sk=sk, L=L))
    angR = _ang(elR, wrR)
    o.append(hand(wrR[0], wrR[1], "open", 1, hs_, angR + 8, SKIN, sk=sk, L=L))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965), 7.5 heads, broad and soft: the viewer-left arm hugs the overstuffed notebook to
    his chest, the viewer-right hand explains a theory, the satchel on his hip spills pages. Returns (svg, 1.04)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    H0 = contrapposto(heads=7.5)["H"]
    J = contrapposto(heads=7.5, weight=-1, tilt=4.0, sw=H0 * .76, hw=H0 * .6)
    Hp = _head_parts(X, L, body=False)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"])]
    o.append(_fig_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["neck"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    return "".join(o), 1.04
