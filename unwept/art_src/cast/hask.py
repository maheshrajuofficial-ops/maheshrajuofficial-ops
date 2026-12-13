"""Senior Auditor Hask (about 40): the Concord's Auditor with the sleek blue-lens visor (Ch 4, 11, 14, 15).

One look (VARIANTS = [None]): a long, narrow, very composed man in a long gray high-collared Auditor coat with
a double row of silver buttons, black gloves and a slim silver ledger. His eyes are never seen: a sleek gunmetal
visor holds two glowing blue lenses, whose apertures do the acting (wide = open iris, pin = pinhole, half =
shutters, closed = dark slit, dead = dim and flat). A small third lens on a brass arm sits at the viewer-right
temple and whirs. Signature default: cool, flat mouth, one brow a hair higher than the other, chin up.
Endearing detail: the little third lens always turns to look at whatever the main pair is not looking at.
"""
import math, random
from art import *
from cast.kit import *
from cast.otto import _soft, _set_in, _ang, _across, _lf, _hf

READY = True
VARIANTS = [None]

# ------------------------------------------------------------------ palette
SKIN = "#ecd8d0"
HAIR, HAIR_HI = "#3c404e", "#9aa4bc"
SILVER = "#aab2c4"
BROW = "#343846"
COAT = "#6a7080"
COAT_D = "#3e4352"
LENS = "#5ccaff"
VISOR, VISOR_HI = "#262a36", "#7686a8"
STEEL, STEEL_D, STEEL_HI = "#aeb6c6", "#5a6278", "#f2f6ff"
BRASS, BRASS_D, BRASS_HI = "#c9a14a", "#6e5018", "#f6dc8c"
GLOVE = "#1c1a24"
TROUSER = "#2a2d3a"
SHOE = "#1e1a22"
SHIRT = "#e6e4e8"

PROFILE = dict(name="Senior Auditor Hask", palette=dict(skin=SKIN, hair=HAIR, lens=LENS, coat=COAT, visor=VISOR),
               notes="Never shows his eyes. Third lens on the viewer-right temple. Long gray coat, silver buttons, "
                     "black gloves, slim silver ledger in the viewer-left hand.")

FACE = dict(arch="adult_m", width=.94, jaw=.96, length=1.06)
BR = dict(w=26, hu=8, hl=4, slant=0, r=8, lid=0, lash=3, crease=4, flick=3)


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


def _cloth(L, base=COAT):
    t = cloth_tones(base, L, .2)
    t["h"] = mix(t["b"], "#c2cce4", .3)
    return t


def _steel(L):
    b = tint(STEEL, L, .4)
    return dict(b=b, s=mix(tint(STEEL_D, L, .4), L["shade"], .15), h=mix(STEEL_HI, L["key"], .2), o=mix(tint(STEEL_D, L, .4), "#000000", .4))


def _brass(L):
    b = tint(BRASS, L, .45)
    return dict(b=b, s=mix(tint(BRASS_D, L, .45), L["shade"], .15), h=mix(tint(BRASS_HI, L, .3), L["key"], .2))


# ------------------------------------------------------------------ hair
def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = spline([(-52, -22), (-58, -58), (-40, -92), (-6, -108), (30, -100), (54, -72), (58, -30), (52, 4), (40, 14), (-40, 14)], closed=True)
    H["nape"] = [_cl((-50, -10), (-56, 24), 18, .1, 0, wet=W, belly=.4), _cl((50, -10), (56, 24), 18, .1, 0, wet=W, belly=.4)]
    H["front"] = spline([(-52, -22), (-54, -56), (-38, -88), (-6, -102), (30, -96), (52, -68), (54, -26), (47, -36), (40, -56), (12, -62),
                         (-14, -58), (-38, -50), (-46, -34)], closed=True, corners=(7, 9))
    # swept-back top: long clumps flowing from the part (viewer-left) back over the crown
    H["top"] = [_cl((-16, -66), (-34, -104), 24, .25, 0, wet=W, belly=.45), _cl((-2, -68), (-8, -112), 24, .1, 0, wet=W, belly=.45),
                _cl((14, -66), (28, -108), 24, -.2, 0, wet=W, belly=.45), _cl((30, -60), (50, -92), 22, -.25, 0, wet=W, belly=.45),
                _cl((-34, -58), (-52, -90), 20, .3, 0, wet=W, belly=.45), _cl((44, -50), (58, -70), 18, -.2, 0, wet=W, belly=.45)]
    H["side"] = [_cl((-48, -44), (-52, -4), 14, .1, 0, wet=W, belly=.4), _cl((48, -44), (52, -4), 14, -.1, 0, wet=W, belly=.4)]
    H["bangs"] = [_cl((-24, -62), (-32, -42), 13, .1, 0, wet=W, belly=.4), _cl((26, -62), (36, -40), 13, -.1, 0, wet=W, belly=.4)]
    H["flow"] = (0, -96)
    return H


