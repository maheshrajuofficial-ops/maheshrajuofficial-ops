"""Juniper "June" Calloway (13): Wren's little sister, engineer. A fearless little mechanic.

Look: short messy copper bob, brass welding goggles pushed up on her forehead (the strap pushes a tuft of
hair up), freckles, amber eyes, a grease smudge on one cheek, an oversized olive work jacket with rolled
sleeves over a dark shirt, a tool belt, big boots, mismatched bandages on her fingers and a huge wrench.
Signature default expression (no eyes / mouth / brow given): a cheeky grin with one fang, one brow cocked.
"""
import math, random
from art import *
from cast.kit import *

READY = False
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#f2d8c4"
HAIR, HAIR_HI = "#c4612b", "#f6b272"
IRIS = "#d08a2a"
BROW = "#7a3a1c"
JACKET, JACKET_IN = "#5e6a3a", "#3f4727"
SHIRT = "#25272f"
BRASS, BRASS_HI, BRASS_D = "#8a6a3a", "#e0bd74", "#4a3418"
GLASS = "#27474c"
LEATHER = "#4a3220"
STEEL = "#9aa4b0"
PANTS = "#3b3631"
BOOT = "#55392a"
BELT = "#7a5230"
GREASE = "#2b2729"
BAND_A, BAND_B = "#f3ead8", "#f2a9a0"     # mismatched bandages: plain and pink

PROFILE = dict(name='Juniper "June" Calloway',
               palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, jacket=JACKET, goggles=BRASS, shirt=SHIRT, boots=BOOT),
               notes="Default = cheeky fang grin, viewer-right brow cocked. mouth='smile' is the same grin. "
                     "Goggles sit pushed up on the forehead; the strap pushes a tuft up at the viewer's right. "
                     "Grease smudge on her right cheek (viewer left). Wrench over her right shoulder (viewer left).")

FACE = dict(arch="young", width=1.0, jaw=1.03, length=1.0)
EYE = dict(w=30, hu=16.2, hl=9.8, slant=1.9, r=13.4, lid=0, lash=3.9, crease=5.2, flick=5.4, lashes=2)


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


# ------------------------------------------------------------------ hair geometry
def _hair(wet=False):
    """Short messy bob: skull dome + choppy nape (back), crown mass, tufts above the goggle strap, side
    locks that frame the cheeks and flick out at jaw level, short bangs that come out under the goggles."""
    W = wet
    H = {}
    H["dome"] = spline([(-54, 34), (-61, 4), (-60, -40), (-52, -76), (-30, -99), (0, -105), (30, -99), (52, -78),
                        (61, -40), (61, 4), (55, 34), (38, 24), (0, 16), (-38, 24)], closed=True)
    H["nape"] = [_cl((-46, 4), (-60, 47), 30, .1, -.14, wet=W), _cl((-32, 10), (-39, 50), 24, .05, -.06, wet=W),
                 _cl((46, 4), (62, 45), 30, .1, -.14, wet=W), _cl((32, 10), (41, 49), 24, .05, -.06, wet=W)]
    H["front"] = spline([(-59, -22), (-61, -52), (-51, -80), (-29, -97), (0, -102), (29, -97), (51, -82), (62, -52),
                         (60, -22), (44, -46), (0, -55), (-44, -46)], closed=True)
    # the crown stays round; two small flyaway flicks + the hair bulging over the strap
    H["top"] = [_cl((-18, -93), (-41, -110), 15, .24, -.2, wet=W), _cl((30, -90), (51, -102), 14, .24, -.1, wet=W),
                _cl((-44, -72), (-66, -66), 18, .24, .16, wet=W, belly=.5), _cl((45, -74), (68, -66), 18, .24, .16, wet=W, belly=.5)]
    # the tuft the strap pushes up (viewer right of the parting)
    H["tuft"] = [_cl((8, -93), (19, -128), 18, -.2, .4, wet=W)]
    # side locks (front layer): fat bob sides that frame the cheeks and flick out at the jaw
    H["side"] = [_cl((-51, -46), (-72, 43), 34, .13, -.24, wet=W, belly=.4), _cl((-50, -48), (-55, 51), 26, .03, .1, wet=W, belly=.4),
                 _cl((53, -46), (73, 39), 32, .13, -.24, wet=W, belly=.4), _cl((51, -48), (58, 48), 23, .04, .08, wet=W, belly=.4)]
    # short choppy bangs: roots hide under the goggles
    H["bangs"] = [_cl((-24, -64), (-47, -12), 23, .12, .04, wet=W), _cl((-10, -66), (-25, -9), 24, .07, .1, wet=W),
                  _cl((7, -66), (7, -25), 17, .02, .12, wet=W), _cl((15, -66), (23, -13), 21, .02, .1, wet=W),
                  _cl((28, -62), (46, -15), 19, .12, .0, wet=W)]
    H["loose"] = [_cl((-32, -42), (-38, -6), 4.2, .06, -.1, wet=W), _cl((-62, 6), (-76, 30), 7, .1, -.3, wet=W),
                  _cl((64, 6), (77, 28), 6.5, .1, -.3, wet=W)]
    H["flow"] = (2, -110)
    return H


def _hair_back(Hh, hr, L, occl=()):
    back = mix(hr["s"], hr["o"], .55)
    o = [outline([Hh["dome"]] + [c.d for c in Hh["nape"]], 1.5), P(Hh["dome"], back),
         hair_layer(Hh["nape"], mix(hr["b"], hr["s"], .75), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1)),
         rim_light([Hh["dome"]] + [c.d for c in Hh["nape"]], L, occl=occl, op=.8, half=10)]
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
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .4), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>"
             + R(-90, -140, 180, 210, f"url(#{gid})"))
    ring = angel_ring(0, -34, 52, 50, 204, 336, 17, 15, 3.6, mix(hr["b"], hr["ring"], .62), flow=Hh["flow"], seed=7, op=.8, jag=.7)
    ring += angel_ring(-14, -34, 44, 48, 216, 296, 6, 8, 1.9, light(hr["ring"], .35), flow=Hh["flow"], seed=4, op=.75, band=False)
    # a second soft sheen on the bob sides
    sheen = (tline([(-62, 0), (-66, 14), (-64, 28)], 5, hr["ring"], op=.35) + tline([(-52, 4), (-55, 18), (-53, 30)], 3, hr["ring"], op=.3)
             + tline([(60, 2), (65, 14), (64, 26)], 3.4, hr["ring"], op=.22))
    o.append(clip_to(mass, shade + ring + sheen))
    for c in Hh["side"] + Hh["bangs"]:
        o.append(clump_strands(c, hr["strand"], (-.25,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["side"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["side"], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ goggles
def _strap(L):
    """Leather strap from the goggle cups around the head (over the hair)."""
    t = cloth_tones(LEATHER, L, .25)
    o = []
    for s_ in (-1, 1):
        c = [(s_ * 34, -55), (s_ * 48, -52), (s_ * 58, -45), (s_ * 63, -36)]
        d = taper(c, 10.5, "even")
        o.append(P(d, t["b"], stroke=LINE, sw=1.5) + clip_to(d, tline([(x, y + 3.2) for x, y in c], 4, t["s"], "even", op=.9)
                                                              + tline([(x, y - 3) for x, y in c], 1.2, t["h"], "even", op=.6)))
        o.append(seam([(x, y - .4) for x, y in c[1:]], light(t["b"], .45), .8, "2.2 2", .7))
    # buckle on the viewer's left
    o.append(G(R(-4, -6.5, 8, 13, tint(BRASS, L, .4), rx=1.6, stroke=LINE, sw=1.1) + R(-1.6, -4, 3.2, 8, t["s"], rx=1), -53, -48.5, rot=-36))
    return "".join(o)


def _lens(x, y, L, side, r=16.2):
    """One welding-goggle cup seen slightly from below: brass rim, smoked glass, glint."""
    br = tint(BRASS, L, .45)
    hi = tint(BRASS_HI, L, .35)
    dk = mix(tint(BRASS_D, L, .4), L["shade"], .2)
    gl = tint(GLASS, L, .35)
    gid = uid("gl")
    o = [E(0, 2.6, r + .6, r - .4, dk, stroke=LINE, sw=1.6),            # cup depth (lower rim)
         C(0, 0, r, br, stroke=LINE, sw=1.5),
         P(f"M {-r * .92:.1f},{-r * .38:.1f} A {r:.1f},{r:.1f} 0 0 1 {r * .5:.1f},{-r * .87:.1f}", stroke=hi, sw=2.2, op=.9),
         P(f"M {r * .86:.1f},{r * .5:.1f} A {r:.1f},{r:.1f} 0 0 1 {-r * .3:.1f},{r * .95:.1f}", stroke=dk, sw=2.4, op=.75),
         f"<defs>{lin(gid, [(0, dark(gl, .55), 1), (.55, gl, 1), (1, light(gl, .35), 1)])}</defs>",
         C(0, -.4, r - 4.6, f"url(#{gid})", stroke=LINE, sw=1.2)]
    g = (P("M -9,-3 L -3,-10.5 L .5,-10.5 L -7,-.5 Z M -5,3.5 L 4,-8.5 L 6,-8 L -3.6,5 Z", "#ffffff", op=.8)
         + E(3, 6.5, 6.5, 2.6, mix(gl, L.get("rim") or "#ffffff", .55), op=.55))
    o.append(clip_to(f"M {-(r - 5.2):.1f},-.4 a {r - 5.2:.1f},{r - 5.2:.1f} 0 1 0 {2 * (r - 5.2):.1f},0 a {r - 5.2:.1f},{r - 5.2:.1f} 0 1 0 {-2 * (r - 5.2):.1f},0 Z", g))
    for a in (40, 140, 220, 320):  # rivets
        o.append(C(math.cos(math.radians(a)) * (r - 2.3), math.sin(math.radians(a)) * (r - 2.3), .95, dk))
    return G("".join(o), x, y)


def _goggles(L):
    t = cloth_tones(LEATHER, L, .25)
    br = tint(BRASS, L, .45)
    o = [_strap(L)]
    # leather side pads + bridge
    for s_ in (-1, 1):
        pad = spline([(s_ * 30, -64), (s_ * 39, -60), (s_ * 41, -52), (s_ * 37, -45), (s_ * 29, -44)], closed=True)
        o.append(P(pad, t["b"], stroke=LINE, sw=1.4))
    o.append(P("M -7,-58 Q 0,-62 7,-58 L 7,-51 Q 0,-54.5 -7,-51 Z", br, stroke=LINE, sw=1.3)
             + P("M -5,-57.4 Q 0,-60 5,-57.4", stroke=tint(BRASS_HI, L, .35), sw=1.1, op=.9))
    o.append(_lens(-21, -54, L, -1) + _lens(21, -54, L, 1))
    return G("".join(o), 0, -3)


# ------------------------------------------------------------------ face
def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65),
             crescent(fd, (9, 2), sk["s"], .85)]
    # soft socket shadow under the brows
    for s in (-1, 1):
        inner.append(E(s * (F["ix"] + 15), F["eye_y"] - 13, 16, 5.5, sk["s"], op=.24 if s < 0 else .4, flt="blur2"))
    # goggles + fringe shadow on the forehead
    inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 10} H -80 Z",
                         hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["o"], (2.5, 6), .6)
                         + E(-21, -35, 20, 8, sk["s"], op=.5, flt="blur2") + E(21, -35, 20, 8, sk["s"], op=.5, flt="blur2")))
    # life: warm cheeks, nose, chin
    for s in (-1, 1):
        inner.append(E(s * (F["ix"] + 19), F["eye_y"] + 23, 14, 7, "#ff8672", op=.3, flt="blur6"))
    inner.append(E(1, F["nose"] + 1, 5.5, 3.2, "#ff8672", op=.22, flt="blur2"))
    inner.append(_freckles(F, sk))
    if X.get("blush"):
        inner.append(blush(F, sk, 1.05, 4))
    # grease smudge on her right cheek (viewer left)
    gr = mix(GREASE, sk["o"], .25)
    inner.append(tline([(-44, 41), (-36, 38.5), (-27, 33)], 5, gr, "brush", op=.55) + tline([(-42, 47), (-35, 45), (-28, 40.5)], 3, gr, "brush", op=.45)
                 + tline([(-24, 30.6), (-21, 28.4)], 1.6, gr, "lens", op=.4))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _freckles(F, sk):
    """A band of small freckles over the nose bridge and cheeks (one path)."""
    rnd = random.Random(23)
    d = []
    for s in (-1, 1):
        for _ in range(11):
            x = s * rnd.uniform(4, 31)
            y = F["eye_y"] + rnd.uniform(15, 25) - abs(x) * .1
            r = rnd.uniform(.55, 1.05)
            d.append(f"M{x - r:.1f},{y:.1f}a{r:.1f},{r:.1f} 0 1 0 {2 * r:.1f},0a{r:.1f},{r:.1f} 0 1 0 {-2 * r:.1f},0z")
    return P("".join(d), mix("#b55a30", sk["s"], .3), op=.75)


