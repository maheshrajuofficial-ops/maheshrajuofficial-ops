"""Commander Iona Strand (46): veteran Vigil commander. She signed Wren's exile; later his mentor.

One-line read: the toughest person in the room, who carries everyone's guilt for them.
Look: dark brown skin, close-cropped iron-gray hair with a crisp hairline, a long pale scar along her
right jaw (viewer left), tired kind eyes over a stern mouth, laugh lines she rarely uses. Deep green Vigil
longcoat (collar turned up, silver lantern insignia) worn open over a dark uniform. Her LEFT arm (viewer
right) is brass with glowing lantern-glass joints and one small dent she never repaired. Heavy boots.
She plants the lantern-headed glaive *Last Watch* like a standard.
"""
import math, random
from art import *
from cast.kit import *

READY = False
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#6e4630"
HAIR, HAIR_HI = "#8f9198", "#e6e9f0"
IRIS = "#4a3426"                             # palette name; drawn a little warmer so the dark iris keeps its glow
IRIS_DRAW = "#4c2c16"
BROW = "#232127"
COAT, COAT_FACE = "#243a2c", "#31503c"       # coat cloth, lapel / collar facing
COAT_IN = "#15221b"                          # lining
UNIFORM = "#191e22"
SILVER = "#cdd3dc"
BRASS = "#a87a34"
GLOW = "#ffd27a"
BOOT = "#211d21"
STEEL = "#c3c8d2"
SCAR = "#c08f7c"
BELT = "#2a2019"

PROFILE = dict(name="Commander Iona Strand", palette=dict(skin=SKIN, hair=HAIR, coat=COAT, brass=BRASS, lantern=GLOW, eyes=IRIS),
               notes="Scar = her RIGHT jaw (viewer left). Brass arm = her LEFT (viewer right), dent on the forearm. "
                     "Default: stern mouth, tired kind eyes.")

FACE = dict(arch="strong", width=.94, jaw=.89, length=1.01, chin=.86)
EYE = dict(w=30, hu=12.4, hl=6.3, slant=1.5, r=10.3, lid=.04, lash=3.6, crease=4.8, flick=4.8, bags=.35)
DEFAULT_LID = .07         # heavier lids when the caller sets no `eyes` (tired)
BROWS = dict(BROW_KINDS)  # kit kinds + her own default: level, low, a touch of worry at the inner end
BROWS["iona"] = (1.3, .9, 2.6, 1.0)


def _cl(root, tip, w, bow=0.0, curl=0.0, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, **kw)


# ------------------------------------------------------------------ tones
def _skin(L):
    """Dark-skin ramp: rich warm plum-brown shadows, golden highlights (the kit ramp is tuned for pale skin)."""
    b = tint(SKIN, L, .45)
    if L.get("amb") and L.get("amb_t"):
        b = mix(b, mix(SKIN, "#b0603c", .3), .2)
    warm = mix(b, "#8a3a22", .16)
    deep = mix(mix(L["shade"], "#3a0f1c", .55), "#000000", .25)
    s, o = mix(warm, deep, .4), mix(warm, deep, .64)
    h = mix(b, mix(L["key"], "#f2b070", .5), .42)
    return dict(b=b, s=s, o=o, h=h, ln=mix(LINE, o, .22), lip=mix(b, "#8e2f3a", .42), blush="#ff7448")


def _metal(L, base=BRASS):
    """Brass ramp: warm dark shadows, hot highlight."""
    b = tint(base, L, .5)
    return dict(b=b, s=mix(b, mix("#34180c", L["shade"], .25), .5), o=mix(b, mix("#1a0c08", L["shade"], .2), .72),
                h=mix(b, "#ffe9b0", .6), hh="#fff6dc")


# ------------------------------------------------------------------ hair (close crop)
def _hair():
    """Close-cropped iron-gray hair: a tight cap with a softly tufted, slightly squared top edge (short hair
    brushed up and back), a crisp hairline with temple corners and faded sides."""
    H = {}
    H["dome"] = spline([(-48, 6), (-51.5, -28), (-50, -54), (-41, -74), (-23, -85), (0, -88), (23, -85), (41, -74),
                        (50, -54), (51.5, -28), (48, 6), (30, -8), (0, -12), (-30, -8)], closed=True)
    # outer edge, viewer-left sideburn -> over the top -> viewer-right sideburn; notches (corners) split it into clumps
    outer = [(-48, -4), (-52, -30), (-51, -54), (-46, -69.5), (-41.5, -77.5), (-37.5, -76), (-28, -86.5), (-22, -84.8),
             (-11, -91), (-3, -89), (9, -92), (17, -89.4), (27, -88), (33, -84), (40, -79.5), (43.5, -74.5),
             (49.5, -63.5), (52.5, -47), (52.5, -28), (48, -4)]
    inner = [(44.5, -9), (43.5, -29), (39, -46.5), (22, -55), (0, -57), (-22, -55), (-39, -46.5), (-43.5, -29), (-44.5, -9)]
    H["notch"] = [5, 7, 9, 11, 13, 15]
    H["outer"], H["inner"] = outer, inner
    n = len(outer)
    H["cap"] = spline(outer + inner, closed=True, corners=tuple(H["notch"]) + (0, n - 1, n, n + 2, n + 6, n + 8))
    H["flow"] = (4, -36)
    return H


def _hair_back(Hh, hr, L, occl=()):
    return outline([Hh["dome"]], 1.4) + P(Hh["dome"], hr["o"]) + rim_light([Hh["dome"]], L, occl=occl, op=.8, half=8)


def _hair_front(Hh, hr, L, X, sk, occl=()):
    cap = Hh["cap"]
    stub = mix(hr["s"], sk["s"], .45)        # faded sides: short gray stubble over dark skin
    o = [outline([cap], 1.3), P(cap, stub)]
    gid, g2 = uid("ih"), uid("ih")
    inner = [f"<defs>{lin(gid, [(0, hr['b'], 1), (.5, hr['b'], 1), (.84, hr['b'], .2), (1, hr['b'], 0)])}"
             f"{lin(g2, [(0, hr['h'], .5), (.42, hr['h'], 0), (.58, hr['o'], 0), (1, hr['o'], .6)], 0, 0, 1, .25)}</defs>"
             + R(-70, -96, 140, 96, f"url(#{gid})") + R(-70, -100, 140, 106, f"url(#{g2})")]
    # clump separations: from some notches of the top edge down along the growth direction (varied, never a comb)
    for i, k, wd in ((5, .5, 5), (9, .3, 3.6), (11, .56, 5), (15, .42, 4.4)):
        x, y = Hh["outer"][i]
        a = (x + 1.2, y + 1)
        b_ = lerp(a, (x * .7 + 3, -56), k)
        m_ = vadd(lerp(a, b_, .5), (1.5 if x < 0 else -1.5, 0))
        inner.append(tline([a, m_, b_], wd, hr["s"], "tail", op=.85, bias=.5))
        inner.append(tline([a, m_, b_], 1.1, mix(hr["o"], LINE, .4), "tail"))
    # silver sheen: a soft band and a few short bright strands, plus lifted hairs at the hairline
    arc = [(-45, -58), (-36, -72), (-20, -80.5), (-2, -83), (16, -81)]
    inner.append(tline(arc, 9, hr["ring"], "lens", op=.4, flt="blur2"))
    for (x, y), ln in zip(arc[1:], (7, 8.5, 9, 7.5)):
        dv = vnorm(vsub((x, y), Hh["flow"]))
        inner.append(tline([vadd((x + 3, y), vmul(dv, -ln * .5)), vadd((x + 3, y), vmul(dv, ln * .5))], 1.7, hr["ring"], op=.9))
        inner.append(tline([vadd((x - 5, y + 3), vmul(dv, -ln * .3)), vadd((x - 5, y + 3), vmul(dv, ln * .3))], 1.1, hr["ring"], op=.7))
    for x, dx in ((-29, -3), (-10, -1.5), (9, 1.5), (27, 3.5)):
        inner.append(tline([(x, -55.4 + abs(x) * .07), (x + dx * .5, -60.5), (x + dx, -65.5)], 1.2, hr["s"], "tail", op=.8))
    inner.append("".join(tline([(s_ * 51, -40), (s_ * 49.5, -24), (s_ * 46.5, -8)], 5, sk["o"], op=.28) for s_ in (-1, 1)))
    o.append(clip_to(cap, "".join(inner)))
    o.append(tline(Hh["inner"][1:8], 1.3, mix(hr["o"], LINE, .5), "even", op=.7))   # crisp hairline
    if X.get("wet"):
        o.append(clip_to(cap, "".join(tline([(x, y), (x + 1, y + 9)], 1.4, light(hr["h"], .5), op=.8) for x, y in ((-34, -78), (-10, -88), (16, -88), (36, -76)))))
        o.append("".join(droplet(x, y, r) for x, y, r in ((-46, -22, 1.7), (40, -50, 1.5), (5, -57, 1.4), (-52, -2, 1.5))))
    o.append(rim_light([cap], L, occl=occl, op=.92, half=8))
    return "".join(o)


# ------------------------------------------------------------------ face
SCAR_PTS = [(-39.5, 12), (-39.6, 25), (-36.8, 39), (-30.5, 51), (-21.5, 60.5), (-12, 66)]


