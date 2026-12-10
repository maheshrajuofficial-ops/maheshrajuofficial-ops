"""Lily Reed (4): Jonah's little sister, the only warm color at the funeral.

Look: light-brown pigtails with red bobble ties, huge warm-brown eyes, round cheeks, a yellow raincoat with the hood
down (rolled up around her neck), red rain boots, and a stuffed rabbit hugged to her chest (figure).
Signature default expression: wide curious eyes and a small open mouth.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#f6dfcf"
HAIR, HAIR_HI = "#a77a52", "#d8ad7e"
IRIS = "#7a5a3e"
BROW = "#8a6240"
COAT, COAT_LINING = "#f2c230", "#d9a01c"
BOOT = "#e23b4a"
TIE = "#d92e3e"
RABBIT, RABBIT_IN = "#efe3d2", "#f0b4b8"
BUTTON = "#d23a46"

PROFILE = dict(name="Lily Reed (4)", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, coat=COAT, boots=BOOT),
               notes="Default = wide curious eyes + small open mouth. Pigtails with red bobbles hang beside the face. "
                     "Figure: viewer-left hand reaches up for her brother, viewer-right arm hugs a stuffed rabbit; toes turned in.")

FACE = dict(arch="child", width=1.04, jaw=1.0, length=1.0)
EYE = dict(w=30, hu=17.4, hl=13, slant=.8, r=16, lid=0, lash=3.3, crease=0, flick=3.2, lashes=2)


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    kw.setdefault("exp", .55)
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


# ------------------------------------------------------------------ hair
def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = spline([(-52, 30), (-60, 2), (-62, -40), (-54, -80), (-30, -103), (0, -108), (30, -103), (54, -80),
                        (62, -40), (60, 2), (52, 30), (36, 22), (0, 12), (-36, 22)], closed=True)
    # pigtails: hang beside the cheeks from a tie at the temple, flick out at the tips
    dy = 12 if W else 0
    sq = .86 if W else 1.0
    pig = []
    for s_ in (-1, 1):
        pig += [_cl((s_ * 59, -27), (s_ * (101 * sq + (0 if W else 0)), 62 + dy), 44, .13, -.16, wet=W, belly=.45),
                _cl((s_ * 59, -25), (s_ * (79 * sq), 82 + dy), 36, .05, -.1, wet=W, belly=.42),
                _cl((s_ * 61, -23), (s_ * (64), 60 + dy), 30, .03, .06, wet=W, belly=.4),
                _cl((s_ * 60, -30), (s_ * (92 * sq), 38 + dy), 26, .1, -.2, wet=W, belly=.4)]
    H["pig"] = pig
    H["front"] = spline([(-58, -18), (-62, -50), (-54, -82), (-30, -104), (0, -109), (30, -104), (54, -82), (62, -50),
                         (58, -18), (46, -44), (0, -54), (-46, -44)], closed=True)
    H["top"] = [_cl((-6, -94), (-50, -62), 30, .16, .1, wet=W, belly=.5), _cl((10, -94), (54, -60), 30, .16, .1, wet=W, belly=.5),
                _cl((-40, -80), (-66, -44), 22, .2, .14, wet=W, belly=.5), _cl((41, -81), (67, -45), 22, .2, .14, wet=W, belly=.5)]
    # the cowlick: one stubborn curl on the crown
    H["curl"] = [_cl((6, -100), (20, -124), 10, -.35, .75, wet=W, belly=.5)]
    H["bangs"] = [_cl((-29, -66), (-47, -12), 24, .12, .05, wet=W), _cl((-13, -70), (-27, -6), 25, .07, .1, wet=W),
                  _cl((3, -70), (1, -14), 19, .02, .1, wet=W), _cl((14, -70), (23, -4), 24, .02, .1, wet=W),
                  _cl((29, -66), (46, -10), 21, .1, .0, wet=W)]
    H["side"] = [_cl((-50, -54), (-70, 8), 27, .12, -.2, wet=W, belly=.4), _cl((51, -54), (71, 6), 26, .12, -.2, wet=W, belly=.4)]
    H["loose"] = [_cl((-33, -50), (-39, -3), 4.2, .06, -.1, wet=W), _cl((36, -50), (41, -1), 4, .06, .1, wet=W),
                  _cl((-62, -4), (-78, 14), 6, .1, -.3, wet=W)]
    H["flow"] = (2, -112)
    return H


def _tie(s_, L, wet=False):
    """Red hair bobble + elastic band at the root of a pigtail (viewer side s_)."""
    t = cloth_tones(TIE, L, .4)
    x, y = s_ * 62, -25
    o = [E(x, y + 1, 11, 7.5, t["s"], stroke=LINE, sw=1.4, rot=s_ * -62),
         E(x + s_ * 1.4, y - 7, 6.2, 5.6, t["b"], stroke=LINE, sw=1.3)]
    o.append(clip_to(f"M {x - 12:.1f},{y - 14:.1f} h24 v28 h-24 Z", E(x - s_ * 2, y + 3, 8, 4.4, t["s"], op=.7, rot=s_ * -62)))
    o.append(E(x - 1.6 + s_ * 1.4, y - 8.6, 2.2, 1.6, "#ffffff", op=.75, rot=-30))
    o.append(tline([(x - s_ * 6, y - 3), (x + s_ * 1, y - 8), (x + s_ * 5, y - 1)], 1.0, t["h"], op=.7))
    return "".join(o)


def _hair_back(Hh, hr, L, X, occl=()):
    pig = Hh["pig"]
    back = mix(hr["s"], hr["o"], .5)
    ln = mix(LINE, hr["o"], .3)
    allp = [Hh["dome"]] + [c.d for c in pig]
    o = [outline(allp, 1.5), P(Hh["dome"], back),
         hair_layer(pig, mix(hr["b"], hr["s"], .35), 1.0, 0, shadow=back, edge=(3.5, 4.5), span=(.25, 1), line=ln)]
    gid = uid("pg")
    ring = []
    for s_ in (-1, 1):
        ring.append(tline([(s_ * 74, 8), (s_ * 80, 26), (s_ * 79, 46)], 5, hr["ring"], op=.55)
                    + tline([(s_ * 64, 14), (s_ * 66, 30), (s_ * 66, 44)], 3, hr["ring"], op=.4))
        ring.append(tline([(s_ * 69, -10), (s_ * 80, 2), (s_ * 86, 20)], 2.6, hr["ring"], op=.6))
    o.append(clip_to([c.d for c in pig], "".join(ring)))
    for c in pig[:2] + pig[4:6]:
        o.append(clump_strands(c, hr["strand"], (-.2,), .8, (.25, .85)))
    if X.get("wet"):
        o.append(wet_streaks(pig, light(hr["h"], .45), seed=6, op=.7))
        o.append(wet_tips(pig, seed=4))
    o.append(rim_light(allp, L, occl=occl, op=.8, half=10))
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["top"] + Hh["side"] + Hh["bangs"] + Hh["curl"]
    allc = pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in pieces]
    ln = mix(LINE, hr["o"], .3)
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.15), P(Hh["front"], hr["b"])]
    o.append(hair_layer(Hh["top"] + Hh["curl"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4.5), span=(.4, 1), line=ln))
    o.append(hair_layer(Hh["side"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3.5, 4.5), span=(.2, 1), line=ln))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 3.5), span=(.3, 1), line=ln))
    o.append(hair_layer(Hh["loose"], hr["b"], .8, 0, span=(.1, 1)))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .45), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>"
             + R(-90, -140, 180, 210, f"url(#{gid})"))
    ring = angel_ring(0, -36, 54, 50, 204, 336, 17, 16, 4.0, mix(hr["b"], hr["ring"], .66), flow=Hh["flow"], seed=7, op=.85, jag=.6)
    ring += angel_ring(-14, -36, 46, 48, 216, 296, 6, 9, 2.0, light(hr["ring"], .35), flow=Hh["flow"], seed=4, op=.75, band=False)
    o.append(clip_to(mass, shade + ring))
    for c in Hh["side"] + Hh["bangs"]:
        o.append(clump_strands(c, hr["strand"], (-.25,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["side"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["side"], seed=3))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
    o.append(_tie(-1, L) + _tie(1, L))
    return "".join(o)


# ------------------------------------------------------------------ face
def _rain_skin(F, seed=4):
    """Rain on the face without tear-like tracks: beads on the cheeks, nose, chin and a wet sheen along the jaw."""
    rnd = random.Random(seed)
    o = [tline([(-47, 30), (-45, 42), (-41, 52)], 1.5, "#eef4ff", op=.5), tline([(46, 28), (44, 41), (40, 51)], 1.4, "#eef4ff", op=.45),
         tline([(-8, 60), (-7.6, 66)], 1.2, "#eef4ff", op=.55), E(-2.5, F["nose"] - 8, 2.4, 1.4, "#ffffff", op=.5, flt="blur2")]
    for (x, y) in ((-39, 36), (38, 42), (-30, 50), (27, 29), (8, 60), (-44, 12), (45, 10)):
        o.append(droplet(x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), rnd.uniform(1.3, 2.2)))
    return "".join(o)


def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65),
             crescent(fd, (9, 2), sk["s"], .75)]
    for s in (-1, 1):
        inner.append(E(s * (F["ix"] + 17), F["eye_y"] - 15, 16, 5, sk["s"], op=.16 if s < 0 else .28, flt="blur2"))
    inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 12} H -80 Z",
                         hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["o"], (2.5, 6), .5)))
    # round, rosy cheeks, pink nose tip, a little chin shadow
    for s in (-1, 1):
        inner.append(E(s * 32, F["eye_y"] + 22, 15, 9, "#ff8a7a", op=.42, flt="blur6"))
    inner.append(E(1, F["nose"] + 1, 5, 3.4, "#ff8a7a", op=.3, flt="blur2"))
    inner.append(E(0, 67, 9, 4, sk["s"], op=.35, flt="blur2"))
    if X.get("blush"):
        inner.append(blush(F, sk, 1.1, 6))
    if X.get("wet"):
        inner.append(_rain_skin(F))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _curious(F, sk, L, w=1.0, shape="small"):
    """Tiny open 'ooh' mouth: a small rounded oval with a pink tongue and one upper tooth hint."""
    my = F["mouth"] - 1
    ln = mix(LINE, sk["o"], .3)
    top = [(-6.2 * w, my - 1.2), (-2, my - 2.8), (2, my - 2.8), (6.2 * w, my - 1.2)]
    bot = [(6.2 * w, my - 1.2), (5.4 * w, my + 4.2), (0, my + 7.2), (-5.4 * w, my + 4.2)]
    shp = spline(top + bot[1:], closed=True, corners=(0, 3))
    inside = mix("#2a0c14", L["shade"], .2)
    tongue = mix(mix("#d06a72", sk["o"], .3), L["shade"], .08)
    inner = P(shp, inside) + E(0, my + 6.4, 4.8 * w, 2.8, tongue) + E(-.8, my + 5.6, 1.8, .8, light(tongue, .3), op=.6)
    inner += P(f"M {-4.6 * w:.1f},{my - 2.4:.1f} Q 0,{my - 3.6:.1f} {4.6 * w:.1f},{my - 2.4:.1f} L {4 * w:.1f},{my + .6:.1f} Q 0,{my + 1.6:.1f} {-4 * w:.1f},{my + .6:.1f} Z", "#fbf7f3", op=.95)
    return "".join([clip_to(shp, inner), P(shp, stroke=ln, sw=1.1), tline(top, 1.7, LINE, "brush"),
                    tline([(-3.5, my + 10.4), (0, my + 11.2), (3.5, my + 10.4)], 2.0, sk["s"], op=.5)])


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), nose(F, sk, L, .5, bridge=False)]
    if X["mouth"] == "curious":
        o.append(_curious(F, sk, L))
    else:
        o.append(mouth(X["mouth"], F, sk, L, .85))
    if X.get("sludge"):
        cx, cy = mouth_corner("smile" if X["mouth"] in ("curious", "smile") else X["mouth"], F, .85, 1)
        o.append(sludge(cx - 1, cy + 1, 22, side=1))
    return "".join(o)


def _brows(F, X, Pm, L, over_hair):
    col = tint(BROW, L, .4)
    sh = brow_pair(F, Pm, X["brow"] or "soft", col, 2.8, .86, 9, dy=-2.5)
    return f'<g opacity=".5">{sh}</g>' if over_hair else sh


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
    if X.get("sweat"):
        o.append(sweat(-46, -6, .9))
    return "".join(o)


# ------------------------------------------------------------------ raincoat bust (head frame, down to y=270)
def _coat_half(nw, sw=80, sy=128, tr=96, bot=94):
    half = [(nw + 1, tr - 10), (nw + 6, tr + 2), (sw * .46, tr + 20), (sw * .74, sy - 6), (sw * .94, sy + 8),
            (sw, sy + 36), (sw + (bot - sw) * .5, 200), (bot, 270)]
    return half


def _bust_shape(nw):
    half = _coat_half(nw)
    bot = half[-1][0]
    full = [(-x, y) for x, y in half[::-1]] + half
    n = len(full)
    return spline(full + [(bot, 278), (-bot, 278)], closed=True, corners=(0, n - 1, n, n + 1))


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .45)])}</defs>" + R(-200, 170, 400, 110, f"url(#{gid})"))


def _button(x, y, L, r=4.6):
    b = cloth_tones(BUTTON, L, .5)
    return (C(x, y + .8, r, b["o"], op=.5) + C(x, y, r, b["b"], stroke=LINE, sw=1.2) + C(x, y, r * .5, b["s"], stroke=mix(LINE, b["o"], .4), sw=.7)
            + C(x - r * .35, y - r * .4, r * .26, "#ffffff", op=.8))


def _neck_layers(F, sk, L, X, nsvg, nd):
    """back = the hood bunched behind the neck; front = rolled stand collar + the hood's front edges."""
    ct = cloth_tones(COAT, L, .4)
    lt = cloth_tones(COAT_LINING, L, .25)
    hood = spline([(-66, 118), (-70, 96), (-58, 74), (-30, 60), (0, 56), (30, 60), (58, 74), (70, 96), (66, 118), (0, 122)], closed=True, corners=())
    back = [P(hood, ct["s"], stroke=LINE, sw=1.9),
            clip_to(hood, P(spline([(-34, 62), (0, 58), (34, 62), (30, 100), (0, 108), (-30, 100)], closed=True), lt["s"])
                    + crescent(hood, (-6, 5), ct["o"], .6)
                    + tline([(-50, 86), (-34, 72), (-22, 66)], 3, ct["h"], op=.55) + tline([(50, 86), (36, 72), (24, 66)], 2, ct["h"], op=.4))]
    # shadow under the chin on the hood lining
    back.append(clip_to(hood, E(0, 62, 36, 14, lt["o"], op=.7, flt="blur2")))
    o = dict(neck=nsvg, back="".join(back), hood=hood)
    f = []
    leaves = []
    for s_ in (-1, 1):
        # front half of the rolled collar: a plump lobe hugging the neck, meeting at the zipper
        pts = [(s_ * 1.5, 112), (s_ * 18, 108), (s_ * 40, 98), (s_ * 52, 84), (s_ * 40, 76), (s_ * 22, 84), (s_ * 10, 90), (s_ * 1.5, 92)]
        d = spline(pts, closed=True, corners=(0, 7), tension=.9)
        leaves.append(d)
        f.append(P(d, ct["b"], stroke=LINE, sw=1.9))
        f.append(clip_to(d, crescent(d, (5, 4) if s_ > 0 else (-2, 5), ct["s"], .9)
                         + tline([(s_ * 8, 108), (s_ * 30, 100), (s_ * 46, 86)], 2, ct["h"], op=.5)
                         + tline([(s_ * 12, 96), (s_ * 28, 88)], 1, ct["o"], op=.6)))
        f.append(seam([(s_ * 5, 105), (s_ * 22, 100), (s_ * 40, 90)], light(ct["b"], .4), .8, "3 2.2", .6))
    # zipper pull / snap at the centre of the collar
    f.append(tline([(0, 92), (0, 114)], 1.5, LINE, "even"))
    f.append(R(-3.2, 100, 6.4, 7.4, tint("#d9d9de", L, .3), rx=1.6, stroke=LINE, sw=1.0))
    f.append(rim_light(leaves, L, occl=[nd], op=.85, half=0))
    o["front"] = "".join(f)
    return o


