"""Shared reusable backgrounds for chapters 2-40. Each function: loc_<name>(W, h, seed=1, **opts) -> svg.

Chapter artists add a location here the first time they draw one that later chapters will need again.
Never change an existing function's signature or look.
"""
from art import *  # noqa: F401,F403
from scenes import *  # noqa: F401,F403


def loc_spill(W, h, seed=1, horizon=.62):
    """The Spill outside the Pale: drowned ruins, violet mist, black silt ground."""
    return drowned_ruins(W, h, horizon=horizon, seed=seed) + silt_ground(W, h, h * (horizon + .12), seed=seed)
