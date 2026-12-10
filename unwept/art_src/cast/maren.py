"""Maren Adair (Ch 10): the baker in the red scarf, the kind neighbour who feeds everyone.

One-line read: a big motherly smile, a red scarf, flour on her apron.
  * round, soft face with rosy cheeks; warm brown eyes that crinkle shut-ish when she smiles
  * brown hair parted in the middle and swept into a thick, messy low braid over her left shoulder (viewer right)
    with flyaways and a bit of flour on a lock
  * a thick red scarf, knotted at the side with two tails; a flour-dusted cream apron over a simple dress
"""
import math, random
from art import *
from cast.kit import *
from cast.miriam import _cl, _bust_fade

READY = True
VARIANTS = [None]

SKIN = "#eed2bc"
HAIR, HAIR_HI = "#5a3a2a", "#a47452"
IRIS = "#6a4a36"
BROW = "#4a3024"
SCARF, SCARF_DK = "#b8322c", "#8c2420"
DRESS = "#6c7f96"
APRON, APRON_SH = "#f2ead8", "#ddd0b6"
FLOUR = "#fffaf0"

PROFILE = dict(name="Maren Adair", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, scarf=SCARF, apron=APRON, dress=DRESS),
               notes="Default = big motherly smile with crinkled eyes. Braid over viewer-right shoulder. Flour on apron and one lock.")

FACE = dict(arch="adult_f", width=1.1, jaw=.98, length=.95, chin=1.0)
EYE = dict(w=30.5, hu=13.4, hl=7.4, r=11.8, lid=.06, lash=3.4, flick=4.2, slant=.8, crease=5.0, lashes=2)
BR = (50, 112)   # braid root on the shoulder


# ------------------------------------------------------------------ hair
def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = spline([(-54, 18), (-64, -16), (-68, -50), (-58, -84), (-30, -104), (0, -110), (30, -104), (58, -84),
                        (68, -50), (64, -16), (54, 18), (40, 0), (0, -10), (-40, 0)], closed=True)
    H["long"] = spline([(-56, -20), (-62, 20), (-58, 60), (-40, 74), (0, 80), (40, 74), (58, 60), (62, 20), (56, -20)], closed=True)
    H["front"] = spline([(-57, -6), (-67, -48), (-57, -85), (-30, -105), (0, -111), (30, -105), (57, -85), (67, -48), (57, -6),
                         (50, -30), (34, -50), (0, -48), (-34, -50), (-50, -30)], closed=True)
    # centre part: two big swept curtains each side, then a smaller soft wave
    H["bangs"] = [_cl((-1, -98), (-52, -10), 34, .16, -.12, wet=W, belly=.4), _cl((1, -98), (54, -12), 34, .16, -.12, wet=W, belly=.4),
                  _cl((-16, -97), (-46, -30), 24, .1, .1, wet=W), _cl((17, -97), (48, -32), 24, .1, .1, wet=W)]
    H["locks"] = [_cl((-54, -50), (-60, 66), 26, .3, -.3, wet=W, belly=.45), _cl((55, -50), (60, 64), 26, .3, -.3, wet=W, belly=.45),
                  _cl((-40, -86), (-64, -8), 20, .25, .2, wet=W), _cl((41, -86), (65, -10), 20, .25, .2, wet=W)]
    H["loose"] = [_cl((-52, -12), (-64, 40), 3.8, .15, -.25, wet=W), _cl((-4, -102), (-18, -120), 5, -.3, .5, wet=W),
                  _cl((20, -100), (30, -118), 4.5, .3, -.4, wet=W), _cl((52, -10), (62, 44), 3.6, .12, -.2, wet=W)]
    # the braid: stacked plaits hanging from behind the right shoulder
    bx, by = BR
    pl = []
    for i in range(7):
        y0 = by - 6 + i * 22
        x0 = bx + 6 + math.sin(i * .5) * 4 + i * 2.4
        pl.append(_cl((x0 - (5 if i % 2 else -5), y0), (x0 + (5 if i % 2 else -5), y0 + 34), 22 - i * 1.5, .12, .0, wet=W, belly=.5))
    H["braid"] = pl
    H["flow"] = (4, -102)
    return H