def _drops(L, rnd_seed, spots):
    rnd = random.Random(rnd_seed)
    o = []
    for (cx, cy, rx, ry, n) in spots:
        for _ in range(n):
            o.append(droplet(cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry), rnd.uniform(1.3, 2.3), "#f4f8ff"))
    return "".join(o)


def _bust_torso(F, sk, L, X):
    bd = _bust_shape(F["neck"])
    ct = cloth_tones(COAT, L, .4)
    lt = cloth_tones(COAT_LINING, L, .25)
    o = [outline(bd, 1.3), P(bd, ct["b"])]
    det = [crescent(bd, (24, 6), ct["s"], .95),
           # the coat pinches under the arms: shadow + a fold fan
           tline([(-78, 150), (-86, 204), (-90, 278)], 14, ct["s"], op=.55), tline([(80, 150), (88, 204), (92, 278)], 16, ct["o"], op=.5),
           fold_fan((-82, 172), 90 - 33, 3, 30, 24, ct["s"], 2.4, seed=2, op=.6), fold_fan((84, 172), 90 + 33, 3, 30, 24, ct["o"], 2.4, seed=3, op=.55),
           # placket
           P("M -11,112 L 11,112 L 12,290 L -12,290 Z", mix(ct["b"], ct["h"], .25), op=1),
           tline([(-11, 112), (-12, 290)], 1.4, LINE, "even"), tline([(11, 112), (12, 290)], 1.4, LINE, "even"),
           seam([(-6.8, 114), (-7.4, 290)], ct["o"], .8, "3 2.4", .8), seam([(6.8, 114), (7.4, 290)], ct["o"], .8, "3 2.4", .8)]
    # vinyl sheen: soft streaks on the shoulders and chest
    det += [tline([(-72, 134), (-66, 168), (-60, 200)], 6, ct["h"], op=.5), tline([(-60, 140), (-56, 168)], 2.4, ct["h"], op=.7),
            tline([(64, 140), (70, 172)], 3, ct["h"], op=.45)]
    # patch pockets with flaps
    for s_ in (-1, 1):
        fl = spline([(s_ * 24, 206), (s_ * 64, 204), (s_ * 66, 222), (s_ * 44, 230), (s_ * 23, 224)], closed=True, corners=(0, 1), tension=.5)
        det.append(P(fl, ct["b"], stroke=LINE, sw=1.5) + clip_to(fl, crescent(fl, (5, 4), ct["s"], .85))
                   + seam([(s_ * 27, 210), (s_ * 62, 208.5), (s_ * 63.5, 220), (s_ * 44, 226), (s_ * 26.5, 221)], light(ct["b"], .4), .8, "3 2.2", .7))
        det.append(_button(s_ * 44, 224, L, 3.6))
    for y in (150, 188, 250):
        det.append(_button(0, y, L))
    if X.get("wet"):
        det.append(_drops(L, 5, [(-60, 170, 22, 40, 7), (62, 176, 22, 40, 6), (0, 130, 30, 10, 3)]))
        det.append(tline([(-44, 134), (-42, 160), (-43, 178)], 1.3, "#f4f8ff", op=.6) + tline([(46, 150), (45, 175)], 1.2, "#f4f8ff", op=.5))
    o.append(clip_to(bd, "".join(det)))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o)


