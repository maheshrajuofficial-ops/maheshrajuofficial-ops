"""Lady Imogen Ashgrave (Ch 27+): Dorian's mother, hollowed out by Severin.

One look (VARIANTS = [None]): a pale woman in her forties with long golden-blond hair, vacant amber eyes, and a
pale grey high-collared gown with a lace collar and a small cameo. She combs the same lock of hair over and over
with an ivory comb and a faint, empty smile (the viewer-right hand is raised to the lock).
Signature default: eyes open and unfocused (no catchlight), a faint smile that never changes.
"""
import math, random
from art import *
from cast.kit import *
from cast.unlit import Person, cl, soft, _dome, lf

READY = True
VARIANTS = [None]

SKIN = "#f3dfd2"
HAIR, HAIR_HI = "#e6bc62", "#fff2bc"
IRIS = "#f0b43e"
GOWN = "#b6b9c6"
LACE = "#f0ecf2"
IVORY = "#efe6d0"
PROFILE = dict(name="Lady Imogen Ashgrave", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, gown=GOWN),
               notes="Viewer-right hand raised combing one lock. Eyes vacant by default (no highlight). Faint, fixed smile.")


def _hair(wet=False):
    W = wet
    H = {}
    H["dome"] = _dome(0, -38, 70, 74, amp=.03, seed=5, bottom=((62, 20), (44, 40), (0, 30), (-44, 40), (-62, 20)))
    # long hair behind the shoulders
    H["nape"] = [cl((-56, 0), (-70, 120), 36, .12, .3, wet=W, belly=.55), cl((56, 0), (72, 120), 36, .12, .3, wet=W, belly=.55)]
    H["backs"] = [cl((-30, 20), (-44, 210), 40, .1, .2, wet=W, belly=.55), cl((30, 20), (46, 210), 40, .1, .2, wet=W, belly=.55), cl((0, 24), (4, 236), 44, 0, .2, wet=W, belly=.5)]
    H["front"] = _dome(0, -46, 64, 62, 186, -6, 14, .03, 6, bottom=((62, -18), (50, -38), (26, -52), (2, -50), (-26, -52), (-50, -38), (-62, -18)))
    H["tufts"] = [cl((-44, -80), (-68, -64), 26, .15, .3, wet=W, belly=.5), cl((46, -82), (70, -64), 26, .15, .3, wet=W, belly=.5)]
    H["side"] = [cl((-56, -54), (-66, 30), 26, .08, .3, wet=W, belly=.55), cl((56, -54), (68, 30), 26, .08, .3, wet=W, belly=.55)]
    # centre-parted, swept over the brow
    H["bangs"] = [cl((-3, -66), (-46, -26), 26, .12, .4, wet=W, belly=.55), cl((3, -66), (46, -26), 26, .12, -.4, wet=W, belly=.55),
                  cl((-24, -62), (-40, -8), 14, .06, .5, wet=W, belly=.5), cl((26, -62), (42, -6), 14, .06, -.5, wet=W, belly=.5)]
    H["loose"] = [cl((-8, -50), (-10, -22), 3.6, .1, .8, wet=W), cl((34, -48), (40, -20), 3.6, .1, -.8, wet=W)]
    H["flow"] = (0, -100)
    return H


def _face_deco(F, sk, L, X):
    ey, ix = F["eye_y"], F["ix"]
    o = []
    for s in (-1, 1):   # a quiet hollowness: faint violet-grey shadow under the eyes and under the cheekbones
        o.append(soft(s * (ix + 12), ey + 14, 17, 6, "#8a7a9e", .26))
        o.append(soft(s * (ix + 20), ey + 34, 14, 9, sk["s"], .35))
    return "".join(o)


def _head_over(F, sk, hr, L, X):
    """Long front locks over the shoulders, the strand being combed on the viewer-right, and the cameo at the collar."""
    lk = [cl((-48, 24), (-76, 236), 26, .1, .3, belly=.55), cl((-44, 26), (-60, 206), 15, .05, -.3, belly=.5),
          cl((48, 24), (80, 246), 26, .1, .3, belly=.55), cl((44, 26), (62, 214), 15, .05, -.3, belly=.5)]
    o = [outline([c.d for c in lk], 1.2), hair_layer(lk, hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4), span=(.25, 1))]
    o.append(clip_to([c.d for c in lk], tline([(-56, 40), (-62, 130), (-60, 210)], 4, hr["ring"], "lens", op=.5) + tline([(58, 40), (66, 130), (68, 220)], 4, hr["ring"], "lens", op=.5)))
    for c in lk[::2]:
        o.append(clump_strands(c, hr["strand"], (-.2, .25), .8, (.2, .8)))
    o.append(rim_light([c.d for c in lk], L, op=.8, half=6))
    return "".join(o)


