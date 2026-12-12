"""Shared reusable backgrounds for chapters 2-40. Each function: loc_<name>(W, h, seed=1, **opts) -> svg.

Chapter artists add a location here the first time they draw one that later chapters will need again.
Never change an existing function's signature or look.
"""
from art import *  # noqa: F401,F403
from scenes import *  # noqa: F401,F403
import math


def loc_spill(W, h, seed=1, horizon=.62):
    """The Spill outside the Pale: drowned ruins, violet mist, black silt ground."""
    return drowned_ruins(W, h, horizon=horizon, seed=seed) + silt_ground(W, h, h * (horizon + .12), seed=seed)


def loc_black_water(W, h, seed=1, horizon=.5):
    """Flooded black water under a violet sky: a still surface with faint ripples and a dim reflection."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#0a0d1c"), (.5, "#14183a"), (1, "#05060f")])]
    out.append(rglow(W * .5, hy * .6, W * .5, "#5a6aff", .16))
    out.append(R(0, hy, W, h - hy, "#05060c"))
    for _ in range(18):
        x, y = rnd.uniform(0, W), rnd.uniform(hy + 8, h)
        out.append(E(x, y, rnd.uniform(18, 60), rnd.uniform(2, 4), "none", stroke="#4a5ab8", sw=1.2, op=round(rnd.uniform(.2, .5), 2)))
    return "".join(out)


def loc_pale(W, h, seed=1, horizon=.7):
    """The Pale: the vast luminous wall that rises straight up out of the ground. Violet-white curtain of light with flowing vertical streaks."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#0a0616"), (.6, "#1a0e30"), (1, "#060410")])]
    out.append(R(0, 0, W, hy, "#c9b8ff", op=.10))
    out.append(R(W * .18, 0, W * .64, hy, "#e8e0ff", op=.22, flt="blur14"))
    out.append(R(W * .3, 0, W * .4, hy, "#f4f0ff", op=.22, flt="blur6"))
    for _ in range(26):
        x = rnd.uniform(W * .16, W * .84)
        top = rnd.uniform(0, hy * .3)
        out.append(P(f"M {x:.1f} {top:.1f} Q {x + rnd.uniform(-14, 14):.1f} {hy * .5:.1f} {x + rnd.uniform(-8, 8):.1f} {hy:.1f}",
                     stroke="#ffffff", sw=rnd.uniform(1, 3), op=round(rnd.uniform(.25, .6), 2)))
    out.append(rglow(W * .5, hy * .8, W * .45, "#d8ccff", .30))
    out.append(R(0, hy, W, h - hy, "#120a1e"))
    out.append(R(0, hy - 6, W, 14, "#2a1c40", op=.6, flt="blur6"))
    return "".join(out)