def _hair_back(Hh, hr, L, occl=()):
    o = [outline([Hh["dome"], Hh["long"]], 1.5), P(Hh["long"], hr["s"]), P(Hh["dome"], hr["o"])]
    gid = uid("mg")
    o.append(clip_to(Hh["long"], f"<defs>{lin(gid, [(0, hr['o'], .8), (1, hr['o'], .1)])}</defs>" + R(-90, -40, 180, 160, f"url(#{gid})")))
    o.append(rim_light([Hh["dome"], Hh["long"]], L, occl=occl, op=.8, half=14 * L["rim_side"]))
    return "".join(o)


def _braid(Hh, hr, L, X, occl=()):
    cl = Hh["braid"]
    o = [outline([c.d for c in cl], 1.4), hair_layer(cl, hr["b"], 1.2, 0, shadow=hr["s"], edge=(3.4, 3.4), span=(.05, 1))]
    for c in cl:
        o.append(clump_strands(c, hr["strand"], (0.0,), .9, (.2, .8), .7))
    o.append(clip_to([c.d for c in cl], "".join(tline([(BR[0] + 10 + i * 2.4, BR[1] + i * 22 + 4), (BR[0] + 14 + i * 2.4, BR[1] + i * 22 + 14)], 3, light(hr["h"], .2), op=.45) for i in range(1, 6))))
    if X.get("wet"):
        o.append(wet_tips(cl, seed=6, every=1))
    o.append(rim_light([c.d for c in cl], L, occl=occl, op=.85, half=60 * L["rim_side"]))
    # the tie at the end of the braid
    ex, ey = BR[0] + 6 + math.sin(6 * .5) * 4 + 6 * 2.4, BR[1] - 6 + 6 * 22 + 30
    o.append(P(spline([(ex - 10, ey), (ex, ey - 4), (ex + 10, ey), (ex + 8, ey + 6), (ex - 8, ey + 6)], closed=True), SCARF, stroke=LINE, sw=1.4))
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["locks"] + Hh["bangs"]
    allc = pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in Hh["bangs"]]
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.3), P(Hh["front"], hr["b"])]
    o.append(hair_layer(Hh["locks"], hr["b"], 1.05, 0, shadow=hr["s"], edge=(2.6, 3), span=(.1, 1)))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(2.4, 2.8), span=(.25, 1)))
    o.append(hair_layer(Hh["loose"], hr["b"], .75, 0, span=(.1, 1)))
    gid = uid("mh")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .3), (.4, hr['h'], 0), (.72, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -106, 180, 110, f"url(#{gid})"))
    ring = angel_ring(0, -32, 50, 40, 200, 340, 15, 16, 3.4, mix(hr["b"], hr["ring"], .7), flow=Hh["flow"], seed=4, op=.8, jag=.7)
    o.append(clip_to(mass, shade + ring))
    for c in Hh["bangs"] + Hh["locks"]:
        o.append(clump_strands(c, hr["strand"], (-.2,), .8, (.3, .85), .7))
    # flour on a lock
    o.append(clip_to([Hh["bangs"][1].d, Hh["locks"][1].d], E(40, -22, 9, 5, FLOUR, op=.55, flt="blur2") + C(34, -30, 1.2, FLOUR, op=.7) + C(46, -12, 1, FLOUR, op=.6)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["locks"], light(hr["h"], .5), seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["locks"], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6 * L["rim_side"]))
    return "".join(o)


