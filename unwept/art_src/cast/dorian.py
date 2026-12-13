"""Dorian Ashgrave (17): golden boy, bully, later a loyal knight.

Looks (VARIANTS = [None, "armor"]; "armor" is the post-Ch 27 knight, see the end of this docstring). Default look: slicked-back golden-blond hair with one rebellious lock on the forehead,
amber-gold eyes, a gold hoop in his LEFT ear (viewer right), the black-and-crimson Lantern uniform with a
fur-lined half-cape over his RIGHT shoulder (viewer left) and the greatsword Cinderbrand, wreathed in orange
flame, across his back (hilt over his left shoulder = viewer right).
Signature default: a lopsided smirk with his left brow (viewer right) raised.

variant="armor" (after Ch 27, a loyal knight): loose, longer hair that falls past the jaw, a scar through his left eyebrow (viewer
right), dented plain steel armour with a gorget and plain pauldrons, and the crimson cape cut down to an armband on his
right upper arm (viewer left). Default expression: a flat, tired set mouth; Cinderbrand stays on his back.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = [None, "armor"]

# ------------------------------------------------------------------ palette
SKIN = "#f0dccb"
HAIR, HAIR_HI = "#e0b648", "#fff0b0"
HAIR_SH, HAIR_OC = "#a9661c", "#6c3a12"    # warm amber shadows (blond must not go gray-violet)
IRIS = "#e2a12a"
BROW = "#7a5418"
COAT, COAT_HI = "#16121a", "#8f86a6"
CRIMSON, CRIMSON_D = "#8a1e22", "#4a0c12"
GOLD, GOLD_D, GOLD_HI = "#d8a53a", "#7a5216", "#f8de8a"
FUR, FUR_SH = "#dccfb8", "#96836c"
FLAME, FLAME_D, FLAME_HI = "#ff7a1a", "#e2400c", "#ffd65c"
LEATHER = "#3a2219"
GLOVE = "#2c1a1c"
BOOT = "#17131b"
STEEL, STEEL_D, STEEL_HI = "#8e93a6", "#474b5c", "#eef1f8"

PROFILE = dict(name="Dorian Ashgrave", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, uniform=COAT, crimson=CRIMSON,
               gold=GOLD, fur=FUR, flame=FLAME),
               notes="Hoop in his LEFT ear (viewer right). Half-cape on his RIGHT shoulder (viewer left). Sword hilt over "
                     "his left shoulder (viewer right). Loose lock falls toward the viewer-left eye. Smirk lifts on the viewer right.")

EYE = dict(w=31.5, hu=12.6, hl=6.4, slant=3.0, r=12.0, lid=.14, lash=3.6, crease=4.4, flick=4.4)
SWORD_ANG = 28.0                  # blade leans this many degrees off vertical (tip to the viewer's lower left)
SWORD_AT = (116.5, 77.5)          # guard centre in the head frame


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Hanging clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


def _up(root, tip, w, left=0.0, curl=0.0, wet=False, **kw):
    """Swept-back clump (root at the hairline, tip up/back). left > 0 bows it toward the viewer's left."""
    nv = vperp(vnorm(vsub(tip, root)))
    sg = 1 if nv[0] < 0 else -1
    if wet:   # wet slicked hair lies flatter: shorter, thinner
        tip = lerp(root, tip, .86)
        return clump(root, tip, w * .8, bend=left * sg * .6, curl=curl * sg, **kw)
    return clump(root, tip, w, bend=left * sg, curl=curl * sg, **kw)


def _nrm(c):
    return [vperp(vnorm(vsub(c[min(i + 1, len(c) - 1)], c[max(i - 1, 0)]))) for i in range(len(c))]


def _lock(pts, w, exp=.55, belly=.35, n=12, root_k=.6):
    """A lock along a free-form spine through pts (root -> pointed tip), as a kit Clump."""
    c = resample(spline_pts(pts, n=8), n)
    hw = [w / 2 * (1 - i / n) ** exp * (1 + belly * math.sin(math.pi * i / n)) * min(1.0, root_k + (1 - root_k) * (i / n) / .22) for i in range(n + 1)]
    ns = _nrm(c)
    left = [vadd(p, vmul(q, h)) for p, q, h in zip(c, ns, hw)]
    right = [vsub(p, vmul(q, h)) for p, q, h in zip(c, ns, hw)]
    keep = sorted(set(list(range(0, n - 2, 2)) + [n - 2, n - 1, n]))
    L_, R_ = [left[i] for i in keep], [right[i] for i in keep]
    d = spline(L_ + R_[::-1][1:], closed=True, corners=(len(L_) - 1,))
    return Clump(d, c, hw, pts[0], pts[-1], w)


def _soft(cx, cy, rx, ry, col, op):
    """Soft spot without a blur filter (radial gradient): no filter-region banding in close-ups."""
    gid = uid("sg")
    return f"<defs>{rad(gid, [(0, col, op), (.55, col, op * .55), (1, col, 0)])}</defs>" + E(cx, cy, rx, ry, f"url(#{gid})")


# ------------------------------------------------------------------ tones
def _black(L):
    """Black cloth that still reads on a dark page: a cool sheen tone for highlights, near-black occlusion."""
    b = tint(COAT, L, .8)
    return dict(b=b, s=mix(b, "#000000", .45), o=mix(b, "#000000", .7), h=mix(b, tint(COAT_HI, L, .5), .34), hh=mix(b, tint(COAT_HI, L, .5), .62))


def _crim(L):
    b = tint(CRIMSON, L, .7)
    return dict(b=b, s=mix(mix(b, tint(CRIMSON_D, L, .5), .62), L["shade"], .1), o=mix(tint(CRIMSON_D, L, .5), "#000000", .35), h=mix(b, "#ff7a6a", .3))


def _gold(L):
    b = tint(GOLD, L, .45)
    return dict(b=b, s=mix(tint(GOLD_D, L, .45), L["shade"], .15), h=mix(tint(GOLD_HI, L, .3), L["key"], .2), o=mix(tint(GOLD_D, L, .4), "#000000", .35))


def _furt(L):
    b = tint(FUR, L, .7)
    return dict(b=b, s=mix(mix(b, tint(FUR_SH, L, .6), .7), L["shade"], .12), o=mix(tint(FUR_SH, L, .6), L["shade"], .4), h=mix(b, "#ffffff", .5))


def _hair_tones(L, wet=False):
    hr = hair_tones(HAIR, L, HAIR_HI)
    b = hr["b"]
    if wet:
        b = hr["b"] = mix(b, tint("#8a5a1a", L, .5), .3)
    hr["s"] = mix(mix(b, tint(HAIR_SH, L, .55), .5), L["shade"], .12)
    hr["o"] = mix(mix(b, tint(HAIR_OC, L, .55), .74), L["shade"], .2)
    hr["line"] = mix(LINE, hr["o"], .3)
    hr["strand"] = mix(b, hr["o"], .6)
    return hr


