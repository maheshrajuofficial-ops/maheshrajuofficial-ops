"""Marshal Halloran (Ch 29+): commander of the Legion, a hollow man in white-and-gold plate.

One look (VARIANTS = [None]): tall, with a hollow, handsome, expressionless face, silver eyes without a catchlight,
pale gold hair swept back, white enamelled plate with gold trim (layered pauldrons, a fluted cuirass with a gold
sunburst, tassets, gold knee cops), and a siphon-lance planted in the viewer-right hand: a white-and-gold spear
whose glass vial and coiled tube are full of stolen violet.
Signature default: no expression at all (flat mouth, level brows, dead silver eyes). Posture is perfectly upright.
"""
import math, random
from art import *
from cast.kit import *
from cast.unlit import Person, cl, soft, _dome, lf

READY = True
VARIANTS = [None]

SKIN = "#eedbc8"
HAIR, HAIR_HI = "#dccf9e", "#fffbe6"
IRIS = "#cfd8ea"
PLATE, PLATE_HI = "#e8e4da", "#ffffff"
GOLD, GOLD_D, GOLD_HI = "#d4a63e", "#7a5214", "#fbe49a"
CLOTH = "#2e2a38"
PROFILE = dict(name="Marshal Halloran", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, plate=PLATE, gold=GOLD),
               notes="Siphon-lance held vertical in the viewer-right hand. Silver eyes, no catchlight by default. Sunburst on the cuirass.")


def _plate(L, base=PLATE):
    t = cloth_tones(base, L, .35)
    t["h"] = mix(t["b"], "#ffffff", .5)
    return t


def _gold(L):
    b = tint(GOLD, L, .4)
    return dict(b=b, s=mix(tint(GOLD_D, L, .4), L["shade"], .12), h=mix(tint(GOLD_HI, L, .3), L["key"], .2))


def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = _dome(0, -37, 67, 72, amp=.03, seed=6, bottom=((58, 6), (38, 20), (0, 16), (-38, 20), (-58, 6)))
    H["nape"] = [cl((-50, -2), (-58, 20), 20, .1, .1, wet=W, belly=.5), cl((50, -2), (58, 20), 20, .1, .1, wet=W, belly=.5)]
    H["front"] = _dome(0, -45, 63, 61, 186, -6, 14, .03, 7, bottom=((60, -20), (48, -40), (24, -52), (0, -48), (-24, -52), (-48, -40), (-60, -20)))
    H["tufts"] = [cl((-42, -80), (-68, -66), 24, .15, .2, wet=W, belly=.5), cl((44, -82), (70, -66), 24, .15, .2, wet=W, belly=.5),
                  cl((-6, -98), (-34, -102), 24, .2, .2, wet=W, belly=.5), cl((18, -98), (46, -96), 24, .2, -.2, wet=W, belly=.5)]
    H["side"] = [cl((-54, -50), (-58, 4), 20, .06, .2, wet=W, belly=.5), cl((54, -50), (58, 2), 20, .06, .2, wet=W, belly=.5)]
    # swept back and smooth; one fine lock falls over the viewer-right brow
    H["bangs"] = [cl((-28, -60), (-48, -34), 20, .1, .2, wet=W, belly=.55), cl((24, -62), (30, -26), 15, .06, -.3, wet=W, belly=.55), cl((34, -58), (50, -34), 18, .1, -.2, wet=W, belly=.55)]
    H["loose"] = [cl((14, -58), (20, -18), 3.6, .1, -.8, wet=W)]
    H["flow"] = (0, -100)
    return H


def _face_deco(F, sk, L, X):
    """Hollowed, handsome: sharp cheekbone shadows and a faint grey-violet under the eyes."""
    ey, ix = F["eye_y"], F["ix"]
    o = []
    for s in (-1, 1):
        o.append(soft(s * (ix + 20), ey + 30, 15, 9, sk["o"], .2))
        o.append(soft(s * (ix + 6), ey + 13, 15, 5, "#8a86a6", .24))
    return "".join(o)