def _scar(sk):
    """Long old scar along her right jaw (viewer left): thin pale raised tissue with a dark lower edge and
    three faded suture marks."""
    prof = lambda t: (.35 + .65 * math.sin(math.pi * min(1.0, t * 1.25)) ** .6) * (1 - .3 * t)
    o = P(taper([(x + .8, y + 1.5) for x, y in SCAR_PTS], 3.0, prof), sk["o"], op=.8)
    o += P(taper(SCAR_PTS, 2.5, prof), mix(SCAR, sk["b"], .1))
    for (x, y), (dx, dy) in zip(SCAR_PTS[1:4], ((3.4, -.6), (3.2, -1.8), (2.4, -2.8))):
        o += tline([(x - dx, y - dy), (x + dx, y + dy)], .9, mix(SCAR, sk["s"], .45), op=.7)
    return o


def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    ey, ix = F["eye_y"], F["ix"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .2, .3, .28, .62)]
    # golden highlights: forehead, cheekbones, chin (dark skin must never read flat)
    inner.append(E(-20, -34, 22, 11, sk["h"], op=.3, flt="blur6"))
    inner.append(E(-31, ey + 17, 12, 5, sk["h"], op=.5, flt="blur2"))
    inner.append(E(-3, F["chin_y"] - 8, 9, 4, sk["h"], op=.3, flt="blur2"))
    # form shadows: shaded right side plane, cheek under the cheekbone, temple, jaw
    inner.append(crescent(fd, (12, 2), sk["s"], .95))
    inner.append(P(spline([(48, 4), (36.5, 22), (32, 40), (24, 60), (41, 55), (52, 30)], closed=True), sk["s"], op=.85))
    inner.append(P(spline([(-45, 15), (-40, 27), (-36, 38), (-42.5, 33)], closed=True), sk["s"], op=.42))
    inner.append(E(30, ey + 18, 8, 3.6, sk["h"], op=.2, flt="blur2"))
    for s in (-1, 1):
        inner.append(E(s * (ix + 14), ey - 10, 16, 6.5, sk["o"], op=.32 if s < 0 else .46, flt="blur2"))
    # the cropped hairline throws only a thin shadow
    inner.append(clip_to(f"M -80,-140 H 80 V {ey - 16} H -80 Z", hair_cast([Hh["cap"]], fd, sk["o"], (1.2, 4.2), .55)))
    # warmth: cheeks, nose
    for s in (-1, 1):
        inner.append(E(s * (ix + 19), ey + 29, 14, 7, sk["blush"], op=.13, flt="blur6"))
    inner.append(E(1, F["nose"] + 1, 6, 3.4, sk["blush"], op=.18, flt="blur2"))
    if X.get("blush"):
        inner.append(blush(F, sk, 1.15))
    inner.append(_scar(sk))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _laugh_lines(F, sk, Pm, smiling=False):
    """Laugh lines she rarely uses: two fine creases at each outer eye corner; a smile brings out the rest."""
    o = []
    ey, ix = F["eye_y"], F["ix"]
    for s in (-1, 1):
        if smiling:
            x0 = s * (ix + Pm["w"] + 3.6)
            o.append(tline([(x0, ey + 6.4 - Pm["slant"]), (x0 + s * 4.4, ey + 9.4)], 1.1, sk["ln"], "tail", op=.6))
            o.append(tline([(s * 13.5, F["nose"] + 5), (s * 17.5, F["nose"] + 11), (s * 17, F["mouth"] - 2)], 1.3, sk["o"], op=.7))
            o.append(tline([(s * (ix + 7), ey + 11), (s * (ix + 16), ey + 13.4), (s * (ix + 25), ey + 10.4)], 1.2, sk["o"], op=.55))
        x0 = s * (ix + Pm["w"] + 3.4)
        y0 = ey - Pm["slant"]
        o.append(tline([(x0, y0 + .4), (x0 + s * 5, y0 - 2)], 1.1, sk["ln"], "tail", op=.6))
        o.append(tline([(x0 - s * .2, y0 + 3.2), (x0 + s * 5.2, y0 + 4.4)], 1.1, sk["ln"], "tail", op=.6))
    return "".join(o)


def _brow_shape(side, Pm, x, y, spec, col, th, length, gap):
    """One brow as a single tapered shape (kit brow geometry, but accepts her own kind)."""
    di, do, arch, tk = spec
    w, hu, sl = Pm["w"], Pm["hu"], Pm["slant"]
    by = -(hu * .86 + gap)
    x0, x1 = -3.0, (w + 5) * length
    y0, y1 = by + di, by - sl * .6 + do
    mid = ((x0 + x1) * .46, (y0 + y1) / 2 - arch)
    pts = [(x0, y0), (x0 + 6, y0 + (1.2 if di < -3 else -.6 if di > 4 else -.2)), mid, (x1 - 7, y1 - .4), (x1, y1 + 1.6)]
    d = taper(pts, th * tk, lambda t: (1 - t) ** .7 * min(1.0, (t + .25) / .32))
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({side},1)">{P(d, col)}</g>'


def _brows(F, X, Pm, L):
    kind = X["brow"] or "iona"
    spec = BROWS.get(kind, BROWS["flat"])
    col = tint(BROW, L, .4)
    return "".join(_brow_shape(s, Pm, s * (F["ix"] + 1), F["eye_y"], spec, col, 3.7, .98, 7.4) for s in (-1, 1))


_LIP_LINES = {
    "flat": [(-9.5, 0), (-3, .55), (3, .55), (9.5, -.15)],
    "frown": [(-10, 2.5), (-4, -.15), (0, -.65), (4, -.15), (10, 2.5)],
    "smile": [(-11.5, -3.3), (-5.5, 1.4), (0, 2.6), (5.5, 1.4), (11.5, -3.3)],
    "smirk": [(-9, .8), (-1, 1.2), (6, -.3), (11.2, -3.4)],
    "tiny": [(-5, 0), (0, .4), (5, 0)],
}
_LIP_BOTTOM = {"open": 11.6, "cough": 17.5, "sob": 9.6, "o": 8.2, "grit": 5.4}


def _mouth(mode, F, sk, L, w=1.0):
    """Kit mouth plus real lips: a darker upper lip, a fuller lower lip with a highlight."""
    my = F["mouth"]
    up_c, lo_c = mix(sk["lip"], sk["o"], .5), sk["lip"]
    o = []
    if mode in _LIP_LINES:
        c = spline_pts([(x * w, my + y) for x, y in _LIP_LINES[mode]], n=5)
        m = len(c) - 1
        k = .62 if mode == "tiny" else 1.0
        bow = lambda t: 3.3 * k * math.sin(math.pi * t) ** .7 * (1 - .3 * math.exp(-((t - .5) / .11) ** 2))
        low = lambda t: 5.6 * k * math.sin(math.pi * t) ** .85
        up = [(x, y - bow(i / m)) for i, (x, y) in enumerate(c)]
        lo = [(x, y + low(i / m)) for i, (x, y) in enumerate(c)]
        o.append(P(spline(simplify(c, .25) + simplify(up, .25)[::-1][1:-1], closed=True), up_c, op=.85))
        lod = spline(simplify(c, .25) + simplify(lo, .25)[::-1][1:-1], closed=True)
        cx, cy = c[m // 2]
        o.append(P(lod, lo_c) + clip_to(lod, E(cx - 1.5, cy + 2.9 * k, 4.6 * k * w, 1.5 * k, sk["h"], op=.75, flt="blur2")
                                        + E(cx - 2.2, cy + 2.5 * k, 2.2 * w, .8, light(sk["h"], .3), op=.7)))
        o.append(mouth(mode, F, sk, L, w, lip_shadow=False))
        o.append(tline([(cx - 5 * w, cy + 7.2 * k), (cx, cy + 8.4 * k), (cx + 5 * w, cy + 7.2 * k)], 2.4, sk["o"], op=.5))
    else:
        yb = my + _LIP_BOTTOM.get(mode, 9)
        hw = {"o": 4.6, "grit": 9.5}.get(mode, 8) * w
        o.append(tline([(-hw, yb - 1.4), (0, yb + 2.2), (hw, yb - 1.4)], 5.2, lo_c))
        o.append(tline([(-hw * .5, yb + 1.6), (0, yb + 2.6), (hw * .4, yb + 1.6)], 1.6, sk["h"], op=.6))
        o.append(mouth(mode, F, sk, L, w))
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS_DRAW, sclera="#f1e9e2")]
    ny = F["nose"]
    o.append(nose(F, sk, L, 1.06))
    # nose bridge highlight (brief) and the soft wing on the shaded side - no nostril dots
    o.append(tline([(-2.4, F["eye_y"] + 13), (-3, ny - 10)], 3.0, sk["h"], op=.3, flt="blur2"))
    o.append(tline([(7.6, ny - 3.4), (9.6, ny - .2), (7.4, ny + 2.6)], 1.2, sk["ln"], op=.6))
    o.append(tline([(-7.4, ny - 3), (-9, ny - .2), (-7, ny + 2.2)], 1.0, sk["o"], op=.5))
    o.append(_mouth(X["mouth"], F, sk, L, 1.08))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, 1.08, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-41, -30, .9))
    return "".join(o)


# ------------------------------------------------------------------ insignia
def _lantern_pin(x, y, s=1.0, L=None, rot=0):
    """Silver Vigil lantern insignia on a small shield."""
    L = L or LIT_DEFAULTS
    sv = tint(SILVER, L, .45)
    dk = mix(sv, "#1a2028", .6)
    g = (P("M 0,-12 L 9,-7 L 9,4 Q 9,10 0,14 Q -9,10 -9,4 L -9,-7 Z", sv, stroke=LINE, sw=1.3)
         + P("M 0,-9 L 6.4,-5.4 L 6.4,3.6 Q 6.4,8 0,11 Q -6.4,8 -6.4,3.6 L -6.4,-5.4 Z", dk)
         + P("M -2.6,-5 Q 0,-7.6 2.6,-5 Z M -3.2,-4.4 H 3.2 L 3.8,4 H -3.8 Z M -4.2,4.4 H 4.2 L 3.4,6.4 H -3.4 Z", sv)
         + P("M -1.2,-2.6 H 1.2 L 1.5,2.4 H -1.5 Z", tint(GLOW, L, .3), flt="glow")
         + P("M -7.4,-6 L -7.4,3", stroke="#ffffff", sw=1, op=.7))
    return G(g, x, y, s, rot=rot)


