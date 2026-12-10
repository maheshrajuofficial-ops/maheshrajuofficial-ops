"""Wren Calloway (16) / Jonah Reed (24): the protagonist. Reference character for cast v2.

Variants
  lanternhall - academy look: charcoal-navy high-collar coat, brass lantern buttons, Null patch, bread
  tunic       - exile look (Ch 1): tattered gray tunic, rope belt, iron tag, wrapped muddy feet, bottle-lantern
  earth       - Jonah Reed at 24: short black hair, tired brown eyes, gray hoodie, headset, jeans, sneakers
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = ["lanternhall", "tunic", "earth"]

# ------------------------------------------------------------------ palette
WREN_SKIN = "#f3e5db"      # pale, warm
JONAH_SKIN = "#eed6c4"
WREN_HAIR, WREN_HAIR_HI = "#282b36", "#6c7489"   # ash-black, cool sheen
JONAH_HAIR, JONAH_HAIR_HI = "#1b1c22", "#535a6e"
STREAK, STREAK_SH = "#eef0f5", "#a9aec0"
WREN_IRIS = "#8a91a3"      # sleepy gray
JONAH_IRIS = "#6e4a33"     # tired brown
BROW = "#1d1d25"
COAT, COAT_PIPE = "#222a3e", "#3b4663"
BRASS, BRASS_D = "#cf9b40", "#6a4614"
NULL_GRAY = "#696c75"
TUNIC, TUNIC_PATCH = "#6f6b67", "#5a554f"
ROPE = "#8a7454"
IRON = "#5d6069"
HOODIE, HOODIE_IN = "#8a8d95", "#5d6068"
JEANS = "#283149"
SNEAKER = "#efede7"
SET = "#101014"            # headset plastic
LED = "#6fb8ff"
MUD = "#4a3e38"

PROFILE = dict(name="Wren Calloway / Jonah Reed", palette=dict(skin=WREN_SKIN, hair=WREN_HAIR, streak=STREAK, eyes=WREN_IRIS,
               undertow=UNDERTOW, coat=COAT, brass=BRASS, jonah_skin=JONAH_SKIN, jonah_eyes=JONAH_IRIS, hoodie=HOODIE),
               notes="Deadpan: flat mouth, heavy lids, often hl=False. Streak = his LEFT temple (viewer right). "
                     "Vein-scar = behind his RIGHT ear (viewer left).")

CFG = {
    "lanternhall": dict(face="teen_m", skin=WREN_SKIN, hair="wren", iris=WREN_IRIS, eye="sleepy", build="slim_m"),
    "tunic": dict(face="teen_m", skin=WREN_SKIN, hair="wren", iris=WREN_IRIS, eye="sleepy", build="slim_m"),
    "earth": dict(face="soft_m", skin=JONAH_SKIN, hair="jonah", iris=JONAH_IRIS, eye="sleepy", build="m"),
}


SCM = {"lanternhall": 14, "tunic": 14, "earth": 10}
FACE_OVER = {"lanternhall": dict(jaw=.95, length=.97), "tunic": dict(jaw=.95, length=.97), "earth": dict()}
EYE_OVER = {"lanternhall": dict(w=32.5, hu=13.4, hl=7.0, r=12.4, lid=.2, lash=4.2, flick=6.0),
             "tunic": dict(w=32.5, hu=13.4, hl=7.0, r=12.4, lid=.2, lash=4.2, flick=6.0),
             "earth": dict(w=31, hu=13.0, hl=7.0, r=12.0, lid=.2, lash=3.8, flick=5.0, slant=.5, bags=.6)}
DEFAULT_LID = {"lanternhall": .08, "tunic": .08, "earth": .07}  # extra lid weight when the caller sets no `eyes`


def _v(variant):
    return variant if variant in CFG else "lanternhall"


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


# ------------------------------------------------------------------ hair geometry
def _wren_hair(wet=False):
    W = wet
    H = {}
    # back layer (darkest): skull volume + nape locks beside the neck
    H["dome"] = spline([(-53, 34), (-58, 0), (-59, -40), (-51, -76), (-29, -98), (0, -103), (30, -98), (52, -78),
                        (60, -40), (59, 0), (54, 34), (40, 14), (0, 0), (-40, 14)], closed=True)
    H["nape"] = [_cl((-44, -10), (-56, 58), 24, .06, wet=W), _cl((-32, 4), (-37, 60), 18, .03, wet=W),
                 _cl((44, -10), (57, 56), 24, .06, wet=W), _cl((32, 4), (38, 62), 18, .03, wet=W)]
    # front mass: rounded crown that the bangs grow out of
    H["front"] = spline([(-58, -26), (-60, -54), (-50, -80), (-28, -96), (0, -100), (28, -96), (50, -82), (61, -54),
                         (59, -26), (42, -52), (0, -60), (-42, -52)], closed=True)
    # messy crown tufts that break the silhouette (varied size and direction)
    H["top"] = [_cl((-2, -88), (-27, -121), 24, .2, -.16, wet=W), _cl((8, -90), (30, -118), 20, -.22, .26, wet=W),
                _cl((-16, -86), (-58, -100), 24, .22, -.04, wet=W), _cl((22, -86), (60, -96), 22, .22, -.02, wet=W),
                _cl((-34, -74), (-71, -60), 24, .16, .04, wet=W), _cl((36, -76), (73, -56), 22, .16, .04, wet=W),
                _cl((-46, -56), (-72, -26), 18, .12, .04, wet=W)]
    # bangs: big varied clumps sweeping out from a soft part; gaps leave the irises readable
    H["bangs"] = [
        _cl((-26, -92), (-63, -2), 44, .14, .02, wet=W),
        _cl((28, -94), (65, -8), 44, .14, .02, wet=W),
        _cl((-16, -96), (-41, 5), 32, .1, -.1, wet=W),
        _cl((19, -96), (42, 2), 30, .1, -.12, wet=W),
        _cl((-5, -98), (-13, 12), 27, .03, .1, wet=W),
        _cl((10, -98), (16, 10), 24, -.04, .12, wet=W),
        _cl((2, -90), (3, 21), 13, -.02, .14, wet=W),
        _cl((-20, -72), (-31, -9), 12, .02, .06, wet=W),
        _cl((23, -74), (34, -12), 10, .02, .05, wet=W),
    ]
    H["side"] = [_cl((-48, -64), (-61, 24), 18, .07, -.08, wet=W), _cl((-54, -52), (-69, 6), 13, .08, wet=W),
                 _cl((50, -62), (68, 8), 14, .08, wet=W)]
    # his LEFT temple = viewer right
    H["streak"] = [_cl((34, -80), (58, 30), 23, .05, -.07, wet=W), _cl((40, -70), (64, 10), 9, .07, wet=W)]
    H["loose"] = [_cl((-28, -70), (-47, 4), 4.2, .08, -.12, wet=W), _cl((26, -72), (49, 8), 3.8, .06, -.12, wet=W),
                  _cl((2, -100), (-4, -133), 7.5, -.32, .62, wet=W)]  # the cowlick (ahoge)
    H["flow"] = (2, -108)
    return H


def _jonah_hair(wet=False):
    """Short, soft, slightly messy black hair: a fringe that falls over the forehead (swept a little to the
    viewer's left from a part at his left), temples covered, ears visible."""
    W = wet
    H = {}
    H["dome"] = spline([(-52, 6), (-57, -24), (-57, -52), (-48, -80), (-26, -97), (0, -101), (27, -97), (49, -80),
                        (58, -52), (57, -24), (53, 6), (30, -10), (0, -16), (-30, -10)], closed=True)
    H["nape"] = [_cl((-46, -28), (-52, 14), 16, .05, wet=W), _cl((46, -28), (53, 12), 16, .05, wet=W)]
    H["front"] = spline([(-56, -16), (-58, -48), (-48, -80), (-25, -97), (2, -102), (29, -97), (50, -82), (59, -50),
                         (57, -16), (44, -36), (0, -48), (-44, -36)], closed=True)
    H["top"] = [_cl((4, -92), (-18, -114), 18, .2, -.12, wet=W), _cl((14, -92), (34, -111), 15, -.18, .2, wet=W),
                _cl((-10, -88), (-52, -92), 20, .2, -.04, wet=W), _cl((-30, -78), (-64, -54), 18, .16, .03, wet=W),
                _cl((32, -80), (65, -56), 18, .16, .03, wet=W)]
    H["bangs"] = [
        _cl((-20, -82), (-57, -6), 26, .1, .02, wet=W),
        _cl((10, -94), (-47, -12), 40, -.12, .06, wet=W),
        _cl((14, -94), (-28, -2), 32, -.08, .1, wet=W),
        _cl((17, -92), (-9, 1), 27, -.04, .12, wet=W),
        _cl((21, -92), (9, -4), 23, .02, .12, wet=W),
        _cl((25, -90), (29, -9), 22, .06, .06, wet=W),
        _cl((28, -88), (54, -12), 28, .12, .02, wet=W),
    ]
    H["side"] = [_cl((-46, -62), (-56, -2), 16, .06, -.04, wet=W), _cl((50, -60), (58, -4), 15, .05, -.04, wet=W)]
    H["streak"] = []
    H["loose"] = [_cl((8, -84), (-12, -8), 3.2, -.08, .1, wet=W), _cl((22, -86), (36, -2), 2.8, .06, .1, wet=W)]
    H["flow"] = (18, -100)
    return H


def _hair(variant, wet=False):
    return _jonah_hair(wet) if CFG[_v(variant)]["hair"] == "jonah" else _wren_hair(wet)


def _hair_back(Hh, hr, L, occl=()):
    o = [outline([Hh["dome"]] + [c.d for c in Hh["nape"]], 1.5)]
    o.append(P(Hh["dome"], hr["o"]))
    o.append(hair_layer(Hh["nape"], hr["s"], 1.0, 0, shadow=hr["o"]))
    o.append(rim_light([Hh["dome"]] + [c.d for c in Hh["nape"]], L, occl=occl, op=.8, half=10))
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=(), streak=True):
    dark_pieces = Hh["top"] + Hh["side"] + Hh["bangs"]
    allc = Hh["top"] + Hh["side"] + Hh["streak"] + Hh["bangs"] + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in dark_pieces]
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.35)]
    # crown mass + tufts + side locks
    o.append(P(Hh["front"], hr["b"]))
    o.append(hair_layer(Hh["top"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 4.5), span=(.4, 1)))
    o.append(hair_layer(Hh["side"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 5), span=(.25, 1)))
    if streak and Hh["streak"]:
        st = tint(STREAK, L, .6)
        ss = mix(tint(STREAK_SH, L, .5), L["shade"], .25)
        o.append(hair_layer(Hh["streak"], st, 1.1, 0, shadow=ss, edge=(3.4, 4), span=(.2, 1)))
        o.append(clump_strands(Hh["streak"][0], ss, (-.35, .15), .9, (.15, .85)))
        o.append(clump_strands(Hh["streak"][0], "#ffffff", (.45,), 1.2, (.1, .6), op=.9))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.15, 0, shadow=hr["s"], edge=(3.5, 4), span=(.16, 1)))
    o.append(hair_layer(Hh["loose"], hr["b"], .8, 0, span=(.1, 1)))
    # soft top light + darker tips (occlusion toward the face)
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .32), (.42, hr['h'], 0), (.75, hr['o'], 0), (1, hr['o'], .55)])}</defs>"
             + R(-90, -130, 180, 154, f"url(#{gid})"))
    ring = angel_ring(0, -30, 50, 42, 208, 332, 19, 16, 3.4, mix(hr["b"], hr["ring"], .5), flow=Hh["flow"], seed=11, op=.75, jag=.75)
    ring += angel_ring(-12, -30, 40, 40, 220, 300, 7, 8, 1.8, light(hr["ring"], .2), flow=Hh["flow"], seed=5, op=.7, band=False)
    strands = "".join(tline([lerp(Hh["flow"], (x, y), .25), lerp(Hh["flow"], (x, y), .7), (x, y)], .9, hr["strand_hi"], op=.5)
                      for x, y in ((-50, -60), (-30, -70), (-12, -76), (16, -76), (34, -70), (52, -60)))
    o.append(clip_to(mass, shade + strands + ring))
    for c in Hh["bangs"][:6]:
        o.append(clump_strands(c, hr["strand"], (-.25,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["side"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["side"], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ face
def _scar(sk, L, X, nk_top=30):
    """Thin black vein-scar from behind his right ear (viewer left) down the neck."""
    main = [(-44, 30), (-37, 46), (-30, 62), (-25, 78), (-21, 96), (-17, 118)]
    o = [tline(main, 4.2, UNDERTOW, op=.28, flt="blur2"),
         P(taper(main, 2.5, lambda t: .55 + .45 * math.sin(math.pi * min(1, t * 1.3))), "#120a16")]
    for a, b in (((-38, 49), (-30, 46)), ((-30, 70), (-36, 78)), ((-25, 88), (-17, 86)), ((-20, 106), (-26, 113))):
        o.append(tline([a, lerp(a, b, .5), b], 1.3, "#120a16", "tail"))
    return "".join(o)


def _face_layers(v, F, sk, L, X, Hh):
    """Ears are separate; this draws face fill, form shading, features (no hair)."""
    cfg = CFG[v]
    o = []
    fd = F["d"]
    o.append(P(fd, sk["b"]))
    inner = []
    inner.append(soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65))
    # form shadows: shaded right side plane, cheek under the cheekbone, jaw underside
    inner.append(crescent(fd, (11, 2), sk["s"], .9))
    inner.append(P(spline([(48, 6), (36, 22), (32, 40), (24, 58), (40, 52), (52, 30)], closed=True), sk["s"], op=.85))
    inner.append(P(spline([(-46, 14), (-40, 26), (-37, 34), (-43, 30)], closed=True), sk["s"], op=.35))
    # eye sockets under the brow ridge
    for s in (-1, 1):
        inner.append(E(s * (F["ix"] + 13), F["eye_y"] - 9, 15, 6.5, sk["s"], op=.32 if s < 0 else .5, flt="blur2"))
    # hair shadow on the forehead
    inner.append(clip_to(f"M -80,-140 L 80,-140 L 80,{F['eye_y'] - 3} L -80,{F['eye_y'] - 3} Z",
                         hair_cast([c.d for c in Hh["bangs"] + Hh["side"] + Hh["streak"]], fd, sk["o"], (2.5, 6.5), .7)))
    # a touch of life: faint warmth on the cheeks and nose tip (stronger with expr blush)
    for s in (-1, 1):
        inner.append(E(s * (F["ix"] + 17), F["eye_y"] + 24, 13, 6, "#ff8a86", op=.17, flt="blur6"))
    inner.append(E(1, F["nose"] + 1, 5, 3, "#ff8a86", op=.16, flt="blur2"))
    if X.get("blush"):
        inner.append(blush(F, sk))
    if X.get("cracks") and v != "earth":
        inner.append(glow_cracks(-31, 38, 16, 21, X.get("glow") or UNDERTOW, 3, base=-.4))
        inner.append(glow_cracks(12, 60, 9, 9, X.get("glow") or UNDERTOW, 2, base=.6, spread=2.2))
    if v == "tunic":
        inner.append(E(-30, 44, 10, 5, MUD, op=.18, flt="blur2") + E(34, 54, 7, 4, MUD, op=.15, flt="blur2"))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _features(v, F, sk, L, X, Pm):
    cfg = CFG[v]
    o = []
    o.append(eye_pair(F, Pm, X, sk, L, cfg["iris"]))
    o.append(nose(F, sk, L, .95))
    o.append(mouth(X["mouth"], F, sk, L, .9))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, .9, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _brows(v, F, X, Pm, L, sk, hr, over_hair):
    """Each brow is one clean tapered shape. Under the hair it is drawn at full strength; over the hair the
    same shape is repeated at reduced opacity (the manhwa see-through-fringe convention), no halo."""
    kind = X["brow"] or "flat"
    col = tint(BROW, L, .4)
    sh = brow_pair(F, Pm, kind, col, 3.3, 1.0, 8.5)
    if not over_hair:
        return sh
    return f'<g opacity="{.62 if kind != "flat" else .38}">{sh}</g>'


def _extras(v, F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-40, -22, .9))
    return "".join(o)


# ------------------------------------------------------------------ busts (head frame, down to y=270)
def _lantern_button(x, y, s=1.0, L=None):
    b = tint(BRASS, L, .4)
    g = (P("M -3.6,-7 Q 0,-10.5 3.6,-7 Z", b, stroke=LINE, sw=.9) + C(0, -10.4, 1.5, "none", stroke=b, sw=1.1) +
         P("M -4.6,-6.6 L 4.6,-6.6 L 5.4,4.6 L -5.4,4.6 Z", b, stroke=LINE, sw=1.0) +
         P("M -2.2,-4.4 L 2.2,-4.4 L 2.6,2.4 L -2.6,2.4 Z", dark(b, .45)) +
         P("M -5.8,4.6 L 5.8,4.6 L 4.6,7.6 L -4.6,7.6 Z", dark(b, .2), stroke=LINE, sw=.9) +
         P("M -3.8,-5.8 L -4.4,3.6", stroke=light(b, .55), sw=1, op=.9))
    return G(g, x, y, s)


def null_patch(x, y, s=1.0, rot=-6, L=None):
    """Gray 'unlit lantern' Null patch."""
    L = L or LIT_DEFAULTS
    t = cloth_tones(NULL_GRAY, L, .25)
    g = (E(0, 0, 21, 24, t["b"], stroke=LINE, sw=1.6) + E(0, 0, 17.5, 20.5, "none", stroke=light(t["b"], .25), sw=1.0) +
         f'<ellipse cx="0" cy="0" rx="19.4" ry="22.4" fill="none" stroke="{dark(t["b"], .35)}" stroke-width=".9" stroke-dasharray="2.2 1.8"/>' +
         P("M -5,-12 Q 0,-17 5,-12 Z", dark(t["b"], .45)) + P("M -7,-11 L 7,-11 L 8,9 L -8,9 Z", "none", stroke=dark(t["b"], .5), sw=2) +
         P("M -3.4,-7 L 3.4,-7 L 3.8,5 L -3.8,5 Z", dark(t["b"], .3)) + P("M -9.5,9 L 9.5,9 L 8,12.5 L -8,12.5 Z", dark(t["b"], .5)) +
         P("M -3,-16.5 Q 0,-21 3,-16.5", stroke=dark(t["b"], .5), sw=1.6) +
         P(f"M -14,-12 Q -4,-21 8,-19", stroke=t["h"], sw=1.6, op=.6))
    return G(g, x, y, s, rot=rot)


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .45)])}</defs>" + R(-200, 170, 400, 110, f"url(#{gid})"))


def _iron_tag(x, y, s=1.0, rot=0, L=None, detail=True):
    """Iron tag WREN CALLOWAY - UNLIT: engraved marks only (no text). detail=False for tiny sizes."""
    L = L or LIT_DEFAULTS
    t = cloth_tones(IRON, L, .35)
    g = [P("M -11,-15 Q -11,-19 -7,-19 L 7,-19 Q 11,-19 11,-15 L 11,15 Q 11,19 7,19 L -7,19 Q -11,19 -11,15 Z", t["b"], stroke=LINE, sw=1.5),
         P("M 4,-19 L 7,-19 Q 11,-19 11,-15 L 11,15 Q 11,19 7,19 L 4,19 Z", t["s"], op=.8),
         C(0, -13.5, 2.4, dark(t["b"], .6), stroke=LINE, sw=.8)]
    if not detail:
        g.append(P("M -7,-6 H 7 M -7,-1 H 6 M -5,5 H 5 M -6,10.5 H 6", stroke=dark(t["b"], .5), sw=1.6))
        return G("".join(g), x, y, s, rot=rot)
    eng = dark(t["b"], .5)
    for row, (y0, xs) in enumerate(((-6, (-7, -4, -1.6, 1, 3.6, 6.4)), (-1, (-7.4, -5, -2.6, 0, 2.2, 4.4, 6.8)), (5, (-4.6, -2, .6, 3.2)), (10.5, (-6, -3, 0, 3, 6)))):
        for i, xx in enumerate(xs):
            hgt = 3.2 if row < 2 else 2.4
            g.append(P(f"M {xx:.1f},{y0:.1f} L {xx + (.8 if i % 2 else -.4):.1f},{y0 + hgt:.1f}", stroke=eng, sw=.9))
            if i % 3 == 1:
                g.append(P(f"M {xx - .6:.1f},{y0 + hgt * .5:.1f} L {xx + 1.4:.1f},{y0 + hgt * .45:.1f}", stroke=eng, sw=.7))
        g.append(P(f"M -8,{y0 + 4.4 if row < 2 else y0 + 3.4} L 8,{y0 + 4.4 if row < 2 else y0 + 3.4}", stroke=light(t["b"], .25), sw=.5, op=.6))
    g.append(P("M -7,7.8 L -3,7.8 M 3,7.8 L 7,7.8", stroke=eng, sw=1.0))
    rnd = random.Random(31)
    for _ in range(6):
        g.append(C(rnd.uniform(-8, 8), rnd.uniform(-14, 15), rnd.uniform(.8, 2.2), "#7a4a2a", op=.45))
    g.append(P("M -9,-16 Q -9,-17.5 -6,-17.5 L 2,-17.5", stroke=light(t["b"], .45), sw=1.1, op=.8))
    return G("".join(g), x, y, s, rot=rot)


def _tunic_neckline(rnd):
    """Crude boat neckline with a laced slit (points left -> right)."""
    base = [(-52, 100), (-40, 108), (-24, 114), (-9, 117), (-4, 119)]
    pts = []
    for i in range(len(base) - 1):
        a, b = base[i], base[i + 1]
        m = lerp(a, b, .5)
        pts += [a, (m[0] + rnd.uniform(-1, 1), m[1] + rnd.uniform(.5, 2.6))]
    pts.append(base[-1])
    slit = [(-3.4, 136), (-1.2, 158), (1.2, 158), (3.4, 136)]
    right = [(-x, y + rnd.uniform(-1, 1)) for x, y in pts[::-1]]
    return pts + slit + right


def _headset_neck(L, X):
    """Over-ear headset resting around the neck (band behind, cups on the collarbones)."""
    t = cloth_tones(SET, L, .35)
    o = [tline([(-50, 96), (-44, 118), (0, 128), (44, 118), (50, 96)], 6, t["b"])]
    for s_ in (-1, 1):
        o.append(G(E(0, 0, 21, 15, t["b"], stroke=LINE, sw=1.6) + E(0, -2, 15, 9.5, mix(t["b"], "#3a3a46", .4), stroke=LINE, sw=1.0) +
                   P("M -17,4 Q 0,12 17,4", stroke=light(t["b"], .3), sw=1.4, op=.7), s_ * 54, 106, rot=s_ * 24))
        o.append(G(P("M -9,-4 Q 0,-8 9,-4", stroke=tint(LED, L, .2), sw=1.8, op=.9, flt="glow"), s_ * 54, 99, rot=s_ * 24))
    o.append(tline([(-60, 120), (-70, 132), (-64, 148)], 2.6, t["b"]))
    return "".join(o)


def _neck_layers(v, F, sk, L, X, nsvg, nd):
    """Head-frame pieces around the neck, shared by the bust and the figure:
    back (behind the neck), neck, front (collar / neckline / hood, drawn over the torso)."""
    glowc = X.get("glow") or UNDERTOW
    o = dict(back="", neck="", front="")
    if v == "lanternhall":
        ct = cloth_tones(COAT, L, .22)
        pipe = tint(COAT_PIPE, L)
        o["back"] = P(spline([(-31, 72), (-20, 66), (0, 64), (20, 66), (31, 72), (33, 92), (-33, 92)], closed=True), ct["o"], stroke=LINE, sw=1.6)
        o["neck"] = nsvg + _scar(sk, L, X)
        col = spline([(-31, 74), (-24, 78), (-12, 84), (-3, 87), (0, 93), (3, 87), (12, 84), (24, 78), (31, 74), (33, 86), (34, 99),
                      (20, 106), (0, 109), (-20, 106), (-34, 98), (-33, 84)], closed=True, corners=(0, 4, 8))
        f = [P(col, ct["b"], stroke=LINE, sw=1.9),
             clip_to(col, crescent(col, (6, 3), ct["s"], .9) + tline([(-29, 78), (-12, 87), (-2, 90)], 2.0, pipe, op=.9)
                     + tline([(2, 90), (12, 87), (29, 78)], 2.0, pipe, op=.8) + tline([(-30, 92), (0, 102), (30, 92)], 1.0, pipe, op=.6)),
             tline([(-27, 76), (-13, 82), (-3, 85)], 1.5, tint("#e9e6ea", L, .5), op=.9) + tline([(3, 85), (13, 82), (27, 76)], 1.5, tint("#d8d4dc", L, .5), op=.85),
             tline([(0, 92), (0, 108)], 1.3, LINE), rim_light([col], L, occl=[nd], op=.85, half=0)]
        o["front"] = "".join(f)
    elif v == "tunic":
        tt = cloth_tones(TUNIC, L, .18)
        rnd = random.Random(17)
        nl = _tunic_neckline(rnd)
        B = bust_base(F, sk, L, "slim_m", skin=True, neck_svg=nsvg, neck_d=nd)
        top = [(52, 100), (40, 98), (27, 88), (21.5, 74), (-21.5, 74), (-27, 88), (-40, 98)]
        opening = spline(nl + top, closed=True, corners=(0, len(nl) - 1), tension=.8)
        f = [clip_to([opening, "M -60,-120 H 60 V 75 H 21 V 104 H -21 V 75 H -60 Z"], B["svg"]), _scar(sk, L, X)]
        if X.get("cracks"):
            f.append(clip_to(nd, glow_cracks(13, 78, 13, 5, glowc, 2, base=1.4, spread=2.0)))
            f.append(clip_to(opening, glow_cracks(-30, 108, 11, 14, glowc, 2, base=-.2, spread=2.2)))
        f.append(clip_to(opening, E(-36, 108, 14, 5, MUD, op=.28, flt="blur2") + E(40, 104, 11, 4.5, MUD, op=.24, flt="blur2")))
        f.append(tline([(x, y + 1.4) for x, y in nl], 2.6, tt["o"], "even", op=.85))
        f.append(P(spline(nl, tension=.8), stroke=LINE, sw=1.5))
        for i in range(0, len(nl), 2):
            x, y = nl[i]
            f.append(tline([(x, y), (x + rnd.uniform(-2, 2), y + rnd.uniform(3, 6))], .8, tt["s"], "tail"))
        rope = tint(ROPE, L, .5)
        for y in (124, 136, 148):
            f.append(C(-6.5, y, 1.4, tt["o"]) + C(6.5, y, 1.4, tt["o"]))
        f.append(cord([(-6.5, 124), (6.5, 136), (-6.5, 148)], rope, 1.3) + cord([(6.5, 124), (-6.5, 136), (6.5, 148)], rope, 1.3))
        f.append(cord([(6.5, 148), (9, 160), (6, 172)], rope, 1.3))
        f.append(cord([(-21, 92), (-23, 112), (-12, 140), (0, 156)], rope, 1.8) + cord([(21, 92), (23, 112), (12, 140), (2, 156)], rope, 1.8))
        f.append(_iron_tag(2, 170, 1.05, -4, L))
        o["front"] = "".join(f)
    else:
        ht = cloth_tones(HOODIE, L, .2)
        o["back"] = P(spline([(-66, 98), (-58, 70), (-30, 58), (0, 56), (30, 58), (58, 70), (66, 98), (0, 100)], closed=True), tint(HOODIE_IN, L), stroke=LINE, sw=1.8)
        o["neck"] = nsvg
        f = []
        lobes = []
        for s_ in (-1, 1):
            lobe = spline([(s_ * 22, 94), (s_ * 36, 76), (s_ * 58, 76), (s_ * 76, 100), (s_ * 70, 124), (s_ * 40, 130), (s_ * 10, 128)], closed=True)
            lobes.append(lobe)
            f.append(P(lobe, ht["b"], stroke=LINE, sw=1.8))
            f.append(clip_to(lobe, crescent(lobe, (s_ * 6 + 4, 6), ht["s"], .9) + tline([(s_ * 30, 88), (s_ * 52, 84), (s_ * 66, 100)], 2.2, ht["o"], op=.6)))
        f.append(P("M -12,124 Q 0,134 12,124 L 10,132 Q 0,140 -10,132 Z", ht["s"], stroke=LINE, sw=1.2))
        for s_, ln in ((-1, 78), (1, 70)):
            f.append(C(s_ * 13, 130, 2.3, dark(ht["b"], .4), stroke=LINE, sw=.8))
            f.append(tline([(s_ * 13, 130), (s_ * 15, 130 + ln * .5), (s_ * 13.5, 130 + ln)], 2.8, tint("#e6e4e0", L, .5), "even"))
            f.append(R(s_ * 13.5 - 2, 130 + ln, 4, 8, tint("#b8b8be", L, .4), rx=1.4, stroke=LINE, sw=.8))
        f.append(rim_light(lobes, L, occl=[nd], op=.85, half=0))
        if not X.get("headset"):
            f.append(_headset_neck(L, X))
        o["front"] = "".join(f)
    return o


def _bust_torso(v, F, sk, L, X):
    """Garment over the bust silhouette (head frame, shoulders to y=270)."""
    B = bust_base(F, sk, L, CFG[v]["build"], skin=False)
    bd = B["body_d"]
    base = {"lanternhall": COAT, "tunic": TUNIC, "earth": HOODIE}[v]
    ct = cloth_tones(base, L, .2)
    o = [outline(bd, 1.3), P(bd, ct["b"])]
    sh = [crescent(bd, (22, 6), ct["s"], .95)]
    for s_ in (-1, 1):  # arm / torso separation and armpit folds
        ax = s_ * B["arm_x"]
        sh.append(tline([(ax + s_ * 8, 150), (ax - s_ * 2, 204), (ax - s_ * 4, 278)], 16 if s_ > 0 else 10, ct["s"], op=.8 if s_ > 0 else .55))
        sh.append(tline([(ax + s_ * 6, 152), (ax - s_ * 3, 208), (ax - s_ * 4, 278)], 1.5, LINE, op=.85))
        sh.append(fold_fan((ax - s_ * 3, 172), 90 + s_ * 33, 3 if v != "lanternhall" else 2, 32, 24, ct["s"] if s_ < 0 else ct["o"], 2.4, seed=3 + s_, op=.65))
    rnd = random.Random(5)
    if v == "lanternhall":
        pipe = tint(COAT_PIPE, L)
        for s_ in (-1, 1):
            sh.append(tline([(s_ * 64, 150), (s_ * 52, 205), (s_ * 50, 278)], 1.1, pipe, op=.8))
        sh.append(tline([(42, 176), (70, 170)], 3.0, ct["o"], op=.9) + tline([(42, 174), (70, 168)], 1, pipe, op=.8))
        sh.append(tline([(-1.5, 104), (-2, 278)], 1.6, LINE, op=.9) + tline([(1.2, 106), (1.5, 278)], 1.2, pipe, op=.7))
        sh.append(tline([(-36, 104), (-80, 114), (-118, 130)], 1.2, pipe, op=.7) + tline([(36, 104), (80, 114), (118, 130)], 1.2, pipe, op=.6))
    elif v == "tunic":
        sh.append(drape((0, 164), 272, 4, 96, ct["s"], 3, seed=5, op=.7))
        sh.append(fold_fan((-62, 120), 62, 3, 32, 30, ct["s"], 2.6, seed=6, op=.7))
        sh.append(fold_fan((66, 120), 118, 3, 32, 30, ct["o"], 2.6, seed=8, op=.7))
        patch = spline([(-104, 136), (-70, 132), (-67, 168), (-102, 172)], closed=True, tension=.4)
        sh.append(P(patch, tint(TUNIC_PATCH, L), stroke=LINE, sw=1.2) + seam([(-101, 139), (-72, 135.5), (-70, 165), (-99, 169), (-101, 139)], dark(ct["b"], .5), 1.2, "3 3"))
        for _ in range(16):
            x, y = rnd.uniform(-150, 150), rnd.uniform(140, 265)
            sh.append(tline([(x, y), (x + rnd.uniform(8, 16), y + rnd.uniform(-2, 2))], 1.0, ct["s"], op=.5))
        sh.append(E(70, 236, 30, 14, MUD, op=.25, flt="blur6") + E(-120, 156, 18, 10, MUD, op=.22, flt="blur6") + E(30, 196, 14, 8, MUD, op=.18, flt="blur6"))
        tear = [(96, 140), (104, 146), (100, 152), (110, 158), (106, 166)]
        sh.append(tline(tear, 3.2, ct["o"]) + "".join(tline([p, (p[0] + rnd.uniform(-3, 3), p[1] + rnd.uniform(3, 6))], .8, ct["s"], "tail") for p in tear))
    else:
        sh.append(drape((0, 150), 270, 3, 70, ct["s"], 2.6, seed=2, op=.55))
    o.append(clip_to(bd, "".join(sh)))
    if v == "lanternhall":
        for y in (134, 176, 218, 260):
            o.append(_lantern_button(-1.5, y, 1.05, L))
        o.append(null_patch(112, 160, .9, -14, L))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o), B


