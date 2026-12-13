"""Miriam Reed (late 30s): Jonah's and Lily's mother, an indie game designer (seen in memories).

One-line read: the warmest person you have ever met.
  * warm brown family eyes with laugh lines; signature default = a warm closed smile with crinkled eyes
  * dark brown hair in a loose bun with a stubby yellow pencil stuck through it, loose strands round the face
  * oversized oatmeal cardigan (sleeves pulled over her palms) over a soft cream shirt, jeans, flats
  * an ink smudge on her right cheek (viewer left); a tiny pixel-heart pendant
Figure: sketchbook held against her hip, a mug in the other sweater-paw, head tilted.

variant="crystal" (Ch 30, Miriam in the Wick): she hangs suspended in a tall pointed block of white-gold crystal, eyes
closed, a calm faint smile, her hair loosed from the bun and floating in every direction, and threads of golden light
streaming from her chest through the facets. Default expression is eyes="closed", mouth="smile".
"""
import math, random
from art import *
from cast.kit import *
from cast.unlit import soft

READY = True
VARIANTS = [None, "crystal"]

# ------------------------------------------------------------------ palette
SKIN = "#f0d6c2"
HAIR, HAIR_HI = "#3b2a21", "#94684a"
IRIS = "#7a5236"            # the Reed family brown
BROW = "#33231b"
CARDI, CARDI_RIB = "#d9ccb2", "#c9ba9c"
SHIRT = "#f4eee4"
JEANS, JEANS_IN = "#3d4a66", "#7f8fae"
FLAT = "#8b5b45"
PENCIL, ERASER, FERRULE, WOOD, LEAD = "#e7b84a", "#e8909a", "#aab3b6", "#ecd0a6", "#3a3640"
INK = "#232d6c"
HEART = "#e2544a"
MUG = "#f1ebe2"
BOOK, BOOK_PAGE = "#3f6f70", "#efe6d2"
BUTTON = "#8a6a4a"

PROFILE = dict(name="Miriam Reed", palette=dict(skin=SKIN, hair=HAIR, eyes=IRIS, cardigan=CARDI, pencil=PENCIL, jeans=JEANS),
               notes="Default = closed smile + crinkled eyes. Pencil through the bun (eraser up-left). Ink smudge on her RIGHT "
                     "cheek (viewer left). Head tilts toward the viewer's right.")

FACE = dict(arch="adult_f", width=1.0, jaw=1.05, length=.975, chin=1.12)
EYE = dict(w=30.5, hu=13.2, hl=7.2, r=11.6, lid=.06, lash=3.5, flick=4.4, slant=.9, crease=5.0, lashes=2)
HEAD_TILT = 4.0     # degrees, about the base of the neck (bust and figure)
BUN = (14, -105)


def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


# ------------------------------------------------------------------ hair
def _hair(wet=False):
    """Hair swept back from a soft part (viewer left of centre) into a loose bun; two curtain bangs sweep
    out from the part and long loose locks frame the face."""
    W = wet
    bx, by = BUN
    H = {}
    H["dome"] = spline([(-50, 12), (-55, -18), (-56, -46), (-48, -76), (-27, -95), (0, -100), (27, -95), (48, -76),
                        (56, -46), (55, -18), (50, 12), (40, -4), (0, -12), (-40, -4)], closed=True)
    H["nape"] = [_cl((-44, -4), (-50, 42), 8, .1, -.06, wet=W), _cl((45, -2), (54, 34), 7, .1, -.08, wet=W)]
    # the crown: hairline with a part at x = -8
    H["front"] = spline([(-54, -10), (-57, -44), (-49, -76), (-27, -95), (0, -100), (27, -95), (49, -76), (57, -44), (54, -10),
                         (49, -32), (38, -50), (18, -60), (-6, -61), (-13, -65), (-26, -59), (-41, -46), (-50, -28)], closed=True)
    # sections pulled back toward the bun (roots on the hairline, tips hidden under the bun)
    H["sweep"] = [_cl((-46, -38), (bx - 12, by + 8), 30, .16, wet=W), _cl((-27, -56), (bx - 6, by + 4), 26, .1, wet=W),
                  _cl((46, -38), (bx + 14, by + 8), 30, .16, wet=W), _cl((28, -56), (bx + 6, by + 6), 28, .1, wet=W),
                  _cl((5, -60), (bx, by + 4), 24, .04, wet=W)]
    # side-swept fringe: a big sweep from the part across to her left temple (viewer right), a short one the other way
    H["bangs"] = [_cl((-24, -76), (49, 4), 36, .25, -.1, wet=W, belly=.45),
                  _cl((-8, -74), (-48, -10), 24, .2, -.06, wet=W, belly=.4)]
    # long loose locks in front of the ears
    H["locks"] = [_cl((43, -20), (45, 54), 13, .12, -.24, wet=W), _cl((-45, -20), (-42, 58), 12, .12, -.26, wet=W)]
    H["loose"] = [_cl((-15, -66), (12, -30), 4.2, .24, .2, wet=W), _cl((46, -10), (58, 30), 3.4, .14, -.2, wet=W), _cl((-47, -12), (-57, 24), 3.2, .14, -.22, wet=W),
                  _cl((-30, -90), (-49, -106), 4.2, .2, -.3, wet=W), _cl((36, -84), (56, -94), 3.8, .2, -.3, wet=W)]
    # the bun: a soft knot with a small loop and two ends flopping out
    H["bun"] = spline([(bx - 30, by + 5), (bx - 27, by - 13), (bx - 10, by - 23), (bx + 11, by - 23), (bx + 27, by - 12),
                       (bx + 31, by + 5), (bx + 20, by + 18), (bx - 3, by + 21), (bx - 22, by + 16)], closed=True)
    H["loop"] = spline([(bx - 14, by - 14), (bx - 27, by - 25), (bx - 39, by - 17), (bx - 37, by - 1), (bx - 24, by + 6)], closed=True)
    H["tufts"] = [_cl((bx + 6, by - 18), (bx + 20, by - 36), 12, .3, -.5, wet=W), _cl((bx + 22, by - 6), (bx + 41, by - 2), 10, .26, .34, wet=W)]
    H["wrap"] = spline([(bx - 9, by - 23), (bx + 4, by - 23.6), (bx + 13, by - 8), (bx + 11, by + 12), (bx + 2, by + 21),
                        (bx - 9, by + 20), (bx - 14, by + 2), (bx - 13, by - 12)], closed=True)
    H["flow"] = (bx, by + 6)
    return H


def _pencil(L, part="all"):
    """The pencil through the bun: a stubby, well-used yellow pencil (eraser end up-left). Local x axis = pencil."""
    b = tint(PENCIL, L, .4)
    half, w = 55, 4.2
    g = []
    body = f"M {-half + 13},{-w} L {half - 15},{-w} L {half - 15},{w} L {-half + 13},{w} Z"
    g.append(P(body, b, stroke=LINE, sw=1.3))
    g.append(R(-half + 13, w * .2, 2 * half - 28, w * .8, dark(b, .28), op=.75) + R(-half + 13, -w * .75, 2 * half - 28, w * .55, light(b, .5), op=.7))
    # ferrule + eraser
    g.append(R(-half + 6, -w - .3, 7.4, 2 * w + .6, tint(FERRULE, L, .4), stroke=LINE, sw=1.1)
             + P(f"M {-half + 8.4},{-w} V {w} M {-half + 11},{-w} V {w}", stroke=dark(FERRULE, .4), sw=.8))
    g.append(P(f"M {-half + 6},{-w} L {-half + 1.5},{-w} Q {-half - 2.5},0 {-half + 1.5},{w} L {-half + 6},{w} Z", tint(ERASER, L, .4), stroke=LINE, sw=1.2))
    # sharpened cone + lead
    g.append(P(f"M {half - 15},{-w} L {half - 4},{-1.1} L {half - 4},{1.1} L {half - 15},{w} Z", tint(WOOD, L, .4), stroke=LINE, sw=1.1))
    g.append(P(f"M {half - 15},{-w} Q {half - 12.5},{-w * .5} {half - 15},0 Q {half - 12.5},{w * .5} {half - 15},{w}", stroke=dark(b, .35), sw=.9))
    g.append(P(f"M {half - 4.6},{-1.2} L {half},0 L {half - 4.6},{1.2} Z", LEAD, stroke=LINE, sw=.9))
    return G("".join(g), BUN[0], BUN[1] - 2, rot=16)


