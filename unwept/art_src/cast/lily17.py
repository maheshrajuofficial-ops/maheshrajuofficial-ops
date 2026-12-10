"""Lily Reed at 17: Jonah's little sister on Earth, nearly grown, waiting for a text back.

One-line read: the little sister he raised, holding a phone that will not buzz.
  * the Reed family eyes (warm brown, bigger and rounder than her mother's); signature default = soft and a
    little worried, lips pressed together, eyes dropping toward the phone
  * light-brown hair past her shoulders with a wispy fringe; ONE small side-tail on her left (viewer right)
    held by a red hair tie - the echo of her childhood pigtail ties
  * an oversized cream cable-knit sweater, sleeves over her palms; her phone (pixel-heart sticker) in her hand
"""
import math, random
from art import *
from cast.kit import *
from cast.miriam import _cl, _nrm, _pixel_heart, _paw_cuff, _paw_hand, _bust_fade

READY = False
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#f3dccb"
HAIR, HAIR_HI = "#a77a52", "#e6c196"
IRIS = "#7a5a3e"            # the Reed family brown
BROW = "#7a5438"
TIE = "#d8362f"             # the red hair tie
KNIT, KNIT_RIB = "#efe6d3", "#e0d4bb"
PHONE, PHONE_EDGE = "#b9c4dc", "#2a2c36"
SCREEN = "#bfe0ff"
HEART = "#e2544a"

PROFILE = dict(name="Lily Reed (17)", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, tie=TIE, sweater=KNIT),
               notes="Default = soft-worried brows, pressed lips, eyes a little down. The red tie holds a small side-tail on "
                     "her LEFT (viewer right). Phone in her right hand (viewer left), its back toward us.")

FACE = dict(arch="teen_f", width=1.01, jaw=1.07, length=.965, chin=1.12)
EYE = dict(w=31, hu=14.4, hl=8.4, r=12.9, lid=.03, lash=3.4, flick=4.0, slant=.7, crease=4.6, lashes=2)
TIE_AT = (54, -60)


# ------------------------------------------------------------------ hair
def _hair(wet=False):
    """Long, soft, light-brown hair: wispy full fringe, face-framing locks, long falls over both shoulders
    and one small side-tail (viewer right) tied with the red hair tie."""
    W = wet
    tx, ty = TIE_AT
    H = {}
    H["dome"] = spline([(-52, 24), (-57, -16), (-58, -46), (-50, -78), (-28, -97), (0, -102), (28, -97), (50, -78),
                        (58, -46), (57, -16), (52, 24), (40, 4), (0, -8), (-40, 4)], closed=True)
    # long hair behind the neck and shoulders
    H["long"] = spline([(-53, -30), (-60, 20), (-68, 80), (-74, 140), (-70, 196), (-58, 222), (-48, 198), (-38, 214), (-28, 180),
                        (-22, 120), (0, 112), (22, 120), (28, 182), (40, 218), (50, 196), (62, 224), (74, 190), (76, 134),
                        (70, 76), (61, 20), (53, -30)], closed=True, corners=(5, 7, 13, 15))
    # falls over the shoulders, in front of the sweater
    H["fall_l"] = [_cl((-50, 6), (-72, 178), 20, .1, -.12, wet=W), _cl((-46, 14), (-58, 214), 30, .07, -.05, wet=W, belly=.4),
                   _cl((-40, 30), (-42, 196), 20, .03, .08, wet=W)]
    H["fall_r"] = [_cl((51, 6), (76, 186), 20, .1, -.12, wet=W), _cl((47, 14), (60, 226), 30, .07, -.05, wet=W, belly=.4),
                   _cl((41, 30), (44, 204), 20, .03, .08, wet=W)]
    H["front"] = spline([(-55, -6), (-59, -44), (-51, -78), (-28, -97), (0, -102), (28, -97), (51, -78), (59, -44), (55, -6),
                         (49, -34), (30, -50), (0, -55), (-30, -50), (-49, -34)], closed=True)
    # wispy full fringe (tips at brow level, small gaps) + the side pieces that sweep to the temples
    H["bangs"] = [_cl((-36, -80), (-52, -2), 20, .14, -.06, wet=W), _cl((37, -80), (53, -4), 20, .14, -.06, wet=W),
                  _cl((-24, -88), (-35, -12), 21, .1, -.1, wet=W), _cl((27, -88), (38, -13), 20, .1, -.1, wet=W),
                  _cl((-10, -92), (-17, -9), 19, .05, .1, wet=W), _cl((15, -92), (22, -11), 18, .05, -.08, wet=W),
                  _cl((2, -92), (3, -13), 15, -.03, .1, wet=W)]
    H["locks"] = [_cl((-47, -36), (-50, 70), 15, .1, -.18, wet=W), _cl((48, -36), (52, 74), 15, .1, -.18, wet=W)]
    H["loose"] = [_cl((-49, -20), (-60, 40), 3.6, .14, -.2, wet=W), _cl((50, -14), (62, 44), 3.6, .14, -.2, wet=W),
                  _cl((4, -98), (-10, -116), 5, -.3, .5, wet=W)]
    # the side-tail: springs out of the tie and droops
    H["tail"] = [_cl((tx + 2, ty), (tx + 36, ty + 62), 20, .3, -.26, wet=W, belly=.45), _cl((tx + 1, ty + 2), (tx + 22, ty + 74), 15, .22, -.16, wet=W),
                 _cl((tx + 2, ty - 2), (tx + 30, ty + 26), 9, .34, -.3, wet=W)]
    H["flow"] = (4, -100)
    return H