# ------------------------------------------------------------------ head
def _headset_on(L, F):
    t = cloth_tones(SET, L, .35)
    o = []
    band = [(-55, -6), (-60, -64), (-38, -108), (0, -122), (38, -108), (60, -64), (55, -6)]
    o.append(tline(band, 11, LINE, "even") + tline(band, 8, t["b"], "even"))
    o.append(tline([(-46, -76), (-30, -104), (0, -116)], 1.8, light(t["b"], .35), op=.8))
    for s in (-1, 1):
        cup = (E(0, 0, 14, 23, t["b"], stroke=LINE, sw=1.6) + E(s * 3, 0, 8.5, 16, mix(t["b"], "#34343f", .5)) +
               P(f"M {s * -9},-14 Q {s * -12},0 {s * -9},14", stroke=tint(LED, L, .2), sw=2, op=.9, flt="glow"))
        o.append(G(cup, s * 56, 10))
    o.append(tline([(-56, 26), (-50, 46), (-36, 58), (-20, 62)], 3.2, t["b"], "even") + C(-18, 62, 3.6, t["b"], stroke=LINE, sw=1))
    return "".join(o)


def _head_parts(v, X, L, body=True):
    """All head-frame layers of one variant: back (hair behind), nback / neck / nfront (collar, neckline or
    hood around the neck), torso (bust clothing, body=True only) and face (ears, face, hair front, extras)."""
    cfg = CFG[v]
    sk = skin_tones(cfg["skin"], L)
    hr = hair_tones(WREN_HAIR if cfg["hair"] == "wren" else JONAH_HAIR, L, WREN_HAIR_HI if cfg["hair"] == "wren" else JONAH_HAIR_HI, X.get("wet"))
    F = face_shape(cfg["face"], **FACE_OVER[v])
    Pm = eye_params(cfg["eye"], **EYE_OVER[v])
    Pm["lid"] += X.get("_lid", 0)
    Hh = _hair(v, X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 116, scm=SCM[v])
    ears = [ear(s_, F, sk, L) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(v, F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"])
    out["torso"] = _bust_torso(v, F, sk, L, X)[0] if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, E(-ex - 5, et + 4, 9, 8, "#ff8a86", op=.2, flt="blur2") + E(ex + 5, et + 4, 9, 8, "#ff8a86", op=.2, flt="blur2")))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(v, F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(v, F, sk, L, X, Pm))
    o.append(_brows(v, F, X, Pm, L, sk, hr, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_brows(v, F, X, Pm, L, sk, hr, True))
    if X.get("headset") and v == "earth":
        o.append(_headset_on(L, F))
    o.append(_extras(v, F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


def _expr(v, expr):
    """Signature defaults: flat deadpan with heavy lids (Wren); the same, a shade softer and more tired (Jonah).
    Keys the caller passes always win."""
    X = norm_expr(expr, brow="flat", mouth="flat")
    given = expr or {}
    X["_lid"] = DEFAULT_LID[v] if "eyes" not in given or given.get("eyes") is None else 0.0
    if v == "earth" and "brow" not in given:
        X["brow"] = "soft"
    return X


@svg_scope
def head(variant="lanternhall", expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~72, hair top ~-110. body=True draws the bust to y=270.
    part: "all" | "back" (hair behind the head) | "front" (everything but the back hair)."""
    v = _v(variant)
    X = _expr(v, expr)
    L = norm_lit(lit)
    H = _head_parts(v, X, L, body)
    back = H["back"]
    if part == "back":
        return back
    front = (H["nback"] + H["neck"] + H["torso"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else back + front


def _back_hair(v):
    """Hair seen from behind: (dome, layers) - nape points, crown-radiating mass, messy tufts."""
    if CFG[v]["hair"] == "jonah":
        dome = spline([(-52, 8), (-57, -30), (-50, -76), (-26, -99), (0, -104), (26, -99), (50, -76), (57, -30), (52, 8),
                       (30, 24), (0, 30), (-30, 24)], closed=True)
        back = [_cl((-34, -6), (-38, 30), 22, .03), _cl((-12, 0), (-13, 38), 24, .02), _cl((12, 0), (13, 38), 24, .02),
                _cl((34, -6), (38, 30), 22, .03)]
        main = [_cl((-4, -76), (-54, 6), 40, .22), _cl((-2, -80), (-28, 30), 42, .12), _cl((4, -80), (6, 36), 42, .04),
                _cl((8, -78), (34, 28), 40, .12), _cl((10, -74), (55, 4), 38, .22)]
        tufts = [_cl((-8, -92), (-34, -112), 18, .2), _cl((12, -94), (30, -114), 16, -.2), _cl((-36, -70), (-62, -50), 16, .15),
                 _cl((38, -72), (62, -52), 16, .15)]
        streak = []
        crown = (4, -72)
    else:
        dome = spline([(-54, 22), (-60, -24), (-53, -76), (-29, -100), (0, -106), (30, -100), (54, -76), (61, -24), (55, 22),
                       (30, 40), (0, 46), (-30, 40)], closed=True)
        back = [_cl((-42, -4), (-52, 52), 22, .05), _cl((-20, 2), (-24, 64), 24, .03), _cl((4, 4), (2, 68), 24, .02),
                _cl((26, 2), (32, 62), 22, .04), _cl((46, -6), (58, 46), 20, .06)]
        main = [_cl((-6, -78), (-58, 26), 42, .24, .04), _cl((-4, -82), (-34, 54), 42, .14), _cl((2, -82), (-6, 62), 42, .05, -.06),
                _cl((6, -82), (24, 58), 40, .1, .06), _cl((10, -78), (58, 30), 40, .24, .04)]
        tufts = [_cl((-12, -94), (-34, -124), 20, .22, -.14), _cl((10, -96), (26, -128), 16, -.24, .24), _cl((28, -88), (58, -106), 18, .2),
                 _cl((-40, -72), (-70, -56), 20, .16), _cl((44, -70), (73, -50), 18, .16), _cl((-52, -20), (-72, 10), 16, .12),
                 _cl((54, -24), (74, 6), 16, .12)]
        # his LEFT temple is on the viewer's LEFT from behind: only a sliver shows past the skull
        streak = [_cl((-46, -60), (-66, 12), 15, .06, -.05), _cl((-50, -44), (-70, -4), 7, .07)]
        crown = (4, -74)
    return dict(dome=dome, back=back, main=main, tufts=tufts, streak=streak, crown=crown)


@svg_scope
def back_head(variant="tunic", rim="#b48cff", body=True, cloth="#6c6a68"):
    """Back of the head (+ shoulders to y=270 when body) in the head frame: the viewer stands behind him.
    His left temple streak shows on the viewer's left; the scar runs down the viewer's right of the neck."""
    v = _v(variant)
    cfg = CFG[v]
    L = norm_lit(None, rim)
    sk = skin_tones(cfg["skin"], L)
    hr = hair_tones(WREN_HAIR if cfg["hair"] == "wren" else JONAH_HAIR, L, WREN_HAIR_HI if cfg["hair"] == "wren" else JONAH_HAIR_HI)
    F = face_shape(cfg["face"], **FACE_OVER[v])
    if cloth == "#6c6a68" and v != "tunic":
        cloth = {"lanternhall": COAT, "earth": HOODIE}[v]
    ct = cloth_tones(cloth, L, .2)
    BH = _back_hair(v)
    o = []
    nw = F["neck"] + 1
    neck_d = spline([(-nw, 0), (nw, 0), (nw + 1, 60), (nw + 12, 100), (nw + 14, 130), (-nw - 14, 130), (-nw - 12, 100), (-nw - 1, 60)],
                    closed=True, corners=(0, 1, 4, 5))
    if body:
        B = bust_base(F, sk, L, cfg["build"], skin=False)
        bd = B["body_d"]
        # neck from behind (its base tucks under the clothing)
        o.append(P(neck_d, sk["b"], stroke=LINE, sw=1.8) + clip_to(neck_d, crescent(neck_d, (8, 2), sk["s"], .9)
                 + tline([(0, 40), (0, 100)], 3.4, sk["s"], op=.45) + E(0, 30, 30, 16, sk["o"], op=.5, flt="blur2")))
        if cfg["hair"] == "wren":
            sc = [(44, 26), (36, 44), (29, 62), (24, 80), (21, 98), (18, 120)]  # behind his right ear = viewer right
            o.append(clip_to(neck_d, tline(sc, 4.2, UNDERTOW, op=.28, flt="blur2") + P(taper(sc, 2.4, "lens"), "#120a16")))
        o.append(outline(bd, 1.3) + P(bd, ct["b"]))
        det = [crescent(bd, (22, 6), ct["s"], .95), tline([(0, 110), (-1, 190), (0, 280)], 5, ct["s"], op=.55),
               fold((-70, 150), (-40, 230), 3, ct["s"], .08, .55), fold((72, 148), (44, 232), 3, ct["o"], -.08, .6),
               fold((-104, 140), (-96, 200), 2.4, ct["s"], .1, .5), fold((106, 140), (98, 204), 2.4, ct["o"], -.1, .55)]
        if v == "lanternhall":
            pipe = tint(COAT_PIPE, L)
            det.append(tline([(-60, 140), (-40, 200), (-20, 278)], 1.2, pipe, op=.7) + tline([(60, 140), (40, 200), (20, 278)], 1.2, pipe, op=.7))
        if v == "tunic":
            rnd = random.Random(4)
            for _ in range(10):
                x, y = rnd.uniform(-140, 140), rnd.uniform(130, 265)
                det.append(tline([(x, y), (x + rnd.uniform(8, 14), y + rnd.uniform(-2, 2))], 1.0, ct["s"], op=.45))
            det.append(E(-60, 210, 26, 12, MUD, op=.25, flt="blur6"))
        o.append(clip_to(bd, "".join(det)))
        o.append(rim_light([bd], L, op=.9, half=0))
        if v == "lanternhall":
            col = spline([(-31, 58), (0, 63), (31, 58), (35, 98), (0, 105), (-35, 98)], closed=True, tension=.6, corners=(0, 2, 3, 5))
            o.append(P(col, tint(COAT, L), stroke=LINE, sw=1.9) + clip_to(col, crescent(col, (6, 2), cloth_tones(COAT, L)["s"], .9)
                     + tline([(-33, 66), (0, 68), (33, 66)], 1.8, tint(COAT_PIPE, L), op=.9)))
            o.append(rim_light([col], L, op=.85, half=0))
        elif v == "tunic":
            nl = spline([(-56, 104), (-30, 96), (0, 94), (30, 96), (56, 104), (60, 116), (-60, 116)], closed=True)
            o.append(clip_to(nl, P(nl, ct["b"])) + tline([(-56, 104), (-30, 96), (0, 94), (30, 96), (56, 104)], 2.4, LINE, "even"))
            o.append(cord([(-24, 70), (0, 84), (24, 70)], tint(ROPE, L, .5), 1.8))
        else:  # hood lying on the back, headset band around the neck
            o.append(tline([(-50, 92), (-30, 76), (0, 72), (30, 76), (50, 92)], 6, tint(SET, L, .3), "even"))
            hood = spline([(-64, 94), (-40, 82), (0, 80), (40, 82), (64, 94), (74, 146), (44, 190), (0, 202), (-44, 190), (-74, 146)], closed=True)
            o.append(outline(hood, 1.0) + P(hood, mix(ct["b"], ct["s"], .15)) + clip_to(hood, crescent(hood, (14, 4), ct["s"], .9)
                     + tline([(-50, 100), (0, 92), (50, 100)], 10, ct["o"], op=.6) + tline([(0, 96), (0, 200)], 1.4, LINE, "even", op=.7)
                     + fold((-40, 120), (-20, 170), 2.6, ct["s"], .1, .6) + fold((42, 118), (24, 172), 2.6, ct["o"], -.1, .6)) + P(hood, stroke=LINE, sw=1.8))
            o.append(rim_light([hood], L, op=.8, half=0))
    # ears from behind
    for s_ in (-1, 1):
        e = spline([(s_ * 47, -6), (s_ * 55, -10), (s_ * 59, 4), (s_ * 55, 20), (s_ * 47, 24)], closed=True)
        o.append(P(e, sk["s"], stroke=LINE, sw=1.6) + tline([(s_ * 50, -4), (s_ * 55, 6), (s_ * 51, 18)], 1.3, sk["o"], op=.7))
    # hair
    allc = BH["back"] + BH["main"] + BH["tufts"] + BH["streak"]
    o.append(outline([BH["dome"]] + [c.d for c in allc], 1.4))
    o.append(P(BH["dome"], hr["o"]))
    o.append(hair_layer(BH["back"], hr["s"], 1.0, 0, shadow=hr["o"], edge=(3, 4), span=(.3, 1)))
    o.append(hair_layer(BH["tufts"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 4), span=(.35, 1)))
    o.append(hair_layer(BH["main"], hr["b"], 1.15, 0, shadow=hr["s"], edge=(4, 4), span=(.3, 1)))
    if BH["streak"]:
        o.append(hair_layer(BH["streak"], tint(STREAK, L, .6), 1.1, 0, shadow=mix(tint(STREAK_SH, L, .5), L["shade"], .25), edge=(3, 4), span=(.2, 1)))
    mass = [BH["dome"]] + [c.d for c in BH["main"] + BH["tufts"]]
    gid = uid("bhg")
    o.append(clip_to(mass, f"<defs>{lin(gid, [(0, hr['h'], .25), (.45, hr['b'], 0), (1, '#05030a', .35)])}</defs>" + R(-90, -130, 180, 200, f"url(#{gid})")))
    for c in BH["main"]:
        o.append(clump_strands(c, hr["strand"], (-.3, .25), .85, (.2, .8), .7))
    cx, cy = BH["crown"]
    o.append(tline([(cx - 6, cy + 2), (cx, cy - 5), (cx + 7, cy), (cx + 2, cy + 7)], 1.2, LINE, op=.7))
    ring = [(-46, -66), (-24, -84), (0, -90), (24, -84), (46, -66)]
    o.append(clip_to(mass, tline(ring, 9, hr["ring"], "lens", op=.22, flt="blur2")
                     + "".join(tline([vadd(p, (0, -3)), vadd(lerp(p, (cx, cy), -.25), (0, 2))], 2.0, hr["ring"], "lens", op=.45) for p in ring[1:-1])))
    o.append(rim_light([BH["dome"]] + [c.d for c in allc], L, op=.9, half=8))
    return "".join(o)


# ------------------------------------------------------------------ figure
TROUSER = "#1c202d"
BOOT = "#2c2832"
GLOVE = "#26262e"
BREAD = "#c98d4e"
EX_PANTS = "#4e4840"
WRAP = "#8d8272"
GLASS = "#a9c2cc"


def _hf(J, svg):
    """Place a head-frame layer on the figure."""
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _ang(a, b):
    """hand() rotation that points the hand from a toward b."""
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _shade_limb(S, t, L, side, op=.9):
    """Cel shadow + occlusion on a limb/sleeve contour (key light upper-left)."""
    return clip_to(S["d"], crescent(S["d"], (9, 3), t["s"], op))


def _limb_rim(ds, L, occl=(), half=0.0):
    return rim_light(ds, L, occl=occl, op=.9, up=.15, half=half)


def _bread(gx, gy, s=1.0, rot=0.0, L=None, bite=False):
    """Bread roll: an oblong bun with slashes of pale crumb and a glossy crust (centre gx, gy).
    bite=True: one scalloped bite out of the viewer-right end, showing the soft inside."""
    L = L or LIT_DEFAULTS
    t = cloth_tones(BREAD, L, .45)
    crumb = tint("#ecd3a4", L, .5)
    d = spline([(-30, 1), (-25, -9), (-10, -14.5), (8, -14), (24, -9), (30.5, 0), (25, 9.5), (8, 13.5), (-10, 13), (-25, 9)], closed=True)
    if bite:
        bites = [(29, -7, 9), (33, 4, 8.5), (24, 11, 6)]
        bd = "".join(f"M {x - r},{y} a {r},{r} 0 1 0 {2 * r},0 a {r},{r} 0 1 0 {-2 * r},0 Z " for x, y, r in bites)
        ring = "".join(C(x, y, r + 1.6, "none", stroke=crumb, sw=3.4) for x, y, r in bites)
        inner = (P(d, t["b"]) + clip_to(d, crescent(d, (4, 7), t["s"], .95) + E(-2, -8, 22, 4.2, light(t["b"], .38), op=.6) + ring
                 + "".join(C(x, y, r, "none", stroke=LINE, sw=1.4) for x, y, r in bites)))
        g = [mask_to([d], [bd], P(d, "none", stroke=LINE, sw=3.2)), mask_to([d], [bd], inner)]
        for x0 in (-15, -1):
            cut = spline([(x0 - 6, -9), (x0 - 1, -11), (x0 + 6, 6), (x0 + 1, 8)], closed=True)
            g.append(P(cut, crumb, stroke=dark(t["b"], .3), sw=1.0))
            g.append(tline([(x0 - 1.5, -9), (x0 + 3, 4)], 1.6, light(crumb, .4), op=.7))
        g.append(C(22, -1, 1, dark(crumb, .2), op=.7) + C(19, 4, .8, dark(crumb, .2), op=.6))
        return G("".join(g), gx, gy, s, rot=rot)
    g = [P(d, t["b"], stroke=LINE, sw=1.6), clip_to(d, crescent(d, (4, 7), t["s"], .95) + E(-2, -8, 22, 4.2, light(t["b"], .38), op=.6))]
    for x0 in (-15, -1, 13):
        cut = spline([(x0 - 6, -9), (x0 - 1, -11), (x0 + 6, 6), (x0 + 1, 8)], closed=True)
        g.append(P(cut, crumb, stroke=dark(t["b"], .3), sw=1.0))
        g.append(tline([(x0 - 1.5, -9), (x0 + 3, 4)], 1.6, light(crumb, .4), op=.7))
    g.append(tline([(-26, 4), (-10, 10), (10, 10.5), (24, 6)], 2.0, t["o"], op=.5))
    return G("".join(g), gx, gy, s, rot=rot)


def _bottle_lantern(x, y, s=1.0, L=None, glow=None):
    """Exile's bottle-lantern hanging from a cord; (x, y) = top of the cord loop."""
    L = L or LIT_DEFAULTS
    glow = glow or UNDERTOW_HI
    gl = tint(GLASS, L, .4)
    mt = cloth_tones(IRON, L, .3)
    body = spline([(-9, 30), (-10, 38), (-24, 52), (-28, 72), (-26, 94), (-17, 104), (0, 106.5), (17, 104), (26, 94), (28, 72), (24, 52), (10, 38), (9, 30)], closed=True)
    g = [cord([(-5, 0), (-9, 8), (-8, 22)], tint(ROPE, L, .5), 1.8) + cord([(5, 0), (9, 8), (8, 22)], tint(ROPE, L, .5), 1.8),
         C(0, 80, 34, glow, op=.22, flt="blur14"),
         P(body, gl, op=.38), clip_to(body, C(0, 82, 20, glow, op=.55, flt="blur6") + C(0, 84, 7, "#f4ecff", op=.9, flt="glow")
                                       + P("M -3,92 Q -6,82 0,72 Q 5,82 3,92 Z", "#fbf6ff", op=.85, flt="glow")),
         P(body, stroke=LINE, sw=1.8),
         tline([(-19, 58), (-22, 76), (-18, 94)], 3.4, "#ffffff", op=.55), tline([(14, 60), (17, 70)], 1.6, "#ffffff", op=.45),
         tline([(4, 50), (9, 62), (5, 70), (12, 82)], 1.2, "#ffffff", op=.7),
         R(-10.5, 20, 21, 14, mt["b"], rx=2.5, stroke=LINE, sw=1.5) + R(-10.5, 20, 21, 4, mt["h"], rx=2, op=.6),
         R(-12, 104, 24, 5, mt["s"], rx=2, stroke=LINE, sw=1.2),
         P("M -24,54 Q 0,48 24,54 M -28,74 Q 0,80 28,74", stroke=mt["s"], sw=1.6, op=.8)]
    return G("".join(g), x, y, s)


def _boots(J, L, kind, col, s=1.15, **kw):
    o = []
    for side in (-1, 1):
        gy = 965 + (J["H"] * .025 if side != J["weight"] else 0)
        o.append(shoe(J["ankle"][side][0] + side * 2, gy - 36 * s, side, kind, col, s, L, **kw))
    return "".join(o)


def _set_in(T, side, content):
    """Clip a sleeve below the torso's shoulder line (acromion -> deltoid), so a set-in sleeve continues
    the shoulder instead of puffing above it."""
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    dv = vsub(D, A)
    A2, D2 = vsub(A, vmul(dv, 3)), vadd(D, vmul(dv, 3))
    region = f"M {A2[0]:.1f},{A2[1]:.1f} L {D2[0]:.1f},{D2[1]:.1f} L {D2[0]:.1f},{D2[1] + 1400:.1f} L {A2[0]:.1f},{A2[1] + 1400:.1f} Z"
    return clip_to(region, content)


def _drop_shoulder(T, side, content):
    """Hide a sleeve where it overlaps the torso above the armpit, so the torso's own rounded shoulder
    makes the silhouette (hoodies, sweaters: dropped shoulder seam, no step)."""
    pts = T["right"] if side > 0 else T["left"]
    ay = pts[4][1] + 6
    mid, cid = uid("ds"), uid("dsc")
    return (f'<defs><clipPath id="{cid}"><rect x="-400" y="-400" width="800" height="{ay + 400:.0f}"/></clipPath>'
            f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="4000" height="4000">'
            f'<rect x="-2000" y="-2000" width="4000" height="4000" fill="#fff"/><g clip-path="url(#{cid})">{shape(T["d"], ' fill="#000"')}</g>'
            f'</mask></defs><g mask="url(#{mid})">{content}</g>')


def _armhole(T, J, side, col, w=1.3, op=.8):
    pts = T["right"] if side > 0 else T["left"]
    sh = J["sh"][side]
    return tline([pts[2], (sh[0] - side * 3, sh[1] + 20), vadd(pts[4], (side * 4, -4))], w, col, "tail", op=op)


def _sleeve_layer(S, t, L, side, el, seed, extra=""):
    """Filled, shaded sleeve with elbow folds."""
    g = [P(S["d"], t["b"], stroke=LINE, sw=2.1),
         clip_to(S["d"], crescent(S["d"], (9, 2), t["s"], .92)
                 + fold_fan(vadd(el, (-side * 7, -6)), -90 + side * 55, 3, 24, 34, t["o"], 2.2, seed=seed, op=.8)
                 + fold(S["axis"](1.15), S["axis"](1.45), 2.2, t["s"], .1, .7)
                 + fold(vadd(S["axis"](.35), (-side * 6, 0)), vadd(S["axis"](.8), (-side * 5, 0)), 2.0, t["s"], -.05, .5)
                 + extra)]
    return "".join(g)


def _fig_lanternhall(J, X, L, sk):
    H = J["H"]
    ct = cloth_tones(COAT, L, .22)
    pipe = tint(COAT_PIPE, L)
    tt = cloth_tones(TROUSER, L, .2)
    o = []
    hem_y = J["crotch"][1] + H * .72
    T = torso_shape(J, ease=8, hem_y=hem_y, hem_flare=12, k=.95, waist_k=.94)
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    # coat back panel / lining seen through the front split
    back = spline([(cx_h - 40, 450), (cx_h + 40, 454), (cx_h + 52, hem_y - 4), (cx_h - 50, hem_y - 8)], closed=True)
    o.append(P(back, mix(ct["o"], "#000000", .25), stroke=LINE, sw=1.6))
    # legs + boots
    o.append(_boots(J, L, "boot", BOOT, 1.3, height=16))
    legs = []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, ease=5, hem=19)
        legs.append(TL["d"])
        kn, an = J["knee"][side], J["ankle"][side]
        o.append(P(TL["d"], tt["b"], stroke=LINE, sw=2) + clip_to(TL["d"], crescent(TL["d"], (10, 0), tt["s"], .9)
                 + fold(vadd(kn, (-side * 10, -16)), vadd(kn, (side * 6, 6)), 2.2, tt["o"], .1, .7)
                 + fold(vadd(kn, (side * 8, -4)), vadd(kn, (-side * 2, 22)), 1.8, tt["o"], -.1, .55)
                 + fold(vadd(an, (-14, -34)), vadd(an, (8, -22)), 2.2, tt["o"], .15, .7)
                 + fold(vadd(an, (12, -14)), vadd(an, (-6, -4)), 2.0, tt["o"], -.15, .6)
                 + tline([vadd(TL["axis"](.15), (side * 2, 0)), vadd(TL["axis"](1.92), (side * 3, 0))], 1.0, tt["s"], op=.55)))
    o.append(_limb_rim(legs, L, half=J["hip"][1][0]))
    # coat front, split below the waist
    split = spline([(cx_w + 1, 404), (cx_h - 4, 470), (cx_h - 34, hem_y + 30), (cx_h + 38, hem_y + 30), (cx_h + 6, 470)], closed=True, corners=(0, 2, 3))
    skirt_folds = "".join(fold((x0, 412), (x1, hem_y + 4), 3.4, ct["s"], bd, .75) for x0, x1, bd in
                          ((J["waist"][-1][0] + 14, J["pelvis"][-1][0] - 14, .03), (cx_w - 22, cx_h - 50, -.02),
                           (cx_w + 24, cx_h + 56, .02), (J["waist"][1][0] - 10, J["pelvis"][1][0] + 12, -.03)))
    body = (P(T["d"], ct["b"]) + crescent(T["d"], (24, 4), ct["s"], .95) + soft_light(T["d"], L, (-140, 190, 280, 300), .12, .25, .1, .6)
            + skirt_folds
            + fold((J["sh"][-1][0] + 16, 262), (J["sh"][-1][0] + 34, 300), 2.4, ct["s"], .12, .6)
            + fold((J["sh"][1][0] - 14, 258), (J["sh"][1][0] - 30, 298), 2.4, ct["o"], -.12, .6)
            + fold((cx_w - 30, 372), (cx_w - 6, 396), 2.4, ct["s"], .1, .6) + fold((cx_w + 34, 370), (cx_w + 10, 396), 2.4, ct["o"], -.1, .6))
    o.append(mask_to([T["d"]], [split], P(T["d"], "none", stroke=LINE, sw=4.4)))
    o.append(mask_to([T["d"]], [split], body))
    o.append(mask_to([T["d"]], [split], P(T["d"], "none", stroke=LINE, sw=2.2)) + P(split, "none", stroke=LINE, sw=2.2) if False else
             mask_to([T["d"]], [split], P(T["d"], "none", stroke=LINE, sw=2.2) + P(split, "none", stroke=LINE, sw=4.4)))
    # seams, closure, waist piping, pockets, hem piping
    cl = [(J["pit"][0], 200), (cx_w + 1, 300), (cx_w + 1, 404)]
    g = [tline(cl, 1.8, LINE, "even") + tline([(x + 2.4, y) for x, y in cl], 1.2, pipe, "even", op=.7)]
    for s_ in (-1, 1):
        sh, wa = J["sh"][s_], J["waist"][s_]
        g.append(tline([(sh[0] - s_ * 34, sh[1] - 8), (sh[0] - s_ * 40, 300), (wa[0] - s_ * 14, 398)], 1.2, pipe, op=.7))
    waist = [(J["waist"][-1][0] - 9, 398), (cx_w, 406), (J["waist"][1][0] + 9, 402)]
    g.append(tline(waist, 6, ct["o"], "even", op=.9) + tline([(x, y - 3.4) for x, y in waist], 1.3, pipe, "even", op=.85) + tline([(x, y + 3) for x, y in waist], 1.4, LINE, "even", op=.9))
    x0r = J["hip"][1][0] + 4
    pr = [(x0r + 22, 430), (x0r - 14, 448)]
    g.append(tline([vadd(p, (0, 2)) for p in pr], 5, ct["o"], "even") + tline(pr, 2.2, LINE, "even") + tline([vadd(p, (0, 5)) for p in pr], 1.1, pipe, "even", op=.7))
    for hp in ([(J["pelvis"][-1][0] - 16, hem_y - 12), (cx_h - 32, hem_y - 7)], [(cx_h + 36, hem_y - 7), (J["pelvis"][1][0] + 18, hem_y - 10)]):
        g.append(tline(hp, 1.3, pipe, "even", op=.8))
    o.append(mask_to([T["d"]], [split], "".join(g)))
    for y in (226, 264, 302, 340, 378):
        o.append(_lantern_button(cx_w + (J["pit"][0] - cx_w) * (404 - y) / 204 + .5, y, .82, L))
    o.append(mask_to([T["d"]], [split], rim_light([T["d"]], L, op=.9, up=.15)))
    # arms: viewer-left in the coat pocket, viewer-right holding a bread roll
    arms = [(-1, (-122, 380), (-110, 490)), (1, (124, 372), (106, 452))]
    for side, el, wr in arms:
        S = sleeve(J["sh"][side], el, wr, side, k=.85, ease=3.5, cuff=12.5)
        c0, c1 = S["axis"](1.84), S["axis"](2.0)
        cn = vmul(vperp(vnorm(vsub(c1, c0))), 14)
        extra = tline([vadd(c0, cn), vsub(c0, cn)], 1.4, pipe, "even", op=.9)
        lay = _sleeve_layer(S, ct, L, side, el, 20 + side, extra)
        lay += rim_light([S["d"]], L, op=.9, up=.15, half=J["pit"][0]) if side > 0 else ""
        o.append(_set_in(T, side, lay))
        o.append(_armhole(T, J, side, LINE))
    o.append(null_patch(J["sh"][1][0] + 9, 266, .6, -8, L))
    # viewer-left: relaxed gloved hand; viewer-right: the bread roll (one bite gone)
    side, el, wr = arms[0]
    o.append(hand(wr[0], wr[1], "relaxed", -1, .94, _ang(el, wr) - 5, GLOVE, L=L, glove=True))
    side, el, wr = arms[1]
    ang = _ang(el, wr) + 6
    o.append(hand(wr[0], wr[1], "hold", 1, .96, ang, GLOVE, L=L, glove=True, prop_under=_bread(3, 61, 1.15, -ang - 4, L, bite=True)))
    return "".join(o)


def _crumb(x, y, s=.8, mood="curious"):
    """Crumb (the series mascot, drawn by beasts.crumb) perched at (x, y) = its feet."""
    from beasts import crumb
    return G(crumb(1, mood=mood), x, y, s)


def _rope_belt(J, L, y, seed=3):
    """Knotted rope belt around the waist with two frayed hanging ends."""
    rope = tint(ROPE, L, .5)
    xl, xr = J["waist"][-1][0] - 12, J["waist"][1][0] + 12
    cx = (xl + xr) / 2
    band = [(xl, y - 3), (cx - 30, y + 3), (cx, y + 5), (cx + 30, y + 3), (xr, y - 1)]
    k = (cx - 24, y + 4)
    o = [cord(band, rope, 5.2), cord([(x, y + 4.5) for x, y in band], rope, 3.6)]
    o.append(cord([k, (k[0] - 6, k[1] + 40), (k[0] - 2, k[1] + 82)], rope, 4.2))
    o.append(cord([vadd(k, (5, 0)), (k[0] + 9, k[1] + 34), (k[0] + 14, k[1] + 62)], rope, 4.0))
    for tip in ((k[0] - 2, k[1] + 82), (k[0] + 14, k[1] + 62)):
        o.append("".join(tline([tip, vadd(tip, (dx, 9 + abs(dx)))], 1.2, rope, "tail") for dx in (-3, 0, 3)))
    o.append(E(k[0], k[1], 9, 7, rope, stroke=LINE, sw=1.6) + P(f"M {k[0] - 6},{k[1] - 3} Q {k[0]},{k[1] + 5} {k[0] + 7},{k[1] - 2}", stroke=dark(rope, .4), sw=1.4))
    return "".join(o)


def _fig_tunic(J, X, L, sk):
    H = J["H"]
    tt = cloth_tones(TUNIC, L, .18)
    pt = cloth_tones(EX_PANTS, L, .18)
    glowc = X.get("glow") or UNDERTOW
    o = []
    # bare legs (calves show below the torn trousers), wrapped muddy feet
    legs = []
    for side in (-1, 1):
        Lg = leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, 1.0)
        legs.append(Lg)
        o.append(P(Lg["d"], sk["b"], stroke=LINE, sw=2) + clip_to(Lg["d"], crescent(Lg["d"], (8, 0), sk["s"], .9)
                 + E(Lg["calf"][0] - side * 4, Lg["calf"][1] - 6, 9, 26, sk["h"], op=.35, flt="blur2")
                 + P(spline([vadd(Lg["axis"](1.62), (-30, 0)), vadd(Lg["axis"](1.74), (0, 8)), vadd(Lg["axis"](1.62), (30, -6)),
                             vadd(Lg["axis"](2), (40, 20)), vadd(Lg["axis"](2), (-40, 20))], closed=True), MUD, op=.5)
                 + tline([vadd(Lg["axis"](1.62), (-6, 0)), vadd(Lg["axis"](1.9), (-4, 0))], 1.2, dark(MUD, .3), op=.6)))
        if X.get("cracks"):
            c = Lg["axis"](1.62)
            o.append(clip_to(Lg["d"], glow_cracks(c[0], c[1], 11, 40 + side, glowc, 2, base=1.5, spread=2.6, op=.9)))
    o.append(_boots(J, L, "wrapped", WRAP, 1.3, skin=CFG["tunic"]["skin"], wrap=WRAP, mud=True))
    # torn trousers to mid-calf
    pants = []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, ease=8, hem=24, end=1.2)
        d = ragged_limb(TL, 4, 10, seed=5 + side)
        pants.append(d)
        kn = J["knee"][side]
        o.append(P(d, pt["b"], stroke=LINE, sw=2) + clip_to(d, crescent(d, (10, 0), pt["s"], .9)
                 + fold(vadd(kn, (-side * 12, -20)), vadd(kn, (side * 8, 4)), 2.4, pt["o"], .12, .7)
                 + fold(vadd(kn, (side * 10, -6)), vadd(kn, (-side * 4, 22)), 2.0, pt["o"], -.1, .55)
                 + fold(vadd(TL["axis"](1.25), (-14, 0)), vadd(TL["axis"](1.4), (10, 4)), 2.2, pt["o"], .1, .6)
                 + E(kn[0] + 4, kn[1] + 6, 14, 18, MUD, op=.22, flt="blur6")
                 + tline([vadd(TL["axis"](.3), (side * 4, 0)), vadd(TL["axis"](.9), (side * 2, 0))], 1.0, pt["s"], op=.5)))
    o.append(_limb_rim(pants, L, half=J["hip"][1][0]))
    # tunic: blouses over the rope belt, ragged hem
    hem_y = J["crotch"][1] + H * .62
    T = torso_shape(J, ease=10, hem_y=hem_y, hem_flare=20, k=.96, waist_k=1.04)
    rag = ragged_edge(T["right"][-1], T["left"][-1], 9, 15, seed=12)
    poly = T["right"][:-1] + rag + T["left"][::-1][1:]
    nr = len(T["right"]) - 1
    tun = spline(poly, closed=True, corners=(0,) + tuple(range(nr, nr + len(rag))) + (len(poly) - 1,))
    belt_y = J["waist"][1][1] + 6
    rnd = random.Random(8)
    det = [crescent(tun, (24, 3), tt["s"], .92), soft_light(tun, L, (-140, 190, 280, 300), .1, .25, .1, .6)]
    for i in range(6):  # gathers above / below the belt
        x = J["waist"][-1][0] + 8 + i * (J["waist"][1][0] - J["waist"][-1][0] - 16) / 5
        det.append(fold((x + rnd.uniform(-3, 3), belt_y - 30), (x + rnd.uniform(-4, 4), belt_y - 4), 2.4, tt["s"], rnd.uniform(-.1, .1), .7))
        det.append(fold((x + rnd.uniform(-3, 3), belt_y + 8), (x * 1.25 + rnd.uniform(-6, 6), hem_y - rnd.uniform(4, 30)), 3.0, tt["s"], rnd.uniform(-.06, .06), .6))
    det.append(fold((J["sh"][-1][0] + 18, 262), (J["sh"][-1][0] + 34, 302), 2.4, tt["s"], .12, .6))
    det.append(fold((J["sh"][1][0] - 16, 258), (J["sh"][1][0] - 30, 300), 2.4, tt["o"], -.12, .6))
    patch = spline([(-70, 300), (-38, 296), (-36, 330), (-68, 334)], closed=True, tension=.4)
    det.append(P(patch, tint(TUNIC_PATCH, L), stroke=LINE, sw=1.2) + seam([(-67, 303), (-41, 299.5), (-39, 327), (-65, 331), (-67, 303)], dark(tt["b"], .5), 1.1, "3 3"))
    for _ in range(14):
        x, y = rnd.uniform(-90, 90), rnd.uniform(240, hem_y - 20)
        det.append(tline([(x, y), (x + rnd.uniform(8, 14), y + rnd.uniform(-2, 2))], 1.0, tt["s"], op=.45))
    det.append(E(40, 470, 26, 16, MUD, op=.28, flt="blur6") + E(-60, 520, 20, 12, MUD, op=.25, flt="blur6") + E(20, hem_y - 14, 60, 12, MUD, op=.35, flt="blur6"))
    tear = [(52, 300), (58, 308), (54, 314), (62, 322)]
    det.append(tline(tear, 3, tt["o"]))
    for p_ in rag[1::2]:
        det.append(tline([p_, vadd(p_, (rnd.uniform(-3, 3), rnd.uniform(4, 9)))], .9, tt["s"], "tail"))
    o.append(outline(tun, 1.1) + P(tun, tt["b"]) + clip_to(tun, "".join(det)) + P(tun, stroke=LINE, sw=2.1))
    o.append(_rope_belt(J, L, belt_y))
    o.append(rim_light([tun], L, op=.9, up=.15))
    # arms: bare forearms with cracks; short ragged sleeves
    arms = [(-1, (-128, 378), (-110, 492), "relaxed"), (1, (124, 374), (114, 480), "hold")]
    for side, el, wr, pose in arms:
        A = arm(J["sh"][side], el, wr, side, 1.0)
        lay = [P(A["d"], sk["b"], stroke=LINE, sw=2) + clip_to(A["d"], crescent(A["d"], (7, 1), sk["s"], .9)
               + E(A["forearm"][0], A["forearm"][1] + 20, 12, 24, MUD, op=.3, flt="blur6")
               + tline([vadd(A["elbow"], (side * 8, -4)), vadd(A["elbow"], (side * 2, 6))], 1.2, sk["s"], op=.6))]
        if X.get("cracks"):
            f = A["axis"](1.45)
            lay.append(clip_to(A["d"], glow_cracks(f[0], f[1], 13, 20 + side, glowc, 3, base=1.2, spread=3.4, op=.95)))
        S = sleeve(J["sh"][side], el, wr, side, k=.9, ease=6, end=.8)
        sd = ragged_limb(S, 3, 9, seed=9 + side)
        lay.append(P(sd, tt["b"], stroke=LINE, sw=2) + clip_to(sd, crescent(sd, (9, 2), tt["s"], .92)
                   + fold(vadd(S["axis"](.2), (side * 2, 0)), vadd(S["axis"](.7), (-side * 4, 0)), 2.2, tt["s"], .1, .6)))
        lay.append(rim_light([A["d"], sd], L, op=.9, up=.15, half=J["pit"][0]) if side > 0 else "")
        o.append(_set_in(T, side, "".join(lay)))
        o.append(_armhole(T, J, side, LINE, 1.1, .6))
        ang = _ang(el, wr)
        if pose == "hold":
            gx, gy = hand_grip(wr[0], wr[1], 1, .88, ang + 4)
            o.append(_bottle_lantern(gx, gy - 4, .86, L, X.get("glow") or UNDERTOW_HI))
            loop = cord([(-6, 52), (0, 60), (6, 52)], tint(ROPE, L, .5), 2.2)
            o.append(hand(wr[0], wr[1], "hold", 1, .88, ang + 4, CFG["tunic"]["skin"], sk=sk, L=L, prop_under=loop))
        else:
            o.append(hand(wr[0], wr[1], "relaxed", -1, .88, ang - 4, CFG["tunic"]["skin"], sk=sk, L=L))
    return "".join(o)


def _can(gx, gy, s=1.0, rot=0.0, L=None):
    """Energy-drink can (no text or logo): lime body, black band with a jagged stripe; centre (gx, gy)."""
    L = L or LIT_DEFAULTS
    body = tint("#9fe04e", L, .4)
    band = tint("#1d1f26", L, .3)
    d = "M-12,-22L12,-22L13,-18L13,20L12,23L-12,23L-13,20L-13,-18Z"
    g = [P(d, body, stroke=LINE, sw=1.6),
         clip_to(d, R(-14, -8, 28, 18, band) + P("M-14,2L-6,-4L0,3L7,-5L14,0L14,4L7,-1L0,7L-6,0L-14,6Z", body, op=.9)
                 + R(5, -24, 9, 50, dark(body, .35), op=.45) + R(-9, -24, 4, 50, "#ffffff", op=.35)),
         E(0, -22, 12, 3, light(body, .25), stroke=LINE, sw=1.2) + E(1, -22.5, 4, 1.3, dark(body, .4))]
    return G("".join(g), gx, gy, s, rot=rot)


def _fig_earth(J, X, L, sk):
    H = J["H"]
    ht = cloth_tones(HOODIE, L, .2)
    jt = cloth_tones(JEANS, L, .25)
    stitch = tint("#b8915a", L, .4)
    o = []
    o.append(_boots(J, L, "sneaker", SNEAKER, 1.3, sole="#d9d6cf", accent=tint("#7d8799", L, .3)))
    legs = []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, ease=3.5, hem=18.5)
        legs.append(TL["d"])
        kn, an = J["knee"][side], J["ankle"][side]
        o.append(P(TL["d"], jt["b"], stroke=LINE, sw=2) + clip_to(TL["d"], crescent(TL["d"], (10, 0), jt["s"], .9)
                 + E(TL["axis"](.55)[0] - 4, TL["axis"](.55)[1], 13, 46, light(jt["b"], .22), op=.5, flt="blur6")
                 + E(kn[0] - 2, kn[1] + 4, 10, 16, light(jt["b"], .18), op=.45, flt="blur6")
                 + fold(vadd(kn, (-side * 12, -18)), vadd(kn, (side * 8, 4)), 2.2, jt["o"], .12, .7)
                 + fold(vadd(kn, (side * 9, -4)), vadd(kn, (-side * 3, 20)), 1.8, jt["o"], -.1, .5)
                 + zfolds(vadd(an, (0, -40)), vadd(an, (0, -2)), 3, 15, jt["o"], 2.2, seed=6 + side, op=.75)
                 + seam([vadd(TL["axis"](.1), (side * 30, 0)), vadd(TL["axis"](1.0), (side * 21, 0)), vadd(TL["axis"](1.95), (side * 17, 0))], stitch, 1.0, "3 2.4", .7)))
    o.append(_limb_rim(legs, L, half=J["hip"][1][0]))
    # hoodie body + ribbed hem band
    hem_y = J["crotch"][1] + H * .04
    band_top = hem_y - 17
    T = torso_shape(J, ease=12, hem_y=band_top + 3, hem_flare=6, k=.98, waist_k=1.12)
    bl, br = T["left"][-1], T["right"][-1]
    band = spline([vadd(bl, (4, -3)), vadd(br, (-4, -3)), (br[0] - 7, hem_y), (bl[0] + 7, hem_y + 2)], closed=True, tension=.3)
    det = [crescent(T["d"], (24, 4), ht["s"], .92), soft_light(T["d"], L, (-150, 190, 300, 320), .14, .25, .1, .6),
           fold((J["sh"][-1][0] + 16, 262), (J["sh"][-1][0] + 36, 310), 2.6, ht["s"], .12, .65),
           fold((J["sh"][1][0] - 14, 258), (J["sh"][1][0] - 32, 306), 2.6, ht["o"], -.12, .65),
           fold((J["waist"][-1][0] + 6, band_top - 30), (J["waist"][-1][0] + 22, band_top - 2), 2.8, ht["s"], .1, .7),
           fold((J["waist"][1][0] - 6, band_top - 34), (J["waist"][1][0] - 24, band_top - 2), 2.8, ht["o"], -.1, .7),
           fold((-30, 360), (-46, 410), 2.2, ht["s"], .08, .45), fold((36, 356), (52, 404), 2.2, ht["o"], -.08, .5)]
    o.append(outline(T["d"], 1.1) + P(T["d"], ht["b"]) + clip_to(T["d"], "".join(det)) + P(T["d"], stroke=LINE, sw=2.1))
    o.append(P(band, mix(ht["b"], ht["s"], .3), stroke=LINE, sw=1.8) + clip_to(band, crescent(band, (14, 3), ht["s"], .9)
             + "".join(tline([(x, band_top - 2), (x + 1, hem_y + 4)], 1.0, ht["o"], "even", op=.45) for x in range(int(bl[0]) + 10, int(br[0]) - 4, 7))))
    o.append(rim_light([T["d"], band], L, op=.9, up=.15))
    # arms
    cx = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    arms = [(-1, (-120, 392), (-48, 452)), (1, (122, 382), (104, 470))]
    sl = {}
    for side, el, wr in arms:
        S = sleeve(J["sh"][side], el, wr, side, k=.82, ease=5.5, cuff=12.5, end=1.88)
        sl[side] = S
        c0 = S["axis"](1.88)
        tn = vnorm(vsub(S["axis"](1.88), S["axis"](1.7)))
        cuff = spline([vadd(c0, vmul(vperp(tn), 17)), vadd(vadd(c0, vmul(vperp(tn), 14)), vmul(tn, 16)),
                       vadd(vsub(c0, vmul(vperp(tn), 14)), vmul(tn, 16)), vsub(c0, vmul(vperp(tn), 17))], closed=True, tension=.3)
        extra = zfolds(S["axis"](1.3), S["axis"](1.8), 3, 13, ht["o"], 2.2, seed=40 + side, op=.75)
        lay = _sleeve_layer(S, ht, L, side, el, 50 + side, extra)
        lay += P(cuff, mix(ht["b"], ht["s"], .25), stroke=LINE, sw=1.7) + clip_to(cuff, crescent(cuff, (6, 2), ht["s"], .9)
                + "".join(tline([lerp(vadd(c0, vmul(vperp(tn), 16 - 4.5 * i)), c0, 0), vadd(vadd(c0, vmul(vperp(tn), 13 - 3.6 * i)), vmul(tn, 15))], .9, ht["o"], "even", op=.5) for i in range(8)))
        lay += rim_light([S["d"], cuff], L, op=.9, up=.15, half=J["pit"][0]) if side > 0 else ""
        o.append(_drop_shoulder(T, side, _set_in(T, side, lay)))
        o.append(_armhole(T, J, side, LINE, 1.1, .45))
        if side > 0:
            wr2 = vadd(c0, vmul(tn, 12))
            ang = _ang(el, wr) + 4
            o.append(hand(wr2[0], wr2[1], "hold", 1, .96, ang, CFG["earth"]["skin"], sk=sk, L=L, prop_under=_can(3, 50, 1.25, -ang, L)))
    # kangaroo pocket over the viewer-left forearm (the hand is inside it)
    pk = spline([(cx - 44, 420), (cx + 46, 418), (cx + 72, 486), (cx + 70, band_top - 3), (cx - 70, band_top - 1), (cx - 72, 488)], closed=True,
                corners=(0, 1, 3, 4), tension=.6)
    o.append(P(pk, ht["b"], stroke=LINE, sw=1.9) + clip_to(pk, crescent(pk, (16, 4), ht["s"], .85)
             + E(cx - 46, 466, 24, 16, ht["s"], op=.55, flt="blur2")
             + seam([(cx - 40, 425), (cx + 42, 423)], ht["o"], 1, "3 2.4", .7)
             + fold((cx - 50, 470), (cx - 20, 476), 2.6, ht["o"], .15, .6) + fold((cx - 48, 488), (cx - 16, 484), 2.2, ht["o"], -.1, .5)))
    for s_ in (-1, 1):
        a_, b_ = (cx + s_ * 45, 419), (cx + s_ * 72, 487)
        o.append(tline([a_, b_], 4.6, ht["o"], "even", op=.8) + tline([vadd(a_, (s_ * -3, 2)), vadd(b_, (s_ * -3, 1))], 1.2, ht["h"], "even", op=.5))
    o.append(rim_light([pk], L, op=.5, up=.15, half=cx + 30))
    return "".join(o)