def _hair_back(Hh, hr, L, occl=()):
    """Skull volume behind the face, nape wisps, the bun and the pencil stuck through it."""
    bx, by = BUN
    bun_parts = [Hh["bun"], Hh["loop"]] + [c.d for c in Hh["tufts"]]
    o = [outline([Hh["dome"]] + [c.d for c in Hh["nape"]], 1.5), P(Hh["dome"], hr["o"]),
         hair_layer(Hh["nape"], hr["s"], .9, 0, shadow=hr["o"])]
    o.append(outline(bun_parts, 1.5))
    o.append(hair_layer(Hh["tufts"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(2.5, 3.5), span=(.2, 1)))
    o.append(P(Hh["loop"], hr["s"]) + clip_to(Hh["loop"], E(bx - 27, by - 9, 6, 7.5, hr["o"], op=.85)
                                              + tline([(bx - 17, by - 16), (bx - 28, by - 21), (bx - 35, by - 12)], 1.2, hr["strand_hi"], op=.6)))
    gid = uid("bg")
    swirl = (tline([(bx - 23, by + 6), (bx - 14, by - 11), (bx + 6, by - 15), (bx + 20, by - 4)], 2.6, hr["o"], op=.7)
             + tline([(bx - 10, by + 13), (bx - 5, by - 2), (bx + 11, by - 4), (bx + 23, by + 9)], 2.2, hr["o"], op=.55)
             + tline([(bx - 25, by - 4), (bx - 12, by - 17), (bx + 4, by - 19)], 1.2, hr["strand_hi"], op=.7)
             + tline([(bx - 2, by - 8), (bx + 12, by - 12), (bx + 23, by - 6)], 1.1, hr["strand_hi"], op=.6)
             + E(bx - 9, by - 13, 13, 5, hr["ring"], op=.32, flt="blur2"))
    bun_fill = (P(Hh["bun"], hr["b"]) + clip_to(Hh["bun"], f"<defs>{lin(gid, [(0, hr['h'], .3), (.5, hr['h'], 0), (1, hr['o'], .7)])}</defs>"
                + R(bx - 34, by - 26, 68, 50, f"url(#{gid})") + crescent(Hh["bun"], (5, 3), hr["s"], .8) + swirl))
    o.append(bun_fill + _pencil(L))
    # the twist of hair that holds the pencil: the knot again, only over the pencil's middle
    o.append(clip_to(Hh["wrap"], bun_fill) + tline([(bx - 12, by - 14), (bx - 14, by + 2), (bx - 9, by + 14)], 1.5, LINE, op=.9)
             + tline([(bx + 7, by - 20), (bx + 13, by - 6), (bx + 10, by + 10)], 1.5, LINE, op=.9))
    o.append(rim_light([Hh["dome"]] + bun_parts + [c.d for c in Hh["nape"]], L, occl=occl, op=.85, half=12 * L["rim_side"]))
    return "".join(o)


def _hair_front(Hh, hr, L, X, occl=()):
    pieces = Hh["sweep"] + Hh["bangs"] + Hh["locks"]
    allc = pieces + Hh["loose"]
    mass = [Hh["front"]] + [c.d for c in Hh["sweep"] + Hh["bangs"]]
    o = [outline([Hh["front"]] + [c.d for c in allc], 1.3)]
    o.append(P(Hh["front"], hr["b"]))
    o.append(hair_layer(Hh["sweep"], hr["b"], 1.0, 0, shadow=hr["s"], edge=(3, 4), span=(.0, .7)))
    o.append(hair_layer(Hh["locks"], hr["b"], 1.05, 0, shadow=hr["s"], edge=(2.4, 3), span=(.1, 1)))
    o.append(hair_layer(Hh["bangs"], hr["b"], 1.1, 0, shadow=hr["s"], edge=(3, 4), span=(.14, 1)))
    o.append(hair_layer(Hh["loose"], hr["b"], .75, 0, span=(.1, 1)))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['o'], .5), (.3, hr['h'], .14), (.6, hr['h'], 0), (1, hr['o'], .5)])}</defs>"
             + R(-90, -104, 180, 110, f"url(#{gid})"))
    fx, fy = Hh["flow"]
    ring = angel_ring(0, -34, 46, 34, 204, 336, 17, 13, 3.0, mix(hr["b"], hr["ring"], .55), flow=(fx, fy - 40), seed=7, op=.75, jag=.7)
    strands = "".join(tline([(x, y), lerp((x, y), (fx, fy), .45), lerp((x, y), (fx, fy), .85)], .9, hr["strand_hi"], op=.45)
                      for x, y in ((-50, -36), (-36, -50), (-18, -58), (10, -58), (32, -52), (50, -36)))
    o.append(clip_to(mass, shade + strands + ring))
    for c in Hh["bangs"] + Hh["locks"]:
        o.append(clump_strands(c, hr["strand"], (-.2,), .8, (.25, .85)))
    o.append(clump_strands(Hh["bangs"][0], hr["strand_hi"], (.35,), .9, (.2, .6), .6))
    if X.get("wet"):
        o.append(wet_streaks(Hh["bangs"] + Hh["locks"] + Hh["sweep"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(Hh["bangs"] + Hh["locks"] + Hh["loose"][:3], seed=3, every=1))
    o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6 * L["rim_side"]))
    return "".join(o)


# ------------------------------------------------------------------ crystal variant: floating hair and the white-gold block
CRYS, CRYS_HI, CRYS_GOLD = "#fff3cc", "#ffffff", "#f0c85a"


def _float_clumps(wet=False):
    """Hair loosed from the bun, drifting out in every direction: long wavy clumps rooted around the skull."""
    rnd = random.Random(31)
    cs = []
    for k in range(9):
        a = math.radians(206 - k * (232 / 8))      # sweep from the viewer-left, over the crown, to the viewer-right
        r0 = 46
        root = (math.cos(a) * r0, -34 - math.sin(a) * 54)
        dist = rnd.uniform(84, 126) * (1.1 if k % 3 == 0 else 1.0) * (1 - .5 * max(0, math.sin(a)))
        a2 = a + rnd.uniform(-.2, .2)
        tip = (root[0] + math.cos(a2) * dist, root[1] - math.sin(a2) * dist * .95)
        sgn = 1 if k % 2 else -1
        cs.append(clump(root, tip, rnd.uniform(18, 28), bend=sgn * rnd.uniform(.25, .5), curl=-sgn * rnd.uniform(.5, 1.0), belly=.5, wet=wet))
    for k, ax in enumerate((-1, 1)):      # long drifting locks beside the shoulders
        root = (ax * 48, 6)
        cs.append(clump(root, (ax * 120, 70 + k * 10), 22, bend=ax * .4, curl=ax * -.8, belly=.5))
        cs.append(clump((ax * 44, -8), (ax * 98, -14), 16, bend=-ax * .3, curl=ax * .9, belly=.5))
    return cs


def _float_hair_back(Hh, hr, L, occl=()):
    cs = _float_clumps()
    gold = mix(hr["b"], "#f2c878", .16)
    ds = [Hh["dome"]] + [c.d for c in Hh["nape"]] + [c.d for c in cs]
    o = [outline(ds, 1.4), hair_layer(cs, gold, 1.0, 0, shadow=hr["s"], edge=(3, 4), span=(.2, 1)), P(Hh["dome"], hr["o"]),
         hair_layer(Hh["nape"], hr["s"], .9, 0, shadow=hr["o"])]
    o.append(clip_to([c.d for c in cs], tline([(-90, -110), (-20, -150), (60, -130)], 5, "#fff0b8", "lens", op=.35) + tline([(-110, -20), (-100, 40)], 4, "#fff0b8", "lens", op=.3)))
    for c in cs[::4]:
        o.append(clump_strands(c, hr["strand_hi"], (.2,), .8, (.2, .85), .8))
    o.append(rim_light(ds, L, occl=occl, op=.8, half=12 * L["rim_side"]))
    return "".join(o)


def _float_front(hr, L):
    """A few strands drifting across in front of her face and shoulders."""
    cs = [clump((-48, -4), (-72, 46), 7, bend=.3, curl=-.8, belly=.5), clump((46, -2), (74, 38), 7, bend=-.3, curl=.8, belly=.5),
          clump((30, -64), (66, -96), 6, bend=-.3, curl=.9, belly=.5)]
    return outline([c.d for c in cs], 1.0) + hair_layer(cs, hr["b"], .8, 0, span=(.1, 1)) + rim_light([c.d for c in cs], L, op=.7, half=0)