def _grin(F, sk, L, w=1.0):
    """Cheeky open grin: the viewer-right corner pulled higher, upper teeth and one fang."""
    my = F["mouth"] - 1
    ln = mix(LINE, sk["o"], .3)
    top = [(-14.5 * w, my - 2.6), (-7 * w, my - .6), (0, my - .2), (8 * w, my - 1.4), (16 * w, my - 6.2)]
    bot = [(13.2 * w, my + 3.4), (4.5 * w, my + 9.6), (-5 * w, my + 8.8), (-12 * w, my + 3.2)]
    shape = spline(top + bot, closed=True, corners=(0, len(top) - 1))
    inside = mix("#2a0c14", L["shade"], .2)
    tongue = mix(mix("#c45a64", sk["o"], .3), L["shade"], .08)
    teeth = spline([(-15 * w, my - 4), (-7 * w, my - 1.4), (0, my - 1), (8 * w, my - 2.2), (17 * w, my - 7.5), (15 * w, my - 1.2),
                    (8 * w, my + 2.4), (0, my + 3.2), (-7 * w, my + 2.6), (-13.5 * w, my + .2)], closed=True)
    fang = f"M {-11.4 * w:.1f},{my - 1:.1f} L {-6.2 * w:.1f},{my + .4:.1f} L {-9.4 * w:.1f},{my + 7.2:.1f} Z"
    inner = (P(shape, inside) + E(0, my + 8.4, 8 * w, 3.6, tongue) + E(-1.5, my + 7, 3 * w, 1.1, light(tongue, .25), op=.6)
             + P(teeth, "#fbf7f3") + P(fang, "#fbf7f3", stroke=mix("#8a7a80", sk["o"], .3), sw=.7)
             + tline([(-13 * w, my + 1.6), (0, my + 4), (14 * w, my + .2)], 1.4, mix("#c9bfc4", L["shade"], .15), op=.7))
    o = [clip_to(shape, inner), P(shape, stroke=ln, sw=1.2), tline(top, 2.1, LINE, "brush"),
         tline([(16.4 * w, my - 8), (17.8 * w, my - 4.4)], 1.1, ln, op=.8) + tline([(-15 * w, my - 4.2), (-15.8 * w, my - 1)], 1.0, ln, op=.7),
         tline([(-5 * w, my + 13.4), (0, my + 14.4), (6 * w, my + 13)], 2.2, sk["s"], op=.5)]
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), nose(F, sk, L, .74, bridge=False)]
    if X["mouth"] in ("grin", "smile"):
        o.append(_grin(F, sk, L))
    else:
        o.append(mouth(X["mouth"], F, sk, L, .92))
        if X["mouth"] == "smirk":   # the fang still peeks out
            my = F["mouth"]
            o.append(P(f"M 5.6,{my + .2:.1f} L 9,{my - .8:.1f} L 7.6,{my + 3.6:.1f} Z", "#fbf7f3", stroke=mix(LINE, sk["o"], .3), sw=.7))
    if X.get("sludge"):
        cx, cy = mouth_corner("smile" if X["mouth"] == "grin" else X["mouth"], F, .92, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _brows(F, X, Pm, L, over_hair):
    col = tint(BROW, L, .4)
    kind = X["brow"]
    if kind == "cheeky":   # signature: her left brow (viewer right) cocked
        sh = brow(-1, Pm, -F["ix"], F["eye_y"], "soft", col, 3.4, .96, 7.5) + brow(1, Pm, F["ix"], F["eye_y"] - 1.5, "up", col, 3.4, .96, 7.5)
    else:
        sh = brow_pair(F, Pm, kind or "soft", col, 3.4, .96, 7.5)
    return f'<g opacity=".5">{sh}</g>' if over_hair else sh


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
    if X.get("sweat"):
        o.append(sweat(-46, -14, .9))
    return "".join(o)


# ------------------------------------------------------------------ bust (head frame, down to y=270)
def _bust_shape(nw, sw=124, sy=128, tr=88, bot=148):
    """Shoulder silhouette of the oversized jacket (same construction as kit.bust_base, own measurements)."""
    half = [(nw + 1, tr - 10), (nw + 6, tr + 4), (sw * .42, tr + 24), (sw * .72, sy - 4), (sw * .92, sy + 12),
            (sw, sy + 40), (sw + (bot - sw) * .5, 200), (bot, 270)]
    full = [(-x, y) for x, y in half[::-1]] + half
    n = len(full)
    return spline(full + [(bot, 278), (-bot, 278)], closed=True, corners=(0, n - 1, n, n + 1))


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .45)])}</defs>" + R(-200, 170, 400, 110, f"url(#{gid})"))


def _snap(x, y, L, r=2.6):
    b = tint(BRASS_HI, L, .4)
    return C(x, y, r, mix(b, BRASS, .45), stroke=LINE, sw=.9) + C(x - r * .3, y - r * .3, r * .35, light(b, .5), op=.9)


def _collar_leaf(s_):
    pts = [(s_ * 15, 87), (s_ * 29, 76), (s_ * 50, 85), (s_ * 66, 101), (s_ * 57, 141), (s_ * 37, 124), (s_ * 24, 107)]
    return pts, spline(pts, closed=True, corners=(0, 4))


def _neck_layers(F, sk, L, X, nsvg, nd):
    """Pieces around the neck shared by the bust and the figure: back = inside of the jacket collar behind
    the neck, neck, front = shirt neckline rib + the two collar leaves."""
    jt = cloth_tones(JACKET, L, .18)
    it = cloth_tones(JACKET_IN, L, .12)
    st = cloth_tones(SHIRT, L, .2)
    o = dict(neck=nsvg)
    o["back"] = P(spline([(-40, 82), (-24, 70), (0, 66.5), (24, 70), (40, 82), (44, 106), (-44, 106)], closed=True), it["b"], stroke=LINE, sw=1.6)
    rib = [(-28, 95), (-15, 107.5), (0, 112), (15, 107.5), (28, 95)]
    f = [tline([(x, y + 2.6) for x, y in rib], 6.4, st["h"], "even"), tline([(x, y + 6) for x, y in rib], 1.2, st["o"], "even", op=.9),
         tline(rib, 1.5, LINE, "even")]
    leaves = []
    for s_ in (-1, 1):
        pts, leaf = _collar_leaf(s_)
        leaves.append(leaf)
        f.append(P(leaf, jt["b"], stroke=LINE, sw=1.9))
        f.append(clip_to(leaf, crescent(leaf, (5, 4) if s_ > 0 else (-2, 5), jt["s"], .9)
                         + (P(spline([(30, 76), (66, 100), (58, 141), (48, 120), (44, 96)], closed=True), jt["s"], op=.55) if s_ > 0 else "")
                         + tline([(s_ * 30, 80), (s_ * 48, 88), (s_ * 61, 102), (s_ * 54, 134)], 1.0, jt["h"], "even", op=.5)))
        f.append(seam([(s_ * 21, 91), (s_ * 30, 82), (s_ * 48, 90), (s_ * 60.5, 103), (s_ * 54, 133), (s_ * 38, 119)], light(jt["b"], .28), .9, "3 2.2", .75))
    f.append(rim_light(leaves, L, occl=[nd], op=.85, half=0))
    o["front"] = "".join(f)
    return o


def _pocket_tools(L):
    """Chest pocket (viewer left) with a pencil and a screwdriver poking out."""
    jt = cloth_tones(JACKET, L, .18)
    o = []
    # tools first (behind the pocket front)
    o.append(G(R(-3, -32, 6, 34, tint("#e0b23c", L, .4), stroke=LINE, sw=1.1) + P("M -3,-32 L 0,-41 L 3,-32 Z", tint("#e8cfa6", L, .4), stroke=LINE, sw=1)
               + P("M -1.1,-37.6 L 0,-41 L 1.1,-37.6 Z", LINE) + R(-3, -4, 6, 3, tint("#c8c2ba", L, .4)), -84, 180, rot=-7))
    o.append(G(R(-4.2, -30, 8.4, 20, tint("#c2452f", L, .4), rx=3.2, stroke=LINE, sw=1.1) + R(-1.5, -27, 1.6, 14, "#ffffff", op=.35)
               + R(-1.6, -11, 3.2, 12, tint(STEEL, L, .4), stroke=LINE, sw=.8), -68, 182, rot=6))
    pk = spline([(-96, 174), (-56, 171), (-55, 226), (-76, 233), (-97, 228)], closed=True, corners=(0, 1), tension=.5)
    o.append(P(pk, jt["b"], stroke=LINE, sw=1.5) + clip_to(pk, crescent(pk, (6, 3), jt["s"], .8))
             + seam([(-93, 178), (-59, 175.5), (-58, 223), (-76, 229.5), (-94, 225), (-93, 178)], light(jt["b"], .28), .9, "3 2.2", .7))
    return "".join(o)


def _bust_torso(F, sk, L, X):
    """Shirt + open oversized work jacket over the bust silhouette."""
    bd = _bust_shape(F["neck"])
    jt = cloth_tones(JACKET, L, .18)
    st = cloth_tones(SHIRT, L, .2)
    o = [outline(bd, 1.3), P(bd, st["b"])]
    # shirt between the jacket fronts
    sh = [tline([(-20, 126), (-14, 190), (-18, 278)], 12, st["s"], op=.6), tline([(22, 120), (20, 190), (26, 278)], 16, st["o"], op=.55),
          fold((-10, 116), (-4, 150), 2.4, st["h"], .1, .4), fold((8, 118), (12, 160), 2.2, st["h"], -.1, .3)]
    o.append(clip_to(bd, "".join(sh)))
    halves = []
    for s_ in (-1, 1):
        e = [(s_ * 12, 60), (s_ * 25, 108), (s_ * 29, 160), (s_ * 33, 215), (s_ * 39, 282)]
        hd = spline(e + [(s_ * 300, 282), (s_ * 300, 60)], closed=True, corners=(0, 4, 5, 6))
        ax = s_ * 90
        det = [P(hd, jt["b"]), crescent(bd, (22, 6), jt["s"], .95),
               # shadow the jacket front casts on itself near the opening, armpit / sleeve separation
               tline([(ax + s_ * 9, 150), (ax - s_ * 2, 204), (ax - s_ * 4, 278)], 16 if s_ > 0 else 10, jt["s"], op=.8 if s_ > 0 else .55),
               tline([(ax + s_ * 7, 152), (ax - s_ * 3, 208), (ax - s_ * 4, 278)], 1.5, LINE, op=.85),
               fold_fan((ax - s_ * 3, 174), 90 + s_ * 33, 3, 32, 26, jt["s"] if s_ < 0 else jt["o"], 2.4, seed=3 + s_, op=.65),
               fold((s_ * 60, 138), (s_ * 44, 190), 2.6, jt["s"] if s_ < 0 else jt["o"], s_ * .1, .55),
               # dropped shoulder seam + placket
               seam([(s_ * 99, 122), (s_ * 106, 150), (s_ * 102, 186)], light(jt["b"], .28), .9, "3 2.2", .7),
               tline([(x - s_ * 5.5, y) for x, y in e[1:]], 1.0, jt["o"], "even", op=.7),
               seam([(x + s_ * 9, y) for x, y in e[1:]], light(jt["b"], .28), .9, "3 2.2", .7),
               tline(e[1:], 1.9, LINE, "even")]
        if s_ > 0:  # flap pocket on her left chest, snaps down the placket
            fl = spline([(50, 176), (93, 172), (94, 192), (72, 200), (51, 196)], closed=True, corners=(0, 1), tension=.5)
            det += [P(fl, jt["b"], stroke=LINE, sw=1.5), clip_to(fl, crescent(fl, (5, 4), jt["s"], .8)),
                    seam([(53, 180), (91, 176), (91.5, 189.5), (72, 196.5), (53.5, 193)], light(jt["b"], .28), .9, "3 2.2", .7),
                    _snap(72, 190, L), tline([(52, 198), (53, 262)], 1.2, jt["o"], op=.7), tline([(93, 194), (95, 262)], 1.2, jt["o"], op=.7)]
            det += [_snap(34.5, y, L, 2.4) for y in (150, 200, 250)]
        else:
            det.append(_pocket_tools(L))
        # grease stains
        det.append(E(s_ * 66 + 8, 226 if s_ > 0 else 148, 15, 8, GREASE, op=.26, flt="blur2") + E(s_ * 118, 196, 9, 14, GREASE, op=.2, flt="blur2"))
        halves.append(hd)
        o.append(clip_to(bd, clip_to(hd, "".join(det))))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o)