@svg_scope
def figure(variant="lanternhall", expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965), 7.5-head contrapposto, weight on the viewer-left leg."""
    v = _v(variant)
    X = _expr(v, expr)
    L = norm_lit(lit, rim)
    J = contrapposto(heads=7.5 if v != "earth" else 7.7, weight=-1, tilt=5 if v != "earth" else 6.5)
    if v == "earth":  # relaxed slouch: head and shoulders settle a little, shoulders round forward
        J["head"] = (J["head"][0] + 2, J["head"][1] + 6)
        J["pit"] = (J["pit"][0], J["pit"][1] + 5)
        J["sh"] = {s_: (J["pit"][0] + (x - J["pit"][0]) * .95, y + 7) for s_, (x, y) in J["sh"].items()}
    Hp = _head_parts(v, X, L, body=False)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"]), _hf(J, Hp["neck"])]
    o.append({"lanternhall": _fig_lanternhall, "tunic": _fig_tunic, "earth": _fig_earth}[v](J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    if v == "lanternhall":
        sh = J["sh"][1]
        o.append(_crumb(sh[0] - 22, sh[1] - 13, .78, "curious"))
    return "".join(o), 1.0


# ------------------------------------------------------------------ chibi
CHIBI_MOODS = {"default": dict(eyes="half", mouth="flat"), "happy": dict(eyes="closed", mouth="cat"),
               "dead": dict(eyes="dead", mouth="flat", hl=False), "shock": dict(eyes="wide", mouth="o")}


def _chibi_hair_wren(front):
    """Chibi Wren hair: a fluffy black dome, spiky fringe with gaps for the big eyes, the white streak at
    his left temple (viewer right) and the cowlick."""
    def draw(H):
        L = H["L"]
        hr = hair_tones(WREN_HAIR, L, WREN_HAIR_HI)
        if not front:
            dome = spline([(-50, -96), (-56, -140), (-44, -178), (0, -194), (44, -178), (56, -140), (50, -96), (30, -110), (-30, -110)], closed=True)
            nape = [_cl((-44, -120), (-54, -86), 18, .1), _cl((44, -120), (55, -88), 18, .1)]
            return outline([dome] + [c.d for c in nape], 1.9) + P(dome, hr["o"]) + hair_layer(nape, hr["s"], 1.2, 0, shadow=hr["o"], full=True)
        top = [_cl((-4, -182), (-26, -206), 20, .2, -.14), _cl((8, -184), (28, -204), 16, -.22, .24),
               _cl((-30, -170), (-62, -150), 22, .18), _cl((32, -170), (63, -148), 22, .18)]
        bangs = [_cl((-34, -178), (-52, -116), 34, .12), _cl((32, -178), (50, -116), 32, .12),
                 _cl((-18, -186), (-36, -130), 32, .08, -.1), _cl((14, -186), (32, -130), 30, .06, -.12),
                 _cl((-6, -188), (-14, -128), 28, .04, .1), _cl((6, -188), (5, -121), 20, -.03, .12)]
        streak = [_cl((36, -170), (54, -112), 18, .08, -.06)]
        ahoge = [_cl((2, -190), (-6, -222), 7, -.34, .64)]
        mass = spline([(-52, -128), (-54, -158), (-40, -184), (0, -196), (40, -184), (54, -158), (52, -128), (30, -150), (-30, -150)], closed=True)
        allc = top + bangs + streak + ahoge
        o = [outline([mass] + [c.d for c in allc], 1.7), P(mass, hr["b"])]
        o.append(hair_layer(top + ahoge, hr["b"], 1.3, 0, shadow=hr["s"], edge=(3, 4), full=True))
        o.append(hair_layer(bangs, hr["b"], 1.3, 0, shadow=hr["s"], edge=(3.5, 4), full=True))
        o.append(hair_layer(streak, tint(STREAK, L, .6), 1.3, 0, shadow=tint(STREAK_SH, L, .5), edge=(3, 4), full=True))
        o.append(clip_to([mass] + [c.d for c in top + bangs], tline([(-38, -170), (-14, -181), (14, -181), (38, -170)], 4.5, hr["ring"], op=.28)
                         + "".join(tline([(x - 4, -174), (x + 4, -178)], 2.2, hr["ring"], op=.6) for x in (-28, -10, 8, 26))))
        o.append(rim_light([mass] + [c.d for c in allc], L, op=.8, half=10))
        return "".join(o)
    return draw


def _chibi_hair_jonah(front, headset=True):
    def draw(H):
        L = H["L"]
        hr = hair_tones(JONAH_HAIR, L, JONAH_HAIR_HI)
        if not front:
            dome = spline([(-48, -108), (-54, -146), (-42, -180), (0, -192), (42, -180), (54, -146), (48, -108), (0, -124)], closed=True)
            return outline([dome], 1.9) + P(dome, hr["o"])
        top = [_cl((0, -184), (-22, -202), 18, .2, -.12), _cl((10, -184), (30, -200), 15, -.2, .2), _cl((-28, -172), (-58, -150), 20, .16),
               _cl((30, -172), (59, -152), 20, .16)]
        bangs = [_cl((-24, -178), (-50, -124), 30, .1), _cl((6, -188), (-38, -132), 36, -.1, .06), _cl((12, -188), (-16, -128), 30, -.05, .1),
                 _cl((18, -186), (8, -128), 26, .03, .1), _cl((24, -182), (48, -126), 30, .1)]
        mass = spline([(-50, -132), (-52, -160), (-40, -184), (0, -194), (40, -184), (52, -160), (50, -132), (30, -152), (-30, -152)], closed=True)
        o = [outline([mass] + [c.d for c in top + bangs], 1.7), P(mass, hr["b"]), hair_layer(top, hr["b"], 1.3, 0, shadow=hr["s"], full=True),
             hair_layer(bangs, hr["b"], 1.3, 0, shadow=hr["s"], edge=(3.5, 4), full=True),
             clip_to([mass] + [c.d for c in top + bangs], tline([(-38, -172), (0, -184), (38, -172)], 4.5, hr["ring"], op=.28))]
        if headset:
            t = cloth_tones(SET, L, .35)
            o.append(P("M -50,-140 C -52,-196 52,-196 50,-140", stroke=LINE, sw=9) + P("M -50,-140 C -52,-196 52,-196 50,-140", stroke=t["b"], sw=5.6))
            for s_ in (-1, 1):
                o.append(E(s_ * 50, -124, 11, 16, t["b"], stroke=LINE, sw=2.4) + E(s_ * 50, -124, 6, 10, mix(t["b"], "#3a3a46", .5)))
                o.append(P(f"M {s_ * 46},-136 Q {s_ * 52},-128 {s_ * 47},-114", stroke=tint(LED, L, .2), sw=2, flt="glow"))
            o.append(P("M -50,-112 Q -42,-96 -22,-94", stroke=LINE, sw=3.4) + C(-21, -94, 3, t["b"], stroke=LINE, sw=1.4))
        o.append(rim_light([mass] + [c.d for c in top + bangs], L, op=.8, half=10))
        return "".join(o)
    return draw


def _chibi_controller(L):
    t = cloth_tones("#2a2c36", L, .3)
    d = "M -24,-64 C -14,-70 14,-70 24,-64 C 32,-58 34,-44 28,-40 C 22,-37 18,-44 14,-48 L -14,-48 C -18,-44 -22,-37 -28,-40 C -34,-44 -32,-58 -24,-64 Z"
    return (P(d, t["b"], stroke=LINE, sw=2.4) + R(-19, -61, 3, 9, LINE) + R(-22, -58, 9, 3, LINE)
            + C(15, -60, 2, "#e2544a") + C(19, -56, 2, "#4ab0e2") + C(11, -56, 2, "#62d27a") + C(15, -52, 2, "#e2c84a")
            + P("M -22,-66 C -10,-70 10,-70 22,-66", stroke=tint(LED, L, .2), sw=1.4, op=.7, flt="glow"))


@svg_scope
def chibi(variant="lanternhall", mood="default"):
    """Chibi frame (feet at (0,0), ~200 tall). lanternhall: hugging a bread roll with Crumb on his head;
    tunic: the same boy in the exile tunic with his bottle-lantern; earth: Jonah, headset on, controller."""
    v = _v(variant)
    M = dict(CHIBI_MOODS.get(mood, CHIBI_MOODS["default"]))
    L = norm_lit()
    if v == "earth":
        if mood == "default":
            M = dict(eyes="half", mouth="flat")
        return chibi_body(JONAH_SKIN, dict(top=HOODIE, bottom=JEANS, shoes=SNEAKER, trim=None), iris=JONAH_IRIS, pose="hug",
                          hair_back=_chibi_hair_jonah(False), hair_front=_chibi_hair_jonah(True),
                          extra=lambda H: (cord([(-8, -86), (-9, -66)], "#e6e4e0", 1.8) + cord([(8, -86), (9, -68)], "#e6e4e0", 1.8)),
                          prop_back=_chibi_controller(L), **M)
    if v == "tunic":
        lantern = G(_bottle_lantern(0, 0, .42, L), 36, -48)
        return chibi_body(WREN_SKIN, dict(top=TUNIC, bottom=EX_PANTS, shoes=WRAP, trim=None), iris=WREN_IRIS, pose="stand",
                          hair_back=_chibi_hair_wren(False), hair_front=_chibi_hair_wren(True),
                          extra=lambda H: cord([(-29, -46), (0, -42), (29, -46)], tint(ROPE, L, .5), 3) + _iron_tag(0, -66, .6, -4, L, detail=False),
                          prop=lantern, **M)
    bread = _bread(0, -60, 1.0, -6, L, bite=True)
    return chibi_body(WREN_SKIN, dict(top=COAT, bottom=TROUSER, shoes=BOOT, hands=GLOVE, trim=tint(BRASS, L, .4)), iris=WREN_IRIS, pose="hug",
                      hair_back=_chibi_hair_wren(False), hair_front=_chibi_hair_wren(True),
                      extra=lambda H: P("M -20,-92 L 20,-92 L 22,-80 Q 0,-76 -22,-80 Z", tint(COAT, L), stroke=LINE, sw=1.8)
                      + "".join(_lantern_button(0, y, .55, L) for y in (-74, -60, -46)),
                      prop_back=bread, prop=_crumb(-14, -186, .56, "sleepy" if mood == "default" else "happy"), **M)