def _crystal(L, kind, chest=None):
    """White-gold crystal block, pointed at the top: returns (back, front). back = translucent body and glow behind her;
    front = glass facets, bright edges and the streaming threads of light. kind: "bust" (head frame) or "figure"."""
    if kind == "bust":
        cx, top, sh, bot, hw = 0, -146, 20, 286, 160
        chest = chest or (0, 168)
    else:
        cx, top, sh, bot, hw = 0, -42, 150, 992, 178
        chest = chest or (0, 400)
    mid = (top + bot) / 2
    R_ = [(cx, top), (cx + hw * .6, top + (sh - top) * .5), (cx + hw, sh), (cx + hw, bot), (cx - hw, bot), (cx - hw, sh), (cx - hw * .6, top + (sh - top) * .5)]
    body = spline(R_, closed=True, corners=tuple(range(7)))
    gid = uid("cg")
    fill = f"<defs>{lin(gid, [(0, '#fffbe8', .5), (.5, '#fde9a8', .26), (1, '#e8b84a', .42)])}</defs>"
    back = [E(cx, mid, hw * .9, (bot - top) * .5, "#ffe27a", op=.2, flt="blur30"), fill + P(body, f"url(#{gid})")]
    back.append(clip_to(body, soft(cx, chest[1], hw * .9, hw * .9, "#fff0b0", .6)))
    rnd = random.Random(7)
    # facets: ring of triangles between the outline and an inner window
    cc = (cx, mid + (bot - mid) * .15)
    I_ = [(cc[0] + (x - cc[0]) * .66, cc[1] + (y - cc[1]) * .66) for x, y in R_]
    fac, edges = [], []
    for i in range(7):
        j = (i + 1) % 7
        tri1 = f"M {R_[i][0]:.1f},{R_[i][1]:.1f} L {R_[j][0]:.1f},{R_[j][1]:.1f} L {I_[i][0]:.1f},{I_[i][1]:.1f} Z"
        tri2 = f"M {R_[j][0]:.1f},{R_[j][1]:.1f} L {I_[j][0]:.1f},{I_[j][1]:.1f} L {I_[i][0]:.1f},{I_[i][1]:.1f} Z"
        fac.append(P(tri1, "#ffffff" if i % 2 else CRYS_GOLD, op=rnd.uniform(.12, .3)) + P(tri2, CRYS_GOLD if i % 2 else "#ffffff", op=rnd.uniform(.1, .26)))
        edges.append(f"M {R_[i][0]:.1f},{R_[i][1]:.1f} L {I_[i][0]:.1f},{I_[i][1]:.1f} M {I_[i][0]:.1f},{I_[i][1]:.1f} L {I_[j][0]:.1f},{I_[j][1]:.1f}")
    win = spline(I_, closed=True, corners=tuple(range(7)))
    fr = [clip_to(body, "".join(fac))]
    fr.append(P(win, "#fff6d0", op=.06))
    # long glass glints sweeping over the window
    fr.append(clip_to(body, P(f"M {cx - hw * .7:.1f},{top + (bot - top) * .12:.1f} L {cx - hw * .4:.1f},{top + (bot - top) * .12:.1f} L {cx + hw * .5:.1f},{bot - (bot - top) * .12:.1f} L {cx + hw * .2:.1f},{bot - (bot - top) * .12:.1f} Z", "#ffffff", op=.1)
                       + P(f"M {cx + hw * .52:.1f},{top + (bot - top) * .2:.1f} L {cx + hw * .64:.1f},{top + (bot - top) * .2:.1f} L {cx + hw * .8:.1f},{bot - (bot - top) * .3:.1f} L {cx + hw * .7:.1f},{bot - (bot - top) * .3:.1f} Z", "#ffffff", op=.14)))
    fr.append(P("".join(edges), stroke="#fff6cc", sw=1.5, op=.85, flt="glow"))
    fr.append(P(body, stroke="#ffe9a0", sw=3.0, flt="glow") + P(body, stroke="#ffffff", sw=1.1, op=.9))
    # threads of light streaming out of her chest through the glass
    th = ""
    dots = []
    cxs, cys = chest
    span = hw * 1.5 if kind == "bust" else hw * 1.9
    for k in range(11):
        a = math.radians(-80 - k * (200 / 10) + 12)           # fan from lower-right over the top to lower-left
        L1 = span * rnd.uniform(.6, 1.0)
        x1, y1 = cxs + math.cos(a) * L1, cys + math.sin(a) * L1
        sw_ = rnd.uniform(-.35, .35) * L1
        c1 = (cxs + math.cos(a) * L1 * .3 - math.sin(a) * sw_, cys + math.sin(a) * L1 * .3 + math.cos(a) * sw_)
        c2 = (cxs + math.cos(a) * L1 * .7 + math.sin(a) * sw_, cys + math.sin(a) * L1 * .7 - math.cos(a) * sw_)
        x1 = max(cx - hw + 4, min(cx + hw - 4, x1))
        th += f"M {cxs:.1f},{cys:.1f} C {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {x1:.1f},{y1:.1f} "
        if k % 3 == 0:
            dots.append((c2[0], c2[1]))
    fr.append(P(th, stroke="#ffd060", sw=4.6, op=.28, flt="blur2") + P(th, stroke="#fff2b8", sw=1.5, op=.9, flt="glow") + P(th, stroke="#ffffff", sw=.5, op=.9))
    fr.append(soft(cxs, cys, 26, 26, "#fff6c8", .9) + "".join(glow_dot(x, y, 2.6, "#fff6c8") for x, y in dots))
    return "".join(back), "".join(fr)


# ------------------------------------------------------------------ face
def _ink_smudge(L):
    """Ink smudge on her right cheek (viewer left): a small blot dragged into a three-streak finger swipe."""
    ink = tint(INK, L, .4)
    blot = spline([(-37.5, 31), (-34.6, 28.6), (-31, 28.8), (-29, 31), (-30.4, 33.4), (-34, 34.2), (-37, 33.2)], closed=True)
    return (P(blot, ink, op=.62) + tline([(-31, 29.6), (-25, 29.4), (-20, 31.4)], 1.9, ink, "tail", op=.5)
            + tline([(-30.4, 31.6), (-25, 31.8), (-21.5, 33.6)], 1.5, ink, "tail", op=.42) + tline([(-31, 33.2), (-27, 34.2), (-24, 36)], 1.1, ink, "tail", op=.36)
            + C(-39.6, 36.4, .9, ink, op=.55) + C(-17.6, 30, .7, ink, op=.45) + E(-34.6, 30.4, 1.3, .7, "#ffffff", op=.22))


def _face_layers(F, sk, L, X, Hh, Pm):
    fd = F["d"]
    ey, ix = F["eye_y"], F["ix"]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .34, .32, .3, .65)]
    inner.append(crescent(fd, (9, 2), sk["s"], .85))
    inner.append(P(spline([(47, 8), (37, 24), (32, 42), (24, 58), (39, 52), (50, 30)], closed=True), sk["s"], op=.6))
    for s in (-1, 1):
        inner.append(E(s * (ix + 14), ey - 10, 15, 6, sk["s"], op=.24 if s < 0 else .4, flt="blur2"))
    inner.append(clip_to(f"M -80,-140 H 80 V {ey - 4} H -80 Z",
                         hair_cast([c.d for c in Hh["bangs"] + Hh["locks"]] + [Hh["front"]], fd, sk["o"], (2.2, 5.5), .6)))
    # life: warm cheeks, nose tip, a little colour on the lids
    for s in (-1, 1):
        inner.append(E(s * (ix + 18), ey + 23, 14, 6.5, "#ff8a80", op=.24, flt="blur6"))
    inner.append(E(1, F["nose"] + 1, 5, 3, "#ff8a80", op=.18, flt="blur2"))
    if X.get("blush"):
        inner.append(blush(F, sk))
    inner.append(_ink_smudge(L))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    return P(fd, sk["b"]) + clip_to(fd, "".join(inner))


def _laugh_lines(F, sk, Pm, X):
    """Laugh lines: a tiny crow's foot at each outer corner and a short crinkle under the outer lid."""
    ey, ix = F["eye_y"], F["ix"]
    if X["eyes"] in ("wide", "pin"):
        return ""
    k = 1.0 if X.get("_smile") else .65
    o = []
    for s in (-1, 1):
        cx, cy = s * (ix + EYE["w"] + .6), ey - EYE["slant"] + 3.4
        o.append(tline([(cx, cy), (cx + s * 2.4, cy + 1.6), (cx + s * 3.8, cy + 3.8)], 1.0, sk["ln"], "tail", op=.62 * k))
        o.append(tline([(s * (ix + 19), ey + 8.8), (s * (ix + 25), ey + 7.8), (s * (ix + 30), ey + 5.6)], .9, sk["ln"], op=.42 * k))
    return "".join(o)


