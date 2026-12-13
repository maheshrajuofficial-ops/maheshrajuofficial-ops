"""Elder Cassius Holloway (late 50s): Concord Elder, Solenne's father (Ch 12 onward).

One look (VARIANTS = [None]): tall, lean and severe. Slicked-back silver hair with a sharp widow's peak,
cold pale-blue eyes (the Holloway eyes, same shape language as Solenne's), a clean-shaven long face with a
few fine lines, white-and-gold Concord robes with a high gold-edged collar and a wide Pyre-grade gold sash
worn from the viewer-right shoulder to the viewer-left hip. Signature default: level, lidded stare, mouth a
straight line, one brow a hair higher. Signature pose: the viewer-right hand held out flat, palm down, the way
he rests it on a child's head to approve; the other hand hangs with a gold signet ring.
Endearing detail (the family tell): one strand of silver always escapes the slick-back over the viewer-right
temple, exactly where Solenne's escapes.
"""
import math, random
from art import *
from cast.kit import *
from cast.otto import _soft, _set_in, _ang, _across, _lf, _hf
from cast.hask import _cl, _bust_fade
from cast.solenne import _gold, _white, _trim

READY = True
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#f1e4e2"
HAIR, HAIR_HI = "#dfe4ee", "#ffffff"
HAIR_SH, HAIR_OC = "#8e9fc8", "#66789f"
IRIS = "#9fcbee"
BROW = "#8890a8"
ROBE, ROBE_SH, ROBE_OC = "#f1efe9", "#9eabcd", "#6d7aa4"
GOLD, GOLD_D, GOLD_HI = "#d4a640", "#7c5718", "#f6dc8c"
SASH, SASH_D = "#e2b446", "#8a5f16"
UNDER = "#cfd3e0"
TROUSER = "#b4bad0"
SHOE = "#2a2630"

PROFILE = dict(name="Elder Cassius Holloway", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, robe=ROBE, gold=GOLD),
               notes="Silver slick-back, widow's peak, one escaped strand over the viewer-right temple. Gold Pyre sash from the "
                     "viewer-right shoulder to the viewer-left hip. Signet ring on the viewer-left hand.")

FACE = dict(arch="adult_m", width=.93, jaw=.94, length=1.1)
EYE = dict(w=29, hu=10.6, hl=6.0, slant=2.6, r=10.6, lid=.14, lash=3.4, crease=4.8, flick=4.2, lashes=2)


def _tones(L):
    ut = _white(ROBE, L)
    return ut


# ------------------------------------------------------------------ hair
def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = spline([(-50, -20), (-56, -58), (-38, -92), (-4, -108), (30, -102), (52, -76), (56, -32), (50, 0), (36, 10), (-36, 10)], closed=True)
    H["nape"] = [_cl((-48, -8), (-54, 22), 16, .1, 0, wet=W, belly=.4), _cl((48, -8), (54, 22), 16, -.1, 0, wet=W, belly=.4)]
    # slick-back: a widow's peak at the front hairline, everything combed back
    H["front"] = spline([(-50, -22), (-52, -58), (-36, -90), (-4, -104), (30, -98), (50, -70), (52, -26), (44, -34), (34, -52), (16, -58),
                         (0, -44), (-16, -58), (-34, -52), (-44, -34)], closed=True, corners=(10,))
    H["top"] = [_cl((-24, -60), (-30, -102), 22, .2, 0, wet=W, belly=.45), _cl((-8, -54), (-6, -108), 22, .08, 0, wet=W, belly=.45),
                _cl((8, -54), (22, -106), 22, -.15, 0, wet=W, belly=.45), _cl((26, -56), (46, -92), 20, -.22, 0, wet=W, belly=.45),
                _cl((-40, -48), (-52, -88), 18, .25, 0, wet=W, belly=.45), _cl((42, -44), (56, -70), 16, -.2, 0, wet=W, belly=.45)]
    H["side"] = [_cl((-46, -40), (-50, -2), 13, .1, 0, wet=W, belly=.4), _cl((46, -40), (50, -2), 13, -.1, 0, wet=W, belly=.4)]
    H["bangs"] = [_cl((-34, -50), (-40, -34), 8, .05, 0, wet=W, belly=.3), _cl((34, -50), (40, -34), 8, -.05, 0, wet=W, belly=.3)]
    # the family tell: one strand escapes over the viewer-right temple, down by the cheek
    H["loose"] = [_cl((40, -54), (50, -8), 4.4, -.5, .5, wet=W)]
    H["flow"] = (0, -98)
    return H