# ------------------------------------------------------------------ hair geometry
def _hair(wet=False, armor=False):
    W = wet
    H = {}
    # skull volume: short, neat sides; the ears stay bare
    H["dome"] = spline([(-49, 4), (-54, -26), (-51, -60), (-38, -88), (-16, -103), (10, -106), (33, -98), (48, -78),
                        (54, -42), (52, -6), (48, 4), (42, -10), (0, -14), (-42, -10)], closed=True)
    H["nape"] = [_cl((-48, -10), (-58, 22), 13, .1, wet=W), _cl((49, -10), (60, 20), 13, .1, wet=W), _cl((51, -24), (64, 2), 9, .12, wet=W)]
    # mass above a high hairline: the forehead is bare
    H["front"] = spline([(-48, -14), (-54, -40), (-50, -66), (-36, -92), (-14, -106), (12, -109), (34, -100), (49, -80),
                         (55, -44), (50, -14), (45, -38), (29, -55), (6, -61), (-16, -58), (-37, -46)], closed=True)
    # big clumps combed up and back (and a little toward his left): their tips break the crown silhouette
    H["sweep"] = [
        _up((-41, -38), (-58, -86), 22, .14, wet=W),
        _up((45, -34), (67, -64), 18, -.16, wet=W),
        _up((-29, -51), (-31, -112), 31, .2, .06, wet=W),
        _up((31, -53), (64, -96), 27, -.2, wet=W),
        _up((13, -60), (45, -115), 31, .16, -.12, wet=W),
        _up((-9, -59), (11, -123), 34, .22, -.14, wet=W),
    ]
    H["side"] = [_cl((-47, -22), (-46, 8), 8, .04, wet=W), _cl((48, -22), (47, 6), 8, .04, wet=W)]   # sideburns
    # the rebellious lock: leaves the hairline, arcs up and drops over the forehead toward the viewer-left eye
    H["lock"] = [_lock([(-3, -60), (-14, -71), (-26, -60), (-28, -38), (-21, -13)], 10.5, .5, .4, 12, .55),
                 _lock([(2, -60), (-6, -68), (-15, -58), (-17, -42), (-12, -28)], 5.5, .5, .3, 10, .6)]
    H["flow"] = (16, -112)
    if armor:    # loose, longer hair: no more combing back; it falls past the jaw and the crown breaks into tired layers
        H["nape"] = [_cl((-48, -10), (-66, 62), 20, .12, wet=W), _cl((49, -10), (68, 60), 20, .12, wet=W), _cl((-40, 2), (-52, 80), 15, .1, .2, wet=W), _cl((42, 2), (56, 78), 15, .1, .2, wet=W)]
        H["sweep"] = [
            _cl((-41, -40), (-62, 40), 22, .14, wet=W),
            _cl((45, -38), (66, 36), 20, -.14, wet=W),
            _cl((-29, -58), (-54, -10), 28, .2, .06, wet=W),
            _cl((31, -58), (58, -20), 26, -.2, wet=W),
            _cl((12, -62), (22, -14), 24, .12, -.1, wet=W),
            _cl((-10, -62), (-14, -20), 24, .16, .1, wet=W),
            _up((-8, -80), (-2, -112), 26, .1, wet=W),
        ]
        H["side"] = [_cl((-47, -22), (-54, 26), 10, .04, wet=W), _cl((48, -22), (56, 24), 10, .04, wet=W)]
        H["lock"] = [_lock([(-3, -60), (-16, -62), (-30, -46), (-33, -28), (-30, -14)], 11, .5, .4, 12, .55),
                     _lock([(6, -60), (0, -58), (-8, -46), (-11, -32), (-9, -22)], 6, .5, .3, 10, .6)]
        H["flow"] = (0, -100)
    return H


def _hair_back(Hh, hr, L, occl=()):
    o = [outline([Hh["dome"]] + [c.d for c in Hh["nape"]], 1.4)]
    o.append(P(Hh["dome"], hr["o"]))
    o.append(hair_layer(Hh["nape"], hr["s"], 1.0, 0, shadow=hr["o"], line=hr["line"]))
    o.append(rim_light([Hh["dome"]] + [c.d for c in Hh["nape"]], L, occl=occl, op=.8, half=10))
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["sweep"] + Hh["side"]
    allc = pieces + Hh["lock"]
    mass = [Hh["front"]] + [c.d for c in pieces]
    o = [outline([Hh["front"]] + [c.d for c in pieces], 1.35)]
    o.append(P(Hh["front"], hr["b"]))
    o.append(clip_to(Hh["front"], crescent([Hh["front"]], (12, 3), hr["s"], .85)))
    o.append(hair_layer(Hh["side"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 2), line=hr["line"], span=(.2, 1)))
    o.append(hair_layer(Hh["sweep"], hr["b"], 1.15, 0, shadow=hr["s"], edge=(4.5, 1.5), line=hr["line"], span=(.0, .85)))
    # comb lines + gloss: top light, a warm dark band at the roots, a broken ring across the swept clumps
    gid = uid("hg")
    hh_ = 230 if X.get("_armor") else 120
    inner = [f"<defs>{lin(gid, [(0, hr['h'], .5), (.4, hr['h'], 0), (.7, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -130, 180, hh_, f"url(#{gid})")]
    for c in Hh["sweep"]:
        inner.append(clump_strands(c, hr["strand"], (-.4, .32), 1.0, (.05, .8), .8))
        inner.append(clump_strands(c, hr["h"], (-.05,), 1.5, (.3, .7), .75))
    inner.append(angel_ring(4, -44, 50, 40, 214, 330, 13, 11, 3.4, hr["ring"], flow=(0, 20), seed=9, op=.85, jag=.6))
    o.append(clip_to(mass, "".join(inner)))
    # the loose lock sits on top of everything, with its own outline and a thin shadow on the forehead
    o.append(outline([c.d for c in Hh["lock"]], 1.25))
    o.append(hair_layer(Hh["lock"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(2.5, 1.5), line=hr["line"], span=(.3, 1)))
    o.append(clump_strands(Hh["lock"][0], hr["h"], (.1,), 1.3, (.2, .7), .8))
    if X.get("wet"):
        o.append(wet_streaks(Hh["sweep"] + Hh["lock"], "#fff6d8", seed=5, op=.8))
        o.append(wet_tips(Hh["lock"] + Hh["side"] + Hh["nape"], seed=3, every=1))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ face
def _face():
    """Teen male, sharp: a longer face with a defined jaw angle and a firm chin (not Wren's soft V)."""
    F = face_shape("teen_m", length=1.03)
    pr = [(0, -74), (31, -68), (45, -50), (48, -26), (47.6, -6), (46.6, 12), (44.4, 29), (39.2, 45), (28, 60.5), (13.6, 71), (0, 74.5)]
    full = pr + [(-x, y) for x, y in pr[-2:0:-1]]
    F.update(d=spline(full, closed=True), pts=pr, chin_y=74.5, mouth=55.5, nose=36.5, jaw=(39.2, 45))
    return F


def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .28, .65)]
    inner.append(crescent(fd, (11, 2), sk["s"], .9))                                        # shaded side plane
    inner.append(P(spline([(48, 4), (37, 20), (33, 40), (26, 60), (42, 54), (52, 30)], closed=True), sk["s"], op=.85))   # under the cheekbone
    inner.append(P(spline([(-47, 12), (-41, 25), (-38, 35), (-44, 30)], closed=True), sk["s"], op=.4))
    for s in (-1, 1):                                                                       # sockets under a strong brow ridge
        inner.append(_soft(s * (F["ix"] + 14), F["eye_y"] - 9, 19, 8.5, sk["s"], .5 if s < 0 else .7))
    # the hair casts a thin shadow along the hairline, the lock a slim one on the forehead
    inner.append(clip_to(f"M -80,-140 L 80,-140 L 80,{F['eye_y'] - 6} L -80,{F['eye_y'] - 6} Z",
                         hair_cast([Hh["front"]] + [c.d for c in Hh["sweep"]], fd, sk["s"], (1.5, 5), .8)
                         + hair_cast([c.d for c in Hh["lock"]], fd, sk["o"], (3, 3.5), .55)))
    for s in (-1, 1):
        inner.append(_soft(s * (F["ix"] + 18), F["eye_y"] + 24, 20, 11, "#ff8a78", .17))
    inner.append(_soft(1, F["nose"] + 1, 7, 4.5, "#ff8a78", .22))
    if X.get("blush"):
        inner.append(blush(F, sk))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS)]
    o.append(nose(F, sk, L, 1.0))
    o.append(mouth(X["mouth"], F, sk, L, .98))
    if X["mouth"] == "smirk":   # the lopsided dimple of the smirk
        o.append(tline([(13.4, F["mouth"] - 7.4), (15.6, F["mouth"] - 3.6), (14.6, F["mouth"] + .6)], 1.1, sk["ln"], op=.7))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, .98, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _brows(F, X, Pm, L):
    """Strong dark-blond brows. Signature default (no brow key): his left brow (viewer right) cocked up,
    the other low and sharp."""
    col = tint(BROW, L, .4)
    if X["brow"]:
        return brow_pair(F, Pm, X["brow"], col, 4.2, 1.0, 7.0)
    return (brow(-1, Pm, -F["ix"], F["eye_y"] + 1.2, "sharp", col, 4.2, 1.0, 7.0)
            + brow(1, Pm, F["ix"], F["eye_y"] + .6, "up", col, 4.2, 1.0, 7.0))