def _stud(x, y, L, r=3.4):
    """Small silver diamond stud (collar tabs, buttons)."""
    sv = tint(SILVER, L, .45)
    return (P(f"M {x:.1f},{y - r:.1f} L {x + r * .8:.1f},{y:.1f} L {x:.1f},{y + r:.1f} L {x - r * .8:.1f},{y:.1f} Z", sv, stroke=LINE, sw=1.0)
            + P(f"M {x - r * .35:.1f},{y - r * .3:.1f} L {x:.1f},{y - r * .7:.1f}", stroke="#ffffff", sw=.9, op=.8))


# ------------------------------------------------------------------ neck / collar (head frame; shared with the figure)
def _neck_layers(F, sk, L, X, nsvg, nd):
    """back = coat collar standing behind the neck; neck; front = uniform collar + the coat's collar wings."""
    ct = cloth_tones(COAT, L, .2)
    fc = cloth_tones(COAT_FACE, L, .22)
    ut = cloth_tones(UNIFORM, L, .25)
    sv = tint(SILVER, L, .45)
    o = dict(back="", neck=clip_to("M -70,0 H 70 V 106 H -70 Z", nsvg), front="")
    back = spline([(-52, 66), (-36, 57), (0, 54), (36, 57), (52, 66), (60, 100), (-60, 100)], closed=True, corners=(0, 4, 5, 6))
    o["back"] = P(back, tint(COAT_IN, L), stroke=LINE, sw=1.8) + clip_to(back, tline([(-48, 64), (0, 59), (48, 64)], 5, ct["s"], "even", op=.8))
    # uniform: snug stand collar, closed with a silver hook
    col = spline([(-30, 76), (-22, 81), (-11, 86.5), (-3, 89), (0, 95), (3, 89), (11, 86.5), (22, 81), (30, 76), (33, 90), (35, 104),
                  (20, 112), (0, 115), (-20, 112), (-35, 104), (-33, 90)], closed=True, corners=(0, 4, 8))
    f = [P(col, ut["b"], stroke=LINE, sw=1.9),
         clip_to(col, crescent(col, (7, 3), ut["s"], .9) + tline([(-29, 80), (-11, 89.5), (-2, 92.5)], 2.0, sv, op=.85)
                 + tline([(2, 92.5), (11, 89.5), (29, 80)], 2.0, sv, op=.6)),
         tline([(0, 94), (0, 114)], 1.3, LINE), R(-2.6, 98, 5.2, 3.4, sv, rx=1, stroke=LINE, sw=.8),
         rim_light([col], L, occl=[nd], op=.8, half=0)]
    # coat collar wings, turned up against the weather
    wings = []
    for s_ in (-1, 1):
        w = spline([(s_ * 27, 108), (s_ * 33.5, 84), (s_ * 43, 59), (s_ * 60, 72), (s_ * 79, 99), (s_ * 60, 117)], closed=True, corners=(0, 2, 4, 5))
        wings.append(w)
        f.append(P(w, fc["b"], stroke=LINE, sw=2.0))
        f.append(clip_to(w, crescent(w, (6 + s_ * 3, 3), fc["s"], .9)
                         + tline([(s_ * 30.5, 104), (s_ * 36.5, 84), (s_ * 44.5, 64)], 1.6, sv, op=.9 if s_ < 0 else .6)
                         + tline([(s_ * 46, 63.5), (s_ * 61, 75), (s_ * 77, 98)], 1.2, fc["h"], op=.6)))
        f.append(_stud(s_ * 49, 86, L, 4.2))
    f.append(rim_light(wings, L, occl=[nd], op=.9, half=0))
    o["front"] = "".join(f)
    return o


# ------------------------------------------------------------------ head
def _expr(expr):
    """Signature default: stern flat mouth, tired kind eyes (heavier lids), level low brows."""
    X = norm_expr(expr, mouth="flat")
    given = expr or {}
    X["_lid"] = DEFAULT_LID if given.get("eyes") is None else 0.0
    return X


