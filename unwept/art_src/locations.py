"""Shared reusable backgrounds for chapters 2-40. Each function: loc_<name>(W, h, seed=1, **opts) -> svg.

Chapter artists add a location here the first time they draw one that later chapters will need again.
Never change an existing function's signature or look.
"""
from art import *  # noqa: F401,F403
from scenes import *  # noqa: F401,F403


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