def _hoop(F, L):
    """Gold hoop in his left ear (viewer right)."""
    g_ = _gold(L)
    ex, et, eb = F["ear"]
    cx, cy = ex + 4.6, eb + 5.2
    return (E(cx, cy, 4.6, 6, "none", stroke=LINE, sw=3.6) + E(cx, cy, 4.6, 6, "none", stroke=g_["b"], sw=2.1)
            + P(f"M {cx - 3.6:.1f},{cy - 3:.1f} Q {cx - 5.4:.1f},{cy + 1:.1f} {cx - 3:.1f},{cy + 4.6:.1f}", stroke=g_["h"], sw=1.1, op=.95))


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-40, -28, .9))
    return "".join(o)


# ------------------------------------------------------------------ Cinderbrand
def _sword(L, blade=520, s=1.0):
    """Greatsword. Local frame: guard centre (0,0), hilt toward -y, blade toward +y (unrotated)."""
    g_ = _gold(L)
    st = dict(b=tint(STEEL, L, .5), s=tint(STEEL_D, L, .5), h=tint(STEEL_HI, L, .3))
    lw = tint(LEATHER, L, .5)
    o = []
    bl = spline([(-15, 8), (15, 8), (15.5, blade - 58), (0, blade), (-15.5, blade - 58)], closed=True, corners=(0, 1, 2, 3, 4), tension=.5)
    o.append(P(bl, st["b"], stroke=LINE, sw=2) + clip_to(bl, P(f"M 0,0 L 20,0 L 20,{blade} L 0,{blade} Z", st["s"], op=.75)
             + tline([(-.5, 14), (-.5, blade - 70)], 7, mix(st["s"], "#000000", .35), "even")
             + tline([(-3.6, 16), (-3.6, blade - 74)], 1.2, st["h"], "even", op=.8)
             + tline([(-13, 12), (-13.5, blade - 60), (-2, blade - 8)], 3.4, FLAME, "even", op=.85)
             + tline([(13, 12), (13.5, blade - 60), (2, blade - 8)], 3.0, FLAME_D, "even", op=.85)))
    guard = "M -42,-3 Q -30,-10 -11,-8 L 11,-8 Q 30,-10 42,-3 L 44,6 Q 30,1 12,9 L -12,9 Q -30,1 -44,6 Z"
    o.append(P(guard, g_["b"], stroke=LINE, sw=1.8) + clip_to(guard, P("M 0,-12 L 50,-12 L 50,12 L 0,12 Z", g_["s"], op=.6)
             + tline([(-40, -3), (-28, -7), (-10, -5.6)], 1.6, g_["h"], op=.9))
             + P("M 0,-6 L 6,0.5 L 0,7 L -6,0.5 Z", FLAME, stroke=LINE, sw=1.1) + P("M 0,-3 L 2.4,0.5 L 0,3.6 L -2.4,0.5 Z", FLAME_HI, flt="glow"))
    o.append(R(-5.6, -62, 11.2, 55, lw, rx=3, stroke=LINE, sw=1.6)
             + P("M -5.6,-54 L 5.6,-49 M -5.6,-45 L 5.6,-40 M -5.6,-36 L 5.6,-31 M -5.6,-27 L 5.6,-22 M -5.6,-18 L 5.6,-13", stroke=g_["b"], sw=1.5)
             + tline([(-3.2, -58), (-3.2, -12)], 1.2, light(lw, .3), "even", op=.6))
    o.append(P("M -8,-62 L 8,-62 L 10,-70 L 0,-80 L -10,-70 Z", g_["b"], stroke=LINE, sw=1.6) + P("M 0,-62 L 8,-62 L 10,-70 L 0,-80 Z", g_["s"], op=.6)
             + C(0, -69.5, 3, FLAME, stroke=LINE, sw=.9) + C(-.8, -70.3, 1.1, FLAME_HI))
    return "".join(o)


def _flames(anchors, seed=1, halo=True, lean=-.22):
    """Flame tongues rising from world points [(x, y, height)]: three nested layers, one path each."""
    rnd = random.Random(seed)
    layers = ([], [], [])
    hal = []
    for x, y, h in anchors:
        ln = (lean + rnd.uniform(-.14, .14)) * h
        w = h * rnd.uniform(.36, .48)
        for lst, k in zip(layers, (1.0, .68, .4)):
            hh, ww, l_ = h * k, w * k, ln * k
            pts = [(x - ww * .5, y), (x - ww * .62, y - hh * .3), (x - ww * .2 + l_ * .45, y - hh * .64), (x + l_, y - hh),
                   (x + ww * .34 + l_ * .6, y - hh * .56), (x + ww * .64, y - hh * .26), (x + ww * .5, y), (x, y + ww * .28)]
            lst.append(spline(pts, closed=True, corners=(3,)))
        hal.append((x + ln * .4, y - h * .4, h * .55))
    o = []
    if halo:
        o.append("".join(C(x, y, r, FLAME, op=.2, flt="blur14") for x, y, r in hal[::2]))
    o.append(P("".join(layers[0]), FLAME_D, op=.92, flt="glow") + P("".join(layers[1]), FLAME) + P("".join(layers[2]), FLAME_HI))
    return "".join(o)


def _sword_bust(L):
    """Hilt and flames behind his left shoulder (viewer right), head frame."""
    gx, gy = SWORD_AT
    u = (-math.sin(math.radians(SWORD_ANG)), math.cos(math.radians(SWORD_ANG)))     # blade direction
    anchors = [(gx + u[0] * d + dx, gy + u[1] * d + dy, h) for d, dx, dy, h in
               ((16, 14, 0, 52), (44, 16, 2, 66), (70, 22, 0, 56), (30, -16, 4, 40), (62, -10, 6, 46), (92, 26, 2, 42))]
    return _flames(anchors, seed=4) + G(_sword(L, blade=170), gx, gy, 1 / .85, rot=SWORD_ANG) + _flames(anchors[:3], seed=9, halo=False, lean=-.3)


# ------------------------------------------------------------------ uniform details
def _lantern_button(x, y, s=1.0, L=None):
    g_ = _gold(L or LIT_DEFAULTS)
    g = (P("M -3.4,-6.6 Q 0,-10 3.4,-6.6 Z", g_["b"], stroke=LINE, sw=.9) + P("M -4.4,-6.4 L 4.4,-6.4 L 5.2,4.4 L -5.2,4.4 Z", g_["b"], stroke=LINE, sw=1.0)
         + P("M -2,-4.2 L 2,-4.2 L 2.4,2.2 L -2.4,2.2 Z", FLAME) + P("M -5.6,4.4 L 5.6,4.4 L 4.4,7.2 L -4.4,7.2 Z", g_["s"], stroke=LINE, sw=.9)
         + P("M -3.6,-5.6 L -4.2,3.4", stroke=g_["h"], sw=1, op=.9))
    return G(g, x, y, s)


def _trim(pts, L, w=4.0, op=1.0):
    """Gold braid along a curve."""
    g_ = _gold(L)
    return (tline(pts, w, g_["b"], "even", op=op) + tline([(x + .2, y + w * .32) for x, y in pts], w * .3, g_["s"], "even", op=.85)
            + tline([(x - .2, y - w * .3) for x, y in pts], w * .22, g_["h"], "even", op=.9))