# ------------------------------------------------------------------ head
def _expr(expr):
    """Signature default: wide curious eyes, small open mouth, soft raised brows. Keys the caller passes win."""
    given = expr or {}
    X = norm_expr(expr, mouth="curious", brow="soft")
    if given.get("brow") is None and ("brow" in given or any(given.get(k) for k in ("tears", "welling", "sweat"))):
        X["brow"] = "worried" if (given.get("tears") or given.get("welling")) else "soft"
    return X


def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(**FACE)
    Pm = eye_params("big", **EYE)
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"] - 1, 40, 104, scm=2)
    ears = [ear(s_, F, sk, L, .8) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, X, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"], torso=_bust_torso(F, sk, L, X) if body else "")
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, E(-ex - 5, et + 4, 9, 8, "#ff8a86", op=.3, flt="blur2") + E(ex + 5, et + 4, 9, 8, "#ff8a86", op=.3, flt="blur2")))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_brows(F, X, Pm, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~69, hair top ~-110. body=True draws the raincoat bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["neck"] + H["torso"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure (drawn in head-frame units, then scaled)
HS = 1.42          # head scale in the figure frame
HY = 178.0         # figure-frame y of the head origin (face centre)
GROUND = (965 - HY) / HS   # soles, in head units
HEM = 356


def _place(svg, rot=0.0, pivot=(0, 56)):
    t = f"translate(0,{HY}) scale({HS})"
    if rot:
        t += f" translate({pivot[0]},{pivot[1]}) rotate({rot}) translate({-pivot[0]},{-pivot[1]})"
    return f'<g transform="{t}">{svg}</g>'


def _coat_torso_d(nw):
    half = _coat_half(nw)
    half = half + [(half[-1][0] + 4, 322), (half[-1][0] + 8, HEM)]
    full = [(-x, y) for x, y in half[::-1]] + half
    n = len(full)
    hem = [(half[-1][0] - 2, HEM + 7), (half[-1][0] * .5, HEM + 10), (0, HEM + 9), (-half[-1][0] * .5, HEM + 10), (-half[-1][0] + 2, HEM + 7)]
    return spline(full + hem, closed=True, corners=(0, n - 1, n, n + 1, n + len(hem)))


def _ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _sleeve(sh, el, wr, side, L):
    ct = cloth_tones(COAT, L, .4)
    out = [(0, 17), (.3, 20), (.7, 19.5), (1.0, 18.4), (1.25, 18.6), (1.7, 17.6), (2, 16.6)]
    inn = [(0, 17), (.3, 19), (.7, 18), (1.0, 17), (1.25, 17.4), (1.7, 16.8), (2, 16)]
    S = limb([sh, el, wr], out, inn, side)
    d = S["d"]
    t = S["tangent"](1.9)
    c = S["axis"](1.84)
    n = vperp(t)
    cuff = [vadd(c, vmul(n, -18)), c, vadd(c, vmul(n, 18))]
    inner = [crescent(d, (8, 2), ct["s"], .9),
             fold_fan(el, _ang(sh, el) + 90 + side * 20, 3, 22, 26, ct["s"] if side < 0 else ct["o"], 2.0, seed=4 + side, op=.7),
             fold(vadd(S["axis"](.35), (side * 3, 0)), vadd(S["axis"](.8), (side * 4, 2)), 1.8, ct["s"], .1, .55),
             tline(cuff, 4.2, ct["s"], "even", op=.9), tline([vadd(p, vmul(t, 2.4)) for p in cuff], 1.1, ct["h"], "even", op=.8),
             tline([vadd(p, vmul(t, -2.6)) for p in cuff], 1.1, LINE, "even", op=.75),
             tline([vadd(S["axis"](.25), (-side * 14, 0)), vadd(S["axis"](.7), (-side * 14, 2))], 4, ct["h"], op=.55)]
    return P(d, ct["b"], stroke=LINE, sw=2.0) + clip_to(d, "".join(inner)), d


def _rabbit(L):
    """Little stuffed rabbit seen from the front, in head units; origin = the middle of its face."""
    rt = cloth_tones(RABBIT, L, .2)
    it = cloth_tones(RABBIT_IN, L, .15)
    body = spline([(-24, 20), (-31, 44), (-28, 70), (-12, 80), (12, 80), (28, 70), (31, 44), (24, 20)], closed=True)
    head = spline([(0, -24), (20, -22), (31, -6), (31, 8), (18, 20), (0, 23), (-18, 20), (-31, 8), (-31, -6), (-20, -22)], closed=True)
    e1 = spline([(-14, -18), (-23, -40), (-26, -62), (-18, -70), (-10, -62), (-6, -38), (-3, -20)], closed=True)
    e1i = spline([(-14, -24), (-20, -42), (-20, -60), (-17, -63), (-13, -56), (-9, -40)], closed=True)
    e2 = spline([(14, -18), (24, -34), (34, -46), (42, -42), (42, -33), (31, -22), (22, -14)], closed=True)   # floppy, folds over
    e2i = spline([(18, -20), (27, -31), (35, -40), (38, -38), (32, -28), (24, -20)], closed=True)
    o = [P(body, rt["b"], stroke=LINE, sw=1.9), clip_to(body, crescent(body, (6, 2), rt["s"], .9) + tline([(-18, 40), (-20, 62)], 4, rt["h"], op=.5)),
         P(e1, rt["b"], stroke=LINE, sw=1.7), clip_to(e1, crescent(e1, (5, 2), rt["s"], .9)) + P(e1i, it["b"]),
         P(e2, rt["b"], stroke=LINE, sw=1.7), clip_to(e2, crescent(e2, (5, 2), rt["s"], .9)) + P(e2i, it["b"], op=.95),
         P(head, rt["b"], stroke=LINE, sw=1.9), clip_to(head, crescent(head, (7, 2), rt["s"], .9) + E(-12, -8, 9, 6, rt["h"], op=.6, flt="blur2")
                                                       + E(-17, 9, 6, 4, it["b"], op=.55, flt="blur2") + E(17, 9, 6, 4, it["b"], op=.55, flt="blur2"))]
    # face: bead eyes, Y nose, stitched cheeks
    for s_ in (-1, 1):
        o.append(E(s_ * 11, -1, 3.6, 4.2, "#2a1c1e", stroke=LINE, sw=.8) + C(s_ * 11 - .9, -2.4, 1.1, "#ffffff", op=.9))
    o.append(E(0, 6.4, 3.4, 2.4, it["s"], stroke=LINE, sw=1.0) + tline([(0, 8.6), (0, 11), (-3, 13)], 1.0, LINE, "even") + tline([(0, 11), (3, 13)], 1.0, LINE, "even"))
    o.append(tline([(-24, 3), (-20, 4)], .9, LINE, "even", op=.6) + tline([(20, 4), (24, 3)], .9, LINE, "even", op=.6))
    # red ribbon at its neck
    rb = cloth_tones(TIE, L, .4)
    o.append(P(spline([(-20, 22), (0, 27), (20, 22), (20, 29), (0, 34), (-20, 29)], closed=True, corners=(0, 2, 3, 5)), rb["b"], stroke=LINE, sw=1.3))
    o.append(P(spline([(0, 28), (-11, 22), (-13, 34), (-3, 31)], closed=True), rb["b"], stroke=LINE, sw=1.2) + P(spline([(0, 28), (11, 22), (13, 34), (3, 31)], closed=True), rb["s"], stroke=LINE, sw=1.2)
             + C(0, 28.4, 3, rb["s"], stroke=LINE, sw=1.1))
    # a tiny stitched patch on the belly
    o.append(P(spline([(-9, 48), (3, 46), (7, 56), (-3, 62), (-10, 56)], closed=True, tension=.5), mix(rt["b"], "#d8b88e", .5), stroke=LINE, sw=1.0)
             + seam([(-7, 50), (2, 49), (5, 55), (-3, 59), (-8, 55)], "#8a6a4a", .7, "2 1.6", .8))
    return "".join(o), (body, head, e1, e2)


def _leg(hip, kn, an, side, L, sk):
    out = [(0, 27), (.5, 23.4), (1.0, 19.6), (1.25, 19.4), (1.7, 14.4), (2, 13)]
    inn = [(0, 27), (.5, 22.4), (1.0, 18.4), (1.25, 18.6), (1.7, 14), (2, 12.8)]
    A = limb([hip, kn, an], out, inn, side)
    d = A["d"]
    o = [P(d, sk["b"], stroke=LINE, sw=2.0),
         clip_to(d, crescent(d, (8, 2), sk["s"], .85) + E(kn[0] + side * 1, kn[1] + 1, 12, 9, "#ff9484", op=.34, flt="blur2")
                 + E(kn[0] - 3, kn[1] - 4, 5, 3.4, sk["h"], op=.6, flt="blur2") + tline([vadd(A["axis"](1.45), (-side * 6, 0)), vadd(A["axis"](1.8), (-side * 5, 0))], 2.2, sk["s"], op=.5))]
    return "".join(o), d, A


def _boot(x, y, side, s, L):
    """Red rain boot (toes turned toward -side)... kit boot plus gloss, sole and a rolled sock."""
    t = cloth_tones(BOOT, L, .6)
    base = shoe(x, y, side, "boot", BOOT, s, L, height=46, sole="#f0e6d6")
    ex = [tline([(-9, -20), (-10, -2), (-8, 14)], 3.2, t["h"], op=.7), tline([(-7, -19), (-7.4, -8)], 1.4, "#ffffff", op=.7)]
    return base + f'<g transform="translate({x:.1f},{y:.1f}) scale({side * s:.3f},{s:.3f})">{"".join(ex)}</g>'


def _body(L, X, sk):
    ct = cloth_tones(COAT, L, .4)
    nw = 15
    torso = _coat_torso_d(nw)
    o = []
    # --- legs and boots (weight on the viewer-right leg, the other knee tucked in a little)
    legs = []
    stance = {-1: dict(hip=(-26, 320), kn=(-24, 430), an=(-30, 508)), 1: dict(hip=(26, 320), kn=(22, 430), an=(29, 508))}
    ls = []
    for side in (-1, 1):
        st = stance[side]
        svg, d, A = _leg(st["hip"], st["kn"], st["an"], side, L, sk)
        ls.append(svg)
        legs.append(d)
    o.append("".join(ls))
    # a band-aid on one knee
    kx, ky = stance[-1]["kn"]
    ba = spline([(kx - 11, ky + 1), (kx + 7, ky - 7), (kx + 11, ky - 1), (kx - 7, ky + 7)], closed=True, tension=.4)
    o.append(clip_to(legs[0], P(ba, "#f3d2a6", stroke=LINE, sw=1.0) + P(spline([(kx - 3.4, ky + 2), (kx + 2.6, ky - 3.2), (kx + 4, ky - 1.2), (kx - 2, ky + 3.6)], closed=True, tension=.3), "#e9b97c")
                           + tline([(kx - 8, ky + 2), (kx + 6, ky - 5.4)], .7, "#c89a60", "even", op=.7)))
    for side in (-1, 1):
        an = stance[side]["an"]
        o.append(_boot(an[0] + side * 1, GROUND - 36 * 1.2, -side, 1.2, L))   # toes turned in
        # rolled white sock cuff peeking above the boot
    o.append(rim_light(legs, L, op=.85, up=.2, half=0))
    # --- torso (coat)
    tor = [outline(torso, 1.3), P(torso, ct["b"])]
    det = [crescent(torso, (22, 6), ct["s"], .95),
           soft_light(torso, L, (-120, 120, 240, 280), .16, .3, .1, .6)]
    # side pinch folds and hem folds, belly roundness
    det += [tline([(-70, 190), (-78, 280), (-84, 372)], 14, ct["s"], op=.5), tline([(72, 190), (80, 280), (86, 372)], 16, ct["o"], op=.45),
            E(6, 300, 46, 40, ct["h"], op=.28, flt="blur6"),
            fold((-40, 330), (-52, HEM), 3.0, ct["s"], .06, .6), fold((44, 332), (56, HEM), 3.0, ct["o"], -.06, .55),
            fold((-14, 340), (-20, HEM + 4), 2.4, ct["s"], .05, .5), fold((22, 336), (28, HEM + 4), 2.4, ct["o"], -.05, .45),
            P("M -11,112 L 11,112 L 13,390 L -13,390 Z", mix(ct["b"], ct["h"], .25)),
            tline([(-11, 112), (-13, 390)], 1.4, LINE, "even"), tline([(11, 112), (13, 390)], 1.4, LINE, "even"),
            seam([(-6.8, 114), (-8, 390)], ct["o"], .8, "3 2.4", .8), seam([(6.8, 114), (8, 390)], ct["o"], .8, "3 2.4", .8)]
    for s_ in (-1, 1):
        fl = spline([(s_ * 24, 270), (s_ * 62, 268), (s_ * 64, 286), (s_ * 43, 294), (s_ * 23, 288)], closed=True, corners=(0, 1), tension=.5)
        det.append(P(fl, ct["b"], stroke=LINE, sw=1.5) + clip_to(fl, crescent(fl, (5, 4), ct["s"], .85))
                   + seam([(s_ * 27, 274), (s_ * 60, 272.5), (s_ * 61.5, 284), (s_ * 43, 290), (s_ * 26.5, 285)], light(ct["b"], .4), .8, "3 2.2", .7))
        det.append(_button(s_ * 43, 288, L, 3.6))
    for y in (150, 205, 260, 315):
        det.append(_button(0, y, L))
    # the hem: a double stitched band
    det.append(tline([(-96, HEM - 9), (0, HEM - 5), (96, HEM - 9)], 1.2, ct["o"], "even", op=.7) + seam([(-96, HEM - 14), (0, HEM - 10), (96, HEM - 14)], light(ct["b"], .4), .8, "3 2.2", .7))
    det.append(tline([(-60, 180), (-66, 230), (-70, 290)], 5, ct["h"], op=.5) + tline([(58, 190), (63, 240)], 3, ct["h"], op=.4))
    if X.get("wet"):
        det.append(_drops(L, 9, [(-58, 280, 28, 80, 9), (60, 280, 28, 80, 9), (0, 340, 60, 20, 5)]))
        det.append(tline([(-48, 250), (-46, 300), (-47, 320)], 1.4, "#f4f8ff", op=.6) + tline([(50, 270), (49, 310)], 1.2, "#f4f8ff", op=.5))
    tor.append(clip_to(torso, "".join(det)))
    return dict(torso="".join(tor), torso_d=torso, nw=nw, stance=stance, legs="".join(o))


def _arm_hug(L, sk, rabbit):
    """Viewer-right arm: sleeve from the shoulder, elbow out, forearm folded across the rabbit, little hand gripping."""
    sh = (66, 138)
    wr = (22, 226)
    el = ik2(sh, wr, 70, 66, bend=-1)
    sl, sld = _sleeve(sh, el, wr, 1, L)
    ang = _ang(el, wr)
    hd = hand(wr[0], wr[1], "hold", 1, 1.0, ang, SKIN, sk=sk, L=L)
    return sl, sld, hd, (sh, el, wr)


def _arm_reach(L, sk):
    """Viewer-left arm: reaching out and down to hold her big brother's hand."""
    sh = (-66, 138)
    wr = (-88, 244)
    el = ik2(sh, wr, 70, 64, bend=-1)
    sl, sld = _sleeve(sh, el, wr, -1, L)
    ang = 24
    hd = hand(wr[0], wr[1], "hold", -1, 1.0, ang, SKIN, sk=sk, L=L)
    return sl, sld, hd, (sh, el, wr)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): coat, rolled hood, red boots with toes turned in; left hand reaching for her
    brother, right arm hugging a stuffed rabbit; head tipped up toward him. Returns (svg, 0.6)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    Hp = _head_parts(X, L, body=False)
    sk = Hp["sk"]
    B = _body(L, X, sk)
    tilt = -7
    rb, (rb_body, rb_head, rb_e1, rb_e2) = _rabbit(L)
    a_r, a_r_d, h_r, (sh_r, el_r, wr_r) = _arm_hug(L, sk, rb)
    a_l, a_l_d, h_l, _ = _arm_reach(L, sk)
    ct = cloth_tones(COAT, L, .4)
    body = [Hp["nback"], Hp["neck"], B["legs"], B["torso"]]
    body.append(a_l + h_l)
    # redraw the shoulder tops of the coat over the sleeve caps (set-in sleeves)
    body.append(Hp["nfront"])
    body.append(G(rb, 18, 168, 1.0, rot=-4))
    body.append(a_r)
    body.append(h_r)
    body.append(rim_light([B["torso_d"]], L, op=.9, half=0, occl=[a_l_d, a_r_d]))
    svg = _place(Hp["back"], tilt) + _place("".join(body)) + _place(Hp["face"], tilt)
    return svg, 0.6