def _plate_shape(d, pt, gd, L, hi=(-5, -5)):
    return (P(d, pt["b"], stroke=LINE, sw=1.9) + clip_to(d, crescent(d, (7, 5), pt["s"], .9) + tline([(hi[0] * 6, hi[1] * 4)], 1, pt["h"]) if False else crescent(d, (7, 5), pt["s"], .9)))


def _gorget(F, sk, L, ct, nd=None):
    pt, gd = _plate(L), _gold(L)
    o = []
    for k, (y, w) in enumerate(((72, 36), (84, 44), (96, 54))):
        d = spline([(-w, y - 8), (0, y - 10), (w, y - 8), (w + 6, y + 6), (0, y + 9), (-w - 6, y + 6)], closed=True, corners=(0, 2, 3, 5), tension=.6)
        o.append(P(d, pt["b"], stroke=LINE, sw=1.7) + clip_to(d, crescent(d, (5, 4), pt["s"], .9) + tline([(-w + 6, y - 5), (0, y - 7), (w - 6, y - 5)], 1.6, pt["h"], "lens", op=.9))
                 + P(f"M {-w - 5:.1f},{y + 6:.1f} Q 0,{y + 12:.1f} {w + 5:.1f},{y + 6:.1f}", stroke=gd["b"], sw=2.2))
    return "".join(o)


def _pauldron(side, L, pt, gd, x0, y0, s=1.0):
    """Layered domed pauldron, local frame drawn at (x0, y0); side = -1 viewer-left."""
    o = []
    for k, (rx, ry, dy) in enumerate(((54, 36, 0), (50, 28, 20), (46, 24, 40))):
        d = spline([(-rx, dy + 8), (-rx * .7, dy - ry * .9), (0, dy - ry), (rx * .7, dy - ry * .9), (rx, dy + 8), (rx * .6, dy + ry * .5), (0, dy + ry * .6), (-rx * .6, dy + ry * .5)], closed=True, corners=(0, 4), tension=.55)
        o.append(P(d, pt["b"], stroke=LINE, sw=1.9) + clip_to(d, crescent(d, (7, 5), pt["s"], .9) + tline([(-rx * .6, dy - ry * .7), (0, dy - ry * .85), (rx * .5, dy - ry * .7)], 2.2, pt["h"], "lens", op=.9))
                 + P(f"M {-rx:.1f},{dy + 8:.1f} Q 0,{dy + ry * .7:.1f} {rx:.1f},{dy + 8:.1f}", stroke=gd["b"], sw=2.6))
    return G("".join(o), x0, y0, s)


def _bust_over(B, ct, L, sk):
    pt, gd = _plate(L), _gold(L)
    o = []
    # cuirass: white plate with gold fluting and a sunburst
    cu = spline([(-90, 130), (-40, 108), (0, 104), (40, 108), (90, 130), (96, 280), (-96, 280)], closed=True, corners=(0, 4, 5, 6), tension=.6)
    o.append(P(cu, pt["b"], stroke=LINE, sw=1.8) + clip_to(cu, crescent(cu, (8, 4), pt["s"], .9) + soft_light(cu, L, (-90, 104, 180, 180), .2, .3, .1, .6)
                                                       + P("".join(f"M {x},112 Q {x * 1.15:.0f},190 {x * 1.2:.0f},280" for x in (-60, -30, 30, 60)), stroke=gd["b"], sw=1.4, op=.8)
                                                       + tline([(-70, 124), (-20, 112), (0, 110)], 3, pt["h"], "lens", op=.8)))
    sun = "".join(f"M 0,196 L {math.cos(a) * 34:.1f},{196 + math.sin(a) * 34:.1f}" for a in [k * math.pi / 8 for k in range(16)])
    o.append(P(sun, stroke=gd["b"], sw=2.2) + C(0, 196, 12, pt["b"], stroke=gd["b"], sw=2.4) + C(0, 196, 5, "#14101c", stroke=gd["s"], sw=1.2))
    o.append(P(cu, stroke=gd["b"], sw=1.4, op=.0))
    o.append(_pauldron(-1, L, pt, gd, -128, 150, 1.12) + _pauldron(1, L, pt, gd, 128, 150, 1.12))
    return "".join(o)