def _fur(center, w, L, seed=3, tufts=True):
    """Fur trim along a polyline: a soft band with a tufted, scalloped edge and a few hair strokes."""
    ft = _furt(L)
    rnd = random.Random(seed)
    c = resample(spline_pts(center, n=8), max(6, int(poly_len(center) / 11)))
    ns = _nrm(c)
    n = len(c) - 1
    left, right = [], []
    for i, (p, q) in enumerate(zip(c, ns)):
        k = .62 + .38 * math.sin(math.pi * min(1, max(0, i / n)) ** .8) if i in (0, n) else 1.0
        a = (1.0 if i % 2 else .7) * k
        left.append(vadd(p, vmul(q, w / 2 * a * rnd.uniform(.9, 1.12))))
        right.append(vsub(p, vmul(q, w / 2 * (1.7 - a) * k * rnd.uniform(.9, 1.12))))
    d = spline(left + right[::-1], closed=True, tension=1.15)
    o = [outline(d, 1.0), P(d, ft["b"]), clip_to(d, crescent(d, (5, 4), ft["s"], .9))]
    if tufts:
        marks = []
        for i in range(1, n, 1):
            p, q = c[i], ns[i]
            t = vnorm(vsub(c[i + 1], c[i - 1]))
            for f in (-.22, .26):
                a_ = vadd(p, vmul(q, w * f))
                marks.append(taper([a_, vadd(a_, vadd(vmul(t, 5.5), vmul(q, 1.5)))], 1.3, "tail", k=3))
        o.append(clip_to(d, P("".join(marks), ft["o"], op=.6)))
    o.append(P(d, stroke=LINE, sw=1.5))
    return "".join(o), d


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .45)])}</defs>" + R(-200, 180, 400, 100, f"url(#{gid})"))


def _neck_layers(F, sk, L, X, nsvg, nd):
    """Head-frame pieces around the neck shared by bust and figure: back (crimson collar lining), neck,
    front (black standing collar, gold piping, two small lantern pins)."""
    bk, cr, g_ = _black(L), _crim(L), _gold(L)
    o = dict(back="", neck=nsvg, front="")
    o["back"] = P(spline([(-33, 72), (-21, 65), (0, 63), (21, 65), (33, 72), (36, 94), (-36, 94)], closed=True), cr["s"], stroke=LINE, sw=1.6)
    col = spline([(-34, 74), (-27, 80), (-14, 88), (-4, 93), (0, 101), (4, 93), (14, 88), (27, 80), (34, 74), (37, 88), (38, 103),
                  (22, 110), (0, 113), (-22, 110), (-38, 103), (-37, 88)], closed=True, corners=(0, 4, 8))
    f = [P(col, bk["b"], stroke=LINE, sw=1.9),
         clip_to(col, crescent(col, (7, 3), bk["o"], .9) + tline([(-34, 86), (-24, 96), (-8, 104)], 5, bk["h"], op=.7)
                 + _trim([(-33, 76.5), (-26, 82.5), (-13.5, 90.5), (-3.5, 96)], L, 3.2) + _trim([(3.5, 96), (13.5, 90.5), (26, 82.5), (33, 76.5)], L, 3.2)
                 + tline([(-37, 104), (-22, 109), (0, 112), (22, 109), (37, 104)], 2.4, cr["b"], "even")),
         tline([(0, 100), (0, 113)], 1.2, LINE),
         _lantern_button(-22, 97, .6, L) + _lantern_button(22, 97, .6, L),
         rim_light([col], L, occl=[nd], op=.85, half=0)]
    o["front"] = "".join(f)
    return o


CAPE_B = [(-10, 106), (-28, 97), (-64, 96), (-112, 108), (-152, 132), (-170, 172), (-178, 226), (-180, 278), (-62, 278), (-54, 230),
          (-40, 172), (-22, 126)]


def _bust_torso(F, sk, L, X):
    """Coat, crimson plastron, baldric, epaulette and the fur-lined half-cape (head frame, to y=270)."""
    B = bust_base(F, sk, L, "m", nw=22, skin=False)
    bd = B["body_d"]
    bk, cr, g_ = _black(L), _crim(L), _gold(L)
    o = [outline(bd, 1.3), P(bd, bk["b"])]
    sh = [soft_light(bd, L, (-180, 80, 360, 200), .2, .3, .05, .7), crescent(bd, (22, 6), bk["o"], .9)]
    ax = B["arm_x"]
    sh.append(tline([(ax + 8, 152), (ax - 2, 206), (ax - 4, 278)], 1.5, LINE, op=.9) + tline([(ax + 5, 154), (ax - 5, 208), (ax - 7, 278)], 2.2, bk["h"], op=.7))
    sh.append(fold_fan((ax - 3, 174), 122, 3, 34, 26, bk["h"], 2.4, seed=4, op=.5))
    sh.append(tline([(96, 132), (132, 150), (154, 190)], 7, bk["h"], op=.45))
    # crimson plastron with gold piping
    pl = spline([(-34, 104), (34, 104), (50, 150), (42, 278), (-42, 278), (-50, 150)], closed=True, corners=(0, 1, 3, 4), tension=.6)
    sh.append(P(pl, cr["b"], stroke=LINE, sw=1.7) + clip_to(pl, crescent(pl, (10, 3), cr["s"], .9)
              + tline([(-30, 110), (-40, 150), (-34, 278)], 7, cr["h"], op=.25)
              + tline([(0, 112), (-.5, 278)], 1.4, cr["o"], "even")))
    sh.append(_trim([(-33, 108), (-47, 150), (-40, 278)], L, 3.2) + _trim([(33, 108), (47, 150), (40, 278)], L, 3.2))
    o.append(clip_to(bd, "".join(sh)))
    for y in (136, 178, 220, 262):
        k = (y - 104) / 46 if y < 150 else 1 - (y - 150) / 128 * .18
        xb = 34 + 13 * min(1, k) - 13 if y < 150 else 47 * k - 13
        o.append(_lantern_button(-xb, y, .92, L) + _lantern_button(xb, y, .92, L))
    # epaulette on his left shoulder (viewer right)
    ep = spline([(60, 103), (96, 108), (130, 124), (134, 137), (98, 127), (60, 118)], closed=True, corners=(0, 2, 3, 5), tension=.6)
    o.append(P(ep, cr["b"], stroke=LINE, sw=1.6) + clip_to(ep, crescent(ep, (6, 4), cr["s"], .9)) + _trim([(62, 105.5), (96, 110.5), (129, 126)], L, 3.0)
             + "".join(tline([(x, y), (x + 1.5, y + 10)], 2.2, g_["b"], "tail") for x, y in ((104, 128), (111, 130), (118, 132), (125, 134), (131, 136)))
             + C(72, 111, 3.2, g_["b"], stroke=LINE, sw=1))
    # baldric: the strap that carries Cinderbrand
    st = [(98, 110), (40, 172), (-64, 280)]
    lw = tint(LEATHER, L, .5)
    o.append(clip_to(bd, tline(st, 17, LINE, "even") + tline(st, 14, lw, "even") + tline([(x - 3, y - 4) for x, y in st], 1.5, light(lw, .3), "even", op=.7)
                     + seam([(x + 3.4, y + 4) for x, y in st], light(lw, .4), 1, "3 3", .7)))
    o.append(G(R(-9, -7, 18, 14, g_["b"], rx=2, stroke=LINE, sw=1.4) + R(-5, -3.4, 10, 6.8, lw, rx=1) + P("M -7,-5 L -7,4", stroke=g_["h"], sw=1.1), 52, 160, rot=-47))
    o.append(rim_light([bd], L, op=.9, half=0))
    # half-cape over his right shoulder (viewer left): crimson, fur along the collar and front edge
    cd = spline(CAPE_B, closed=True, corners=(0, 7, 8))
    o.append(outline(cd, 1.2) + P(cd, cr["b"]) + clip_to(cd, crescent(cd, (14, 4), cr["s"], .85) + soft_light(cd, L, (-200, 90, 200, 200), .3, .3, .1, .7)
             + fold((-116, 114), (-146, 270), 5, cr["s"], .05, .9) + fold((-86, 104), (-100, 272), 4, cr["s"], -.04, .8)
             + fold((-146, 136), (-172, 262), 5, cr["o"], .06, .6) + fold((-134, 124), (-126, 240), 2.2, cr["h"], .03, .5))
             + P(cd, stroke=LINE, sw=1.9))
    fur, fd = _fur([(-108, 104), (-66, 92), (-30, 96), (-14, 112), (-30, 150), (-46, 200), (-58, 282)], 25, L, seed=5)
    o.append(fur)
    # chain from the cape's clasp across to the epaulette
    o.append(cord([(-26, 132), (10, 150), (52, 138), (72, 112)], g_["b"], 2.2, g_["h"]))
    o.append(C(-26, 132, 5.4, g_["b"], stroke=LINE, sw=1.2) + C(-27.4, 130.6, 1.8, g_["h"], op=.9))
    o.append(_bust_fade(bd))
    return "".join(o), B


# ------------------------------------------------------------------ armour look (variant="armor")
PLATE_STEEL = "#8c93a4"
ARM_STEEL = None


def _steel(L):
    b = tint(PLATE_STEEL, L, .45)
    return dict(b=b, s=mix(mix(b, "#2a2e44", .5), L["shade"], .1), o=mix(b, "#10121e", .72), h=mix(b, "#f2f4ff", .5))


def _scar(F, sk, L):
    """Scar through his left eyebrow (viewer right): a pale ridge cutting across the brow, with a gap in the hair of the brow."""
    ey, ix = F["eye_y"], F["ix"]
    sc = mix("#c0605e", sk["b"], .25)
    pts = [(ix + 6, ey - 25), (ix + 14, ey - 13), (ix + 23, ey - 1)]
    return tline([(x, y) for x, y in pts], 4.4, sk["b"], "lens", op=.9) + tline(pts, 2.8, sc, "lens", op=1) + tline([(x - 1.2, y - .6) for x, y in pts], .8, "#fff0e6", "lens", op=.7)


def _dent(x, y, r, st, rot=0):
    return G(E(0, 0, r, r * .7, st["s"], op=.8) + P(f"M {-r:.1f},0 Q 0,{-r * .8:.1f} {r:.1f},0", stroke=st["h"], sw=1.2, op=.8) + P(f"M {-r:.1f},1 Q 0,{r * .8:.1f} {r:.1f},1", stroke=st["o"], sw=1.0, op=.5), x, y, 1, rot=rot)


def _neck_layers_armor(F, sk, L, X, nsvg, nd):
    st = _steel(L)
    g = dict(back="", neck=nsvg)
    g["back"] = P(spline([(-30, 74), (-18, 68), (0, 66), (18, 68), (30, 74), (34, 96), (-34, 96)], closed=True), "#3a3034", stroke=LINE, sw=1.6)
    f = []
    for y, w in ((82, 34), (96, 44), (108, 54)):
        d = spline([(-w, y - 9), (0, y - 11), (w, y - 9), (w + 5, y + 6), (0, y + 9), (-w - 5, y + 6)], closed=True, corners=(0, 2, 3, 5), tension=.6)
        f.append(P(d, st["b"], stroke=LINE, sw=1.7) + clip_to(d, crescent(d, (5, 4), st["s"], .9) + tline([(-w + 6, y - 6), (0, y - 8), (w - 6, y - 6)], 1.6, st["h"], "lens", op=.9)))
    f.append(rim_light([spline([(-54, 80), (54, 80), (60, 114), (-60, 114)], closed=True)], L, occl=[nd], op=.7, half=0))
    g["front"] = "".join(f)
    return g


def _pauldron_plain(x0, y0, side, L, s=1.0):
    st = _steel(L)
    o = []
    for k, (rx, ry, dy) in enumerate(((56, 36, 0), (50, 26, 22))):
        d = spline([(-rx, dy + 8), (-rx * .7, dy - ry * .9), (0, dy - ry), (rx * .7, dy - ry * .9), (rx, dy + 8), (rx * .6, dy + ry * .5), (0, dy + ry * .6), (-rx * .6, dy + ry * .5)], closed=True, corners=(0, 4), tension=.55)
        o.append(P(d, st["b"], stroke=LINE, sw=1.9) + clip_to(d, crescent(d, (7, 5), st["s"], .9) + tline([(-rx * .6, dy - ry * .7), (0, dy - ry * .85), (rx * .5, dy - ry * .7)], 2.2, st["h"], "lens", op=.8)))
    o.append(_dent(-12, -12, 7, st, 20) + _dent(16, 14, 5, st, -30))
    return G("".join(o), x0, y0, s)


def _armband(pts, L, w=22):
    cr, g_ = _crim(L), _gold(L)
    a = tline(pts, w + 3, LINE, "even") + tline(pts, w, cr["b"], "even")
    a += tline([(x - 1, y - w * .28) for x, y in pts], 2.6, cr["h"], "lens", op=.7) + tline([(x + 1, y + w * .3) for x, y in pts], 3, cr["s"], "lens", op=.8)
    a += tline([(x, y - w * .5) for x, y in pts], 1.6, g_["b"], "even") + tline([(x, y + w * .5) for x, y in pts], 1.6, g_["b"], "even")
    return a


def _bust_armor(F, sk, L, X, nsvg, nd):
    B = bust_base(F, sk, L, "m", nw=22, skin=False, neck_svg=nsvg, neck_d=nd)
    bd = B["body_d"]
    st = _steel(L)
    lw = tint(LEATHER, L, .5)
    o = [outline(bd, 1.3), P(bd, "#2a2630")]
    cu = spline([(-92, 128), (-40, 106), (0, 102), (40, 106), (92, 128), (98, 280), (-98, 280)], closed=True, corners=(0, 4, 5, 6), tension=.6)
    ins = [crescent(cu, (8, 4), st["s"], .9), soft_light(cu, L, (-90, 102, 180, 180), .2, .3, .1, .6),
           tline([(0, 108), (0, 280)], 2.2, st["o"], "even", op=.7), tline([(-60, 124), (-14, 110)], 3, st["h"], "lens", op=.8),
           tline([(-70, 220), (70, 220)], 2.0, st["o"], "even", op=.5)]
    o.append(P(cu, st["b"], stroke=LINE, sw=1.8) + clip_to(cu, "".join(ins)))
    o.append(_dent(-40, 170, 12, st, 10) + _dent(46, 232, 9, st, -20) + _dent(-62, 252, 7, st, 30))
    o.append(P("M -34,150 L 34,150", stroke=st["o"], sw=1.2, op=.5))
    o.append(_pauldron_plain(-132, 152, -1, L, 1.1) + _pauldron_plain(132, 152, 1, L, 1.1))
    # the cape's last scrap: a crimson armband on his right upper arm (viewer left)
    o.append(clip_to(bd, _armband([(-170, 212), (-150, 216), (-130, 214)], L, 24)))
    # strap of Cinderbrand across the cuirass
    stp = [(98, 110), (40, 172), (-64, 280)]
    o.append(clip_to(bd, tline(stp, 15, LINE, "even") + tline(stp, 12, lw, "even") + tline([(x - 3, y - 4) for x, y in stp], 1.4, light(lw, .3), "even", op=.7)))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o)


