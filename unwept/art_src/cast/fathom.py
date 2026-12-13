"""Fathom: Jonah Reed's final form (Ch 38), human-sized.

His body is still night water holding stars: deep blue-black with gold and violet points of light inside it. A slow gold
ripple-halo sits behind his head. His own face (Jonah's, from wren.py) shows through, calm, with gold-violet eyes.
Jonah's hair becomes dark water with cold blue glints. Built on wren's Jonah face; wren.py itself is not edited.

head(variant="fathom", ...), figure(variant="fathom", ...). Frames as in ART_DIRECTION section 3. Figure scale 1.0.
"""
import math, random
from art import *
from cast.kit import *
import cast.wren as W

READY = True
VARIANTS = ["fathom"]

SKIN = "#efdccf"
IRIS = "#7a58c8"
GOLD, GOLD_HI = "#e8c060", "#fff0b8"
VIO = "#a673ff"
W_TOP, W_BASE, W_LOW, W_HI = "#101a48", "#080b22", "#05061a", "#3a4cc0"
HAIR, HAIR_HI = "#0b1030", "#5a6ee0"

PROFILE = dict(name="Fathom (Jonah Reed, final form)", palette=dict(skin=SKIN, water=W_BASE, gold=GOLD, violet=VIO, iris=IRIS),
               notes="Calm. Default: soft brow, a small closed-mouth smile, gold-violet eyes. Body is still night water with stars.")


def _expr(expr):
    given = expr or {}
    X = norm_expr(expr, brow="soft", mouth="tiny")
    if "glow" not in given:
        X["glow"] = "#e0b85a"
    X["_lid"] = .04 if "eyes" not in given or given.get("eyes") is None else 0.0
    return X


class _Patch:
    """Swap wren's Jonah palette for the head call (restored afterwards); wren.py is untouched on disk."""
    def __enter__(self):
        self.o = (W.JONAH_HAIR, W.JONAH_HAIR_HI, dict(W.CFG["earth"]))
        W.JONAH_HAIR, W.JONAH_HAIR_HI = HAIR, HAIR_HI
        W.CFG["earth"].update(skin=SKIN, iris=IRIS)

    def __exit__(self, *a):
        W.JONAH_HAIR, W.JONAH_HAIR_HI = self.o[0], self.o[1]
        W.CFG["earth"].clear()
        W.CFG["earth"].update(self.o[2])


# ------------------------------------------------------------------ water body
def _dots(pts, r0, r1, rnd):
    d = ""
    for x, y in pts:
        r = rnd.uniform(r0, r1)
        d += f"M{x:.1f},{y - r:.1f}a{r:.1f},{r:.1f} 0 1 0 .1 0z"
    return d


