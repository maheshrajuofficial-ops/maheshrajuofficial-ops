"""Mags (kitchen apprentice, Order of the Hush): short, freckled, apron, arms crossed, perpetually snacking.
Signature default: a flat, unimpressed smirk with a half-lidded stare. Endearing detail: a flour handprint smudge on
her cheek and a wooden spoon stuck through her hair bun. Built on the shared extras engine."""
from art import *
from cast.kit import *
from cast import extras as X
from cast.extras import _brass

READY = True
VARIANTS = [None]
PROFILE = dict(name="Mags", notes="Auburn tail-bun with a wooden spoon, freckles, flour smudge, cream apron over rust shirt.")


def _spoon(F, L, XX):
    w = tint("#b88a4e", L, .45)
    o = P("M 26,-96 L 58,-132", stroke=LINE, sw=8.5) + P("M 26,-96 L 58,-132", stroke=w, sw=5.5)
    o += P("M 56,-130 q 10,-18 22,-12 q 8,10 -4,22 q -10,6 -18,-10 Z", w, stroke=LINE, sw=1.6)
    o += tline([(60, -134), (70, -144)], 1.4, light(w, .45), "even", op=.8)
    return o


def _smudge(F, sk, L):
    return (P("M 26,10 q 6,-6 12,-2 q 4,4 -2,10 q -6,4 -10,-2 Z", "#fbf4e6", op=.55)
            + tline([(28, 16), (36, 22)], 3, "#fbf4e6", "lens", op=.4) + tline([(22, 8), (24, 16)], 2.5, "#fbf4e6", "lens", op=.35))


def _arms_crossed(ctx):
    J = ctx["J"]
    shL, shR = J["sh"][-1], J["sh"][1]
    elL = (shL[0] + 12, shL[1] + J["upper"] * .98)
    elR = (shR[0] - 12, shR[1] + J["upper"] * .98)
    # hands tuck under the opposite upper arm
    wrL = (elR[0] - 8, elR[1] - 14)
    wrR = (elL[0] + 8, elL[1] - 22)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="fist", poseR="relaxed", rotL=-60, rotR=60)


def _hair(wet):
    H = X.hs_crop(-28, -4, .8, 8, wet=wet, nape=0, tail=False)
    H["back"] = [X._cl((26, -80), (74, -4), 28, .2, .3, belly=.6), X._cl((20, -70), (58, 40), 24, -.1, -.3, belly=.5)]
    return H


CFG = dict(
    skin="#f0cfb6", hair="#a8482a", hair_hi="#e8905a", iris="#5a8a4a", brow="#7a3418", face=dict(arch="teen_f", width=1.04, jaw=.96, length=.97),
    eye=("sleepy", dict(w=27, hu=10.4, hl=6.4, lid=.2)), build="f", coat="#8a5a3c", trim="#e8dcc0", collar="round", hi="#e8c8a0", nw=21,
    hair_fn=_hair, default=dict(mouth="smirk", brow="flat", eyes="half"), blush=.4, freckles=7, skin_extra=_smudge, gear=_spoon, brow_th=3.2,
    bust_extra=X._bust_apron("#e8dcc0"),
    fig=dict(hem="tunic", trouser="#4a3a34", shoe=("shoe", "#3a2a22", "#140c08"), scale=.88, heads=7.0, sw=.7, hw=.6, tilt=3, arms=_arms_crossed, props=None,
             deco=X._fd_apron("#e8dcc0"), flare=10, shs=1.2, lk=1.0))
X.CFGS["_mags"] = CFG


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    return X.build_head(CFG, "mags", expr, lit, body, part)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    return X.build_figure(CFG, expr, lit, rim)