def _hair_back(Hh, hr, L, occl=()):
    back = mix(hr["s"], hr["o"], .55)
    ds = [Hh["dome"]] + [c.d for c in Hh["nape"]]
    return "".join([outline(ds, 1.5), P(Hh["dome"], back), hair_layer(Hh["nape"], mix(hr["b"], hr["s"], .75), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1)),
                    rim_light(ds, L, occl=occl, op=.8, half=10)])


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["top"] + Hh["side"] + Hh["bangs"]
    mass = [Hh["front"]] + [c.d for c in pieces]
    ln = mix(LINE, hr["o"], .3)
    o = [outline(mass, 1.2), P(Hh["front"], hr["b"])]
    o.append(hair_layer(Hh["top"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4.5), span=(.3, 1), line=ln))
    o.append(hair_layer(Hh["side"] + Hh["bangs"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 3.5), span=(.2, 1), line=ln))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .35), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -150, 180, 220, f"url(#{gid})"))
    ring = angel_ring(0, -52, 52, 46, 200, 340, 13, 12, 3.2, mix(hr["b"], hr["ring"], .6), flow=Hh["flow"], seed=7, op=.7, jag=.6)
    # silver temples
    temples = "".join(tline([(s_ * 47, -52), (s_ * 51, -34), (s_ * 49, -18)], 5, SILVER, "lens", op=.5) for s_ in (-1, 1))
    o.append(clip_to(mass, shade + ring + temples))
    for c in Hh["top"][:4]:
        o.append(clump_strands(c, hr["strand"], (-.2,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(Hh["top"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["top"], seed=3))
    o.append(rim_light(mass, L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ visor
VY = 2        # eye line


def _lens(x, y, r, mode, look, col, L, hl=True, spin=0.0):
    """One blue lens: dark bezel ring, glowing aperture whose size and shutters show the mood."""
    gid = uid("lz")
    rr = {"normal": .62, "wide": .92, "pin": .2, "half": .62, "closed": .0, "dead": .55}.get(mode, .62)
    cg = light(col, .5) if mode != "dead" else mix(col, "#40485a", .6)
    lx, ly = look[0] * r * .06, look[1] * r * .05
    o = [C(x, y, r + 2.2, LINE), C(x, y, r + .6, tint(VISOR, L, .3)), C(x, y, r, mix(VISOR, "#000000", .3))]
    if mode == "closed":
        o.append(C(x, y, r * .78, mix(col, "#0c1018", .82)))
        o.append(tline([(x - r * .7, y + .5), (x, y + 1.4), (x + r * .7, y + .5)], 1.6, mix(col, "#9ad8ff", .3), "lens", op=.8))
    else:
        dim = .55 if mode == "dead" else 1
        o.append(f"<defs>{rad(gid, [(0, '#ffffff', dim), (.28, cg, dim), (.7, col, .9 * dim), (1, mix(col, '#0c1020', .6), .8)])}</defs>")
        o.append(C(x, y, r * .86, f"url(#{gid})"))
        # aperture blades and rings
        ap = r * rr
        o.append(C(x + lx, y + ly, ap, "none", stroke=mix(col, "#ffffff", .55), sw=1.0, op=.9 * dim))
        o.append(C(x + lx, y + ly, ap * .5, mix(col, "#ffffff", .8), op=.9 * dim) if mode != "dead" else "")
        blades = "".join(f"M {x + lx + math.cos(a + spin) * ap * .5:.1f},{y + ly + math.sin(a + spin) * ap * .5:.1f} "
                         f"L {x + lx + math.cos(a + spin + .5) * ap:.1f},{y + ly + math.sin(a + spin + .5) * ap:.1f} "
                         for a in [k * math.tau / 6 for k in range(6)])
        o.append(P(blades, stroke=mix(col, "#0c1020", .4), sw=.9, op=.7 * dim))
        o.append(C(x, y, r * .86, "none", stroke=mix(col, "#0c1020", .5), sw=1.1, op=.6))
        if mode == "half":   # shutters: the upper half is covered by a dark plate
            plate = f"M {x - r:.1f},{y - r:.1f} H {x + r:.1f} V {y - .5:.1f} Q {x:.1f},{y + 3:.1f} {x - r:.1f},{y - .5:.1f} Z"
            o.append(clip_to(f"M {x - r * .9:.1f},{y:.1f} a {r * .9:.1f},{r * .9:.1f} 0 1,0 {r * 1.8:.1f},0 a {r * .9:.1f},{r * .9:.1f} 0 1,0 {-r * 1.8:.1f},0 Z", P(plate, mix(VISOR, "#000000", .15), stroke=LINE, sw=1.0)))
        if hl and mode != "dead":
            o.append(P(f"M {x - r * .62:.1f},{y - r * .2:.1f} Q {x - r * .5:.1f},{y - r * .62:.1f} {x - r * .08:.1f},{y - r * .7:.1f} "
                       f"Q {x - r * .38:.1f},{y - r * .5:.1f} {x - r * .46:.1f},{y - r * .12:.1f} Z", "#ffffff", op=.85))
            o.append(C(x + r * .42, y + r * .46, r * .1, "#ffffff", op=.6))
    return "".join(o)


def _visor(F, L, X, glow):
    """Sleek visor band across the eyes with two main lenses and the whirring third lens on its brass arm."""
    ey = F["eye_y"]
    col = hex6(glow) if glow else LENS
    vt = tint(VISOR, L, .45)
    top, bot = ey - 13, ey + 13
    band = spline([(-49, ey - 4), (-45, top + 1), (-24, top - 2), (0, top + 1), (24, top - 2), (45, top + 1), (49, ey - 4), (48, ey + 9),
                   (36, bot - 1), (12, bot + 1), (0, ey + 6), (-12, bot + 1), (-36, bot - 1), (-48, ey + 9)], closed=True, corners=(0, 6))
    o = [P(band, vt, stroke=LINE, sw=2.2)]
    det = [crescent(band, (7, 4), mix(vt, "#000000", .45), .85),
           tline([(-46, top + 4), (-24, top + 1), (0, top + 3), (24, top + 1), (46, top + 4)], 2.2, mix(VISOR_HI, L["key"], .2), "lens", op=.6),
           tline([(-44, bot - 3), (-20, bot - 1), (-8, bot + 1)], 1.2, mix(VISOR_HI, vt, .4), "lens", op=.35)]
    o.append(clip_to(band, "".join(det)))
    gcol = col
    mode = X["eyes"]
    look = X["look"]
    lx = F["ix"] + 15
    for s_ in (-1, 1):
        o.append(_lens(s_ * lx, ey - 1, 10.4, mode, look, gcol, L, X.get("hl", True)))
    # side plates and the little third lens on a brass arm (viewer-right temple), turning to the opposite side of the look
    br = _brass(L)
    o.append(P(spline([(46, ey - 7), (53, ey - 8), (56, ey - 2), (53, ey + 6), (46, ey + 6)], closed=True, corners=(0, 4)), mix(vt, br["s"], .3), stroke=LINE, sw=1.4))
    arm = [(50, ey - 8), (53, ey - 19), (56, ey - 25)]
    o.append(tline(arm, 3.4, LINE, "even") + tline(arm, 1.8, br["b"], "even"))
    o.append(_lens(56, ey - 28, 5.2, mode if mode in ("wide", "pin", "closed", "dead") else "normal", (-look[0] * .5, 0), gcol, L, False, spin=.3))
    o.append(C(50, ey - 3, 1.6, br["b"], stroke=LINE, sw=.7))
    # soft blue spill on the cheeks under the visor
    o.append(clip_to(F["d"], E(-lx, bot + 6, 15, 7, gcol, op=.16 if mode not in ("closed", "dead") else .05, flt="blur6")
                     + E(lx, bot + 6, 15, 7, gcol, op=.16 if mode not in ("closed", "dead") else .05, flt="blur6")))
    o.append(rim_light([band], L, op=.8, half=0))
    return "".join(o)


# ------------------------------------------------------------------ face
def _face_layers(F, sk, L, X, Hh):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .3, .32, .3, .65), crescent(fd, (9, 2), sk["s"], .8)]
    for s in (-1, 1):   # cheekbone planes (long, lean face) and a faint warm nose/ear tint
        inner.append(_soft(s * (F["ix"] + 26), F["eye_y"] + 30, 14, 15, sk["s"], .3 if s < 0 else .4))
        inner.append(_soft(s * (F["ix"] + 22), F["eye_y"] + 28, 11, 6, "#e8808a", .12))
    inner.append(_soft(1, F["nose"] + 1, 7, 4.5, "#e8808a", .24))
    inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 14} H -80 Z", hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["o"], (2.5, 6), .5)))
    inner.append(_soft(0, F["mouth"] + 20, 22, 9, sk["s"], .25))   # chin plane
    if X.get("blush"):
        inner.append(blush(F, sk, 1.0, 4))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _brows(F, X, L, over_hair):
    """Brows sit on the visor's upper rim; his default is one a hair higher (viewer-right) for a dry, assessing look."""
    col = tint(BROW, L, .4)
    Pm = eye_params("narrow", **{k: BR[k] for k in ("w", "hu", "hl", "slant", "r")})
    kind = X["brow"] or "flat"
    sh = brow_pair(F, Pm, kind, col, 3.2, .98, 9.0)
    if not X["brow"] or X["brow"] == "flat":
        sh = f'<g transform="rotate(-2.2 0 {F["eye_y"]})">{sh}</g>'
    sh = f'<g transform="translate(0,-4)">{sh}</g>'
    return f'<g opacity=".5">{sh}</g>' if over_hair else sh


def _features(F, sk, L, X, Pm):
    o = [nose(F, sk, L, .95, bridge=False), mouth(X["mouth"], F, sk, L, .95)]
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, .95, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
    if X.get("sweat"):
        o.append(sweat(-44, -24, .9))
    return "".join(o)


# ------------------------------------------------------------------ details
def _btn(x, y, s=1.0, L=None):
    st = _steel(L or LIT_DEFAULTS)
    return G(C(0, 0, 4.6, st["b"], stroke=LINE, sw=1.2) + C(0, 0, 2.6, st["s"], op=.8) + C(-1.2, -1.4, 1.1, st["h"], op=.95), x, y, s)


def _lens_pin(x, y, s=1.0, rot=0, L=None):
    """Auditor badge: a ringed lens in a steel plate."""
    L = L or LIT_DEFAULTS
    st = _steel(L)
    g = (P(spline([(-9, -10), (9, -10), (11, 8), (0, 13), (-11, 8)], closed=True, corners=(0, 1, 2, 3, 4), tension=.3), st["b"], stroke=LINE, sw=1.3)
         + C(0, -1, 6.4, "#14182a", stroke=LINE, sw=1) + C(0, -1, 4.6, LENS, op=.9) + C(0, -1, 2, "#ffffff", op=.9) + C(-1.8, -3.2, 1.2, "#ffffff"))
    return G(g, x, y, s, rot=rot)


def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .4)])}</defs>" + R(-200, 180, 400, 100, f"url(#{gid})"))


def _neck_layers(F, sk, L, X, nsvg, nd):
    """back = collar inside, neck, front = tall stand collar closing under the jaw, shirt edge, steel hook."""
    ct = _cloth(L)
    st = cloth_tones(SHIRT, L, .35)
    stl = _steel(L)
    o = dict(neck=nsvg)
    o["back"] = P(spline([(-34, 52), (-24, 46), (0, 44), (24, 46), (34, 52), (40, 96), (-40, 96)], closed=True), ct["o"], stroke=LINE, sw=1.6)
    f = []
    sh = spline([(-14, 72), (0, 78), (14, 72), (16, 96), (0, 102), (-16, 96)], closed=True, corners=(0, 2))
    f.append(P(sh, st["b"], stroke=LINE, sw=1.2))
    for s_ in (-1, 1):
        cl = spline([(s_ * 22, 50), (s_ * 34, 54), (s_ * 38, 76), (s_ * 44, 108), (s_ * 8, 112), (s_ * 4, 86), (s_ * 12, 64)], closed=True, corners=(0, 3, 4, 5))
        f.append(P(cl, ct["b"], stroke=LINE, sw=1.9))
        f.append(clip_to(cl, crescent(cl, (6, 3) if s_ > 0 else (-2, 5), ct["s"], .9) + tline([(s_ * 28, 56), (s_ * 32, 76), (s_ * 38, 100)], 3, ct["h"], "even", op=.5)
                         + seam([(s_ * 10, 66), (s_ * 7, 88), (s_ * 11, 108)], stl["b"], 1.1, None, .9)))
    f.append(P(spline([(-10, 98), (10, 98), (12, 108), (-12, 108)], closed=True, corners=(0, 1, 2, 3), tension=.3), stl["b"], stroke=LINE, sw=1.1))   # collar hook plate
    f.append(rim_light([sh], L, occl=[nd], op=.6, half=0))
    o["front"] = "".join(f)
    return o


def _bust_torso(F, sk, L, X):
    """Gray double-breasted coat, two columns of steel buttons, the Auditor's lens badge, narrow shoulders."""
    B = bust_base(F, sk, L, "m", skin=False)
    bd = B["body_d"]
    ct = _cloth(L)
    o = [outline(bd, 1.3), P(bd, ct["b"])]
    ax = B["arm_x"]
    sh = [crescent(bd, (22, 6), ct["s"], .95), soft_light(bd, L, (-180, 90, 360, 200), .08, .3, .05, .7)]
    sh.append(tline([(ax + 8, 150), (ax - 2, 206), (ax - 4, 278)], 1.5, LINE, op=.9))
    sh.append(fold_fan((ax - 3, 174), 122, 3, 32, 26, ct["s"], 2.4, seed=4, op=.6))
    for s_ in (-1, 1):   # lapel line and double-breasted front edge
        e = [(s_ * 8, 112), (s_ * 20, 170), (s_ * 28, 230), (s_ * 30, 280)]
        sh.append(tline(e, 1.9, LINE, "even") + tline([(x - s_ * 3, y) for x, y in e], 5, ct["o"], op=.45))
    sh.append(P(spline([(0, 112), (46, 160), (50, 280), (-6, 280)], closed=True, tension=.4, corners=(0, 1, 2, 3)), ct["b"], stroke=LINE, sw=1.9))   # overlap flap
    sh.append(tline([(46, 160), (50, 280)], 5, ct["o"], op=.4))
    o.append(clip_to(bd, "".join(sh)))
    for y in (176, 226):
        for x in (-30, 22):
            o.append(_btn(x, y, .95, L))
    o.append(_lens_pin(-64, 170, 1.15, -6, L))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o), B


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(**FACE)
    Pm = eye_params("narrow")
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
    o.append(_brows(F, X, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_visor(F, L, X, X.get("glow")))
    o.append(_brows(F, X, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


def _expr(expr):
    """Signature default: flat cold mouth, flat brows (one a hair high). Keys the caller passes win."""
    return norm_expr(expr, mouth="flat", brow="flat")


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~75, hair top ~-108. body=True draws the bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
def _ledger(L, w=58, h=82):
    """Slim silver ledger: steel covers, a lens engraving, a ribbon marker. Local frame, centre (0,0)."""
    st = _steel(L)
    pg = cloth_tones("#eee8da", L, .3)
    x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
    pb = f"M {x0 + 3:.1f},{y0 + 3:.1f} L {x1 + 3:.1f},{y0 + 2:.1f} L {x1 + 4:.1f},{y1 + 3:.1f} L {x0 + 4:.1f},{y1 + 4:.1f} Z"
    cov = f"M {x0:.1f},{y0:.1f} L {x1:.1f},{y0:.1f} L {x1:.1f},{y1:.1f} L {x0:.1f},{y1:.1f} Z"
    o = [P(pb, pg["b"], stroke=LINE, sw=1.3), P(cov, st["b"], stroke=LINE, sw=1.8)]
    o.append(clip_to(cov, crescent(cov, (6, 6), st["s"], .85) + soft_light(cov, L, (x0, y0, w, h), .35, .3, .2, .7)
                     + P(f"M {x0:.1f},{y0:.1f} h 8 v {h:.1f} h -8 Z", st["s"], op=.8)
                     + C(4, -6, 12, "none", stroke=st["s"], sw=1.6) + C(4, -6, 7, "none", stroke=st["s"], sw=1.2) + C(4, -6, 2.4, LENS, op=.9)
                     + tline([(x0 + 14, y0 + 6), (x1 - 4, y0 + 6)], 1.4, st["h"], "even", op=.8)))
    o.append(P(f"M {x1 - 12:.1f},{y1:.1f} v 18 l 5 -5 l 5 5 v -18 Z", "#2c6ea8", stroke=LINE, sw=1.0))
    return "".join(o)


def _fig_body(J, X, L, sk):
    H = J["H"]
    ct = _cloth(L)
    st = cloth_tones(SHIRT, L, .3)
    tr = cloth_tones(TROUSER, L, .15)
    stl = _steel(L)
    px, py = J["pit"]
    shL, shR = J["sh"][-1], J["sh"][1]
    o = []
    hem_y = J["knee"][1][1] + H * .62
    T = torso_shape(J, ease=6, k=1.0, waist_k=.92, hem_y=hem_y, hem_flare=34)
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    legs = []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=.98, ease=3, hem=15, flare=0)
        legs.append(TL["d"])
        det = [crescent(TL["d"], (9, 0), tr["s"], .9), tline([vadd(TL["axis"](.3), (-side * 3, 0)), vadd(TL["axis"](1.1), (-side * 3, 0))], 4, tr["h"], "lens", op=.3),
               zfolds(TL["axis"](1.6), TL["axis"](1.9), 2, 9, tr["o"], 2.0, seed=4 + side, op=.7)]
        o.append(P(TL["d"], tr["b"], stroke=LINE, sw=2) + clip_to(TL["d"], "".join(det)))
        gy = 965 + (H * .02 if side != J["weight"] else 0)
        o.append(shoe(J["ankle"][side][0] + side * 3, gy - 36 * 1.25, side, "boot", SHOE, 1.25, L, sole="#100c12"))
    o.append(rim_light(legs, L, op=.9, up=.15, half=J["hip"][1][0]))
    # long coat: body, centre overlap, skirt hem with a rear split, folds that follow the legs
    body = [P(T["d"], ct["b"]), crescent(T["d"], (22, 4), ct["s"], .9), soft_light(T["d"], L, (-150, 190, 300, 400), .06, .25, .1, .6)]
    ov = spline([(px + 2, py - 20), (px + 40, py + 40), (cx_w + 34, wy + 20), (cx_h + 34, hem_y + 3), (cx_h - 6, hem_y + 3), (cx_w - 6, wy), (px - 4, py + 40)], closed=True, corners=(0, 3, 4), tension=.5)
    body.append(P(ov, mix(ct["b"], ct["h"], .08), stroke=LINE, sw=1.8) + clip_to(ov, crescent(ov, (-6, 3), ct["s"], .8)))
    body.append(tline([(cx_w - 6, wy + 4), (cx_h - 6, hem_y)], 4, ct["o"], op=.4))
    for k, (dx, w_) in enumerate(((-52, 4.2), (-20, 3.2), (24, 3.6), (56, 3.0))):
        body.append(fold((cx_h + dx, wy + 70), (cx_h + dx * 1.18, hem_y - 6), w_, ct["s"] if k % 2 == 0 else ct["o"], .04 * (1 if k % 2 else -1), .7))
    body.append(fold((px - 40, py + 70), (cx_w - 38, wy - 20), 2.6, ct["s"], .08, .7) + fold((px + 44, py + 66), (cx_w + 40, wy - 18), 2.6, ct["o"], -.08, .6))
    # belt bar and hem
    body.append(tline([(T["left"][6][0] - 3, wy + 2), (cx_w, wy + 6), (T["right"][6][0] + 3, wy + 2)], 8, ct["o"], "even", op=.7))
    body.append(tline([(T["left"][-1][0] - 2, hem_y - 7), (cx_h, hem_y - 5), (T["right"][-1][0] + 2, hem_y - 7)], 4, ct["o"], "even", op=.5))
    o.append(outline(T["d"], 1.3) + P(T["d"], ct["b"]) + clip_to(T["d"], "".join(body)) + P(T["d"], stroke=LINE, sw=2.1))
    # shirt + collar hook are in the neck layers; buttons in two columns on the overlap
    for k in range(5):
        y = py + 40 + k * (hem_y - py - 120) / 5.2
        if y > hem_y - 60:
            break
        f_ = (y - py) / (hem_y - py)
        for dx in (-24, 22):
            o.append(_btn(_lf(px, cx_h, f_) + dx + (8 if dx > 0 else 0) + 2, y + (4 if dx > 0 else 0), .8, L))
    o.append(_lens_pin(px - 48, py + 54, .95, -6, L))
    # ledger held at the chest (viewer-left hand), other arm hangs
    hs_ = .94
    elL, wrL = (shL[0] + 12, shL[1] + 168), (cx_w + 34, py + 150)
    elR, wrR = (shR[0] + 30, shR[1] + 150), (shR[0] + 36, shR[1] + 268)
    SLv = {-1: sleeve(shL, elL, wrL, -1, k=.96, ease=2.4, cuff=12.5), 1: sleeve(shR, elR, wrR, 1, k=.96, ease=2.4, cuff=12.5)}
    angL, angR = _ang(elL, wrL), _ang(elR, wrR)
    o.append(G(_ledger(L), wrL[0] + 2, wrL[1] + 8, .92, rot=-8))
    for side in (-1, 1):
        S = SLv[side]
        el = elL if side < 0 else elR
        lay = [P(S["d"], ct["b"], stroke=LINE, sw=2.0),
               clip_to(S["d"], crescent(S["d"], (8, 2), ct["s"], .92) + tline([S["axis"](.15), S["axis"](.9), S["axis"](1.3)], 5, ct["h"], "lens", op=.3)
                       + fold_fan(vadd(el, (-side * 6, -5)), -90 + side * 55 if side > 0 else -90 - 55, 3, 22, 34, ct["o"], 2.0, seed=40 + side, op=.6)
                       + fold(S["axis"](1.15), S["axis"](1.5), 2.0, ct["s"], .1, .7))]
        c0, c1 = _across(S, 1.8, 13.4, 12.6, side)
        lay.append(tline([c0, c1], 4.0, ct["o"], "even", op=.9) + tline([vadd(c0, (0, 4)), vadd(c1, (0, 4))], 1.4, stl["b"], "even", op=.95))
        if side > 0:
            lay.append(rim_light([S["d"]], L, op=.9, up=.15, half=px))
        o.append(_set_in(T, side, "".join(lay)))
    o.append(hand(wrL[0], wrL[1], "hold", -1, hs_, angL, GLOVE, sk=sk, L=L, glove=True))
    o.append(hand(wrR[0], wrR[1], "relaxed", 1, hs_, angR, GLOVE, sk=sk, L=L, glove=True))
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): tall and still, chin up, ledger held at the chest, long gray coat. Returns (svg, 1.06)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    H0 = contrapposto(heads=7.5)["H"]
    J = contrapposto(heads=7.5, weight=1, tilt=2.0, sw=H0 * .62, hw=H0 * .5)
    Hp = _head_parts(X, L, body=False)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"])]
    o.append(_fig_body(J, X, L, Hp["sk"]))
    o.append(_hf(J, Hp["neck"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    return "".join(o), 1.06