def _arms(J):
    shL, shR = J["sh"][-1], J["sh"][1]
    H = J["H"]
    wrL = (shL[0] - H * .02, shL[1] + H * 2.3)         # fist at the side
    wrR = (shR[0] + H * .3, shR[1] + H * 1.65)          # hand on the lance
    return dict(elL=arm_joints(J, -1, wrL), wrL=wrL, poseL="fist", elR=arm_joints(J, 1, wrR), wrR=wrR, poseR="fist", rotL=0, rotR=0)


def _sleeve_deco(S, side, L, st):
    gd = _gold(L)
    o = []
    for u in (1.0, 1.82):
        a, b = vadd(S["axis"](u), (-26, 0)), vadd(S["axis"](u), (26, 0))
        o.append(tline([a, b], 6, LINE, "even") + tline([a, b], 4, gd["b"], "even") + tline([vadd(a, (0, -1)), vadd(b, (0, -1))], 1, gd["h"], "even", op=.9))
    o.append(tline([S["axis"](.4), S["axis"](.9)], 3, "#ffffff", "lens", op=.5))
    return "".join(o)


def _leg_deco(TL, J, side, L, tr):
    gd = _gold(L)
    kn = J["knee"][side]
    o = [P(f"M {kn[0] - 24:.1f},{kn[1] - 6:.1f} Q {kn[0]:.1f},{kn[1] - 22:.1f} {kn[0] + 24:.1f},{kn[1] - 6:.1f} Q {kn[0]:.1f},{kn[1] + 16:.1f} {kn[0] - 24:.1f},{kn[1] - 6:.1f} Z", gd["b"], stroke=LINE, sw=1.6),
         tline([(kn[0] - 14, kn[1] - 8), (kn[0], kn[1] - 14), (kn[0] + 14, kn[1] - 8)], 1.4, gd["h"], "lens", op=.9),
         tline([TL["axis"](.5), TL["axis"](.95)], 2, gd["b"], "even", op=.6)]
    for u in (1.5,):
        o.append(tline([vadd(TL["axis"](u), (-28, 0)), vadd(TL["axis"](u), (28, 0))], 3, tr["s"], "even", op=.8))
    return "".join(o)


def _torso_deco(J, T, L, ct, hem_y):
    gd = _gold(L)
    px, py = J["pit"]
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    o = [P("".join(f"M {px + k * 24:.1f},{py + 6:.1f} Q {cx_w + k * 30:.1f},{wy - 40:.1f} {cx_w + k * 24:.1f},{wy:.1f}" for k in (-2, -1, 1, 2)), stroke=gd["b"], sw=1.4, op=.8)]
    sun = "".join(f"M {px:.1f},{py + 86:.1f} L {px + math.cos(a) * 30:.1f},{py + 86 + math.sin(a) * 30:.1f}" for a in [k * math.pi / 8 for k in range(16)])
    o.append(P(sun, stroke=gd["b"], sw=2) + C(px, py + 86, 11, ct["b"], stroke=gd["b"], sw=2.2) + C(px, py + 86, 4.6, "#14101c"))
    o.append(tline([(J["waist"][-1][0] - 6, wy + 4), (cx_w, wy + 8), (J["waist"][1][0] + 6, wy + 4)], 8, LINE, "even") + tline([(J["waist"][-1][0] - 6, wy + 4), (cx_w, wy + 8), (J["waist"][1][0] + 6, wy + 4)], 5.6, gd["b"], "even"))
    for k in range(-3, 4):   # tasset plate lines
        o.append(tline([(cx_h + k * 26, wy + 40), (cx_h + k * 30, hem_y)], 1.6, ct["o"], "even", op=.6))
    o.append(tline([(T["left"][-1][0], hem_y - 4), (cx_h, hem_y - 2), (T["right"][-1][0], hem_y - 4)], 4, gd["b"], "even"))
    return "".join(o)