# ------------------------------------------------------------------ face
def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    ey, ix = F["eye_y"], F["ix"]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .34, .32, .3, .65), crescent(fd, (9, 2), sk["s"], .8)]
    inner.append(P(spline([(47, 8), (38, 24), (33, 42), (26, 58), (40, 52), (51, 30)], closed=True), sk["s"], op=.5))
    for s in (-1, 1):
        inner.append(E(s * (ix + 14), ey - 10, 15, 6, sk["s"], op=.22 if s < 0 else .38, flt="blur2"))
    inner.append(clip_to(f"M -80,-140 H 80 V {ey - 4} H -80 Z", hair_cast([c.d for c in Hh["bangs"]], fd, sk["o"], (2, 5.5), .55)))
    for s in (-1, 1):   # rosy baker's cheeks
        inner.append(E(s * (ix + 19), ey + 23, 15, 8, "#f06a64", op=.34, flt="blur6"))
    inner.append(E(1, F["nose"] + 1, 5.5, 3.2, "#ff8a80", op=.28, flt="blur2"))
    if X.get("blush"):
        inner.append(blush(F, sk))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    # a flour smudge on the cheek
    inner.append(E(-30, ey + 26, 4.2, 2.2, FLOUR, op=.6, flt="blur2") + C(-24, ey + 31, .9, FLOUR, op=.7) + C(-36, ey + 22, .8, FLOUR, op=.6))
    return P(fd, sk["b"]) + clip_to(fd, "".join(inner))


def _laugh(F, sk, X):
    if X["eyes"] in ("wide", "pin"):
        return ""
    ey, ix = F["eye_y"], F["ix"]
    k = 1.0 if X.get("_smile") else .6
    o = []
    for s in (-1, 1):
        cx, cy = s * (ix + EYE["w"] + .6), ey - EYE["slant"] + 3.2
        o.append(tline([(cx, cy), (cx + s * 2.6, cy + 1.6), (cx + s * 4, cy + 4)], 1.0, sk["ln"], "tail", op=.6 * k))
        o.append(tline([(s * (ix + 18), ey + 8.8), (s * (ix + 24), ey + 7.8), (s * (ix + 30), ey + 5.4)], .9, sk["ln"], op=.4 * k))
    # smile lines
    if X.get("_smile"):
        for s in (-1, 1):
            o.append(tline([(s * 15, F["mouth"] - 5), (s * 18.5, F["mouth"] + 1), (s * 16, F["mouth"] + 7)], 1.0, sk["ln"], "tail", op=.5))
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), _laugh(F, sk, X), nose(F, sk, L, .95)]
    m = X["mouth"]
    my = F["mouth"]
    big = m == "smile" and X.get("_smile")
    if m in ("flat", "frown", "smile", "smirk", "tiny") and not big:
        dy = 2.6 if m == "smile" else 1.2
        o.append(P(spline([(-7, my + dy), (0, my + dy + 1.0), (7, my + dy), (4, my + dy + 4.4), (0, my + dy + 5.2), (-4, my + dy + 4.4)], closed=True),
                   mix(sk["b"], "#c8565e", .38), op=.6))
    if big:   # the big motherly smile: an open, teeth-showing grin
        w = 15
        my0 = my - 1
        grin = spline([(-w, my0), (-w * .5, my0 + 1.2), (0, my0 + 1.6), (w * .5, my0 + 1.2), (w, my0), (w * .62, my0 + 9), (0, my0 + 13), (-w * .62, my0 + 9)], closed=True, corners=(0, 4))
        o.append(P(grin, "#7a2c30", stroke=LINE, sw=1.5))
        o.append(clip_to(grin, P(spline([(-w + 1, my0 + .4), (0, my0 + 2), (w - 1, my0 + .4), (w * .8, my0 + 4.6), (0, my0 + 5.6), (-w * .8, my0 + 4.6)], closed=True), "#fffaf2")
                         + E(0, my0 + 11, 8, 3.4, "#e2777a", op=.9)))
    else:
        o.append(mouth(m, F, sk, L, 1.1))
    if X.get("sludge"):
        cx, cy = mouth_corner(m, F, 1.0, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _gentle_brows(F, col, th=2.5):
    w, hu, sl = EYE["w"], EYE["hu"], EYE["slant"]
    by = -(hu * .86 + 8.4)
    pts = [(-2, by + .3), (5, by - 1.4), (w * .58, by - 4.2), (w * .92, by - 2.2 - sl * .3), (w + 4.5, by + 2 - sl * .5)]
    shape = P(taper(pts, th, lambda t: (1 - t) ** .6 * min(1.0, (t + .12) / .2)), col)
    return "".join(f'<g transform="translate({s * F["ix"]:.1f},{F["eye_y"]:.1f}) scale({s},1)">{shape}</g>' for s in (-1, 1))


def _brows(F, X, L, over_hair):
    col = tint(BROW, L, .4)
    sh = brow_pair(F, eye_params("soft", **EYE), X["brow"], col, 2.9, .98, 8.0) if X["brow"] else _gentle_brows(F, col)
    return sh if not over_hair else f'<g opacity=".42">{sh}</g>'


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-42, -30, .9))
    return "".join(o)