def _features(F, sk, L, X, Pm):
    o = [eye_pair(F, Pm, X, sk, L, IRIS), _laugh_lines(F, sk, Pm, X), nose(F, sk, L, .9)]
    m = X["mouth"]
    my = F["mouth"]
    if m in ("flat", "frown", "smile", "smirk", "tiny"):  # soft lip colour under the mouth line
        dy = 2.6 if m == "smile" else 1.2
        o.append(P(spline([(-7, my + dy), (0, my + dy + 1.0), (7, my + dy), (4, my + dy + 4.4), (0, my + dy + 5.2), (-4, my + dy + 4.4)], closed=True),
                   mix(sk["b"], "#c8565e", .34), op=.6))
        o.append(E(-1.5, my + dy + 2.6, 2.4, .9, "#ffffff", op=.35))
    o.append(mouth(m, F, sk, L, 1.32 if (m == 'smile' and X.get('_smile')) else 1.0))
    if X.get("sludge"):
        cx, cy = mouth_corner(m, F, 1.0, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    return "".join(o)


def _gentle_brows(F, col, th=2.4):
    """Her default brow: a soft, kind arch (peak past the middle, the tail relaxing down). One tapered shape."""
    w, hu, sl = EYE["w"], EYE["hu"], EYE["slant"]
    by = -(hu * .86 + 8.0)
    pts = [(-2, by + .3), (5, by - 1.2), (w * .58, by - 3.8), (w * .92, by - 1.8 - sl * .3), (w + 4.5, by + 2.2 - sl * .5)]
    shape = P(taper(pts, th, lambda t: (1 - t) ** .6 * min(1.0, (t + .12) / .2)), col)
    return "".join(f'<g transform="translate({s * F["ix"]:.1f},{F["eye_y"]:.1f}) scale({s},1)">{shape}</g>' for s in (-1, 1))


def _brows(F, X, Pm, L, over_hair):
    col = tint(BROW, L, .4)
    sh = brow_pair(F, eye_params("soft", **EYE), X["brow"], col, 2.9, .98, 8.0) if X["brow"] else _gentle_brows(F, col)
    return sh if not over_hair else f'<g opacity=".42">{sh}</g>'


def _extras(F, sk, L, X, Pm):
    o = []
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .8))
    if X.get("sweat"):
        o.append(sweat(-42, -30, .9))
    return "".join(o)


# ------------------------------------------------------------------ expression
def _expr(expr, variant=None):
    """Signature default: a warm closed smile with crinkled (smiling) eyes and soft brows. Caller keys win.
    The crystal variant sleeps: eyes closed, a calm faint smile."""
    cry = variant == "crystal"
    X = norm_expr(expr, mouth="smile", **(dict(eyes="closed") if cry else {}))
    given = expr or {}
    X["_smile"] = given.get("eyes") is None and X["mouth"] in ("smile", "smirk") and not cry
    X["_crystal"] = cry
    return X


def _eye_pm(X):
    Pm = eye_params("soft", **EYE)
    if X.get("_smile"):  # smiling eyes: the lower lid rises, the upper lid relaxes
        Pm.update(hl=Pm["hl"] * .62, lid=Pm["lid"] + .13)
    return Pm


# ------------------------------------------------------------------ bust (head frame, shoulders to y=270)
NECKLINE = [(-43, 101), (-33, 122), (-16, 137), (0, 141), (16, 137), (33, 122), (43, 101)]   # soft scoop of the shirt
# front edges of the open cardigan, neck -> bottom (her right side has slipped a little off the shoulder)
EDGE = {1: [(27, 88), (35, 100), (41, 124), (45, 162), (42, 214), (39, 284)],
        -1: [(-28, 89), (-41, 104), (-51, 130), (-56, 168), (-52, 218), (-49, 284)]}
CARDI_SIL = [(27, 88), (40, 96), (64, 105), (98, 116), (121, 131), (134, 154), (143, 198), (157, 284)]   # soft dropped shoulder


def _pixel_heart(x, y, u=1.6, col=HEART, glow=False):
    """7 x 6 pixel heart (the heart from her game), top-left pixel grid centred on (x, y)."""
    rows = ("0110110", "1111111", "1111111", "0111110", "0011100", "0001000")
    d = "".join(f"M{num(x + (c - 3.5) * u)},{num(y + (r - 3) * u)}h{num(u)}v{num(u)}h{num(-u)}z"
                for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "1")
    hi = f"M{num(x - 2.5 * u)},{num(y - 2 * u)}h{num(u)}v{num(u)}h{num(-u)}z"
    o = P(d, col, stroke=LINE if not glow else None, sw=.7 if not glow else None) + P(d, col) + P(hi, "#ffffff", op=.75)
    if glow:
        o = P(d, col, op=.55, flt="glow2") + o
    return o


def _button(x, y, r=5.2, L=None):
    b = tint(BUTTON, L or LIT_DEFAULTS, .4)
    return (C(x, y, r, b, stroke=LINE, sw=1.2) + C(x - .6, y - .6, r - 1.8, "none", stroke=light(b, .3), sw=.8, op=.7)
            + "".join(C(x + dx, y + dy, .75, dark(b, .6)) for dx, dy in ((-1.5, -1.5), (1.5, -1.5), (-1.5, 1.5), (1.5, 1.5))))


def _nrm(c):
    """Unit normals along a polyline (vperp of the tangent)."""
    return [vperp(vnorm(vsub(c[min(i + 1, len(c) - 1)], c[max(i - 1, 0)]))) for i in range(len(c))]