def _lance(L, x, y_top, y_bot):
    """The siphon-lance, local to the world: white-and-gold shaft, a glass vial and coiled tube of stolen violet, a leaf blade."""
    pt, gd = _plate(L), _gold(L)
    o = []
    sh = f"M {x - 5:.1f},{y_top:.1f} L {x + 5:.1f},{y_top:.1f} L {x + 5:.1f},{y_bot:.1f} L {x - 5:.1f},{y_bot:.1f} Z"
    o.append(P(sh, pt["b"], stroke=LINE, sw=2.0) + clip_to(sh, crescent(sh, (3, 0), pt["s"], .9) + tline([(x - 2, y_top), (x - 2, y_bot)], 1.4, pt["h"], "even", op=.9)))
    for y in (y_top + 30, y_top + 160, y_top + 300, y_bot - 40):
        o.append(P(f"M {x - 7:.1f},{y:.1f} H {x + 7:.1f}", stroke=LINE, sw=6) + P(f"M {x - 6:.1f},{y:.1f} H {x + 6:.1f}", stroke=gd["b"], sw=3.6))
    # blade
    bl = spline([(x - 11, y_top + 6), (x - 15, y_top - 20), (x - 6, y_top - 70), (x, y_top - 108), (x + 6, y_top - 70), (x + 15, y_top - 20), (x + 11, y_top + 6)], closed=True, corners=(3, 0, 6), tension=.5)
    o.append(P(bl, pt["b"], stroke=LINE, sw=2.0) + clip_to(bl, crescent(bl, (5, 0), pt["s"], .9) + tline([(x, y_top), (x, y_top - 96)], 1.4, gd["b"], "even")))
    # glass vial and coil of violet below the blade
    vial = spline([(x - 9, y_top + 40), (x + 9, y_top + 40), (x + 11, y_top + 110), (x - 11, y_top + 110)], closed=True, corners=(0, 1, 2, 3), tension=.5)
    o.append(P(vial, "#22143c", stroke=LINE, sw=1.8) + clip_to(vial, E(x, y_top + 90, 14, 28, "#a673ff", op=.9, flt="blur2") + tline([(x - 4, y_top + 44), (x - 5, y_top + 104)], 2.2, "#ffffff", "lens", op=.7)))
    o.append(E(x, y_top + 80, 22, 40, "#a673ff", op=.22, flt="blur6"))
    coil = [(x + 10 * math.sin(k * .9), y_top + 120 + k * 9) for k in range(0, 24)]
    o.append(tline(coil, 5.6, LINE, "even") + tline(coil, 3.2, "#b48cff", "even", op=.95) + tline(coil, 1, "#f0e4ff", "even", op=.9))
    return "".join(o)


def _torso_over(J, T, L, ct, hem_y, sk):
    A = _arms(J)
    wr = A["wrR"]
    return _lance(L, wr[0] + 6, J["crown"] + 130, 965 - 3)


def _cfg():
    return dict(
        skin=SKIN, iris=IRIS, face=dict(arch="adult_m", width=.98, jaw=1.0, length=1.04), eye=("narrow", dict(r=9.2, hu=8.6, hl=4.8, w=27, bags=.3)),
        hair=_hair, hair_col=HAIR, hair_hi=HAIR_HI, brow="#a8966a", cloth=PLATE, cloth_hi="#ffffff", sleeve=PLATE, build="m", sheen=.35,
        heads=7.5, scale=1.1, expr=dict(mouth="flat", brow="flat", eyes="dead"), brow_kind="flat", brow_th=3.0, face_deco=_face_deco,
        collar_front=_gorget, bust_over=_bust_over, trouser="#d8d4ca", shoe="#cfc8b4", shoe_kind="boot", ease=10, chest_k=1.12, flare=8, coat_len=.46,
        arms=_arms, sleeve_deco=_sleeve_deco, leg_deco=_leg_deco, torso_deco=_torso_deco, torso_over=_torso_over, glove=True, skin_hand="#e4e0d6",
        sw=.8, hw=.6, tilt=1.0, weight=-1, hand_s=1.0, arm_k=1.08, cuff=14.5, blush="#e8a090", blush_k=.14, leg_k=1.2, hem=21, sleeve_ease=5)


_P = Person(_cfg())


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0); gorget, pauldrons and cuirass to y=270."""
    return _P.head(variant, expr, lit, body, part)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Figure frame, soles at y=965. Returns (svg, 1.1)."""
    return _P.figure(variant, expr, lit, rim)