def _head_parts(X, L, body=True):
    sk = _skin(L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(**FACE)
    Pm = eye_params("tired", **EYE)
    Pm["lid"] += X.get("_lid", 0)
    Hh = _hair()
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 118, scm=7)
    ears = [ear(s_, F, sk, L, 1.0) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"])
    out["torso"] = _bust_torso(F, sk, L, X) if body else ""
    o = [e[0] for e in ears]
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_laugh_lines(F, sk, Pm, X["mouth"] == "smile"))
    o.append(_brows(F, X, Pm, L))
    o.append(_hair_front(Hh, hr, L, X, sk, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~73, hair top ~-100. body=True draws the bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ brass arm pieces (shared by bust, figure)
def _glass(x, y, r, L, bars=True, op=1.0):
    """Lantern-glass joint: a glowing amber lens in a dark brass socket."""
    mt = _metal(L)
    gid = uid("ig")
    o = [C(x, y, r * 2.3, GLOW, op=.3 * op, flt="blur6"),
         C(x, y, r + 3.4, mt["o"], stroke=LINE, sw=1.3), C(x, y, r + 2.2, "none", stroke=mt["b"], sw=1.8),
         f"<defs>{rad(gid, [(0, '#fffbe8', 1), (.45, GLOW, 1), (1, '#d2812a', 1)], cx=.42, cy=.4, r=.62)}</defs>",
         C(x, y, r, f"url(#{gid})", flt="glow")]
    if bars:
        o.append(P(f"M {x:.1f},{y - r:.1f} V {y + r:.1f} M {x - r:.1f},{y:.1f} H {x + r:.1f}", stroke=mt["o"], sw=max(.9, r * .13), op=.75))
    o.append(E(x - r * .36, y - r * .4, r * .3, r * .2, "#ffffff", op=.9, rot=-30))
    return "".join(o)


def _rivets(pts, mt, r=1.5):
    return "".join(C(x, y, r, mt["h"], stroke=mt["o"], sw=.7) for x, y in pts)


def _pauldron(cx, cy, s, L):
    """Brass shoulder: three overlapping lames around the lantern-glass joint (joint centre at cx, cy)."""
    mt = _metal(L)
    cap = spline([(-34, -4), (-27, -25), (-6, -34), (18, -28), (33, -8), (33, 10), (0, 2), (-33, 10)], closed=True, corners=(5, 7))
    mid = spline([(-33, 8), (0, 0), (33, 8), (35, 27), (16, 37), (-10, 37), (-33, 27)], closed=True, corners=(0, 2))
    low = spline([(-30, 26), (-10, 35), (16, 35), (33, 26), (33, 44), (18, 53), (-10, 53), (-29, 44)], closed=True, corners=(0, 3))
    g = [outline([cap, mid, low], 1.1)]
    for d, base, hi in ((low, mt["s"], .35), (mid, mix(mt["b"], mt["s"], .35), .5), (cap, mt["b"], .7)):
        g.append(P(d, base) + clip_to(d, crescent(d, (10, 3), mt["s"] if base == mt["b"] else mt["o"], .9)
                                      + crescent(d, (-2.2, -2.2), mt["h"], hi)) + P(d, stroke=LINE, sw=1.5))
    g.append(clip_to(cap, E(-13, -20, 13, 6, mt["hh"], op=.55, flt="blur2") + tline([(-26, -17), (-12, -28), (4, -29)], 2, mt["hh"], op=.85)))
    g.append(_rivets([(-25, 18), (25, 18), (-22, 37), (25, 36)], mt, 1.6))
    g.append(_glass(0, 12, 10.5, L))
    return G("".join(g), cx, cy, s)


# ------------------------------------------------------------------ bust (head frame, down to y=270)
BUST = dict(sw=152, sy=124, trap=80, bot=168)
SHOULDER = (131, 141)     # brass joint centre in the bust


def _bust_shape(F):
    nw = F["neck"]
    sw, sy, tr, bot = BUST["sw"], BUST["sy"], BUST["trap"], BUST["bot"]
    half = [(nw + 1, tr - 10), (nw + 6, tr + 4), (sw * .42, tr + 24), (sw * .72, sy - 4), (sw * .92, sy + 12), (sw, sy + 40),
            (sw + (bot - sw) * .5, 200), (bot, 270)]
    full = [(-x, y) for x, y in half[::-1]] + half
    n = len(full)
    return spline(full + [(bot, 278), (-bot, 278)], closed=True, corners=(0, n - 1, n, n + 1))


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .45)])}</defs>" + R(-200, 170, 400, 110, f"url(#{gid})"))


def _lapel_pts(s_):
    """Coat lapel in the head frame (viewer-left for s_=-1): wide, peaked, lying open on the chest."""
    return [(s_ * 27, 108), (s_ * 60, 117), (s_ * 93, 139), (s_ * 74, 176), (s_ * 47, 232), (s_ * 31, 280), (s_ * 24, 280), (s_ * 29, 150)]


def _bust_torso(F, sk, L, X):
    bd = _bust_shape(F)
    ct = cloth_tones(COAT, L, .2)
    fc = cloth_tones(COAT_FACE, L, .22)
    ut = cloth_tones(UNIFORM, L, .25)
    mt = _metal(L)
    sv = tint(SILVER, L, .45)
    ax = BUST["sw"] * .72
    o = [outline(bd, 1.3), P(bd, ct["b"])]
    sh = [crescent(bd, (22, 6), ct["s"], .95)]
    # uniform between the open coat fronts: placket, buttons, the baldric strap
    uni = spline([(-27, 100), (27, 100), (29, 150), (24, 280), (-24, 280), (-29, 150)], closed=True, corners=(0, 1, 3, 4))
    strap = taper([(-30, 132), (0, 152), (30, 176)], 13, "even")
    sh.append(P(uni, ut["b"]) + clip_to(uni, crescent(uni, (8, 0), ut["s"], .9) + tline([(-1, 112), (-1.5, 280)], 1.4, LINE, "even", op=.9)
                                        + tline([(1.6, 114), (1.6, 280)], 1.0, ut["h"], "even", op=.6)
                                        + "".join(_stud(-1, y, L, 3.2) for y in (128, 196, 230, 264))
                                        + P(strap, tint(BELT, L), stroke=LINE, sw=1.3) + tline([(-30, 128), (0, 148), (30, 172)], 1.0, light(tint(BELT, L), .3), "even", op=.6)
                                        + R(-7, 146, 14, 12, sv, rx=2, stroke=LINE, sw=1.1) + R(-3.6, 149, 7.2, 6, tint(BELT, L), rx=1)))
    sh.append(tline([(-27, 104), (-29, 150), (-24, 280)], 6, ct["o"], "even", op=.8) + tline([(27, 104), (29, 150), (24, 280)], 6, ct["o"], "even", op=.8))
    # viewer-left sleeve: arm / torso separation, armpit folds, shoulder seam
    sh.append(tline([(-ax - 8, 150), (-ax + 2, 204), (-ax + 4, 278)], 10, ct["s"], op=.55))
    sh.append(tline([(-ax - 6, 152), (-ax + 3, 208), (-ax + 4, 278)], 1.5, LINE, op=.85))
    sh.append(fold_fan((-ax + 3, 172), 57, 3, 34, 26, ct["s"], 2.6, seed=2, op=.65))
    sh.append(tline([(-104, 118), (-116, 140), (-ax - 7, 152)], 1.2, ct["h"], op=.5))
    sh.append(fold((-96, 150), (-80, 214), 3, ct["s"], .1, .55) + fold((60, 190), (74, 262), 3, ct["o"], -.08, .5))
    o.append(clip_to(bd, "".join(sh)))
    # lapels
    for s_ in (-1, 1):
        lp = _lapel_pts(s_)
        ld = spline(lp, closed=True, corners=(0, 1, 2, 5, 6), tension=.7)
        edge = lp[1:6]
        o.append(clip_to(bd, tline([(x + 2, y + 5) for x, y in edge], 9, ct["o"], "even", op=.7) + P(ld, fc["b"], stroke=LINE, sw=1.8)
                         + clip_to(ld, crescent(ld, (9 + s_ * 4, 4), fc["s"], .9)
                                   + tline([vadd(lerp(p, (s_ * 30, 170), .08), (0, 0)) for p in edge], 1.5, sv, "even", op=.85 if s_ < 0 else .55)
                                   + fold((s_ * 44, 128), (s_ * 36, 196), 2.4, fc["s"], s_ * .1, .5))))
    o.append(_lantern_pin(-62, 151, 1.25, L, rot=-8))
    # brass shoulder and upper arm where the coat's left sleeve was cut away
    jx, jy = SHOULDER
    hole = [(jx - 33, jy - 26), (jx - 17, jy + 2), (jx - 12, jy + 38), (jx - 16, jy + 92), (jx - 18, 284)]
    arm = spline(hole + [(220, 284), (220, 90)], closed=True, corners=(0, 4, 5, 6))
    plate = [crescent(bd, (16, 4), mt["s"], .95), E(jx + 4, 228, 9, 60, mt["h"], op=.55, flt="blur2"),
             tline([(jx - 12, 222), (jx + 14, 229), (jx + 44, 222)], 2.6, mt["o"], "even", op=.9),
             tline([(jx - 12, 225.5), (jx + 14, 232.5), (jx + 44, 225.5)], 1.2, mt["h"], "even", op=.7),
             tline([(jx + 20, jy + 44), (jx + 23, 220)], 1.6, mt["o"], "even", op=.7),
             _rivets([(jx - 5, 213), (jx + 13, 217), (jx + 32, 214), (jx - 5, 240), (jx + 13, 244), (jx + 32, 241)], mt, 1.8)]
    o.append(clip_to(bd, clip_to(arm, P(arm, mt["b"]) + "".join(plate))
                     + tline(hole, 9, tint(BELT, L), "even") + tline(hole, 11, LINE, "even", op=.0)
                     + P(spline(hole), stroke=LINE, sw=1.4) + P(spline([(x - 7, y + 2) for x, y in hole]), stroke=LINE, sw=1.4)
                     + _rivets([(x - 3.5, y + 1) for x, y in (hole[1], lerp(hole[1], hole[2], .5), hole[2], lerp(hole[2], hole[3], .5), hole[3])], dict(h=sv, o=LINE), 1.5)))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_pauldron(jx, jy, .95, L))
    o.append(_bust_fade(bd))
    return "".join(o)


# ------------------------------------------------------------------ figure helpers
TROUSER = "#20262b"
WOOD = "#3b2b27"
GLAIVE_LEN = 993.0
GLAIVE_BUTT, GLAIVE_TIP = (-177.0, 965.0), (-161.0, -28.0)


def _hf(J, svg):
    """Place a head-frame layer on the figure."""
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _hp(J, p):
    """Head-frame point -> figure point."""
    return (J["head"][0] + p[0] * J["hs"], J["head"][1] + p[1] * J["hs"])


def _ang(a, b):
    """hand() rotation that points the hand from a toward b."""
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _set_in(T, side, content):
    """Clip a sleeve below the torso's shoulder line so a set-in sleeve continues the shoulder."""
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    dv = vsub(D, A)
    A2, D2 = vsub(A, vmul(dv, 3)), vadd(D, vmul(dv, 3))
    return clip_to(f"M {A2[0]:.1f},{A2[1]:.1f} L {D2[0]:.1f},{D2[1]:.1f} L {D2[0]:.1f},{D2[1] + 1400:.1f} L {A2[0]:.1f},{A2[1] + 1400:.1f} Z", content)


def _across(Lm, u, wo, wi, side):
    """Outer / inner edge points of a limb at parameter u for half-widths wo, wi."""
    t = Lm["tangent"](u)
    n = vperp(t)
    a = Lm["axis"](u)
    return vadd(a, vmul(n, -side * wo)), vadd(a, vmul(n, side * wi))


def _glaive_x(y):
    (bx, by), (tx, ty) = GLAIVE_BUTT, GLAIVE_TIP
    return bx + (tx - bx) * (by - y) / (by - ty)