def _tie(L):
    """The red hair tie: a doubled elastic with a small knot (two ends)."""
    tx, ty = TIE_AT
    t = cloth_tones(TIE, L, .35)
    band = spline([(tx - 5, ty - 6), (tx + 3, ty - 8), (tx + 8, ty - 1), (tx + 5, ty + 7), (tx - 3, ty + 8), (tx - 7, ty + 1)], closed=True)
    g = [tline([(tx + 3, ty + 5), (tx + 12, ty + 12), (tx + 13, ty + 20)], 3.4, LINE, "tail") + tline([(tx + 3, ty + 5), (tx + 11.5, ty + 12), (tx + 12.6, ty + 18.6)], 2.0, t["b"], "tail"),
         tline([(tx + 1, ty + 6), (tx + 4, ty + 15), (tx + 1, ty + 22)], 3.4, LINE, "tail") + tline([(tx + 1, ty + 6), (tx + 3.6, ty + 15), (tx + 1.4, ty + 20.6)], 2.0, t["b"], "tail"),
         P(band, t["b"], stroke=LINE, sw=1.5), clip_to(band, crescent(band, (3, 2.5), t["s"], .9) + tline([(tx - 4, ty - 2), (tx + 1, ty - 5), (tx + 5, ty - 2)], 1.6, light(t["b"], .5), op=.85)
                                                       + tline([(tx - 5, ty + 2), (tx, ty + 4.6), (tx + 6, ty + 2)], 1.0, t["o"], op=.8))]
    return "".join(g)


def _hair_back(Hh, hr, L, occl=()):
    o = [outline([Hh["dome"], Hh["long"]], 1.5), P(Hh["long"], hr["s"]), P(Hh["dome"], hr["o"])]
    gid = uid("lg")
    o.append(clip_to(Hh["long"], f"<defs>{lin(gid, [(0, hr['o'], .9), (.45, hr['o'], .25), (1, hr['o'], 0)])}</defs>" + R(-90, -40, 180, 270, f"url(#{gid})")
                     + "".join(tline([(x0, 30), (x1, 120), (x2, 204)], 1.6, hr["o"], op=.5) for x0, x1, x2 in ((-56, -66, -62), (-44, -50, -44), (56, 66, 64), (44, 50, 46)))
                     + E(0, 150, 26, 70, hr["o"], op=.6, flt="blur6")))
    o.append(rim_light([Hh["dome"], Hh["long"]], L, occl=occl, op=.8, half=14 * L["rim_side"]))
    return "".join(o)