def _lace_collar(F, sk, L, ct, nd=None):
    lt = cloth_tones(LACE, L, .3)
    pts = [(-34, 64), (-22, 72), (0, 76), (22, 72), (34, 64), (42, 96)]
    sc = []
    n = 9
    for i in range(n + 1):
        x = -42 + 84 * i / n
        sc.append((x, 100 + (6 if i % 2 else 0) + abs(x) * .08))
    d = spline([(-34, 64), (0, 72), (34, 64)] + [(42, 90)] + sc[::-1] + [(-42, 90)], closed=True, corners=tuple(range(3, 5 + n + 2)), tension=.5)
    o = [P(d, lt["b"], stroke=LINE, sw=1.6), clip_to(d, crescent(d, (6, 3), lt["s"], .85) + P("".join(f"M {x:.1f},84 q 3,6 6,0" for x in range(-34, 36, 9)), stroke=lt["o"], sw=.9, op=.6)
                                                         + tline([(-30, 96), (0, 104), (30, 96)], 3, lt["s"], "lens", op=.5))]
    o.append(C(0, 102, 8, "#d8c8b0", stroke=LINE, sw=1.4) + E(0, 102, 4.6, 6, "#c89a9a", stroke=LINE, sw=.8) + E(-1.4, 99.6, 1.4, 2, "#ffffff", op=.7))
    o.append(rim_light([d], L, op=.6, half=0))
    return "".join(o)


def _bust_deco(B, ct, L, sk):
    o = []
    for x in (-34, -18, 0, 18, 34):    # pin-tucks down the bodice
        o.append(tline([(x * 1.2, 110), (x * 1.4, 190), (x * 1.6, 280)], 1.2, ct["o"], op=.45))
    o.append(tline([(-60, 80), (-20, 112), (0, 130), (20, 112), (60, 80)], 3, "#e6e2ee", "even", op=.8))
    for y in (150, 190, 230):
        o.append(C(0, y, 3.2, "#d8d4e4", stroke=LINE, sw=.8))
    return "".join(o)


def _arms(J):
    shL, shR = J["sh"][-1], J["sh"][1]
    H = J["H"]
    wrL = (shL[0] + H * .85, shL[1] + H * 1.55)       # hand folded low at the waist
    wrR = (shR[0] - H * .1, shR[1] + H * .78)          # raised to the lock at the shoulder
    return dict(elL=arm_joints(J, -1, wrL), wrL=wrL, poseL="relaxed", elR=arm_joints(J, 1, wrR, bend=-1), wrR=wrR, poseR="hold", rotL=-30, rotR=10)


def _sleeve_deco(S, side, L, st):
    lt = cloth_tones(LACE, L, .3)
    a, b = across(S, 1.85, 16, 16, side) if False else (S["axis"](1.8), S["axis"](2.0))
    return tline([vadd(S["axis"](1.85), (-16, 0)), vadd(S["axis"](1.85), (16, 0))], 7, lt["b"], "even") + tline([vadd(S["axis"](1.95), (-16, 0)), vadd(S["axis"](1.95), (16, 0))], 5, lt["s"], "even", op=.8)


def _fig_over(J, L, sk, X):
    """The comb and the one strand that is always being combed."""
    A = _arms(J)
    wr, shR = A["wrR"], J["sh"][1]
    hr = hair_tones(HAIR, L, HAIR_HI)
    lock = cl((shR[0] - 40, shR[1] + 6), (wr[0] - 6, wr[1] + 150), 17, .2, .5, belly=.5)
    o = [outline([lock.d], 1.1), hair_layer([lock], hr["b"], .9, 0, shadow=hr["s"], edge=(3, 3), span=(.3, 1)), clump_strands(lock, hr["strand"], (-.2, .25), .8, (.2, .8))]
    iv = cloth_tones(IVORY, L, .25)
    comb = "M -16,-3 L 16,-3 L 16,3 L 14,16 L 11,3 L 8,16 L 5,3 L 2,16 L -1,3 L -4,16 L -7,3 L -10,16 L -13,3 L -16,3 Z"
    o.append(G(P(comb, iv["b"], stroke=LINE, sw=1.2) + clip_to(comb, tline([(-14, -1.4), (14, -1.4)], 1.4, iv["h"], "even", op=.8)), wr[0] + 10, wr[1] + 36, 1.15, rot=-70))
    return "".join(o)


def _cfg():
    return dict(
        skin=SKIN, iris=IRIS, face=dict(arch="adult_f", width=.96, jaw=.94, length=1.0), eye=("soft", dict(r=10.2, hu=10.4, hl=6.8, w=27)),
        hair=_hair, hair_col=HAIR, hair_hi=HAIR_HI, brow="#a8803c", cloth=GOWN, cloth_hi="#e0e0f0", sleeve="#aeb1c0", build="f", sheen=.2,
        heads=7.5, scale=.98, expr=dict(mouth="smile", brow="soft", eyes="dead"), brow_kind="soft", face_deco=_face_deco, head_over=_head_over,
        collar_front=_lace_collar, bust_deco=_bust_deco, long=.08, flare=34, ease=6, arms=_arms, sleeve_deco=_sleeve_deco, fig_over=_fig_over,
        shoe_kind="shoe", shoe="#2a2230", sw=.68, hw=.54, tilt=2.0, weight=-1, hand_s=.9, arm_k=.9, cuff=11, blush="#ff9a9a", blush_k=.2)


_P = Person(_cfg())


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0); long golden hair over the shoulders."""
    return _P.head(variant, expr, lit, body, part)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Figure frame, soles at y=965. Returns (svg, .98)."""
    return _P.figure(variant, expr, lit, rim)