def _band(pts, w, ct, L, side, ribs=True, step=7.0):
    """Ribbed button band of the cardigan along a front edge (points top -> bottom); the band lies outside
    the edge (toward `side`)."""
    c = resample(spline_pts(pts, n=6), max(6, int(poly_len(pts) / step)))
    ns = _nrm(c)
    sgn = 1 if ns[len(c) // 2][0] * side > 0 else -1
    outer = [vadd(p, vmul(n, w * sgn)) for p, n in zip(c, ns)]
    d = spline(simplify(c, .3) + simplify(outer, .3)[::-1], closed=True)
    rib = tint(CARDI_RIB, L)
    o = [P(d, rib), clip_to(d, crescent(d, (5, 2), ct["s"], .55))]
    if ribs:
        o.append(P("".join(f"M{fmt(lerp(a, b, .08))}L{fmt(lerp(a, b, .92))}" for a, b in list(zip(c, outer))[1:-1]), stroke=ct["s"], sw=1.0, op=.7))
    o.append(P(spline(simplify(outer, .3)), stroke=mix(ct["s"], LINE, .35), sw=1.1) + P(spline(simplify(c, .3)), stroke=LINE, sw=1.7))
    return "".join(o), d


def _knit(ct, lines):
    """Faint knit ribs following the drape: a few long soft lines."""
    return "".join(tline(l, 1.3, ct["s"], "lens", op=.38) for l in lines)


def _neck_layers(F, sk, L, X, nsvg, nd):
    """Head-frame pieces around the neck shared by the bust and the figure: back (cardigan collar behind the
    neck) and front (the skin of the scoop neckline, the shirt's neckline trim and the pixel-heart pendant)."""
    ct = cloth_tones(CARDI, L, .2)
    st = cloth_tones(SHIRT, L, .15)
    back = spline([(-29, 90), (-23, 83), (-17, 77), (17, 77), (23, 82), (28, 89), (30, 102), (-31, 102)], closed=True)
    o = dict(back=P(back, mix(tint(CARDI_RIB, L), ct["s"], .6), stroke=LINE, sw=1.5))
    B = bust_base(F, sk, L, "f", skin=True, neck_svg=nsvg, neck_d=nd)
    window = spline(NECKLINE + [(48, 90), (30, 76), (-30, 76), (-48, 90)], closed=True, corners=(0, 6, 7, 8, 9, 10))
    f = [clip_to([window, "M -70,-130 H 70 V 78 H 24 V 104 H -24 V 78 H -70 Z"], B["svg"])]
    f.append(clip_to(window, tline([(x, y - 1) for x, y in NECKLINE], 9, sk["o"], "even", op=.35)))     # the shirt's cast shadow
    f.append(tline(NECKLINE, 4.6, mix(st["b"], st["s"], .42), "even") + tline([(x, y - 1.6) for x, y in NECKLINE], 1.5, LINE, "even")
             + tline([(x * .97, y + 2.6) for x, y in NECKLINE[1:-1]], .9, st["s"], "even", op=.7))
    chain = [(-19, 92), (-14, 112), (-6, 124), (0, 127), (6, 124), (14, 112), (19, 92)]
    f.append(clip_to(window, P(spline(chain), stroke=mix("#d9b46a", sk["o"], .25), sw=1.0, op=.9)
                     + P(spline(chain), stroke="#fff6d8", sw=.5, op=.6, extra='stroke-dasharray="1.5 3"')))
    f.append(_pixel_heart(0, 130.5, 1.5, tint(HEART, L, .3)))
    o["front"] = "".join(f)
    o["B"] = B
    return o


def _bust_fade(ds):
    gid = uid("bf")
    return clip_to(ds, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .42)])}</defs>" + R(-200, 176, 400, 110, f"url(#{gid})"))


def _bust_torso(F, sk, L, X, B):
    """Soft cream shirt + the oversized cardigan over the bust silhouette."""
    ct = cloth_tones(CARDI, L, .2)
    st = cloth_tones(SHIRT, L, .15)
    ssh = mix(st["b"], st["s"], .6)      # white cloth: keep the shadows light
    bd = B["body_d"]
    # shirt (only the front strip between the cardigan edges shows)
    shirt = spline([(-200, 96)] + NECKLINE + [(200, 96), (200, 300), (-200, 300)], closed=True, corners=(0, 1, 7, 8, 9, 10))
    sh = [fold((8, 162), (-4, 276), 3.4, ssh, .06, .8), fold((22, 176), (26, 270), 2.6, ssh, -.05, .6),
          fold((-30, 136), (-18, 160), 2.4, ssh, .16, .7), fold((32, 134), (22, 162), 2.4, ssh, -.16, .7),
          tline([(-52, 140), (-45, 214), (-43, 284)], 20, ssh, op=.85), tline([(40, 150), (37, 216), (35, 284)], 9, ssh, op=.6)]
    shirt_svg = clip_to(bd, P(shirt, st["b"]) + clip_to(shirt, "".join(sh)))
    o = []
    # cardigan: two front panels
    panels = {}
    for s_ in (-1, 1):
        edge = EDGE[s_]
        outer = [(s_ * x, y) for x, y in CARDI_SIL]
        if s_ < 0:   # slipped shoulder: the silhouette sits a little lower and wider on her right
            outer = [(x - (3 if 1 < i < 6 else 0), y + (4 if 0 < i < 5 else 0)) for i, (x, y) in enumerate(outer)]
            outer[0] = edge[0]
        panels[s_] = spline(outer + edge[::-1][:-1], closed=True, corners=(0, len(outer) - 1, len(outer)))
    pd = [panels[-1], panels[1]]
    o.append(outline(pd, 1.25) + "".join(P(d, ct["b"]) for d in pd))
    det = [crescent(pd, (18, 5), ct["s"], .9), soft_light(panels[-1], L, (-170, 80, 200, 200), .16, .4, .2, .7)]
    for s_ in (-1, 1):   # arm / torso separation, a couple of soft folds, knit ribs
        ax = s_ * 95 - (3 if s_ < 0 else 0)
        det.append(tline([(ax + s_ * 9, 150), (ax - s_ * 1, 206), (ax - s_ * 3, 286)], 15 if s_ > 0 else 9, ct["s"], op=.75 if s_ > 0 else .5))
        det.append(tline([(ax + s_ * 7, 156), (ax - s_ * 2, 210), (ax - s_ * 3, 286)], 1.5, LINE, op=.8))
        det.append(fold((ax - s_ * 6, 170), (ax - s_ * 30, 196), 3.2, ct["s"] if s_ < 0 else ct["o"], s_ * .14, .6))
        det.append(fold((ax - s_ * 4, 186), (ax - s_ * 22, 222), 2.6, ct["s"] if s_ < 0 else ct["o"], s_ * .12, .5))
        det.append(_knit(ct, [[(s_ * 62, 118), (s_ * 68, 192), (s_ * 66, 284)], [(s_ * 78, 124), (s_ * 82, 204), (s_ * 80, 284)],
                              [(s_ * 114, 150), (s_ * 120, 214), (s_ * 126, 284)], [(s_ * 127, 170), (s_ * 132, 230), (s_ * 137, 284)]]))
        # dropped shoulder seam
        det.append(tline([(s_ * 106, 121), (s_ * 112, 142), (ax + s_ * 9, 160)], 1.3, mix(ct["s"], LINE, .3), "even", op=.7))
        det.append(tline([(s_ * 102, 123), (s_ * 107, 142), (ax + s_ * 5, 158)], 3.2, ct["s"], op=.5))
    o.append(clip_to(pd, "".join(det)))
    bands = {s_: _band(EDGE[s_], 13.5, ct, L, s_) for s_ in (-1, 1)}
    o.append(clip_to(pd, bands[-1][0] + bands[1][0]))
    o.append(_button(47.5, 190, 5.4, L) + _button(46.5, 248, 5.4, L))
    o.append(tline([(-57.5, 192), (-58.5, 201)], 1.7, mix(ct["o"], LINE, .4), "even") + tline([(-55, 248), (-55.6, 257)], 1.7, mix(ct["o"], LINE, .4), "even"))
    o.append(rim_light(pd, L, op=.9, half=60 * L["rim_side"]))
    o.append(_bust_fade([bd] + pd))
    return shirt_svg, "".join(o)


# ------------------------------------------------------------------ head
def _tilt(svg, deg):
    return f'<g transform="rotate({deg:.1f} 0 104)">{svg}</g>' if deg else svg


def _head_parts(X, L, body=True, tilt=0.0):
    sk = skin_tones(SKIN, L)
    hr = hair_tones(HAIR, L, HAIR_HI, X.get("wet"))
    F = face_shape(FACE["arch"], FACE["width"], FACE["jaw"], FACE["length"], FACE["chin"])
    Pm = _eye_pm(X)
    Hh = _hair(X.get("wet"))
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 116, scm=6)
    ears = [ear(s_, F, sk, L, .96) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(F=F, sk=sk, hr=hr, nd=nd, Pm=Pm)
    if X.get("_crystal"):
        out["back"] = _tilt(_float_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds), tilt)
    else:
        out["back"] = _tilt(_hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds), tilt)
    NL = _neck_layers(F, sk, L, X, _tilt(nsvg, tilt), nd)
    out.update(nback=NL["back"], nfront=NL["front"], neck=_tilt(nsvg, tilt), B=NL["B"])
    out["shirt"], out["cardi"] = _bust_torso(F, sk, L, X, NL["B"]) if body else ("", "")
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, E(-ex - 5, et + 4, 9, 8, "#ff8a80", op=.24, flt="blur2") + E(ex + 5, et + 4, 9, 8, "#ff8a80", op=.24, flt="blur2")))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(F, sk, L, X, Hh, Pm))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4 * L["rim_side"]))
    o.append(P(F["d"], stroke=LINE, sw=2.1))
    o.append(_features(F, sk, L, X, Pm))
    o.append(_brows(F, X, Pm, L, False))
    o.append(_hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
    o.append(_brows(F, X, Pm, L, True))
    o.append(_extras(F, sk, L, X, Pm))
    if X.get("_crystal"):
        o.append(_float_front(hr, L))
    out["face"] = _tilt("".join(o), tilt)
    return out


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~70, bun top ~-130. body=True draws the bust to y=270.
    part: "all" | "back" (hair behind the head) | "front" (everything else)."""
    X = _expr(expr, variant)
    L = norm_lit(lit)
    H = _head_parts(X, L, body, HEAD_TILT if body else 0.0)
    cry = X.get("_crystal") and body
    if part == "back":
        return (_crystal(L, "bust")[0] if cry else "") + H["back"]
    front = (H["nback"] + H["B"]["svg"] + H["shirt"] + H["nfront"] + H["cardi"] if body else H["neck"]) + H["face"]
    if cry:
        cb, cf = _crystal(L, "bust")
        front += cf
        return front if part == "front" else cb + H["back"] + front
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
FIG_TILT = 5.0


def _hf(J, svg):
    """Place a head-frame layer on the figure."""
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _hp(J, p):
    """Head-frame point -> figure frame."""
    return (J["head"][0] + p[0] * J["hs"], J["head"][1] + p[1] * J["hs"])


def _ang(a, b):
    """hand() rotation that points the hand from a toward b."""
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _set_in(T, side, content):
    """Clip a sleeve below the torso's shoulder line (acromion -> deltoid): no puff above the shoulder."""
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    dv = vsub(D, A)
    A2, D2 = vsub(A, vmul(dv, 3)), vadd(D, vmul(dv, 3))
    return clip_to(f"M {A2[0]:.1f},{A2[1]:.1f} L {D2[0]:.1f},{D2[1]:.1f} L {D2[0]:.1f},{D2[1] + 1400:.1f} L {A2[0]:.1f},{A2[1] + 1400:.1f} Z", content)


def _drop_shoulder(T, side, content):
    """Hide a sleeve where it overlaps the torso above the armpit (soft dropped shoulder, no step)."""
    pts = T["right"] if side > 0 else T["left"]
    ay = pts[4][1] + 6
    mid, cid = uid("ds"), uid("dsc")
    hole = shape(T["d"], ' fill="#000"')
    return (f'<defs><clipPath id="{cid}"><rect x="-400" y="-400" width="800" height="{ay + 400:.0f}"/></clipPath>'
            f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="4000" height="4000">'
            f'<rect x="-2000" y="-2000" width="4000" height="4000" fill="#fff"/><g clip-path="url(#{cid})">{hole}</g>'
            f'</mask></defs><g mask="url(#{mid})">{content}</g>')


def _flat(x, y, side, s, L, sk, col=FLAT):
    """Ballet flat on a bare instep. (x, y) = ankle centre; ground = y + 36*s; toes turn out toward `side`."""
    t = cloth_tones(col, L, .35)
    foot = spline([(-9.6, -32), (-9.4, -7), (-11.8, -1), (-10.6, 6), (-13.6, 15), (-16, 25), (-15.2, 33), (-9, 36), (10, 35.6), (20, 33.4), (24.6, 28),
                   (22.4, 21.5), (16.6, 12.4), (11.4, 6.5), (12.4, .5), (9.8, -6), (9.6, -32)], closed=True, corners=(0, 16))
    upper = spline([(-14.6, 12.5), (-9, 15.5), (-1.5, 21.6), (8, 23), (15.6, 19.6), (18.6, 14.4), (24.9, 27), (22.6, 32.4), (12, 35.4),
                    (-9, 36.2), (-15.8, 33.4), (-17, 25.5)], closed=True, corners=(0, 5))
    o = [P(foot, sk["b"], stroke=LINE, sw=1.7),
         clip_to(foot, crescent(foot, (5, 1), sk["s"], .85) + E(0, -22, 16, 9, sk["o"], op=.7, flt="blur2") + tline([(-6, -2), (-2, 8), (5, 13)], 1.1, sk["s"], op=.5)
                 + tline([(9.5, -1.5), (11.2, 1), (9.6, 4)], 1.1, sk["ln"], op=.55) + tline([(-9.2, -3), (-10.6, -.6), (-9.2, 2.4)], 1.0, sk["ln"], op=.4)),
         P(upper, t["b"]), clip_to(upper, crescent(upper, (5, 3), t["s"], .9) + E(6, 30.4, 9, 2.2, t["h"], op=.7)), P(upper, stroke=LINE, sw=1.7),
         tline([(-9, 16.6), (-1.5, 22.8), (8, 24.2), (15.6, 20.8)], 1.0, light(t["b"], .3), op=.7),
         tline([(-16, 34.6), (0, 36.6), (22, 33.6)], 1.6, mix(t["o"], "#000000", .35), "even")]
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({side * s:.3f},{s:.3f})">{"".join(o)}</g>'


def _pixel_bug(x, y, u=2.0):
    """A tiny pixel ladybird sticker ("bugs are secret doors")."""
    rows = ("0100010", "0011100", "0111110", "1121211", "0111110", "0121210", "0010100")
    px = lambda cset: "".join(f"M{num(x + (c - 3.5) * u)},{num(y + (r - 3.5) * u)}h{num(u)}v{num(u)}h{num(-u)}z"
                              for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in cset)
    return R(x - 5 * u, y - 5 * u, 10 * u, 10 * u, "#f6f1e4", rx=2.4, stroke=LINE, sw=.8) + P(px("1"), "#d8483e") + P(px("2"), "#2a2430")


def _sketchbook(cx, cy, w, h, rot, L):
    """Spiral-bound sketchbook, cover toward the viewer; (cx, cy) = centre."""
    ct = cloth_tones(BOOK, L, .25)
    pg = tint(BOOK_PAGE, L, .6)
    cover = f"M {-w / 2},{-h / 2 + 3} Q {-w / 2},{-h / 2} {-w / 2 + 3},{-h / 2} L {w / 2 - 3},{-h / 2} Q {w / 2},{-h / 2} {w / 2},{-h / 2 + 3} L {w / 2},{h / 2 - 3} Q {w / 2},{h / 2} {w / 2 - 3},{h / 2} L {-w / 2 + 3},{h / 2} Q {-w / 2},{h / 2} {-w / 2},{h / 2 - 3} Z"
    g = [G(P(cover, pg, stroke=LINE, sw=1.6), 3.2, 3.4), P(cover, ct["b"], stroke=LINE, sw=1.9),
         clip_to(cover, crescent(cover, (7, 5), ct["s"], .9) + R(-w / 2, -h / 2, w, 9, ct["o"], op=.35)
                 + P(f"M {-w / 2 + 7},{-h / 2 + 16} V {h / 2 - 7}", stroke=light(ct["b"], .25), sw=1.1, op=.6)
                 + R(w / 2 - 13, -h / 2, 5, h, dark(ct["b"], .5), op=.55))]          # elastic band
    rings = "".join(f"M{num(xx)},{num(-h / 2 - 3.4)}v8" for xx in [(-w / 2 + 7) + i * (w - 14) / 8 for i in range(9)])
    g.append(P(rings, stroke=LINE, sw=3.4) + P(rings, stroke=tint("#c8ccd2", L, .4), sw=1.7))
    g.append(_pixel_bug(-w * .2, h * .27, 2.0))
    return G("".join(g), cx, cy, rot=rot)


def _mug(x, y, s, L):
    """Her mug: cream glaze, a red pixel heart, coffee inside, handle on the viewer's left. (x, y) = centre."""
    t = cloth_tones(MUG, L, .3)
    body = "M -17,-17 L 17,-17 L 15,17 Q 14.6,21 10.6,21 L -10.6,21 Q -14.6,21 -15,17 Z"
    handle = "M -16.4,-9 C -31,-11 -31,12 -15.6,9.6"
    g = [P(handle, stroke=LINE, sw=8.4), P(handle, stroke=t["b"], sw=5.2), P("M -16.6,-8.4 C -27,-9 -27,9 -15.8,8.6", stroke=t["s"], sw=1.4, op=.7),
         P(body, t["b"], stroke=LINE, sw=1.8), clip_to(body, crescent(body, (7, 2), t["s"], .9) + R(-13.5, -17, 4.2, 38, "#ffffff", op=.55)),
         E(0, -17, 17, 4.6, dark(t["b"], .12), stroke=LINE, sw=1.6), E(0, -16.4, 13.6, 3.0, tint("#5a3826", L, .4)),
         E(-4, -17, 4.4, .9, "#c79a72", op=.6), _pixel_heart(-6.5, 3.5, 1.6, tint(HEART, L, .3))]
    steam = (tline([(-5, -24), (-9, -34), (-3, -44), (-7, -55)], 3.2, "#ffffff", "lens", op=.3, flt="blur2")
             + tline([(6, -25), (10, -36), (5, -45)], 2.6, "#ffffff", "lens", op=.24, flt="blur2"))
    return G(steam + "".join(g), x, y, s)


def _paw_cuff(c0, tn, w0, w1, ln, ct, L, ribs=7):
    """Ribbed cuff pulled over the palm: starts at c0, runs `ln` along unit vector tn; half-widths w0 -> w1."""
    n = vperp(tn)
    a0, a1 = vadd(c0, vmul(n, w0)), vsub(c0, vmul(n, w0))
    e = vadd(c0, vmul(tn, ln))
    b0, b1 = vadd(e, vmul(n, w1)), vsub(e, vmul(n, w1))
    m0, m1 = vadd(lerp(a0, b0, .55), vmul(n, 1.8)), vsub(lerp(a1, b1, .55), vmul(n, 1.8))
    d = spline([a0, m0, b0, vadd(e, vmul(tn, 2.6)), b1, m1, a1], closed=True, corners=(0, 6))
    rib = tint(CARDI_RIB, L)
    ticks = "".join(f"M{fmt(lerp(lerp(a0, a1, (i + .5) / ribs), c0, -.02))}L{fmt(lerp(b0, b1, (i + .5) / ribs))}" for i in range(ribs))
    return (P(d, rib, stroke=LINE, sw=1.8) + clip_to(d, crescent(d, (5, 2), ct["s"], .75) + P(ticks, stroke=ct["s"], sw=1.1, op=.8)), d)


def _paw_hand(k0, k1, dv, lens, sk, w=7.6, back=None):
    """The visible half of a sweater-paw hand wrapping an object: the back of the hand (a soft blob reaching
    back to `back`, which the cuff then covers) and four fingers from the knuckle line k0 -> k1 (index first),
    pointing along dv with the given lengths. One silhouette, short separation lines."""
    n = len(lens)
    ds, seps = [], []
    for i, ln in enumerate(lens):
        base = lerp(k0, k1, i / (n - 1))
        d_ = vnorm(vadd(dv, vmul(vperp(dv), (i - 1.5) * -.05)))
        tip = vadd(base, vmul(d_, ln))
        pv = vperp(d_)
        b0 = vsub(base, vmul(d_, 5))
        ds.append(spline([vadd(b0, vmul(pv, w / 2)), vadd(lerp(base, tip, .75), vmul(pv, w / 2)), vadd(tip, vmul(d_, w * .3)),
                          vsub(lerp(base, tip, .75), vmul(pv, w / 2)), vsub(b0, vmul(pv, w / 2))], closed=True, corners=(0, 4)))
        if i:
            m = lerp(lerp(k0, k1, (i - .5) / (n - 1)), tip, 0)
            seps.append(tline([vadd(m, vmul(d_, 1)), vadd(m, vmul(d_, min(ln, lens[i - 1]) * .8))], 1.0, sk["ln"], "tail"))
    shapes = list(ds)
    if back:
        pv = vperp(vnorm(vsub(k1, k0)))
        mid = lerp(k0, k1, .5)
        shapes.append(spline([vadd(k0, vmul(vnorm(vsub(k0, k1)), 3)), vadd(lerp(k0, back, .5), vmul(vnorm(vsub(k0, k1)), 5)), vadd(back, vmul(vnorm(vsub(k0, k1)), 6)),
                              vadd(back, vmul(vnorm(vsub(k1, k0)), 8)), vadd(lerp(k1, back, .5), vmul(vnorm(vsub(k1, k0)), 5)), vadd(k1, vmul(vnorm(vsub(k1, k0)), 3))], closed=True))
    o = [outline(shapes, .95), "".join(P(d, sk["b"]) for d in shapes), clip_to(shapes, crescent(shapes, (2.4, 2.6), sk["s"], .85)), "".join(seps)]
    return "".join(o)


def _fig_lower(J, X, L, sk):
    """Legs, flats and the shirt (everything under the cardigan)."""
    H = J["H"]
    jt = cloth_tones(JEANS, L, .25)
    st = cloth_tones(SHIRT, L, .15)
    ssh = mix(st["b"], st["s"], .6)
    stitch = tint("#c9a66a", L, .4)
    o = []
    legs = []
    for side in (-1, 1):
        hp_, kn, an = J["hip"][side], J["knee"][side], J["ankle"][side]
        gy = 965 + (H * .02 if side != J["weight"] else 0)
        o.append(_flat(an[0] + side * 2, gy - 36 * 1.22, side, 1.22, L, sk))
        TL = trouser_leg(hp_, kn, an, side, ease=2.5, hem=16.5, end=1.84)
        legs.append(TL["d"])
        c0, c1 = TL["axis"](1.72), TL["axis"](1.84)
        tn = vnorm(vsub(c1, c0))
        nv = vperp(tn)
        cuff = spline([vadd(c0, vmul(nv, 21.5)), vadd(vadd(c1, vmul(nv, 21)), vmul(tn, 3)), vadd(vsub(c1, vmul(nv, 21)), vmul(tn, 3)), vsub(c0, vmul(nv, 21.5))],
                      closed=True, tension=.35)
        o.append(P(TL["d"], jt["b"], stroke=LINE, sw=2) + clip_to(TL["d"], crescent(TL["d"], (10, 0), jt["s"], .9)
                 + E(TL["axis"](.5)[0] - 4, TL["axis"](.5)[1], 13, 50, light(jt["b"], .2), op=.5, flt="blur6")
                 + E(kn[0] - 2, kn[1] + 2, 10, 16, light(jt["b"], .16), op=.45, flt="blur6")
                 + fold(vadd(kn, (-side * 12, -18)), vadd(kn, (side * 8, 4)), 2.8, jt["o"], .12, .5)
                 + fold(vadd(kn, (side * 9, -4)), vadd(kn, (-side * 3, 20)), 2.2, jt["o"], -.1, .4)
                 + fold(vadd(TL["axis"](.12), (-side * 16, 0)), vadd(TL["axis"](.3), (side * 10, 8)), 2.6, jt["o"], .1, .45)
                 + zfolds(vadd(c0, (0, -34)), vadd(c0, (0, -4)), 2, 13, jt["o"], 2.0, seed=6 + side, op=.6)
                 + seam([vadd(TL["axis"](.1), (side * 29, 0)), vadd(TL["axis"](1.0), (side * 20, 0)), vadd(TL["axis"](1.8), (side * 17, 0))], stitch, 1.0, "3 2.4", .65)))
        # rolled cuff: the paler inside of the denim
        jin = cloth_tones(JEANS_IN, L, .2)
        o.append(P(cuff, jin["b"], stroke=LINE, sw=1.7) + clip_to(cuff, crescent(cuff, (8, 2), jin["s"], .9)
                 + seam([vadd(c0, vadd(vmul(nv, 19), vmul(tn, 4))), vadd(c0, vadd(vmul(nv, -19), vmul(tn, 4)))], stitch, .9, "2.4 2", .7)))
    o.append(rim_light(legs, L, op=.9, up=.15, half=J["hip"][1][0] * L["rim_side"]))
    # shirt: soft, untucked, with a curved hem; nothing of it shows above the scoop neckline
    T = torso_shape(J, ease=4, hem_y=J["crotch"][1] - H * .07, k=.97, waist_k=1.06)
    cx = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    chx = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    hy = T["hem_y"]
    poly = T["right"] + [(chx + 46, hy + 9), (chx, hy + 13), (chx - 46, hy + 9)] + T["left"][::-1]
    n = len(T["right"])
    shirt = spline(poly, closed=True, corners=(0, n - 1, n + 3, len(poly) - 1))
    below = spline([_hp(J, p) for p in [(-200, 96)] + NECKLINE + [(200, 96)]] + [(300, 1200), (-300, 1200)], closed=True, corners=(0, 1, 7, 8, 9, 10))
    det = [crescent(shirt, (20, 4), ssh, .9), fold((cx + 8, 262), (cx - 2, 400), 3.2, ssh, .05, .8), fold((cx + 20, 318), (cx + 24, 440), 2.6, ssh, -.05, .6),
           fold((cx - 22, 380), (cx - 30, 460), 2.4, ssh, .08, .6), tline([(cx - 48, 250), (cx - 44, 360), (cx - 46, 470)], 16, ssh, op=.8),
           tline([(chx - 70, hy), (chx - 40, hy + 4), (chx, hy + 8), (chx + 40, hy + 4), (chx + 70, hy)], 1.0, st["s"], "even", op=.8)]
    o.append(clip_to(below, P(shirt, st["b"], stroke=LINE, sw=2) + clip_to(shirt, "".join(det))))
    return "".join(o)


def _armhole(T, J, side, col, w=1.3, op=.8):
    """Soft dropped-shoulder seam from the shoulder top to the armpit."""
    pts = T["right"] if side > 0 else T["left"]
    sh = J["sh"][side]
    return tline([vadd(pts[2], (side * 8, 4)), (sh[0] + side * 4, sh[1] + 22), vadd(pts[4], (side * 5, 2))], w, col, "tail", op=op)


def _sleeve(sh, el, wr, side, k=1.0, ease=5.0, cuff=13.0):
    """Like kit.sleeve, but the inner edge starts narrow under the arm so it meets the torso at the armpit
    (no step where a wide dropped sleeve overlaps the body)."""
    pro = [(0, 23 * k + ease), (.3, 24 * k + ease), (.7, 21 * k + ease), (1.0, 19 * k + ease), (1.35, 18 * k + ease), (1.75, cuff + 1), (2, cuff)]
    pin = [(.2, 8), (.34, 12), (.6, 17 * k + ease * .8), (.95, 17 * k + ease), (1.3, 16.5 * k + ease), (1.75, cuff), (2, cuff - .5)]
    return limb([sh, el, wr], pro, pin, side)


def _fig_upper(J, X, L, sk):
    """The cardigan, both arms, the sketchbook and the mug."""
    H = J["H"]
    ct = cloth_tones(CARDI, L, .2)
    rib = tint(CARDI_RIB, L)
    seam_c = mix(ct["s"], LINE, .4)
    o = []
    cx = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    chx = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    hem_y = J["crotch"][1] + H * .52
    T = torso_shape(J, ease=10, hem_y=hem_y, hem_flare=5, k=.98, waist_k=1.22)
    AL = (J["sh"][-1], (-112, 358), (-88, 446))       # her right arm: shoulder, elbow, wrist
    AR = (J["sh"][1], (95, 352), (58, 296))           # her left arm
    S = _sleeve(*AL, -1, k=.9, ease=7, cuff=17)
    upper = limb([AR[0], AR[1]], [(0, 25), (.3, 28), (.7, 25.5), (.9, 23), (1, 15)], [(.2, 8), (.34, 12), (.62, 21), (.9, 22), (1, 15)], 1)
    fore = limb([AR[1], AR[2]], [(0, 23), (.5, 21.5), (1, 19)], [(0, 23), (.5, 21.5), (1, 19)], 1)
    # open front: head-frame edge points near the neck, then down to the hem
    el_ = [_hp(J, p) for p in EDGE[-1][:3]] + [(cx - 42, 300), (cx - 36, 392), (chx - 40, hem_y - 40), (chx - 44, hem_y + 14)]
    er_ = [_hp(J, p) for p in EDGE[1][:3]] + [(cx + 35, 300), (cx + 31, 392), (chx + 37, hem_y - 40), (chx + 42, hem_y + 14)]
    top = [(er_[0][0] + 14, er_[0][1] - 9), (er_[0][0] + 14, 100), (el_[0][0] - 14, 100), (el_[0][0] - 14, el_[0][1] - 9)]
    m = len(el_)
    opening = spline(top + el_ + er_[::-1], closed=True, corners=(0, 1, 2, 3, 4, 3 + m, 4 + m, 3 + 2 * m))
    band_y = hem_y - 15
    det = [crescent(T["d"], (22, 4), ct["s"], .92), soft_light(T["d"], L, (-150, 180, 300, 340), .14, .25, .1, .6)]
    for s_ in (-1, 1):
        wx, px = J["waist"][s_][0], J["pelvis"][s_][0]
        det.append(_knit(ct, [[(cx + s_ * 52, 250), (cx + s_ * 56, 380), (chx + s_ * 62, band_y)], [(cx + s_ * 70, 262), (wx + s_ * 4, 390), (px - s_ * 4, band_y)]]))
        det.append(fold((wx - s_ * 2, 340), (wx - s_ * 16, 392), 2.8, ct["s"] if s_ < 0 else ct["o"], s_ * .12, .6))
        det.append(fold((wx - s_ * 10, 404), (px - s_ * 20, band_y - 8), 3.0, ct["s"], -s_ * .05, .5))
    # ribbed hem band
    det.append(R(-200, band_y, 400, 40, mix(rib, ct["s"], .25)))
    det.append(P("".join(f"M{x},{num(band_y + 1.5)}v16" for x in range(int(T["left"][-1][0]) - 2, int(T["right"][-1][0]) + 4, 7)), stroke=ct["s"], sw=1.1, op=.75))
    det.append(tline([(-200, band_y), (200, band_y)], 1.4, seam_c, "even"))
    # patch pocket (viewer right; the other one is behind the sketchbook)
    pk = spline([(chx + 54, 420), (chx + 96, 418), (chx + 99, 474), (chx + 55, 476)], closed=True, tension=.3)
    det.append(P(pk, ct["b"], stroke=mix(ct["o"], LINE, .5), sw=1.4) + clip_to(pk, crescent(pk, (8, 4), ct["s"], .7) + R(chx + 50, 416, 54, 10, rib)
               + P("".join(f"M{chx + 56 + i * 6},419v6" for i in range(7)), stroke=ct["s"], sw=1, op=.7)) + tline([(chx + 54, 428), (chx + 98, 426)], 1.1, seam_c, "even"))
    o.append(mask_to([T["d"]], [opening], P(T["d"], "none", stroke=LINE, sw=4.4)))
    o.append(mask_to([T["d"]], [opening], P(T["d"], ct["b"]) + clip_to(T["d"], "".join(det)) + P(T["d"], "none", stroke=LINE, sw=2.1)))
    bl, _ = _band(el_, 11.5, ct, L, -1, step=8.5)
    br, _ = _band(er_, 11.5, ct, L, 1, step=8.5)
    o.append(clip_to(T["d"], bl + br))
    for t_ in (.5, .64, .78):
        i = t_ * (len(er_) - 1)
        p0 = lerp(er_[int(i)], er_[min(int(i) + 1, len(er_) - 1)], i - int(i))
        o.append(_button(p0[0] + 5.6, p0[1], 4.3, L))
    o.append(mask_to([T["d"]], [opening], rim_light([T["d"]], L, op=.9, up=.15, half=cx + 40 * L["rim_side"], occl=[S["d"], upper["d"], fore["d"]])))

    # ---- her right arm (viewer left): forearm wrapped over the sketchbook at her hip
    o.append(_sketchbook(-101, 474, 80, 112, 7, L))
    sh, el, wr = AL
    tn = vnorm(vsub(wr, el))
    lay = (P(S["d"], ct["b"], stroke=LINE, sw=2.1) + clip_to(S["d"], crescent(S["d"], (9, 2), ct["s"], .92)
           + fold_fan(vadd(el, (7, -6)), -90 - 55, 3, 26, 34, ct["o"], 2.2, seed=21, op=.7)
           + zfolds(S["axis"](1.45), S["axis"](1.95), 3, 15, ct["o"], 2.2, seed=40, op=.65)
           + _knit(ct, [[vadd(S["axis"](.2), (-6, 0)), vadd(S["axis"](.9), (-8, 0))], [vadd(S["axis"](1.1), (6, 0)), vadd(S["axis"](1.9), (5, 0))]]))
           + (rim_light([S["d"]], L, op=.9, up=.15) if L["rim_side"] < 0 else ""))
    o.append(_drop_shoulder(T, -1, _set_in(T, -1, lay)))
    ang = _ang(el, wr) - 4
    o.append(hand(wr[0], wr[1], "relaxed", -1, .8, ang, SKIN, sk=sk, L=L))
    cuff, cd = _paw_cuff(vsub(wr, vmul(tn, 9)), tn, 19.5, 16.5, 40, ct, L)
    o.append(cuff)
    # ---- her left arm (viewer right): raised, the mug held in a sweater paw
    sh, el, wr = AR
    lay = (P(upper["d"], ct["b"], stroke=LINE, sw=2.1) + clip_to(upper["d"], crescent(upper["d"], (9, 2), ct["s"], .92)
           + fold_fan(vadd(el, (-12, -16)), -100, 3, 30, 36, ct["o"], 2.4, seed=31, op=.7)
           + _knit(ct, [[vadd(upper["axis"](.2), (8, 0)), vadd(upper["axis"](.85), (10, 0))]]))
           + (rim_light([upper["d"]], L, op=.9, up=.15, occl=[fore["d"]]) if L["rim_side"] > 0 else ""))
    o.append(_drop_shoulder(T, 1, _set_in(T, 1, lay)))
    tn = vnorm(vsub(wr, el))
    o.append(P(fore["d"], ct["b"], stroke=LINE, sw=2.1) + clip_to(fore["d"], crescent(fore["d"], (6, 7), ct["s"], .92)
             + zfolds(lerp(el, wr, .35), lerp(el, wr, .95), 3, 17, ct["o"], 2.2, seed=44, op=.65)))
    if L["rim_side"] > 0:
        o.append(clip_to(f"M {el[0] - 8:.0f},-200 H 600 V 1200 H {el[0] - 8:.0f} Z", rim_light([fore["d"]], L, op=.9, up=.15)))
    ce = vadd(wr, vmul(tn, 24))                     # end of the cuff
    k0, k1 = vadd(ce, (-9, -22)), vadd(ce, (-13, 5))   # knuckle line on the mug's side
    o.append(_mug(k0[0] - 17.5, k0[1] + 8, 1.16, L))
    o.append(_paw_hand(k0, k1, (-1, -.05), (15, 17, 16, 13), sk, 7.4, back=vadd(ce, (4, -6))))
    cuff, cd = _paw_cuff(vsub(wr, vmul(tn, 4)), tn, 20, 17.5, 28, ct, L)
    o.append(cuff)
    return "".join(o)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965), 8 heads, soft contrapposto with the weight on the viewer-left leg."""
    X = _expr(expr, variant)
    L = norm_lit(lit, rim)
    J = contrapposto(heads=8, weight=-1, tilt=6.5, sw=72, hw=70, free_out=1.35)
    Hp = _head_parts(X, L, body=False, tilt=FIG_TILT)
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"]), _fig_lower(J, X, L, Hp["sk"]), _hf(J, Hp["nfront"]), _fig_upper(J, X, L, Hp["sk"]), _hf(J, Hp["face"])]
    if X.get("_crystal"):
        cb, cf = _crystal(L, "figure", chest=(J["pit"][0], J["pit"][1] + 66))
        o = [cb] + o + [cf]
    return "".join(o), .97