def _hair_fall(Hh, hr, L, X, occl=()):
    """The long falls over the shoulders (in front of the sweater, behind the face)."""
    cl = Hh["fall_l"] + Hh["fall_r"]
    o = [outline([c.d for c in cl], 1.3), hair_layer(cl, hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 3), span=(.2, 1))]
    gid = uid("fg")
    o.append(clip_to([c.d for c in cl], f"<defs>{lin(gid, [(0, hr['o'], .65), (.3, hr['o'], 0), (.8, hr['h'], 0), (1, hr['h'], .3)])}</defs>"
                     + R(-90, 0, 180, 230, f"url(#{gid})")))
    for c in (Hh["fall_l"][1], Hh["fall_r"][1]):
        o.append(clump_strands(c, hr["strand"], (-.3, .25), .9, (.15, .85), .7) + clump_strands(c, hr["strand_hi"], (0.0,), 1.0, (.4, .8), .6))
    if X.get("wet"):
        o.append(wet_tips(cl, seed=6, every=1))
    o.append(rim_light([c.d for c in cl], L, occl=occl, op=.85, half=40 * L["rim_side"]))
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["locks"] + Hh["bangs"]
    allc = Hh["tail"] + pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in Hh["bangs"]]
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.3)]
    o.append(hair_layer(Hh["tail"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 3.5), span=(.1, 1)))
    o.append(clump_strands(Hh["tail"][0], hr["strand"], (-.25, .3), .9, (.15, .85), .8))
    o.append(P(Hh["front"], hr["b"]))
    o.append(hair_layer(Hh["locks"], hr["b"], 1.05, 0, shadow=hr["s"], edge=(2.6, 3), span=(.1, 1)))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 3.5), span=(.3, 1)))
    o.append(hair_layer(Hh["loose"], hr["b"], .75, 0, span=(.1, 1)))
    gid = uid("hg")
    tx, ty = TIE_AT
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .3), (.4, hr['h'], 0), (.72, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -106, 180, 110, f"url(#{gid})"))
    ring = angel_ring(0, -32, 48, 38, 206, 334, 15, 15, 3.2, mix(hr["b"], hr["ring"], .7), flow=Hh["flow"], seed=9, op=.8, jag=.7)
    # the top layer is gathered toward the tie: a few strand lines sweeping to it
    sweep = "".join(tline([(x, y), lerp((x, y), (tx, ty), .5), (tx - 4, ty - 2 + k)], 1.0, hr["strand"], op=.55)
                    for k, (x, y) in enumerate(((6, -98), (24, -92), (38, -84), (46, -70))))
    o.append(clip_to(mass, shade + ring + sweep))
    for c in Hh["bangs"][2:] + Hh["locks"]:
        o.append(clump_strands(c, hr["strand"], (-.2,), .8, (.35, .85), .7))
    o.append(_tie(L))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["locks"], light(hr["h"], .5), seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["locks"] + Hh["tail"][:2], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6 * L["rim_side"]))
    return "".join(o)


