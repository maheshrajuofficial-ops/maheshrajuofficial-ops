"""Fennick Wexley (Otto's lanky, nervous cousin): heavy eye-bags, rat-patrol leathers, hunched.
Signature default: a worried brow and a tiny, anxious mouth. Endearing detail: a small pet rat peeking out of his collar,
whiskers twitching. Built on the shared extras engine."""
from art import *
from cast.kit import *
from cast import extras as X

READY = True
VARIANTS = [None]
PROFILE = dict(name="Fennick Wexley", notes="Tall and thin, dark-ringed eyes, tousled sandy hair, brown leather jerkin with buckled straps, rat on the shoulder.")


def _rat(L, s=1.0):
    fur = tint("#9a8a80", L, .4)
    o = P("M -30,10 q -20,10 -8,26 q 14,10 22,-2", stroke=LINE, sw=4) + P("M -30,10 q -20,10 -8,26 q 14,10 22,-2", stroke="#d8a8a0", sw=2)
    body = "M -28,12 Q -26,-14 0,-16 Q 24,-14 30,8 Q 30,22 0,24 Q -24,24 -28,12 Z"
    o += P(body, fur, stroke=LINE, sw=1.8) + clip_to(body, crescent(body, (5, 6), dark(fur, .3), .8) + tline([(-14, -6), (4, -12)], 2, light(fur, .4), "lens", op=.6))
    o += P("M 24,-12 q 8,-16 18,-8 q 4,10 -6,14 Z", "#d8a8a0", stroke=LINE, sw=1.4)
    o += P("M 14,-10 q 18,-6 30,4 q 6,10 -2,16 q -16,6 -30,-4 Z", fur, stroke=LINE, sw=1.6)
    o += C(30, 2, 2.6, "#140c14") + C(30.8, 1.2, .8, "#ffffff") + C(42, 10, 2.4, "#d8808a", stroke=LINE, sw=.8)
    o += tline([(40, 8), (56, 4)], 1, LINE, "even", op=.8) + tline([(40, 11), (56, 14)], 1, LINE, "even", op=.8)
    return G(o, 0, 0, s)


def _bust_extra(B, ct, L, F, sk):
    straps = X._bust_belts("#2a1a12", None)(B, ct, L, F, sk)
    pk = P("M -60,200 h 40 v 36 h -40 Z", ct["s"], stroke=LINE, sw=1.4) + tline([(-60, 210), (-20, 210)], 1.2, ct["h"], "even", op=.6)
    return straps + pk + P("M 10,112 L 10,280", stroke=LINE, sw=1.4, op=.7)


def _rat_over(B, ct, L, bd):
    return G(_rat(L, .9), -92, 128, 1.0, rot=-12) + X._over_buttons((230,), True)(B, ct, L, bd)


def _hair(wet):
    H = X.hs_crop(-30, -8, 1.5, 6, wet=wet, nape=1)
    H["tufts"] += [X._cl((-30, -102), (-44, -124), 18, .2, .5, belly=.5), X._cl((40, -96), (60, -112), 18, .2, -.4, belly=.5)]
    return H


def _arms(ctx):
    J = ctx["J"]
    # nervous hands: one wringing at the belt, one fidgeting near the chest
    shL, shR = J["sh"][-1], J["sh"][1]
    elL = (shL[0] + 4, shL[1] + J["upper"] * .98)
    wrL = (ctx["cx_w"] - 14, elL[1] + J["fore"] * .66)
    elR = (shR[0] - 2, shR[1] + J["upper"] * .98)
    wrR = (ctx["cx_w"] + 14, elR[1] + J["fore"] * .6)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="fist", poseR="relaxed", rotL=22, rotR=-20)


def _fd(ctx):
    L, ct = ctx["L"], ctx["ct"]
    px, py, cx_w, cx_h, wy, hem_y = ctx["px"], ctx["py"], ctx["cx_w"], ctx["cx_h"], ctx["wy"], ctx["hem_y"]
    s = tint("#2a1a12", L, .4)
    o = X._fd_navy(None, False, belt="#2a1a12")(ctx)
    for k, y in enumerate((py + 50, py + 100, py + 150)):
        o += tline([(px - 40, y), (cx_w + 30, y + 8)], 6, LINE, "even", op=.5) + R(cx_w - 4, y + 3, 9, 11, X._brass(L)["b"], rx=1.6, stroke=LINE, sw=1)
    o += P(f"M {px + 40},{wy + 20} h 42 v 40 h -42 Z", ct["s"], stroke=LINE, sw=1.4) + tline([(px + 40, wy + 30), (px + 82, wy + 30)], 1.2, ct["h"], "even", op=.6)
    return o


def _over(ctx):
    L = ctx["L"]
    shL = ctx["shL"]
    return G(_rat(L, .72), shL[0] + 8, shL[1] - 4, 1.0, rot=-8)


CFG = dict(
    skin="#e6c8ae", hair="#a8864a", hair_hi="#e8cc88", iris="#6a7a5a", brow="#7a5a30", face=dict(arch="gaunt", width=.97, jaw=.92, length=1.04),
    eye=("tired", dict(w=27, hu=10.6, hl=6.4, bags=1.5)), build="gaunt", coat="#5a3e2a", trim="#3a2a1c", collar="v", hi="#c8a070", shirt="#d8cdb0",
    hair_fn=_hair, default=dict(mouth="tiny", brow="worried"), blush=.3, brow_th=3.0, nw=19, brow_gap=9.5,
    bust_extra=_bust_extra, bust_over=_rat_over,
    fig=dict(hem="short", trouser="#3a3430", shoe=("boot", "#2a1a12", "#0c0806"), shoe_h=20, scale=1.08, heads=7.8, sw=.64, hw=.54, tilt=2, k=.98, arms=_arms, props=None,
             deco=_fd, over=_over, flare=8, cuffcol="#2a1a12", lk=1.0, shs=1.3))
X.CFGS["_fennick"] = CFG


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    return X.build_head(CFG, "fennick", expr, lit, body, part)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    return X.build_figure(CFG, expr, lit, rim)
