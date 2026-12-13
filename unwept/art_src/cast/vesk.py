"""Granny Vesk (Ch 21+): the one-eyed elder of the Unlit, who teaches Digestion.

One look (VARIANTS = [None]): small and elderly, dark weathered skin, a leather patch over the viewer-left eye
(a scar runs through the brow above it), a long white braid over the viewer-left shoulder, a clay pipe in the
viewer-right corner of her mouth, and a patchwork shawl stitched from old Vigil banners (faded green, gold, grey,
oxblood). She leans on a walking stick made from the shaft of a broken lantern-glaive, held in the viewer-right hand.
Signature default: a shrewd, patient half-smile with one raised brow and pipe smoke curling past her face.
"""
import math, random
from art import *
from cast.kit import *
from cast.unlit import Person, cl, soft, _dome, patch_shape, lf

READY = True
VARIANTS = [None]

SKIN = "#9a6444"
HAIR, HAIR_HI = "#ece8f0", "#ffffff"
IRIS = "#7a9a90"
DRESS = "#4a3c3c"
LEATHER = "#3a2418"
BANNER = ["#3f6e4c", "#b08c4a", "#7c7c86", "#6e2c30", "#2f5a40", "#8a7a5a"]
PIPE_CLAY = "#b8704a"
PROFILE = dict(name="Granny Vesk", palette=dict(skin=SKIN, hair=HAIR, shawl=BANNER, patch=LEATHER),
               notes="Patch over the viewer-left eye. Braid over the viewer-left shoulder. Pipe at the viewer-right corner of the mouth. "
                     "Stick held in the viewer-right hand.")


def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = _dome(0, -36, 66, 70, amp=.03, seed=3, bottom=((56, 6), (36, 20), (0, 18), (-36, 20), (-56, 6)))
    H["nape"] = [cl((-50, -2), (-58, 26), 22, .1, .2, wet=W, belly=.5), cl((50, -2), (58, 26), 22, .1, .2, wet=W, belly=.5)]
    H["front"] = _dome(0, -44, 62, 62, 186, -6, 14, .03, 5, bottom=((60, -20), (48, -40), (24, -54), (0, -52), (-24, -54), (-48, -40), (-60, -20)))
    H["tufts"] = [cl((-40, -80), (-64, -70), 24, .15, .2, wet=W, belly=.5), cl((42, -82), (66, -70), 24, .15, .2, wet=W, belly=.5)]
    H["side"] = [cl((-54, -50), (-60, 8), 22, .06, .2, wet=W, belly=.5), cl((54, -50), (60, 6), 22, .06, .2, wet=W, belly=.5)]
    # swept back from a high forehead: short side pieces only
    H["bangs"] = [cl((-34, -62), (-52, -34), 20, .1, .3, wet=W, belly=.55), cl((34, -62), (52, -36), 20, .1, -.3, wet=W, belly=.55)]
    H["loose"] = [cl((-46, -36), (-50, -4), 4, .1, .8, wet=W), cl((22, -70), (30, -48), 3.6, .1, -.7, wet=W)]
    H["flow"] = (0, -100)
    return H


def _face_deco(F, sk, L, X):
    ln = mix(sk["o"], "#1a0c08", .3)
    ey, ix = F["eye_y"], F["ix"]
    o = []
    for k, y in enumerate((-46, -38, -30)):   # forehead
        o.append(tline([(-26 + k * 3, y), (-8, y - 1.6), (8, y - 1.6), (26 - k * 3, y)], 1.5, ln, "lens", op=.5))
    for s in (-1, 1):
        for k in range(3):                      # crow's feet
            o.append(tline([(s * (ix + 28), ey + 2 + k * 3), (s * (ix + 40), ey - 4 + k * 8)], 1.3, ln, "lens", op=.6))
        o.append(tline([(s * 15, F["nose"] + 2), (s * 22, F["mouth"] - 2), (s * 21, F["mouth"] + 10)], 2.0, ln, "lens", op=.6))   # nasolabial
        o.append(tline([(s * (ix + 4), ey + 14), (s * (ix + 12), ey + 18)], 1.6, ln, "lens", op=.4))    # eye bag
    o.append(tline([(-12, F["chin_y"] - 8), (0, F["chin_y"] - 11), (12, F["chin_y"] - 8)], 1.4, ln, "lens", op=.4))
    return "".join(o)


