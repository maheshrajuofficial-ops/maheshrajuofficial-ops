"""Wren Calloway (16) / Jonah Reed (24): the protagonist. Reference character for cast v2.

Variants
  lanternhall - academy look: charcoal-navy high-collar coat, brass lantern buttons, Null patch, bread
  tunic       - exile look (Ch 1): tattered gray tunic, rope belt, iron tag, wrapped muddy feet, bottle-lantern
  earth       - Jonah Reed at 24: short black hair, tired brown eyes, gray hoodie, headset, jeans, sneakers
"""
import math, random
from art import *
from cast.kit import *

READY = False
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
    "earth": dict(face="adult_m", skin=JONAH_SKIN, hair="jonah", iris=JONAH_IRIS, eye="tired", build="m"),
}


SCM = {"lanternhall": 14, "tunic": 14, "earth": 10}
FACE_OVER = {"lanternhall": dict(jaw=.95, length=.97), "tunic": dict(jaw=.95, length=.97), "earth": dict()}
EYE_OVER = {"lanternhall": dict(w=29, hu=10.4, hl=5.6, r=10.6, lid=.24, lash=4.0, flick=5.6),
             "tunic": dict(w=29, hu=10.4, hl=5.6, r=10.6, lid=.24, lash=4.0, flick=5.6),
             "earth": dict(w=28.5, hu=10, hl=5.6, r=10.2, lid=.3, lash=3.3, flick=4.4)}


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
                  _cl((0, -103), (-10, -126), 3.4, -.25, .5, wet=W)]
    H["flow"] = (2, -108)
    return H


def _jonah_hair(wet=False):
    """Short, slightly messy black hair swept from a part at his left (viewer right); ears visible."""
    W = wet
    H = {}
    H["dome"] = spline([(-50, 0), (-55, -24), (-56, -52), (-47, -80), (-25, -96), (0, -100), (27, -96), (49, -80),
                        (57, -52), (56, -24), (51, 0), (30, -14), (0, -20), (-30, -14)], closed=True)
    H["nape"] = [_cl((-44, -30), (-50, 10), 16, .05, wet=W), _cl((44, -30), (51, 8), 16, .05, wet=W)]
    H["front"] = spline([(-53, -38), (-56, -60), (-46, -84), (-24, -98), (4, -102), (30, -97), (49, -84), (57, -60),
                         (54, -38), (40, -58), (0, -64), (-40, -58)], closed=True)
    H["top"] = [_cl((10, -92), (-16, -110), 18, .2, -.12, wet=W), _cl((16, -92), (36, -110), 14, -.18, .2, wet=W),
                _cl((-6, -88), (-46, -96), 20, .2, -.04, wet=W), _cl((-26, -80), (-62, -62), 18, .16, .03, wet=W),
                _cl((30, -82), (62, -66), 18, .16, .03, wet=W)]
    # bangs swept to the viewer's left from the part
    H["bangs"] = [
        _cl((14, -90), (-55, -40), 40, -.16, .06, wet=W),
        _cl((18, -90), (-36, -26), 30, -.14, .1, wet=W),
        _cl((22, -88), (-16, -22), 26, -.1, .12, wet=W),
        _cl((26, -86), (4, -24), 20, -.06, .14, wet=W),
        _cl((30, -84), (56, -40), 26, .1, .02, wet=W),
        _cl((28, -84), (24, -30), 13, .04, .1, wet=W),
    ]
    H["side"] = [_cl((-44, -66), (-53, -8), 14, .05, -.04, wet=W), _cl((48, -64), (55, -10), 13, .05, -.04, wet=W)]
    H["streak"] = []
    H["loose"] = [_cl((6, -80), (-6, -18), 3.2, -.1, .1, wet=W)]
    H["flow"] = (20, -100)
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
    ring = angel_ring(0, -30, 50, 42, 208, 332, 24, 16, 3.2, mix(hr["b"], hr["ring"], .5), flow=Hh["flow"], seed=11, op=.75, jag=.75)
    ring += angel_ring(-12, -30, 40, 40, 220, 300, 9, 8, 1.8, light(hr["ring"], .2), flow=Hh["flow"], seed=5, op=.7, band=False)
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
    if cfg["eye"] == "tired":
        for s in (-1, 1):
            inner.append(tline([(s * (F["ix"] + 2), F["eye_y"] + 9), (s * (F["ix"] + 14), F["eye_y"] + 12.5), (s * (F["ix"] + 27), F["eye_y"] + 8)],
                               5, mix(sk["o"], "#56406e", .3), op=.5))
    if X.get("blush"):
        inner.append(blush(F, sk))
    if X.get("cracks") and v != "earth":
        inner.append(glow_cracks(-31, 38, 16, 21, X.get("glow") or UNDERTOW, 3, base=-.4))
        inner.append(glow_cracks(30, -32, 12, 4, X.get("glow") or UNDERTOW, 2, base=1.2, spread=2.4))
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
    """Default/flat brows sit under the bangs; expressive brows show through the hair (manhwa convention)
    with a faint halo so they read on black hair."""
    kind = X["brow"] or "flat"
    expressive = kind != "flat"
    if over_hair != expressive:
        return ""
    if not expressive:
        return brow_pair(F, Pm, kind, tint(BROW, L, .4), 3.4, 1.0, 8.5)
    return brow_pair(F, Pm, kind, tint(BROW, L, .4), 3.4, 1.0, 8.5, halo=mix(sk["s"], hr["b"], .45), halo_w=.8)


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