# ------------------------------------------------------------------ face
def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    ey, ix = F["eye_y"], F["ix"]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .34, .32, .3, .65)]
    inner.append(crescent(fd, (8.5, 2), sk["s"], .8))
    inner.append(P(spline([(46, 12), (37, 26), (32, 42), (24, 56), (38, 50), (48, 30)], closed=True), sk["s"], op=.5))
    for s in (-1, 1):
        inner.append(E(s * (ix + 14), ey - 11, 15, 6, sk["s"], op=.2 if s < 0 else .34, flt="blur2"))
    inner.append(clip_to(f"M -80,-140 H 80 V {ey - 5} H -80 Z",
                         hair_cast([c.d for c in Hh["bangs"]], fd, sk["o"], (2, 5.5), .55)))
    for s in (-1, 1):   # young, soft cheeks
        inner.append(E(s * (ix + 18), ey + 24, 14, 7, "#ff8a80", op=.27, flt="blur6"))
    inner.append(E(1, F["nose"] + 1, 5, 3, "#ff8a80", op=.2, flt="blur2"))
    if X.get("blush"):
        inner.append(blush(F, sk))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    return P(fd, sk["b"]) + clip_to(fd, "".join(inner))


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), nose(F, sk, L, .86)]
    m = X["mouth"]
    my = F["mouth"]
    if m in ("flat", "frown", "smile", "smirk", "tiny"):
        dy = 2.6 if m == "smile" else 1.2
        o.append(P(spline([(-6.4, my + dy), (0, my + dy + .9), (6.4, my + dy), (3.6, my + dy + 4.2), (0, my + dy + 4.9), (-3.6, my + dy + 4.2)], closed=True),
                   mix(sk["b"], "#d0606a", .34), op=.6))
        o.append(E(-1.4, my + dy + 2.4, 2.2, .8, "#ffffff", op=.4))
    o.append(mouth(m, F, sk, L, .88 if not X.get("_pressed") else .78))
    if X.get("_pressed"):   # lips pressed together: tucked corners, a small dent above the chin
        ln = mix(LINE, sk["o"], .3)
        for s in (-1, 1):
            o.append(tline([(s * 7.2, my - .8), (s * 8.4, my + .6), (s * 8.0, my + 2.2)], 1.2, ln, "tail", op=.85))
        o.append(tline([(-4, my + 9.4), (0, my + 8.6), (4, my + 9.4)], 1.6, sk["s"], op=.5))
    if X.get("sludge"):
        cx, cy = mouth_corner(m, F, .88, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _own_brows(F, col, th=2.5):
    """Her default brow: soft and a little worried - the inner ends lift, the tails relax down."""
    w, hu, sl = EYE["w"], EYE["hu"], EYE["slant"]
    by = -(hu * .86 + 7.6)
    pts = [(-2, by - 2.6), (5, by - 3.0), (w * .55, by - 2.4), (w * .9, by + .6 - sl * .3), (w + 4, by + 3.6 - sl * .5)]
    shape = P(taper(pts, th, lambda t: (1 - t) ** .6 * min(1.0, (t + .12) / .2)), col)
    return "".join(f'<g transform="translate({s * F["ix"]:.1f},{F["eye_y"]:.1f}) scale({s},1)">{shape}</g>' for s in (-1, 1))


def _brows(F, X, L, over_hair):
    col = tint(BROW, L, .4)
    sh = brow_pair(F, eye_params("soft", **EYE), X["brow"], col, 2.7, .96, 7.6) if X["brow"] else _own_brows(F, col)
    return sh if not over_hair else f'<g opacity=".5">{sh}</g>'


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-44, -34, .9))
    return "".join(o)


def _expr(expr):
    """Signature default: soft-worried brows, lips pressed together, eyes dropping a little (toward the phone)."""
    given = expr or {}
    X = norm_expr(expr, mouth="flat")
    X["_pressed"] = given.get("mouth") is None
    if given.get("look") is None and given.get("eyes") is None:
        X["look"] = (-1.2, 2.4)
    return X


# ------------------------------------------------------------------ bust (head frame, shoulders to y=270)
NECK_IN = [(-39, 95), (-26, 110), (-12, 117), (0, 118.5), (12, 117), (26, 110), (39, 95)]     # collar, inner edge (skin side)
NECK_OUT = [(-49, 98), (-33, 119), (-15, 128), (0, 130), (15, 128), (33, 119), (49, 98)]      # collar, outer edge
SIL = [(49, 98), (68, 106), (101, 117), (124, 132), (137, 157), (146, 202), (160, 284)]        # oversized shoulder line


def _neck_layers(F, sk, L, X, nsvg, nd):
    """Head-frame pieces round the neck: back (the collar behind the neck) and front (the skin inside the wide
    neckline + the ribbed collar)."""
    kt = cloth_tones(KNIT, L, .18)
    rib = tint(KNIT_RIB, L)
    back = spline([(-39, 96), (-30, 87), (-18, 80), (18, 80), (30, 87), (39, 96), (40, 108), (-40, 108)], closed=True)
    o = dict(back=P(back, mix(rib, kt["s"], .6), stroke=LINE, sw=1.5))
    B = bust_base(F, sk, L, "young", skin=True, neck_svg=nsvg, neck_d=nd)
    window = spline(NECK_IN + [(44, 84), (28, 74), (-28, 74), (-44, 84)], closed=True, corners=(0, 6, 7, 8, 9, 10))
    f = [clip_to([window, "M -70,-130 H 70 V 78 H 24 V 100 H -24 V 78 H -70 Z"], B["svg"])]
    f.append(clip_to(window, tline([(x, y - 1.5) for x, y in NECK_IN], 9, sk["o"], "even", op=.4)))
    collar = spline(NECK_IN + NECK_OUT[::-1], closed=True, corners=(0, 6, 7, 13))
    ticks = "".join(f"M{fmt(lerp(a, b, .1))}L{fmt(lerp(a, b, .9))}" for a, b in zip(spline_pts(NECK_IN, n=4)[1:-1], spline_pts(NECK_OUT, n=4)[1:-1]))
    f.append(P(collar, rib, stroke=LINE, sw=1.6) + clip_to(collar, crescent(collar, (4, 4), kt["s"], .6) + P(ticks, stroke=kt["s"], sw=1.1, op=.75)))
    o["front"] = "".join(f)
    o["B"] = B
    return o