def loc_fields(W, h, seed=1, horizon=.6):
    """Farmland and fungus beds outside the wall: gray-green grass, low domed fungus beds, fence lines, a dim sky."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#2a2a4a"), (.45, "#6a5a7a"), (.8, "#c09a8a"), (1, "#6a5a5a")])]
    out.append(rglow(W * .7, hy * .8, W * .35, "#ffd8a8", .25))
    out.append(R(0, hy, W, h - hy, "#4a5a48"))
    for i in range(9):
        y = hy + 18 + i * (h - hy) / 9
        out.append(R(0, y, W, 3, "#3a4a3e", op=.7))
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(hy + 20, h)
        out.append(P(f"M {x:.1f} {y:.1f} q 4 -14 -2 -24 M {x:.1f} {y:.1f} q -5 -12 4 -20", stroke="#8aa088", sw=1.6, op=.55))
    for _ in range(10):
        x, y = rnd.uniform(0, W), rnd.uniform(hy + 30, h - 10)
        rx = rnd.uniform(18, 34)
        out.append(E(x, y, rx, rx * .55, "#8a7aa0", op=.7))
        out.append(E(x - 4, y - 4, rx * .5, rx * .25, "#c8b8d8", op=.35))
    for x in range(0, W + 60, 60):
        out.append(R(x, hy - 26, 5, 34, "#2a2028"))
    out.append(P(f"M 0 {hy - 14} L {W} {hy - 22}", stroke="#2a2028", sw=3))
    return "".join(out)


def loc_lanthorn(W, h, seed=1, horizon=.62):
    """Lanthorn, the crater city: rings of lantern-lit rooftops and bell towers, with the white-gold spire of the Wick rising at the centre."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#fbf4e6"), (.45, "#f3dcc0"), (.8, "#c8a0a0"), (1, "#5a4a60")])]
    out.append(rglow(W * .5, hy * .6, W * .5, "#ffffff", .5))
    cx = W * .5
    out.append(rglow(cx, hy * .25, 230, "#fff8dc", .6))
    for ring, (rw, ry, n) in enumerate(((W * .48, hy * .22, 34), (W * .66, hy * .34, 44))):
        for i in range(n):
            a = rnd.uniform(math.pi * .02, math.pi * .98)
            x = cx + math.cos(a) * rw * rnd.uniform(.92, 1.0)
            y = hy + math.sin(a) * ry * .25 + ring * 26
            bw, bh = rnd.uniform(18, 34), rnd.uniform(14, 30)
            out.append(R(x - bw / 2, y - bh, bw, bh + 40, "#6a4e5a" if ring else "#7a5a64", op=.85))
            out.append(P(f"M {x - bw / 2 - 2:.1f} {y - bh:.1f} L {x:.1f} {y - bh - 12:.1f} L {x + bw / 2 + 2:.1f} {y - bh:.1f} Z", "#4a3440", op=.9))
            if rnd.random() < .7:
                out.append(C(x + rnd.uniform(-5, 5), y - bh * .4, 2.4, "#ffd98a", op=.9, flt="glow"))
    for x in (cx - W * .3, cx + W * .32):
        out.append(R(x - 10, hy - 90, 20, 170, "#8a6a74"))
        out.append(P(f"M {x - 14:.1f} {hy - 90} L {x:.1f} {hy - 140} L {x + 14:.1f} {hy - 90} Z", "#4a3440"))
    out.append(P(f"M {cx - 26} {hy + 20} L {cx - 8} {hy - 300} L {cx} {hy - 340} L {cx + 8} {hy - 300} L {cx + 26} {hy + 20} Z",
                 "#fff8e6", op=.95, flt="glow2"))
    out.append(E(cx, hy - 300, 34, 36, "#fff4c0", op=.85, flt="blur14"))
    out.append(R(0, hy + 40, W, h - hy - 40, "#4a3a48"))
    return "".join(out)


def loc_underpass_bridge(W, h, seed=1, gap=True, deck=.52):
    """A broken stone bridge over a flooded underpass in the Spill: dark arch deck across the frame (with a gap in the middle when gap=True), black water below, violet mist."""
    from random import Random
    rnd = Random(seed)
    dy = h * deck
    out = [drowned_ruins(W, h, horizon=deck - .1, seed=seed, detail=.5)]
    out.append(R(0, dy + 40, W, h - dy - 40, "#05040a"))
    for _ in range(14):
        out.append(R(rnd.uniform(0, W), rnd.uniform(dy + 80, h), rnd.uniform(30, 120), 2, "#6a4a9a", op=.3))
    segs = [(-20, 300), (500, W + 20)] if gap else [(-20, W + 20)]
    for a, b in segs:
        out.append(R(a, dy, b - a, 36, "#1c1626", stroke="#3a2c52", sw=2))
        out.append(R(a, dy - 6, b - a, 8, "#2e2540"))
        for x in range(int(a) + 20, int(b), 70):
            out.append(P(f"M {x} {dy + 36} l 0 {h * .3}", stroke="#120c1c", sw=26))
    if gap:
        out.append(P(f"M 300 {dy} l -14 18 l 10 18 M 500 {dy} l 14 20 l -8 16", stroke="#8a5cff", sw=2.4, op=.8, flt="glow"))
    out.append(mist(-100, dy + 50, W + 200, 140, n=6, color="#6a4a9a", op=.3, seed=seed))
    return "".join(out)