def _hair_tones(L, wet=False):
    hr = hair_tones(HAIR, L, HAIR_HI)
    b = hr["b"]
    if wet:
        b = hr["b"] = mix(b, tint("#a9b9dc", L, .6), .38)
    hr["s"] = mix(mix(b, tint(HAIR_SH, L, .6), .5), L["shade"], .1)
    hr["o"] = mix(mix(b, tint(HAIR_OC, L, .6), .74), L["shade"], .2)
    hr["strand"] = mix(b, hr["o"], .6)
    return hr


def _hair_back(Hh, hr, L, occl=()):
    back = mix(hr["s"], hr["o"], .5)
    ds = [Hh["dome"]] + [c.d for c in Hh["nape"]]
    return "".join([outline(ds, 1.5), P(Hh["dome"], back), hair_layer(Hh["nape"], mix(hr["b"], hr["s"], .7), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1)),
                    rim_light(ds, L, occl=occl, op=.8, half=10)])


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["top"] + Hh["side"] + Hh["bangs"]
    allc = pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in pieces]
    ln = mix(LINE, hr["o"], .4)
    o = [outline(mass + [c.d for c in Hh["loose"]], 1.2), P(Hh["front"], hr["b"])]
    o.append(hair_layer(Hh["top"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4.5), span=(.3, 1), line=ln))
    o.append(hair_layer(Hh["side"] + Hh["bangs"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 3.5), span=(.2, 1), line=ln))
    o.append(hair_layer(Hh["loose"], hr["b"], .8, 0, span=(.1, 1)))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .4), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -150, 180, 220, f"url(#{gid})"))
    ring = angel_ring(0, -52, 52, 46, 200, 340, 13, 12, 3.2, mix(hr["b"], hr["ring"], .5), flow=Hh["flow"], seed=7, op=.8, jag=.6)
    o.append(clip_to(mass, shade + ring))
    for c in Hh["top"][:4]:
        o.append(clump_strands(c, hr["strand"], (-.2,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["top"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["top"], seed=3))
    o.append(rim_light(mass + [c.d for c in Hh["loose"]], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ face
def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65), crescent(fd, (9, 2), sk["s"], .85)]
    for s in (-1, 1):
        inner.append(_soft(s * (F["ix"] + 14), F["eye_y"] - 9, 19, 8, sk["s"], .34 if s < 0 else .5))
        inner.append(_soft(s * (F["ix"] + 18), F["eye_y"] + 25, 18, 10, "#ff8a94", .14))
    inner.append(_soft(1, F["nose"] + 1, 7, 4.5, "#ff8a94", .2))
    # fine age lines: forehead, nasolabial, and a faint frown crease
    ln = mix(sk["o"], sk["s"], .4)
    for k, y in enumerate((-58, -48)):
        inner.append(tline([(-24 + k * 3, y), (-6, y - 1.6), (10, y - .6), (26 - k * 3, y + .4)], 1.1, ln, "lens", op=.35))
    for s in (-1, 1):
        inner.append(tline([(s * 14, F["nose"] - 2), (s * 20, F["mouth"] - 4), (s * 21, F["mouth"] + 4)], 1.4, ln, "lens", op=.5))
        inner.append(tline([(s * 4, F["brow"] + 1), (s * 4.5, F["eye_y"] - 4)], 1.1, ln, "lens", op=.45))
    inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 8} H -80 Z", hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["s"], (2, 6), .6)))
    if X.get("blush"):
        inner.append(blush(F, sk))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), nose(F, sk, L, .9)]
    my = F["mouth"]
    if X["mouth"] in ("flat", "tiny", "smile", "smirk", "frown"):
        o.append(_soft(0, my + 3, 8, 3.4, mix(sk["lip"], "#c8707e", .3), .6))
    o.append(mouth(X["mouth"], F, sk, L, .9))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, .9, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _brows(F, X, Pm, L, over_hair):
    """Silver-gray brows, sharp: the viewer-right one a hair higher by default."""
    col = tint(BROW, L, .4)
    if X["brow"]:
        sh = brow_pair(F, Pm, X["brow"], col, 3.2, .96, 8.0)
    else:
        sh = (brow(-1, Pm, -F["ix"], F["eye_y"] + .4, "sharp", col, 3.2, .96, 8.0) + brow(1, Pm, F["ix"], F["eye_y"] - 2.6, "flat", col, 3.2, .96, 8.0))
    return sh if not over_hair else f'<g opacity=".4">{sh}</g>'


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-40, -24, .9))
    return "".join(o)