def _expr(expr):
    X = norm_expr(expr, mouth="smile")
    given = expr or {}
    X["_smile"] = given.get("mouth") is None
    return X


def _eye_pm(X):
    Pm = eye_params("soft", **EYE)
    if X.get("_smile"):
        Pm.update(hl=Pm["hl"] * .6, lid=Pm["lid"] + .13)
    return Pm


# ------------------------------------------------------------------ bust
SIL = [(46, 100), (66, 108), (98, 118), (120, 132), (132, 158), (140, 204), (152, 284)]
CUT = [(-46, 100), (-30, 120), (-14, 130), (0, 132), (14, 130), (30, 120), (46, 100)]   # dress neckline (hidden by the scarf)


def _neck_layers(F, sk, L, X, nsvg, nd):
    B = bust_base(F, sk, L, "f", skin=True, neck_svg=nsvg, neck_d=nd)
    sc = cloth_tones(SCARF, L, .3)
    back = spline([(-42, 98), (-32, 84), (-16, 78), (16, 78), (32, 84), (42, 98), (40, 110), (-40, 110)], closed=True)
    o = dict(back=P(back, sc["s"], stroke=LINE, sw=1.5))
    # the wrap round the neck: two overlapping rolls, a knot at the side and two tails
    wrap1 = spline([(-50, 98), (-34, 108), (-12, 114), (12, 114), (34, 108), (50, 98), (52, 112), (36, 126), (12, 132), (-12, 132), (-36, 126), (-52, 112)], closed=True, corners=(0, 5, 6, 11))
    knot = spline([(14, 112), (26, 108), (36, 114), (36, 128), (24, 134), (12, 128)], closed=True)
    tail1 = spline([(20, 126), (34, 130), (44, 176), (48, 226), (30, 232), (22, 190), (14, 144)], closed=True, corners=(3, 4))
    tail2 = spline([(26, 128), (40, 128), (62, 170), (74, 214), (56, 222), (42, 186), (28, 150)], closed=True, corners=(3, 4))
    f = [P(tail2, sc["s"], stroke=LINE, sw=1.7), clip_to(tail2, tline([(34, 140), (52, 176), (62, 214)], 3, sc["o"], op=.5)),
         P(tail1, sc["b"], stroke=LINE, sw=1.7),
         clip_to(tail1, crescent(tail1, (8, 3), sc["s"], .9) + fold((30, 150), (36, 200), 3, sc["o"], .1, .6) + tline([(26, 150), (36, 210)], 1.0, light(sc["b"], .3), op=.5)),
         P(wrap1, sc["b"], stroke=LINE, sw=1.8),
         clip_to(wrap1, crescent(wrap1, (6, 6), sc["s"], .9) + tline([(-44, 106), (-20, 120), (6, 124), (30, 118)], 2.4, light(sc["b"], .28), op=.55)
                 + fold((-30, 110), (-12, 128), 2.6, sc["o"], .1, .55)),
         P(knot, sc["b"], stroke=LINE, sw=1.8),
         clip_to(knot, crescent(knot, (6, 4), sc["s"], .9) + fold((16, 114), (30, 132), 2.4, sc["o"], .1, .7) + tline([(18, 112), (30, 112)], 1.6, light(sc["b"], .3), op=.6))]
    o["front"] = "".join(f)
    o["B"] = B
    return o