def _patch(F, sk, hr, L, X):
    ey, ix = F["eye_y"], F["ix"]
    cx, cy = -(ix + 13), ey + 2
    lt = cloth_tones(LEATHER, L, .25)
    strap_a = [(cx - 16, cy - 4), (-52, ey - 14), (-58, ey - 30)]
    strap_b = [(cx + 16, cy - 6), (0, ey - 28), (40, ey - 36), (60, ey - 30)]
    o = [tline(strap_a, 4.6, LINE, "even") + tline(strap_a, 3, lt["b"], "even"), tline(strap_b, 4.6, LINE, "even") + tline(strap_b, 3, lt["s"], "even")]
    d = spline([(cx - 18, cy - 2), (cx - 10, cy - 14), (cx + 8, cy - 15), (cx + 18, cy - 2), (cx + 12, cy + 12), (cx - 6, cy + 14)], closed=True, tension=.8)
    o.append(P(d, lt["b"], stroke=LINE, sw=2.0) + clip_to(d, crescent(d, (6, 5), lt["s"], .9) + tline([(cx - 10, cy - 8), (cx + 8, cy - 9)], 2, lt["h"], "lens", op=.55)))
    o.append(P(f"M {cx - 8:.1f},{cy + 4:.1f} L {cx + 4:.1f},{cy - 2:.1f}", stroke=lt["o"], sw=.9, op=.6))
    # scar through the brow and down the cheek
    sc = mix("#c08a8a", sk["b"], .45)
    o.append(tline([(cx - 4, ey - 26), (cx + 2, ey - 14), (cx - 2, ey + 16), (cx + 6, ey + 30)], 2.4, sc, "lens", op=.9))
    # clay pipe at the viewer-right corner of the mouth
    my = F["mouth"]
    px, py = 16, my + 1
    bx, by = px + 28, py + 10
    stem = [(px, py), (px + 10, py + 7), (bx - 6, by + 8)]
    o.append(tline(stem, 4.6, LINE, "even") + tline(stem, 2.8, "#d8cdb8", "even"))
    bowl = spline([(bx - 8, by + 14), (bx + 8, by + 14), (bx + 11, by - 6), (bx - 11, by - 6)], closed=True, corners=(0, 1, 2, 3), tension=.6)
    cl_ = cloth_tones(PIPE_CLAY, L, .2)
    o.append(P(bowl, cl_["b"], stroke=LINE, sw=1.8) + clip_to(bowl, crescent(bowl, (5, 4), cl_["s"], .9) + tline([(bx - 6, by - 2), (bx - 5, by + 10)], 1.4, cl_["h"], "lens", op=.8)
                                                              + P(f"M {bx - 10:.1f},{by + 4:.1f} H {bx + 10:.1f}", stroke=cl_["o"], sw=1, op=.7)))
    o.append(E(bx, by - 6, 11, 3.2, "#1a100c", stroke=LINE, sw=1.2) + E(bx, by - 6.6, 7, 1.6, "#ff9a4a", op=.7))
    # smoke curling up past the face
    for k, (dx, op) in enumerate(((0, .55), (7, .4))):
        sm = [(bx + dx, by - 8), (bx + 8 + dx, by - 34), (bx - 2 + dx, by - 62), (bx + 10 + dx, by - 90)]
        o.append(tline(sm, 8 - k * 2.4, "#d8d4e4", "tail", op=op * .6))
    return "".join(o)