# ------------------------------------------------------------------ robe details
def _sash(L):
    b = tint(SASH, L, .45)
    return dict(b=b, s=mix(tint(SASH_D, L, .45), L["shade"], .15), h=mix(tint(GOLD_HI, L, .3), L["key"], .25))


def _crest(x, y, s=1.0, rot=0, L=None):
    """Pyre-grade crest: a gold flame in a ring."""
    g_ = _gold(L or LIT_DEFAULTS)
    g = (C(0, 0, 10, g_["b"], stroke=LINE, sw=1.3) + C(0, 0, 7.6, g_["s"], op=.7)
         + P("M 0,-7 C 4,-3 5,0 4,3 C 3,6 -3,6 -4,3 C -5,0 -2,-2 0,-7 Z", g_["h"], stroke=LINE, sw=.7)
         + P("M -6.5,-4 Q -7.4,0 -5,5", stroke="#ffffff", sw=.8, op=.45))
    return G(g, x, y, s, rot=rot)


def _neck_layers(F, sk, L, X, nsvg, nd):
    """back = robe collar inside, neck, front = high gold-edged mandarin collar meeting at the throat."""
    ut = _tones(L)
    g_ = _gold(L)
    o = dict(neck=nsvg)
    o["back"] = P(spline([(-34, 52), (-24, 46), (0, 44), (24, 46), (34, 52), (40, 96), (-40, 96)], closed=True), ut["o"], stroke=LINE, sw=1.6)
    f = []
    for s_ in (-1, 1):
        cl = spline([(s_ * 21, 50), (s_ * 33, 54), (s_ * 37, 76), (s_ * 40, 104), (s_ * 3, 108), (s_ * 4, 80), (s_ * 12, 62)], closed=True, corners=(0, 3, 4, 5))
        f.append(P(cl, ut["b"], stroke=LINE, sw=1.9))
        f.append(clip_to(cl, crescent(cl, (6, 3) if s_ > 0 else (-2, 5), ut["s"], .9) + tline([(s_ * 28, 56), (s_ * 31, 78), (s_ * 36, 100)], 3, ut["h"], "even", op=.5)))
        f.append(_trim([(s_ * 21, 52), (s_ * 33, 56), (s_ * 36, 76), (s_ * 39, 104)], L, 3.2))
        f.append(_trim([(s_ * 4, 80), (s_ * 3, 108)], L, 2.6))
    f.append(rim_light([P("", "")], L, op=0) if False else "")
    o["front"] = "".join(f)
    return o


def _sash_pts(side_sh, hip, bend=0):
    return [side_sh, lerp(side_sh, hip, .35), lerp(side_sh, hip, .7), hip]


def _bust_torso(F, sk, L, X):
    """White robe with a gold-edged V front, the wide gold sash running from the viewer-right shoulder to the left hip, crest on the chest."""
    B = bust_base(F, sk, L, "m", skin=False)
    bd = B["body_d"]
    ut = _tones(L)
    g_ = _gold(L)
    sh_ = _sash(L)
    o = [outline(bd, 1.3), P(bd, ut["b"])]
    ax = B["arm_x"]
    det = [crescent(bd, (22, 6), ut["s"], .95), soft_light(bd, L, (-180, 90, 360, 200), .3, .3, .05, .7)]
    det.append(tline([(ax + 8, 150), (ax - 2, 206), (ax - 4, 278)], 1.5, LINE, op=.9))
    det.append(fold_fan((ax - 3, 174), 122, 3, 32, 26, ut["s"], 2.4, seed=4, op=.6))
    # under-robe in the V, gold-edged overlaps
    v = spline([(-24, 100), (24, 100), (6, 200), (0, 280), (-6, 200)], closed=True, corners=(0, 1), tension=.5)
    det.append(P(v, ut["s"], op=.8))
    for s_ in (-1, 1):
        e = [(s_ * 26, 104), (s_ * 14, 160), (s_ * 7, 220), (s_ * 4, 280)]
        det.append(tline(e, 1.9, LINE, "even") + _trim([(x - s_ * 4, y) for x, y in e], L, 4.6))
    # the sash: a wide diagonal band with a tapered end and tassels at the viewer-left hip
    a, b = (92, 112), (-52, 288)
    band = ribbon(resample([a, lerp(a, b, .3), lerp(a, b, .65), b], 9), [15, 17, 18, 17, 16, 16, 15, 15, 14])
    det.append(P(band, sh_["b"], stroke=LINE, sw=1.8))
    det.append(clip_to(band, crescent(band, (6, 6), sh_["s"], .9) + tline([a, lerp(a, b, .5), b], 2.4, sh_["h"], "lens", op=.6)
                       + tline([vadd(lerp(a, b, t), (-3, 6)) for t in (.1, .3, .55, .8)], 1.0, sh_["s"], op=.8)))
    o.append(clip_to(bd, "".join(det)))
    o.append(_crest(-60, 168, 1.1, -6, L))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o), B


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = _hair_tones(L, X.get("wet"))
    F = face_shape(**FACE)
    Pm = eye_params("sharp", **EYE)
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, 21, 24, 114, scm=3)
    ears = [ear(s_, F, sk, L, .95) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=clip_to("M -200,-200 H 200 V 110 H -200 Z", NL["neck"]), nfront=NL["front"])
    out["torso"] = _bust_torso(F, sk, L, X)[0] if body else ""
    o = [e[0] for e in ears]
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