def _dust(seed, box, n, col=FLOUR):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    return "".join(C(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(.7, 1.7), col, op=rnd.uniform(.45, .85)) for _ in range(n))


def _bust_torso(F, sk, L, X, B):
    dc = cloth_tones(DRESS, L, .2)
    ap = cloth_tones(APRON, L, .15)
    sil = [(-x, y) for x, y in SIL[::-1]] + CUT[1:-1] + SIL
    n0 = len(SIL)
    d = spline(sil, closed=True, corners=(0, n0 - 1, n0 + len(CUT) - 2, len(sil) - 1))
    o = [outline(d, 1.25), P(d, dc["b"])]
    det = [crescent(d, (18, 5), dc["s"], .9), soft_light(d, L, (-170, 80, 240, 220), .2, .35, .2, .7)]
    for s_ in (-1, 1):
        det.append(fold((s_ * 100, 150), (s_ * 90, 214), 4, dc["s"], s_ * .1, .55))
        det.append(fold((s_ * 118, 160), (s_ * 120, 230), 3, dc["o"], .1, .45))
    # apron: bib + straps over the shoulders
    bib = spline([(-44, 152), (-52, 170), (-56, 290), (56, 290), (52, 170), (44, 152), (30, 140), (-30, 140)], closed=True, corners=(0, 2, 3, 5))
    strap_l = spline([(-40, 112), (-30, 112), (-26, 146), (-38, 150)], closed=True)
    strap_r = spline([(40, 112), (30, 112), (26, 146), (38, 150)], closed=True)
    det.append(P(strap_l, ap["b"], stroke=LINE, sw=1.3) + P(strap_r, ap["b"], stroke=LINE, sw=1.3))
    det.append(P(bib, ap["b"], stroke=LINE, sw=1.6))
    det.append(clip_to(bib, crescent(bib, (10, 3), mix(ap["b"], APRON_SH, .9), .9) + fold((-26, 170), (-30, 230), 3.4, APRON_SH, .1, .7)
                       + fold((24, 190), (30, 250), 3.4, APRON_SH, -.1, .7) + fold((-4, 230), (2, 288), 3, APRON_SH, .1, .6)
                       + P("M-34,214h26v32h-26z", stroke=mix(APRON_SH, LINE, .4), sw=1.1, op=.7)   # pocket
                       + _dust(3, (-50, 160, 52, 288), 34) + E(-14, 238, 12, 7, FLOUR, op=.7, flt="blur2")))
    o.append(clip_to(d, "".join(det)))
    o.append(rim_light([d], L, op=.9, half=60 * L["rim_side"]))
    return "".join(o), d


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(FACE["arch"], FACE["width"], FACE["jaw"], FACE["length"], FACE["chin"])
    Pm = _eye_pm(X)
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 116, scm=6)
    ears = [ear(s_, F, sk, L, .96) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(F=F, sk=sk, hr=hr, nd=nd, Pm=Pm)
    out["back"] = _hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds)
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], nfront=NL["front"], neck=nsvg, B=NL["B"])
    out["torso"], dd = _bust_torso(F, sk, L, X, NL["B"]) if body else ("", None)
    out["braid"] = _braid(Hh, hr, L, X, occl=[F["d"]]) if body else ""
    out["fade"] = _bust_fade([dd]) if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, E(-ex - 5, et + 4, 9, 8, "#ff8a80", op=.3, flt="blur2") + E(ex + 5, et + 4, 9, 8, "#ff8a80", op=.3, flt="blur2")))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4 * L["rim_side"]))
    o.append(P(F["d"], stroke=LINE, sw=2.1))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_brows(F, X, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    return out


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~68, hair top ~-105. body=True draws the bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    if body:
        front = H["nback"] + H["B"]["svg"] + H["torso"] + H["braid"] + H["nfront"] + H["face"]
    else:
        front = H["neck"] + H["face"]
    return front if part == "front" else H["back"] + front
