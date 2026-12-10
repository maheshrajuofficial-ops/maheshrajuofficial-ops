"""Solenne Holloway (16), "the Ice Lantern": top student, rival, then partner.

One look (VARIANTS = [None]): long straight silver-white hair in a high ponytail tied with a careful black
bow, pale ice-blue eyes, a beauty mark under her LEFT eye (viewer right), the white-and-gold Beacon honors
uniform with a short shoulder cape, white gloves, tall white boots and the rapier Matins (lantern guard).
Endearing detail: one strand always escapes the ponytail by her cheek (viewer right).
The wind comes from the viewer's right: ponytail, cape and ribbon tails drift to the viewer's left.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#f4ecee"
HAIR, HAIR_HI = "#e7ebf3", "#ffffff"
HAIR_SH, HAIR_OC = "#93a4cc", "#6b7cae"     # cool blue-gray shadow targets (white hair must not go lavender-mud)
IRIS = "#8fd0ff"
BROW = "#62677f"
UNI, UNI_SH, UNI_OC = "#f3f1ec", "#9eabcd", "#6d7aa4"
GOLD, GOLD_D, GOLD_HI = "#d4a640", "#7c5718", "#f6dc8c"
RIBBON, RIBBON_HI = "#0d0d10", "#5a6690"
LINING = "#3f5a94"       # steel-blue cape / coat lining
BREECH = "#cfd5e3"       # pale gray-blue breeches (separates the legs from the white coat and boots)
ICE = "#bfe6ff"          # hard-light glow of Matins

PROFILE = dict(name="Solenne Holloway", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, uniform=UNI, gold=GOLD,
               ribbon=RIBBON, lining=LINING),
               notes="Beauty mark under her LEFT eye (viewer right). Escaped strand by the viewer-right cheek. "
                     "Ponytail, ribbon tails and cape drift to the viewer's LEFT. Rapier on her left hip (viewer right).")

EYE = dict(w=32, hu=13.2, hl=7.0, slant=3.6, r=12.3, lid=.1, lash=4.0, crease=5.0, flick=7.4, lashes=3)
TIE = (-3, -101)         # where the ponytail is tied (hidden behind the crown; the bow shows above it)


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


def _nrm(c):
    return [vperp(vnorm(vsub(c[min(i + 1, len(c) - 1)], c[max(i - 1, 0)]))) for i in range(len(c))]


def _lock(pts, w, exp=.55, belly=.35, n=14, wet=False, root_k=.55):
    """A long lock along a free-form spine through pts (root -> pointed tip). Returns a kit Clump, so
    hair_layer / clump_edges / clump_strands work on it. root_k = relative width at the root."""
    if wet:
        w, belly = w * .8, belly * .5
    c = resample(spline_pts(pts, n=8), n)
    hw = []
    for i in range(n + 1):
        t = i / n
        hw.append(w / 2 * (1 - t) ** exp * (1 + belly * math.sin(math.pi * t)) * min(1.0, root_k + (1 - root_k) * t / .22))
    ns = _nrm(c)
    left = [vadd(p, vmul(q, h)) for p, q, h in zip(c, ns, hw)]
    right = [vsub(p, vmul(q, h)) for p, q, h in zip(c, ns, hw)]
    keep = sorted(set(list(range(0, n - 2, 2)) + [n - 2, n - 1, n]))
    L_, R_ = [left[i] for i in keep], [right[i] for i in keep]
    poly = L_ + R_[::-1][1:]
    d = spline(poly, closed=True, corners=(len(L_) - 1,))
    return Clump(d, c, hw, pts[0], pts[-1], w)


def _white(base, L, sheen=.3):
    """Tones for white cloth: cool blue-gray shadows so white-on-white layers stay readable."""
    b = tint(base, L)
    s = mix(mix(b, tint(UNI_SH, L, .6), .52), L["shade"], .1)
    o = mix(mix(b, tint(UNI_OC, L, .6), .74), L["shade"], .2)
    return dict(b=b, s=s, o=o, h=mix(b, L["key"], sheen), ln=mix(LINE, o, .5))


def _gold(L):
    b = tint(GOLD, L, .45)
    return dict(b=b, s=mix(tint(GOLD_D, L, .45), L["shade"], .15), h=mix(tint(GOLD_HI, L, .3), L["key"], .2), o=mix(tint(GOLD_D, L, .4), "#000000", .35))


def _hair_tones(L, wet=False):
    hr = hair_tones(HAIR, L, HAIR_HI)
    b = hr["b"]
    if wet:   # soaked white hair goes translucent blue-gray, never dull gray
        b = hr["b"] = mix(b, tint("#a9b9dc", L, .6), .38)
    hr["s"] = mix(mix(b, tint(HAIR_SH, L, .6), .5), L["shade"], .1)
    hr["o"] = mix(mix(b, tint(HAIR_OC, L, .6), .74), L["shade"], .2)
    hr["line"] = mix(LINE, hr["o"], .42)       # inner separation lines: soft, never harsh black on white hair
    hr["strand"] = mix(b, hr["o"], .6)
    return hr


# ------------------------------------------------------------------ hair geometry
TAIL = {  # ponytail spine in the head frame: up out of the tie, over, then down the viewer's left on the wind
    "bust": [(-3, -101), (-27, -117), (-58, -109), (-86, -78), (-105, -28), (-118, 34), (-133, 98), (-150, 164), (-160, 238)],
    "full": [(-3, -101), (-27, -117), (-58, -109), (-86, -78), (-105, -28), (-116, 40), (-130, 124), (-146, 224), (-152, 326),
             (-142, 418), (-148, 486)],
}


def _tail(kind="bust", wet=False):
    base = TAIL[kind]
    n = len(base) - 1
    long = kind == "full"

    def var(dx, dy, cut=0, pw=1.6):
        pts = [(x + dx * (i / n) ** pw, y + dy * (i / n) ** pw) for i, (x, y) in enumerate(base)]
        return pts[:len(pts) - cut] if cut else pts

    N = 18 if long else 14
    return [
        _lock(var(-18, -52 if long else -44), 22, .5, .4, N, wet, .4),      # outer flyaway, shorter
        _lock(var(0, 0), 36, .42, .4, N, wet, .4),                           # main body
        _lock(var(22, 22 if long else 10), 26, .46, .4, N, wet, .4),         # inner
        _lock(var(10, -70 if long else -30, pw=2.2), 16, .5, .3, N, wet, .4),  # short inner layer
    ]


def _hair(wet=False, tail="bust"):
    W = wet
    H = {}
    H["tail"] = _tail(tail, W)
    H["tail_loose"] = [_lock([(-92, -62), (-112, -24), (-132, 14), (-154, 30), (-167, 22)], 5.0, .6, .2, 10, W),
                       _lock([(-116, 20), (-134, 62), (-154, 92), (-168, 96)], 4.2, .6, .2, 10, W)]
    # skull volume behind the face (hair is pulled up: nothing at the nape, the neck stays bare)
    H["dome"] = spline([(-48, 10), (-53, -24), (-50, -58), (-37, -84), (-16, -97), (6, -100), (28, -94), (45, -74),
                        (53, -38), (52, -4), (48, 10), (38, -6), (0, -14), (-38, -6)], closed=True)
    # crown: smooth mass pulled back toward the tie; its lower edge is the hairline
    H["front"] = spline([(-49, -4), (-54, -32), (-50, -60), (-36, -85), (-15, -98), (7, -101), (29, -95), (46, -75),
                         (54, -40), (51, -4), (45, -34), (31, -52), (9, -58), (-15, -56), (-36, -46), (-46, -30)], closed=True)
    # airy fringe from a part on her left (viewer right, x ~ +13); tips stop at the brows so the eyes stay clear
    H["bangs"] = [
        _cl((1, -91), (-46, 3), 33, .13, .03, wet=W),
        _cl((23, -91), (48, 1), 27, .14, .03, wet=W),
        _cl((7, -94), (-28, -13), 28, .09, .08, wet=W),
        _cl((18, -94), (34, -12), 23, .1, .06, wet=W),
        _cl((12, -95), (-5, -3), 19, .05, .12, wet=W),
        _cl((15, -95), (14, -16), 13, -.05, .1, wet=W),
    ]
    # long face-framing side locks in front of the ears
    H["side"] = [_lock([(-45, -48), (-50, -10), (-51, 34), (-47, 66), (-50, 88)], 18, .5, .3, 12, W, .7),
                 _lock([(46, -48), (50, -12), (50, 26), (46, 54), (47, 72)], 15, .5, .3, 12, W, .7),
                 _cl((-48, -40), (-60, 30), 9, .08, -.05, wet=W)]
    # the strand that always escapes the ponytail (viewer right, by the cheek) + two fine wisps
    H["loose"] = [_lock([(45, -36), (58, -16), (66, 8), (66, 28), (59, 39)], 5.4, .5, .25, 12, W, .8),
                  _cl((-30, -60), (-41, -6), 3.6, .06, -.1, wet=W)]
    H["flow"] = (TIE[0] + 4, TIE[1] - 2)
    return H


def _band(pts, w, notch=0.0):
    """Flat ribbon band along pts (even width); notch > 0 cuts a swallow-tail into the far end."""
    c = spline_pts(pts, n=6)
    ns = _nrm(c)
    left = [vadd(p, vmul(q, w / 2)) for p, q in zip(c, ns)]
    right = [vsub(p, vmul(q, w / 2)) for p, q in zip(c, ns)]
    left, right = simplify(left, .25), simplify(right, .25)
    end = [vsub(c[-1], vmul(vnorm(vsub(c[-1], c[-2])), notch))] if notch else []
    poly = left + end + right[::-1]
    k = len(left)
    cs = (0, k - 1, k, len(poly) - 1) if not notch else (0, k - 1, k, k + 1, len(poly) - 1)
    return spline(poly, closed=True, corners=cs)


def _bow(L, K=TIE, s=1.0, tails=True):
    """The black ribbon, tied in a careful bow: two neat loops, a knot and two swallow-tail ends that
    drift on the wind. Satin sheen + a cool edge so it reads on dark backgrounds."""
    b = tint(RIBBON, L, .4)
    hi = tint(RIBBON_HI, L, .4)
    edge = mix(b, hi, .55)
    kx, ky = 0, 0
    loops = [spline([(-1, 0), (-9, -17), (-27, -25), (-36, -15), (-27, -4), (-8, 2)], closed=True, corners=(0,)),
             spline([(1, 0), (8, -18), (25, -27), (35, -18), (28, -6), (8, 2)], closed=True, corners=(0,))]
    o = []
    if tails:
        t1 = _band([(-2, 1), (-16, 6), (-32, 0), (-48, 5), (-58, 1)], 7.5, 5)
        t2 = _band([(-1, 3), (-12, 14), (-26, 15), (-38, 25), (-50, 23)], 7, 5)
        for t in (t1, t2):
            o.append(P(t, b, stroke=edge, sw=1.1) + clip_to(t, tline([(-8, 6), (-24, 6), (-42, 8)], 2.2, hi, op=.55)))
    for i, lp in enumerate(loops):
        s_ = -1 if i == 0 else 1
        o.append(P(lp, b, stroke=edge, sw=1.2))
        o.append(clip_to(lp, tline([(s_ * 8, -12), (s_ * 20, -21), (s_ * 31, -17)], 3.0, hi, op=.8)
                         + tline([(s_ * 6, -3), (s_ * 16, -9), (s_ * 26, -9)], 3.4, "#000000", op=.55)
                         + tline([(s_ * 12, -4), (s_ * 22, -6)], 1.0, hi, op=.5)))
    knot = spline([(-5.5, -5), (5.5, -5.5), (6.5, 4), (-6, 4.5)], closed=True, tension=.5)
    o.append(P(knot, b, stroke=edge, sw=1.2) + tline([(-3, -3), (0, -3.6), (3, -3)], 1.4, hi, op=.8))
    return G("".join(o), K[0], K[1], s)


def _hair_back(Hh, hr, L, occl=()):
    tl = Hh["tail"] + Hh["tail_loose"]
    ds = [c.d for c in tl]
    o = [outline(ds + [Hh["dome"]], 1.3)]
    o.append(hair_layer(Hh["tail"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(5, 3), line=hr["line"], span=(.3, 1)))
    o.append(hair_layer(Hh["tail_loose"], hr["b"], .8, 0, line=hr["line"], span=(.2, 1)))
    # depth: the tail is behind the head (darker near it), brighter where the wind lifts it
    gid = uid("tg")
    inner = [f"<defs>{lin(gid, [(0, hr['o'], .5), (.3, hr['s'], .25), (.6, hr['s'], 0), (1, hr['s'], .3)])}</defs>"
             + R(-200, -130, 200, 640, f"url(#{gid})")]
    for c in Hh["tail"][:3]:
        inner.append(clump_strands(c, hr["strand"], (-.4, .1, .45), 1.0, (.12, .9), .7))
        inner.append(clump_strands(c, "#ffffff", (-.15,), 1.6, (.2, .6), .8))
    o.append(clip_to([c.d for c in Hh["tail"]], "".join(inner)))
    o.append(P(Hh["dome"], hr["o"]))
    o.append(rim_light([Hh["dome"]], L, occl=occl, op=.8, half=10))
    o.append(_bow(L, s=1.2))
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["side"] + Hh["bangs"]
    allc = pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in pieces]
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.25)]
    o.append(P(Hh["front"], hr["b"]))
    fx, fy = Hh["flow"]
    # crown: form shadow on the side away from the key light, strands pulled back toward the tie
    crown = [crescent([Hh["front"]], (12, 3), hr["s"], .8)]
    for x, y in ((-50, -36), (-44, -58), (-30, -76), (-12, -84), (30, -82), (44, -64), (51, -40)):
        crown.append(tline([lerp((fx, fy), (x, y), .22), lerp((fx, fy), (x, y), .65), (x, y)], 1.1, hr["strand"], op=.75))
    crown.append(tline([(-46, -30), (-36, -46), (-15, -56), (9, -58), (31, -52), (45, -34)], 9, hr["s"], "even", op=.5))
    o.append(clip_to(Hh["front"], "".join(crown)))
    soft = mix(hr["b"], hr["s"], .8)
    o.append(hair_layer(Hh["side"], hr["b"], 1.0, 0, shadow=soft, edge=(4, 3), line=hr["line"], span=(.1, 1)))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.0, 0, shadow=soft, edge=(3, 3.5), line=hr["line"], span=(.18, 1)))
    o.append(hair_layer(Hh["loose"], hr["b"], .8, 0, line=hr["line"], span=(.05, 1)))
    # gloss: a soft cool band under a broken white ring (white hair shows its ring as the gap in the shading)
    ring = angel_ring(0, -34, 50, 40, 206, 334, 17, 15, 3.6, hr["s"], flow=Hh["flow"], seed=7, op=.7, jag=.7)
    ring += angel_ring(0, -40, 47, 40, 212, 328, 11, 9, 2.6, "#ffffff", flow=Hh["flow"], seed=4, op=.95, band=False)
    o.append(clip_to(mass, ring))
    for c in Hh["bangs"][:5]:
        o.append(clump_strands(c, hr["strand"], (-.28,), .8, (.3, .86), .6))
    for c in Hh["side"][:2]:
        o.append(clump_strands(c, hr["strand"], (-.3, .25), .85, (.1, .85), .8))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["side"], "#ffffff", seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["side"], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ face
def _soft(cx, cy, rx, ry, col, op):
    """Soft spot without a blur filter (radial gradient): no filter-region banding at 5x."""
    gid = uid("sg")
    return f"<defs>{rad(gid, [(0, col, op), (.55, col, op * .55), (1, col, 0)])}</defs>" + E(cx, cy, rx, ry, f"url(#{gid})")


def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65)]
    inner.append(crescent(fd, (9, 2), sk["s"], .85))                      # shaded side plane
    inner.append(P(spline([(46, 14), (37, 28), (30, 44), (22, 58), (36, 50), (46, 32)], closed=True), sk["s"], op=.5))
    for s in (-1, 1):                                                     # soft sockets under the brow
        inner.append(_soft(s * (F["ix"] + 14), F["eye_y"] - 10, 19, 9, sk["s"], .36 if s < 0 else .55))
    inner.append(clip_to(f"M -80,-140 L 80,-140 L 80,{F['eye_y'] - 4} L -80,{F['eye_y'] - 4} Z",
                         hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["s"], (2, 6), .8)))
    for s in (-1, 1):                                                     # life: faint warmth on cheeks and nose
        inner.append(_soft(s * (F["ix"] + 18), F["eye_y"] + 23, 21, 12, "#ff8a94", .2))
    inner.append(_soft(1, F["nose"] + 1, 7, 4.5, "#ff8a94", .26))
    if X.get("blush"):
        inner.append(blush(F, sk))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS)]
    o.append(nose(F, sk, L, .82))
    my = F["mouth"]
    if X["mouth"] in ("flat", "tiny", "smile", "smirk", "frown"):         # a hint of lip colour
        o.append(_soft(0, my + 3.4, 8, 4, mix(sk["lip"], "#d8707e", .45), .8))
    o.append(mouth(X["mouth"], F, sk, L, .8))
    # beauty mark under her left eye (viewer right)
    o.append(C(F["ix"] + Pm["w"] * .7, F["eye_y"] + Pm["hl"] + 7.4, 1.25, mix(LINE, sk["o"], .2)))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, .8, 1)
        o.append(sludge(cx - 1, cy + 1, 24, side=1))
    return "".join(o)


def _brows(F, X, Pm, L, over_hair):
    """Thin silver-gray brows. Signature default (no brow key): composed, with her left brow (viewer right)
    raised by a hair. Drawn under the fringe at full strength and again over it, see-through."""
    col = tint(BROW, L, .4)
    if X["brow"]:
        sh = brow_pair(F, Pm, X["brow"], col, 3.0, .9, 8.0)
    else:
        sh = (brow(-1, Pm, -F["ix"], F["eye_y"] + .6, "sharp", col, 3.0, .9, 8.0)
              + brow(1, Pm, F["ix"], F["eye_y"] - 2.4, "soft", col, 3.0, .9, 8.0))
    return sh if not over_hair else f'<g opacity=".38">{sh}</g>'


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-39, -24, .9))
    return "".join(o)


# ------------------------------------------------------------------ uniform details
def _lantern_button(x, y, s=1.0, L=None):
    """Small gold lantern button (the academy's motif)."""
    g_ = _gold(L or LIT_DEFAULTS)
    b = g_["b"]
    g = (P("M -3.4,-6.6 Q 0,-10 3.4,-6.6 Z", b, stroke=LINE, sw=.9) +
         P("M -4.4,-6.4 L 4.4,-6.4 L 5.2,4.4 L -5.2,4.4 Z", b, stroke=LINE, sw=1.0) +
         P("M -2,-4.2 L 2,-4.2 L 2.4,2.2 L -2.4,2.2 Z", "#f4fbff") +
         P("M -5.6,4.4 L 5.6,4.4 L 4.4,7.2 L -4.4,7.2 Z", g_["s"], stroke=LINE, sw=.9) +
         P("M -3.6,-5.6 L -4.2,3.4", stroke=g_["h"], sw=1, op=.9))
    return G(g, x, y, s)


def _clasp(x, y, s=1.0, L=None):
    """Throat clasp: a tiny gold lantern holding an ice-blue light (the Ice Lantern)."""
    L = L or LIT_DEFAULTS
    g_ = _gold(L)
    ice = tint(ICE, L, .3)
    g = (C(0, 1, 10, ice, op=.3, flt="blur6") +
         P("M 0,-11.5 L 6.2,-6 L 6.2,5 L 0,10.5 L -6.2,5 L -6.2,-6 Z", g_["b"], stroke=LINE, sw=1.3) +
         P("M 0,-7 L 3.4,-3.8 L 3.4,3.2 L 0,6.4 L -3.4,3.2 L -3.4,-3.8 Z", ice, stroke=g_["s"], sw=.7) +
         P("M 0,-5 L 1.6,-2.6 L 0,3.6 L -1.6,-2.6 Z", "#ffffff", op=.95, flt="glow") +
         P("M -4.6,-5.6 L -4.6,4", stroke=g_["h"], sw=1.1, op=.9) + C(0, -12.6, 1.6, g_["b"], stroke=LINE, sw=.8))
    return G(g, x, y, s)


def _honors_pin(x, y, s=1.0, rot=0, L=None):
    """Beacon honors pin: a small gold sunburst with a lantern window (no text)."""
    L = L or LIT_DEFAULTS
    g_ = _gold(L)
    rays = "".join(f"M {math.cos(a) * 5:.1f},{math.sin(a) * 5:.1f} L {math.cos(a) * 10.5:.1f},{math.sin(a) * 10.5:.1f} "
                   for a in [k * math.tau / 8 for k in range(8)])
    g = (P(rays, stroke=LINE, sw=3.2) + P(rays, stroke=g_["b"], sw=1.8) +
         C(0, 0, 6, g_["b"], stroke=LINE, sw=1.1) + P("M -2.2,-3 L 2.2,-3 L 2.6,3 L -2.6,3 Z", tint(ICE, L, .3)) +
         P("M -3.6,-3.4 Q -4.6,0 -3.6,3", stroke=g_["h"], sw=1, op=.9))
    return G(g, x, y, s, rot=rot)


def _trim(pts, L, w=4.6, op=1.0, line=True):
    """Gold braid band along a curve: body, dark lower edge, light upper edge."""
    g_ = _gold(L)
    o = tline(pts, w, g_["b"], "even", op=op)
    o += tline([(x + .2, y + w * .32) for x, y in pts], w * .3, g_["s"], "even", op=.85)
    o += tline([(x - .2, y - w * .3) for x, y in pts], w * .22, g_["h"], "even", op=.9)
    return o


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .4)])}</defs>" + R(-200, 180, 400, 100, f"url(#{gid})"))


# cape halves in the head frame (her shoulder cape; the viewer-left half lifts a little on the wind)
CAPE_L = [(-2, 107), (-25, 99), (-60, 104), (-102, 119), (-133, 141), (-149, 176), (-166, 214), (-142, 228), (-108, 232),
          (-70, 236), (-44, 232), (-37, 224), (-22, 168), (-7, 124)]
CAPE_R = [(2, 107), (25, 99), (60, 104), (101, 119), (130, 142), (143, 178), (150, 222), (120, 232), (84, 238), (50, 236),
          (38, 226), (23, 168), (7, 124)]


def _neck_layers(F, sk, L, X, nsvg, nd):
    """Head-frame pieces around the neck shared by the bust and the figure: back (collar inside), neck,
    front (standing collar with gold piping + the lantern clasp)."""
    ut = _white(UNI, L)
    g_ = _gold(L)
    o = dict(back="", neck=nsvg, front="")
    o["back"] = P(spline([(-28, 70), (-17, 64), (0, 62), (17, 64), (28, 70), (31, 92), (-31, 92)], closed=True), ut["o"], stroke=LINE, sw=1.6)
    col = spline([(-29, 71), (-23, 77), (-12, 86), (-3, 92), (0, 99), (3, 92), (12, 86), (23, 77), (29, 71), (32, 84), (34, 100),
                  (20, 107), (0, 110), (-20, 107), (-34, 100), (-32, 84)], closed=True, corners=(0, 4, 8))
    f = [P(col, ut["b"], stroke=LINE, sw=1.9),
         clip_to(col, crescent(col, (7, 3), ut["s"], .9) + tline([(-30, 96), (0, 106), (30, 96)], 4, ut["s"], "even", op=.5)
                 + _trim([(-28, 73.5), (-22, 79.5), (-11.5, 88), (-2.5, 94.5)], L, 3.4) + _trim([(2.5, 94.5), (11.5, 88), (22, 79.5), (28, 73.5)], L, 3.4)
                 + tline([(-33, 101), (-20, 106), (0, 109), (20, 106), (33, 101)], 2.2, g_["b"], "even", op=.95)),
         tline([(0, 98), (0, 110)], 1.2, LINE), rim_light([col], L, occl=[nd], op=.85, half=0), _clasp(0, 113, .92, L)]
    o["front"] = "".join(f)
    return o


def _bust_torso(F, sk, L, X):
    """Jacket + shoulder cape over the bust silhouette (head frame, to y=270)."""
    B = bust_base(F, sk, L, "f", skin=False)
    bd = B["body_d"]
    ut = _white(UNI, L)
    g_ = _gold(L)
    o = [outline(bd, 1.3), P(bd, ut["b"])]
    sh = [crescent(bd, (22, 6), ut["s"], .95)]
    # the jacket under the cape sits in the cape's shadow
    sh.append(P(spline([(-40, 96), (40, 96), (46, 226), (60, 250), (-60, 250), (-46, 226)], closed=True), ut["s"], op=.75))
    for s_ in (-1, 1):
        ax = s_ * B["arm_x"]
        sh.append(tline([(ax + s_ * 6, 216), (ax - s_ * 2, 240), (ax - s_ * 4, 278)], 1.5, LINE, op=.85))
        sh.append(tline([(ax + s_ * 10, 220), (ax, 246), (ax - s_ * 3, 278)], 12, ut["s"], op=.7))
    sh.append(tline([(0, 110), (-.5, 278)], 1.5, LINE, op=.85))
    sh.append(tline([(-13, 232), (-15, 278)], 1.2, g_["b"], "even", op=.9) + tline([(13, 232), (15, 278)], 1.2, g_["b"], "even", op=.9))
    o.append(clip_to(bd, "".join(sh)))
    for y in (150, 186, 222, 258):
        o.append(_lantern_button(0, y, .95, L))
    # cape
    cl, cr = spline(CAPE_L, closed=True, corners=(0, 6, 10, 11)), spline(CAPE_R, closed=True, corners=(0, 6, 9, 10))
    lin_ = tint(LINING, L, .6)
    o.append(P(spline([(-146, 200), (-166, 214), (-148, 236), (-120, 240), (-128, 214)], closed=True), mix(lin_, "#000000", .25), stroke=LINE, sw=1.6))
    for d, s_, pts in ((cl, -1, CAPE_L), (cr, 1, CAPE_R)):
        o.append(outline(d, 1.2) + P(d, ut["b"]))
        det = [crescent(d, (16, 5), ut["s"], .9) if s_ > 0 else crescent(d, (10, 4), ut["s"], .7),
               soft_light(d, L, (-180, 90, 360, 160), .5, .3, .1, .6)]
        # folds falling from the shoulder point; the windward half ripples more
        if s_ < 0:
            det += [fold((-102, 128), (-124, 226), 5.0, ut["s"], .06, .9), fold((-76, 118), (-84, 230), 3.6, ut["s"], -.04, .7),
                    fold((-130, 150), (-156, 214), 5.0, ut["s"], .1, .9), fold((-50, 112), (-56, 228), 2.8, ut["s"], .03, .6),
                    tline([(-30, 101), (-62, 107), (-100, 121), (-128, 140)], 1.1, ut["o"], op=.5)]
        else:
            det += [fold((100, 128), (116, 230), 5.0, ut["o"], -.05, .7), fold((74, 118), (82, 234), 3.6, ut["s"], .04, .8),
                    fold((126, 150), (142, 218), 4.6, ut["o"], -.08, .7), fold((48, 112), (54, 230), 2.8, ut["s"], -.03, .6),
                    tline([(30, 101), (62, 107), (100, 121), (126, 140)], 1.1, ut["o"], op=.5)]
        # gold braid: front edge + hem, then a fine inner line
        if s_ < 0:
            edge = [(-7, 124), (-22, 168), (-37, 222)]
            hemp = [(-41, 229), (-70, 233), (-108, 229), (-142, 225), (-162, 212)]
        else:
            edge = [(7, 124), (23, 168), (38, 224)]
            hemp = [(47, 233), (84, 235), (120, 229), (147, 219)]
        det.append(_trim([(x + s_ * 3.6, y) for x, y in edge], L, 5.6))
        det.append(_trim([(x, y - 3.6) for x, y in hemp], L, 5.6))
        det.append(tline([(x + s_ * 11, y) for x, y in edge], 1.1, g_["b"], "even", op=.9))
        det.append(tline([(x, y - 11) for x, y in hemp], 1.1, g_["b"], "even", op=.9))
        o.append(clip_to(d, "".join(det)) + P(d, stroke=LINE, sw=1.9))
    o.append(_honors_pin(-66, 150, 1.0, -8, L))
    # aiguillette: two gold cords from her left shoulder knot to the clasp
    o.append(cord([(98, 121), (78, 150), (44, 158), (14, 132), (4, 116)], g_["b"], 2.0, g_["h"]))
    o.append(cord([(98, 121), (86, 164), (48, 180), (16, 150), (5, 120)], g_["b"], 2.0, g_["h"]))
    o.append(C(98, 121, 5.2, g_["b"], stroke=LINE, sw=1.2) + C(96.6, 119.6, 1.8, g_["h"], op=.9))
    o.append(rim_light([bd, cr], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o), B


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True, tail="bust"):
    sk = skin_tones(SKIN, L)
    hr = _hair_tones(L, X.get("wet"))
    F = face_shape("teen_f", jaw=.95, length=1.0)
    Pm = eye_params("fierce_f", **EYE)
    Pm["lid"] += X.get("_lid", 0)
    Hh = _hair(X.get("wet"), tail)
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 116, scm=9)
    ears = [ear(s_, F, sk, L, .95) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"])
    out["torso"] = _bust_torso(F, sk, L, X)[0] if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, _soft(-ex - 5, et + 4, 11, 10, "#ff8a94", .32) + _soft(ex + 5, et + 4, 11, 10, "#ff8a94", .32)))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.1))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_brows(F, X, Pm, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


def _expr(expr):
    """Signature default: cool and composed - level lids, closed mouth, the faintest raised brow.
    Keys the caller passes always win."""
    X = norm_expr(expr, brow=None, mouth="flat")
    given = expr or {}
    X["_lid"] = .06 if given.get("eyes") is None else 0.0
    return X


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~68, hair top ~-114 (bow to -128). body=True draws the bust to y=270.
    part: "all" | "back" (ponytail, bow, skull behind the head) | "front" (everything else)."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    back = H["back"]
    if part == "back":
        return back
    front = (H["nback"] + H["neck"] + H["torso"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else back + front


# ------------------------------------------------------------------ figure
def _hf(J, svg):
    """Place a head-frame layer on the figure."""
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _ang(a, b):
    """hand() rotation that points the hand from a toward b."""
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _set_in(T, side, content):
    """Clip a sleeve below the torso's shoulder line so a set-in sleeve continues the shoulder."""
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    dv = vsub(D, A)
    A2, D2 = vsub(A, vmul(dv, 3)), vadd(D, vmul(dv, 3))
    region = f"M {A2[0]:.1f},{A2[1]:.1f} L {D2[0]:.1f},{D2[1]:.1f} L {D2[0]:.1f},{D2[1] + 1400:.1f} L {A2[0]:.1f},{A2[1] + 1400:.1f} Z"
    return clip_to(region, content)


def _prof_from(prof, u0, k, ease):
    """A leg profile cut to start at u0 (for boot shafts), scaled and eased."""
    w0 = prof[0][1]
    for (ua, wa), (ub, wb) in zip(prof, prof[1:]):
        if ua <= u0 <= ub:
            w0 = wa + (wb - wa) * (u0 - ua) / (ub - ua)
    return [(u0, w0 * k + ease)] + [(u, w * k + ease) for u, w in prof if u > u0 + .03]


def _across(S, u, wo, wi, side):
    """Outer and inner points of a limb at u, at half-widths wo / wi."""
    a, n = S["axis"](u), vperp(S["tangent"](u))
    return vadd(a, vmul(n, -side * wo)), vadd(a, vmul(n, side * wi))


def _rapier(L, length=262):
    """Matins in its scabbard. Local frame: pommel centre (0,0), the blade runs along +y.
    Slender white-gold hilt whose guard is a small lantern holding hard white light."""
    g_ = _gold(L)
    wt = _white(UNI, L)
    ice = tint(ICE, L, .3)
    o = []
    y0 = 70                                         # scabbard mouth
    sc = spline([(-6.5, y0), (6.5, y0), (5.6, y0 + length * .5), (3.6, y0 + length - 16), (0, y0 + length), (-3.6, y0 + length - 16),
                 (-5.6, y0 + length * .5)], closed=True, corners=(0, 1, 4))
    o.append(P(sc, wt["b"], stroke=LINE, sw=1.7) + clip_to(sc, crescent(sc, (4, 0), wt["s"], .95)
             + tline([(-.6, y0 + 22), (-.4, y0 + length - 34)], 1.1, g_["b"], "even", op=.9)
             + R(-8, y0, 16, 20, g_["b"]) + R(-8, y0 + 17, 16, 2.4, g_["s"]) + R(-8, y0 + length - 30, 16, 32, g_["b"])
             + R(-8, y0 + length - 31, 16, 2.4, g_["s"]) + R(-8, y0 + 96, 16, 7, g_["b"]) + R(-8, y0 + 101.5, 16, 1.8, g_["s"])
             + tline([(-3.6, y0 + 2), (-3.2, y0 + length - 6)], 1.4, g_["h"], "even", op=.7)) + P(sc, stroke=LINE, sw=1.7))
    # quillons + knuckle bow
    o.append(P("M -19,63 Q -10,69 0,66 Q 10,69 19,63", stroke=LINE, sw=5.4) + P("M -19,63 Q -10,69 0,66 Q 10,69 19,63", stroke=g_["b"], sw=3)
             + C(-19.5, 62.5, 3, g_["b"], stroke=LINE, sw=1.1) + C(19.5, 62.5, 3, g_["b"], stroke=LINE, sw=1.1))
    o.append(P("M 12,60 C 22,44 20,16 6,3", stroke=LINE, sw=4.2) + P("M 12,60 C 22,44 20,16 6,3", stroke=g_["b"], sw=2.1))
    # grip: white leather, gold wire
    o.append(R(-3.4, 4, 6.8, 32, wt["b"], rx=2, stroke=LINE, sw=1.3)
             + P("M -3.4,10 L 3.4,13 M -3.4,16 L 3.4,19 M -3.4,22 L 3.4,25 M -3.4,28 L 3.4,31", stroke=g_["b"], sw=1.2))
    # lantern guard
    cage = "M -6,34 L 6,34 L 10.5,40 L 10.5,58 L 6,65 L -6,65 L -10.5,58 L -10.5,40 Z"
    o.append(C(0, 49, 20, ice, op=.38, flt="blur6"))
    o.append(P(cage, g_["b"], stroke=LINE, sw=1.5) + P("M -6.6,41.5 L 6.6,41.5 L 6.6,57 L -6.6,57 Z", ice)
             + P("M 0,43 L 2.6,48 L 0,56 L -2.6,48 Z", "#ffffff", flt="glow")
             + P("M -2.2,41.5 L -2.2,57 M 2.2,41.5 L 2.2,57", stroke=g_["s"], sw=1) + P("M -8.6,40 L -8.6,57", stroke=g_["h"], sw=1.2, op=.9))
    # pommel
    o.append(P("M 0,-10 C 6,-8 8,-2 6.5,3 L -6.5,3 C -8,-2 -6,-8 0,-10 Z", g_["b"], stroke=LINE, sw=1.4) + C(0, -11.5, 2.2, g_["b"], stroke=LINE, sw=1)
             + P("M -4,-6 Q -5.4,-2 -4.4,1", stroke=g_["h"], sw=1.2, op=.9) + R(-5, 3, 10, 2.6, g_["s"], stroke=LINE, sw=.9))
    return "".join(o)


def _pommel_local(L):
    g_ = _gold(L)
    return (P("M 0,-10 C 6,-8 8,-2 6.5,3 L -6.5,3 C -8,-2 -6,-8 0,-10 Z", g_["b"], stroke=LINE, sw=1.4) + C(0, -11.5, 2.2, g_["b"], stroke=LINE, sw=1)
            + P("M -4,-6 Q -5.4,-2 -4.4,1", stroke=g_["h"], sw=1.2, op=.9))


def _boot_foot(x, y, side, s, L):
    """Foot of her riding boot in slight 3/4 (toe turned out to `side`): slim ankle, pointed toe, low heel.
    (x, y) = ankle centre, ground at y + 36*s. Returns (svg, world-space silhouette points are not needed)."""
    ut = _white(UNI, L, .45)
    g_ = _gold(L)
    up = spline([(-10.5, -10), (10.5, -10), (12, 1), (17, 11.5), (25, 20.5), (33, 27), (38.5, 31.4), (36.5, 34.6), (24, 34.8), (8, 34.6),
                 (-1, 32.6), (-7, 33.6), (-14, 33.4), (-14.8, 22), (-13.2, 8), (-11, -2)], closed=True, corners=(0, 1, 6, 12))
    heel = "M -14.4,29 L -5.4,31 L -6.2,36 L -13.6,36 Z"
    sole = spline([(-6, 33.4), (8, 34.4), (24, 34.6), (37.6, 33.6), (38.6, 35.4), (24, 36.4), (6, 36.2), (-6, 35.4)], closed=True, corners=(0, 3, 4, 7))
    o = [P(heel, g_["s"], stroke=LINE, sw=1.2), P(up, ut["b"], stroke=LINE, sw=1.8),
         clip_to(up, crescent(up, (-4.5, -3) if False else (5, 4), ut["s"], .9)
                 + tline([(2, -4), (9, 9), (19, 19), (29, 26)], 3.4, "#ffffff", "lens", op=.8)
                 + tline([(-12, 24), (-2, 27), (8, 30)], 1.4, ut["o"], op=.55)
                 + P(spline([(26, 20), (30.5, 27.5), (29, 36), (42, 36), (42, 24)], closed=True), g_["b"])
                 + tline([(26, 20), (30.5, 27.5), (29.6, 35)], 1.2, LINE, "even", op=.9)
                 + tline([(31, 25), (36, 29.6)], 1.2, g_["h"], op=.9)),
         P(sole, g_["o"], stroke=LINE, sw=.9)]
    return G("".join(o), x, y, s, sx=side * s)


def _boot(J, side, L):
    """Tall white boot: shaped shaft from above the knee, a slanted gold-braided cuff, gold ankle strap."""
    ut = _white(UNI, L, .45)
    g_ = _gold(L)
    hip, kn, an = J["hip"][side], J["knee"][side], J["ankle"][side]
    u0, s = .8, 1.22
    gy = 965 + (J["H"] * .025 if side != J["weight"] else 0)
    ax = an[0] + side * 3
    po = [q for q in _prof_from(LEG_OUT, u0, .9, 3.0) if q[0] < 1.9] + [(2, 13.2)]
    pi = [q for q in _prof_from(LEG_IN, u0, .9, 3.0) if q[0] < 1.8] + [(2, 12.6)]
    S = limb([hip, kn, (ax, gy - 36 * s - 6)], po, pi, side)
    o = [_boot_foot(ax, gy - 36 * s, side, s, L)]
    kx, ky = kn
    det = [crescent(S["d"], (8, 0), ut["s"], .95),
           tline([S["axis"](u0 + .08), vadd(S["axis"](1.3), (-side * 5, 0)), vadd(S["axis"](1.88), (-side * 2, 0))], 5.0, "#ffffff", "lens", op=.75),
           fold((kx - 13, ky - 2), (kx + 11, ky + 4), 2.0, ut["s"], .12, .8), fold((kx - 9, ky + 9), (kx + 13, ky + 13), 1.6, ut["s"], -.1, .6),
           fold(vadd(an, (-13, -40)), vadd(an, (10, -31)), 2.4, ut["s"], .15, .85), fold(vadd(an, (12, -24)), vadd(an, (-8, -16)), 2.2, ut["o"], -.15, .7),
           tline([vadd(S["axis"](u0 + .1), (side * 12, 0)), vadd(S["axis"](1.3), (side * 13, 0)), vadd(S["axis"](1.9), (side * 8, 0))], 1.0, ut["o"], op=.5)]
    o.append(P(S["d"], ut["b"], stroke=LINE, sw=2) + clip_to(S["d"], "".join(det)))
    a0, a1 = _across(S, 1.965, 13.6, 13.0, side)
    o.append(tline([a0, vadd(lerp(a0, a1, .5), (0, 2)), a1], 4.0, g_["b"], "even") + tline([vadd(a0, (0, 2)), vadd(lerp(a0, a1, .5), (0, 4)), vadd(a1, (0, 2))], 1.1, g_["s"], "even")
             + C(lerp(a0, a1, .3)[0], lerp(a0, a1, .3)[1] + 1.4, 2.1, g_["h"], stroke=LINE, sw=.8))
    # cuff: high on the outside, sweeping down to the inner knee
    t0 = _across(S, u0 - .13, 25.5, 0, side)[0]
    t1 = _across(S, u0 + .03, 0, 22.6, side)[1]
    b0, b1 = _across(S, u0 + .08, 24.6, 22.2, side)
    cuff = spline([t0, vadd(lerp(t0, t1, .5), (0, -3)), t1, b1, vadd(lerp(b0, b1, .5), (0, 3)), b0], closed=True, corners=(0, 2, 3, 5))
    o.append(P(cuff, ut["b"], stroke=LINE, sw=1.9) + clip_to(cuff, crescent(cuff, (7, 0), ut["s"], .9)
             + _trim([vadd(t0, (0, 3.6)), vadd(lerp(t0, t1, .5), (0, .8)), vadd(t1, (0, 3.6))], L, 4.4)
             + tline([vadd(b0, (0, -2.4)), vadd(lerp(b0, b1, .5), (0, .8)), vadd(b1, (0, -2.4))], 1.2, g_["b"], "even")))
    return "".join(o), [S["d"], cuff]


def _cape_half(J, S, side, wind):
    """Points of one half of the shoulder cape over sleeve S (figure frame). Returns (points, corner indices)."""
    px, py = J["pit"]

    def out(u, w):
        return _across(S, u, w, 0, side)[0]

    sh = J["sh"][side]
    corner = vadd(out(.78, 29 + wind * 13), (0, -wind * 9))
    front = (px + side * 29, py + 124)
    pts = [(px + side * 1.5, py + 3), (px + side * 22, py - 6), (sh[0] - side * 30, sh[1] - 21), (sh[0] + side * 1, sh[1] - 15),
           out(.1, 26.5), out(.34, 28 + wind * 2), out(.58, 28.5 + wind * 7), corner,
           vadd(lerp(corner, front, .34), (0, 10 + wind * 3)), vadd(lerp(corner, front, .7), (0, 10)), front,
           (px + side * 19, py + 78), (px + side * 9, py + 34)]
    return pts, (0, 7, 10)


def _skirt_panel(J, T, side, hem_y, cx_w, cx_h, wy):
    """One front panel of the coat skirt: from the belt, flaring over the hip to a curved hem; the front
    edges part below the belt. The viewer-left panel flicks out on the wind."""
    w = T["left"][6] if side < 0 else T["right"][6]
    pe = J["pelvis"][side]
    if side < 0:
        return [(w[0] - 3, wy - 6), (pe[0] - 9, pe[1] - 34), (pe[0] - 22, pe[1] + 26), (pe[0] - 40, hem_y - 4), (pe[0] - 50, hem_y + 9),
                (pe[0] - 24, hem_y + 12), (cx_h - 58, hem_y + 4), (cx_h - 40, hem_y - 9), (cx_h - 15, 486), (cx_w - 2, wy + 12)], (0, 4, 7, 9)
    return [(w[0] + 3, wy - 6), (pe[0] + 9, pe[1] - 34), (pe[0] + 19, pe[1] + 26), (pe[0] + 27, hem_y - 2), (pe[0] + 30, hem_y + 8),
            (pe[0] + 8, hem_y + 12), (cx_h + 62, hem_y + 5), (cx_h + 44, hem_y - 7), (cx_h + 17, 486), (cx_w + 2, wy + 12)], (0, 4, 7, 9)


def _body(J, X, L, sk):
    H = J["H"]
    ut = _white(UNI, L)
    bt = _white(BREECH, L, .15)
    g_ = _gold(L)
    lin_ = tint(LINING, L, .6)
    px, py = J["pit"]
    o = []
    hem_y = J["crotch"][1] + H * .4
    T = torso_shape(J, ease=3, k=.95, waist_k=.8)
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    pl, pr = J["pelvis"][-1], J["pelvis"][1]
    # coat tails behind the legs: the blue lining shows through the front opening and below the front panels
    tails = spline([(pl[0] + 6, 470), (pr[0] - 6, 472), (pr[0] + 22, hem_y + 10), (pr[0] + 26, hem_y + 50), (cx_h + 20, hem_y + 36), (cx_h + 2, hem_y - 30),
                    (cx_h - 20, hem_y + 38), (pl[0] - 50, hem_y + 54), (pl[0] - 32, hem_y + 6)], closed=True, corners=(3, 5, 7))
    lt = dict(b=mix(lin_, "#000000", .12), s=mix(lin_, "#000000", .42))
    o.append(P(tails, lt["b"], stroke=LINE, sw=1.8) + clip_to(tails, crescent(tails, (12, 0), lt["s"], .9)
             + fold((pl[0] - 10, hem_y - 40), (pl[0] - 34, hem_y + 46), 3, lt["s"], .05, .8) + fold((pr[0] + 4, hem_y - 40), (pr[0] + 18, hem_y + 44), 3, lt["s"], -.05, .8)
             + tline([(pl[0] - 48, hem_y + 49), (cx_h - 20, hem_y + 33)], 1.6, g_["b"], "even", op=.9) + tline([(cx_h + 20, hem_y + 31), (pr[0] + 25, hem_y + 45)], 1.6, g_["b"], "even", op=.9)))
    # breeches (pelvis block + legs)
    legs = []
    below = f"M -400,{wy:.1f} H 400 V 1200 H -400 Z"
    o.append(clip_to(below, P(T["d"], bt["b"], stroke=LINE, sw=2) + crescent(T["d"], (14, 0), bt["s"], .9)))
    for side in (-1, 1):
        Lg = leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, .9)
        thigh = f"M -400,300 H 400 V {J['knee'][side][1] - 10:.1f} H -400 Z"      # the boot covers the rest
        o.append(clip_to(thigh, P(Lg["d"], bt["b"], stroke=LINE, sw=2) + clip_to(Lg["d"], crescent(Lg["d"], (9, 0), bt["s"], .9)
                 + tline([vadd(Lg["axis"](.2), (side * 4, 0)), vadd(Lg["axis"](.85), (side * 3, 0))], 1.0, bt["o"], op=.5)
                 + fold(vadd(Lg["axis"](.6), (-12, 0)), vadd(Lg["axis"](.68), (10, 4)), 2.0, bt["s"], .12, .7))))
    o.append(clip_to(below, P(T["d"], bt["b"]) + crescent(T["d"], (14, 0), bt["s"], .9)
                     + tline([(cx_h - 2, 500), (J["crotch"][0], J["crotch"][1] + 2), (cx_h + 4, 540)], 1.4, LINE, "tail", op=.8)))
    boots = []
    for side in (-1, 1):
        b, ds = _boot(J, side, L)
        o.append(b)
        boots += ds
    o.append(rim_light(boots, L, op=.9, up=.15, half=J["hip"][1][0]))
    # bodice
    above = f"M -400,-200 H 400 V {wy + 6:.1f} H -400 Z"
    bod = (P(T["d"], ut["b"]) + crescent(T["d"], (18, 4), ut["s"], .95) + soft_light(T["d"], L, (-140, 190, 280, 300), .3, .25, .1, .6)
           + tline([(px - 34, py + 94), (px - 12, py + 107), (px + 12, py + 106), (px + 36, py + 90)], 5, ut["s"], "lens", op=.5)
           + fold((cx_w - 32, wy - 34), (cx_w - 8, wy - 6), 2.2, ut["s"], .1, .6) + fold((cx_w + 34, wy - 36), (cx_w + 10, wy - 6), 2.2, ut["o"], -.1, .5)
           + tline([(px - 26, py + 60), (cx_w - 24, wy - 40), (cx_w - 20, wy)], 1.0, ut["o"], op=.5)
           + tline([(px + 28, py + 58), (cx_w + 26, wy - 42), (cx_w + 22, wy)], 1.0, ut["o"], op=.5))
    o.append(clip_to(above, outline(T["d"], 1.1) + bod + P(T["d"], stroke=LINE, sw=2.1)))
    o.append(tline([(px, py + 10), (cx_w + .5, py + 100), (cx_w + 1, wy)], 1.5, LINE, "even"))
    for y in (py + 40, py + 76, py + 112):
        o.append(_lantern_button(cx_w + (px - cx_w) * (wy - y) / (wy - py) + .5, y, .78, L))
    # skirt panels
    panels = []
    for side in (-1, 1):
        pts, cs = _skirt_panel(J, T, side, hem_y, cx_w, cx_h, wy)
        d = spline(pts, closed=True, corners=cs)
        panels.append(d)
        hemp = [vadd(p, (0, -4.4)) for p in pts[4:8]]
        edge = [vadd(p, (-side * 4.2, 0)) for p in pts[7:]]
        top, c_out, c_in = pts[0], pts[4], pts[7]
        det = [crescent(d, (16, 4) if side > 0 else (9, 3), ut["s"], .92), soft_light(d, L, (-160, 380, 320, 220), .3, .3, .1, .6)]
        for t_, w_, op_ in ((.2, 3.8, .8), (.5, 3.2, .7), (.8, 2.6, .55)):
            a_ = lerp(top, pts[9], t_)
            b_ = lerp(c_out, c_in, t_)
            det.append(fold(vadd(a_, (0, 12)), vadd(b_, (0, 4)), w_, ut["s"], .04 * side, op_))
        det.append(_trim(hemp, L, 5.0) + tline([vadd(p, (0, -7)) for p in hemp], 1.1, g_["b"], "even", op=.9))
        det.append(_trim(edge, L, 4.4))
        o.append(outline(d, 1.1) + P(d, ut["b"]) + clip_to(d, "".join(det)) + P(d, stroke=LINE, sw=2.0))
    o.append(rim_light([panels[1]], L, op=.9, up=.15, half=cx_w + 30))
    # belt + lantern buckle
    belt = [(T["left"][6][0] - 5, wy - 5), (cx_w, wy + 3), (T["right"][6][0] + 5, wy - 1)]
    o.append(tline(belt, 12.5, LINE, "even") + tline(belt, 9.6, g_["b"], "even") + tline([(x, y - 3) for x, y in belt], 1.4, g_["h"], "even", op=.9)
             + tline([(x, y + 3.2) for x, y in belt], 1.8, g_["s"], "even", op=.9))
    o.append(G(P("M -7,-8 L 7,-8 L 8.5,0 L 7,8 L -7,8 L -8.5,0 Z", g_["b"], stroke=LINE, sw=1.4) + P("M -3.4,-4 L 3.4,-4 L 3.4,4 L -3.4,4 Z", tint(ICE, L, .3), stroke=g_["s"], sw=.8)
               + P("M -5.4,-5.6 L -6.4,0 L -5.4,5", stroke=g_["h"], sw=1.1), cx_w, wy + 3))
    # arms: viewer-left hangs at her side, viewer-right rests on the pommel
    shL, shR = J["sh"][-1], J["sh"][1]
    arms = {-1: ((shL[0] - 16, shL[1] + 158), (shL[0] - 9, shL[1] + 264)), 1: ((shR[0] + 56, shR[1] + 134), (shR[0] + 18, shR[1] + 216))}
    SL = {}
    ang = {s_: _ang(*arms[s_]) for s_ in (-1, 1)}
    grip = hand_grip(arms[1][1][0], arms[1][1][1], 1, .84, ang[1])
    tilt = -15.0                                    # the scabbard leans back / outward from the hip
    locket = vadd(grip, rot((0, 78), tilt))
    o.append(cord([(cx_w + 30, wy + 5), lerp((cx_w + 30, wy + 5), locket, .55), vadd(locket, (-3, 0))], g_["b"], 1.8, g_["h"]))
    o.append(cord([(T["right"][6][0] + 2, wy + 2), vadd(lerp((T["right"][6][0], wy), locket, .5), (12, 2)), vadd(locket, (4, 14))], g_["b"], 1.8, g_["h"]))
    o.append(G(_rapier(L), grip[0], grip[1], rot=tilt))
    for side in (-1, 1):
        el, wr = arms[side]
        S = sleeve(J["sh"][side], el, wr, side, k=.76, ease=2.6, cuff=10.5)
        SL[side] = S
        lay = [P(S["d"], ut["b"], stroke=LINE, sw=2.0),
               clip_to(S["d"], crescent(S["d"], (8, 2), ut["s"], .92)
                       + fold_fan(vadd(el, (-side * 6, -5)), -90 + side * 55, 3, 20, 34, ut["o"], 2.0, seed=20 + side, op=.6)
                       + fold(S["axis"](1.15), S["axis"](1.45), 2.0, ut["s"], .1, .7))]
        c0, c1 = _across(S, 1.66, 17.5, 16.5, side)   # gauntlet cuff of the glove: flared, gold-edged
        d0, d1 = _across(S, 1.98, 12.4, 11.6, side)
        cuff = spline([c0, c1, d1, d0], closed=True, tension=.4, corners=(0, 1, 2, 3))
        lay.append(P(cuff, ut["b"], stroke=LINE, sw=1.7) + clip_to(cuff, crescent(cuff, (6, 2), ut["s"], .9)
                   + _trim([lerp(c0, d0, .16), lerp(c1, d1, .16)], L, 3.6)))
        lay.append(rim_light([S["d"], cuff], L, op=.9, up=.15, half=px) if side > 0 else "")
        o.append(_set_in(T, side, "".join(lay)))
    el, wr = arms[-1]
    o.append(hand(wr[0], wr[1], "relaxed", -1, .84, ang[-1] - 4, UNI, L=L, glove=True))
    el, wr = arms[1]
    o.append(hand(wr[0], wr[1], "hold", 1, .84, ang[1], UNI, L=L, glove=True, prop_under=G(_pommel_local(L), 3, 58, 1 / .84, rot=tilt - ang[1])))
    # shoulder cape (over the sleeves)
    capes = []
    for side, wind in ((-1, 1.0), (1, 0.0)):
        pts, cs = _cape_half(J, SL[side], side, wind)
        d = spline(pts, closed=True, corners=cs)
        capes.append(d)
        if side < 0:  # the wind shows the lining under the lifted corner
            c, h1 = pts[7], pts[8]
            o.append(P(spline([c, vadd(c, (15, 17)), vadd(h1, (10, 12)), h1], closed=True, tension=.6), mix(lin_, "#000000", .2), stroke=LINE, sw=1.6))
        o.append(outline(d, 1.1) + P(d, ut["b"]))
        det = [crescent(d, (14, 4) if side > 0 else (8, 3), ut["s"], .9 if side > 0 else .7), soft_light(d, L, (-160, 190, 320, 170), .5, .3, .1, .6)]
        shp, cn, fr = pts[3], pts[7], pts[10]
        for k, (t_, w_, op_) in enumerate(((.05, 4.6, .9), (.34, 3.8, .8), (.62, 3.2, .7), (.86, 2.6, .6))):
            a_ = lerp(shp, (px + side * 14, py + 14), t_ * .9)
            b_ = vadd(lerp(cn, fr, t_), (0, -2))
            det.append(fold(vadd(a_, (0, 14)), b_, w_, ut["s"] if (side < 0 or k % 2) else ut["o"], .05 * side * (1 if k % 2 else -1), op_))
        hemp = pts[7:11]
        edge = pts[10:] + [pts[0]]
        det.append(_trim([(x, y - 3.4) for x, y in hemp], L, 5.0))
        det.append(tline([(x, y - 10) for x, y in hemp], 1.1, g_["b"], "even", op=.9))
        det.append(_trim([(x + side * 3.2, y) for x, y in edge], L, 4.6))
        det.append(tline([(x + side * 9.5, y) for x, y in edge[:-1]], 1.0, g_["b"], "even", op=.9))
        o.append(clip_to(d, "".join(det)) + P(d, stroke=LINE, sw=1.9))
    # honours pin, shoulder knot, aiguillette
    o.append(_honors_pin(px - 52, py + 46, .82, -8, L))
    kn_ = (shR[0] + 1, shR[1] - 9)
    cl_ = (px + 3, py + 12)
    o.append(cord([kn_, (kn_[0] - 14, kn_[1] + 30), (px + 38, py + 40), (px + 12, py + 22), cl_], g_["b"], 1.7, g_["h"]))
    o.append(cord([kn_, (kn_[0] - 6, kn_[1] + 44), (px + 40, py + 60), (px + 13, py + 36), vadd(cl_, (1, 4))], g_["b"], 1.7, g_["h"]))
    o.append(C(kn_[0], kn_[1], 4.4, g_["b"], stroke=LINE, sw=1.1) + C(kn_[0] - 1.2, kn_[1] - 1.2, 1.5, g_["h"], op=.9))
    o.append(rim_light(capes[1:], L, op=.9, up=.15, half=px))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965), 7.5 heads, perfect posture with a small weight shift onto the viewer-left
    leg; her left hand (viewer right) rests on Matins' pommel. Returns (svg, 0.98)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    H0 = contrapposto(heads=7.5)["H"]
    J = contrapposto(heads=7.5, weight=-1, tilt=3.5, sw=H0 * .66, hw=H0 * .55)
    Hp = _head_parts(X, L, body=False, tail="full")
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"]), _hf(J, Hp["neck"])]
    o.append(_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    return "".join(o), 0.98


# ------------------------------------------------------------------ chibi
CHIBI_MOODS = {"default": dict(eyes="half", mouth="frown"), "happy": dict(eyes="closed", mouth="cat"),
               "dead": dict(eyes="dead", mouth="flat", hl=False), "shock": dict(eyes="wide", mouth="o")}


def _chibi_hair(front, mood):
    """Chibi hair: smooth white crown with a parted fringe and side locks; behind, the ponytail - bristling
    like an offended cat's tail when she pouts - and the big black bow."""
    bristle = mood == "default"

    def draw(H):
        L = H["L"]
        hr = _hair_tones(L)
        if not front:
            dome = spline([(-47, -104), (-52, -140), (-42, -176), (0, -190), (42, -176), (52, -140), (47, -104), (0, -118)], closed=True)
            if bristle:   # ponytail standing off to the viewer's left, spiky tips fanned out
                tail = [_cl((-8, -186), (-88, -150), 30, .28, -.2), _cl((-10, -186), (-92, -122), 30, .2, -.12),
                        _cl((-12, -184), (-84, -96), 30, .12, -.06), _cl((-12, -182), (-70, -78), 26, .06), _cl((-6, -188), (-74, -176), 22, .3, -.2)]
            else:         # ponytail swinging calmly
                tail = [_cl((-8, -186), (-78, -106), 30, .3, -.1), _cl((-10, -186), (-70, -78), 32, .22), _cl((-12, -184), (-58, -62), 26, .16)]
            return (outline([dome] + [c.d for c in tail], 1.9) + hair_layer(tail, hr["b"], 1.3, 0, shadow=hr["s"], edge=(4, 3), line=hr["line"], full=True)
                    + P(dome, hr["o"]) + _bow(L, (-6, -190), 1.05, tails=False))
        mass = spline([(-48, -124), (-51, -156), (-39, -182), (0, -193), (39, -182), (51, -156), (48, -124), (34, -150), (8, -158), (-28, -150)], closed=True)
        bangs = [_cl((2, -184), (-44, -116), 34, .13), _cl((20, -184), (45, -118), 30, .13),
                 _cl((8, -188), (-24, -128), 28, .08, .08), _cl((16, -188), (28, -130), 24, .08, .06), _cl((12, -190), (0, -122), 18, .03, .1)]
        side = [_cl((-45, -150), (-49, -82), 15, .05, -.06), _cl((45, -150), (48, -88), 13, .05, -.06)]
        loose = [_lock([(46, -140), (57, -126), (61, -108), (56, -98)], 4.6, .5, .2, 8)]
        allc = side + bangs + loose
        o = [outline([mass] + [c.d for c in allc], 1.7), P(mass, hr["b"])]
        o.append(hair_layer(side, hr["b"], 1.3, 0, shadow=hr["s"], edge=(3, 3), line=hr["line"], full=True))
        o.append(hair_layer(bangs, hr["b"], 1.3, 0, shadow=mix(hr["b"], hr["s"], .8), edge=(3, 3.5), line=hr["line"], full=True))
        o.append(hair_layer(loose, hr["b"], 1.1, 0, line=hr["line"], full=True))
        o.append(clip_to([mass] + [c.d for c in bangs], tline([(-38, -168), (-12, -180), (16, -180), (38, -168)], 5, hr["s"], op=.55)
                         + "".join(tline([(x - 4, -173), (x + 4, -177)], 2.4, "#ffffff", op=.95) for x in (-28, -10, 8, 26))))
        o.append(rim_light([mass] + [c.d for c in allc], L, op=.8, half=10))
        return "".join(o)
    return draw


def _chibi_extra(L):
    """Collar-cape with gold braid and the lantern clasp."""
    ut = _white(UNI, L)
    g_ = _gold(L)

    def draw(H):
        cape = spline([(-20, -92), (0, -88), (20, -92), (36, -76), (43, -58), (22, -54), (0, -60), (-22, -54), (-45, -57), (-37, -76)], closed=True)
        return (P(cape, ut["b"], stroke=LINE, sw=1.8) + clip_to(cape, crescent(cape, (7, 3), ut["s"], .9)
                + tline([(-44, -60), (-22, -57), (0, -63), (22, -57), (42, -61)], 3.4, g_["b"], "even") + tline([(0, -88), (0, -62)], 1.2, LINE, "even"))
                + _clasp(0, -85, .5, L))
    return draw


def _chibi_arms(L):
    """Arms crossed: two forearms folded over each other, one mitten showing on top."""
    ut = _white(UNI, L)
    g_ = _gold(L)
    o = []
    for a, b, mit in (((-27, -61), (21, -64), (26, -66)), ((27, -59), (-20, -52), (-25, -51))):
        arm = taper([a, lerp(a, b, .5), b], 15, "even")
        sgn = 1 if b[0] > a[0] else -1
        md = spline([(mit[0] - sgn * 7, mit[1] - 7), (mit[0] + sgn * 3, mit[1] - 8), (mit[0] + sgn * 8, mit[1] - 1), (mit[0] + sgn * 3, mit[1] + 7),
                     (mit[0] - sgn * 7, mit[1] + 7)], closed=True)
        o.append(P(md, ut["b"], stroke=LINE, sw=1.6) + E(mit[0] + sgn * 1, mit[1] - 3, 3, 2, "#ffffff", op=.8))
        o.append(P(arm, ut["b"], stroke=LINE, sw=1.7) + clip_to(arm, crescent(arm, (3, 4), ut["s"], .9)
                 + tline([vadd(lerp(a, b, .84), (0, -9)), vadd(lerp(a, b, .84), (0, 9))], 2.6, g_["b"], "even")))
    return "".join(o)


def _chibi_face(L, pout):
    """Over the face: the beauty mark and, when she pouts, puffed cheeks and a tiny pursed mouth."""
    def draw(H):
        o = [C(27, -105, 1.5, mix(LINE, "#5a3040", .3))]
        if pout:
            sk = skin_tones(SKIN, L)
            for s_ in (-1, 1):
                arc = [(s_ * 40, -112), (s_ * 49, -108), (s_ * 52, -100), (s_ * 47, -92), (s_ * 37, -88.5)]
                inner = [(s_ * 30, -92), (s_ * 32, -108)] if s_ < 0 else [(38, -90), (39, -110)]
                o.append(P(spline(arc + inner, closed=True), sk["b"] if s_ < 0 else sk["s"])
                         + P(spline(arc), stroke=LINE, sw=1.9) + E(s_ * 38, -101, 8.5, 5, "#ff8a8a", op=.5, flt="blur2"))
            o.append(R(-9, -101, 18, 9, sk["b"], rx=3) + tline([(-4.4, -95.5), (0, -98.5), (4.4, -95.5)], 1.9, LINE))
        return "".join(o)
    return draw


@svg_scope
def chibi(variant=None, mood="default"):
    """Chibi frame (feet at (0,0), ~200 tall). default: arms crossed, cheeks puffed in a pout, ponytail bristling
    ("Not sulking. Calculating."). happy / dead / shock: standing, ponytail at rest."""
    M = dict(CHIBI_MOODS.get(mood, CHIBI_MOODS["default"]))
    L = norm_lit()
    pout = mood == "default"
    front = _chibi_hair(True, mood)
    face = _chibi_face(L, pout)
    return chibi_body(SKIN, dict(top=UNI, bottom=BREECH, shoes=UNI, hands=UNI, trim=tint(GOLD, L, .4)), iris=IRIS,
                      pose="hug" if pout else "stand", hair_back=_chibi_hair(False, mood),
                      hair_front=lambda H: face(H) + front(H), extra=_chibi_extra(L), prop=_chibi_arms(L) if pout else None, **M)