def _glaive(L):
    """Last Watch: lantern-headed glaive, drawn upright in its own frame (butt at (0,0), tip at (0,-GLAIVE_LEN)):
    spiked brass butt, dark shaft with a leather grip, a caged lantern, and the single-edged blade rising out of
    the lantern's roof like a flame."""
    mt = _metal(L)
    st = cloth_tones(STEEL, L, .5)
    wd = cloth_tones(WOOD, L, .25)
    lth = cloth_tones(BELT, L, .25)
    top = -GLAIVE_LEN
    yc = top + 252                      # collar
    yb, yt = yc - 20, yc - 80           # lantern glass bottom / top
    y0 = yt - 24                        # blade base
    ym = (yb + yt) / 2
    o = [C(0, ym, 62, GLOW, op=.26, flt="blur14")]
    # shaft, grip wrap, bands, butt spike
    o.append(P(f"M -4.4,-18 V {yc + 8} H 4.4 V -18 Z", wd["b"], stroke=LINE, sw=1.6))
    o.append(P(f"M -2,-20 V {yc + 8}", stroke=wd["h"], sw=1.3, op=.6) + P(f"M 2.6,-20 V {yc + 8}", stroke=wd["o"], sw=1.5, op=.8))
    g0, g1 = -590, -735
    o.append(P(f"M -5.4,{g0} V {g1} H 5.4 V {g0} Z", lth["b"], stroke=LINE, sw=1.3))
    o.append(P("".join(f"M -5.2,{y} L 5.2,{y - 7}" for y in range(g0 - 3, g1 + 6, -9)), stroke=lth["o"], sw=1.2, op=.9))
    for y in (-150, g0 + 4, g1 - 10, yc + 60):
        o.append(R(-6.2, y, 12.4, 6.5, mt["b"], rx=1.5, stroke=LINE, sw=1.1) + P(f"M -4.6,{y + 1.8} H 1", stroke=mt["hh"], sw=1, op=.8))
    o.append(P("M -6,-25 H 6 L 3.8,-8 L 0,5 L -3.8,-8 Z", mt["b"], stroke=LINE, sw=1.4) + P("M -3,-22 L -2,-9", stroke=mt["hh"], sw=1, op=.7))
    # blade
    B = [(-6, y0), (-15, y0 - 24), (-21, y0 - 64), (-18.5, y0 - 104), (-8, y0 - 133), (1, top), (5.5, y0 - 112), (8.5, y0 - 74),
         (23, y0 - 61), (9.5, y0 - 44), (8.5, y0 - 18), (6.5, y0)]
    blade = spline(B, closed=True, corners=(0, 5, 7, 8, 9, 11))
    edge = [(x + 6.5, y + 1) for x, y in B[1:5]] + [(1.5, top + 16)]
    o.append(P(blade, st["b"], stroke=LINE, sw=1.7))
    o.append(clip_to(blade, P(spline([B[0]] + B[1:6] + edge[::-1], closed=True), light(st["b"], .5))
                     + crescent(blade, (5, 1), st["s"], .8) + tline(edge, 1.0, st["o"], "even", op=.7)
                     + tline([(4, y0 - 20), (5, y0 - 70), (2.5, y0 - 118)], 1.4, "#ffffff", op=.7)
                     + E(0, y0 - 6, 18, 34, GLOW, op=.5, flt="blur6")
                     + P("".join(f"M {-1 + i * 3.6:.1f},{y0 - 22} v -9" for i in range(3)) + f"M -3,{y0 - 24} l 9.5,-5", stroke=st["o"], sw=1.0, op=.8)))
    # lantern: base plate, glass, cage bars, roof, socket
    glass = f"M -14,{yb} L 14,{yb} L 16.5,{yt} L -16.5,{yt} Z"
    gid = uid("il")
    o.append(f"<defs>{rad(gid, [(0, '#fffbe6', 1), (.5, GLOW, 1), (1, '#d98a2c', 1)], cx=.5, cy=.55, r=.6)}</defs>")
    o.append(P(glass, f"url(#{gid})", stroke=LINE, sw=1.4, flt="glow"))
    o.append(P(f"M 0,{ym + 12} C -7,{ym + 4} -3,{ym - 6} 0,{ym - 15} C 3,{ym - 6} 7,{ym + 4} 0,{ym + 12} Z", "#fffdf2", op=.95, flt="glow"))
    o.append(P(f"M -5.4,{yb} L -6.3,{yt} M 5.4,{yb} L 6.3,{yt} M -15.2,{ym} H 15.2", stroke=mt["o"], sw=1.6))
    o.append(P(f"M -5.4,{yb} L -6.3,{yt} M 5.4,{yb} L 6.3,{yt}", stroke=mt["b"], sw=.7, op=.9))
    o.append(P(f"M -18.5,{yb + 7} H 18.5 L 16,{yb - 1} H -16 Z", mt["b"], stroke=LINE, sw=1.3))
    o.append(P(f"M -21,{yt + 1} H 21 L 9,{yt - 15} H -9 Z", mt["b"], stroke=LINE, sw=1.4)
             + P(f"M -17,{yt - 1.5} L -7.5,{yt - 13}", stroke=mt["hh"], sw=1.2, op=.8) + P(f"M 6,{yt - 13} L 17.5,{yt - 1}", stroke=mt["o"], sw=2, op=.6))
    o.append(P(f"M -7.5,{yt - 15} H 7.5 L 6.5,{y0 + 3} H -6.5 Z", mt["s"], stroke=LINE, sw=1.2))
    o.append(P(f"M -5.6,{yc + 12} H 5.6 L 8.4,{yc - 13} H -8.4 Z", mt["b"], stroke=LINE, sw=1.3) + P(f"M -6,{yc - 10} L -3.4,{yc + 9}", stroke=mt["hh"], sw=1, op=.7))
    (bx, by), (tx, ty) = GLAIVE_BUTT, GLAIVE_TIP
    return G("".join(o), bx, by, 1, rot=round(math.degrees(math.atan2(tx - bx, by - ty)), 2))


def _boot(J, side, L):
    """Heavy mid-calf boot: thick-soled foot (kit shoe) + a shaft with a turned cuff and two buckled straps."""
    bt = cloth_tones(BOOT, L, .3)
    sv = tint(SILVER, L, .45)
    hip, kn, an = J["hip"][side], J["knee"][side], J["ankle"][side]
    gy = 965 + (J["H"] * .025 if side != J["weight"] else 0)
    s = 1.52
    o = [shoe(an[0] + side * 2, gy - 36 * s, side, "boot", BOOT, s, L, height=12)]
    Lm = limb([hip, kn, an], [(1.3, 29.5), (1.46, 29), (1.76, 23.5), (1.94, 22.5)], [(1.3, 27), (1.46, 27.5), (1.76, 22.5), (1.94, 21.5)], side)
    out_, in_ = Lm["outer"], Lm["inner"]
    d = spline(out_ + in_[::-1], closed=True, corners=(0, 3, 4, 7))
    cuff = spline([out_[0], in_[0]] + list(_across(Lm, 1.375, 30.5, 28.5, side))[::-1], closed=True, corners=(0, 1, 2, 3))
    g = [crescent(d, (9, 0), bt["s"], .9), tline([Lm["axis"](1.42), Lm["axis"](1.9)], 5, bt["h"], op=.3, bias=side * .0)]
    for u in (1.56, 1.78):
        a, b = _across(Lm, u, 28 if u < 1.7 else 24, 26.5 if u < 1.7 else 23, side)
        m = vadd(lerp(a, b, .5), (0, 2.5))
        g.append(tline([a, m, b], 6.5, bt["o"], "even") + tline([vadd(a, (0, -2.6)), vadd(m, (0, -2.6)), vadd(b, (0, -2.6))], 1.0, bt["h"], "even", op=.6))
        bk = lerp(a, b, .5 - side * .16)
        g.append(R(bk[0] - 4, bk[1] - 2.6, 8, 8.4, sv, rx=1.2, stroke=LINE, sw=1.0) + R(bk[0] - 1.8, bk[1] - .2, 3.6, 3.6, bt["o"], rx=.5))
    g.append(fold(vadd(an, (-12, -34)), vadd(an, (10, -26)), 2.2, bt["o"], .14, .7) + fold(vadd(an, (11, -18)), vadd(an, (-8, -12)), 2, bt["o"], -.14, .6))
    o.append(P(d, bt["b"], stroke=LINE, sw=2) + clip_to(d, "".join(g)))
    o.append(P(cuff, mix(bt["b"], bt["h"], .35), stroke=LINE, sw=1.6) + clip_to(cuff, crescent(cuff, (8, 0), bt["s"], .8)))
    return "".join(o), d


def _brass_hand(x, y, ang, L, s=1.0):
    """Brass hand resting open (kit hand in metal tones + lantern-glass knuckles and joint rings)."""
    mt = _metal(L)
    skm = dict(b=mt["b"], s=mt["s"], o=mt["o"], h=mt["h"], ln=mix(LINE, mt["o"], .3))
    o = hand(x, y, "relaxed", 1, s, ang, BRASS, sk=skm, L=L)
    fingers = [[(12, 38), (14, 51), (13.6, 60)], [(6.8, 43), (8.2, 59), (7.6, 71)], [(.5, 45), (.8, 62), (-.4, 75)], [(-6.4, 42.5), (-7.6, 58), (-7, 70)]]
    ext = [P("".join(f"M {x_ - 3.6:.1f},{y_:.1f} h 7.2" for f in fingers for x_, y_ in f[1:]), stroke=mt["o"], sw=1.3, op=.85)]
    ext += [C(f[0][0], f[0][1] - 1, 2.2, GLOW, flt="glow") for f in fingers]
    ext.append(P("M -11.5,2 Q 0,6 12,2 L 12,8 Q 0,12 -11.5,8 Z", mt["s"], stroke=LINE, sw=1.1) + P("M -5,6.5 H 5", stroke=GLOW, sw=2, flt="glow"))
    return o + f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})">{"".join(ext)}</g>'


def _brass_arm(sh, el, wr, L, hand_ang, hs):
    """Mechanical left arm (viewer right): plated upper arm, lantern-glass elbow, forearm with the dent she never
    repaired, brass hand. Drawn without the shoulder housing (see _pauldron)."""
    mt = _metal(L)
    up = limb([sh, el], [(.04, 21), (.3, 22), (.75, 18.5), (1, 17)], [(.04, 17), (.4, 19), (.8, 16.5), (1, 15.5)], 1)
    fo = limb([el, wr], [(0, 15.5), (.24, 20), (.6, 17), (1, 12.5)], [(0, 14.5), (.3, 17.5), (.7, 14), (1, 11.5)], 1)
    o = []
    for Lm, kind in ((up, "up"), (fo, "fo")):
        d = Lm["d"]
        g = [crescent(d, (8, 2), mt["s"], .95), crescent(d, (-2.4, -1), mt["h"], .5)]
        hi = [lerp(Lm["axis"](u), _across(Lm, u, 16, 16, 1)[1], .5) for u in (.16, .5, .86)]
        g.append(tline(hi, 4.4, mt["h"], op=.55) + tline(hi, 1.4, mt["hh"], op=.8))
        if kind == "up":
            for u in (.42, .78):
                a, b = _across(Lm, u, 26, 24, 1)
                m = vadd(lerp(a, b, .5), vmul(Lm["tangent"](u), 3))
                g.append(tline([a, m, b], 2.4, mt["o"], "even", op=.9) + tline([vadd(p, vmul(Lm["tangent"](u), 2.6)) for p in (a, m, b)], 1.0, mt["h"], "even", op=.7))
            g.append(_rivets([lerp(Lm["axis"](.6), _across(Lm, .6, 16, 13, 1)[k], .78) for k in (0, 1)] + [Lm["axis"](.6)], mt, 1.5))
        else:
            # vambrace seam + the tendon rod along it
            g.append(tline([lerp(Lm["axis"](u), _across(Lm, u, 15, 15, 1)[0], .42) for u in (.1, .5, .94)], 1.5, mt["o"], "even", op=.85))
            g.append(_rivets([lerp(Lm["axis"](u), _across(Lm, u, 15, 15, 1)[0], .64) for u in (.2, .82)], mt, 1.4))
            # the dent: a shallow ding with a dark upper lip, a bright lower lip and two stress creases
            c = lerp(Lm["axis"](.5), _across(Lm, .5, 16, 16, 1)[1], .3)
            g.append(E(c[0], c[1], 6.4, 4.8, mt["o"], op=.75, rot=20) + E(c[0] + 1, c[1] + 1.3, 5.2, 3.6, mt["s"], rot=20)
                     + tline([(c[0] - 5, c[1] + 3.6), (c[0] + 1, c[1] + 6), (c[0] + 6.4, c[1] + 2.6)], 1.5, mt["hh"], op=.9)
                     + tline([(c[0] - 6, c[1] - 3), (c[0] - 11, c[1] - 7)], 1.0, mt["o"], "tail", op=.8)
                     + tline([(c[0] + 6, c[1] - 2.6), (c[0] + 10, c[1] - 7.5)], 1.0, mt["o"], "tail", op=.8))
        o.append(P(d, mt["b"], stroke=LINE, sw=2) + clip_to(d, "".join(g)))
        o.append(rim_light([d], L, op=.9, up=.15, half=lerp(sh, wr, .5)[0] - 20))
    o.insert(1, _glass(el[0], el[1], 9.5, L))            # elbow lens sits over the upper arm, under the forearm cap
    o.append(_glass(el[0], el[1], 9.5, L))
    o.append(_brass_hand(wr[0], wr[1], hand_ang, L, .98))
    return "".join(o)