def _fig_body_armor(J, X, L, sk):
    """Armoured figure via the shared supporting-cast engine: plain dented steel, crimson armband, Cinderbrand's strap."""
    from cast.unlit import Person
    global ARM_STEEL
    if ARM_STEEL is None:
        def arms(J_):
            shL, shR = J_["sh"][-1], J_["sh"][1]
            Hh = J_["H"]
            wrL = (shL[0] - 9, shL[1] + 262)
            wrR = (J_["waist"][1][0] + 30, J_["waist"][1][1] + 6)
            return dict(elL=(shL[0] - 16, shL[1] + 154), wrL=wrL, poseL="relaxed", elR=(shR[0] + 74, shR[1] + 112), wrR=wrR, poseR="fist", rotL=-3, rotR=-10)

        def torso_deco(J_, T, L_, ct, hem_y):
            st_ = _steel(L_)
            px, py = J_["pit"]
            cx_w = (J_["waist"][-1][0] + J_["waist"][1][0]) / 2
            wy = (J_["waist"][-1][1] + J_["waist"][1][1]) / 2
            cx_h = (J_["hip"][-1][0] + J_["hip"][1][0]) / 2
            o = [tline([(px, py + 6), (cx_w, wy)], 2.0, st_["o"], "even", op=.7), _dent(px - 26, py + 60, 11, st_, 10), _dent(cx_w + 30, wy - 40, 8, st_, -20)]
            lw = tint(LEATHER, L_, .5)
            belt = [(J_["waist"][-1][0] - 6, wy + 2), (cx_w, wy + 8), (J_["waist"][1][0] + 6, wy + 3)]
            o.append(tline(belt, 11, LINE, "even") + tline(belt, 8.4, lw, "even"))
            for k in range(-3, 4):
                o.append(tline([(cx_h + k * 26, wy + 40), (cx_h + k * 30, hem_y)], 1.6, ct["o"], "even", op=.5))
            st2 = [(J_["sh"][1][0] - 6, J_["sh"][1][1] - 12), (px + 34, py + 52), (cx_w - 20, wy - 6), (J_["pelvis"][-1][0] - 18, J_["pelvis"][-1][1] + 18)]
            o.append(tline(st2, 13, LINE, "even") + tline(st2, 10.4, lw, "even"))
            return "".join(o)

        def sleeve_deco(S, side, L_, st_):
            gd = _steel(L_)
            o = [tline([vadd(S["axis"](1.0), (-24, 0)), vadd(S["axis"](1.0), (24, 0))], 7, gd["h"], "even", op=.6) + tline([vadd(S["axis"](1.0), (-24, 4)), vadd(S["axis"](1.0), (24, 4))], 3, gd["o"], "even", op=.6)]
            if side < 0:
                o.append(_armband([vadd(S["axis"](.62), (-24, 0)), S["axis"](.62), vadd(S["axis"](.62), (24, 0))], L_, 22))
            return "".join(o)

        def leg_deco(TL, J_, side, L_, tr):
            st_ = _steel(L_)
            kn = J_["knee"][side]
            return (P(f"M {kn[0] - 22:.1f},{kn[1] - 6:.1f} Q {kn[0]:.1f},{kn[1] - 22:.1f} {kn[0] + 22:.1f},{kn[1] - 6:.1f} Q {kn[0]:.1f},{kn[1] + 16:.1f} {kn[0] - 22:.1f},{kn[1] - 6:.1f} Z", st_["b"], stroke=LINE, sw=1.6)
                    + _dent(kn[0] + 4, kn[1] - 4, 4, st_) + tline([TL["axis"](1.1), TL["axis"](1.9)], 3, st_["h"], "lens", op=.35))
        ARM_STEEL = Person(dict(
            skin=SKIN, iris=IRIS, face=dict(arch="teen_m"), eye=("sharp", {}), hair=None, hair_col=HAIR, hair_hi=HAIR_HI, brow=BROW, cloth="#8c93a4", cloth_hi="#f0f2ff",
            sleeve="#8c93a4", build="m", heads=7.5, scale=1.04, sheen=.3, trouser="#7a8094", shoe="#2a2430", shoe_kind="boot", ease=5, chest_k=1.04, flare=6, coat_len=.3,
            arms=arms, torso_deco=torso_deco, sleeve_deco=sleeve_deco, leg_deco=leg_deco, glove=True, skin_hand=GLOVE, hand_s=.9, arm_k=.96, sleeve_ease=3.4, cuff=12.5,
            leg_k=.98, hem=17, leg_ease=4))
    return ARM_STEEL.fig_body(J, X, L, sk)


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = _hair_tones(L, X.get("wet"))
    F = _face()
    Pm = eye_params("sharp", **EYE)
    Pm["lid"] += X.get("_lid", 0)
    arm = X.get("_armor", False)
    Hh = _hair(X.get("wet"), arm)
    nsvg, nd = neck(F, sk, L, 22, 24, 118, scm=7)
    ears = [ear(s_, F, sk, L, 1.02) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = (_neck_layers_armor if arm else _neck_layers)(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"])
    out["torso"] = (_bust_armor(F, sk, L, X, nsvg, nd) if arm else _bust_torso(F, sk, L, X)[0]) if body else ""
    out["sword"] = _sword_bust(L) if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, _soft(-ex - 5, et + 4, 11, 10, "#ff8a78", .3) + _soft(ex + 5, et + 4, 11, 10, "#ff8a78", .3)))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_hoop(F, L))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L))
    if arm:
        o.append(_scar(F, sk, L))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