def _expr(expr):
    """Signature default: a level, lidded stare and a flat mouth. Keys the caller passes win."""
    return norm_expr(expr, mouth="flat", brow=None)


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~78, hair top ~-108. body=True draws the bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
def _signet(x, y, s=1.0):
    return G(C(0, 0, 3.4, "none", stroke=LINE, sw=3.4) + C(0, 0, 3.4, "none", stroke=GOLD, sw=2) + P("M -2,-3.6 L 2,-3.6 L 2.6,-1 L -2.6,-1 Z", GOLD_HI, stroke=LINE, sw=.6), x, y, s)


def _fig_body(J, X, L, sk):
    H = J["H"]
    ut = _tones(L)
    un = cloth_tones(UNDER, L, .2)
    tr = cloth_tones(TROUSER, L, .15)
    g_ = _gold(L)
    sh_ = _sash(L)
    px, py = J["pit"]
    shL, shR = J["sh"][-1], J["sh"][1]
    o = []
    hem_y = J["ankle"][1][1] - 26
    T = torso_shape(J, ease=7, k=1.0, waist_k=.95, hem_y=hem_y, hem_flare=30)
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    for side in (-1, 1):   # pale breeches and soft shoes just show below the hem
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=.98, ease=3, hem=15, flare=0)
        o.append(P(TL["d"], tr["b"], stroke=LINE, sw=2) + clip_to(TL["d"], crescent(TL["d"], (9, 0), tr["s"], .9)))
        gy = 965 + (H * .02 if side != J["weight"] else 0)
        o.append(shoe(J["ankle"][side][0] + side * 3, gy - 36 * 1.25, side, "shoe", SHOE, 1.25, L, sole="#100c12"))
    # robe
    body = [P(T["d"], ut["b"]), crescent(T["d"], (22, 4), ut["s"], .9), soft_light(T["d"], L, (-150, 190, 300, 400), .3, .25, .1, .6)]
    v = spline([(px - 20, py - 20), (px + 20, py - 20), (cx_w + 10, wy), (cx_h + 8, hem_y), (cx_h - 8, hem_y), (cx_w - 10, wy)], closed=True, corners=(0, 1, 3, 4), tension=.5)
    body.append(P(v, ut["s"], op=.8))
    for sd in (-1, 1):
        e = [(px + sd * 24, py - 18), (_lf(px, cx_w, .5) + sd * 14, py + 60), (cx_w + sd * 9, wy), (cx_h + sd * 8, hem_y - 4)]
        body.append(tline(e, 1.9, LINE, "even") + _trim([(x - sd * 3, y) for x, y in e[:-1]], L, 4.4))
    for k, (dx, w_) in enumerate(((-54, 4.2), (-24, 3.2), (26, 3.6), (58, 3.0))):
        body.append(fold((cx_h + dx, wy + 70), (cx_h + dx * 1.16, hem_y - 6), w_, ut["s"] if k % 2 == 0 else ut["o"], .04 * (1 if k % 2 else -1), .7))
    body.append(fold((px - 40, py + 70), (cx_w - 38, wy - 20), 2.6, ut["s"], .08, .7) + fold((px + 44, py + 66), (cx_w + 40, wy - 18), 2.6, ut["o"], -.08, .6))
    body.append(_trim([(T["left"][-1][0] - 2, hem_y - 5), (cx_h, hem_y - 3), (T["right"][-1][0] + 2, hem_y - 5)], L, 6.0))
    body.append(tline([(T["left"][-1][0] - 2, hem_y - 14), (cx_h, hem_y - 12), (T["right"][-1][0] + 2, hem_y - 14)], 1.1, g_["b"], "even", op=.9))
    o.append(outline(T["d"], 1.3) + P(T["d"], ut["b"]) + clip_to(T["d"], "".join(body)) + P(T["d"], stroke=LINE, sw=2.1))
    # gold sash: shoulder to hip, with two tasselled ends hanging over the robe
    a = (shR[0] - 22, shR[1] - 2)
    b = (cx_w - 52, wy + 36)
    band = ribbon(resample([a, vadd(lerp(a, b, .35), (10, -2)), vadd(lerp(a, b, .7), (4, 0)), b], 10), [14, 17, 19, 19, 18, 17, 17, 16, 16, 15])
    o.append(clip_to(T["d"], P(band, sh_["b"], stroke=LINE, sw=1.9) + clip_to(band, crescent(band, (6, 6), sh_["s"], .9) + tline([a, lerp(a, b, .5), b], 2.6, sh_["h"], "lens", op=.6)
             + tline([vadd(lerp(a, b, t), (-2, 6)) for t in (.15, .35, .6, .85)], 1.0, sh_["s"], op=.8))))
    for k, dx in enumerate((-8, 6)):
        tp = (b[0] + dx + 12, b[1] + 4)
        tl = [tp, (tp[0] - 2 + k * 3, tp[1] + 50), (tp[0] - 4 + k * 5, tp[1] + 92)]
        o.append(tline(tl, 7, LINE, "even") + tline(tl, 5, sh_["b"], "even") + tline(tl[1:], 1.0, sh_["h"], "even", op=.8))
        o.append(P(f"M {tl[2][0] - 4:.1f},{tl[2][1]:.1f} L {tl[2][0] + 4:.1f},{tl[2][1]:.1f} L {tl[2][0] + 6:.1f},{tl[2][1] + 14:.1f} L {tl[2][0] - 6:.1f},{tl[2][1] + 14:.1f} Z", sh_["s"], stroke=LINE, sw=1.0))
    o.append(_crest(px - 46, py + 52, .95, -6, L))
    # arms: the viewer-right hand out flat, palm down (the approving hand); the other hangs with the signet ring
    elL, wrL = (shL[0] - 14, shL[1] + 150), (shL[0] - 10, shL[1] + 262)
    elR, wrR = (shR[0] + 40, shR[1] + 118), (shR[0] + 62, shR[1] + 196)
    SLv = {-1: sleeve(shL, elL, wrL, -1, k=1.0, ease=5.0, cuff=19), 1: sleeve(shR, elR, wrR, 1, k=1.0, ease=5.0, cuff=19)}
    angL, angR = _ang(elL, wrL), _ang(elR, wrR)
    for side in (-1, 1):
        S = SLv[side]
        el = elL if side < 0 else elR
        lay = [P(S["d"], ut["b"], stroke=LINE, sw=2.0),
               clip_to(S["d"], crescent(S["d"], (8, 2), ut["s"], .92) + tline([S["axis"](.15), S["axis"](.9), S["axis"](1.3)], 6, ut["h"], "lens", op=.35)
                       + fold_fan(vadd(el, (-side * 6, -5)), -90 + side * 55 if side > 0 else -90 - 55, 3, 24, 34, ut["o"], 2.0, seed=40 + side, op=.6)
                       + fold(S["axis"](1.15), S["axis"](1.6), 2.4, ut["s"], .1, .7))]
        c0, c1 = _across(S, 1.82, 21, 20, side)
        d0, d1 = _across(S, 1.55, 21, 20, side)
        lay.append(_trim([c0, c1], L, 7.0) + tline([vadd(d0, (0, 0)), vadd(d1, (0, 0))], 1.3, g_["b"], "even", op=.95))
        if side > 0:
            lay.append(rim_light([S["d"]], L, op=.9, up=.15, half=px))
        o.append(_set_in(T, side, "".join(lay)))
    o.append(hand(wrL[0], wrL[1], "relaxed", -1, .94, angL, SKIN, sk=sk, L=L))
    o.append(_signet(wrL[0] + 5, wrL[1] + 52, .9))
    o.append(hand(wrR[0], wrR[1], "open", 1, .94, angR + 10, SKIN, sk=sk, L=L))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): tall, straight-backed, chin high; the viewer-right hand held flat and palm-down. Returns (svg, 1.08)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    H0 = contrapposto(heads=7.5)["H"]
    J = contrapposto(heads=7.5, weight=1, tilt=1.5, sw=H0 * .62, hw=H0 * .5)
    Hp = _head_parts(X, L, body=False)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"])]
    o.append(_fig_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["neck"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    return "".join(o), 1.08