def _fig_body(J, X, L, sk):
    H, hs = J["H"], J["hs"]
    ct = cloth_tones(COAT, L, .2)
    fc = cloth_tones(COAT_FACE, L, .22)
    ut = cloth_tones(UNIFORM, L, .25)
    tr = cloth_tones(TROUSER, L, .2)
    lin_c = tint(COAT_IN, L)
    blt = cloth_tones(BELT, L, .25)
    mt = _metal(L)
    sv = tint(SILVER, L, .45)
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    hy = (J["hip"][-1][1] + J["hip"][1][1]) / 2
    chest = J["chest_y"]
    HEM = J["knee"][-1][1] + H * 1.0
    by = J["crown"] + 3.12 * H                       # belt line
    o = []
    # ---- coat silhouette: her left panel (viewer right) is swept back by the brass arm, the hem swings
    T2 = torso_shape(J, ease=9, hem_y=HEM, hem_flare=20, k=1.0, waist_k=1.05)
    R_, L_ = list(T2["right"]), list(T2["left"])
    R_[-1] = vadd(R_[-1], (52, -20))
    L_[-1] = vadd(L_[-1], (-8, 4))
    for S_, bow in ((R_, 7), (L_, -3)):         # a clean A-line from the waist to the hem (no hip bump)
        for i, t in ((7, .16), (8, .34), (9, .66)):
            S_[i] = vadd(lerp(S_[6], S_[10], t), (bow * math.sin(math.pi * t), 0))
    hemR, hemL = R_[-1], L_[-1]
    fe = (hemR[0] - 60, hemR[1] + 22)           # bottom corner of the swept-back front edge
    hem_mid = [fe, (cx_h + 30, HEM + 6), (cx_h - 16, HEM - 2), (hemL[0] + 40, hemL[1] + 8)]
    poly = R_ + hem_mid + L_[::-1]
    nR = len(R_)
    coat = spline(poly, closed=True, corners=(0, nR - 1, nR, nR + len(hem_mid), len(poly) - 1))
    # coat back / lining seen between the open fronts
    back = spline([(J["pelvis"][-1][0] - 4, hy - 10), (J["pelvis"][1][0] + 10, hy - 10), (hemR[0] - 8, hemR[1] - 2), (cx_h + 30, HEM - 12),
                   (cx_h - 20, HEM - 16), (hemL[0] + 6, hemL[1] - 12)], closed=True, corners=(0, 1, 2, 5))
    o.append(clip_to(coat, P(back, lin_c, stroke=LINE, sw=1.8)) + clip_to([back], clip_to(coat, "".join(fold((x0, hy + 30), (x1, HEM - 20), 4, mix(lin_c, "#000000", .4), bd, .8)
             for x0, x1, bd in ((cx_h - 4, cx_h - 10, .02), (cx_h + 26, cx_h + 44, -.02), (cx_h - 40, cx_h - 62, .02))))))
    # ---- legs: uniform trousers bloused into heavy boots
    legs = []
    for side in (-1, 1):
        hip, kn, an = J["hip"][side], J["knee"][side], J["ankle"][side]
        TL = trouser_leg(hip, kn, an, side, k=1.14, ease=5, hem=25, end=1.4)
        boot, bd_ = _boot(J, side, L)
        legs += [TL["d"], bd_]
        o.append(clip_to([coat, f"M -300,{HEM - 30:.0f} H 300 V 1100 H -300 Z"], P(TL["d"], tr["b"], stroke=LINE, sw=2)) + clip_to(TL["d"], crescent(TL["d"], (10, 0), tr["s"], .9)
                 + fold(vadd(kn, (-side * 12, -18)), vadd(kn, (side * 8, 6)), 2.4, tr["o"], .1, .7)
                 + fold(vadd(kn, (side * 9, -4)), vadd(kn, (-side * 3, 22)), 2.0, tr["o"], -.1, .55)
                 + zfolds(TL["axis"](1.2), TL["axis"](1.38), 2, 20, tr["o"], 2.4, seed=4 + side, op=.7)
                 + tline([vadd(TL["axis"](.12), (side * 3, 0)), vadd(TL["axis"](1.3), (side * 3, 0))], 1.0, tr["h"], op=.4)))
        o.append(boot)
    o.append(rim_light(legs, L, occl=[coat], op=.9, up=.15, half=J["hip"][1][0]))
    # ---- uniform tunic, baldric, belt
    T = torso_shape(J, ease=3, k=.98, hem_y=J["crotch"][1] + H * .1)
    belt = [(J["pelvis"][-1][0] - 8, by - H * .03), (cx_h, by + 4), (J["pelvis"][1][0] + 8, by + H * .035)]
    p0, p1 = _hp(J, (-34, 126)), (J["pelvis"][1][0] - 2, by - 4)
    det = [crescent(T["d"], (20, 4), ut["s"], .95), soft_light(T["d"], L, (-140, 180, 280, 300), .1, .3, .12, .6),
           tline([_hp(J, (-1, 112)), (cx_w - 1, wy), (cx_h - 1, by)], 1.5, LINE, "even", op=.9),
           tline([_hp(J, (1.4, 114)), (cx_w + 1.4, wy), (cx_h + 1.4, by)], 1.0, ut["h"], "even", op=.6),
           fold((cx_w - 30, wy - 26), (cx_w - 8, wy - 4), 2.6, ut["o"], .1, .7), fold((cx_w + 34, wy - 30), (cx_w + 10, wy - 2), 2.6, ut["o"], -.1, .7),
           tline([(cx_w - 44, chest + 16), (cx_w - 22, chest + 27), (cx_w - 6, chest + 22)], 3, ut["o"], op=.5),
           tline([(cx_w + 46, chest + 14), (cx_w + 24, chest + 26), (cx_w + 8, chest + 22)], 3, ut["o"], op=.55),
           tline([p0, lerp(p0, p1, .5), p1], 10.5, LINE, "even"), tline([p0, lerp(p0, p1, .5), p1], 8, blt["b"], "even"),
           tline([vadd(p, (1, -2.6)) for p in (p0, lerp(p0, p1, .5), p1)], 1.0, blt["h"], "even", op=.6),
           tline([vadd(p, (0, 13)) for p in belt], 7, ut["o"], "even", op=.7),
           tline(belt, 16.5, LINE, "even"), tline(belt, 13.5, blt["b"], "even"),
           tline([vadd(p, (0, -4.6)) for p in belt], 1.1, blt["h"], "even", op=.6), tline([vadd(p, (0, 4.4)) for p in belt], 1.3, blt["o"], "even", op=.9)]
    det += [_stud(lerp(_hp(J, (-1, 112)), (cx_w - 1, wy), t)[0] + .4, lerp(_hp(J, (-1, 112)), (cx_w - 1, wy), t)[1], L, 2.6) for t in (.3, .62, .94)]
    o.append(outline(T["d"], 1.1) + P(T["d"], ut["b"]) + clip_to(T["d"], "".join(det)) + P(T["d"], stroke=LINE, sw=2.0))
    bm = lerp(p0, p1, .47)
    o.append(G(R(-6.5, -5.5, 13, 11, sv, rx=2, stroke=LINE, sw=1.1) + R(-3.2, -2.6, 6.4, 5.2, blt["b"], rx=1), bm[0], bm[1], rot=round(math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0])), 1)))
    bk = (cx_h, by + 4)
    o.append(R(bk[0] - 11, bk[1] - 10.5, 22, 21, sv, rx=3, stroke=LINE, sw=1.4) + R(bk[0] - 7.6, bk[1] - 7.2, 15.2, 14.4, mix(sv, "#1a2028", .62), rx=2)
             + P(f"M {bk[0] - 2.6},{bk[1] - 4.4} q 2.6,-2.6 5.2,0 Z M {bk[0] - 3.2},{bk[1] - 3.8} h 6.4 l .5,7 h -7.4 Z", sv)
             + R(bk[0] - 1.3, bk[1] - 2, 2.6, 4, GLOW, flt="glow") + P(f"M {bk[0] - 9},{bk[1] - 8} v 12", stroke="#ffffff", sw=1, op=.6))
    o.append(rim_light([T["d"]], L, op=.85, up=.15, half=cx_w + 20))
    # ---- arms: skeleton first (the coat opening follows the brass arm)
    shL, shR = J["sh"][-1], J["sh"][1]
    elR = (shR[0] + 53, shR[1] + 136)
    wrR = (J["pelvis"][1][0] + 16, by - 10)
    grip = (_glaive_x(shL[1] + 84), shL[1] + 84)
    fd = vnorm((-.78, -.62))
    hang = _ang((0, 0), fd)
    hsz = .95
    wrL = vsub(grip, rot((3 * hsz, 58 * hsz), hang))
    elL = vsub(wrL, vmul(fd, 40))
    # ---- coat fronts (masked by the opening)
    topn = _hp(J, (0, 98))
    e0 = (cx_h + 72, HEM - 190)
    sR = [_hp(J, (27, 108)), (cx_w + 26, chest + 22), (cx_w + 36, wy - 6), (wrR[0] + 12, by - 30), (wrR[0] + 20, by + 44),
          e0, vadd(fe, vmul(vsub(fe, e0), .3))]
    sL = [_hp(J, (-27, 108)), (cx_w - 26, chest + 22), (cx_w - 28, wy), (cx_h - 38, hy), (cx_h - 50, HEM - 150), (hemL[0] + 54, HEM + 40)]
    split = spline([topn] + sR + sL[::-1], closed=True, corners=(0, len(sR), len(sR) + 1))
    folds = [fold((x0, y0), (x1, y1), w_, col, bd, op_) for x0, y0, x1, y1, w_, col, bd, op_ in (
        (J["waist"][-1][0] - 2, wy + 14, J["pelvis"][-1][0] - 22, HEM - 6, 4.2, ct["s"], .025, .75),
        (cx_w - 40, wy + 60, hemL[0] + 30, HEM - 22, 3.4, ct["s"], -.02, .6),
        (J["waist"][1][0] + 34, by + 60, hemR[0] - 30, hemR[1] + 4, 4.6, ct["o"], -.04, .7),
        (J["waist"][1][0] + 46, by + 130, hemR[0] - 8, hemR[1] - 14, 3.4, ct["o"], -.05, .6),
        (shL[0] + 18, shL[1] + 48, shL[0] + 36, shL[1] + 92, 2.6, ct["s"], .12, .6),
        (cx_w - 44, wy - 24, cx_w - 30, wy + 6, 2.6, ct["s"], .1, .55))]
    pk = [(J["pelvis"][-1][0] - 6, hy + 26), (cx_h - 44, hy + 34), (cx_h - 45, hy + 50), (J["pelvis"][-1][0] - 8, hy + 43)]
    pocket = (tline([vadd(p, (1, 3)) for p in pk[:2]], 6, ct["o"], "even", op=.7) + P(spline(pk, closed=True, corners=(0, 1, 2, 3), tension=.5), ct["b"], stroke=LINE, sw=1.4)
              + tline([vadd(p, (0, 3)) for p in pk[:2]], 1.0, ct["h"], "even", op=.6) + _stud(lerp(pk[2], pk[3], .5)[0], lerp(pk[2], pk[3], .5)[1] - 5, L, 2.4))
    btn = "".join(_stud(cx_w - 37 - i * 2.2, wy + 4 + i * 34, L, 3) for i in range(3))
    body = (P(coat, ct["b"]) + crescent(coat, (24, 4), ct["s"], .95) + soft_light(coat, L, (-150, 190, 300, 320), .12, .22, .1, .6) + "".join(folds)
            + tline([(hemL[0] + 3, hemL[1] - 11), (hemL[0] + 40, hemL[1] - 3)], 1.2, sv, "even", op=.7) + pocket + btn)
    o.append(mask_to([coat], [split], P(coat, "none", stroke=LINE, sw=4.4)))
    o.append(mask_to([coat], [split], body))
    o.append(mask_to([coat], [split], P(coat, "none", stroke=LINE, sw=2.2) + P(split, "none", stroke=LINE, sw=4.2)))
    o.append(mask_to([coat], [split], rim_light([coat], L, op=.9, up=.15)))
    # front-edge piping and the hem corner turning to show the lining
    fa, fc_ = lerp(e0, fe, .5), lerp(fe, hemR, .46)
    o.append(clip_to(coat, tline([vadd(p, (-3.4, 0)) for p in sL[2:6]], 1.3, sv, "even", op=.75) + tline([vadd(p, (3.6, 0)) for p in (sR[4], e0, fa)], 1.3, sv, "even", op=.6)))
    flap = spline([fa, fe, fc_, vadd(lerp(fa, fc_, .5), (9, -7))], closed=True, corners=(0, 1, 2), tension=.8)
    o.append(P(flap, lin_c, stroke=LINE, sw=1.7) + tline([fa, vadd(lerp(fa, fc_, .5), (9, -7)), fc_], 1.1, sv, "even", op=.6))
    # lapels
    for s_ in (-1, 1):
        lp = [_hp(J, (s_ * 27, 108)), _hp(J, (s_ * 60, 117)), _hp(J, (s_ * 90, 139)), (cx_w + s_ * 47, chest + 40), (cx_w + s_ * (32 if s_ < 0 else 38), wy - 18),
              (cx_w + s_ * (27.5 if s_ < 0 else 35), wy + 2), (cx_w + s_ * 25.5, chest + 22)]
        ld = spline(lp, closed=True, corners=(0, 1, 2, 5), tension=.7)
        o.append(tline([vadd(p, (1.5, 4)) for p in lp[1:6]], 7, ct["o"], "even", op=.6) + P(ld, fc["b"], stroke=LINE, sw=1.7)
                 + clip_to(ld, crescent(ld, (7 + s_ * 3, 3), fc["s"], .9) + tline([lerp(p, (cx_w + s_ * 26, chest + 30), .1) for p in lp[1:6]], 1.2, sv, "even", op=.85 if s_ < 0 else .55)))
    pin = _hp(J, (-62, 151))
    o.append(_lantern_pin(pin[0], pin[1], 1.25 * hs, L, rot=-8))
    # ---- brass arm
    o.append(_brass_arm(shR, elR, wrR, L, 14, hs))
    hole = [_hp(J, (SHOULDER[0] - 33, SHOULDER[1] - 26)), _hp(J, (SHOULDER[0] - 17, SHOULDER[1] + 2)), _hp(J, (SHOULDER[0] - 13, SHOULDER[1] + 36)),
            (shR[0] - 8, shR[1] + H * .44)]
    o.append(tline(hole, 8, LINE, "even") + tline(hole, 5.6, blt["b"], "even"))
    o.append(_pauldron(shR[0] + 2, shR[1] + 4, .95 * hs, L))
    # ---- Last Watch, then the flesh arm that plants it
    o.append(_glaive(L))
    upS = limb([shL, elL], [(0, 25.5), (.3, 25.5), (.7, 22.5), (1, 21.5)], [(.18, 17), (.5, 20), (1, 20)], -1)
    dn = vperp(fd)
    cuf0 = vsub(wrL, vmul(fd, 13))
    fore = spline([vadd(elL, vmul(dn, 20)), vadd(cuf0, vmul(dn, 18.5)), vsub(cuf0, vmul(dn, 18.5)), vsub(elL, vmul(dn, 19.5)), vadd(elL, vmul(fd, -13))],
                  closed=True, corners=(1, 2), tension=.8)
    cuff = spline([vadd(cuf0, vmul(dn, 20)), vadd(vadd(wrL, vmul(fd, 3)), vmul(dn, 18.5)), vsub(vadd(wrL, vmul(fd, 3)), vmul(dn, 18.5)), vsub(cuf0, vmul(dn, 20))],
                  closed=True, corners=(0, 1, 2, 3))
    lay = (P(upS["d"], ct["b"], stroke=LINE, sw=2.1) + clip_to(upS["d"], crescent(upS["d"], (9, 2), ct["s"], .92)
           + fold(vadd(upS["axis"](.3), (6, 0)), vadd(upS["axis"](.74), (5, 0)), 2.2, ct["s"], -.05, .5)
           + fold_fan(vadd(elL, (6, -10)), -64, 3, 26, 34, ct["o"], 2.3, seed=6, op=.8)))
    o.append(_set_in(T2, -1, lay))
    o.append(tline([L_[2], (shL[0] + 3, shL[1] + 22), vadd(L_[4], (-4, -4))], 1.3, LINE, "tail", op=.8))
    o.append(P(fore, ct["b"], stroke=LINE, sw=2.1) + clip_to(fore, crescent(fore, (7, 4), ct["s"], .92) + fold(vadd(elL, (-2, 12)), vadd(elL, (-22, 2)), 2.4, ct["o"], .2, .7)))
    o.append(P(cuff, fc["b"], stroke=LINE, sw=1.9) + clip_to(cuff, crescent(cuff, (6, 4), fc["s"], .9)) + tline([vadd(cuf0, vmul(dn, 19)), vsub(cuf0, vmul(dn, 19))], 1.2, sv, "even", op=.8))
    o.append(_stud(lerp(cuf0, wrL, .5)[0] + dn[0] * 9, lerp(cuf0, wrL, .5)[1] + dn[1] * 9, L, 2.4))
    # hand: palm behind the shaft, fingers wrapped in front (thumb up)
    def loc(p):
        q = rot(vsub(p, wrL), -hang)
        return (q[0] / hsz, q[1] / hsz)
    a_, b_ = loc((_glaive_x(grip[1] - 46), grip[1] - 46)), loc((_glaive_x(grip[1] + 46), grip[1] + 46))
    lth = cloth_tones(BELT, L, .25)
    seg = (P(f"M {a_[0]:.1f},{a_[1]:.1f} L {b_[0]:.1f},{b_[1]:.1f}", stroke=LINE, sw=13.8 / hsz, cap="butt")
           + P(f"M {a_[0]:.1f},{a_[1]:.1f} L {b_[0]:.1f},{b_[1]:.1f}", stroke=lth["b"], sw=10.8 / hsz, cap="butt"))
    o.append(hand(wrL[0], wrL[1], "hold", 1, hsz, hang, SKIN, sk=sk, L=L, prop_under=seg))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): 8 heads, weight on her right leg (viewer left), Last Watch planted like a
    standard in the flesh hand, the brass hand on her belt pushing the coat back."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    H0 = 144 * (965 - 18) / (24 + 8 * 144)
    J = contrapposto(heads=8, head_top=-96, weight=-1, tilt=4.5, sw=H0 * .86, hw=H0 * .6, free_out=1.45)
    Hp = _head_parts(X, L, body=False)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"])]
    o.append(_fig_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["neck"]) + _hf(J, Hp["nfront"]) + _hf(J, Hp["face"]))
    return "".join(o), 1.04


