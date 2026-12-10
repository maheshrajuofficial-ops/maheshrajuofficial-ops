"""High Tallier Severin Ashgrave (300+, looks about 60): the serene white saint who is the story's calm, beautiful
threat.

One look (VARIANTS = [None]): tall, narrow, perfectly symmetrical and still. Long straight white hair parted in the
middle and tied at the nape (one single strand out of place), pale colourless eyes with no catchlights, a thin gold
circlet, immaculate white high-collared robes with a gold-embroidered mantle and a long gold Tally stole, spotless
white gloves folded in front, and a faint halo of gold light behind the head.
Signature default: a serene, almost kind, closed-lip near-smile with highlight-less eyes.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#efe9e4"
HAIR = "#eeeef2"
IRIS = "#d0d6dd"
IRIS_DRAW = "#a9b4c8"       # the palette iris, a little deeper so a pale iris still reads on pale skin
BROW = "#9d9ab2"
ROBE = "#f2f0ec"
GOLD, GOLD_D, GOLD_HI = "#d2a644", "#7a5a18", "#fff0b0"
GLOVE = "#ffffff"
SHOE = "#ebe7e0"
COOL = "#a49fc0"            # lavender-gray shadow tone for everything white
COOL_D = "#5b5678"

PROFILE = dict(name="High Tallier Severin Ashgrave", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, robe=ROBE, gold=GOLD, gloves=GLOVE),
               notes="Perfectly symmetrical and still. One strand of hair out of place (viewer-right, rising from the crown). "
                     "Halo of gold light behind the head is part of head()/figure(). Eyes have no highlights by default.")

FACE = dict(arch="gaunt", width=.9, jaw=.9, length=1.04, chin=.94)
EYE = dict(w=29, hu=10.2, hl=5.2, slant=.9, r=10.6, lid=.1, lash=3.1, crease=4.4, flick=4.2)


def _cl(root, tip, w, bow=0.0, curl=0.0, **kw):
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, **kw)


# ------------------------------------------------------------------ tones
def _skin(L):
    b = tint(SKIN, L, .35)
    s = mix(mix(b, COOL, .42), L["shade"], .1)
    o = mix(mix(b, COOL_D, .5), L["shade"], .12)
    return dict(b=b, s=s, o=o, h=mix(b, "#fffdf6", .55), ln=mix(LINE, o, .35), lip=mix(b, "#b86a78", .42), blush="#f2889a")


def _hair_t(L):
    b = tint(HAIR, L, .3)
    s = mix(mix(b, COOL, .5), L["shade"], .08)
    o = mix(mix(b, COOL_D, .55), L["shade"], .1)
    return dict(b=b, s=s, o=o, h="#ffffff", ring="#ffffff", strand=mix(b, "#8c88a8", .5), strand_hi="#ffffff")


def _white(L, base=ROBE):
    b = tint(base, L, .3)
    s = mix(mix(b, COOL, .5), L["shade"], .1)
    o = mix(mix(b, COOL_D, .6), L["shade"], .1)
    return dict(b=b, s=s, o=o, h="#ffffff")


def _gold(L):
    b = tint(GOLD, L, .35)
    return dict(b=b, s=mix(b, mix(GOLD_D, L["shade"], .15), .5), o=mix(b, "#2a1a06", .62), h=mix(b, GOLD_HI, .6))


def _soft(cx, cy, rx, ry, col, op):
    gid = uid("sg")
    return f"<defs>{rad(gid, [(0, col, op), (.55, col, op * .55), (1, col, 0)])}</defs>" + E(cx, cy, rx, ry, f"url(#{gid})")


# ------------------------------------------------------------------ Tally sigils (invented geometric marks, no letters)
def _sigil_d(k, x, y, s):
    """Path data (stroke only) for one of a few small geometric marks, centred at (x, y)."""
    f = lambda px, py: f"{x + px * s:.1f},{y + py * s:.1f}"
    if k == 0:    # four tally strokes struck through
        return "".join(f"M {f(i * 2.2 - 3.3, -4.4)} L {f(i * 2.2 - 3.3, 4.4)} " for i in range(4)) + f"M {f(-5.2, 3)} L {f(5.2, -3)}"
    if k == 1:    # diamond with a dot-line
        return f"M {f(0, -5.4)} L {f(4.2, 0)} L {f(0, 5.4)} L {f(-4.2, 0)} Z M {f(0, -2)} L {f(0, 2)}"
    if k == 2:    # ringed cross
        return (f"M {f(0, -4.6)} A {4.6 * s:.1f},{4.6 * s:.1f} 0 1 1 {f(0, 4.6)} A {4.6 * s:.1f},{4.6 * s:.1f} 0 1 1 {f(0, -4.6)} Z "
                f"M {f(0, -6.4)} L {f(0, 6.4)} M {f(-6.4, 0)} L {f(6.4, 0)}")
    return f"M {f(-4.4, 4)} L {f(0, -4.8)} L {f(4.4, 4)} Z M {f(-6, 4)} L {f(6, 4)} M {f(0, -1)} L {f(0, 4)}"


def _sigil(k, x, y, s, g, w=1.1, op=.95):
    return P(_sigil_d(k % 4, x, y, s), stroke=g["b"], sw=w, op=op)


# ------------------------------------------------------------------ hair
def _hair():
    H = {}
    H["dome"] = spline([(-52, 8), (-57, -30), (-51, -68), (-31, -94), (0, -104), (31, -94), (51, -68), (57, -30), (52, 8), (34, -6), (0, -10), (-34, -6)], closed=True)
    # tail tied at the nape: three long clumps falling behind the neck
    H["tail"] = [_cl((-16, 30), (-12, 250), 32, .08, .1, belly=.5), _cl((16, 30), (13, 258), 32, .08, .1, belly=.5), _cl((0, 34), (0, 272), 34, 0, 0, belly=.45)]
    # skull cover, parted in the middle, hairline arching high
    H["cap"] = spline([(-53, 0), (-58, -32), (-52, -70), (-31, -95), (0, -106), (31, -95), (52, -70), (58, -32), (53, 0),
                       (47, -10), (46, -30), (37, -48), (19, -61), (0, -65), (-19, -61), (-37, -48), (-46, -30), (-47, -10)],
                      closed=True, corners=(0, 8, 9, 17))
    # long clumps combed from the part, sweeping back over the ears
    H["sweep"] = [_cl((-3, -101), (-52, -4), 34, .22, .1, belly=.5), _cl((3, -101), (52, -4), 34, .22, .1, belly=.5),
                  _cl((-18, -98), (-57, -34), 28, .2, 0, belly=.5), _cl((18, -98), (57, -34), 28, .2, 0, belly=.5),
                  _cl((-2, -78), (-40, -40), 20, .18, 0, belly=.5), _cl((2, -78), (40, -40), 20, .18, 0, belly=.5)]
    # two face-framing locks, one each side
    H["locks"] = [_cl((-47, -38), (-50, 62), 15, .1, -.1, belly=.5), _cl((47, -38), (50, 62), 15, .1, -.1, belly=.5)]
    # the one strand out of place: rises from the crown and curls
    H["stray"] = [_cl((13, -100), (34, -134), 4.2, -.25, -.9, belly=.5, exp=.8)]
    H["flow"] = (0, -96)
    return H


def _hair_back(Hh, hr, L, occl=()):
    back = mix(hr["s"], hr["o"], .5)
    ds = [Hh["dome"]] + [c.d for c in Hh["tail"]]
    return "".join([outline(ds, 1.4), P(Hh["dome"], back),
                    hair_layer(Hh["tail"], mix(hr["b"], hr["s"], .6), 1.0, 0, shadow=back, edge=(3, 4), span=(.3, 1)),
                    rim_light(ds, L, occl=occl, op=.8, half=10)])


def _hair_front(Hh, hr, L, X, occl=()):
    cap = Hh["cap"]
    pieces = Hh["sweep"] + Hh["locks"]
    ln = mix(LINE, hr["o"], .35)
    o = [outline([cap] + [c.d for c in pieces + Hh["stray"]], 1.2), P(cap, hr["b"])]
    o.append(hair_layer(Hh["sweep"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4.5), span=(.3, 1), line=ln))
    o.append(hair_layer(Hh["locks"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 4), span=(.2, 1), line=ln))
    o.append(hair_layer(Hh["stray"], hr["b"], .9, 0, span=(.1, 1), line=ln))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, '#ffffff', .85), (.28, '#ffffff', 0), (.6, hr['s'], 0), (1, hr['s'], .6)])}</defs>" + R(-90, -150, 180, 230, f"url(#{gid})"))
    ring = angel_ring(0, -40, 58, 56, 205, 335, 14, 14, 3.6, "#ffffff", flow=Hh["flow"], seed=4, op=.85, jag=.5)
    part = tline([(0, -104), (0, -86), (-.5, -66)], 1.5, hr["o"], "tail", op=.9)
    o.append(clip_to([cap] + [c.d for c in pieces], shade + ring + part))
    for c in pieces:
        o.append(clump_strands(c, mix(hr["s"], hr["o"], .45), (-.3, .25), 1.0, (.2, .9)))
    # cool occlusion where the locks leave the head
    o.append(clip_to([c.d for c in Hh["locks"]], "".join(tline([(s * 52, -30), (s * 50, 20)], 8, hr["o"], op=.28) for s in (-1, 1))))
    if X.get("wet"):
        o.append(wet_streaks(Hh["sweep"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["locks"], seed=3))
    o.append(rim_light([cap] + [c.d for c in pieces + Hh["stray"]], L, occl=occl, op=.9, half=6))
    return "".join(o)


def _circlet(L, X):
    """Thin gold band across the brow with a small diamond at the centre."""
    g = _gold(L)
    pts = [(-55, -34), (-46, -55), (-26, -69), (0, -73.5), (26, -69), (46, -55), (55, -34)]
    o = [tline(pts, 5.6, LINE, "even"), tline(pts, 3.4, g["b"], "even"),
         tline([(x, y - 1.1) for x, y in pts[1:-1]], 1.1, g["h"], "even", op=.95),
         tline([(x, y + 1.3) for x, y in pts[1:-1]], 1.0, g["o"], "even", op=.6)]
    gem = "M 0,-84 L 5.4,-74 L 0,-64 L -5.4,-74 Z"
    o.append(P(gem, g["b"], stroke=LINE, sw=1.3) + P("M 0,-80 L 2.8,-74 L 0,-68 L -2.8,-74 Z", "#fffbe6", flt="glow") + P("M -3.6,-76 L -.8,-81", stroke="#ffffff", sw=.8, op=.9))
    # tiny studs along the band
    for x, y in ((-33, -65), (33, -65)):
        o.append(C(x, y, 1.5, g["h"], stroke=LINE, sw=.6))
    return "".join(o)


def _halo(L):
    """The faint halo of light behind the head: soft gold bloom and a thin ring."""
    g = tint(GOLD, L, .2)
    gid = uid("ha")
    return (f"<defs>{rad(gid, [(0, GOLD_HI, .34), (.5, g, .2), (1, g, 0)])}</defs>" + C(0, -14, 150, f"url(#{gid})")
            + C(0, -14, 112, "none", stroke=g, sw=1.8, op=.55, flt="glow") + C(0, -14, 119, "none", stroke=g, sw=.7, op=.45))


# ------------------------------------------------------------------ face
def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    ey, ix = F["eye_y"], F["ix"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .4, .3, .3, .65), crescent(fd, (11, 2), sk["s"], .85)]
    # high cheekbone: a lit bone and a cool hollow below it (fine, never gaunt-hollow)
    for s in (-1, 1):
        inner.append(P(spline([(s * (ix + 6), ey + 16), (s * (ix + 22), ey + 15), (s * (ix + 30), ey + 24), (s * (ix + 22), ey + 36), (s * (ix + 10), ey + 40)], closed=True), sk["s"], op=.14 if s < 0 else .24))
        inner.append(E(s * (ix + 19), ey + 14, 11, 4.2, sk["h"], op=.55, flt="blur2"))
        inner.append(E(s * (ix + 15), ey - 10, 16, 6, sk["s"], op=.34 if s < 0 else .46, flt="blur2"))
    inner.append(E(0, F["nose"] - 14, 3.2, 12, sk["h"], op=.45, flt="blur2"))
    inner.append(clip_to(f"M -80,-140 H 80 V {ey - 14} H -80 Z", hair_cast([c.d for c in Hh["sweep"][4:]], fd, sk["o"], (0, 4.5), .45)))
    # alive: a faint warm flush on the cheeks, nose and chin
    for s in (-1, 1):
        inner.append(_soft(s * (ix + 20), ey + 27, 14, 7, sk["blush"], .13))
    inner.append(_soft(0, F["nose"] + 1, 6, 3.6, sk["blush"], .14))
    inner.append(_soft(0, F["chin_y"] - 5, 8, 4, sk["blush"], .12))
    # fine lines of age: forehead, under the eyes, nose-to-mouth
    ln = mix(sk["o"], sk["b"], .35)
    for y, w in ((-44, 26), (-35, 20)):
        inner.append(tline([(-w, y + 1), (-w * .3, y - .6), (w * .3, y - .6), (w, y + 1)], 1.0, ln, "lens", op=.38))
    for s in (-1, 1):
        inner.append(tline([(s * (ix + 3), ey + 13), (s * (ix + 14), ey + 14.6), (s * (ix + 25), ey + 12)], .9, ln, op=.4))
        inner.append(tline([(s * 10, F["nose"] + 2), (s * 13.6, F["mouth"] - 5), (s * 15, F["mouth"] + 2)], 1.1, ln, op=.5))
    if X.get("blush"):
        inner.append(blush(F, sk, 1.0))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS_DRAW, sclera="#f5f2f6"), nose(F, sk, L, .95)]
    o.append(mouth(X["mouth"], F, sk, L, .98))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, .98, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _brows(F, X, Pm, L, over_hair):
    col = mix(BROW, L["shade"], .12)
    sh = brow_pair(F, Pm, X["brow"] or "soft", col, 2.8, 1.0, 9.2)
    return f'<g opacity=".4">{sh}</g>' if over_hair else sh


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
    if X.get("sweat"):
        o.append(sweat(-46, -20, .9))
    return "".join(o)


# ------------------------------------------------------------------ robe details
def _mantle_edge(cx, y0, half, drop, lobes=7):
    """Scalloped lower edge of the mantle: points left -> right and the indices of the sharp joins."""
    pts, corners = [], []
    for k in range(lobes):
        a, b = -1 + 2 * k / lobes, -1 + 2 * (k + 1) / lobes
        ya = y0 + drop * (1 - abs(a) ** 1.8)
        yb = y0 + drop * (1 - abs(b) ** 1.8)
        if k == 0:
            corners.append(len(pts))
            pts.append((cx + a * half, ya))
        ym = y0 + drop * (1 - abs((a + b) / 2) ** 1.8) + 11
        pts.append((cx + (a + b) / 2 * half, ym))
        corners.append(len(pts))
        pts.append((cx + b * half, yb))
    return pts, corners


def _mantle(cx, y0, half, drop, ytop, L, tag=0):
    """Shoulder mantle with a scalloped, gold-banded lower edge and a row of sigils. Returns (region_d, svg-content)."""
    wt, g = _white(L), _gold(L)
    edge, corners = _mantle_edge(cx, y0, half, drop)
    d = spline([(cx - half, ytop), (cx + half, ytop)] + edge[::-1], closed=True, corners=(0, 1) + tuple(len(edge) + 1 - c for c in corners))
    # inner band line, a little above the edge
    inner = [(x, y - 9.5 + (4 if i % 2 == 0 else 0)) for i, (x, y) in enumerate(edge)]
    band = [(x, y - 4.6) for x, y in edge]
    mid = mix(wt["b"], wt["s"], .1)
    c = [P(d, mid), crescent(d, (6, 6), wt["s"], .7),
         tline(edge, 7.4, g["b"], "even"), tline([(x, y - 3) for x, y in edge], 1.3, g["h"], "even", op=.95), tline([(x, y + 3) for x, y in edge], 1.5, g["o"], "even", op=.7)]
    for i in range(1, len(edge) - 1, 2):
        x, y = edge[i]
        c.append(_sigil(i // 2 + tag, x, y - 17, .78, g, 1.0, .92))
    return d, "".join(c), edge


def _stole(x0, y0, y1, w, L, flare=1.0):
    """Long gold Tally stole hanging straight down the front: gold edging, a sigil column, pointed fringe ends."""
    wt, g = _white(L, "#f7f3ea"), _gold(L)
    d = f"M {x0 - w:.1f},{y0:.1f} L {x0 + w:.1f},{y0:.1f} L {x0 + w * flare:.1f},{y1 - 14:.1f} L {x0:.1f},{y1:.1f} L {x0 - w * flare:.1f},{y1 - 14:.1f} Z"
    o = [P(d, wt["b"], stroke=LINE, sw=1.8)]
    c = [crescent(d, (4, 2), wt["s"], .7),
         tline([(x0 - w + 1.6, y0), (x0 - w * flare + 1.6, y1 - 14)], 3.6, g["b"], "even"), tline([(x0 + w - 1.6, y0), (x0 + w * flare - 1.6, y1 - 14)], 3.6, g["b"], "even"),
         tline([(x0 - w + 3.6, y0), (x0 - w * flare + 3.6, y1 - 14)], .9, g["h"], "even", op=.9),
         tline([(x0 - w * flare + 1.6, y1 - 14), (x0, y1 - 1.6), (x0 + w * flare - 1.6, y1 - 14)], 3.0, g["b"], "even")]
    n = max(2, int((y1 - y0) / 44))
    for i in range(n):
        yy = y0 + 26 + i * (y1 - y0 - 60) / max(1, n - 1)
        c.append(_sigil(i, x0, yy, .95, g, 1.1))
        if i < n - 1:
            c.append(tline([(x0, yy + 10), (x0, yy + (y1 - y0 - 60) / max(1, n - 1) - 10)], .9, g["b"], "even", op=.55))
    o.append(clip_to(d, "".join(c)))
    return "".join(o), d


# ------------------------------------------------------------------ neck / collar
def _neck_layers(F, sk, L, X, nsvg, nd):
    wt, g = _white(L), _gold(L)
    o = dict(neck=clip_to("M -70,0 H 70 V 108 H -70 Z", nsvg))
    back = spline([(-46, 64), (-32, 50), (0, 45), (32, 50), (46, 64), (52, 104), (-52, 104)], closed=True, corners=(0, 4, 5, 6))
    o["back"] = P(back, mix(wt["b"], wt["s"], .35), stroke=LINE, sw=1.7) + clip_to(back, tline([(-44, 62), (0, 52), (44, 62)], 5, wt["o"], "even", op=.6)
                                                              + tline([(-44, 60), (0, 50), (44, 60)], 2.2, g["b"], "even", op=.9))
    col = spline([(-34, 70), (-26, 78), (-12, 85), (0, 88), (12, 85), (26, 78), (34, 70), (40, 94), (42, 118), (0, 128), (-42, 118), (-40, 94)],
                 closed=True, corners=(0, 6, 7, 10, 11))
    f = [P(col, wt["b"], stroke=LINE, sw=1.9),
         clip_to(col, crescent(col, (7, 3), wt["s"], .85) + tline([(-30, 82), (-10, 92), (0, 95)], 4, wt["s"], "even", op=.5)),
         tline([(-34, 71), (-26, 79), (-12, 86), (0, 89), (12, 86), (26, 79), (34, 71)], 3.6, g["b"], "even"),
         tline([(-33, 72), (-25.6, 79.6), (-12, 86.6), (0, 89.6)], 1.0, g["h"], "even", op=.95),
         tline([(0, 92), (0, 124)], 1.3, LINE, op=.7)]
    for s in (-1, 1):
        f.append(clip_to(col, _sigil(0, s * 25, 104, .8, g, 1.0)))
    f.append(P("M 0,96 L 4.6,101 L 0,106 L -4.6,101 Z", g["b"], stroke=LINE, sw=1.1) + P("M -2,100 L 0,98 L 1.4,99.8", stroke=g["h"], sw=.8))
    f.append(rim_light([col], L, occl=[nd], op=.8, half=0))
    o["front"] = "".join(f)
    return o


def _bust_torso(F, sk, L, X):
    B = bust_base(F, sk, L, "gaunt", skin=False)
    bd = B["body_d"]
    wt, g = _white(L), _gold(L)
    o = [outline(bd, 1.3), P(bd, wt["b"])]
    sh = [crescent(bd, (20, 6), wt["s"], .9), soft_light(bd, L, (-180, 90, 360, 200), .22, .3, .08, .7)]
    ax = B["arm_x"]
    sh.append(tline([(ax + 6, 160), (ax - 2, 214), (ax - 4, 278)], 1.4, LINE, op=.8))
    sh.append(fold_fan((ax - 3, 190), 96, 3, 40, 22, wt["s"], 2.4, seed=4, op=.6))
    sh.append("".join(fold((s * 62, 205), (s * 70, 285), 4, wt["s"], s * .04, .6) for s in (-1, 1)))
    o.append(clip_to(bd, "".join(sh)))
    # gold stole down the front, then the mantle over the shoulders
    st_svg, st_d = _stole(0, 110, 292, 20, L)
    o.append(clip_to(bd, st_svg))
    md, mc, edge = _mantle(0, 112, 158, 34, 20, L)
    o.append(clip_to(bd, mc))
    o.append(rim_light([bd], L, op=.9, half=0))
    gid = uid("bf")
    o.append(clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .38)])}</defs>" + R(-200, 190, 400, 100, f"url(#{gid})")))
    return "".join(o), B


# ------------------------------------------------------------------ head
def _expr(expr):
    """Signature default: serene closed near-smile, softly lidded, no eye highlights. Caller keys win."""
    return norm_expr(expr, mouth="smile", brow="soft", hl=False)


def _head_parts(X, L, body=True):
    sk = _skin(L)
    hr = _hair_t(L)
    F = face_shape(**FACE)
    Pm = eye_params("sleepy", **EYE)
    Hh = _hair()
    nsvg, nd = neck(F, sk, L, F["neck"] * .95, 22, 118, scm=4)
    ears = [ear(s_, F, sk, L, .98) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_halo(L) + _hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"])
    out["torso"] = _bust_torso(F, sk, L, X)[0] if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, "".join(_soft(s * (ex + 4), et + 5, 9, 9, sk["blush"], .3) for s in (-1, 1))))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_circlet(L, X))
    o.append(_brows(F, X, Pm, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~72, hair top ~-106 (stray strand to -134). body=True draws the bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
def _hf(J, svg):
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _across(S, u, wo, wi, side):
    a, n = S["axis"](u), vperp(S["tangent"](u))
    return vadd(a, vmul(n, -side * wo)), vadd(a, vmul(n, side * wi))


def _set_in(T, side, content):
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    dv = vsub(D, A)
    A2, D2 = vsub(A, vmul(dv, 3)), vadd(D, vmul(dv, 3))
    return clip_to(f"M {A2[0]:.1f},{A2[1]:.1f} L {D2[0]:.1f},{D2[1]:.1f} L {D2[0]:.1f},{D2[1] + 1400:.1f} L {A2[0]:.1f},{A2[1] + 1400:.1f} Z", content)


def _robe(J, L):
    """The long straight robe: returns svg and the silhouette path."""
    H = J["H"]
    wt, g = _white(L), _gold(L)
    HEM = 934
    T = torso_shape(J, ease=7, k=1.0, waist_k=1.0, hem_y=HEM, hem_flare=8)
    px, py = J["pit"]
    cw = []
    for key, s in (("left", -1), ("right", 1)):
        pts = list(T[key])
        a = pts[4]
        ax = abs(a[0] - px)
        pts = pts[:5] + [(px + s * (ax + 1), a[1] + H * .7), (px + s * (ax + 5), a[1] + H * 1.7), (px + s * (ax + 12), a[1] + H * 3.2),
                         (px + s * (ax + 26), HEM)]
        cw.append(pts)
    L_, R_ = cw
    n = len(R_)
    hem = [(px + (R_[-1][0] - px) * .45, HEM + 7), (px + (L_[-1][0] - px) * .45, HEM + 7)]
    poly = R_ + hem + L_[::-1]
    d = spline(poly, closed=True, corners=(0, n - 1, n + 2, len(poly) - 1))
    o = [outline(d, 1.4), P(d, wt["b"])]
    det = [crescent(d, (22, 4), wt["s"], .9), soft_light(d, L, (-160, 190, 320, 780), .2, .3, .02, .8)]
    # long clean vertical folds, falling from the waist to the hem; deeper on the shaded side
    cx = px
    folds_ = [(-62, -80, .02, wt["s"], 5, .7), (-40, -50, -.015, wt["s"], 3.4, .55), (-20, -26, .015, wt["o"], 3.0, .45),
              (20, 28, -.015, wt["o"], 3.2, .5), (42, 58, .015, wt["s"], 4.0, .7), (62, 84, -.02, wt["o"], 5.0, .8), (80, 106, .02, wt["o"], 4.4, .6)]
    for xa, xb, bd, col, w_, op_ in folds_:
        det.append(fold((cx + xa * .62, J["waist"][1][1] + 60), (cx + xb, HEM - 4), w_, col, bd, op_))
    det.append(tline([(cx - 66, J["waist"][1][1] + 90), (cx - 78, HEM - 20)], 9, wt["h"], op=.35))
    # hem band: gold edging and sigils
    hy = HEM - 18
    hb = [(L_[-1][0] + 4, hy), (cx, hy + 4), (R_[-1][0] - 4, hy)]
    det.append(tline([(x, y + 8) for x, y in hb], 22, wt["s"], "even", op=.55))
    det.append(tline(hb, 8.2, g["b"], "even") + tline([(x, y - 2.8) for x, y in hb], 1.3, g["h"], "even", op=.95)
               + tline([(x, y + 3) for x, y in hb], 1.4, g["o"], "even", op=.7))
    for i in range(9):
        t = (i + .5) / 9
        x = lerp(hb[0], hb[2], t)[0]
        det.append(_sigil(i, x, hy - 14 + 3 * math.sin(t * math.pi), .75, g, 1.0, .85))
    o.append(clip_to(d, "".join(det)))
    o.append(P(d, stroke=LINE, sw=2.1))
    return "".join(o), d, T


def _fig_body(J, X, L, sk):
    H = J["H"]
    wt, g = _white(L), _gold(L)
    px, py = J["pit"]
    shL, shR = J["sh"][-1], J["sh"][1]
    o = []
    # shoe tips under the hem (pointed, white leather with a gold toe seam)
    robe_svg, robe_d, T = _robe(J, L)
    o.append(robe_svg)
    o.append(rim_light([robe_d], L, op=.9, up=.15, half=px + 20))
    for side in (-1, 1):
        o.append(shoe(px + side * 24, 965 - 36 * 1.05 - 1, side, "shoe", SHOE, 1.05, L, sole="#cfc9c0"))
    cx_w = px
    wy = J["navel"][1]
    # stole
    st_svg, st_d = _stole(px, py + 6, 922, 21, L, flare=1.12)
    o.append(st_svg)
    # sleeves: wide, falling from the shoulder, forearms folded in so the gloved hands meet at the waist
    arms = {}
    for side in (-1, 1):
        wr = (px + side * 14, wy + 62)
        el = arm_joints(J, side, (wr[0] + side * 2, wr[1]), bend=-side)
        el = (el[0] - side * 2, el[1])
        S = sleeve(J["sh"][side], el, wr, side, k=1.0, ease=6, cuff=20)
        arms[side] = (S, el, wr)
    for side in (-1, 1):
        S, el, wr = arms[side]
        lay = [P(S["d"], wt["b"], stroke=LINE, sw=2.0)]
        det = [crescent(S["d"], (9, 2), wt["s"], .92), tline([S["axis"](.2), S["axis"](.9), S["axis"](1.4)], 7, wt["h"], "lens", op=.4),
               fold_fan(vadd(el, (-side * 8, -8)), -90 + side * 50, 3, 26, 36, wt["o"], 2.2, seed=40 + side, op=.65),
               fold(S["axis"](.3), S["axis"](.95), 3, wt["s"], .08 * side, .6), fold(S["axis"](1.3), S["axis"](1.8), 3.2, wt["s"], -.08 * side, .65)]
        c0, c1 = _across(S, 1.84, 21, 21, side)
        det.append(tline([c0, c1], 8.5, wt["s"], "even", op=.5))
        lay.append(clip_to(S["d"], "".join(det)))
        c0, c1 = _across(S, 1.8, 20.5, 20.5, side)
        lay.append(tline([c0, c1], 5.2, LINE, "even") + tline([c0, c1], 3.6, g["b"], "even") + tline([vadd(c0, (0, -1)), vadd(c1, (0, -1))], 1.0, g["h"], "even"))
        o.append(_set_in(T, side, "".join(lay)))
        if side > 0:
            o.append(rim_light([S["d"]], L, op=.9, up=.15, half=px))
    # mantle over the shoulders
    md, mc, edge = _mantle(px, py + 30, H * .9, 44, py - 40, L)
    o.append(clip_to([robe_d, arms[-1][0]["d"], arms[1][0]["d"]], mc))
    o.append(clip_to([robe_d, arms[-1][0]["d"], arms[1][0]["d"]], rim_light([md], L, op=.8, up=.15, half=px + 20, occl=[arms[-1][0]["d"], arms[1][0]["d"]])))
    # gloved hands folded in front (viewer-right hand on top)
    for side in (-1, 1):
        S, el, wr = arms[side]
        ang = _ang(el, wr) + side * 24
        o.append(hand(wr[0], wr[1] - 3, "relaxed" if side < 0 else "hold", side, .98, ang, GLOVE, sk=sk, L=L, glove=True))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): 8 heads, narrow and vertical, standing perfectly straight; gloved hands folded
    in front, a long gold Tally stole, robes in clean vertical folds, a halo of light behind the head. Returns (svg, 1.06)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    J = contrapposto(heads=8, head_top=-96, weight=-1, tilt=.5, shift=0, sw=None, hw=None)
    H0 = J["H"]
    J = contrapposto(heads=8, head_top=-96, weight=-1, tilt=.5, shift=0, sw=H0 * .72, hw=H0 * .5)
    Hp = _head_parts(X, L, body=False)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"])]
    o.append(_fig_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["neck"]) + _hf(J, Hp["nfront"]) + _hf(J, Hp["face"]))
    return "".join(o), 1.06