def _iron_tag(x, y, s=1.0, rot=0, L=None):
    """Iron tag WREN CALLOWAY - UNLIT: engraved marks only (no text)."""
    L = L or LIT_DEFAULTS
    t = cloth_tones(IRON, L, .35)
    g = [P("M -11,-15 Q -11,-19 -7,-19 L 7,-19 Q 11,-19 11,-15 L 11,15 Q 11,19 7,19 L -7,19 Q -11,19 -11,15 Z", t["b"], stroke=LINE, sw=1.5),
         P("M 4,-19 L 7,-19 Q 11,-19 11,-15 L 11,15 Q 11,19 7,19 L 4,19 Z", t["s"], op=.8),
         C(0, -13.5, 2.4, dark(t["b"], .6), stroke=LINE, sw=.8)]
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
    Hh = _hair(v, X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 116, scm=SCM[v])
    ears = [ear(s_, F, sk, L) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(v, F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"])
    out["torso"] = _bust_torso(v, F, sk, L, X)[0] if body else ""
    o = [e[0] for e in ears]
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


def head(variant="lanternhall", expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~72, hair top ~-110. body=True draws the bust to y=270.
    part: "all" | "back" (hair behind the head) | "front" (everything but the back hair)."""
    v = _v(variant)
    X = norm_expr(expr, brow="flat")
    L = norm_lit(lit)
    H = _head_parts(v, X, L, body)
    back = H["back"]
    if part == "back":
        return back
    front = (H["nback"] + H["neck"] + H["torso"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else back + front


def back_head(variant="tunic", rim="#b48cff", body=True, cloth="#6c6a68"):
    return head(variant, body=body)


# ------------------------------------------------------------------ figure
TROUSER = "#1c202d"
BOOT = "#18181e"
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


def _bread(gx, gy, s=1.0, rot=0.0, L=None):
    """Bread roll: a soft oval with a scored crust (centre gx, gy)."""
    L = L or LIT_DEFAULTS
    t = cloth_tones(BREAD, L, .45)
    d = spline([(-27, -2), (-20, -12), (-4, -15.5), (14, -13.5), (26, -6), (27.5, 4), (19, 12.5), (0, 14.5), (-18, 12), (-27, 6)], closed=True)
    g = [P(d, t["b"], stroke=LINE, sw=1.6), clip_to(d, crescent(d, (5, 6), t["s"], .95) + E(-6, -7, 15, 4.5, light(t["b"], .35), op=.55))]
    for x0 in (-14, -2, 10):
        g.append(tline([(x0 - 3, -12), (x0 + 1, -2), (x0 + 5, 6)], 2.6, dark(t["b"], .35), op=.85))
        g.append(tline([(x0 - 4.5, -10.5), (x0 - 1, -2)], 1.0, light(t["b"], .5), op=.7))
    g.append(E(-10, 9, 4, 1.2, light(t["b"], .3), op=.4))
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


def _fig_lanternhall(J, X, L, sk):
    H = J["H"]
    ct = cloth_tones(COAT, L, .22)
    pipe = tint(COAT_PIPE, L)
    tt = cloth_tones(TROUSER, L, .2)
    o = []
    hem_y = J["crotch"][1] + H * .72
    # coat back panel / lining seen through the front split
    T = torso_shape(J, ease=8, hem_y=hem_y, hem_flare=10, k=.95, waist_k=.94)
    back = spline([(J["hip"][-1][0] - 20, 470), (J["hip"][1][0] + 20, 476), (J["hip"][1][0] + 30, hem_y - 8), (J["hip"][-1][0] - 30, hem_y - 12)], closed=True)
    o.append(P(back, ct["o"], stroke=LINE, sw=1.6))
    # legs + boots
    o.append(_boots(J, L, "boot", BOOT, 1.3, height=16))
    legs = []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, ease=5, hem=19)
        legs.append(TL["d"])
        kn = J["knee"][side]
        g = [P(TL["d"], tt["b"], stroke=LINE, sw=2), _shade_limb(TL, tt, L, side),
             clip_to(TL["d"], fold_fan((kn[0] - side * 4, kn[1] - 6), 90 + side * 30, 3, 30, 40, tt["o"], 2.2, seed=11 + side, op=.7)
                     + tline([(kn[0] + 4, kn[1] - 70), (kn[0] + 2, kn[1] - 10)], 5, tt["h"], op=.35)
                     + zfolds(vadd(J["ankle"][side], (0, -46)), vadd(J["ankle"][side], (0, -6)), 2, 14, tt["o"], 2, seed=4 + side, op=.7)
                     + tline([vadd(TL["axis"](0.2), (side * 3, 0)), vadd(TL["axis"](1.9), (side * 4, 0))], 1.0, tt["s"], op=.6))]
        o.append("".join(g))
    o.append(_limb_rim(legs, L, half=J["crotch"][0]))
    # coat front with the skirt split
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    split = spline([(cx_w + 1, 404), (cx_h - 6, 470), (cx_h - 30, hem_y + 30), (cx_h + 34, hem_y + 30), (cx_h + 8, 470)], closed=True, corners=(0, 2, 3))
    coat = mask_to([T["d"]], [split], P(T["d"], ct["b"]) +
                   crescent(T["d"], (24, 4), ct["s"], .95) +
                   soft_light(T["d"], L, (-140, 190, 280, 420), .22, .25, .1, .6) +
                   fold_fan((J["waist"][-1][0] + 10, 400), 105, 3, 120, 22, ct["o"], 3, seed=7, op=.7) +
                   fold_fan((J["waist"][1][0] - 8, 404), 80, 3, 120, 20, ct["o"], 3, seed=9, op=.75) +
                   fold_fan((J["sh"][-1][0] + 18, 264), 60, 2, 34, 20, ct["s"], 2.4, seed=3, op=.7) +
                   fold_fan((J["sh"][1][0] - 16, 258), 120, 2, 34, 20, ct["o"], 2.4, seed=5, op=.7))
    o.append(outline(T["d"], 1.2) if False else "")
    o.append(mask_to([T["d"]], [split], P(T["d"], "none", stroke=LINE, sw=4.4)))
    o.append(coat)
    o.append(mask_to([T["d"]], [split], P(T["d"], "none", stroke=LINE, sw=2.2) + P(split, "none", stroke=LINE, sw=2.2)))
    # seams, closure, waist piping, pockets, hem
    cl = [(J["pit"][0], 200), (cx_w + 1, 300), (cx_w + 1, 404)]
    g = [tline(cl, 1.8, LINE, "even") + tline([(x + 2.4, y) for x, y in cl], 1.2, pipe, "even", op=.7)]
    for s_ in (-1, 1):
        sh = J["sh"][s_]
        wa = J["waist"][s_]
        g.append(tline([(sh[0] - s_ * 34, sh[1] - 10), (sh[0] - s_ * 40, 300), (wa[0] - s_ * 12, 396)], 1.2, pipe, op=.75))
        g.append(tline([(sh[0] - s_ * 4, sh[1] - 14), (sh[0] + s_ * 10, sh[1] + 2)], 1.1, LINE, op=.5))
    waist = [(J["waist"][-1][0] - 9, 398), (cx_w, 406), (J["waist"][1][0] + 9, 402)]
    g.append(tline(waist, 6, ct["o"], "even", op=.9) + tline([(x, y - 3.4) for x, y in waist], 1.3, pipe, "even", op=.85) + tline([(x, y + 3) for x, y in waist], 1.4, LINE, "even", op=.9))
    for s_, x0 in ((-1, J["hip"][-1][0] - 6), (1, J["hip"][1][0] + 4)):
        pk = [(x0 + s_ * 22, 430), (x0 - s_ * 14, 448)]
        g.append(tline(pk, 5, ct["o"], "even") + tline([(x, y + 3) for x, y in pk], 1.2, pipe, "even", op=.8) + tline([(x, y - 2.6) for x, y in pk], 1.4, LINE, "even"))
    hemp = [(J["pelvis"][-1][0] - 24, hem_y - 4), (cx_h - 30, hem_y + 1)]
    hemp2 = [(cx_h + 34, hem_y + 1), (J["pelvis"][1][0] + 26, hem_y - 2)]
    for hp in (hemp, hemp2):
        g.append(tline([(x, y - 9) for x, y in hp], 1.3, pipe, "even", op=.8))
    o.append(mask_to([T["d"]], [split], "".join(g)))
    for y in (226, 264, 302, 340, 378):
        o.append(_lantern_button(cx_w + (J["pit"][0] - cx_w) * (404 - y) / 204 + .5, y, .82, L))
    o.append(mask_to([T["d"]], [split], rim_light([T["d"]], L, op=.9, up=.15), ))
    # arms: viewer-left in the coat pocket, viewer-right holding a bread roll
    arms = []
    sl_d = {}
    for side, el, wr in ((-1, (-140, 376), (-66, 452)), (1, (124, 372), (104, 454))):
        sh = J["sh"][side]
        S = sleeve(sh, el, wr, side, k=.85, ease=3.5, cuff=12.5)
        sl_d[side] = S
        arms.append((side, el, wr, S))
    for side, el, wr, S in arms:
        g = [P(S["d"], ct["b"], stroke=LINE, sw=2.1), _shade_limb(S, ct, L, side),
             clip_to(S["d"], fold_fan(vadd(el, (side * -6, -4)), (-90 if side > 0 else -90) + side * 50, 3, 26, 30, ct["o"], 2.2, seed=20 + side, op=.8)
                     + tline([S["axis"](.25), S["axis"](.85)], 8, ct["h"], op=.25)
                     + zfolds(S["axis"](1.2), S["axis"](1.7), 2, 8, ct["s"], 2, seed=30 + side, op=.7))]
        # cuff with piping and a small brass stud
        c0, c1 = S["axis"](1.82), S["axis"](2.0)
        cn = vmul(vperp(vnorm(vsub(c1, c0))), 14)
        g.append(tline([vadd(c0, cn), vsub(c0, cn)], 1.4, pipe, "even", op=.9))
        o.append("".join(g))
    o.append(_limb_rim([a[3]["d"] for a in arms], L, half=J["pit"][0]))
    # null patch on his left upper arm (viewer right)
    o.append(null_patch(J["sh"][1][0] + 10, J["sh"][1][0] * 0 + 262, .62, -8, L))
    # hands
    side, el, wr, S = arms[0]
    x0 = J["hip"][-1][0] - 6
    wa, wb = (x0 - 22, 430), (x0 + 14, 448)
    cover = P(f"M {wa[0] - 30},{wa[1] - 15} L {wb[0] + 30},{wb[1] + 15} L {wb[0] + 10},{wb[1] + 60} L {wa[0] - 40},{wa[1] + 50} Z", ct["b"])
    o.append(clip_to(S["d"], cover + crescent(S["d"], (0, 0), ct["s"], 0)))
    o.append(tline([vadd(wa, (-2, 2)), vadd(wb, (2, 2))], 5, ct["o"], "even") + tline([wa, wb], 2.4, LINE, "even")
             + tline([vadd(wa, (4, 6)), vadd(lerp(wa, wb, .5), (0, 12)), vadd(wb, (-3, 8))], 2.4, ct["o"], op=.8))
    side, el, wr, S = arms[1]
    ang = _ang(el, wr) + 6
    gx, gy = hand_grip(wr[0], wr[1], 1, 1.0, ang)
    roll = _bread(3, 60, 1.2, -ang - 4, L)
    o.append(hand(wr[0], wr[1], "hold", 1, 1.0, ang, GLOVE, L=L, glove=True, prop_under=roll))
    return "".join(o)


def figure(variant="lanternhall", expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965), 7.5-head contrapposto, weight on the viewer-left leg."""
    v = _v(variant)
    X = norm_expr(expr, brow="flat")
    L = norm_lit(lit, rim)
    J = contrapposto(heads=7.5 if v != "earth" else 7.7, weight=-1, tilt=5)
    Hp = _head_parts(v, X, L, body=False)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"]), _hf(J, Hp["neck"])]
    o.append({"lanternhall": _fig_lanternhall, "tunic": _fig_lanternhall, "earth": _fig_lanternhall}[v](J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    return "".join(o), 1.0