# ------------------------------------------------------------------ chibi
CHIBI_MOODS = {"default": dict(eyes="normal", mouth="frown"), "happy": dict(eyes="closed", mouth="cat"),
               "dead": dict(eyes="dead", mouth="flat", hl=False), "shock": dict(eyes="wide", mouth="o")}


def _chibi_hair(front, mood):
    def draw(H):
        L = H["L"]
        hr = hair_tones(HAIR, L, HAIR_HI)
        if not front:
            dome = spline([(-44, -126), (-48, -148), (-40, -172), (0, -184), (40, -172), (48, -148), (44, -126), (0, -134)], closed=True)
            return outline([dome], 1.9) + P(dome, hr["o"])
        outer = [(-45.5, -133), (-49.5, -150), (-43, -170), (-38, -178), (-33.5, -176), (-22, -186), (-15, -183.5), (-2, -190), (6, -187), (18, -189),
                 (25, -185), (36, -180), (42, -172), (49.5, -150), (45.5, -133)]
        inner = [(41.5, -136), (40, -146), (31, -156.5), (0, -160.5), (-31, -156.5), (-40, -146), (-41.5, -136)]
        cap = spline(outer + inner, closed=True, corners=(0, 4, 6, 8, 10, 14, 15, 17, 19, 21))
        o = [outline([cap], 1.7), P(cap, hr["b"])]
        o.append(clip_to(cap, crescent(cap, (7, 3), hr["s"], .9) + tline([(-40, -152), (-28, -170), (-6, -178), (14, -177)], 6, hr["ring"], op=.45)
                         + "".join(tline([(x, y), (x + (1.5 if x < 0 else -1.5), y + 11)], 2.4, hr["s"], "tail")
                                   for x, y in ((-33, -175), (-14.5, -183), (6.5, -186.5), (25.5, -184)))
                         + "".join(tline([(s_ * 47, -148), (s_ * 44, -134)], 5, mix(hr["s"], SKIN, .5), op=.6) for s_ in (-1, 1))))
        o.append(P(cap, stroke=LINE, sw=1.5))
        # the jaw scar, stern brows
        o.append(clip_to(H["face_d"], tline([(-41, -112), (-38, -101), (-29, -92.5), (-20, -89.5)], 2.2, SCAR)))
        if mood in ("default", "dead"):
            o.append("".join(tline([(s_ * 29, -136.5), (s_ * 19, -134.5), (s_ * 9.5, -130.5)], 3.6, BROW, "brush") for s_ in (-1, 1)))
        elif mood == "shock":
            o.append("".join(tline([(s_ * 28, -139), (s_ * 19, -142), (s_ * 10, -140)], 3, BROW, "brush") for s_ in (-1, 1)))
        o.append(rim_light([cap], L, op=.8, half=10))
        return "".join(o)
    return draw