def _stars(box, n, seed):
    """Deterministic starfield for the box (x, y, w, h): gold and violet points, a few with cross sparkles."""
    x0, y0, w, h = box
    rnd = random.Random(seed)
    pts = [(x0 + rnd.uniform(0, w), y0 + rnd.uniform(0, h)) for _ in range(n)]
    gold, vio, big = pts[: n // 2], pts[n // 2: n * 9 // 10], pts[n * 9 // 10:]
    o = P(_dots(gold, .7, 1.7, rnd), GOLD, op=.9) + P(_dots(vio, .7, 1.6, rnd), "#c8a8ff", op=.85)
    for x, y in big:
        o += glow_dot(x, y, rnd.uniform(1.8, 2.8), GOLD if rnd.random() < .6 else VIO, .9)
        o += P(f"M{x - 6:.1f},{y:.1f}h12M{x:.1f},{y - 6:.1f}v12", stroke=GOLD_HI, sw=.7, op=.75)
    return o


def _ripples(box, n, seed, op=.3):
    x0, y0, w, h = box
    rnd = random.Random(seed)
    d = ""
    for _ in range(n):
        x, y, l = x0 + rnd.uniform(0, w * .8), y0 + rnd.uniform(0, h), rnd.uniform(w * .15, w * .4)
        d += f"M{x:.1f},{y:.1f}q{l / 4:.1f},-3 {l / 2:.1f},0t{l / 2:.1f},0"
    return P(d, stroke="#6a80ff", sw=.9, op=op)


def water(ds, L, box, nstar=50, seed=3, outline_w=2.0, rim=True):
    """Fill shape(s) ds with still night water: vertical gradient, a reflected sheen on the key side, ripples, stars."""
    if isinstance(ds, str):
        ds = [ds]
    o = []
    for d in ds:
        o.append(P(d, W_BASE))
    inner = vgrad_fill(" ".join(ds), box, [(0, W_TOP, 1), (.5, W_BASE, 1), (1, W_LOW, 1)])
    inner += "".join(crescent(d, (-12, -4), "#5a6cf0", .28) + crescent(d, (16, 4), "#02030c", .7) for d in ds)
    inner += _ripples(box, 14, seed + 1) + _stars(box, nstar, seed)
    o.append(clip_to(ds, inner))
    if rim:
        o.append(rim_light(ds, L, op=.9, up=.15))
    if outline_w:
        o += [P(d, stroke=LINE, sw=outline_w) for d in ds]
    return "".join(o)


# ------------------------------------------------------------------ halo
def _halo(cx=0, cy=-18, r=120):
    """Slow gold ripple-halo behind the head: concentric broken rings, widening and fainter, with drifting motes."""
    gid = uid("fh")
    o = [f"<defs>{rad(gid, [(0, GOLD_HI, .3), (.55, GOLD, .14), (1, GOLD, 0)])}</defs>", C(cx, cy, r * 1.5, f"url(#{gid})")]
    for i, (k, op, w) in enumerate(((.62, .9, 1.9), (.82, .7, 1.5), (1.0, .55, 1.2), (1.22, .38, 1.0), (1.46, .22, .8))):
        rr = r * k
        a0 = .5 + i * .9
        arcs = ""
        for j in range(3):
            s = a0 + j * 2.1
            e = s + 1.5 - i * .1
            arcs += f"M{cx + math.cos(s) * rr:.1f},{cy + math.sin(s) * rr:.1f}A{rr:.1f},{rr:.1f} 0 0 1 {cx + math.cos(e) * rr:.1f},{cy + math.sin(e) * rr:.1f}"
        o.append(C(cx, cy, rr, "none", stroke=GOLD, sw=w, op=op * .4) + P(arcs, stroke=GOLD_HI, sw=w * 1.3, op=op, flt="glow"))
    rnd = random.Random(8)
    for _ in range(10):
        a, rr = rnd.uniform(0, math.tau), r * rnd.uniform(.7, 1.5)
        o.append(glow_dot(cx + math.cos(a) * rr, cy + math.sin(a) * rr, rnd.uniform(1, 2), GOLD, .8))
    return "".join(o)


# ------------------------------------------------------------------ head
def _head_parts(X, L, body=True):
    with _Patch():
        H = W._head_parts("earth", X, L, body=False)
    sk, F = H["sk"], H["F"]
    nsvg, nd = neck(F, sk, L, F["neck"], 22, 116, scm=10)
    out = dict(back=_halo() + H["back"], sk=sk, F=F)
    out["nback"] = ""
    # throat: the neck is skin, but the water climbs it in a soft V, so the body clearly belongs to the water
    out["neck"] = clip_to(f"M-300,-300 L300,-300 L300,96 L42,98 L0,136 L-42,98 L-300,96 Z", nsvg)
    B = bust_base(F, sk, L, "m", skin=False)
    bd = B["body_d"]
    out["torso"] = ""
    if body:
        out["torso"] = _bust_water(bd, B, L, nd)
    out["nfront"] = ""
    out["face"] = H["face"]
    out["bd"], out["B"] = bd, B
    return out


def _bust_water(bd, B, L, nd):
    o = [outline(bd, 1.3), water(bd, L, (-175, 90, 350, 190), 70, 5, 0, rim=False)]
    # a few reflected rings spreading across the chest, like a pebble dropped in the water
    ring = "".join(E(0, 215, rx, rx * .26, "none", stroke="#8a9cff", sw=1, op=.34 - i * .06) for i, rx in enumerate((38, 66, 98, 134)))
    o.append(clip_to(bd, ring))
    # the collarbone line, drawn as a light seam
    o.append(clip_to(bd, tline([(-62, 112), (-26, 126), (0, 124), (26, 126), (62, 112)], 1.4, "#8a9cff", op=.55)))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(P(bd, stroke=LINE, sw=2.0))
    return "".join(o)


@svg_scope
def head(variant="fathom", expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0), chin ~72, hair top ~-110. body=True draws the water bust to y=270."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head_parts(X, L, body)
    if part == "back":
        return H["back"]
    front = (H["torso"] + H["neck"] if body else "") + H["face"]
    if body:
        front = H["torso"] + H["neck"] + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
def _hf(J, svg):
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _wisps(J, L):
    """thin ribbons of water drifting up off the shoulders and forearms, carrying a few stars."""
    o = []
    rnd = random.Random(12)
    for side in (-1, 1):
        sx, sy = J["sh"][side]
        for k in range(2):
            pts = [(sx + side * (6 + k * 8), sy - 6), (sx + side * (34 + k * 16), sy - 50 - k * 22), (sx + side * (22 + k * 26), sy - 110 - k * 30),
                   (sx + side * (46 + k * 20), sy - 170 - k * 34)]
            o.append(tline(pts, 7 - k * 1.5, W_HI, "tail", op=.5 - k * .1) + tline(pts[1:], 1.2, GOLD, "tail", op=.6))
            o.append(glow_dot(pts[-1][0], pts[-1][1], 1.6, GOLD, .8))
    return "".join(o)


@svg_scope
def figure(variant="fathom", expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): 7.5-head contrapposto. Bare body of still night water with stars inside, a long
    tapering sheet of water falling from the hips like a robe, gold-violet halo behind the head. Returns (svg, 1.0)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    J = contrapposto(heads=7.5, weight=-1, tilt=4, head_tilt=-2)
    Hp = _head_parts(X, L, body=False)
    box = (-200, 60, 400, 920)
    o = [_hf(J, Hp["back"])]
    # a faint pool of light on the ground
    o.append(E(0, 962, 190, 16, GOLD, op=.14, flt="blur14") + E(0, 962, 120, 9, "none", stroke=GOLD, sw=1.2, op=.4)
             + E(0, 962, 170, 14, "none", stroke=GOLD, sw=.8, op=.22) + E(0, 962, 220, 18, "none", stroke=GOLD, sw=.6, op=.12))
    legs = []
    for side in (-1, 1):
        A = leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=1.0)
        legs.append(A["d"])
    o.append(water(legs, L, box, 120, 21, 2.0))
    for side in (-1, 1):   # feet: bare, water-filled soles resting on the ground
        an = J["ankle"][side]
        fp = [(an[0] - 14, an[1] - 6), (an[0] + 14, an[1] - 6), (an[0] + 16 + side * 14, an[1] + 30), (an[0] + side * 22, an[1] + 36), (an[0] - 14, an[1] + 36)]
        d = spline(fp, closed=True, corners=(0, 1), tension=.7)
        o.append(water(d, L, (an[0] - 30, an[1] - 10, 60, 50), 8, 40 + side, 1.8))
    T = torso_shape(J, ease=0, k=.96, hem_y=J["crotch"][1] + J["H"] * .12, hem_flare=4)
    # the hem of the hip is a water sheet falling to the knee, hem rippling
    o.append(water(T["d"], L, box, 170, 22, 2.2))
    o.append(clip_to(T["d"], "".join(E(J["navel"][0], J["chest_y"] + 90 + i * 26, 40 + i * 14, 6 + i * 2, "none", stroke="#8a9cff", sw=1, op=.34 - i * .06) for i in range(4))))
    # a long open coat of water falls from the hips past the knees, hem scalloped like a ripple
    lt, rt = T["left"][-1], T["right"][-1]
    hy = J["knee"][1][1] + 70
    hem = [(rt[0] + 34, hy)] + [((rt[0] + 34) + (lt[0] - 34 - rt[0] - 34) * i / 6, hy + (14 if i % 2 else 0)) for i in range(1, 7)]
    coat = spline([(lt[0] + 4, lt[1] - 20), (rt[0] - 4, rt[1] - 20), (rt[0] + 8, rt[1] + 60)] + hem + [(lt[0] - 8, lt[1] + 60)], closed=True, corners=(0, 1), tension=.5)
    o.append(water(coat, L, box, 130, 33, 2.0))
    o.append(clip_to(coat, "".join(tline([(x, lt[1] + 10), (x + (x - J["navel"][0]) * .15, hy)], 1, "#7a8cff", "tail", op=.4) for x in range(int(lt[0]) + 14, int(rt[0]), 22))))
    # arms: relaxed, the viewer-right hand slightly open at the hip, the viewer-left lifted a little, palm open
    arms = [(-1, (-150, 395), (-118, 505)), (1, (150, 400), (136, 520))]
    for side, el, wr in arms:
        A = arm(J["sh"][side], el, wr, side, k=1.0)
        o.append(water(A["d"], L, box, 60, 60 + side, 1.9))
        ang = _ang(el, wr) + (-5 if side > 0 else 5)
        o.append(hand(wr[0], wr[1] + 2, "relaxed" if side > 0 else "open", side, .96, ang, W_BASE, sk=skin_tones(W_BASE, L), L=L))
    o.append(_wisps(J, L))
    o.append(_hf(J, Hp["neck"]) + _hf(J, Hp["face"]))
    return "".join(o), 1.0