def _cable(x0, y0, y1, kt, w=7.0, step=15.0):
    """A knitted cable: a column of leaning lozenges between two purl lines."""
    o = []
    n = max(2, int((y1 - y0) / step))
    twist = "".join(f"M{num(x0 - w * .5)},{num(y0 + i * step + 2)}q{num(w * .9)},{num(step * .25)} {num(w)},{num(step * .8)}" for i in range(n))
    o.append(P(twist, stroke=kt["s"], sw=1.6, op=.75))
    o.append(P(f"M{num(x0 - w)},{num(y0)}V{num(y1)}M{num(x0 + w)},{num(y0)}V{num(y1)}", stroke=kt["s"], sw=1.1, op=.55))
    return "".join(o)


def _phone(L, cx, cy, rot, w=46, h=92):
    """Her phone seen from the back: pastel case, camera bump, the pixel-heart sticker; the screen's light
    spills past its edges."""
    t = cloth_tones(PHONE, L, .3)
    body = f"M {-w / 2 + 7},{-h / 2} H {w / 2 - 7} Q {w / 2},{-h / 2} {w / 2},{-h / 2 + 7} V {h / 2 - 7} Q {w / 2},{h / 2} {w / 2 - 7},{h / 2} H {-w / 2 + 7} Q {-w / 2},{h / 2} {-w / 2},{h / 2 - 7} V {-h / 2 + 7} Q {-w / 2},{-h / 2} {-w / 2 + 7},{-h / 2} Z"
    g = [R(-w / 2 - 5, -h / 2 - 5, w + 10, h + 10, tint(SCREEN, L, .2), rx=12, op=.3, flt="blur6"),
         P(body, t["b"], stroke=LINE, sw=1.9), clip_to(body, crescent(body, (6, 3), t["s"], .9) + R(-w / 2 + 3, -h / 2, 3, h, "#ffffff", op=.35)),
         R(-w / 2 + 5, -h / 2 + 5, 17, 17, dark(t["b"], .22), rx=5, stroke=LINE, sw=1.0),
         C(-w / 2 + 10.5, -h / 2 + 10.5, 3.3, PHONE_EDGE, stroke=light(t["b"], .3), sw=.8) + C(-w / 2 + 16.5, -h / 2 + 16.5, 3.3, PHONE_EDGE, stroke=light(t["b"], .3), sw=.8),
         C(-w / 2 + 9.6, -h / 2 + 9.6, .9, "#ffffff", op=.7),
         G(_pixel_heart(0, 0, 2.3, tint(HEART, L, .3)), 3, 2, rot=8)]
    return G("".join(g), cx, cy, rot=rot)


def _bust_torso(F, sk, L, X, B):
    """The oversized cream cable-knit sweater over the bust silhouette (drawn before the falls of hair)."""
    kt = cloth_tones(KNIT, L, .18)
    ksh = mix(kt["b"], kt["s"], .7)
    sil = [(-x, y) for x, y in SIL[::-1]] + NECK_OUT[1:-1] + SIL
    n0 = len(SIL)
    d = spline(sil, closed=True, corners=(0, n0 - 1, n0 + len(NECK_OUT) - 2, len(sil) - 1))
    o = [outline(d, 1.25), P(d, kt["b"])]
    det = [crescent(d, (18, 5), ksh, .9), soft_light(d, L, (-170, 80, 240, 220), .18, .35, .2, .7)]
    for s_ in (-1, 1):
        ax = s_ * 97
        det.append(tline([(ax + s_ * 9, 152), (ax - s_ * 1, 208), (ax - s_ * 3, 286)], 15 if s_ > 0 else 9, ksh, op=.8 if s_ > 0 else .55))
        det.append(tline([(ax + s_ * 7, 158), (ax - s_ * 2, 212), (ax - s_ * 3, 286)], 1.5, LINE, op=.8))
        det.append(fold((ax - s_ * 6, 172), (ax - s_ * 30, 200), 3.2, ksh, s_ * .14, .7))
        det.append(tline([(s_ * 108, 122), (s_ * 114, 144), (ax + s_ * 9, 162)], 1.3, mix(kt["s"], LINE, .3), "even", op=.7))
        det.append(tline([(s_ * 104, 124), (s_ * 109, 144), (ax + s_ * 5, 160)], 3.2, ksh, op=.6))
        det.append(_cable(s_ * 40, 132, 290, kt))
        det.append(P(f"M{s_ * 62},128V290M{s_ * 74},126V290", stroke=kt["s"], sw=1.0, op=.4))
    det.append(_cable(0, 134, 290, kt, 9, 17))
    det.append(fold((-20, 150), (-28, 196), 3, ksh, .1, .5) + fold((66, 150), (74, 210), 3, ksh, .1, .5))
    o.append(clip_to(d, "".join(det)))
    o.append(rim_light([d], L, op=.9, half=60 * L["rim_side"]))
    return "".join(o), d