def _chibi_glaive(L):
    """Tiny Last Watch leaning in the crook of the brass arm."""
    mt = _metal(L)
    st = cloth_tones(STEEL, L, .5)
    g = [C(0, -160, 20, GLOW, op=.32, flt="blur6"),
         P("M 0,2 V -150", stroke=LINE, sw=6.4) + P("M 0,1 V -150", stroke=tint(WOOD, L), sw=3.6),
         P("M -3.4,-1 H 3.4 L 0,6 Z", mt["b"], stroke=LINE, sw=1.2),
         P("M -4,-176 C -11,-190 -8,-204 1,-213 C 4,-202 6,-196 5,-190 L 11,-187 L 5,-183 L 4,-176 Z", st["b"], stroke=LINE, sw=1.8),
         P("M -2,-180 C -6,-190 -5,-200 0,-208", stroke="#ffffff", sw=1.4, op=.8),
         P("M -8,-150 H 8 L 9,-172 H -9 Z", GLOW, stroke=LINE, sw=1.7), E(0, -161, 3.6, 7, "#fffbe6", flt="glow"),
         P("M -3,-150 L -3.4,-172 M 3,-150 L 3.4,-172", stroke=mt["o"], sw=1.2),
         P("M -10.5,-146 H 10.5 L 9,-151 H -9 Z M -11.5,-171 H 11.5 L 5,-179 H -5 Z", mt["b"], stroke=LINE, sw=1.4)]
    return G("".join(g), 39, 0, 1, rot=8)


@svg_scope
def chibi(variant=None, mood="default"):
    """Chibi frame (feet at (0,0), ~200 tall): arms crossed (one brass), a tiny lantern-glaive in the crook of
    her arm, a stern face with one small sweat drop."""
    M = dict(CHIBI_MOODS.get(mood, CHIBI_MOODS["default"]))
    L = norm_lit()
    ct, fc = cloth_tones(COAT, L, .2), cloth_tones(COAT_FACE, L, .22)
    mt = _metal(L)
    sv = tint(SILVER, L, .45)
    sk = skin_tones(SKIN, L)

    def clothes(H):
        g = [P("M -9,-90 H 9 L 11,-31 H -11 Z", tint(UNIFORM, L)), P("M 0,-88 V -32", stroke=LINE, sw=1.2),
             P("M -27,-41 Q 0,-37 27,-41", stroke=LINE, sw=6.4) + P("M -27,-41 Q 0,-37 27,-41", stroke=tint(BELT, L), sw=4),
             R(-5, -44.5, 10, 9.5, sv, rx=1.5, stroke=LINE, sw=1.2) + R(-1.4, -42, 2.8, 4.4, GLOW)]
        for s_ in (-1, 1):
            g.append(P(f"M {s_ * 9},-90 L {s_ * 23},-86 L {s_ * 15},-62 L {s_ * 10.5},-46 Z", fc["b"], stroke=LINE, sw=1.5))
            g.append(P(f"M {s_ * 30},-37 L {s_ * 11},-34 L {s_ * 13},-13 L {s_ * 31},-17 Z", ct["b"], stroke=LINE, sw=1.6)
                     + P(f"M {s_ * 14},-31 L {s_ * 15.5},-15", stroke=sv, sw=1, op=.7))
            g.append(P(f"M {s_ * 7},-90 L {s_ * 12},-101 L {s_ * 27},-93 L {s_ * 20},-83 Z", fc["b"], stroke=LINE, sw=1.6))
        g.append(_lantern_pin(-15.5, -74, .48, L, rot=-8))
        return "".join(g)

    def arms(H):
        la = taper([(-25, -84), (-35, -69), (-25, -57), (8, -53)], 16, "even")
        ra = taper([(25, -84), (38, -69), (26, -60), (-7, -61)], 16, "even")
        mit = lambda x, y: spline([(x - 8, y - 4), (x - 2, y - 9), (x + 6, y - 7), (x + 9, y), (x + 4, y + 7), (x - 5, y + 7), (x - 9, y + 2)], closed=True)
        g = [outline([la, ra], 1.6), P(la, ct["b"], stroke=LINE, sw=1.6) + clip_to(la, crescent(la, (4, 3), ct["s"], .9)),
             P(mit(13, -52), sk["b"], stroke=LINE, sw=1.6),
             P(ra, mt["b"], stroke=LINE, sw=1.6) + clip_to(ra, crescent(ra, (4, 3), mt["s"], .9) + tline([(26, -82), (34, -72), (25, -63.5), (0, -63.5)], 2, mt["hh"], op=.8)
                                                           + P("M 12,-68 V -53 M 2,-68 V -53", stroke=mt["o"], sw=1.3)),
             P(mit(-12, -61), mt["b"], stroke=LINE, sw=1.6) + C(-13, -63, 1.6, GLOW, flt="glow"),
             C(36, -68, 4.6, mt["o"], stroke=LINE, sw=1.2) + C(36, -68, 3, GLOW, flt="glow"),
             E(17, -57.5, 2.6, 1.8, mt["o"], rot=10) + P("M 14.6,-56 Q 17,-54.4 19.6,-56.4", stroke=mt["hh"], sw=1),   # the dent
             rim_light([ra], L, op=.7, up=.2)]
        if mood in ("default", "shock"):
            g.append(sweat(37, -166, .62))
        return "".join(g)

    return chibi_body(SKIN, dict(top=COAT, bottom=TROUSER, shoes=BOOT, trim=None), iris=IRIS_DRAW, pose="hug",
                      hair_back=_chibi_hair(False, mood), hair_front=_chibi_hair(True, mood), extra=clothes,
                      prop_back=_chibi_glaive(L), prop=arms, **M)