def _expr(expr, variant=None):
    """Signature default: a confident, slightly lopsided smirk under lazy lids, one brow cocked.
    Keys the caller passes always win."""
    arm = variant == "armor"
    X = norm_expr(expr, brow=None, mouth="flat" if arm else "smirk")
    given = expr or {}
    X["_lid"] = (.2 if arm else .1) if given.get("eyes") is None else 0.0
    X["_armor"] = arm
    if arm and given.get("brow") is None:
        X["brow"] = "flat"
    return X


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~74, hair top ~-123. body=True draws the bust to y=270 with the
    flaming hilt behind his left shoulder. part: "all" | "back" (hair behind the head) | "front"."""
    X = _expr(expr, variant)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    back = H["back"]
    if part == "back":
        return back
    front = (H["sword"] + H["nback"] + H["neck"] + H["torso"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else back + front


# ------------------------------------------------------------------ figure
def _lf(a, b, t):
    return a + (b - a) * t


def _hf(J, svg):
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _ang(a, b):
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
    w0 = prof[0][1]
    for (ua, wa), (ub, wb) in zip(prof, prof[1:]):
        if ua <= u0 <= ub:
            w0 = wa + (wb - wa) * (u0 - ua) / (ub - ua)
    return [(u0, w0 * k + ease)] + [(u, w * k + ease) for u, w in prof if u > u0 + .03]


def _across(S, u, wo, wi, side):
    a, n = S["axis"](u), vperp(S["tangent"](u))
    return vadd(a, vmul(n, -side * wo)), vadd(a, vmul(n, side * wi))


def _boot(J, side, L):
    """Tall black riding boot: shaped shaft from below the knee, crimson-lined folded cuff, gold ankle strap."""
    bk, cr, g_ = _black(L), _crim(L), _gold(L)
    hip, kn, an = J["hip"][side], J["knee"][side], J["ankle"][side]
    u0, s = 1.04, 1.25
    gy = 965 + (J["H"] * .025 if side != J["weight"] else 0)
    ax = an[0] + side * 3
    po = [q for q in _prof_from(LEG_OUT, u0, .95, 3.5) if q[0] < 1.9] + [(2, 12.6)]
    pi = [q for q in _prof_from(LEG_IN, u0, .95, 3.5) if q[0] < 1.8] + [(2, 12.0)]
    S = limb([hip, kn, (ax, gy - 36 * s - 6)], po, pi, side)
    foot = shoe(ax, gy - 36 * s, side, "boot", mix(BOOT, "#4a3238", .35), s, L, height=0)
    o = [foot]
    det = [crescent(S["d"], (8, 0), bk["o"], .95),
           tline([S["axis"](u0 + .1), vadd(S["axis"](1.3), (-side * 5, 0)), vadd(S["axis"](1.85), (-side * 2, 0))], 5.0, bk["hh"], "lens", op=.7),
           fold(vadd(kn, (-13, 6)), vadd(kn, (11, 10)), 2.0, bk["o"], .12, .8),
           fold(vadd(an, (-12, -38)), vadd(an, (10, -30)), 2.4, bk["o"], .15, .85), fold(vadd(an, (12, -24)), vadd(an, (-8, -16)), 2.2, bk["o"], -.15, .7)]
    o.append(P(S["d"], bk["b"], stroke=LINE, sw=2) + clip_to(S["d"], "".join(det)))
    a0, a1 = _across(S, 1.95, 13.0, 12.4, side)
    o.append(tline([a0, vadd(lerp(a0, a1, .5), (0, 2)), a1], 4.0, g_["b"], "even") + tline([vadd(a0, (0, 2)), vadd(lerp(a0, a1, .5), (0, 4)), vadd(a1, (0, 2))], 1.1, g_["s"], "even")
             + C(lerp(a0, a1, .3)[0], lerp(a0, a1, .3)[1] + 1.4, 2.1, g_["h"], stroke=LINE, sw=.8))
    t0 = _across(S, u0 - .13, 24.5, 0, side)[0]
    t1 = _across(S, u0 + .03, 0, 21.6, side)[1]
    b0, b1 = _across(S, u0 + .08, 23.6, 21.2, side)
    cuff = spline([t0, vadd(lerp(t0, t1, .5), (0, -3)), t1, b1, vadd(lerp(b0, b1, .5), (0, 3)), b0], closed=True, corners=(0, 2, 3, 5))
    o.append(P(cuff, cr["b"], stroke=LINE, sw=1.9) + clip_to(cuff, crescent(cuff, (7, 0), cr["s"], .9)
             + _trim([vadd(t0, (0, 3.6)), vadd(lerp(t0, t1, .5), (0, .8)), vadd(t1, (0, 3.6))], L, 3.6)))
    return "".join(o), [S["d"], cuff]


def _fig_sword(J, L):
    """Cinderbrand across his back: hilt over his left shoulder (viewer right), blade down behind him to the viewer's lower left."""
    hs = J["hs"]
    shR = J["sh"][1]
    gx, gy = shR[0] - 14 * hs, shR[1] - 47 * hs
    sg = hs / .85 * 1.3
    # one sword carried diagonally across the back: hilt over the viewer-right shoulder, tip hidden behind the viewer-left hip
    tgt = vadd(J["pelvis"][-1], (16 * hs, -6 * hs))
    dv = vsub(tgt, (gx, gy))
    W = vlen(dv) + 8 * hs
    ang = math.degrees(math.atan2(-dv[0], dv[1]))
    blade = W / sg
    u = (-math.sin(math.radians(ang)), math.cos(math.radians(ang)))
    k = W / 575.0
    anchors = [(gx + u[0] * d * k + dx, gy + u[1] * d * k + dy, h) for d, dx, dy, h in
               ((150, 12, 0, 70), (215, 10, 4, 84), (285, 12, 2, 92), (350, 10, 0, 86), (415, 12, 2, 80), (480, 10, 0, 70), (540, 8, 2, 58),
                (180, -14, 4, 52), (320, -14, 4, 58), (450, -12, 4, 50), (60, 18, 0, 48), (100, -10, 0, 44),
                (40, 30, 0, 96), (100, 44, -2, 104), (170, 62, 0, 96), (250, 70, 4, 84), (400, -44, 0, 84), (470, -50, 2, 100), (540, -46, 2, 92), (575, -30, 6, 70))]
    return _flames(anchors, seed=4) + G(_sword(L, blade=blade), gx, gy, sg, rot=ang) + _flames(anchors[:6:2], seed=9, halo=False, lean=-.3), (gx, gy)