def _phone_hand(sk, L):
    """Her right forearm (viewer left) coming up from below, the sweater-paw holding the phone to her chest."""
    kt = cloth_tones(KNIT, L, .18)
    ksh = mix(kt["b"], kt["s"], .7)
    el, wr = (-150, 330), (-84, 236)
    tn = vnorm(vsub(wr, el))
    fore = limb([el, wr], [(0, 36), (.5, 33), (1, 28)], [(0, 36), (.5, 33), (1, 28)], -1)
    o = [P(fore["d"], kt["b"], stroke=LINE, sw=2.1), clip_to(fore["d"], crescent(fore["d"], (8, 4), ksh, .9)
                                                           + zfolds(lerp(el, wr, .45), lerp(el, wr, .95), 3, 24, kt["s"], 2.6, seed=12, op=.6)
                                                           + P(f"M{fmt(vadd(el, (-8, -30)))}L{fmt(vadd(wr, (-10, -12)))}", stroke=kt["s"], sw=1.1, op=.5))]
    ce = vadd(wr, vmul(tn, 30))
    k0, k1 = vadd(ce, (16, -34)), vadd(ce, (10, 6))
    o.append(_phone(L, k0[0] + 20, k0[1] + 10, -9))
    o.append(_paw_hand(k0, k1, (1, -.1), (21, 24, 23, 19), sk, 10.6, back=vadd(ce, (-4, -10))))
    cuff, cd = _paw_cuff(vsub(wr, vmul(tn, 6)), tn, 30, 26, 40, kt, L, ribs=8)
    o.append(cuff)
    o.append(_bust_fade([fore["d"], cd]))
    return "".join(o)


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(FACE["arch"], FACE["width"], FACE["jaw"], FACE["length"], FACE["chin"])
    Pm = eye_params("soft", **EYE)
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 114, scm=5)
    ears = [ear(s_, F, sk, L, .96) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(F=F, sk=sk, hr=hr, nd=nd, Pm=Pm)
    out["back"] = _hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds)
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], nfront=NL["front"], neck=nsvg, B=NL["B"])
    out["torso"], sweater_d = _bust_torso(F, sk, L, X, NL["B"]) if body else ("", None)
    out["fall"] = _hair_fall(Hh, hr, L, X, occl=[F["d"]])
    out["hand"] = _phone_hand(sk, L) if body else ""
    out["fade"] = _bust_fade([sweater_d] + [c.d for c in Hh["fall_l"] + Hh["fall_r"]]) if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, E(-ex - 5, et + 4, 9, 8, "#ff8a80", op=.26, flt="blur2") + E(ex + 5, et + 4, 9, 8, "#ff8a80", op=.26, flt="blur2")))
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
    """Head frame: face centre (0,0), chin ~66, hair top ~-102 (a flyaway to -116). body=True draws the bust to
    y=270 with the phone held to her chest. part: "all" | "back" | "front"."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    if body:
        front = H["nback"] + H["B"]["svg"] + H["torso"] + H["nfront"] + H["fall"] + H["fade"] + H["hand"] + H["face"]
    else:
        front = H["neck"] + H["fall"] + H["face"]
    return front if part == "front" else H["back"] + front