def _braid(F, sk, L, ct, nd=None):
    """Long white braid over the viewer-left shoulder, tied with a leather thong."""
    hr = hair_tones(HAIR, L, HAIR_HI)
    path = [(-52, 18), (-62, 70), (-74, 140), (-70, 210), (-78, 290)]
    pts = spline_pts(path, n=14)
    o = []
    n = len(pts)
    for i in range(0, n - 2, 2):
        t = i / (n - 1)
        x, y = pts[i]
        w = 10 * (1 - .5 * t) + 2.4
        sg = 1 if (i // 2) % 2 == 0 else -1
        d = f"M {x - sg * w * .9:.1f},{y:.1f} Q {x + sg * w * .4:.1f},{y + 2:.1f} {x + sg * w:.1f},{y + 14:.1f} Q {x - sg * w * .2:.1f},{y + 16:.1f} {x - sg * w * .9:.1f},{y:.1f} Z"
        o.append(P(d, hr["b"] if sg > 0 else mix(hr["b"], hr["s"], .55), stroke=LINE, sw=1.0))
    # shading and the thong
    o.append(tline(path, 5, hr["s"], "lens", op=.35))
    for y in (150,):
        o.append(P(f"M -90,{y} L -56,{y + 4}", stroke=LEATHER, sw=4.4) + P(f"M -90,{y} L -56,{y + 4}", stroke="#7a5a3a", sw=2))
    return "".join(o)


def _shawl_shape(pts):
    return spline(pts, closed=True, corners=tuple(range(len(pts))), tension=.5)


def _patchwork(box, L, seed=1, size=34):
    """Rows of stitched banner scraps covering `box` = (x0, y0, x1, y1)."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    o = []
    y = y0 - 10
    while y < y1:
        x = x0 - rnd.uniform(0, size)
        h = size * rnd.uniform(.8, 1.25)
        while x < x1:
            w = size * rnd.uniform(.8, 1.4)
            t = cloth_tones(rnd.choice(BANNER), L, .1)
            d = f"M {x:.1f},{y:.1f} L {x + w:.1f},{y + rnd.uniform(-2, 2):.1f} L {x + w + rnd.uniform(-2, 2):.1f},{y + h:.1f} L {x + rnd.uniform(-2, 2):.1f},{y + h:.1f} Z"
            o.append(P(d, t["b"], stroke=LINE, sw=1.0) + P(f"M {x + 3:.1f},{y + 3:.1f} H {x + w - 3:.1f} V {y + h - 3:.1f} H {x + 3:.1f} Z", stroke=t["o"], sw=.7, op=.7, extra='stroke-dasharray="2.2 1.8"'))
            if rnd.random() < .25:   # faded gold lantern emblem
                o.append(C(x + w / 2, y + h / 2, 5, "none", stroke="#d4b468", sw=1.1, op=.7))
            x += w
        y += h
    return "".join(o)


def _bust_over(B, ct, L, sk):
    shape = _shawl_shape([(-30, 70), (-82, 90), (-152, 126), (-176, 200), (-178, 280), (178, 280), (176, 200), (152, 126), (82, 90), (30, 70), (4, 188), (-4, 188)])
    g = _patchwork((-180, 60, 180, 290), L, 2, 36)
    gid = uid("sh")
    shade = f"<defs>{lin(gid, [(0, '#000000', 0), (1, '#000000', .35)])}</defs>" + R(-200, 60, 400, 240, f"url(#{gid})")
    o = [outline(shape, 1.4), P(shape, "#3a2e2e"), clip_to(shape, g + shade + crescent(shape, (22, 6), L["shade"], .45) + soft_light(shape, L, (-180, 70, 360, 200), .1, .3, .1, .7))]
    o.append(P(shape, stroke=LINE, sw=2.0))
    # fringe of ragged threads at the front opening and a bone pin
    o.append(clip_to(shape, tline([(-4, 188), (-30, 74)], 2.4, LINE, "even", op=.7) + tline([(4, 188), (30, 74)], 2.4, LINE, "even", op=.7)))
    o.append(C(0, 186, 6.4, "#d8ceb4", stroke=LINE, sw=1.4) + C(-1.6, 184.4, 2, "#ffffff", op=.8))
    o.append(rim_light([shape], L, op=.8, half=0))
    return "".join(o)


def _arms(J):
    shL, shR = J["sh"][-1], J["sh"][1]
    H = J["H"]
    wrL = (shL[0] + H * .72, shL[1] + H * 1.3)        # fingers holding the shawl edges at the belly
    wrR = (shR[0] + H * .28, shR[1] + H * 1.55)        # hand on the stick
    return dict(elL=arm_joints(J, -1, wrL), wrL=wrL, poseL="relaxed", elR=arm_joints(J, 1, wrR), wrR=wrR, poseR="fist", rotL=-18, rotR=0)


def _stick(L, x, y_top, y_bot):
    """Walking stick from a broken lantern-glaive shaft: dark wood, iron collar, a splintered end with a bent blade stub."""
    wd = cloth_tones("#5a3a24", L, .2)
    fe = cloth_tones("#4a4658", L, .3)
    w = 8
    d = f"M {x - w:.1f},{y_top:.1f} L {x + w:.1f},{y_top + 4:.1f} L {x + 6:.1f},{y_bot:.1f} L {x - 6:.1f},{y_bot:.1f} Z"
    o = [P(d, wd["b"], stroke=LINE, sw=2.0), clip_to(d, crescent(d, (4, 0), wd["s"], .9) + tline([(x - 3, y_top + 6), (x - 2, y_bot)], 1.4, wd["h"], "even", op=.7)
                                                      + tline([(x + 2, y_top + 30), (x + 1, y_top + 120)], 1, wd["o"], "even", op=.7))]
    for yy in (y_top + 22, y_top + 28):    # iron collar rings
        o.append(P(f"M {x - w - 1.5:.1f},{yy:.1f} H {x + w + 1.5:.1f}", stroke=LINE, sw=5) + P(f"M {x - w - 1:.1f},{yy:.1f} H {x + w + 1:.1f}", stroke=fe["h"], sw=2.6))
    sp = f"M {x - w:.1f},{y_top:.1f} L {x - 6:.1f},{y_top - 18:.1f} L {x - 2:.1f},{y_top - 6:.1f} L {x + 3:.1f},{y_top - 24:.1f} L {x + 5:.1f},{y_top - 5:.1f} L {x + w:.1f},{y_top + 4:.1f} Z"
    o.append(P(sp, wd["h"], stroke=LINE, sw=1.6))
    # bent lantern hook stub with a violet-glass splinter
    o.append(P(f"M {x + 6:.1f},{y_top + 10:.1f} q 16,-6 18,-22", stroke=LINE, sw=5, extra='fill="none"') + P(f"M {x + 6:.1f},{y_top + 10:.1f} q 16,-6 18,-22", stroke=fe["b"], sw=2.8))
    o.append(P(f"M {x + 24:.1f},{y_top - 12:.1f} l 4,-8 l 3,8 Z", "#b48cff", stroke=LINE, sw=1, op=.9))
    o.append(E(x, y_bot, 9, 3, "#05030a", op=.5))
    return "".join(o)


def _torso_over(J, T, L, ct, hem_y, sk):
    px, py = J["pit"]
    shL, shR = J["sh"][-1], J["sh"][1]
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    A = _arms(J)
    sh = _shawl_shape([(px - 26, py - 30), (shL[0] - 14, shL[1] - 4), (shL[0] - 34, shL[1] + 120), (cx_w - 70, wy + 120), (cx_w - 20, wy + 150), (cx_w + 14, wy + 112),
                       (cx_w + 70, wy + 150), (shR[0] + 36, shR[1] + 110), (shR[0] + 14, shR[1] - 4), (px + 26, py - 30), (px + 6, wy - 20), (px - 6, wy - 20)])
    o = [outline(sh, 1.4), P(sh, "#3a2e2e"), clip_to(sh, _patchwork((shL[0] - 60, py - 40, shR[0] + 60, wy + 160), L, 5, 36)
                                                     + crescent(sh, (20, 6), L["shade"], .45) + soft_light(sh, L, (shL[0], py, shR[0] - shL[0], 300), .1, .3, .1, .7)), P(sh, stroke=LINE, sw=2.0),
         rim_light([sh], L, op=.8, half=px)]
    o.append(C(px, py + 20, 6, "#d8ceb4", stroke=LINE, sw=1.4))
    o.append(_stick(L, A["wrR"][0] + 4, A["wrR"][1] - 150, 965 - 4))
    return "".join(o)


def _cfg():
    return dict(
        skin=SKIN, iris=IRIS, face=dict(arch="adult_f", width=.94, jaw=.9, length=.98), eye=("tired", dict(r=9.6, hu=8.4, hl=5.0, bags=.9)),
        hair=_hair, hair_col=HAIR, hair_hi=HAIR_HI, brow="#cfcad8", cloth=DRESS, cloth_hi="#8a7878", sleeve="#5a4a46", build="f",
        heads=7.5, head_k=1.0, scale=.86, expr=dict(mouth="smirk", brow="soft"), brow_kind="soft", brow_th=2.8, face_deco=_face_deco, head_over=_patch,
        collar_front=_braid, bust_over=_bust_over, long=.14, flare=26, ease=5, arms=_arms, torso_over=_torso_over, shoe_kind="boot", shoe="#3a2418",
        sw=.7, hw=.56, tilt=4.0, weight=1, hand_s=.88, arm_k=.88, cuff=11, blush="#e0846a", blush_k=.2, neck=(21, 24, 116), scm=3)


_P = Person(_cfg())


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0); patch over the viewer-left eye, pipe at the viewer-right mouth corner."""
    return _P.head(variant, expr, lit, body, part)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Figure frame, soles at y=965. Returns (svg, .86)."""
    return _P.figure(variant, expr, lit, rim)