def _fig_body(J, X, L, sk):
    H = J["H"]
    bk, cr, g_ = _black(L), _crim(L), _gold(L)
    lw = tint(LEATHER, L, .5)
    px, py = J["pit"]
    o = []
    hem_y = J["crotch"][1] + H * .2
    T = torso_shape(J, ease=3, k=1.0, waist_k=.9, hem_y=hem_y, hem_flare=7)
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    # --- legs
    legs, boots, bsv = [], [], []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=.96, ease=3.5, hem=17, end=1.9)
        legs.append(TL["d"])
        kn = J["knee"][side]
        thigh = f"M -400,300 H 400 V {kn[1] + 30:.1f} H -400 Z"
        det = [crescent(TL["d"], (9, 0), bk["o"], .9),
               tline([vadd(TL["axis"](.2), (-side * 6, 0)), vadd(TL["axis"](.9), (-side * 5, 0))], 5, bk["h"], "lens", op=.6),
               tline([vadd(TL["axis"](.1), (side * 18, 0)), vadd(TL["axis"](.9), (side * 14, 0))], 3.4, cr["b"], "even", op=.95),
               fold(vadd(kn, (-12, -24)), vadd(kn, (10, -4)), 2.4, bk["o"], .12, .8), fold(vadd(TL["axis"](.3), (-side * 6, -6)), vadd(TL["axis"](.62), (side * 4, 6)), 2.2, bk["s"], .1, .7)]
        o.append(clip_to(thigh, P(TL["d"], bk["b"], stroke=LINE, sw=2) + clip_to(TL["d"], "".join(det))))
    for side in (-1, 1):
        b, ds = _boot(J, side, L)
        o.append(b)
        boots += ds
    o.append(rim_light(boots + legs, L, op=.9, up=.15, half=J["hip"][1][0]))
    # --- arm geometry
    hs_ = .9
    shL, shR = J["sh"][-1], J["sh"][1]
    wrL = (shL[0] - 9, shL[1] + 262)
    elL = (shL[0] - 16, shL[1] + 154)
    wrR = (J["waist"][1][0] + 30, J["waist"][1][1] + 6)
    elR = (shR[0] + 74, shR[1] + 112)
    SLv = {-1: sleeve(shL, elL, wrL, -1, k=.94, ease=2.8, cuff=12.5), 1: sleeve(shR, elR, wrR, 1, k=.94, ease=2.8, cuff=12.5)}
    # --- coat
    body = [P(T["d"], bk["b"]), crescent(T["d"], (22, 4), bk["o"], .9), soft_light(T["d"], L, (-150, 190, 300, 300), .16, .25, .1, .6)]
    # crimson plastron with gold piping, down to the belt
    pl = spline([(px - 17, py + 6), (px + 17, py + 6), (cx_w + 24, wy - 6), (cx_w - 24, wy - 6)], closed=True, corners=(0, 1, 2, 3), tension=.5)
    body.append(P(pl, cr["b"]) + clip_to(pl, crescent(pl, (8, 2), cr["s"], .9) + tline([(px - 8, py + 20), (cx_w - 8, wy - 12)], 6, cr["h"], op=.3)
                + tline([(px, py + 8), (cx_w, wy - 6)], 1.3, cr["o"], "even")))
    body.append(_trim([(px - 17, py + 8), (cx_w - 24, wy - 6)], L, 2.8) + _trim([(px + 17, py + 8), (cx_w + 24, wy - 6)], L, 2.8))
    # chest folds, side seams
    body.append(fold((px - 34, py + 60), (cx_w - 26, wy - 30), 2.6, bk["s"], .08, .7) + fold((px + 38, py + 58), (cx_w + 28, wy - 26), 2.6, bk["o"], -.08, .6)
                + fold((cx_w - 30, wy - 8), (cx_w - 10, wy - 28), 2.2, bk["s"], .1, .6) + fold((cx_w + 30, wy - 8), (cx_w + 10, wy - 26), 2.2, bk["o"], -.1, .5)
                + tline([(T["right"][5][0] - 6, T["right"][5][1]), (cx_w + 34, wy)], 5, bk["h"], "lens", op=.35))
    # skirt: split at the front, crimson lining flashing in the opening, gold hem
    sk_top = wy + 8
    for side in (-1, 1):
        pe = J["pelvis"][side]
        body.append(fold((pe[0] - side * 4, sk_top + 14), (pe[0] - side * 12, hem_y - 6), 3.2, bk["o"] if side > 0 else bk["s"], side * .06, .8)
                    + fold((pe[0] + side * 22, sk_top + 10), (pe[0] + side * 30, hem_y - 8), 2.6, bk["s"], -side * .05, .6))
    open_ = spline([(cx_h - 3, sk_top + 6), (cx_h + 3, sk_top + 6), (cx_h + 22, hem_y + 4), (cx_h - 22, hem_y + 4)], closed=True, corners=(0, 1, 2, 3), tension=.4)
    body.append(P(open_, cr["s"]) + clip_to(open_, tline([(cx_h + 6, sk_top + 10), (cx_h + 12, hem_y)], 8, cr["o"], op=.8)))
    body.append(tline([(cx_h - 3, sk_top + 6), (cx_h - 22, hem_y + 4)], 1.5, LINE, "even") + tline([(cx_h + 3, sk_top + 6), (cx_h + 22, hem_y + 4)], 1.5, LINE, "even"))
    body.append(tline([(T["left"][-1][0] - 4, hem_y - 4), (cx_h - 22, hem_y - 3)], 3.6, cr["b"], "even", op=.9) + tline([(cx_h + 22, hem_y - 3), (T["right"][-1][0] + 4, hem_y - 4)], 3.6, cr["b"], "even", op=.9))
    o.append(outline(T["d"], 1.3) + P(T["d"], bk["b"]) + clip_to(T["d"], "".join(body)) + P(T["d"], stroke=LINE, sw=2.1))
    # lantern buttons on the plastron
    o.append(tline([(px, py + 8), (cx_w, wy - 6)], 1.4, LINE, "even", op=.8))
    for i in range(4):
        t_ = (i + .55) / 4.2
        o.append(_lantern_button(_lf(px, cx_w, t_) - 9.5, _lf(py + 14, wy - 12, t_), .6, L) + _lantern_button(_lf(px, cx_w, t_) + 9.5, _lf(py + 14, wy - 12, t_), .6, L))
    # belt
    belt = [(T["left"][6][0] - 4, wy + 2), (cx_w, wy + 8), (T["right"][6][0] + 4, wy + 3)]
    o.append(tline(belt, 12.5, LINE, "even") + tline(belt, 9.8, lw, "even") + tline([(x, y - 3) for x, y in belt], 1.2, light(lw, .3), "even", op=.7))
    o.append(G(R(-9, -8, 18, 16, g_["b"], rx=2, stroke=LINE, sw=1.5) + R(-4.8, -4, 9.6, 8, lw, rx=1) + P("M -7,-6 L -7,5", stroke=g_["h"], sw=1.1), cx_w, wy + 8))
    # baldric
    st = [(shR[0] - 6, shR[1] - 12), (px + 34, py + 52), (cx_w - 20, wy - 6), (J["pelvis"][-1][0] - 18, J["pelvis"][-1][1] + 18)]
    o.append(clip_to(T["d"], tline(st, 14, LINE, "even") + tline(st, 11.6, lw, "even") + tline([(x - 2.6, y - 3) for x, y in st], 1.3, light(lw, .3), "even", op=.7)
                     + seam([(x + 3, y + 3) for x, y in st], light(lw, .4), 1, "3 3", .7)))
    o.append(G(R(-8, -6, 16, 12, g_["b"], rx=2, stroke=LINE, sw=1.3) + R(-4.4, -3, 8.8, 6, lw, rx=1), *lerp(st[1], st[2], .55), rot=-48))
    # collar stays from the head frame (nfront drawn by the caller); epaulette on his left shoulder (viewer right)
    ex, ey = shR[0] - 2, shR[1] - 6
    ep = spline([(ex - 36, ey + 0), (ex - 6, ey - 1), (ex + 22, ey + 12), (ex + 24, ey + 24), (ex - 4, ey + 17), (ex - 36, ey + 12)], closed=True, corners=(0, 2, 3, 5), tension=.6)
    ep_svg = (P(ep, cr["b"], stroke=LINE, sw=1.6) + clip_to(ep, crescent(ep, (6, 4), cr["s"], .9)) + _trim([(ex - 34, ey + 2), (ex - 6, ey + 1), (ex + 20, ey + 13)], L, 2.8)
              + "".join(tline([(ex - 2 + i * 5.5, ey + 16 + i * 1.8), (ex - 1 + i * 5.5, ey + 25 + i * 1.8)], 2.0, g_["b"], "tail") for i in range(4)))
    # --- arms
    SL = SLv
    for side in (-1, 1):
        S = SL[side]
        el, wr = (elL, wrL) if side < 0 else (elR, wrR)
        lay = [P(S["d"], bk["b"], stroke=LINE, sw=2.0),
               clip_to(S["d"], crescent(S["d"], (8, 2), bk["o"], .92)
                       + tline([S["axis"](.15), S["axis"](.9), S["axis"](1.3)], 5, bk["h"], "lens", op=.5)
                       + fold_fan(vadd(el, (-side * 6, -5)), -90 + side * 55, 3, 22, 34, bk["h"] if side < 0 else bk["s"], 2.0, seed=30 + side, op=.5)
                       + fold(S["axis"](1.15), S["axis"](1.5), 2.0, bk["s"], .1, .7))]
        c0, c1 = _across(S, 1.62, 15.6, 14.8, side)
        d0, d1 = _across(S, 1.97, 12.4, 11.8, side)
        cuff = spline([c0, c1, d1, d0], closed=True, tension=.4, corners=(0, 1, 2, 3))
        lay.append(P(cuff, cr["b"], stroke=LINE, sw=1.7) + clip_to(cuff, crescent(cuff, (6, 2), cr["s"], .9) + _trim([lerp(c0, d0, .2), lerp(c1, d1, .2)], L, 2.8)))
        lay.append(rim_light([S["d"], cuff], L, op=.9, up=.15, half=px) if side > 0 else "")
        o.append(_set_in(T, side, "".join(lay)))
    o.append(ep_svg)
    angL = _ang(elL, wrL)
    o.append(hand(wrL[0], wrL[1], "relaxed", -1, hs_, angL - 3, GLOVE, sk=sk, L=L, glove=True))
    angR = _ang(elR, wrR)
    o.append(hand(wrR[0], wrR[1], "fist", 1, hs_, angR - 10, GLOVE, sk=sk, L=L, glove=True))
    # --- half-cape over his right shoulder (viewer left): crimson, fur along the collar and the front edge
    cp = [(px - 10, py - 4), (px - 34, py - 12), (shL[0] - 4, shL[1] - 16), (shL[0] - 34, shL[1] + 2), (shL[0] - 52, shL[1] + 52), (shL[0] - 60, shL[1] + 130),
          (shL[0] - 64, shL[1] + 196), (px - 70, py + 216), (px - 38, py + 222), (px - 26, py + 200), (px - 14, py + 120), (px - 6, py + 40)]
    cd = spline(cp, closed=True, corners=(0, 6, 7, 8))
    o.append(outline(cd, 1.2) + P(cd, cr["b"]) + clip_to(cd, crescent(cd, (14, 4), cr["s"], .85) + soft_light(cd, L, (-200, 90, 200, 300), .3, .3, .1, .7)
             + fold((shL[0] - 20, shL[1] + 6), (shL[0] - 40, shL[1] + 190), 5, cr["s"], .05, .9) + fold((px - 38, py - 2), (px - 54, py + 210), 4, cr["s"], -.04, .8)
             + fold((shL[0] - 44, shL[1] + 40), (shL[0] - 58, shL[1] + 176), 4.5, cr["o"], .06, .6) + fold((px - 22, py + 30), (px - 32, py + 190), 2.4, cr["h"], .03, .5))
             + P(cd, stroke=LINE, sw=1.9))
    o.append(_trim([(px - 68, py + 213), (px - 40, py + 219), (px - 30, py + 202)], L, 3.6))
    fur, fd = _fur([(shL[0] - 36, shL[1] - 4), (shL[0] - 12, shL[1] - 20), (px - 36, py - 14), (px - 14, py + 8), (px - 20, py + 64), (px - 26, py + 140), (px - 34, py + 214)], 19, L, seed=5)
    o.append(fur)
    o.append(cord([(px - 18, py + 40), (px + 4, py + 60), (px + 28, py + 44), (shR[0] - 14, shR[1] + 4)], g_["b"], 1.9, g_["h"]))
    o.append(C(px - 18, py + 40, 4.6, g_["b"], stroke=LINE, sw=1.1) + C(px - 19.2, py + 38.8, 1.5, g_["h"], op=.9))
    o.append(rim_light([T["d"]] + [SL[1]["d"]], L, op=.9, up=.15, half=px + 20, occl=[]))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965), 7.5 heads: weight on the viewer-left leg, fist on the viewer-right hip, chin lifted,
    Cinderbrand's flaming hilt over his left shoulder. Returns (svg, 1.04)."""
    X = _expr(expr, variant)
    L = norm_lit(lit, rim)
    H0 = contrapposto(heads=7.5)["H"]
    J = contrapposto(heads=7.5, weight=-1, tilt=5.0, sw=H0 * .68, hw=H0 * .52, head_tilt=-3.0)
    Hp = _head_parts(X, L, body=False)
    sw_, gpos = _fig_sword(J, L)
    o = [_hf(J, Hp["back"]), sw_, _hf(J, Hp["nback"]), _hf(J, Hp["neck"])]
    o.append(_fig_body_armor(J, X, L, Hp["sk"]) if X.get("_armor") else _fig_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    return "".join(o), 1.04