# ------------------------------------------------------------------ head
def _expr(expr):
    """Signature default: cheeky fang grin, cocked brow. Keys the caller passes always win."""
    given = expr or {}
    X = norm_expr(expr, mouth="grin", brow="cheeky")
    if given.get("brow") is None and ("brow" in given or any(given.get(k) for k in ("tears", "welling", "sweat"))
                                      or given.get("mouth") not in (None, "smile", "grin", "smirk")
                                      or given.get("eyes") not in (None, "normal")):
        X["brow"] = "worried" if (given.get("tears") or given.get("welling")) else "soft"
    X["_grin"] = X["mouth"] in ("grin", "smile") and X["eyes"] == "normal"
    return X


def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(**FACE)
    Pm = eye_params("doe", **EYE)
    if X.get("_grin"):      # smiling eyes: the lower lids lift a little
        Pm["hl"] *= .92
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 114, scm=5)
    ears = [ear(s_, F, sk, L, .95) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"], torso=_bust_torso(F, sk, L, X) if body else "")
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, E(-ex - 5, et + 4, 9, 8, "#ff8a86", op=.25, flt="blur2") + E(ex + 5, et + 4, 9, 8, "#ff8a86", op=.25, flt="blur2")))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_goggles(L))
    o.append(_brows(F, X, Pm, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~67, hair top ~-110 (tuft to -136). body=True draws the bust to y=270.
    part: "all" | "back" (hair behind the head) | "front" (everything else)."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["neck"] + H["torso"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
def _hf(J, svg, rot=0.0):
    """Place a head-frame layer on the figure (rot = head tilt in degrees about the base of the skull)."""
    x, y = J["head"]
    hs = J["hs"]
    if not rot:
        return f'<g transform="translate({x:.1f},{y:.1f}) scale({hs:.4f})">{svg}</g>'
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({hs:.4f}) translate(0,56) rotate({rot}) translate(0,-56)">{svg}</g>'


def _ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _skeleton():
    """6.5-head contrapposto for a 13-year-old: the kit skeleton with a shorter torso (so the legs keep
    ~45% of the height), narrow shoulders and hips, shorter arms."""
    J = contrapposto(heads=6.5, weight=-1, tilt=6.0)
    H = J["H"]
    J = contrapposto(heads=6.5, weight=-1, tilt=6.0, sw=H * .56, hw=H * .5, shift=H * .11, free_out=1.45)
    ysh = J["crown"] + 1.42 * H
    sq = lambda p: (p[0], ysh + (p[1] - ysh) * .86)
    for k in ("waist", "hip", "pelvis"):
        J[k] = {s_: sq(p) for s_, p in J[k].items()}
    J["navel"], J["crotch"] = sq(J["navel"]), sq(J["crotch"])
    J["chest_y"] = sq((0, J["chest_y"]))[1]
    w, f = -1, 1
    J["knee"][w] = vadd(lerp(J["hip"][w], J["ankle"][w], .5), (-w * H * .03, 0))
    ln = dist(J["hip"][f], J["ankle"][f]) * 1.012
    J["thigh"], J["shin"] = ln * .505, ln * .495
    J["knee"][f] = ik2(J["hip"][f], J["ankle"][f], J["thigh"], J["shin"], bend=f)
    J["upper"], J["fore"] = H * 1.15, H * .9
    return J


def _drop_shoulder(T, side, content):
    """Hide a sleeve where it overlaps the torso above the armpit (dropped shoulder seam, no step)."""
    pts = T["right"] if side > 0 else T["left"]
    ay = pts[4][1] + 6
    mid, cid = uid("ds"), uid("dsc")
    return (f'<defs><clipPath id="{cid}"><rect x="-400" y="-400" width="800" height="{ay + 400:.0f}"/></clipPath>'
            f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="4000" height="4000">'
            f'<rect x="-2000" y="-2000" width="4000" height="4000" fill="#fff"/><g clip-path="url(#{cid})">{shape(T["d"], ' fill="#000"')}</g>'
            f'</mask></defs><g mask="url(#{mid})">{content}</g>')


def _set_in(T, side, content, slope=False):
    """Clip a sleeve below the torso's shoulder line so it never puffs above the shoulder. slope=True uses
    the trapezius slope (for an arm raised away from the body) instead of the acromion -> deltoid line."""
    pts = T["right"] if side > 0 else T["left"]
    A, D = (pts[1], pts[2]) if slope else (pts[2], pts[3])
    dv = vsub(D, A)
    A2, D2 = vsub(A, vmul(dv, 6)), vadd(D, vmul(dv, 12))
    region = f"M {A2[0]:.1f},{A2[1]:.1f} L {D2[0]:.1f},{D2[1]:.1f} L {D2[0]:.1f},{D2[1] + 1400:.1f} L {A2[0]:.1f},{A2[1] + 1400:.1f} Z"
    return clip_to(region, content)


def _wrench(L, length=262, below=48):
    """Huge combination spanner in its own frame: origin = grip, jaw end up (-y), ring end below."""
    t = cloth_tones(STEEL, L, .55)
    R_, sl, dep = 38.0, 14.5, 35.0
    C0 = (0.0, -length)
    a0 = math.radians(-90 + 16)
    th = math.asin(sl / R_)
    dv = (math.cos(a0), math.sin(a0))
    ring = [(C0[0] + R_ * math.cos(a0 + th + (math.tau - 2 * th) * k / 14), C0[1] + R_ * math.sin(a0 + th + (math.tau - 2 * th) * k / 14)) for k in range(15)]
    t1, t2 = ring[0], ring[-1]
    i1, i2 = vsub(t1, vmul(dv, dep)), vsub(t2, vmul(dv, dep))
    bot = vsub(lerp(i1, i2, .5), vmul(dv, 7))
    head = spline(ring + [i2, bot, i1], closed=True, corners=(0, 14, 15, 17))
    shaft = spline([(-10.5, below - 12), (-12.5, -length * .5), (-13.5, -length + 28), (13.5, -length + 28), (12.5, -length * .5), (10.5, below - 12)],
                   closed=True, corners=(0, 2, 3, 5))
    rg = f"M -18,{below} a 18,18 0 1 0 36,0 a 18,18 0 1 0 -36,0 Z"
    hole = "M " + " L ".join(f"{9.5 * math.cos(math.radians(a)):.1f},{below + 9.5 * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60)) + " Z"
    allp = [shaft, head, rg]
    o = [outline(allp, 1.3), "".join(P(d, t["b"]) for d in allp)]
    inner = [crescent(allp, (7, 2), t["s"], .95),
             # recessed groove along the shaft
             P(spline([(-5, below - 34), (-6.2, -length * .5), (-6.6, -length + 62), (6.6, -length + 62), (6.2, -length * .5), (5, below - 34)], closed=True),
               mix(t["s"], t["o"], .3), op=.85),
             tline([(-4.4, below - 38), (-5.4, -length * .5), (-5.8, -length + 66)], 1.6, t["o"], "even", op=.6),
             tline([(-9.6, below - 20), (-11, -length * .5), (-11.6, -length + 34)], 2.4, t["h"], "even", op=.9),
             # head: bevel + specular
             P(spline([vadd(p, vmul(vnorm(vsub(C0, p)), 7)) for p in ring[2:9]]), stroke=t["h"], sw=2.6, op=.85),
             tline([vadd(i1, vmul(dv, 4)), vadd(t1, vmul(dv, -3))], 2.2, t["o"], "even", op=.7),
             P(spline([vadd(p, vmul(vnorm(vsub(C0, p)), 5)) for p in ring[9:14]]), stroke=t["o"], sw=2.4, op=.55),
             E(-9, below - 7, 5, 9, t["h"], op=.7, rot=28)]
    rnd = random.Random(14)
    for _ in range(5):  # nicks and grime
        y = rnd.uniform(-length + 40, below - 40)
        inner.append(tline([(rnd.uniform(-9, 6), y), (rnd.uniform(-6, 9), y + rnd.uniform(4, 10))], 1.0, t["o"], op=.5))
    inner.append(E(4, -length + 30, 12, 9, GREASE, op=.3, flt="blur2") + E(-3, -length * .42, 9, 16, GREASE, op=.22, flt="blur2"))
    o.append(clip_to(allp, "".join(inner)))
    o.append(P(hole, mix(LINE, t["o"], .25), stroke=LINE, sw=1.2))
    # worn grip tape under the hand
    tp = tint("#d9703a", L, .4)
    tape = spline([(-11.4, -22), (11.4, -22), (11, 14), (-11, 14)], closed=True, tension=.2)
    o.append(P(tape, tp, stroke=LINE, sw=1.2) + clip_to(tape, crescent(tape, (6, 0), mix(tp, L["shade"], .4), .9)
             + "".join(tline([(-12, y), (12, y - 6)], 1.0, dark(tp, .45), "even", op=.7) for y in (-13, -4, 5, 14))))
    o.append(rim_light(allp, L, op=.95, up=.2))
    return "".join(o)


def _bandage(c, d, a, b, col, L, stripe=None):
    """One sticking-plaster / wrap across a finger (hand-local coordinates)."""
    d = vnorm(d)
    n = vperp(d)
    pts = [vadd(vadd(c, vmul(d, sa * a)), vmul(n, sb * b)) for sa, sb in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    body = spline(pts, closed=True, tension=.3)
    col = tint(col, L, .4)
    o = P(body, col, stroke=LINE, sw=.9) + tline([vadd(c, vmul(n, -b * .8)), vadd(c, vmul(n, b * .8))], 1.0, mix(col, L["shade"], .35), "even", op=.6)
    if stripe:
        o += tline([vadd(vadd(c, vmul(d, -a * .5)), vmul(n, -b * .8)), vadd(vadd(c, vmul(d, -a * .5)), vmul(n, b * .8))], 1.3, stripe, "even", op=.9)
    return o


def _hand_wrap(x, y, side, s, ang, inner):
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({side * s:.3f},{s:.3f})">{inner}</g>'


def _boot(x, y, side, s, L):
    """Big work boot: the kit boot plus a folded cuff, laces, a toe cap and a thick lug sole."""
    t = cloth_tones(BOOT, L, .3)
    top = -23
    base = shoe(x, y, side, "boot", BOOT, s, L, height=-top)
    ex = []
    for i in range(3):  # laces up the front
        yy = top + 9 + i * 8.5
        ex.append(tline([(2 - i * .4, yy), (12.6 + i * .2, yy - 2.6)], 1.7, tint("#d8cfb8", L, .4), "even"))
    ex.append(tline([(2.4, top + 3), (0, 6), (4, 13)], 1.0, t["o"], op=.8))
    cap = spline([(15, 15), (19, 21), (20.5, 29), (29, 29), (28.5, 25), (24, 18.5)], closed=True, corners=(2, 3))
    ex.append(clip_to(cap, P(cap, mix(t["b"], t["o"], .5))) + tline([(14.6, 14.6), (19, 21), (20.6, 29)], 1.3, LINE, "even")
              + seam([(13, 16.5), (17.2, 22), (18.6, 28.5)], light(t["b"], .35), .7, "2 1.8", .7))
    ex.append(tline([(17.5, 19), (22.5, 22.5), (26.5, 26)], 1.6, t["h"], op=.7))
    sole = spline([(-17.5, 28.6), (30, 27.8), (31.4, 32), (30.6, 36), (-17, 36), (-18, 32)], closed=True, corners=(0, 1, 3, 4), tension=.5)
    st = tint("#7d6a56", L, .5)
    ex.append(P(sole, st, stroke=LINE, sw=1.4) + clip_to(sole, R(-20, 32.6, 54, 5, mix(st, L["shade"], .5), op=.9))
              + tline([(-17, 30.2), (30, 29.4)], 1.1, light(st, .35), "even", op=.8)
              + P("".join(f"M{xx},32.6L{xx - .6},36" for xx in range(-12, 29, 5)), stroke=LINE, sw=.9, op=.7))
    return base + f'<g transform="translate({x:.1f},{y:.1f}) scale({side * s:.3f},{s:.3f})">{"".join(ex)}</g>'


def _upper_sleeve(sh, el, side, w0=20.0, w1=24.5, end=.84):
    """Wide rolled sleeve from the shoulder to just above the elbow (narrow under the dropped shoulder cap)."""
    e2 = lerp(sh, el, end)
    return limb([sh, e2], [(0, w0), (.25, w0 + 3.5), (.6, w1 + 1), (1, w1)], [(.2, w0 * .7), (.5, w1 * .86), (1, w1)], side)


def _forearm(el, wr, side, we=15.0, ww=8.8):
    """Bare forearm from a rounded elbow to the wrist (dict with d and axis like kit.limb)."""
    A = limb([el, wr], [(0, we), (.14, we + 1), (.36, we + 1.4), (.7, we - 3.4), (1, ww)],
             [(0, we - 1), (.14, we), (.38, we + .2), (.72, we - 4), (1, ww - .2)], side)
    t = vnorm(vsub(el, wr))
    cap = [vadd(vadd(el, vmul(t, we * .78)), vmul(vperp(t), k * we * .5)) for k in (side, -side)]
    poly = A["outer"] + A["inner"][::-1] + cap[::-1]
    k = len(A["outer"])
    A["d"] = spline(poly, closed=True, corners=(k - 1, k))
    return A


def _roll(sh, el, side, L, w=25.5, at=.84):
    """Rolled sleeve cuff: a fat double band just above the elbow."""
    jt = cloth_tones(mix(JACKET, "#a8a878", .38), L, .2)
    c = lerp(sh, el, at)
    t = vnorm(vsub(el, sh))
    n = vperp(t)
    pts = [vadd(vadd(c, vmul(t, a)), vmul(n, b)) for a, b in ((-9, -w - 2), (-9.5, 0), (-9, w + 2), (0, w + 3.6), (9, w + 2), (10, 0), (9, -w - 2), (0, -w - 3.6))]
    d = spline(pts, closed=True)
    o = [P(d, jt["b"], stroke=LINE, sw=1.9),
         clip_to(d, crescent(d, (7, 3), jt["s"], .9) + tline([vadd(c, vmul(n, -w - 3)), vadd(c, vmul(t, 1.5)), vadd(c, vmul(n, w + 3))], 1.3, LINE, "even", op=.75)
                 + "".join(tline([vadd(vadd(c, vmul(t, -6)), vmul(n, k * w)), vadd(vadd(c, vmul(t, 5)), vmul(n, k * w + 3))], 1.5, jt["s"], op=.7) for k in (-.5, .1, .6)))]
    return "".join(o), d


def _belt(J, L, T):
    """Tool belt slung over the jacket: buckle, hip pouch, screwdriver + spanner loop, an oily rag."""
    bt = cloth_tones(BELT, L, .25)
    pe_l, pe_r = J["pelvis"][-1], J["pelvis"][1]
    a, b = (pe_l[0] - 34, pe_l[1] - 34), (pe_r[0] + 36, pe_r[1] - 2)
    m = (lerp(a, b, .5)[0], lerp(a, b, .5)[1] + 9)
    c = [a, lerp(a, m, .5), m, lerp(m, b, .5), b]
    c[1] = (c[1][0], c[1][1] + 3)
    c[3] = (c[3][0], c[3][1] + 3)
    band = taper(c, 17, "even")
    o = []
    # --- things hanging behind the belt
    # oily rag
    rx, ry = m[0] + 34, m[1] - 2
    rag = spline([(rx - 9, ry), (rx + 10, ry + 1), (rx + 15, ry + 34), (rx + 9, ry + 58), (rx + 3, ry + 48), (rx - 4, ry + 62), (rx - 11, ry + 44), (rx - 14, ry + 22)],
                 closed=True, corners=(3, 4, 5, 6))
    rt = cloth_tones("#c8553a", L, .2)
    o.append(P(rag, rt["b"], stroke=LINE, sw=1.6) + clip_to(rag, crescent(rag, (6, 2), rt["s"], .9) + fold((rx - 2, ry + 6), (rx - 5, ry + 46), 2.2, rt["s"], .08, .8)
             + fold((rx + 6, ry + 8), (rx + 8, ry + 40), 1.8, rt["o"], -.08, .6) + E(rx + 2, ry + 36, 8, 10, GREASE, op=.4, flt="blur2")))
    # screwdriver + small spanner in loops (viewer right)
    sx, sy = b[0] - 48, b[1] - 8
    st = cloth_tones(STEEL, L, .5)
    o.append(G(R(-2, 6, 4, 40, st["b"], stroke=LINE, sw=1.0) + R(-5.2, -22, 10.4, 30, tint("#c2452f", L, .4), rx=4, stroke=LINE, sw=1.3)
               + R(-2.4, -18, 1.8, 20, "#ffffff", op=.35) + P("M -2,46 L 2,46 L 1,51 L -1,51 Z", st["s"], stroke=LINE, sw=.8), sx, sy, rot=4))
    o.append(G(R(-3, -4, 6, 44, st["b"], rx=2, stroke=LINE, sw=1.1) + C(0, -10, 7.5, st["b"], stroke=LINE, sw=1.2) + C(0, -10, 3.4, mix(LINE, st["o"], .3))
               + P("M -7,40 Q -9,50 -4,54 L -2,47 L 2,47 L 4,54 Q 9,50 7,40 Z", st["b"], stroke=LINE, sw=1.1) + R(-1.8, 0, 1.4, 34, st["h"], op=.8), sx + 17, sy + 2, rot=-5))
    # --- the belt
    o.append(clip_to(T["d"], P(band, bt["b"], stroke=LINE, sw=1.9)
             + clip_to(band, tline([(x, y + 5) for x, y in c], 6, bt["s"], "even", op=.85) + tline([(x, y - 6.4) for x, y in c], 1.3, bt["h"], "even", op=.8))
             + seam([(x, y - 5) for x, y in c], light(bt["b"], .4), .8, "3 2.4", .7) + seam([(x, y + 5.4) for x, y in c], dark(bt["b"], .4), .8, "3 2.4", .7)))
    # loops for the tools
    for lx in (sx, sx + 17):
        yy = sy + 6 + (lx - sx) * .12
        o.append(R(lx - 6.5, yy, 13, 9, bt["s"], rx=2, stroke=LINE, sw=1.2))
    # buckle (brass frame + prong) left of centre, belt tail
    br = tint(BRASS_HI, L, .4)
    bx, by = lerp(c[1], c[2], .55)
    o.append(G(R(-11, -11.5, 22, 23, mix(br, BRASS, .4), rx=3.5, stroke=LINE, sw=1.5) + R(-6.5, -7, 13, 14, bt["s"], rx=1.5, stroke=LINE, sw=1.0)
               + R(-1.2, -8, 2.4, 16, br, stroke=LINE, sw=.7) + P("M -9,-9.5 L 5,-9.5", stroke=light(br, .5), sw=1.4, op=.9), bx, by, rot=8))
    # hip pouch (viewer left): leather, flap, snap
    px, py = a[0] + 24, a[1] + 5
    pouch = spline([(px, py), (px + 34, py + 6), (px + 35, py + 40), (px + 28, py + 50), (px + 5, py + 46), (px - 1, py + 36)], closed=True, corners=(0, 1), tension=.6)
    flap = spline([(px - 2, py - 2), (px + 36, py + 4), (px + 36.5, py + 20), (px + 18, py + 27), (px - 2.5, py + 15)], closed=True, corners=(0, 1), tension=.6)
    pt = cloth_tones(mix(BELT, "#3a2416", .35), L, .25)
    o.append(P(pouch, pt["b"], stroke=LINE, sw=1.7) + clip_to(pouch, crescent(pouch, (7, 3), pt["s"], .9))
             + P(flap, mix(pt["b"], pt["h"], .2), stroke=LINE, sw=1.6) + clip_to(flap, crescent(flap, (5, 4), pt["s"], .8))
             + seam([(px + 1, py + 2), (px + 33.5, py + 7.5), (px + 33.6, py + 18), (px + 18, py + 23.6), (px + .6, py + 13)], light(pt["b"], .4), .8, "2.6 2.2", .7)
             + _snap(px + 18, py + 19.5, L, 2.8))
    o.append(clip_to(T["d"], rim_light([band], L, op=.8, up=.2, half=m[0] + 40)))
    return "".join(o)


def _fig_body(J, X, L, sk):
    H = J["H"]
    jt = cloth_tones(JACKET, L, .18)
    st = cloth_tones(SHIRT, L, .2)
    pt = cloth_tones(PANTS, L, .18)
    stitch = light(jt["b"], .28)
    o = []
    # ---------------- legs: big boots, baggy work trousers bloused over the boot tops
    bs = 1.72
    for side in (-1, 1):
        gy = 965 + (H * .02 if side != J["weight"] else 0)
        o.append(_boot(J["ankle"][side][0] + side * 3, gy - 36 * bs, side, bs, L))
    legs = []
    for side in (-1, 1):
        hip, kn, an = J["hip"][side], J["knee"][side], J["ankle"][side]
        TL = trouser_leg(hip, kn, an, side, k=1.02, ease=8, hem=21, flare=2, end=1.72)
        legs.append(TL["d"])
        e0, e1 = TL["outer"][-1], TL["inner"][-1]
        det = [crescent(TL["d"], (10, 0), pt["s"], .9),
               fold(vadd(kn, (-side * 14, -20)), vadd(kn, (side * 9, 4)), 2.6, pt["o"], .12, .7),
               fold(vadd(kn, (side * 11, -5)), vadd(kn, (-side * 5, 22)), 2.2, pt["o"], -.1, .55),
               zfolds(TL["axis"](1.36), TL["axis"](1.68), 3, 20, pt["o"], 2.6, seed=6 + side, op=.75),
               fold(vadd(hip, (side * 4, 34)), vadd(hip, (-side * 16, 64)), 2.4, pt["o"], .1, .5),
               seam([vadd(TL["axis"](.12), (side * 32, 0)), vadd(TL["axis"](1.0), (side * 24, 0)), vadd(TL["axis"](1.7), (side * 21, 0))], light(pt["b"], .22), .9, "3 2.4", .6),
               tline([vadd(e0, (0, -5)), vadd(lerp(e0, e1, .5), (0, -3.4)), vadd(e1, (0, -5))], 1.0, light(pt["b"], .22), "even", op=.6)]
        if side < 0:   # stitched knee patch on the standing leg
            pk = spline([vadd(kn, (-19, -19)), vadd(kn, (17, -21)), vadd(kn, (19, 19)), vadd(kn, (-17, 21))], closed=True, tension=.35)
            det.append(P(pk, mix(pt["b"], tint("#6b5a44", L), .6), stroke=LINE, sw=1.1)
                       + seam([vadd(kn, (-15, -15)), vadd(kn, (13.5, -17)), vadd(kn, (15, 15)), vadd(kn, (-13.5, 17)), vadd(kn, (-15, -15))], light(pt["b"], .4), .9, "3 2.4", .8))
        else:
            det.append(E(kn[0] + 3, kn[1] + 4, 13, 17, GREASE, op=.3, flt="blur6"))
        o.append(P(TL["d"], pt["b"], stroke=LINE, sw=2) + clip_to(TL["d"], "".join(det)))
    o.append(rim_light(legs, L, op=.9, up=.15, half=J["hip"][1][0]))
    # ---------------- arm geometry (needed early: the torso rim light is occluded by the arms)
    hs_ = .8
    shp = J["sh"][-1]
    el = (shp[0] - 86, shp[1] + 104)
    wr = (J["waist"][-1][0] - 36, J["waist"][-1][1] + 10)
    AL = dict(sh=shp, el=el, wr=wr, S=_upper_sleeve(shp, el, -1),
              fa=limb([lerp(shp, el, .6), el, wr], [(0, 14), (.6, 15), (1.0, 14.5), (1.22, 16.2), (1.6, 13), (2, 9.4)],
                      [(0, 14), (.7, 13.5), (1.3, 14.5), (1.65, 12), (2, 9)], -1))
    shp = J["sh"][1]
    wang = 19.0
    u = (math.sin(math.radians(wang)), -math.cos(math.radians(wang)))
    grip = vsub((shp[0] + 8, shp[1] - 12), vmul(u, 70))    # the shaft lies on the shoulder 70 units above the grip
    hang = 90 + wang + 16
    gl = rot((3 * hs_, 58 * hs_), hang)
    wr = (grip[0] - gl[0], grip[1] - gl[1])
    el = (shp[0] + 62, shp[1] + 144)
    AR = dict(sh=shp, el=el, wr=wr, grip=grip, wang=wang, hang=hang, S=_upper_sleeve(shp, el, 1),
              fa=_forearm(el, vadd(wr, rot((0, 5), hang)), 1, 15.5, 8.8))
    # ---------------- torso: shirt + open oversized jacket
    hem_y = J["crotch"][1] + H * .3
    T = torso_shape(J, ease=15, hem_y=hem_y, hem_flare=8, k=1.0, waist_k=1.12)
    px = J["pit"][0]
    cw = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    ch = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    by = (J["pelvis"][-1][1] + J["pelvis"][1][1]) / 2 - 12   # belt line
    ny = J["pit"][1] - H * .3
    le = [(px - 14, ny - 30), (px - 25, ny + 60), (cw - 27, wy - 20), (ch - 20, by), (ch - 30, hem_y + 30)]
    re = [(px + 14, ny - 30), (px + 25, ny + 60), (cw + 27, wy - 20), (ch + 20, by), (ch + 32, hem_y + 30)]
    opening = spline(le + re[::-1], closed=True, corners=(0, 4, 5, 9))
    shirt_reg = f"M -300,-100 H 300 V {by + 10:.1f} H -300 Z"
    sh = [P(opening, st["b"]), tline([(cw - 14, ny + 40), (cw - 12, wy), (ch - 12, by)], 10, st["s"], op=.6),
          tline([(cw + 20, ny + 30), (cw + 18, wy), (ch + 14, by)], 14, st["o"], op=.55),
          fold((px - 8, ny + 46), (cw - 2, wy - 30), 2.4, st["h"], .08, .35), fold((cw - 16, wy - 6), (ch + 10, by - 16), 2.2, st["h"], -.12, .3),
          fold((cw + 14, wy - 30), (ch - 2, by - 10), 2.2, st["o"], .1, .5)]
    o.append(clip_to(shirt_reg, clip_to(T["d"], "".join(sh))))
    body = [P(T["d"], jt["b"]), crescent(T["d"], (24, 4), jt["s"], .95), soft_light(T["d"], L, (-150, 200, 300, 300), .12, .25, .1, .6)]
    for s_ in (-1, 1):
        e = le if s_ < 0 else re
        shx, wa, pe = J["sh"][s_], J["waist"][s_], J["pelvis"][s_]
        body += [  # shadow inside the open front, placket seam, side folds, gathers above the belt
            tline([(x - s_ * 5, y) for x, y in e[1:]], 1.0, jt["o"], "even", op=.7),
            seam([(x + s_ * 9, y) for x, y in e[1:]], stitch, .9, "3 2.2", .7),
            fold((shx[0] - s_ * 16, shx[1] + 14), (shx[0] - s_ * 36, shx[1] + 60), 2.6, jt["s"] if s_ < 0 else jt["o"], s_ * .12, .6),
            fold((wa[0] + s_ * 8, wa[1] - 34), (wa[0] - s_ * 12, by - 8), 2.8, jt["s"] if s_ < 0 else jt["o"], -s_ * .1, .7),
            fold((wa[0] - s_ * 10, wa[1] - 6), (wa[0] - s_ * 26, by - 6), 2.4, jt["s"] if s_ < 0 else jt["o"], -s_ * .08, .6),
            fold((e[3][0] + s_ * 16, by + 12), (e[4][0] + s_ * 18, hem_y - 6), 2.6, jt["s"], s_ * .04, .7),
            fold((pe[0] - s_ * 14, by + 14), (pe[0] - s_ * 4, hem_y - 8), 2.4, jt["s"] if s_ < 0 else jt["o"], -s_ * .05, .6),
            tline([(e[4][0] + s_ * 4, hem_y - 7), (pe[0] + s_ * 16, hem_y - 9)], 1.0, stitch, "even", op=.6)]
    body.append(E(cw + 52, wy - 4, 16, 9, GREASE, op=.28, flt="blur2") + E(ch - 58, hem_y - 22, 12, 9, GREASE, op=.24, flt="blur2"))
    # chest pockets: the tool pocket (viewer left) and the flap pocket (viewer right)
    hx, hy = J["head"]
    hs = J["hs"]
    body.append(f'<g transform="translate({hx + 12:.1f},{hy + 2:.1f}) scale({hs:.3f})">{_pocket_tools(L)}</g>')
    fl = spline([(46, 178), (88, 174), (89, 194), (67, 202), (47, 198)], closed=True, corners=(0, 1), tension=.5)
    body.append(f'<g transform="translate({hx - 8:.1f},{hy + 2:.1f}) scale({hs:.3f})">'
                + P(fl, jt["b"], stroke=LINE, sw=1.5) + clip_to(fl, crescent(fl, (5, 4), jt["s"], .8))
                + seam([(49, 182), (86, 178), (86.5, 191.5), (67, 198.5), (49.5, 195)], stitch, .9, "3 2.2", .7) + _snap(67, 192, L)
                + tline([(48, 200), (49, 246), (68, 252), (88, 246), (89, 196)], 1.2, jt["o"], "even", op=.7) + "</g>")
    for i in range(3):
        p_ = lerp(re[1], re[3], .12 + i * .36)
        body.append(_snap(p_[0] + 9.5, p_[1], L, 2.5))
    o.append(mask_to([T["d"]], [opening], P(T["d"], "none", stroke=LINE, sw=4.4)))
    o.append(mask_to([T["d"]], [opening], "".join(body)))
    o.append(mask_to([T["d"]], [opening], P(T["d"], "none", stroke=LINE, sw=2.2) + P(opening, "none", stroke=LINE, sw=4.2)))
    o.append(mask_to([T["d"]], [opening], rim_light([T["d"]], L, op=.9, up=.15, occl=[AR["S"]["d"], AR["fa"]["d"]])))
    o.append(_belt(J, L, T))
    # ---------------- arms (geometry was built before the torso)
    # viewer-left: fist on her hip, elbow out
    side, shp, el, wr = -1, AL["sh"], AL["el"], AL["wr"]
    fa, S = AL["fa"], AL["S"]
    roll, roll_d = _roll(shp, el, side, L)
    arm_l = [P(fa["d"], sk["b"], stroke=LINE, sw=2) + clip_to(fa["d"], crescent(fa["d"], (6, 5), sk["s"], .9)
             + E(el[0] + 3, el[1] - 1, 6, 5, "#ff8672", op=.28, flt="blur2")
             + tline([lerp(el, wr, .45), lerp(el, wr, .62)], 5, mix(GREASE, sk["o"], .25), "brush", op=.4)),
             P(S["d"], jt["b"], stroke=LINE, sw=2.1) + clip_to(S["d"], crescent(S["d"], (9, 2), jt["s"], .92)
             + fold(vadd(S["axis"](.3), (6, 0)), vadd(S["axis"](.78), (10, -4)), 2.4, jt["s"], -.1, .6)
             + fold(vadd(S["axis"](.5), (-8, 0)), vadd(S["axis"](.9), (-2, 2)), 2.2, jt["s"], .1, .5)), roll]
    o.append(_drop_shoulder(T, side, _set_in(T, side, "".join(arm_l), slope=True)))
    ang = _ang(el, wr) + 8
    o.append(hand(wr[0], wr[1], "fist", side, hs_, ang, SKIN, sk=sk, L=L))
    o.append(_hand_wrap(wr[0], wr[1], side, hs_, ang, _bandage((1.8, 53), (2.5, 10), 4, 5.6, BAND_B, L) + _bandage((-13.4, 35), (3, 14), 4.6, 6.4, BAND_A, L, stripe=tint("#5a8fc4", L, .4))))
    # viewer-right: arm folded up, the wrench resting over her shoulder
    side, shp, el, wr = 1, AR["sh"], AR["el"], AR["wr"]
    fa, S = AR["fa"], AR["S"]
    roll, roll_d = _roll(shp, el, side, L)
    stub = limb([lerp(shp, el, .7), el], [(0, 15), (1, 14)], [(0, 15), (1, 14)], side)
    arm_r = [P(stub["d"], sk["b"], stroke=LINE, sw=2) + clip_to(stub["d"], crescent(stub["d"], (7, 2), sk["s"], .9)),
             P(S["d"], jt["b"], stroke=LINE, sw=2.1) + clip_to(S["d"], crescent(S["d"], (8, 2), jt["s"], .9)
             + fold(vadd(S["axis"](.34), (-6, 0)), vadd(S["axis"](.8), (-12, -4)), 2.2, jt["s"], .1, .6)), roll,
             rim_light([S["d"], roll_d], L, op=.85, up=.15, half=shp[0] + 30, occl=[fa["d"]])]
    o.append(_set_in(T, side, "".join(arm_r)))
    o.append(G(_wrench(L), AR["grip"][0], AR["grip"][1], 1, rot=AR["wang"]))
    o.append(P(fa["d"], sk["b"], stroke=LINE, sw=2) + clip_to(fa["d"], crescent(fa["d"], (6, 3), sk["s"], .9)
             + E(el[0] - 1, el[1] - 4, 8, 7, "#ff8672", op=.26, flt="blur2")) + rim_light([fa["d"]], L, op=.85, up=.15, half=el[0] - 12))
    o.append(hand(wr[0], wr[1], "hold", side, hs_, AR["hang"], SKIN, sk=sk, L=L))
    o.append(_hand_wrap(wr[0], wr[1], side, hs_, AR["hang"], _bandage((-5, 64), (-2, 10.5), 4.4, 5.4, BAND_B, L) + _bandage((9.6, 50.6), (5, 11), 4.2, 5.5, BAND_A, L)))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965), 6.5 heads: weight on the viewer-left leg, fist on that hip, the huge
    wrench over her left shoulder (viewer right), chin up. Returns (svg, 0.86)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    J = _skeleton()
    Hp = _head_parts(X, L, body=False)
    tilt = -3.0
    o = [_hf(J, Hp["back"], tilt), _hf(J, Hp["nback"]), _hf(J, Hp["neck"])]
    o.append(_fig_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"], tilt))
    return "".join(o), 0.86


# ------------------------------------------------------------------ chibi
CHIBI_MOODS = {"default": dict(mouth="grin"), "happy": dict(mouth="grin", sparkle=True),
               "dead": dict(mouth="flat", eyes="dead", hl=False, up=True), "shock": dict(mouth="o", eyes="wide", up=True)}


def _chibi_goggles(L, y=-118.0, r=15.5):
    """Chibi goggles: down over the eyes (y=-118) or pushed up on the forehead."""
    t = cloth_tones(LEATHER, L, .25)
    br = tint(BRASS, L, .45)
    hi = tint(BRASS_HI, L, .35)
    gl = tint(GLASS, L, .35)
    up = y < -130
    o = []
    for s_ in (-1, 1):   # strap round the head
        c = [(s_ * 31, y), (s_ * 42, y - 3), (s_ * 51, y - (2 if up else 6)), (s_ * 57, y - (0 if up else 8))]
        o.append(tline(c, 11, LINE, "even") + tline(c, 7.4, t["b"], "even") + tline([(x, y_ - 2) for x, y_ in c], 1.2, t["h"], "even", op=.6))
    o.append(R(-7, y - 5, 14, 9, br, rx=3, stroke=LINE, sw=1.6))
    gid = uid("cg")
    o.append(f"<defs>{lin(gid, [(0, dark(gl, .5), 1), (.6, gl, 1), (1, light(gl, .4), 1)])}</defs>")
    for s_ in (-1, 1):
        x = s_ * 19.5
        o.append(C(x, y, r, br, stroke=LINE, sw=2.2) + P(f"M {x - r * .8:.1f},{y - r * .5:.1f} A {r:.1f},{r:.1f} 0 0 1 {x + r * .4:.1f},{y - r * .9:.1f}", stroke=hi, sw=2, op=.9)
                 + C(x, y, r - 4.4, f"url(#{gid})", stroke=LINE, sw=1.4)
                 + P(f"M {x - 7.6},{y - 2.4} L {x - 1.6},{y - 9.4} L {x + 1.6},{y - 9} L {x - 5.8},{y + .6} Z M {x - 3.6},{y + 4.4} L {x + 5},{y - 6.6} L {x + 6.6},{y - 5} L {x - 2},{y + 6} Z", "#ffffff", op=.85)
                 + C(x + 4.6, y + 5.4, 1.6, "#ffffff", op=.8))
    return "".join(o)


def _chibi_hair(front, up=False):
    def draw(H):
        L = H["L"]
        hr = hair_tones(HAIR, L, HAIR_HI)
        back = mix(hr["s"], hr["o"], .5)
        if not front:
            dome = spline([(-52, -98), (-58, -138), (-46, -178), (0, -194), (46, -178), (58, -138), (52, -98), (30, -108), (-30, -108)], closed=True)
            nape = [_cl((-46, -124), (-64, -86), 24, .14, -.24), _cl((46, -124), (65, -88), 24, .14, -.24)]
            return outline([dome] + [c.d for c in nape], 1.9) + P(dome, back) + hair_layer(nape, hr["s"], 1.2, 0, shadow=back, full=True)
        mass = spline([(-53, -130), (-55, -158), (-41, -184), (0, -196), (41, -184), (55, -158), (53, -130), (30, -150), (-30, -150)], closed=True)
        top = []
        tuft = [_cl((6, -188), (15, -214), 14, -.2, .42)]
        side = [_cl((-45, -162), (-63, -100), 30, .12, -.24, belly=.4), _cl((46, -162), (64, -102), 28, .12, -.24, belly=.4)]
        bangs = [_cl((-20, -182), (-40, -137), 30, .1, .04), _cl((0, -186), (-10, -141), 28, .03, .1), _cl((20, -182), (36, -139), 30, .1, .02)]
        allc = top + tuft + side + bangs
        o = [outline([mass] + [c.d for c in allc], 1.7), P(mass, hr["b"]),
             hair_layer(top + tuft, hr["b"], 1.3, 0, shadow=hr["s"], edge=(3, 4), full=True),
             hair_layer(side, hr["b"], 1.3, 0, shadow=hr["s"], edge=(3.5, 4), full=True),
             hair_layer(bangs, hr["b"], 1.3, 0, shadow=hr["s"], edge=(3, 3.5), full=True),
             clip_to([mass] + [c.d for c in top + bangs], tline([(-40, -170), (-14, -182), (14, -182), (40, -170)], 5, hr["ring"], op=.4)
                     + "".join(tline([(x - 4, -175), (x + 4, -180)], 2.4, hr["ring"], op=.7) for x in (-28, -10, 8, 26))),
             rim_light([mass] + [c.d for c in allc], L, op=.8, half=10),
             _chibi_goggles(L, -151 if up else -118)]
        return "".join(o)
    return draw


def _chibi_wrench(L, bottom=(43, -1), top=(60, -193)):
    """A wrench taller than she is, planted on the ground (simple shapes, thick outline)."""
    t = cloth_tones(STEEL, L, .55)
    ln = dist(bottom, top)
    a = math.degrees(math.atan2(top[0] - bottom[0], -(top[1] - bottom[1])))
    R_, sl, dep = 18.0, 7.0, 17.0
    a0 = math.radians(-90 + 18)
    th = math.asin(sl / R_)
    dv = (math.cos(a0), math.sin(a0))
    ring = [(R_ * math.cos(a0 + th + (math.tau - 2 * th) * k / 12), -ln + R_ * math.sin(a0 + th + (math.tau - 2 * th) * k / 12)) for k in range(13)]
    i1, i2 = vsub(ring[0], vmul(dv, dep)), vsub(ring[-1], vmul(dv, dep))
    head = spline(ring + [i2, vsub(lerp(i1, i2, .5), vmul(dv, 3.5)), i1], closed=True, corners=(0, 12, 13, 15))
    shaft = spline([(-5.5, -4), (-6.5, -ln * .5), (-7, -ln + 13), (7, -ln + 13), (6.5, -ln * .5), (5.5, -4)], closed=True, corners=(0, 2, 3, 5))
    rg = "M -9.5,-9 a 9.5,9.5 0 1 0 19,0 a 9.5,9.5 0 1 0 -19,0 Z"
    allp = [shaft, head, rg]
    o = [outline(allp, 1.8), "".join(P(d, t["b"]) for d in allp),
         clip_to(allp, crescent(allp, (4, 1), t["s"], .95) + tline([(-4.6, -18), (-5.6, -ln * .5), (-6, -ln + 18)], 1.8, t["h"], "even", op=.9)
                 + tline([(0, -30), (0, -ln + 34)], 3.2, mix(t["s"], t["o"], .3), "even", op=.7)
                 + P(spline([vadd(p, vmul(vnorm(vsub((0, -ln), p)), 4)) for p in ring[2:8]]), stroke=t["h"], sw=2, op=.85)),
         C(0, -9, 4.4, mix(LINE, t["o"], .3), stroke=LINE, sw=1),
         rim_light(allp, L, op=.8, up=.2)]
    return G("".join(o), bottom[0], bottom[1], 1, rot=round(a, 1))


def _chibi_grin(mode):
    y = -98
    if mode == "flat":
        return tline([(-5, y + 2), (5, y + 2)], 1.9, LINE, "lens")
    if mode == "o":
        return E(0, y + 2, 3.8, 4.6, "#5a2a36", stroke=LINE, sw=1.5)
    shape = spline([(-10.5, y - 3), (0, y - 1.2), (10.5, y - 4.4), (8, y + 4.4), (0, y + 7.6), (-8, y + 4)], closed=True, corners=(0, 2))
    return (P(shape, "#6a2230") + clip_to(shape, E(0, y + 7.4, 6, 3, "#e2707c") + P(f"M -11,{y - 4} L 11,{y - 5} L 10,{y + .4} L -10,{y + 1.2} Z", "#fffaf5")
                                           + P(f"M -8,{y} L -4.2,{y} L -6.1,{y + 5.2} Z", "#fffaf5", stroke="#8a7a80", sw=.5))
            + P(shape, stroke=LINE, sw=1.7))


def _chibi_outfit(L):
    """Open jacket over a dark shirt, collar, slung tool belt with pouch and rag."""
    jt = cloth_tones(JACKET, L, .18)
    st = cloth_tones(SHIRT, L, .2)
    bt = cloth_tones(BELT, L, .25)
    torso = spline([(-21, -90), (21, -90), (28, -68), (30, -42), (29, -31), (0, -29), (-29, -31), (-30, -42), (-28, -68)], closed=True)
    o = [clip_to(torso, P("M -8,-92 L 8,-92 L 10,-28 L -10,-28 Z", st["b"]) + tline([(-8, -90), (-10, -30)], 1.6, LINE, "even") + tline([(8, -90), (10, -30)], 1.6, LINE, "even")
                 + tline([(-30, -49), (0, -43), (30, -45)], 7.4, LINE, "even") + tline([(-30, -49), (0, -43), (30, -45)], 4.8, bt["b"], "even")
                 + R(-12, -48.6, 8, 8.4, tint(BRASS_HI, L, .4), rx=1.6, stroke=LINE, sw=1.2))]
    for s_ in (-1, 1):   # collar leaves
        leaf = spline([(s_ * 5, -92), (s_ * 21, -93), (s_ * 23, -80), (s_ * 12, -74)], closed=True, corners=(0, 3), tension=.6)
        o.append(P(leaf, jt["b"] if s_ < 0 else jt["s"], stroke=LINE, sw=1.6))
    rag = spline([(13, -45), (22, -44), (24, -28), (20, -20), (17, -26), (14, -19), (11, -29)], closed=True, corners=(3, 4, 5))
    o.append(P(rag, tint("#c8553a", L, .4), stroke=LINE, sw=1.3))
    pouch = spline([(-27, -47), (-13, -45), (-13, -31), (-20, -27), (-28, -31)], closed=True, corners=(0, 1), tension=.5)
    o.append(P(pouch, mix(bt["b"], "#3a2416", .35), stroke=LINE, sw=1.4) + tline([(-27, -40), (-20, -37.5), (-13, -39)], 1.2, LINE, "even") + C(-20, -36.6, 1.3, tint(BRASS_HI, L, .4)))
    return "".join(o)


@svg_scope
def chibi(variant=None, mood="default"):
    """Chibi frame (feet at (0,0), ~200 tall): goggles down over her eyes, grinning, holding up a wrench that
    is taller than she is. Moods dead / shock push the goggles up so the eyes show."""
    M = dict(CHIBI_MOODS.get(mood, CHIBI_MOODS["default"]))
    L = norm_lit()
    up = M.get("up", False)
    sk = skin_tones(SKIN, L)

    def front(H):
        fr = P("".join(f"M{x - r:.1f},{y}a{r},{r} 0 1 0 {2 * r},0a{r},{r} 0 1 0 {-2 * r},0z" for x, y, r in
                       ((-31, -100, 1.1), (-25, -97.6, .9), (-36, -96, .9), (31, -100, 1.1), (25, -97.6, .9), (36, -96, .9))), mix("#b55a30", sk["s"], .3), op=.8)
        smudge = tline([(-40, -93), (-34, -95.5), (-29, -100)], 3.2, mix(GREASE, sk["o"], .25), "brush", op=.55)
        sp = ""
        if M.get("sparkle"):
            sp = "".join(P(f"M {x},{y - r} Q {x},{y} {x + r},{y} Q {x},{y} {x},{y + r} Q {x},{y} {x - r},{y} Q {x},{y} {x},{y - r} Z", "#fff6d8", op=.95)
                         for x, y, r in ((-70, -150, 7), (78, -128, 5), (-62, -186, 4)))
        return fr + smudge + _chibi_grin(M["mouth"]) + _chibi_hair(True, up)(H) + sp

    def prop(H):   # the wrench planted beside her, her mitt gripping it; plasters on both mitts
        x, y = 45, -47
        mitt = spline([(x - 9, y - 4), (x - 3, y - 9), (x + 7, y - 8), (x + 10, y - 1), (x + 6, y + 7), (x - 5, y + 7), (x - 10, y + 2)], closed=True)
        return (_chibi_wrench(L) + P(mitt, sk["b"], stroke=LINE, sw=1.7) + E(x - 2.5, y - 3.4, 3.5, 2.4, light(sk["b"], .35), op=.6)
                + tline([(x - 6, y + 1.6), (x + 6, y + .6)], 1.1, sk["ln"], "lens", op=.7)
                + G(R(-4.4, -2, 8.8, 4, tint(BAND_A, L, .4), rx=1.4, stroke=LINE, sw=.8), x + 1, y + 3.6, rot=-6)
                + G(R(-4.4, -2, 8.8, 4, tint(BAND_B, L, .4), rx=1.4, stroke=LINE, sw=.8), -35, -45, rot=-24))

    return chibi_body(SKIN, dict(top=JACKET, bottom=PANTS, shoes=BOOT), iris=IRIS, pose="stand",
                      eyes=M.get("eyes", "closed"), hl=M.get("hl", True), mouth="flat",
                      hair_back=_chibi_hair(False), hair_front=front, extra=_chibi_outfit(L), prop=prop)
