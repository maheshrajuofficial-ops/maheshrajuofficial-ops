"""Shared reusable backgrounds for chapters 2-40. Each function: loc_<name>(W, h, seed=1, **opts) -> svg.

Chapter artists add a location here the first time they draw one that later chapters will need again.
Never change an existing function's signature or look.
"""
from art import *  # noqa: F401,F403
from scenes import *  # noqa: F401,F403
import math
from beasts import human_silhouette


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


def loc_barracks(W, h, seed=1, door=True):
    """Fringe barracks interrogation room: bare stone walls, a plank floor, one hanging lantern, a dark doorway on the right."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#1a1522"), (.6, "#2a2030"), (1, "#0e0a14")])]
    fy = h * .72
    for r in range(int(fy // 46) + 1):
        y = r * 46
        out.append(R(0, y, W, 2, "#0a0710", op=.7))
        for bx in range(((r % 2) * 55), W, 110):
            out.append(R(bx, y, 2, 46, "#0a0710", op=.55))
    for _ in range(14):
        out.append(R(rnd.uniform(0, W), rnd.uniform(0, fy), rnd.uniform(20, 60), rnd.uniform(10, 26), "#120d1a", op=.5))
    out.append(R(0, fy, W, h - fy, "#2a1c14"))
    for i in range(8):
        out.append(R(0, fy + 10 + i * (h - fy) / 8, W, 2, "#120a06", op=.7))
    if door:
        out.append(R(580, fy - 330, 190, 330, "#06040a", stroke="#3a2c40", sw=6))
        out.append(rglow(675, fy - 160, 150, "#9ac8a0", .12))
    lx, ly = 250, 70
    out.append(P(f"M {lx} 0 L {lx} {ly}", stroke="#0a0710", sw=3))
    out.append(rglow(lx, ly + 20, 330, "#ffc060", .5))
    out.append(R(lx - 16, ly, 32, 36, "#2a2018", stroke="#0a0710", sw=2) + R(lx - 10, ly + 6, 20, 24, "#ffd98a", flt="glow"))
    out.append(R(0, 0, W, h, "#000", op=.18))
    return "".join(out)


def loc_lanthorn_street(W, h, seed=1, horizon=.6):
    """A Lanthorn street at dusk: tall timber-and-plaster houses on both sides, hanging paper lanterns, cobbles, the Wick glowing white-gold in the sky."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#4a4060"), (.5, "#c89a8a"), (1, "#3a2a34")])]
    out.append(rglow(W * .5, hy * .5, 300, "#fff0c0", .5))
    out.append(P(f"M {W * .46} {hy} L {W * .48} 0 L {W * .52} 0 L {W * .54} {hy} Z", "#fff8e0", op=.7, flt="blur6"))
    for side in (-1, 1):
        for i in range(4):
            x0 = W * .5 + side * (130 + i * 100)
            top = hy - 260 + i * 38 + rnd.uniform(-20, 20)
            bw = 100
            xa = x0 if side > 0 else x0 - bw
            out.append(R(xa, top, bw, hy - top + 30, ["#5a4658", "#4a3a4c", "#6a5060", "#3a2e40"][i]))
            out.append(P(f"M {xa - 6} {top} L {xa + bw / 2} {top - 40} L {xa + bw + 6} {top} Z", "#2a2030"))
            for wy in (top + 30, top + 90):
                out.append(R(xa + 20, wy, 18, 26, "#ffd98a", op=.85, flt="glow"))
                out.append(R(xa + 60, wy, 18, 26, "#ffd98a", op=.5))
    for x in range(40, W, 90):
        out.append(P(f"M {x} 20 Q {x + 45} 44 {x + 90} 20", stroke="#2a1c20", sw=2))
        out.append(C(x + 45, 40, 9, "#ffcf7a", flt="glow"))
    out.append(R(0, hy, W, h - hy, "#4a3a48"))
    for i in range(10):
        y = hy + 6 + (i * i) * (h - hy) / 110
        out.append(R(0, y, W, 2, "#2a1c2a", op=.6))
    return "".join(out)


# ------------------------------------------------------------------ Lanternhall (chapter 5)
def _wick_far(W, hy, x=None, op=.8):
    x = W * .5 if x is None else x
    return (rglow(x, hy * .55, 260, "#fff0c0", .45 * op) +
            P(f"M {x - 16} {hy} L {x - 8} 0 L {x + 8} 0 L {x + 16} {hy} Z", "#fff8e0", op=.55 * op, flt="blur6"))


def _lantern_brass(x, y, s=1, glow=True):
    g = (R(-7, -10, 14, 10, "#b8863a") + R(-12, 0, 24, 36, "#ffd98a", op=.9, stroke="#b8863a", sw=3) +
         R(-14, 36, 28, 6, "#b8863a") + P("M -12 0 L 12 36 M 12 0 L -12 36", stroke="#b8863a", sw=1.2, op=.6))
    if glow:
        g = C(0, 18, 38, "#ffc860", op=.35, flt="blur14") + g
    return G(g, x, y, s)


def loc_kindle_gate(W, h, seed=1, horizon=.74):
    """Dawn at the Kindle Ward gate: a tall black-stone arch hung with brass lanterns in the foreground, cobbled approach, the pale Wick glowing in the morning haze behind."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#4a3a5a"), (.45, "#c8908a"), (.8, "#f0c8a0"), (1, "#5a4048")])]
    out.append(_wick_far(W, hy, W * .5))
    for i in range(7):  # far rooftops in haze
        x = i * 130 - 20
        out.append(R(x, hy - rnd.uniform(40, 110), 110, 200, "#8a6a7a", op=.5))
        out.append(P(f"M {x - 6} {hy - 80} L {x + 55} {hy - 120} L {x + 116} {hy - 80} Z", "#7a5a6a", op=.45))
    out.append(mist(-100, hy - 90, W + 200, 160, n=7, color="#f0d0c0", op=.35, seed=seed))
    out.append(R(0, hy, W, h - hy, "#5a4650"))
    for i in range(9):
        y = hy + 4 + i * i * (h - hy) / 90
        out.append(R(0, y, W, 2, "#2a1c26", op=.6))
    # the arch, big and dark
    ax0, ax1 = 70, W - 70
    top = h * .06
    pil = 110
    out.append(R(ax0, top, pil, hy + 20 - top, "#14101c", stroke="#2c2438", sw=3))
    out.append(R(ax1 - pil, top, pil, hy + 20 - top, "#14101c", stroke="#2c2438", sw=3))
    out.append(P(f"M {ax0} {top + 190} Q {W / 2} {top - 150} {ax1} {top + 190} L {ax1} {top - 10} L {ax0} {top - 10} Z", "#14101c", stroke="#2c2438", sw=3))
    out.append(P(f"M {ax0 + pil} {top + 210} Q {W / 2} {top - 60} {ax1 - pil} {top + 210}", stroke="#3a2e4a", sw=5))
    for yy in range(int(top + 20), int(hy), 46):
        out.append(R(ax0, yy, pil, 2, "#0a0810", op=.7) + R(ax1 - pil, yy, pil, 2, "#0a0810", op=.7))
    for lx in (ax0 + 20, ax0 + pil - 20, ax1 - 20, ax1 - pil + 20):
        out.append(P(f"M {lx} {top + 160} L {lx} {top + 220}", stroke="#b8863a", sw=2))
        out.append(_lantern_brass(lx, top + 220, 1.3))
    for i, lx in enumerate((W * .3, W * .5, W * .7)):
        ly = top + 100 - abs(i - 1) * -30
        out.append(_lantern_brass(lx, ly + 60, 1.1))
    out.append(R(0, 0, W, h, "#000", op=.08))
    return "".join(out)


def loc_lanternhall(W, h, seed=1):
    """Establishing view of LANTERNHALL: black-basalt academy with brass-domed towers and lantern-lined bridges spanning a canyon in the Kindle Ward, silver-lantern banners, the Wick in the haze."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#3a3050"), (.3, "#a8788a"), (.55, "#e8c8a0"), (1, "#2a2030")])]
    out.append(_wick_far(W, h * .5, W * .5, .9))
    # canyon walls
    out.append(P(f"M 0 {h * .3} L 120 {h * .36} L 150 {h * .62} L 90 {h} L 0 {h} Z", "#120e1a", stroke="#2a2236", sw=3))
    out.append(P(f"M {W} {h * .26} L {W - 130} {h * .34} L {W - 170} {h * .6} L {W - 100} {h} L {W} {h} Z", "#120e1a", stroke="#2a2236", sw=3))
    # far canyon floor haze
    out.append(R(0, h * .72, W, h * .28, "#1a1424"))
    # main building
    bx0, bx1, by = 170, W - 170, h * .66
    out.append(R(bx0, by - 150, bx1 - bx0, 150 + (h * .3), "#16121e", stroke="#2c2438", sw=3))
    for i in range(7):
        out.append(R(bx0 + 20 + i * 62, by - 120, 24, 70, "#ffd98a", op=.75 if i % 2 else .4, flt="glow"))
        out.append(P(f"M {bx0 + 20 + i * 62} {by - 120} Q {bx0 + 32 + i * 62} {by - 142} {bx0 + 44 + i * 62} {by - 120}", "#16121e"))
    # towers with brass domes
    for tx, tw, th in ((bx0 - 30, 90, 330), (bx1 - 60, 90, 330), (W * .5 - 55, 110, 420), (bx0 + 130, 70, 250), (bx1 - 200, 70, 250)):
        tt = by - th
        out.append(R(tx, tt, tw, th + 40, "#1a1624", stroke="#2c2438", sw=3))
        out.append(P(f"M {tx - 8} {tt} Q {tx + tw / 2} {tt - tw * .95} {tx + tw + 8} {tt} Z", "#9a6e2c", stroke="#3a2610", sw=3))
        out.append(P(f"M {tx + tw * .25} {tt - 4} Q {tx + tw * .4} {tt - tw * .6} {tx + tw * .5} {tt - tw * .85}", stroke="#ffd98a", sw=3, op=.6))
        out.append(P(f"M {tx + tw / 2} {tt - tw * .9} L {tx + tw / 2} {tt - tw * 1.15}", stroke="#c89a4a", sw=3))
        for k in range(3):
            out.append(R(tx + tw / 2 - 6, tt + 36 + k * 80, 12, 34, "#ffd98a", op=.8, flt="glow"))
    # bridges with lanterns
    for by2, x0, x1 in ((h * .52, 0, 200), (h * .56, W - 200, W), (h * .8, 0, W)):
        out.append(R(x0, by2, x1 - x0, 14, "#0e0a14", stroke="#2c2438", sw=2))
        for x in range(int(x0) + 12, int(x1), 56):
            out.append(R(x, by2 - 16, 3, 16, "#0e0a14") + C(x + 1, by2 - 22, 5, "#ffcf7a", flt="glow"))
    # banners
    for bx in (bx0 + 70, bx1 - 90, W * .5 - 70, W * .5 + 70):
        out.append(P(f"M {bx - 14} {by - 96} L {bx + 14} {by - 96} L {bx + 14} {by - 20} L {bx} {by - 32} L {bx - 14} {by - 20} Z", "#1c2438", stroke="#9aa8c0", sw=1.5))
        out.append(P(f"M {bx} {by - 84} l 0 -4 M {bx - 5} {by - 76} l 10 0 l -2 14 l -6 0 Z", stroke="#d8e0f0", sw=1.4))
    out.append(R(0, by + 80, W, h - by - 80, "#0c0812", op=.9))
    out.append(mist(-100, h * .78, W + 200, 200, n=9, color="#8a6a88", op=.4, seed=seed))
    out.append(mist(-100, h * .45, W + 200, 150, n=6, color="#f0d0c0", op=.22, seed=seed + 1))
    return "".join(out)


def loc_academy_bridge(W, h, seed=1, hy=.55):
    """A lantern-lined stone bridge at Lanternhall seen in perspective, towers and the Wick in the dusk haze ahead."""
    from random import Random
    rnd = Random(seed)
    y0 = h * hy
    out = [vgrad(W, h, [(0, "#3a3050"), (.5, "#c89090"), (1, "#2a2030")])]
    out.append(_wick_far(W, y0, W * .62, .8))
    for tx, tw, th in ((120, 80, 200), (260, 60, 150), (480, 90, 230), (640, 70, 170)):
        out.append(R(tx, y0 - th, tw, th, "#241c30", op=.85))
        out.append(P(f"M {tx - 6} {y0 - th} Q {tx + tw / 2} {y0 - th - tw} {tx + tw + 6} {y0 - th} Z", "#6a4a3a", op=.85))
    out.append(R(0, y0, W, h - y0, "#120e1a"))
    out.append(P(f"M {W * .44} {y0} L {W * .56} {y0} L {W * .98} {h} L {W * .02} {h} Z", "#3a3040"))
    for i in range(10):
        t = (i / 10) ** 1.8
        yy = y0 + t * (h - y0)
        out.append(R(W * (.44 - .42 * t), yy, W * (.12 + .84 * t), 2, "#1a1420", op=.7))
    for side in (-1, 1):
        for i in range(6):
            t = (i / 6) ** 1.7 + .02
            yy = y0 + t * (h - y0)
            xx = W * .5 + side * W * (.06 + .44 * t)
            sc = .3 + 1.7 * t
            out.append(R(xx - 3 * sc, yy - 70 * sc, 6 * sc, 70 * sc, "#0e0a14"))
            out.append(C(xx, yy - 76 * sc, 9 * sc, "#ffcf7a", flt="glow") + C(xx, yy - 76 * sc, 24 * sc, "#ffcf7a", op=.18, flt="blur6"))
    out.append(mist(-100, y0 - 30, W + 200, 120, n=6, color="#d8b0b0", op=.3, seed=seed))
    return "".join(out)


def loc_great_hall(W, h, seed=1, hy=.74):
    """The GREAT HALL of Lanternhall: vaulted black ceiling ribs, stained-glass lanterns hanging on chains, a stone floor with a white-gold glow at the far end."""
    from random import Random
    rnd = Random(seed)
    y0 = h * hy
    out = [vgrad(W, h, [(0, "#0c0a14"), (.5, "#1c1828"), (1, "#2a2434")])]
    out.append(rglow(W * .5, y0 * .6, 360, "#fff0d0", .22))
    for i in range(-5, 6):
        out.append(P(f"M {W / 2 + i * 150} {y0 + 20} Q {W / 2 + i * 70} {-60} {W / 2} {-120}", stroke="#2c2438", sw=14))
    for i in range(5):
        yy = y0 - 30 - i * y0 * .17
        out.append(P(f"M 0 {yy} Q {W / 2} {yy - 70 - i * 6} {W} {yy}", stroke="#1a1626", sw=10))
    for side in (-1, 1):
        for i in range(3):
            x = W * .5 + side * (200 + i * 80)
            out.append(R(x - 14 + (0), y0 * .15, 28, y0 * .85, "#14101c", stroke="#2c2438", sw=2))
    cols = ["#ffd56b", "#ff7a6a", "#6ab8ff", "#b48cff", "#7affc0"]
    for i in range(8):
        x = 70 + i * 94 + rnd.uniform(-10, 10)
        ln = rnd.uniform(60, 190)
        c = cols[i % 5]
        out.append(P(f"M {x} 0 L {x} {ln}", stroke="#0a0810", sw=2))
        out.append(P(f"M {x - 18} {ln} L {x + 18} {ln} L {x + 12} {ln + 46} L {x - 12} {ln + 46} Z", c, stroke="#0a0810", sw=2, op=.8))
        out.append(C(x, ln + 22, 40, c, op=.22, flt="blur14"))
    out.append(R(0, y0, W, h - y0, "#2a2430"))
    for i in range(8):
        yy = y0 + i * i * (h - y0) / 56
        out.append(R(0, yy, W, 2, "#0e0a14", op=.6))
    out.append(R(0, y0, W, 8, "#fff0d0", op=.12, flt="blur6"))
    return "".join(out)


def loc_dorm(W, h, seed=1, night=False):
    """Kindle Wing dorm: a narrow stone room with two plain beds, a window in the back wall (night=True: the Wick glows over the city outside)."""
    from random import Random
    rnd = Random(seed)
    fy = h * .72
    wall = "#2a2230" if not night else "#10101c"
    out = [vgrad(W, h, [(0, wall), (1, "#14101a")])]
    for r in range(int(fy // 50) + 1):
        out.append(R(0, r * 50, W, 2, "#0a0710", op=.6))
        for bx in range((r % 2) * 60, W, 120):
            out.append(R(bx, r * 50, 2, 50, "#0a0710", op=.45))
    # window
    wx, wy, ww, wh = W * .5 - 90, h * .08, 180, h * .5
    sky = vgrad(ww, wh, [(0, "#0a1024"), (1, "#3a2a50")] if night else [(0, "#6a4a5a"), (1, "#e0b090")])
    out.append(R(wx - 10, wy - 10, ww + 20, wh + 20, "#0c0810", stroke="#3a2c40", sw=3))
    out.append(G(sky, wx, wy))
    out.append(P(f"M {wx + ww * .5 - 6} {wy + wh} L {wx + ww * .5 - 3} {wy} L {wx + ww * .5 + 3} {wy} L {wx + ww * .5 + 6} {wy + wh} Z", "#fff8e0", op=.75, flt="blur6"))
    out.append(rglow(wx + ww / 2, wy + wh * .5, 200, "#fff0c0", .35))
    out.append(R(wx + ww / 2 - 3, wy, 6, wh, "#0c0810") + R(wx, wy + wh * .5 - 3, ww, 6, "#0c0810"))
    out.append(R(0, fy, W, h - fy, "#2a1c14"))
    for i in range(7):
        out.append(R(0, fy + 8 + i * (h - fy) / 7, W, 2, "#120a06", op=.7))
    for bx in (30, W - 250):
        out.append(R(bx, fy - 90, 220, 70, "#3a3048", rx=6, stroke="#0a0710", sw=3))
        out.append(R(bx, fy - 100, 220, 26, "#6a5a78", rx=8, stroke="#0a0710", sw=3))
        out.append(R(bx, fy - 20, 10, 60, "#1a1218") + R(bx + 210, fy - 20, 10, 60, "#1a1218"))
    out.append(R(0, 0, W, h, "#000", op=.18 if night else .08))
    return "".join(out)


def loc_exam_hall(W, h, seed=1):
    """Entrance exam hall: tall arched windows with cold gold light, rows of wooden desks receding in perspective."""
    from random import Random
    y0 = h * .42
    out = [vgrad(W, h, [(0, "#1a1408"), (.4, "#3a2c14"), (1, "#14100a")])]
    for i in range(5):
        x = 40 + i * 160
        out.append(P(f"M {x} {y0 + 10} L {x} {y0 - 120} Q {x + 55} {y0 - 220} {x + 110} {y0 - 120} L {x + 110} {y0 + 10} Z", "#ffe6a8", op=.55, stroke="#0c0804", sw=5))
        out.append(P(f"M {x + 55} {y0 + 10} L {x + 55} {y0 - 190} M {x} {y0 - 70} L {x + 110} {y0 - 70}", stroke="#0c0804", sw=3))
        out.append(P(f"M {x + 20} {y0 + 10} L {x - 60} {h} L {x + 150} {h} L {x + 100} {y0 + 10} Z", "#ffe6a8", op=.06))
    out.append(R(0, y0, W, h - y0, "#2a2012"))
    for r in range(6):
        t = (r + 1) / 6
        yy = y0 + 30 + t * t * (h - y0 - 40)
        sc = .3 + t * 1.5
        for c in range(-4, 5):
            x = W / 2 + c * 112 * sc
            out.append(R(x - 36 * sc, yy - 22 * sc, 72 * sc, 22 * sc, "#4a3820", stroke="#0c0804", sw=1.5))
            out.append(R(x - 34 * sc, yy, 4 * sc, 26 * sc, "#1a1208") + R(x + 30 * sc, yy, 4 * sc, 26 * sc, "#1a1208"))
            out.append(R(x - 24 * sc, yy - 20 * sc, 30 * sc, 16 * sc, "#e8dcc0", op=.8))
    out.append(R(0, 0, W, h, "#000", op=.1))
    return "".join(out)


def loc_corridor(W, h, seed=1, hy=.55):
    """A Lanternhall stone corridor in perspective: arched ceiling, pillars on both sides, brass lanterns, a bright window at the far end."""
    y0 = h * hy
    out = [vgrad(W, h, [(0, "#14101c"), (.5, "#2a2234"), (1, "#1a1420")])]
    out.append(R(W * .38, y0 - 150, W * .24, 200, "#ffe0b0", op=.6, flt="blur6") + rglow(W / 2, y0 - 60, 220, "#ffe0b0", .4))
    out.append(P(f"M 0 0 L {W * .38} {y0 - 150} L {W * .38} {y0 + 50} L 0 {h} Z", "#241c2e"))
    out.append(P(f"M {W} 0 L {W * .62} {y0 - 150} L {W * .62} {y0 + 50} L {W} {h} Z", "#241c2e"))
    out.append(P(f"M 0 {h} L {W * .38} {y0 + 50} L {W * .62} {y0 + 50} L {W} {h} Z", "#3a3040"))
    for i in range(6):
        t = (i / 6) ** 1.6
        for side in (-1, 1):
            x = W * .5 + side * (W * .12 + W * .5 * (1 - t) ** 1.0 * (1 - t) * 0 + (W * .38) * (1 - t))
            x = W * .5 + side * (W * .12 + W * .5 * (1 - t))
            pw = 18 + 60 * (1 - t)
            top = y0 - 150 * (.2 + .8 * (1 - t)) - (1 - t) * 60
            out.append(R(x - pw / 2, top, pw, (y0 + 50 + (h - y0 - 50) * (1 - t) * .8) - top, "#120e1a", stroke="#2c2438", sw=2))
            out.append(_lantern_brass(x - side * pw * .9, top + 90 * (1 - t) + 30, .5 + (1 - t) * 1.2))
    for i in range(8):
        t = i / 8
        out.append(R(W * (.38 - .38 * t), y0 + 50 + (h - y0 - 50) * t * t, W * (.24 + .76 * t), 2, "#14101c", op=.6))
    return "".join(out)


def loc_atrium(W, h, seed=1):
    """Lanternhall atrium: tall pale-stone columns, a great chandelier of lanterns, a polished floor and a slate results board on the right wall."""
    y0 = h * .7
    out = [vgrad(W, h, [(0, "#1c1828"), (.6, "#3a3244"), (1, "#241e2c")])]
    out.append(rglow(W / 2, h * .1, 360, "#ffe0b0", .3))
    for x in (60, 230, 570, 740):
        out.append(R(x - 30, 0, 60, y0 + 10, "#3a3446", stroke="#14101c", sw=3) + R(x - 36, y0 - 20, 72, 30, "#2a2434", stroke="#14101c", sw=2))
        out.append(R(x - 20, 0, 6, y0, "#fff", op=.07))
    out.append(P(f"M 400 0 L 400 90 M 300 100 Q 400 150 500 100", stroke="#0a0810", sw=3))
    for i in range(7):
        x = 300 + i * 33
        out.append(_lantern_brass(x, 98 + abs(3 - i) * -6 + 20 + abs(3 - i) * 8, .8))
    out.append(R(0, y0, W, h - y0, "#2a2430"))
    for i in range(7):
        out.append(R(0, y0 + i * i * (h - y0) / 50, W, 2, "#0e0a14", op=.6))
    out.append(E(400, y0 + 60, 360, 30, "#ffe0b0", op=.08, flt="blur14"))
    return "".join(out)


def loc_crown_chamber(W, h, seed=1):
    """A high chamber in the Crown: white marble walls and columns, gold Tally sigils inlaid in the floor, dim cold light from tall slits."""
    y0 = h * .66
    out = [vgrad(W, h, [(0, "#8a8a9a"), (.6, "#b8b8c4"), (1, "#6a6a78")])]
    for x in (80, 240, 560, 720):
        out.append(R(x - 34, 0, 68, y0 + 6, "#d8d8e0", stroke="#8a8a98", sw=2) + R(x - 34, 0, 14, y0, "#8a8a9a", op=.5) + R(x + 18, 0, 16, y0, "#fff", op=.25))
        out.append(R(x - 42, y0 - 24, 84, 30, "#c0c0cc", stroke="#8a8a98", sw=2))
    out.append(R(330, 40, 140, y0 - 100, "#fff8e8", op=.55, flt="blur6") + P(f"M 330 {y0 - 60} L 330 90 Q 400 10 470 90 L 470 {y0 - 60} Z", "#e8e8f4", op=.4))
    out.append(R(0, y0, W, h - y0, "#a8a8b8"))
    for i in range(8):
        out.append(R(0, y0 + i * i * (h - y0) / 56, W, 2, "#6a6a78", op=.5))
    for k, (x, y, r) in enumerate(((400, y0 + (h - y0) * .55, 120), (150, y0 + (h - y0) * .3, 50), (650, y0 + (h - y0) * .3, 50))):
        out.append(E(x, y, r * 1.5, r * .4, "none", stroke="#d8a830", sw=4, op=.85))
        out.append(E(x, y, r, r * .27, "none", stroke="#d8a830", sw=3, op=.85))
        for j in range(8):
            a = j * math.tau / 8
            out.append(P(f"M {x + math.cos(a) * r * .2:.1f} {y + math.sin(a) * r * .06:.1f} L {x + math.cos(a) * r * 1.5:.1f} {y + math.sin(a) * r * .4:.1f}", stroke="#d8a830", sw=2.5, op=.7))
    out.append(R(0, 0, W, h, "#10101c", op=.42))
    out.append(vignette(W, h, .5))
    return "".join(out)


def loc_dining_hall(W, h, seed=1, hy=.5, students=True):
    """The Lanternhall DINING HALL at lunch: vaulted great hall behind long wooden tables in perspective, with students in coloured coats seated along them and trays on the boards."""
    from random import Random
    from beasts import human_silhouette
    from chapter_kit import repeat, reuse
    rnd = Random(seed)
    out = [loc_great_hall(W, h, seed, hy=hy)]
    y0 = h * hy
    out.append(R(0, y0, W, h - y0, "#2a1c1c", op=.55))
    rows = [(.12, .5), (.38, .72), (.7, 1.0)]
    for r, (t, sc) in enumerate(rows):
        ty = y0 + (h - y0) * t + 14
        th = 28 + 42 * sc
        if students:
            cols = ["#2a2e4a", "#4a1c24", "#3a3014", "#1c3a34", "#3a2a4a"]
            sil = [reuse('sil', (c,), lambda c=c: human_silhouette(300, c)) for c in cols]
            for i, c in enumerate(cols):
                pl = [(rnd.uniform(30, W - 30), ty + 4, .52 * sc * rnd.uniform(.95, 1.08), rnd.random() < .5) for _ in range(3 + r)]
                out.append(repeat(sil[i], pl))
        out.append(R(-10, ty, W + 20, th, "#5a3a22", stroke="#2a1a10", sw=3))
        out.append(R(-10, ty, W + 20, 6, "#d8a870", op=.4))
        out.append(R(-10, ty + th, W + 20, 20 * sc, "#120a08", op=.7))
        for i in range(int(7 + 3 * sc)):
            x = rnd.uniform(20, W - 20)
            out.append(E(x, ty + th * .35, 16 * sc + 5, 4 * sc + 2, "#d8d0c0", op=.8))
    out.append(R(0, 0, W, h, "#ffb060", op=.06))
    return "".join(out)


def _tier_curve(W, y, bow):
    return f"M -20 {y:.1f} Q {W / 2} {y - bow:.1f} {W + 20} {y:.1f}"


def loc_ring(W, h, seed=1, horizon=.56, glow="#ffcf8a"):
    """The Lanternhall DUELLING RING: a round sunken stone arena under a dusk sky, tiers of seats packed with spectators, recording lanterns on poles around the rim, an instructors' box at the left."""
    from random import Random
    rnd = Random(seed)
    y0 = h * horizon
    out = [vgrad(W, h, [(0, "#1c1430"), (.35, "#5a3a58"), (.55, "#c88a70"), (1, "#1a1220")])]
    out.append(rglow(W / 2, y0 * .8, 380, glow, .22))
    # seat tiers rising behind the floor
    n = 6
    for i in range(n):
        yb = y0 - i * h * .062
        yt = yb - h * .062
        col = ["#241a2a", "#2c2032", "#241a2a", "#2c2032", "#241a2a", "#2c2032"][i]
        out.append(P(f"{_tier_curve(W, yt, 22)} L {W + 20} {yb:.1f} Q {W / 2} {yb - 22:.1f} -20 {yb:.1f} Z", col, stroke="#0e0a14", sw=2))
        cols = ["#4a3a5a", "#6a3a3a", "#3a4a6a", "#5a5030", "#2a4a44", "#6a5a6a"]
        for k in range(22 + i * 2):
            x = 14 + k * (W - 28) / (21 + i * 2) + rnd.uniform(-6, 6)
            t = (x / W - .5) * 2
            yy = yb - 18 - 22 * (1 - t * t) * .0 - (1 - t * t) * 0
            yy = yb - (1 - t * t) * 22 + 2
            out.append(C(x, yy - 14, 7.5, cols[(k + i) % 6], op=.9))
            out.append(R(x - 8, yy - 8, 16, 14, cols[(k * 2 + i) % 6], rx=4, op=.85))
    # far wall and arches
    out.append(R(0, y0 - n * h * .062 - 40, W, 44, "#120c18"))
    for x in range(40, W, 90):
        out.append(P(f"M {x - 22} {y0 - n * h * .062 - 4} L {x - 22} {y0 - n * h * .062 - 30} Q {x} {y0 - n * h * .062 - 52} {x + 22} {y0 - n * h * .062 - 30} L {x + 22} {y0 - n * h * .062 - 4} Z", "#ffcf7a", op=.25))
    # instructors' box at left
    bx, by = 24, y0 - 20
    out.append(R(bx, by - 74, 170, 74, "#1a1220", stroke="#4a3a58", sw=3))
    out.append(R(bx - 6, by - 80, 182, 10, "#4a3a58"))
    out.append(R(bx + 6, by - 30, 158, 6, "#c89a4a", op=.7))
    # floor
    out.append(R(0, y0, W, h - y0, "#3a3240"))
    out.append(P(f"M 0 {y0} Q {W / 2} {y0 + 24} {W} {y0} L {W} {y0 + 12} Q {W / 2} {y0 + 36} 0 {y0 + 12} Z", "#120c18"))
    fy = y0 + (h - y0) * .5
    for r_, a in ((.46, .5), (.34, .45), (.2, .4)):
        out.append(E(W / 2, fy, W * r_ * 1.15, (h - y0) * r_ * 1.2, "none", stroke="#6a5a78", sw=2, op=a))
    for i in range(14):
        a = i * math.tau / 14
        out.append(P(f"M {W / 2 + math.cos(a) * 60:.0f} {fy + math.sin(a) * 18:.0f} L {W / 2 + math.cos(a) * W * .5:.0f} {fy + math.sin(a) * (h - y0) * .55:.0f}", stroke="#2a2232", sw=1.5, op=.7))
    for x, y_, s_ in ((60, y0 + 40, 1.0), (740, y0 + 40, 1.0), (230, y0 + 6, .6), (570, y0 + 6, .6)):
        out.append(R(x - 3, y_ - 130 * s_, 6, 130 * s_, "#0e0a14"))
        out.append(C(x, y_ - 138 * s_, 15 * s_, "#ffe6a8", flt="glow") + C(x, y_ - 138 * s_, 40 * s_, "#ffcf7a", op=.25, flt="blur14"))
        out.append(R(x - 11 * s_, y_ - 124 * s_, 22 * s_, 8 * s_, "#c89a4a"))
    out.append(mist(-100, y0 + 10, W + 200, 100, n=6, color="#c8a8b0", op=.18, seed=seed))
    return "".join(out)


def loc_records_room(W, h, seed=1):
    """A dark records room in Lanternhall at night: tall shelves of lantern-crystal cases and ledgers, a long desk, a recording lantern ready to project."""
    from random import Random
    rnd = Random(seed)
    y0 = h * .72
    out = [vgrad(W, h, [(0, "#06050c"), (.6, "#10101e"), (1, "#05040a")])]
    for side, x0 in ((0, 0), (1, W - 230)):
        out.append(R(x0, 0, 230, y0 + 20, "#0e0c18", stroke="#2a2438", sw=3))
        for r in range(9):
            yy = 20 + r * (y0 / 9)
            out.append(R(x0, yy + y0 / 9 - 6, 230, 6, "#2a2438"))
            for k in range(7):
                if rnd.random() < .75:
                    c = rnd.choice(["#2a3a58", "#58402a", "#3a2a48", "#4a4a3a"])
                    out.append(R(x0 + 8 + k * 31, yy + 12, 24, y0 / 9 - 20, c, stroke="#0a0810", sw=1))
                    if rnd.random() < .25:
                        out.append(C(x0 + 20 + k * 31, yy + 26, 4, "#ffd98a", op=.8, flt="glow"))
    out.append(R(0, y0, W, h - y0, "#14101c"))
    for i in range(6):
        out.append(R(0, y0 + i * i * (h - y0) / 40, W, 2, "#0a0810", op=.6))
    out.append(R(120, y0 - 10, W - 240, 34, "#2a1c14", stroke="#4a3a28", sw=2))
    out.append(R(120, y0 + 24, W - 240, 8, "#0a0608", op=.8))
    return "".join(out)


def lantern_post(x, y, s=1, lit=True):
    """A tall iron lantern-post of the Shallows, foot at (x, y), with a warm lamp at the top."""
    g = R(-5, -250, 10, 250, "#1c1a24", stroke="#0a0810", sw=1.5) + R(-12, -6, 24, 8, "#2a2630")
    g += R(-3, -250, 3, 250, "#4a4658", op=.6)
    g += P("M -16 -250 L 16 -250 L 12 -292 L -12 -292 Z", "#2a2630", stroke="#0a0810", sw=2)
    g += P("M -9 -256 L 9 -256 L 7 -286 L -7 -286 Z", "#ffd98a" if lit else "#3a3440", op=.95)
    g += P("M -20 -292 L 0 -312 L 20 -292 Z", "#1c1a24", stroke="#0a0810", sw=2)
    if lit:
        g = C(0, -270, 90, "#ffcf7a", op=.28, flt="blur30") + g + C(0, -270, 16, "#fff3c0", op=.7, flt="blur6")
    return G(g, x, y, s)


def loc_shallows(W, h, seed=1, horizon=.6, posts=True):
    """The Shallows: gray drowned ruins a student can practice in, a chain of lit iron lantern-posts across gray silt."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    g = vgrad(W, h, [(0, "#14101e"), (.5, "#3a3248"), (.8, "#6a5a70"), (1, "#2a2230")])
    g += rglow(W * .5, hy, W * .6, "#d8c8e0", .22)
    for layer, (col, hm, n) in enumerate((("#4a4258", .30, 12), ("#322c40", .40, 9), ("#201a2c", .52, 6))):
        for i in range(n):
            x = rnd.uniform(-30, W)
            w = rnd.uniform(34, 92) * (1 + layer * .35)
            bh = rnd.uniform(.3, 1) * hm * h * .6
            top = hy - bh
            g += P(f"M {x - w / 2:.1f} {hy + 4:.1f} L {x - w / 2:.1f} {top + rnd.uniform(0, 16):.1f} L {x - w / 6:.1f} {top - rnd.uniform(0, 12):.1f} "
                   f"L {x + w / 3:.1f} {top + rnd.uniform(4, 22):.1f} L {x + w / 2:.1f} {top + rnd.uniform(8, 30):.1f} L {x + w / 2:.1f} {hy + 4:.1f} Z", col, op=.95)
    g += mist(-60, hy - 90, W + 120, 150, n=5, color="#a898b8", op=.25, seed=seed, rmin=90, rmax=200)
    g += R(0, hy, W, h - hy, "#26202e") + R(0, hy, W, 10, "#8a7a98", op=.35, flt="blur6")
    for i in range(14):
        g += E(rnd.uniform(0, W), rnd.uniform(hy + 20, h), rnd.uniform(30, 90), rnd.uniform(3, 8), "#14101a", op=.5)
    if posts:
        for i in range(6):
            t = i / 5
            g += lantern_post(60 + t * 680, hy + 12 + (i % 2) * 6, .45 + .0 * t)
    return g


def loc_sluice_gate(W, h, seed=1, horizon=.78):
    """Sluice Gate Four: a brass-and-stone gate set into the Pale wall, the white light thinning to a see-through curtain in its frame."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    g = loc_pale(W, h, seed=seed, horizon=horizon)
    gx0, gx1, gt = W * .26, W * .74, h * .14
    g += R(gx0 - 60, gt - 30, gx1 - gx0 + 120, hy - gt + 30, "#3a3446", stroke="#14101c", sw=4)
    for i in range(7):
        for j in range(int((hy - gt) / 70) + 1):
            g += R(gx0 - 60 + (i % 2) * 8, gt - 30 + j * 70, 2, 2, "#14101c", op=0)
    for yy in range(int(gt), int(hy), 64):
        g += P(f"M {gx0 - 60} {yy} L {gx0} {yy} M {gx1} {yy} L {gx1 + 60} {yy}", stroke="#1c1824", sw=3, op=.8)
    g += R(gx0, gt, gx1 - gx0, hy - gt, "#f4f0ff", op=.55) + R(gx0 + 10, gt + 10, gx1 - gx0 - 20, hy - gt - 10, "#ffffff", op=.5, flt="blur14")
    for i in range(18):
        x = rnd.uniform(gx0 + 12, gx1 - 12)
        g += P(f"M {x:.1f} {gt} Q {x + rnd.uniform(-10, 10):.1f} {(gt + hy) / 2:.1f} {x:.1f} {hy}", stroke="#ffffff", sw=rnd.uniform(1, 2.4), op=.4)
    # brass frame
    g += R(gx0 - 26, gt - 26, 26, hy - gt + 26, "#a8782e", stroke="#4a3010", sw=3) + R(gx1, gt - 26, 26, hy - gt + 26, "#a8782e", stroke="#4a3010", sw=3)
    g += R(gx0 - 26, gt - 40, gx1 - gx0 + 52, 40, "#b8883a", stroke="#4a3010", sw=3) + R(gx0 - 26, gt - 40, gx1 - gx0 + 52, 8, "#ffe0a0", op=.5)
    for xx in (gx0 - 13, gx1 + 13):
        for yy in range(int(gt), int(hy) - 20, 56):
            g += C(xx, yy + 12, 5, "#ffe0a0", stroke="#4a3010", sw=1.5)
    g += R(W * .5 - 56, gt - 36, 112, 28, "#2a2030", rx=4)
    g += R(0, hy, W, h - hy, "#1a1420") + R(0, hy, W, 8, "#8a7ab0", op=.3, flt="blur6")
    return g


def loc_sewer_tunnel(W, h, seed=1, pipes=True, water=True, vp=(.5, .46)):
    """Old brick SEWER TUNNEL under the city in one-point perspective: vaulted ceiling, wet brick walls, a black water channel down the middle and (pipes=True) brass-banded pipes thick as trunks along both walls, vanishing into the dark."""
    from random import Random
    rnd = Random(seed)
    vx, vy = W * vp[0], h * vp[1]
    tw, th = W * .1, h * .1
    out = [vgrad(W, h, [(0, "#07060c"), (.5, "#14121c"), (1, "#0a0910")])]
    out.append(P(f"M 0 0 L {vx - tw} {vy - th} L {vx + tw} {vy - th} L {W} 0 Z", "#0e0c16"))
    out.append(P(f"M 0 0 L {vx - tw} {vy - th} L {vx - tw} {vy + th} L 0 {h} Z", "#1c1824"))
    out.append(P(f"M {W} 0 L {vx + tw} {vy - th} L {vx + tw} {vy + th} L {W} {h} Z", "#1c1824"))
    out.append(P(f"M 0 {h} L {vx - tw} {vy + th} L {vx + tw} {vy + th} L {W} {h} Z", "#12101a"))
    for i in range(1, 9):
        t = 1 - (i / 9) ** 1.5
        x0, x1 = vx - tw - (vx - tw) * t, vx + tw + (W - vx - tw) * t
        y0, y1 = vy - th - (vy - th) * t, vy + th + (h - vy - th) * t
        out.append(P(f"M {x0:.0f} {y1:.0f} L {x0:.0f} {y0:.0f} L {x1:.0f} {y0:.0f} L {x1:.0f} {y1:.0f}", stroke="#2c2638", sw=2 + 4 * t, op=.7))
    if water:
        cw = W * .13
        out.append(P(f"M {vx - cw * .3} {vy + th} L {vx + cw * .3} {vy + th} L {W * .78} {h} L {W * .22} {h} Z", "#06050a"))
        out.append(P(f"M {vx - cw * .15} {vy + th + 4} L {vx + cw * .15} {vy + th + 4} L {W * .58} {h} L {W * .42} {h} Z", "#9a7bff", op=.1, flt="blur6"))
        for i in range(6):
            yy = vy + th + (h - vy - th) * (.15 + i * .16)
            out.append(R(W * .3 + rnd.uniform(0, 160), yy, rnd.uniform(40, 120), 2, "#cdbbff", op=.22))
    if pipes:
        for side in (-1, 1):
            for k, (ya, yb) in enumerate(((.18, .42), (.5, .72))):
                xs = vx + side * (tw + (W / 2 - tw) * (.42 if k == 0 else .3))
                xe = vx + side * tw * (1.0 + .2 * k)
                a0, a1 = vy - th + (0 - (vy - th)) * (.0), 0
                ytop_n, ybot_n = vy - th * .6 + (ya * h - vy) * 1.0, vy + th * .6 + (yb * h - vy) * 1.0
                bw = abs(xs - xe)
                d = f"M {xe:.0f} {vy - 8:.0f} L {xs:.0f} {ytop_n:.0f} L {xs:.0f} {ybot_n:.0f} L {xe:.0f} {vy + 8:.0f} Z"
                out.append(P(d, "#3a2e3a", stroke="#0a0810", sw=3))
                out.append(P(f"M {xe:.0f} {vy - 4:.0f} L {xs:.0f} {ytop_n + (ybot_n - ytop_n) * .25:.0f}", stroke="#d8b878", sw=3, op=.35))
                out.append(P(f"M {xe:.0f} {vy + 3:.0f} L {xs:.0f} {ybot_n - (ybot_n - ytop_n) * .12:.0f}", stroke="#050308", sw=5, op=.5))
                for j in range(1, 7):
                    t = (j / 7) ** 1.7
                    bx = xe + (xs - xe) * t
                    bt = vy - 8 + (ytop_n - vy + 8) * t
                    bb = vy + 8 + (ybot_n - vy - 8) * t
                    out.append(R(bx - 6 * t - 2, bt, 12 * t + 4, bb - bt, "#b08a48", stroke="#2a1a08", sw=1.5, op=.9))
                    out.append(R(bx - 6 * t, bt + 2, 3 * t + 1, bb - bt - 4, "#f0d890", op=.35))
    out.append(rglow(vx, vy, 120, "#8a5cff", .18))
    return "".join(out)


def loc_classroom(W, h, seed=1):
    """A TALLY THEORY classroom: tiered wooden benches rising toward the back, a pale slate wall with an arched window, a low lecture floor at the front, warm lantern light."""
    out = [vgrad(W, h, [(0, "#1c1626"), (1, "#2a2030")])]
    for r in range(0, int(h * .55) // 46 + 1):
        out.append(R(0, r * 46, W, 2, "#0e0a14", op=.5))
    out.append(R(W * .22, h * .05, W * .56, h * .3, "#4a4a58", stroke="#12101a", sw=6))
    out.append(R(W * .22 + 8, h * .05 + 8, W * .56 - 16, h * .3 - 16, "#bcc0cc", op=.14))
    for x in (60, W - 130):
        out.append(P(f"M {x} {h * .34} L {x} {h * .1} Q {x + 35} {h * .0} {x + 70} {h * .1} L {x + 70} {h * .34} Z", "#ffd8a0", op=.5, stroke="#0c0804", sw=4))
        out.append(rglow(x + 35, h * .2, 110, "#ffd8a0", .25))
    fy = h * .5
    out.append(R(0, fy, W, h - fy, "#2a1c14"))
    for i in range(5):
        t = i / 4
        yy = fy + 10 + t * t * (h - fy - 70)
        sc = .45 + t * .9
        out.append(R(0, yy, W, 20 * sc + 6, "#4a3220", stroke="#120a06", sw=2))
        out.append(R(0, yy + 20 * sc + 6, W, 30 * sc, "#1a1008", op=.8))
        out.append(R(0, yy, W, 3, "#d8a870", op=.3))
        for c in range(-1, 6):
            out.append(R(c * 170 + 20 + (i % 2) * 40, yy - 5 * sc, 54 * sc, 5 * sc, "#e8dcc0", op=.55))
    out.append(R(0, 0, W, h, "#000", op=.12))
    return "".join(out)


def loc_wickworks(W, h, seed=1):
    """The WICK-WORKS annex in the Tinder Ward: a cramped brass workshop of pipes, boilers and gauges, steam, hanging lamps and a long workbench; wall space on the left for maps."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#1a1210"), (1, "#2a1c14")])]
    for r in range(int(h * .7) // 44 + 1):
        out.append(R(0, r * 44, W, 2, "#0c0806", op=.5))
        for bx in range((r % 2) * 55, W, 110):
            out.append(R(bx, r * 44, 2, 44, "#0c0806", op=.4))
    for i in range(4):
        y = 60 + i * 70
        out.append(R(0, y, W, 22, "#6a4a28", stroke="#1a1008", sw=3) + R(0, y + 3, W, 5, "#e8c078", op=.35))
        for x in range(30 + i * 20, W, 160):
            out.append(R(x, y - 4, 14, 30, "#c8a058", stroke="#1a1008", sw=2))
    for x, r in ((680, 80), (560, 54)):
        out.append(C(x, 320, r, "#4a3020", stroke="#120a06", sw=4) + C(x, 320, r * .72, "#14100c") + P(f"M {x} 320 L {x + r * .5} {320 - r * .4}", stroke="#ffb35a", sw=3))
    out.append(R(640, 330, 90, 300, "#3a2818", stroke="#120a06", sw=3))
    for x in (150, 420):
        out.append(P(f"M {x} 0 L {x} 90", stroke="#0a0604", sw=2) + P(f"M {x - 30} 120 L {x + 30} 120 L {x + 16} 90 L {x - 16} 90 Z", "#ffcf8a", op=.9, stroke="#0a0604", sw=2) + rglow(x, 130, 130, "#ffb060", .35))
    fy = h * .78
    out.append(R(0, fy, W, h - fy, "#1c120c"))
    out.append(R(0, fy - 70, W, 24, "#5a3a22", stroke="#120a06", sw=3) + R(0, fy - 46, W, 70, "#2a1a10"))
    out.append(mist(0, 300, W, 200, n=5, color="#e8dcc8", op=.14, seed=seed, rmin=60, rmax=140))
    return "".join(out)


def loc_tinder_alley(W, h, seed=1):
    """A narrow TINDER WARD alley at night: leaning soot-dark brick tenements, a wet cobbled lane, a hanging lantern and a street-level sewer grate in the foreground."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#070812"), (.6, "#14142a"), (1, "#0a0a14")])]
    out.append(P(f"M 0 0 L {W * .3} {h * .1} L {W * .3} {h * .62} L 0 {h * .9} Z", "#1c1a26"))
    out.append(P(f"M {W} 0 L {W * .7} {h * .1} L {W * .7} {h * .62} L {W} {h * .9} Z", "#181622"))
    out.append(R(W * .3, h * .1, W * .4, h * .52, "#0e0e1a"))
    out.append(P(f"M 0 {h * .9} L {W * .3} {h * .62} L {W * .7} {h * .62} L {W} {h * .9} L {W} {h} L 0 {h} Z", "#14121c"))
    for side in (-1, 1):
        for i in range(4):
            yy = h * (.14 + i * .1) + 6 * i
            x = W * .1 if side < 0 else W * .86
            out.append(R(x, yy, 38, 52, "#08080e", stroke="#2c2a3a", sw=2) + (R(x + 6, yy + 6, 26, 40, "#ffcf8a", op=.5) if rnd.random() < .35 else ""))
    out.append(P(f"M {W * .5} 0 L {W * .5} {h * .18}", stroke="#0a0a10", sw=3) + P(f"M {W * .5 - 14} {h * .24} L {W * .5 + 14} {h * .24} L {W * .5 + 9} {h * .18} L {W * .5 - 9} {h * .18} Z", "#ffcf8a", stroke="#0a0a10", sw=2) + rglow(W * .5, h * .24, 220, "#ffb060", .4))
    for i in range(10):
        t = (i / 10) ** 1.5
        out.append(R(W * (.3 - .3 * t), h * .62 + (h * .38) * t, W * (.4 + .6 * t), 2, "#05050a", op=.7))
    return "".join(out)


def loc_rooftops(W, h, seed=1, towers=3, glow="#6a5aff", rings=False):
    """Night city of Lanternhall and the wards: layered slate rooftops with lit windows, a few brass-belled bell towers (rings=True draws sound rings), the Wick glowing in the haze."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#05060f"), (.45, "#171a3a"), (1, "#3a2a50")])]
    out.append(particles(0, 0, W, h * .4, n=50, color="#ffffff", rmax=1.3, seed=seed))
    out.append(rglow(W * .5, h * .62, W * .6, glow, .22))
    for layer, (col, base, hh) in enumerate((("#161830", .66, .16), ("#0e1024", .78, .2), ("#080912", .92, .24))):
        x = -30
        while x < W + 30:
            bw = rnd.uniform(60, 130)
            top = h * base - rnd.uniform(.3, 1) * h * hh
            out.append(P(f"M {x:.0f} {h:.0f} L {x:.0f} {top:.0f} L {x + bw / 2:.0f} {top - bw * .28:.0f} L {x + bw:.0f} {top:.0f} L {x + bw:.0f} {h:.0f} Z", col))
            for _ in range(int(bw // 34)):
                if rnd.random() < .35:
                    wx, wy = x + rnd.uniform(8, bw - 18), top + rnd.uniform(14, 70)
                    out.append(R(wx, wy, 8, 12, "#ffcf8a", op=.65 - layer * .12))
            x += bw - 6
    for i in range(towers):
        tx = W * (.16 + .68 * (i + rnd.uniform(0, .3)) / max(1, towers))
        ty = h * (.3 + .12 * rnd.random())
        tw = 34 + rnd.random() * 14
        out.append(R(tx - tw / 2, ty, tw, h, "#0b0c1a", stroke="#262a4a", sw=2))
        out.append(P(f"M {tx - tw / 2 - 8:.0f} {ty:.0f} L {tx:.0f} {ty - tw * 1.5:.0f} L {tx + tw / 2 + 8:.0f} {ty:.0f} Z", "#0b0c1a", stroke="#262a4a", sw=2))
        out.append(P(f"M {tx - 10:.0f} {ty + 34:.0f} L {tx - 10:.0f} {ty + 14:.0f} Q {tx:.0f} {ty + 4:.0f} {tx + 10:.0f} {ty + 14:.0f} L {tx + 10:.0f} {ty + 34:.0f} Z", "#ffcf8a", op=.8))
        out.append(P(f"M {tx - 7:.0f} {ty + 32:.0f} Q {tx:.0f} {ty + 10:.0f} {tx + 7:.0f} {ty + 32:.0f} Z", "#c8963c"))
        out.append(rglow(tx, ty + 24, 70, "#ffcf8a", .35))
        if rings:
            for k, r in enumerate((60, 110, 170)):
                out.append(E(tx, ty + 24, r, r * .8, "none", stroke="#ffe0a0", sw=3 - k * .7, op=.45 - k * .12))
    out.append(mist(-60, h * .74, W + 120, h * .2, n=5, color="#6a5aa8", op=.16, seed=seed, rmin=80, rmax=190))
    return "".join(out)


def loc_cinder_lane(W, h, seed=1, flood=0.0, dorm=True):
    """CINDER LANE in Tinder East at night: a soot-stained brick apprentices' dormitory (left, lit windows, door), a cobbled lane running away to a vanishing point, blue-violet glow of the burning ward behind; flood=0..1 spreads black water over the lane."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#0a0a1c"), (.5, "#2a1a46"), (1, "#0a0810")])]
    out.append(rglow(W * .6, h * .45, W * .55, "#6a5aff", .3))
    hy = h * .5
    out.append(P(f"M 0 {h * .08:.0f} L {W * .34:.0f} {h * .26:.0f} L {W * .34:.0f} {hy + 20:.0f} L 0 {h * .88:.0f} Z", "#2a1e22" if dorm else "#1c1a26"))
    for r in range(9):
        t = r / 9
        out.append(P(f"M 0 {h * (.1 + .78 * t):.0f} L {W * .34:.0f} {h * (.26 + .24 * t) + 10:.0f}", stroke="#120a0c", sw=1.5, op=.7))
    for i in range(4):
        for j in range(2):
            t0 = .08 + i * .22
            x0, x1 = W * (.04 + t0 * .26), W * (.04 + (t0 + .14) * .26)
            yt = h * (.2 + t0 * .12) + j * h * .2 * (1 - t0 * .5)
            out.append(P(f"M {x0:.0f} {yt:.0f} L {x1:.0f} {yt + 4:.0f} L {x1:.0f} {yt + 50 * (1 - t0 * .4):.0f} L {x0:.0f} {yt + 56 * (1 - t0 * .4):.0f} Z", "#ffcf8a" if rnd.random() < .6 else "#0a0810", op=.7))
    out.append(P(f"M {W} {h * .12:.0f} L {W * .66:.0f} {h * .3:.0f} L {W * .66:.0f} {hy + 20:.0f} L {W} {h * .84:.0f} Z", "#16141e"))
    out.append(R(W * .34, h * .26, W * .32, hy - h * .26 + 20, "#120e1c"))
    out.append(P(f"M 0 {h * .88:.0f} L {W * .34:.0f} {hy + 20:.0f} L {W * .66:.0f} {hy + 20:.0f} L {W} {h * .84:.0f} L {W} {h} L 0 {h} Z", "#1a1620"))
    for i in range(12):
        t = (i / 12) ** 1.6
        out.append(R(W * (.34 - .34 * t), hy + 20 + (h - hy - 20) * t, W * (.32 + .68 * t), 2, "#07060c", op=.6))
    if flood > 0:
        fy = h * (1 - .5 * flood)
        out.append(P(f"M 0 {h} L 0 {fy + 30:.0f} Q {W * .3:.0f} {fy:.0f} {W * .6:.0f} {fy + 14:.0f} T {W} {fy + 6:.0f} L {W} {h} Z", "#05040c", op=.94))
        out.append(P(f"M 0 {fy + 40:.0f} Q {W * .3:.0f} {fy + 14:.0f} {W * .6:.0f} {fy + 26:.0f} T {W} {fy + 16:.0f}", stroke="#8aa0d8", sw=2, op=.4))
    out.append(mist(0, hy - 40, W, 160, n=4, color="#6a5aa8", op=.14, seed=seed, rmin=70, rmax=150))
    return "".join(out)


def loc_outer_ward(W, h, seed=1, horizon=.6, fire=True):
    """The OUTER WARD during a breach: tenement roofs on both sides burning blue-violet flame, a wide street flooded with black water, embers in the smoke."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#06061a"), (.5, "#2a1a5a"), (1, "#0a0618")])]
    out.append(rglow(W * .5, hy - 60, W * .8, "#5a6aff", .4))
    for side in (-1, 1):
        for k in range(5):
            t = k / 5
            x0 = W * .5 + side * (W * .12 + t * W * .44)
            bw = 150 - k * 14
            top = hy - 190 * (1.5 - t * .8) - rnd.uniform(0, 80)
            xa, xb = (x0, x0 + side * bw)
            out.append(P(f"M {xa:.0f} {hy + 30:.0f} L {xa:.0f} {top:.0f} L {(xa + xb) / 2:.0f} {top - 34:.0f} L {xb:.0f} {top:.0f} L {xb:.0f} {hy + 30:.0f} Z", "#0e0a1e" if k < 3 else "#18102a", stroke="#2a2050", sw=2))
            for _ in range(3):
                wx, wy = min(xa, xb) + rnd.uniform(10, bw - 30), top + rnd.uniform(20, 130)
                out.append(R(wx, wy, 14, 20, "#8a7aff", op=.5))
            if fire:
                fx = (xa + xb) / 2
                for q in range(3):
                    fh = rnd.uniform(60, 130)
                    out.append(P(f"M {fx - 26 + q * 22:.0f} {top:.0f} Q {fx - 40 + q * 26:.0f} {top - fh * .6:.0f} {fx - 14 + q * 22:.0f} {top - fh:.0f} Q {fx + 4 + q * 22:.0f} {top - fh * .4:.0f} {fx + 12 + q * 22:.0f} {top:.0f} Z", "#7a8aff", op=.75, flt="glow2"))
                out.append(rglow(fx, top - 30, 160, "#6a7aff", .35))
    out.append(P(f"M 0 {h} L 0 {hy + 30:.0f} L {W} {hy + 30:.0f} L {W} {h} Z", "#07050f"))
    out.append(P(f"M 0 {hy + 50:.0f} Q {W * .3:.0f} {hy + 36:.0f} {W * .6:.0f} {hy + 52:.0f} T {W} {hy + 44:.0f}", stroke="#8aa0d8", sw=2, op=.4))
    for i in range(6):
        out.append(P(f"M {W * (.1 + .15 * i):.0f} {hy + 90 + i * 30:.0f} L {W * (.2 + .15 * i):.0f} {hy + 92 + i * 30:.0f}", stroke="#6a7aff", sw=2, op=.3))
    out.append(particles(0, 0, W, h, n=45, color="#a9b8ff", rmax=2.2, seed=seed))
    out.append(mist(-40, hy - 60, W + 80, 160, n=5, color="#4a3a8a", op=.25, seed=seed, rmin=80, rmax=190))
    return "".join(out)


def loc_bakery(W, h, seed=1, dawn=True):
    """A small warm bakery kitchen: brick oven glowing at left, shelves of crocks, a dawn window, a flour-dusted worktable across the bottom, flour drifting in the light."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#4a3422"), (1, "#24180e")])]
    for r in range(int(h * .75 // 46) + 1):
        out.append(R(0, r * 46, W, 2, "#1a1008", op=.5))
        for bx in range((r % 2) * 50, W, 100):
            out.append(R(bx, r * 46, 2, 46, "#1a1008", op=.4))
    out.append(R(W * .56, h * .1, 190, h * .38, "#ffd9a0" if dawn else "#0a1024", stroke="#1a1008", sw=8))
    out.append(R(W * .56 + 93, h * .1, 5, h * .38, "#1a1008") + R(W * .56, h * .29, 190, 5, "#1a1008"))
    out.append(P(f"M {W * .56} {h * .48} L {W * .56 - 160} {h} L {W * .56 + 260} {h} L {W * .56 + 190} {h * .48} Z", "#ffe0a8", op=.12, flt="blur14"))
    out.append(R(0, h * .14, W * .5, 10, "#2a1a0e"))
    for i in range(6):
        x = 30 + i * 70
        out.append(R(x, h * .14 - 44, 44, 44, "#7a5a3a" if i % 2 else "#8a6a48", rx=8, stroke="#1a1008", sw=2))
    out.append(P(f"M 0 {h * .3} L {W * .3} {h * .3} L {W * .3} {h * .9} L 0 {h * .9} Z", "#2a1c18", stroke="#0a0604", sw=4))
    out.append(P(f"M 30 {h * .8} L 30 {h * .55} Q {W * .15} {h * .4} {W * .27} {h * .55} L {W * .27} {h * .8} Z", "#0a0604"))
    out.append(rglow(W * .14, h * .7, 160, "#ff8a2a", .6))
    out.append(R(0, h * .84, W, h * .16, "#5a3e28", stroke="#1a1008", sw=3))
    out.append(R(0, h * .84, W, 8, "#e8d8b8", op=.6))
    out.append(rglow(W * .7, h * .3, 360, "#ffd9a0", .35))
    for _ in range(40):
        out.append(C(rnd.uniform(0, W), rnd.uniform(0, h * .85), rnd.uniform(1, 2.4), "#fff4d8", op=rnd.uniform(.3, .7)))
    return "".join(out)


def loc_tinder_market(W, h, seed=1, wet=True):
    """Tinder East market street in the morning: damp cobbles, rows of canvas-awninged stalls on both sides with crates and lamps, the Wick glowing white-gold above the rooftops."""
    from random import Random
    rnd = Random(seed)
    hy = h * .46
    out = [vgrad(W, h, [(0, "#8a7a8a"), (.35, "#d8bca4"), (.46, "#a08a8a"), (1, "#2a2430")])]
    out.append(rglow(W * .5, hy * .5, 320, "#fff4d0", .55))
    out.append(P(f"M {W * .5 - 12} {hy + 10} L {W * .5 - 3} {hy - 150} L {W * .5} {hy - 175} L {W * .5 + 3} {hy - 150} L {W * .5 + 12} {hy + 10} Z", "#fffbe8", op=.9, flt="glow"))
    for side in (-1, 1):
        for i in range(5):
            t = i / 5
            x = W * .5 + side * (W * (.12 + .55 * t))
            y = hy + (h - hy) * t * .9
            bw, bh = 40 + 200 * t, 30 + 190 * t
            out.append(R(x - bw / 2 + side * bw * .1, y - bh * 1.1, bw, bh * 1.1, "#3a2a30", op=.9))
            col = rnd.choice(["#a8503a", "#4a6a7a", "#a8883a", "#6a4a6a"])
            out.append(P(f"M {x - bw / 2 - 6:.0f} {y - bh * .8:.0f} L {x + bw / 2 + 6:.0f} {y - bh * .8:.0f} L {x + bw / 2:.0f} {y - bh * .55:.0f} L {x - bw / 2:.0f} {y - bh * .55:.0f} Z", col, stroke="#1a1018", sw=2))
            out.append(R(x - bw / 2, y - bh * .3, bw, bh * .3, "#5a4030", stroke="#1a1018", sw=2))
            for j in range(3):
                out.append(E(x - bw * .3 + j * bw * .3, y - bh * .34, bw * .1, bh * .06, rnd.choice(["#d89a50", "#c88040", "#e0b070"]), stroke="#1a1018", sw=1))
    out.append(P(f"M {W * .38} {hy + 40} L {W * .62} {hy + 40} L {W} {h} L 0 {h} Z", "#3a3240", op=.95))
    for i in range(12):
        t = (i / 12) ** 1.6
        out.append(R(W * (.4 - .4 * t), hy + 40 + (h - hy - 40) * t, W * (.2 + .8 * t), 2, "#14101a", op=.6))
    if wet:
        out.append(E(W * .5, h * .86, 240, 26, "#ffe8b0", op=.14, flt="blur14"))
        out.append(E(W * .3, h * .94, 120, 12, "#ffe8b0", op=.1, flt="blur6"))
    return "".join(out)


def loc_war_room(W, h, seed=1):
    """Vigil Fringe HQ War Room: dim stone chamber, a big city-map table in perspective stuck with red pins, hanging brass lamps, shuttered window slits."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#14121c"), (1, "#0a0810")])]
    for r in range(int(h * .55 // 48) + 1):
        out.append(R(0, r * 48, W, 2, "#05040a", op=.6))
        for bx in range((r % 2) * 55, W, 110):
            out.append(R(bx, r * 48, 2, 48, "#05040a", op=.4))
    for i in range(4):
        x = 90 + i * 200
        out.append(R(x, h * .1, 40, h * .28, "#05040a", stroke="#2a2434", sw=3) + R(x + 8, h * .1 + 6, 6, h * .28 - 12, "#8a7ab0", op=.35))
    out.append(R(0, h * .56, W, h * .44, "#1c1410"))
    for i in range(6):
        out.append(R(0, h * .58 + i * h * .07, W, 2, "#0a0604", op=.7))
    ty = h * .6
    out.append(P(f"M 90 {ty} L 710 {ty} L 790 {h * .9} L 10 {h * .9} Z", "#3a2a20", stroke="#0a0604", sw=4))
    out.append(P(f"M 112 {ty + 8} L 688 {ty + 8} L 756 {h * .87} L 44 {h * .87} Z", "#cdbf9c"))
    for i in range(14):
        a, b = rnd.uniform(120, 680), rnd.uniform(ty + 14, h * .85)
        out.append(P(f"M {a:.0f} {b:.0f} q {rnd.uniform(-60, 60):.0f} {rnd.uniform(-8, 8):.0f} {rnd.uniform(30, 90):.0f} {rnd.uniform(-6, 6):.0f}", stroke="#6a5a40", sw=1.6, op=.6))
    out.append(P(f"M 140 {ty + 30} Q 400 {ty + 60} 660 {ty + 26}", stroke="#4a6a8a", sw=7, op=.55))
    for i in range(9):
        px, py = rnd.uniform(160, 640), rnd.uniform(ty + 22, h * .83)
        out.append(C(px, py, 5, "#c01e2a", stroke="#3a0a10", sw=1.5) + R(px - .8, py, 1.6, 9, "#3a0a10"))
    for lx in (200, 600):
        out.append(P(f"M {lx} 0 L {lx} {h * .22}", stroke="#0a0810", sw=3))
        out.append(P(f"M {lx - 28} {h * .32} L {lx + 28} {h * .32} L {lx + 16} {h * .22} L {lx - 16} {h * .22} Z", "#b8883a", stroke="#3a2610", sw=2))
        out.append(rglow(lx, h * .3, 260, "#ffb060", .3))
    out.append(R(0, 0, W, h, "#000", op=.12))
    return "".join(out)


def loc_training_yard(W, h, seed=1, horizon=.5, mist_on=True):
    """Lanternhall TRAINING YARD at dawn: a sand sparring ring ringed by stone, weapon racks of practice blades along the back wall, a wooden rail across the front-left, grey-rose dawn sky and thin ground mist."""
    from random import Random
    rnd = Random(seed)
    y0 = h * horizon
    out = [vgrad(W, h, [(0, "#2a2a44"), (.3, "#6a5a70"), (.5, "#c89890"), (1, "#1a1620")])]
    out.append(rglow(W * .72, y0 * .8, 300, "#ffd0a0", .28))
    # back wall with arches and a far tower
    out.append(R(0, y0 - 150, W, 150, "#2a2434", stroke="#14101c", sw=3))
    for x in range(30, W, 110):
        out.append(P(f"M {x} {y0} L {x} {y0 - 70} Q {x + 35} {y0 - 120} {x + 70} {y0 - 70} L {x + 70} {y0} Z", "#14101c", stroke="#3a3248", sw=2))
        out.append(R(x + 4, y0 - 150, 8, 150, "#fff", op=.05))
    out.append(R(W - 190, y0 - 330, 70, 200, "#1e1828", stroke="#14101c", sw=3))
    out.append(P(f"M {W - 198} {y0 - 330} Q {W - 155} {y0 - 400} {W - 112} {y0 - 330} Z", "#8a5e28", stroke="#3a2610", sw=2))
    # practice weapon racks
    for rx in (90, 330, 560):
        out.append(R(rx, y0 - 76, 110, 8, "#4a3220") + R(rx + 4, y0 - 76, 6, 80, "#3a2616") + R(rx + 100, y0 - 76, 6, 80, "#3a2616"))
        for k in range(7):
            sx = rx + 12 + k * 14
            out.append(P(f"M {sx} {y0 - 70} L {sx + rnd.uniform(-3, 3):.1f} {y0 - 128 - rnd.uniform(0, 14):.0f}", stroke="#8a7a6a", sw=4))
            out.append(R(sx - 4, y0 - 90, 8, 4, "#3a2616"))
    # ground and sand ring
    out.append(R(0, y0, W, h - y0, "#3a3438"))
    for i in range(10):
        y = y0 + (i / 10) ** 1.6 * (h - y0)
        out.append(R(0, y, W, 2, "#14101c", op=.55))
    cy = y0 + (h - y0) * .5
    out.append(E(W / 2, cy, 380, (h - y0) * .46, "#4a3a2e", stroke="#14101c", sw=4))
    out.append(E(W / 2, cy, 358, (h - y0) * .42, "#c4a678"))
    out.append(E(W / 2, cy, 358, (h - y0) * .42, "#7a5a3a", op=.25, flt="blur14"))
    for i in range(26):
        out.append(P(f"M {rnd.uniform(120, 680):.0f} {rnd.uniform(cy - (h - y0) * .3, cy + (h - y0) * .35):.0f} q {rnd.uniform(-40, 40):.0f} {rnd.uniform(-5, 5):.0f} {rnd.uniform(20, 70):.0f} {rnd.uniform(-4, 4):.0f}", stroke="#8a6a44", sw=1.5, op=.5))
    out.append(E(W / 2, cy, 120, (h - y0) * .12, "none", stroke="#8a6a44", sw=2, op=.5))
    # front rail
    ry = h * .86
    out.append(R(-10, ry, W * .55, 9, "#2a1c12", stroke="#0a0604", sw=2))
    for x in range(10, int(W * .55), 70):
        out.append(R(x, ry, 9, h - ry + 4, "#2a1c12", stroke="#0a0604", sw=2))
    if mist_on:
        out.append(mist(-100, y0 + 10, W + 200, 130, n=8, color="#d8c8d8", op=.28, seed=seed))
    return "".join(out)


def loc_festival_canyon(W, h, seed=1, banner="THE GRADING TRIALS"):
    """Festival over the Kindle Ward canyon: warm dusk sky, stone towers both sides, rope bridges packed with crowds, hanging banners, food stalls and lantern-kites."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#2a1c3a"), (.3, "#8a4a58"), (.55, "#e89a68"), (1, "#3a2028")])]
    out.append(rglow(W * .5, h * .42, 380, "#ffd8a0", .35))
    for side in (-1, 1):
        for k, (tw, th, col) in enumerate(((150, .85, "#3a2a40"), (110, .68, "#2a1c30"), (90, .52, "#1c1224"))):
            x0 = 0 if side < 0 else W - tw
            x0 += side * 0 + (k * 70 * (1 if side < 0 else -1))
            out.append(R(x0, h * (1 - th), tw, h * th, col, stroke="#0e0814", sw=3))
            for wy in range(int(h * (1 - th)) + 30, int(h * .9), 54):
                out.append(R(x0 + 18, wy, 14, 22, "#ffcf7a", op=.75 if (wy // 54 + k) % 3 else .2))
                out.append(R(x0 + tw - 34, wy, 14, 22, "#ffcf7a", op=.6 if (wy // 54 + k) % 2 else .15))
            out.append(P(f"M {x0 - 8} {h * (1 - th)} L {x0 + tw / 2} {h * (1 - th) - 60} L {x0 + tw + 8} {h * (1 - th)} Z", "#1a1020", stroke="#0e0814", sw=3))
    # bridges with crowd
    crid = uid("cr")
    out.append(f'<defs><g id="{crid}">{human_silhouette(120, "#150e1c")}</g></defs>')
    for by, op in ((h * .46, .9), (h * .64, 1.0), (h * .8, 1.0)):
        out.append(P(f"M 150 {by:.0f} Q 400 {by + 30:.0f} 650 {by:.0f}", stroke="#14101c", sw=16))
        out.append(P(f"M 150 {by - 34:.0f} Q 400 {by - 4:.0f} 650 {by - 34:.0f}", stroke="#3a2a44", sw=3))
        for i in range(14):
            x = 190 + i * 32 + rnd.uniform(-6, 6)
            t = (x - 150) / 500
            yy = by + 30 * 4 * t * (1 - t) - 4
            sc = .36 + (by / h) * .12
            out.append(f'<use href="#{crid}" transform="translate({x:.1f},{yy:.1f}) scale({sc:.3f})"/>')
    # banners
    for i, (bx, by) in enumerate(((260, h * .3), (540, h * .3), (400, h * .57))):
        out.append(P(f"M {bx - 110} {by - 20:.0f} L {bx + 110} {by - 20:.0f}", stroke="#14101c", sw=3))
        out.append(P(f"M {bx - 100} {by - 18:.0f} L {bx + 100} {by - 18:.0f} L {bx + 100} {by + 52:.0f} L {bx} {by + 38:.0f} L {bx - 100} {by + 52:.0f} Z", "#8a1c24", stroke="#d8a840", sw=3))
        out.append(T(bx, by + 22, banner if i == 2 else "YEAR 312", 24 if i == 2 else 30, "#ffd56b", font="VT323", anchor="middle"))
    # stalls
    for sx in (60, 740, 330, 480):
        sy = h * .93
        out.append(R(sx - 40, sy - 40, 80, 40, "#3a2418", stroke="#0e0814", sw=2))
        out.append(P(f"M {sx - 50} {sy - 40} L {sx} {sy - 78} L {sx + 50} {sy - 40} Z", "#c84a3a" if sx % 120 else "#d8a840", stroke="#0e0814", sw=2))
        out.append(rglow(sx, sy - 20, 60, "#ffb050", .4))
        out.append(mist(sx - 20, sy - 120, 50, 70, n=3, color="#f0e0d0", op=.3, seed=sx))
    # lantern kites
    for i in range(16):
        kx, ky = rnd.uniform(40, W - 40), rnd.uniform(h * .06, h * .4)
        col = rnd.choice(["#ffd56b", "#ff8a5a", "#ffb0c0", "#9ad8ff"])
        out.append(P(f"M {kx:.0f} {ky:.0f} L {kx + rnd.uniform(-30, 30):.0f} {ky + 70:.0f}", stroke="#0e0814", sw=1, op=.6))
        out.append(P(f"M {kx - 12:.0f} {ky:.0f} L {kx:.0f} {ky - 18:.0f} L {kx + 12:.0f} {ky:.0f} L {kx:.0f} {ky + 18:.0f} Z", col, stroke="#4a2a1c", sw=1.5, flt="glow"))
    out.append(R(0, 0, W, h, "#000", op=.06))
    return "".join(out)


def loc_amphitheater(W, h, seed=1, box=True):
    """Lanternhall AMPHITHEATER seen from across the bowl: stone tiers packed with thousands of spectators, a white-and-gold draped Concord box high at centre, arena floor below."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#2a2038"), (.3, "#8a5a60"), (.5, "#d89a70"), (1, "#241a2a")])]
    out.append(rglow(W * .5, h * .2, 360, "#ffe0b0", .3))
    n = 9
    top = h * .16
    floor = h * .78
    step = (floor - top) / n
    cols = ["#4a3a5a", "#6a3a3a", "#3a4a6a", "#5a5030", "#2a4a44", "#6a5a6a", "#8a7a68"]
    for i in range(n):
        yt = top + i * step
        out.append(P(f"M -20 {yt + step:.0f} Q {W / 2} {yt + step - 26:.0f} {W + 20} {yt + step:.0f} L {W + 20} {yt:.0f} Q {W / 2} {yt - 26:.0f} -20 {yt:.0f} Z", "#2a2030" if i % 2 else "#34283a", stroke="#0e0a14", sw=2))
        cnt = 30 + i * 3
        for k in range(cnt):
            x = 8 + k * (W - 16) / (cnt - 1) + rnd.uniform(-4, 4)
            t = (x / W - .5) * 2
            yy = yt + step - (1 - t * t) * 26 - 4
            c = cols[rnd.randrange(7)]
            out.append(C(x, yy - 13 - i * .6, 5 + i * .35, c, op=.92) + R(x - 5 - i * .3, yy - 8, 10 + i * .6, 11, c, rx=3, op=.88))
    # aisles
    for ax in (150, 400, 650):
        out.append(P(f"M {ax} {top:.0f} L {ax + (ax - 400) * .6:.0f} {floor:.0f}", stroke="#0e0a14", sw=10, op=.55))
    # top rim and lantern poles
    out.append(R(0, top - 30, W, 34, "#120c18"))
    for x in range(30, W, 70):
        out.append(P(f"M {x - 14} {top - 4:.0f} L {x - 14} {top - 24:.0f} Q {x} {top - 44:.0f} {x + 14} {top - 24:.0f} L {x + 14} {top - 4:.0f} Z", "#ffcf7a", op=.28))
    if box:
        bx, by = W / 2, top + 2
        out.append(R(bx - 170, by - 80, 340, 90, "#e8e4ee", stroke="#8a7a50", sw=4))
        out.append(R(bx - 182, by - 94, 364, 18, "#d8a840", stroke="#6a4a18", sw=3))
        for k in range(8):
            out.append(P(f"M {bx - 160 + k * 46} {by - 76} q 20 40 0 80", stroke="#b8a060", sw=3, op=.7))
            out.append(C(bx - 140 + k * 40, by - 28, 8, "#f2eef6", stroke="#8a8aa0", sw=1.5) + R(bx - 148 + k * 40, by - 20, 16, 24, "#f2eef6", rx=4, op=.9))
        out.append(rglow(bx, by - 30, 220, "#fff2d0", .35))
    out.append(R(0, floor, W, h - floor, "#3a3240"))
    out.append(E(W / 2, floor + (h - floor) * .5, W * .46, (h - floor) * .42, "#c4a678", op=.85, stroke="#14101c", sw=3))
    out.append(mist(-100, floor - 10, W + 200, 80, n=6, color="#d8c0c8", op=.2, seed=seed))
    return "".join(out)


def loc_gauntlet(W, h, seed=1, horizon=.5):
    """The GAUNTLET course across the canyon: rope bridges, swinging lantern pendulums, fire jets and caged Murmurs under a hot orange sky."""
    from random import Random
    rnd = Random(seed)
    y0 = h * horizon
    out = [vgrad(W, h, [(0, "#2a1020"), (.35, "#8a3a30"), (.55, "#e88a4a"), (1, "#1a0c10")])]
    out.append(rglow(W * .5, y0, 420, "#ffcf8a", .35))
    for x0, tw, th in ((0, 160, .7), (120, 90, .5), (W - 150, 150, .74), (W - 220, 80, .5)):
        out.append(R(x0, h * (1 - th), tw, h * th, "#2a1624", stroke="#0e0610", sw=3))
        for wy in range(int(h * (1 - th)) + 24, int(h * .85), 48):
            out.append(R(x0 + 16, wy, 12, 20, "#ffcf7a", op=.5))
    out.append(P(f"M 0 {h * .86:.0f} Q {W / 2} {h * .98:.0f} {W} {h * .86:.0f} L {W} {h} L 0 {h} Z", "#0e0610"))
    # net below
    out.append(R(0, h * .84, W, h * .16, "#241418", op=.9))
    for x in range(0, W, 26):
        out.append(P(f"M {x} {h * .84:.0f} L {x + 40} {h:.0f}", stroke="#6a4a38", sw=1.2, op=.6))
    # bridges
    for by, x1, x2 in ((y0 + 10, 100, 700), (y0 + h * .18, 60, 740)):
        out.append(P(f"M {x1} {by:.0f} Q {W / 2} {by + 40:.0f} {x2} {by:.0f}", stroke="#2a1a10", sw=14))
        out.append(P(f"M {x1} {by - 40:.0f} Q {W / 2} {by:.0f} {x2} {by - 40:.0f}", stroke="#5a4028", sw=3))
        for i in range(0, 21):
            t = i / 20
            x = x1 + (x2 - x1) * t
            yy = by + 40 * 2 * t * (1 - t)
            out.append(P(f"M {x:.0f} {yy - 40 + 40 * 2 * t * (1 - t) - 40 * 2 * t * (1 - t):.0f} L {x:.0f} {yy:.0f}", stroke="#5a4028", sw=1.5, op=.8))
            out.append(R(x - 7, yy - 3, 14, 6, "#3a2818"))
    # pendulums
    for px in (240, 400, 560):
        out.append(P(f"M {px} 0 L {px + rnd.uniform(-40, 40):.0f} {h * .3:.0f}", stroke="#14101c", sw=3))
        out.append(C(px + rnd.uniform(-40, 40), h * .31, 20, "#ffd98a", flt="glow", stroke="#b8863a", sw=3) + rglow(px, h * .31, 80, "#ffb040", .4))
    # fire jets
    for fx in (210, 330, 470, 590):
        fy = y0 + h * .17
        out.append(P(f"M {fx - 12} {fy} Q {fx - 22} {fy - 50} {fx} {fy - 90} Q {fx + 22} {fy - 50} {fx + 12} {fy} Z", "#ff8a2a", op=.9, flt="glow") + P(f"M {fx - 6} {fy} Q {fx - 8} {fy - 30} {fx} {fy - 50} Q {fx + 8} {fy - 30} {fx + 6} {fy} Z", "#fff0a0"))
        out.append(rglow(fx, fy - 40, 70, "#ff7a1a", .35))
    # cages
    for cx in (110, 690):
        out.append(R(cx - 30, y0 - 80, 60, 70, "#14101c", stroke="#5a4a58", sw=3))
        for k in range(5):
            out.append(R(cx - 26 + k * 12, y0 - 78, 3, 66, "#5a4a58"))
        out.append(C(cx, y0 - 46, 7, "#b48cff", flt="glow"))
    return "".join(out)


def loc_keep_field(W, h, seed=1, horizon=.5, ditch=True, night=False):
    """LANTERN KEEP field: a grassy rolling hill under a dusk (or night) sky, low stone walls, muddy ditches, a far lantern post on each flank and the city canyon behind."""
    from random import Random
    rnd = Random(seed)
    y0 = h * horizon
    sky = [(0, "#04060e"), (.6, "#0a1024"), (1, "#1a2030")] if night else [(0, "#1c1430"), (.4, "#6a4a60"), (.6, "#d8946a"), (1, "#2a2030")]
    out = [vgrad(W, y0 + 40, sky)]
    if night:
        out.append(particles(0, 0, W, y0, n=50, color="#ffffff", rmax=1.2, seed=seed))
    else:
        out.append(rglow(W * .5, y0, 360, "#ffcf8a", .3))
    for i in range(9):
        x = i * 100 - 20
        out.append(R(x, y0 - 90 - rnd.uniform(0, 70), 70, 170, "#1e1628", stroke="#0e0814", sw=2))
    out.append(P(f"M 0 {y0:.0f} Q {W * .3} {y0 - 40:.0f} {W * .6} {y0 - 10:.0f} T {W} {y0 - 20:.0f} L {W} {h} L 0 {h} Z", "#2a3a2a" if not night else "#10181a"))
    out.append(P(f"M 0 {y0 + 40:.0f} Q {W * .5} {y0 + 10:.0f} {W} {y0 + 50:.0f} L {W} {h} L 0 {h} Z", "#3a4a30" if not night else "#16201e"))
    for i in range(16):
        yy = y0 + 20 + i * (h - y0) / 17
        out.append(P(f"M 0 {yy:.0f} Q {W / 2} {yy - 10:.0f} {W} {yy + 4:.0f}", stroke="#0a1008", sw=1.2, op=.35))
    for wx, wy, ww in ((80, y0 + 40, 150), (560, y0 + 70, 180), (300, y0 + 130, 120)):
        out.append(R(wx, wy, ww, 22, "#5a5660", stroke="#14101c", sw=2) + R(wx, wy, ww, 5, "#8a8690", op=.5))
    if ditch:
        dy = h * .84
        out.append(P(f"M 0 {dy:.0f} Q {W / 2} {dy - 18:.0f} {W} {dy:.0f} L {W} {dy + 70:.0f} Q {W / 2} {dy + 50:.0f} 0 {dy + 80:.0f} Z", "#1a1008", stroke="#0a0604", sw=3))
        out.append(P(f"M 40 {dy + 20:.0f} Q {W / 2} {dy + 8:.0f} {W - 40} {dy + 22:.0f}", stroke="#5a4028", sw=6, op=.6))
    for px in (70, 730):
        out.append(R(px - 3, y0 - 20, 6, 90, "#0e0a14") + C(px, y0 - 28, 12, "#ffe6a8", flt="glow") + rglow(px, y0 - 28, 50, "#ffcf7a", .35))
    out.append(mist(-100, y0 + 20, W + 200, 90, n=5, color="#c8b8c0", op=.14, seed=seed))
    return "".join(out)


def flame_wall(x0, x1, ybase, ytop, seed=1, col="#ffb03a", text=None, tsize=30, op=1.0):
    """A wall of living gold Stakefire spanning x0..x1 from ybase up to ytop, with optional burning rule text across it."""
    from random import Random
    rnd = Random(seed)
    w, hh = x1 - x0, ybase - ytop
    out = [R(x0, ytop + hh * .25, w, hh * .75, "#ff8a1a", op=.28 * op, flt="blur14"),
           rglow((x0 + x1) / 2, ytop + hh * .6, max(w, hh) * .7, "#ffb040", .35 * op)]
    for layer, (c, k) in enumerate(((col, 1.0), ("#ffd98a", .72), ("#fff4c8", .44))):
        d = f"M {x0} {ybase}"
        n = max(5, int(w / 34))
        for i in range(n):
            xa, xb = x0 + w * i / n, x0 + w * (i + 1) / n
            top = ytop + hh * (1 - k) + rnd.uniform(0, hh * .16) + (hh * .12 if layer else 0)
            d += f" L {xa:.0f} {ybase - hh * .5 * k:.0f} Q {(xa + xb) / 2 - 8:.0f} {top + hh * .3:.0f} {(xa + xb) / 2 + rnd.uniform(-8, 8):.0f} {top:.0f} Q {xb - 4:.0f} {top + hh * .35:.0f} {xb:.0f} {ybase - hh * .5 * k:.0f}"
        d += f" L {x1} {ybase} Z"
        out.append(P(d, c, op=(.88 if layer == 0 else .9) * op, flt="glow" if layer == 0 else None))
    if text:
        lines = text.split("|")
        for i, ln in enumerate(lines):
            ty = ytop + hh * .55 + i * (tsize + 4) - (len(lines) - 1) * (tsize + 4) / 2
            out.append(T((x0 + x1) / 2, ty, ln, tsize, "#fff8d8", font="VT323", anchor="middle", weight="bold", stroke="#4a1400", sw=5, op=.97 * op))
    return "".join(out)


def loc_labyrinth(W, h, seed=1, hue="gold", wall=True, hy=.55):
    """The Rule-Labyrinth (Stakefire Labyrinth) under Lanternhall: a stone vault corridor tinted by hue (gold, green, blue, red) with a gold flame-wall across it."""
    tint = {"gold": "#ffb03a", "green": "#5aff9a", "blue": "#5ab0ff", "red": "#ff5a3a"}.get(hue, "#ffb03a")
    out = [loc_corridor(W, h, seed=seed, hy=hy)]
    out.append(R(0, 0, W, h, tint, op=.12))
    out.append(rglow(W / 2, h * hy, 360, tint, .28))
    if wall:
        y0 = h * hy
        out.append(flame_wall(W * .38, W * .62, y0 + 50, y0 - 150, seed=seed))
    return "".join(out)


def reading_halo(cx, cy, r=150, n=12, glow="#6ab8ff", spin=0.0, droop=False, cracked=0, s=1.0):
    """Auditor Reading Chair halo: a ring of blue lenses on jointed brass arms around (cx, cy). droop=True: dead and hanging; cracked=N: first N lenses shattered."""
    out = []
    for i in range(n):
        a = math.radians(i * 360 / n + spin)
        lx, ly = cx + math.cos(a) * r * 1.15, cy + math.sin(a) * r * .8
        if droop:
            ly += 40 * s
        ax, ay = cx + math.cos(a) * r * 2.2, cy + math.sin(a) * r * 1.5 - 60
        mx, my = (ax + lx) / 2 + 14, (ay + ly) / 2 - 18
        out.append(P(f"M {ax:.0f} {ay:.0f} L {mx:.0f} {my:.0f} L {lx:.0f} {ly:.0f}", stroke="#2a2018", sw=11 * s))
        out.append(P(f"M {ax:.0f} {ay:.0f} L {mx:.0f} {my:.0f} L {lx:.0f} {ly:.0f}", stroke="#b8924a", sw=6 * s))
        out.append(C(mx, my, 6 * s, "#e8c878", stroke="#2a2018", sw=2))
        rr = 26 * s
        if droop:
            out.append(C(lx, ly, rr, "#2a2e36", stroke="#6a5a38", sw=5))
            out.append(C(lx, ly, rr * .6, "#0c1018"))
        elif i < cracked:
            out.append(C(lx, ly, rr, "#1a2230", stroke="#b8924a", sw=5) + cracks(lx, ly, n=5, length=rr * .9, color="#dff2ff", seed=i + 3, sw=2))
        else:
            out.append(rglow(lx, ly, rr * 2.6, glow, .45) + C(lx, ly, rr, "#0c1a2e", stroke="#b8924a", sw=5))
            out.append(C(lx, ly, rr * .68, glow, op=.8, flt="glow") + C(lx - rr * .2, ly - rr * .2, rr * .17, "#fff", op=.9))
    return "".join(out)


def loc_reading_room(W, h, seed=1, chair=True, halo=True, hy=.72, glow="#6ab8ff"):
    """The Reading Room under Lanternhall: a smooth white circular chamber, cold light, curved wall panels, ringed floor, a tall chair at the centre inside a halo of blue lenses on brass arms (chair=False / halo=False to omit)."""
    fy = h * hy
    out = [vgrad(W, h, [(0, "#8a98b0"), (.55, "#cdd6e4"), (1, "#9aa6ba")])]
    for i in range(-5, 6):
        x = W / 2 + i * 150
        out.append(P(f"M {x * 1.0:.0f} 0 Q {W / 2 + (x - W / 2) * 1.12:.0f} {fy * .5:.0f} {W / 2 + (x - W / 2) * 1.2:.0f} {fy:.0f}", stroke="#7a889c", sw=3, op=.55))
    out.append(R(0, 0, W, h * .09, "#f4f8ff", op=.5) + rglow(W / 2, 0, W * .6, "#ffffff", .45))
    out.append(R(0, fy, W, h - fy, "#6a7688") + R(0, fy, W, 6, "#ffffff", op=.35))
    for k in range(1, 5):
        out.append(E(W / 2, fy + (h - fy) * .55, 120 * k + 40, (h - fy) * .09 * k, "none", stroke="#aab6c8", sw=2, op=.5))
    if chair:
        cx = W / 2
        out.append(E(cx, fy + 14, 120, 18, "#000", op=.4, flt="blur6"))
        out.append(R(cx - 70, fy - 250, 140, 250, "#242028", rx=18, stroke="#0a080c", sw=4))
        out.append(R(cx - 92, fy - 90, 40, 100, "#34303a", rx=8, stroke="#0a080c", sw=3) + R(cx + 52, fy - 90, 40, 100, "#34303a", rx=8, stroke="#0a080c", sw=3))
        out.append(R(cx - 80, fy - 70, 160, 30, "#34303a", rx=8))
    if halo:
        out.append(reading_halo(W / 2, fy - 210, r=130, n=10, glow=glow, s=.9))
    out.append(R(0, 0, W, h, "#10182a", op=.12))
    return "".join(out)


def loc_stairwell(W, h, seed=1):
    """A narrow Lanternhall stone stairwell seen from the landing: heavy stone walls, a flight of steps climbing to a dim lantern, cold shadow."""
    out = [vgrad(W, h, [(0, "#0e0c16"), (1, "#1c1624")])]
    for i in range(9):
        y = h * .86 - i * h * .075
        x0 = 260 + i * 36
        out.append(R(x0, y, W - x0 - 60 + i * 20, h * .07, "#2c2434" if i % 2 else "#34293c", stroke="#0a0810", sw=2))
        out.append(R(x0, y, W - x0 - 60 + i * 20, 4, "#6a5a78", op=.4))
    out.append(P(f"M 0 0 L 240 {h * .12:.0f} L 240 {h * .9:.0f} L 0 {h} Z", "#1a141f") + P(f"M {W} 0 L {W - 60} {h * .1:.0f} L {W - 60} {h * .5:.0f} L {W} {h * .55:.0f} Z", "#1a141f"))
    for r in range(8):
        out.append(R(0, 50 + r * h * .11, 240, 2, "#0a0810", op=.6))
    out.append(rglow(W * .72, h * .2, 260, "#ffcf8a", .35) + C(W * .72, h * .2, 14, "#fff0c0", flt="glow"))
    out.append(mist(0, h * .5, W, h * .5, n=4, color="#4a3a66", op=.16, seed=seed))
    return "".join(out)


# ---------------------------------------------------------------- Arc 2: the trunks and the Weeping Vents
def pipe_band(x0, y0, x1, y1, th=60, col="#6a4a24", hi="#d8a85a", bands=7, glow=False):
    """A brass-banded trunk pipe drawn as a thick tube between two points (round highlight, rivet bands)."""
    ang = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(ang), math.cos(ang)
    hx, hy_ = th / 2 * nx, th / 2 * ny
    g = P(f"M {x0 + hx:.1f} {y0 + hy_:.1f} L {x1 + hx:.1f} {y1 + hy_:.1f} L {x1 - hx:.1f} {y1 - hy_:.1f} L {x0 - hx:.1f} {y0 - hy_:.1f} Z", col, stroke="#120a06", sw=3)
    g += P(f"M {x0 - hx * .55:.1f} {y0 - hy_ * .55:.1f} L {x1 - hx * .55:.1f} {y1 - hy_ * .55:.1f}", stroke=hi, sw=max(2, th * .12), op=.55, flt="blur4")
    g += P(f"M {x0 + hx * .7:.1f} {y0 + hy_ * .7:.1f} L {x1 + hx * .7:.1f} {y1 + hy_ * .7:.1f}", stroke="#05030a", sw=max(2, th * .18), op=.5)
    for i in range(bands):
        t = (i + .5) / bands
        bx, by = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        g += P(f"M {bx + hx * 1.06:.1f} {by + hy_ * 1.06:.1f} L {bx - hx * 1.06:.1f} {by - hy_ * 1.06:.1f}", stroke="#b8883a", sw=max(3, th * .13)) \
            + P(f"M {bx + hx * 1.06:.1f} {by + hy_ * 1.06:.1f} L {bx - hx * 1.06:.1f} {by - hy_ * 1.06:.1f}", stroke="#2a1808", sw=1.5, op=.7)
    if glow:
        g += P(f"M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}", stroke="#9a6cff", sw=th * .5, op=.18, flt="blur14")
    return g


def loc_trunk_pipe(W, h, seed=1, horizon=.55, mode="side"):
    """A colossal brass-banded trunk pipe in the Spill, running off into the mist on stone pylons (mode 'side'); mode 'top' = the pipe's top surface seen from a walker, a broad brass deck vanishing into mist."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    g = vgrad(W, h, [(0, "#0d0618"), (.5, "#2a1448"), (1, "#0a0614")]) + rglow(W * .3, hy, W * .5, "#8a5cff", .25)
    g += particles(0, 0, W, hy, n=24, color="#c9a5ff", rmax=1.8, seed=seed)
    if mode == "top":
        g += R(0, hy, W, h - hy, "#120a1e")
        vx = W * .4
        g += P(f"M {vx - 20:.0f} {hy:.0f} L {vx + 20:.0f} {hy:.0f} L {W + 160} {h} L -160 {h} Z", "#6a4a24", stroke="#120a06", sw=3)
        g += P(f"M {vx - 6:.0f} {hy:.0f} L {vx + 6:.0f} {hy:.0f} L {W * .75:.0f} {h} L {W * .25:.0f} {h} Z", "#d8a85a", op=.22, flt="blur14")
        for i in range(9):
            t = (i / 9) ** 1.8
            y = hy + (h - hy) * (t + .02)
            half = 20 + (W * .5 + 160 - 20) * (t + .02)
            g += P(f"M {vx - half:.0f} {y:.0f} L {vx + half:.0f} {y:.0f}", stroke="#b8883a", sw=3 + t * 16) + P(f"M {vx - half:.0f} {y + 2 + t * 8:.0f} L {vx + half:.0f} {y + 2 + t * 8:.0f}", stroke="#120a06", sw=1.5 + t * 3, op=.6)
        g += mist(-60, hy - 30, W + 120, 120, n=6, color="#6a4aa8", op=.4, seed=seed, rmin=80, rmax=200)
        return g
    g += drowned_ruins(W, h, horizon=horizon, seed=seed, detail=.6) + silt_ground(W, h, hy + h * .08, seed=seed)
    y0, y1 = h * .46, hy - 8
    for x in (80, 250, 440, 640):
        top = y0 + (y1 - y0) * (x / W) * .0
        g += R(x - 20, hy - 70 + (x * .0), 40, h - hy + 70, "#2a2432", stroke="#0c0812", sw=3)
    g += pipe_band(-40, h * .5, W + 40, h * .62 - 120, 110, bands=9)
    g += mist(-60, hy - 20, W + 120, 120, n=6, color="#6a4aa8", op=.35, seed=seed + 1, rmin=80, rmax=190)
    return g


def loc_weeping_vents(W, h, seed=1, horizon=.62, surge=False):
    """The Weeping Vents: a vast crater basin with a black lake, seven colossal brass-and-stone chimneys exhaling towering violet-black plumes that roll out over the land (the Spill). surge=True makes every plume erupt."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    g = vgrad(W, h, [(0, "#06020c"), (.5, "#1c0c34"), (1, "#0a0614")])
    g += rglow(W * .5, hy, W * .7, "#6a3acc", .35 if surge else .22)
    xs = [95, 215, 330, 450, 560, 665, 745]
    sizes = [.8, 1.0, .75, 1.1, .85, 1.0, .7]
    # far crater rim
    rim = f"M 0 {hy:.0f} " + "".join(f"L {x} {hy - rnd.uniform(6, 34):.0f} " for x in range(40, W, 60)) + f"L {W} {hy:.0f} L {W} {h} L 0 {h} Z"
    g += P(rim, "#0a0614")
    g += R(0, hy, W, h * .95 - hy, "#04030a") + E(W * .5, hy + (h - hy) * .35, W * .52, (h - hy) * .3, "#0c0a22", op=.8)
    for i in range(14):
        g += E(rnd.uniform(60, W - 60), rnd.uniform(hy + 12, h * .9), rnd.uniform(30, 90), rnd.uniform(2, 4), "none", stroke="#6a5ad8", sw=1.2, op=round(rnd.uniform(.15, .4), 2))
    # plumes first, behind chimneys
    for x, sz in zip(xs, sizes):
        by = hy + 18 + sz * 36
        top = h * (.04 if surge else .12)
        pl = ""
        steps = 7
        for k in range(steps):
            t = k / (steps - 1)
            y = by - 60 * sz - (by - top) * t
            r = 26 * sz + 120 * t * (1.5 if surge else 1.0) * sz
            pl += E(x + rnd.uniform(-20, 20) * t, y, r * .55, r * .8, "#7a4ac8" if k % 2 else "#4a2490", op=.95)
        g += G(pl, 0, 0, 1, flt="blur14", op=.95 if surge else .85)
        g += P(f"M {x} {by - 70 * sz:.0f} L {x + 30 * sz:.0f} {top:.0f}", stroke="#c9a5ff", sw=3, op=.18, flt="blur6")
    for x, sz in zip(xs, sizes):
        by = hy + 18 + sz * 36
        ch = 110 * sz
        cw = 34 * sz
        g += E(x, by, cw * 1.7, 8 * sz, "#000", op=.6, flt="blur6")
        g += P(f"M {x - cw:.0f} {by:.0f} L {x - cw * .62:.0f} {by - ch:.0f} L {x + cw * .62:.0f} {by - ch:.0f} L {x + cw:.0f} {by:.0f} Z", "#2c2630", stroke="#0c0812", sw=3)
        for k in (.25, .55, .85):
            g += P(f"M {x - cw * (1 - .38 * k):.0f} {by - ch * k:.0f} L {x + cw * (1 - .38 * k):.0f} {by - ch * k:.0f}", stroke="#b8883a", sw=5 * sz + 1)
        g += E(x, by - ch, cw * .66, 6 * sz, "#b48cff", op=.9) + rglow(x, by - ch, 60 * sz, "#9a6cff", .6 if surge else .35)
    # mist rolling out over the land at the rim
    g += mist(-80, hy - 40, W + 160, 120, n=8, color="#5a3a9a", op=.45, seed=seed, rmin=90, rmax=220)
    # near rim silhouette
    nr = f"M 0 {h} L 0 {h * .9:.0f} " + "".join(f"L {x} {h * .9 + rnd.uniform(-10, 14):.0f} " for x in range(60, W + 60, 70)) + f"L {W} {h} Z"
    g += P(nr, "#05030a", stroke="#1a1030", sw=2)
    return g


# ---------------------------------------------------------------- Chapter 18: the Harvest
def harvest_bell(x, y, s=1, glow="#ffd9a0"):
    """The colossal green-bronze HARVEST BELL hanging from a crossbeam (x,y = top of the beam centre), lantern sigils round the rim."""
    g = R(-210, -14, 420, 28, "#2a2018", stroke="#0a0604", sw=3) + R(-210, -14, 420, 5, "#8a6a40", op=.5)
    g += R(-18, 14, 36, 40, "#3a2a1a", stroke="#0a0604", sw=2)
    body = P("M -40,54 C -70,80 -110,170 -150,300 C -170,350 -176,380 -190,420 L 190,420 C 176,380 170,350 150,300 C 110,170 70,80 40,54 Z", "#3f7a5c", stroke="#0a1a12", sw=4)
    body += P("M -34,60 C -62,90 -96,170 -134,300 L -96,300 C -66,170 -40,100 -22,62 Z", "#7ac0a0", op=.35)
    body += P("M 34,60 C 62,90 96,170 134,300 L 150,300 C 110,170 70,80 40,54 Z", "#14301f", op=.45)
    for yy in (150, 250, 380):
        body += P(f"M {-60 - (yy - 150) * .42:.0f},{yy} Q 0,{yy + 16} {60 + (yy - 150) * .42:.0f},{yy}", stroke="#c8a060", sw=7, op=.85)
    for i, xx in enumerate((-90, -30, 30, 90)):
        body += C(xx, 330, 15, "none", stroke="#d8c080", sw=2.5, op=.8) + P(f"M {xx - 8} 330 L {xx + 8} 330 M {xx} 322 L {xx} 338", stroke="#d8c080", sw=2, op=.8)
    for xx, yy in ((-70, 200), (60, 210), (-20, 120)):
        body += E(xx, yy, 18, 9, "#7ac0a0", op=.35, flt="blur4")
    body += E(0, 420, 190, 18, "#0a1a12") + E(0, 418, 176, 11, "#050a08")
    g += body + C(0, 422, 24, "#2a2018", stroke="#0a0604", sw=2)
    return G(rglow(0, 250, 300, glow, .22) + g, x, y, s)


def loc_harvest_bell(W, h, seed=1, dawn=True):
    """The summit of the Crown at dawn: a stone parapet above a sea of misty rooftops, the huge Harvest Bell hung from a beam, a rope trailing down."""
    out = [vgrad(W, h, [(0, "#3a3060"), (.45, "#c88a80"), (.7, "#f0c090"), (1, "#5a4a60")] if dawn else [(0, "#10142a"), (1, "#3a3a60")])]
    out.append(rglow(W * .22, h * .56, 330, "#ffe2b0", .6) + C(W * .22, h * .56, 36, "#fff4d8", op=.9, flt="glow"))
    out.append(particles(0, 0, W, h * .3, n=26, color="#ffffff", rmax=1.2, seed=seed, op=.5))
    from random import Random
    rnd = Random(seed)
    for layer, (col, base) in enumerate((("#8a6a78", .72), ("#5a4660", .8))):
        x = -30
        while x < W + 30:
            bw = rnd.uniform(50, 110)
            top = h * base - rnd.uniform(.4, 1) * h * .1
            out.append(R(x, top, bw, h * .5, col, op=.9))
            x += bw - 2
    out.append(mist(0, h * .62, W, h * .2, n=6, color="#f0d8c8", op=.3, seed=seed, rmin=70, rmax=170))
    out.append(R(0, h * .86, W, h * .14, "#2a2230") + R(0, h * .86, W, 8, "#8a7a88", op=.6))
    for i in range(7):
        out.append(R(i * 128 + 10, h * .8, 70, h * .06, "#3a3040", stroke="#1a141c", sw=2))
    out.append(harvest_bell(W * .56, 0, s=min(1.0, h / 600 * .95)))
    return "".join(out)


def loc_great_shrine(W, h, seed=1):
    """The GREAT SHRINE chamber in the Crown: a vast white marble hall dominated by a towering wall of gold and crystal pulsing with light, gold sigils on the floor."""
    out = [vgrad(W, h, [(0, "#16141e"), (.5, "#2a2838"), (1, "#14121a")])]
    y0 = h * .72
    out.append(R(0, y0, W, h - y0, "#b8b8c8") + R(0, y0, W, h - y0, "#10101c", op=.45))
    out.append(R(110, 0, 580, y0 + 4, "#f6e6a8", stroke="#c89a30", sw=5))
    out.append(rglow(400, y0 * .5, 520, "#fff0b0", .65))
    for i in range(9):
        x = 130 + i * 62
        out.append(P(f"M {x} {y0} L {x - 12} {y0 * .42:.0f} L {x + 6} 18 L {x + 30} {y0 * .4:.0f} L {x + 40} {y0} Z", "#fff8d8", stroke="#e0b850", sw=2, op=.85))
        out.append(P(f"M {x + 8} {y0 - 6} L {x + 4} 60", stroke="#ffffff", sw=3, op=.55))
    out.append(C(400, y0 * .42, 70, "#ffffff", op=.55, flt="blur14") + C(400, y0 * .42, 28, "#fffbe8", flt="glow"))
    for x in (40, 760):
        out.append(R(x - 34, 0, 68, y0 + 6, "#d8d8e0", stroke="#8a8a98", sw=2) + R(x - 34, 0, 14, y0, "#8a8a9a", op=.5))
    for k, (x, y, r) in enumerate(((400, y0 + (h - y0) * .55, 160), (130, y0 + (h - y0) * .35, 60), (670, y0 + (h - y0) * .35, 60))):
        out.append(E(x, y, r * 1.5, r * .3, "none", stroke="#d8a830", sw=4, op=.85) + E(x, y, r, r * .2, "none", stroke="#d8a830", sw=3, op=.85))
    out.append(R(0, 0, W, h, "#0a0814", op=.18) + vignette(W, h, .5))
    return "".join(out)


def loc_ledger_vault(W, h, seed=1):
    """The LOWER LEDGER vault under Vigil HQ: a long dark vault in perspective, shelves of white leather ledgers with gold Tally sigils, cold lantern light."""
    from random import Random
    rnd = Random(seed)
    y0 = h * .56
    out = [vgrad(W, h, [(0, "#0a0910"), (1, "#16141e")])]
    out.append(P(f"M 0 0 L {W * .36} {y0 - 120} L {W * .36} {y0 + 70} L 0 {h} Z", "#16131c") + P(f"M {W} 0 L {W * .64} {y0 - 120} L {W * .64} {y0 + 70} L {W} {h} Z", "#16131c"))
    out.append(P(f"M 0 {h} L {W * .36} {y0 + 70} L {W * .64} {y0 + 70} L {W} {h} Z", "#201c26"))
    out.append(rglow(W / 2, y0 - 20, 160, "#9ac0ff", .3))
    for side in (-1, 1):
        for r in range(7):
            xa = 0 if side < 0 else W
            xb = W * .36 if side < 0 else W * .64
            ya0 = 30 + r * 70
            yb0 = (y0 - 120) + r * 27
            out.append(P(f"M {xa} {ya0} L {xb} {yb0} L {xb} {yb0 + 8} L {xa} {ya0 + 14} Z", "#3a3040", op=.9))
            for k in range(10):
                if rnd.random() < .85:
                    u0, u1 = k / 10, (k + .75) / 10
                    xx0 = xa + (xb - xa) * u0 ** 1.3
                    xx1 = xa + (xb - xa) * u1 ** 1.3
                    yy0 = ya0 + (yb0 - ya0) * u0 ** 1.3
                    yy1 = ya0 + (yb0 - ya0) * u1 ** 1.3
                    hh = 52 * (1 - u0 * .62)
                    out.append(P(f"M {xx0:.0f} {yy0:.0f} L {xx1:.0f} {yy1:.0f} L {xx1:.0f} {yy1 - hh * .8:.0f} L {xx0:.0f} {yy0 - hh:.0f} Z", "#e8e4ec", stroke="#6a6070", sw=1, op=.85))
                    out.append(P(f"M {xx0 + (xx1 - xx0) * .3:.0f} {yy0 - hh * .5:.0f} l {(xx1 - xx0) * .4:.0f} 0", stroke="#d8a830", sw=2, op=.8))
    out.append(R(0, 0, W, h, "#080810", op=.35) + vignette(W, h, .6))
    return "".join(out)


def loc_iron_door(W, h, seed=1):
    """A dark stone corridor beneath Vigil HQ ending in a heavy iron door stamped LOWER LEDGER with a red wax seal boss; lantern-lit floor."""
    y0 = h * .62
    out = [vgrad(W, h, [(0, "#0a0910"), (1, "#14111a")])]
    out.append(P(f"M 0 0 L {W * .3} {y0 - 200} L {W * .3} {y0 + 60} L 0 {h} Z", "#1a1620") + P(f"M {W} 0 L {W * .7} {y0 - 200} L {W * .7} {y0 + 60} L {W} {h} Z", "#1a1620"))
    out.append(P(f"M 0 {h} L {W * .3} {y0 + 60} L {W * .7} {y0 + 60} L {W} {h} Z", "#241f2a"))
    d = R(W * .3, y0 - 200, W * .4, 260, "#2a2a32", stroke="#0a0a10", sw=4)
    for i in range(6):
        d += R(W * .3, y0 - 200 + i * 44, W * .4, 3, "#0a0a10", op=.8)
    for i in range(5):
        d += C(W * .3 + 18 + i * (W * .4 - 36) / 4, y0 - 180, 5, "#5a5a66")
    d += R(W * .5 - 4, y0 - 200, 8, 260, "#0a0a10", op=.7)
    d += C(W * .5, y0 - 70, 32, "#8a1a22", stroke="#2a0608", sw=3) + C(W * .5, y0 - 70, 20, "none", stroke="#d8a830", sw=2, op=.8)
    d += T(W * .5, y0 - 140, "LOWER LEDGER", 22, "#c8c0b0", font="VT323", anchor="middle")
    d += T(W * .5, y0 - 118, "CONCORD SEAL - NO ENTRY", 17, "#c8c0b0", font="VT323", anchor="middle")
    out.append(d)
    out.append(vignette(W, h, .65))
    return "".join(out)


def loc_ashmere(W, h, seed=1, horizon=.56, smoke=True):
    """Ashmere, a drowned city of the Seven Crowns: half-sunk towers along a black canal, a ruined granary tower smoking on the right."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#0b0618"), (.45, "#2a1546"), (.78, "#6a3a6a"), (1, "#1a0f2a")])]
    out.append(rglow(W * .3, hy - 40, W * .4, "#d8b0e8", .22))
    for layer, (col, n, hm) in enumerate((("#2a1a40", 9, .3), ("#180e2a", 7, .42))):
        for i in range(n):
            x = rnd.uniform(-30, W)
            w = rnd.uniform(40, 90) * (1 + layer * .3)
            top = hy - rnd.uniform(.1, hm) * h
            out.append(P(f"M {x:.0f},{hy + 8} L {x + rnd.uniform(-5, 5):.0f},{top + 14:.0f} L {x + w * .4:.0f},{top:.0f} "
                         f"L {x + w * .7:.0f},{top + rnd.uniform(6, 26):.0f} L {x + w:.0f},{top + 20:.0f} L {x + w:.0f},{hy + 8} Z", col))
            if layer == 1:
                for wy in range(int(top + 34), int(hy - 10), 38):
                    out.append(R(x + w * .3, wy, w * .14, 16, "#05030a", rx=5))
    gx, gw = W * .66, 110
    gt = hy - h * .52
    out.append(P(f"M {gx},{hy + 8} L {gx + 4},{gt + 40} L {gx + 18},{gt + 20} L {gx + 40},{gt + 34} L {gx + 62},{gt} L {gx + 84},{gt + 28} L {gx + gw},{gt + 50} L {gx + gw - 4},{hy + 8} Z",
                 "#0f0a1a", stroke="#3a2650", sw=2))
    out.append(R(gx + 36, gt + 90, 26, 34, "#e8a050", rx=4, op=.7, flt="glow") + R(gx + 30, hy - 60, 40, 60, "#05030a", rx=18))
    if smoke:
        out.append(mist(gx - 30, gt - 150, 200, 190, n=6, color="#3a3040", op=.55, seed=seed + 4, rmin=30, rmax=70))
    out.append(vgrad(W, h - hy, [(0, "#1a1028"), (1, "#05030a")], 0, hy))
    out.append(P(f"M {W * .47},{hy + 8} L {W * .53},{hy + 8} L {W * .92},{h} L {W * .08},{h} Z", "#04030a"))
    out.append(P(f"M {W * .47},{hy + 8} L {W * .08},{h}", stroke="#4a3a6a", sw=2, op=.6) + P(f"M {W * .53},{hy + 8} L {W * .92},{h}", stroke="#4a3a6a", sw=2, op=.6))
    for _ in range(18):
        t = rnd.uniform(.05, 1)
        y = hy + 12 + t * (h - hy - 12)
        xm = W * .5 + rnd.uniform(-.4, .4) * t * W * .4
        out.append(R(xm - 30 * t, y, 60 * t + 10, 1.8, "#8a7ac8", op=round(rnd.uniform(.12, .4), 2)))
    out.append(mist(-80, hy - 20, W + 160, 120, n=7, color="#8a6ab0", op=.3, seed=seed + 1, rmin=120, rmax=240))
    return "".join(out)


def loc_granary(W, h, seed=1, fires=3):
    """Inside the Ashmere granary tower: a cavernous smoky hall of beams, hanging fungus strips, rag shelters, cookfires and huddled silhouettes."""
    from random import Random
    rnd = Random(seed)
    fl = h * .78
    out = [vgrad(W, h, [(0, "#0a0608"), (.5, "#201210"), (1, "#0a0605")])]
    for i in range(7):
        x = i * W / 6
        out.append(P(f"M {x - 18:.0f},0 L {x + 18:.0f},0 L {x + 14:.0f},{fl:.0f} L {x - 14:.0f},{fl:.0f} Z", "#150c0a", op=.8))
    for y in (h * .12, h * .24):
        out.append(R(0, y, W, 16, "#120a08") + R(0, y + 2, W, 2, "#3a2418", op=.6))
    for k in range(22):
        x = rnd.uniform(10, W - 10)
        y0 = h * (.12 if rnd.random() < .5 else .24) + 16
        ln = rnd.uniform(30, 110)
        out.append(P(f"M {x:.0f},{y0:.0f} q {rnd.uniform(-8, 8):.0f},{ln / 2:.0f} {rnd.uniform(-6, 6):.0f},{ln:.0f}", stroke="#6a6a58", sw=rnd.uniform(3, 6), op=.75))
    out.append(R(0, fl, W, h - fl, "#0c0807") + R(0, fl, W, 3, "#3a2418", op=.6))
    for i in range(5):
        x = 30 + i * 160 + rnd.uniform(-20, 20)
        w = rnd.uniform(110, 150)
        top = fl - rnd.uniform(70, 120)
        out.append(P(f"M {x:.0f},{fl:.0f} L {x + w * .35:.0f},{top:.0f} L {x + w:.0f},{fl:.0f} Z", "#2a2220", stroke="#0a0605", sw=2, op=.9))
        out.append(P(f"M {x + w * .35:.0f},{top:.0f} L {x + w * .5:.0f},{fl:.0f}", stroke="#4a3a30", sw=1.5, op=.6))
    for i in range(fires):
        fx = W * (i + .6) / (fires + .2)
        out.append(rglow(fx, fl + 10, 220, "#ff8a2a", .5) + P(f"M {fx - 14:.0f},{fl + 18:.0f} q 4,-30 14,-34 q 10,4 14,34 Z", "#ffb040", flt="glow") + E(fx, fl + 18, 26, 6, "#1a0c06"))
        out.append(mist(fx - 60, fl - 260, 120, 240, n=4, color="#3a3030", op=.4, seed=seed + i, rmin=30, rmax=60))
    rid = uid("hs")
    out.append(f'<defs><g id="{rid}">{human_silhouette(220, "#0a0606")}</g></defs>')
    for _ in range(9):
        sc = .8 + rnd.random() * .3
        out.append(f'<use href="#{rid}" transform="translate({rnd.uniform(60, W - 60):.0f},{fl + 40 + rnd.uniform(0, 30):.0f}) scale({sc:.2f},{sc:.2f})"/>')
    return "".join(out)


def windmill(x, y, s=1, col="#0c0814", rot=12, op=1.0):
    """A far windmill silhouette: tapered tower with four blades; base at (x, y)."""
    g = P(f"M {-14},0 L {-8},{-90} L {8},{-90} L {14},0 Z", col, op=op) + P(f"M {-10},{-90} L 0,{-102} L 10,{-90} Z", col, op=op)
    bl = "".join(G(P("M 0,0 L 0,-70 M 0,-70 L 9,-70 L 9,-30 L 0,-30", col, stroke=col, sw=3, op=op), 0, -92, 1, rot=rot + a) for a in (0, 90, 180, 270))
    return G(g + bl, x, y, s)


def loc_stillwater(W, h, seed=1, horizon=.52, time="dusk", mills=True):
    """Stillwater's black mirror lake: far shore with turning windmills, sky by time (dawn|dusk|night), mirror water with reflections, mud shore strip at the bottom."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    sky = {"dawn": [(0, "#2a1e3a"), (.6, "#8a5a62"), (1, "#e8b088")], "dusk": [(0, "#0c0a16"), (.6, "#2a1c3a"), (1, "#7a4a5a")],
           "night": [(0, "#04060e"), (.6, "#0a1024"), (1, "#1c2448")]}[time]
    out = [vgrad(W, h, sky)]
    glowc = {"dawn": "#ffd0a0", "dusk": "#c87a6a", "night": "#5a6aff"}[time]
    out.append(rglow(W * .5, hy, W * .6, glowc, .3 if time != "night" else .14))
    if time == "night":
        out.append(particles(0, 0, W, hy * .8, n=40, color="#ffffff", rmax=1.1, seed=seed))
    out.append(P(f"M 0,{hy} L 0,{hy - 22} Q {W * .2},{hy - 40} {W * .4},{hy - 18} Q {W * .7},{hy - 44} {W},{hy - 20} L {W},{hy} Z", "#100a1a", op=.9))
    if mills:
        for mx, ms in ((W * .16, .55), (W * .33, .4), (W * .72, .5), (W * .88, .38)):
            out.append(windmill(mx, hy - 14, ms, rot=rnd.uniform(0, 80), col="#0e0818"))
    out.append(R(0, hy, W, h - hy, "#06050e"))
    for i in range(9):
        y = hy + 6 + (h - hy) * (i / 9) ** 1.4 * .8
        out.append(R(rnd.uniform(0, W * .6), y, rnd.uniform(120, 360), 2, glowc if i % 2 else "#8a7ad8", op=.22))
    out.append(P(f"M 0,{h * .9} Q {W * .3},{h * .86} {W * .6},{h * .91} T {W},{h * .88} L {W},{h} L 0,{h} Z", "#120c14"))
    out.append(R(0, h * .955, W, h * .045, "#0a070c"))
    for i in range(7):
        rx = rnd.uniform(0, W)
        out.append(P(f"M {rx:.0f},{h * .93:.0f} l {rnd.uniform(-6, 6):.0f},-30 M {rx + 6:.0f},{h * .93:.0f} l {rnd.uniform(-8, 8):.0f},-24", stroke="#1c1420", sw=2))
    return "".join(out)


def loc_cinders(W, h, seed=1, horizon=.5, sky="#2a1f2e"):
    """The Plain of Cinders: a vast gray ash field east of Stillwater, rusted siege engines, broken banners and half-buried colossal beast bones under a bruised sky."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#14101c"), (.6, sky), (1, "#6a5a62")])]
    out.append(rglow(W * .5, hy, W * .7, "#c8a48a", .22))
    out.append(P(f"M 0,{hy} L 0,{hy - 14} Q {W * .3},{hy - 30} {W * .55},{hy - 12} T {W},{hy - 18} L {W},{hy} Z", "#2a2230", op=.9))
    out.append(vgrad(W, h - hy, [(0, "#4a4248"), (.5, "#2c2830"), (1, "#16131a")], 0, hy))
    for i in range(10):
        y = hy + 8 + (h - hy) * (i / 10) ** 1.5
        out.append(P(f"M 0,{y:.0f} Q {W * .3:.0f},{y - 6:.0f} {W * .6:.0f},{y + 3:.0f} T {W},{y:.0f}", stroke="#7a6e76", sw=1.5, op=.25))
    for k in range(5):  # half-buried rib arcs of colossal beasts
        bx = rnd.uniform(40, W - 40)
        by = hy + (h - hy) * rnd.uniform(.25, .8)
        s = .5 + (by - hy) / (h - hy)
        for j in range(4):
            r = (40 + j * 5) * s
            out.append(P(f"M {bx + j * 24 * s:.0f},{by:.0f} q {-r * .2:.0f},{-r * 1.6:.0f} {r * .9:.0f},{-r * 1.5:.0f}", stroke="#b8aca6", sw=7 * s, op=.8))
    for k in range(3):  # siege engines
        ex = rnd.uniform(60, W - 120)
        ey = hy + (h - hy) * rnd.uniform(.2, .6)
        s = .5 + (ey - hy) / (h - hy) * .6
        out.append(G(R(-40, -20, 80, 20, "#2a1c16", stroke="#0a0604", sw=2) + P("M -30,-20 L 10,-90 L 24,-84 L -10,-20 Z", "#3a281c", stroke="#0a0604", sw=2) +
                     E(-28, 0, 16, 16, "#1a100c", stroke="#5a3a28", sw=3) + E(30, 0, 16, 16, "#1a100c", stroke="#5a3a28", sw=3), ex, ey, s))
    for k in range(6):  # broken banners
        bx = rnd.uniform(20, W - 20)
        by = hy + (h - hy) * rnd.uniform(.15, .9)
        s = .4 + (by - hy) / (h - hy) * .8
        out.append(G(P("M 0,0 L 4,-110 M 4,-110 l 36,8 l -8,18 l 10,16 l -38,-6", "#5a2a2a", stroke="#2a1a14", sw=3), bx, by, s, rot=rnd.uniform(-14, 14)))
    out.append(mist(0, hy - 10, W, (h - hy) * .5, n=8, color="#7a6e7e", op=.18, seed=seed))
    out.append(particles(0, hy, W, h - hy, n=30, color="#a89aa0", rmax=1.6, seed=seed, op=.5))
    return "".join(out)


def loc_tribunal(W, h, seed=1, hy=.5):
    """Vigil Fringe HQ inquiry hall: a dim stone hall with tall arches, hanging Vigil banners, a raised dark-wood judges' bench in the centre, a floor of flagstones and gallery rails at both sides."""
    from random import Random
    rnd = Random(seed)
    fy = h * hy
    out = [vgrad(W, h, [(0, "#0c0a12"), (.5, "#1c1822"), (1, "#0e0c14")])]
    for i in range(5):
        x = 80 + i * 160
        out.append(P(f"M {x - 50},{fy} L {x - 50},{fy * .45} Q {x},{fy * .1} {x + 50},{fy * .45} L {x + 50},{fy} Z", "#100d16", stroke="#2c2634", sw=3))
        out.append(rglow(x, fy * .6, 70, "#c8905a", .12))
    for x in (30, 770):
        out.append(R(x - 18, 0, 36, fy + 30, "#2a2430", stroke="#0a0810", sw=3))
    for x in (230, 570):
        out.append(P(f"M {x - 30},0 L {x + 30},0 L {x + 26},{fy * .7} L {x},{fy * .78} L {x - 26},{fy * .7} Z", "#5a1818", stroke="#1a0808", sw=2, op=.9) + P(f"M {x},{fy * .14} l 0,{fy * .36} M {x - 16},{fy * .3} l 32,0", stroke="#c8a85a", sw=3, op=.7))
    out.append(R(0, fy, W, h - fy, "#1a1620"))
    for i in range(1, 9):
        y = fy + (h - fy) * (i / 9) ** 1.5
        out.append(R(0, y, W, 2, "#0a0810", op=.7))
    out.append(R(170, fy - 24, 460, 70, "#2a1a14", stroke="#0a0604", sw=3) + R(170, fy - 24, 460, 8, "#5a3a28") + R(250, fy - 60, 300, 36, "#2a1a14", stroke="#0a0604", sw=3))
    out.append(P(f"M 0,{fy + 40} L 120,{fy + 40} L 120,{h} L 0,{h} Z", "#120e16", op=.7) + P(f"M {W},{fy + 40} L {W - 120},{fy + 40} L {W - 120},{h} L {W},{h} Z", "#120e16", op=.7))
    out.append(R(0, 0, W, h, "#0a0610", op=.2) + vignette(W, h, .6))
    return "".join(out)


def loc_white_study(W, h, seed=1, night=True):
    """Severin's private study in the Crown: white marble walls lined floor to ceiling with shelves of white-leather ledgers with gold spines, a pale marble floor, cold lamp light (night=True dims it)."""
    from random import Random
    rnd = Random(seed)
    out = [vgrad(W, h, [(0, "#9aa0b4"), (.6, "#c8ccda"), (1, "#7a8098")])]
    rows = 6
    for r in range(rows):
        y = 30 + r * (h * .72 / rows)
        out.append(R(0, y + 52, W, 8, "#8a8aa0") + R(0, y + 60, W, 3, "#3a3a50", op=.5))
        x = 0
        while x < W:
            bw = rnd.uniform(14, 28)
            bh = rnd.uniform(42, 58)
            out.append(R(x, y + 52 - bh, bw - 2, bh, rnd.choice(["#f2f0f4", "#e6e4ec", "#dcdae4"]), stroke="#8a8aa0", sw=1) + R(x + 2, y + 52 - bh * .7, bw - 6, 3, "#d8a830", op=.8))
            x += bw
    fy = h * .78
    out.append(R(0, fy, W, h - fy, "#b0b4c6") + R(0, fy, W, 6, "#6a6e84"))
    for i in range(1, 6):
        out.append(P(f"M {W * i / 6},{fy} L {W * (i / 6 - .5) * 2.4 + W / 2},{h}", stroke="#8a8ea4", sw=1.5, op=.6))
    out.append(rglow(W * .5, h * .3, 380, "#fff4d8", .35))
    if night:
        out.append(R(0, 0, W, h, "#0a1030", op=.5))
    out.append(vignette(W, h, .55))
    return "".join(out)


def loc_ashgrave_room(W, h, seed=1, rain=True):
    """An elegant white room high in the Ashgrave tower: pale panelled walls, a tall arched window with rain-streaked glass on a stormy city, a pale rug and gilt trim."""
    out = [vgrad(W, h, [(0, "#d8d4dc"), (.6, "#ece8ee"), (1, "#b8b0bc")])]
    for x in range(40, 800, 120):
        out.append(R(x, h * .12, 90, h * .6, "#ebe6ec", stroke="#c4bccb", sw=2) + R(x + 8, h * .12 + 8, 74, h * .6 - 16, "none", stroke="#d8c8a0", sw=1.5, op=.7))
    wx, wy, ww, wh = 250, h * .08, 300, h * .66
    out.append(P(f"M {wx},{wy + wh} L {wx},{wy + 90} Q {wx + ww / 2},{wy - 40} {wx + ww},{wy + 90} L {wx + ww},{wy + wh} Z", "#2a3248", stroke="#c8a85a", sw=8))
    out.append(R(wx + 10, wy + wh * .5, ww - 20, wh * .5 - 6, "#14182a", op=.8) + rglow(wx + ww / 2, wy + wh * .5, 140, "#ffcf8a", .22))
    for i in range(6):
        bx = wx + 30 + i * 46
        out.append(R(bx, wy + wh * .55 - (i % 3) * 22, 30, wh * .45, "#0e1220", op=.8))
    if rain:
        out.append(rain_lines(wx, wy, ww, wh))
    out.append(P(f"M {wx + ww / 2},{wy + 30} L {wx + ww / 2},{wy + wh}", stroke="#c8a85a", sw=4) + P(f"M {wx},{wy + wh * .45} L {wx + ww},{wy + wh * .45}", stroke="#c8a85a", sw=4))
    out.append(R(0, h * .78, W, h * .22, "#a89aa8") + E(400, h * .92, 300, 40, "#8a7a98", op=.7) + R(0, h * .78, W, 8, "#c8a85a", op=.7))
    out.append(R(0, 0, W, h, "#10142a", op=.25) + vignette(W, h, .5))
    return "".join(out)


def rain_lines(x, y, w, h, n=40):
    from random import Random
    rnd = Random(int(w))
    s = ""
    for i in range(n):
        a = x + rnd.uniform(6, w - 6)
        b = y + rnd.uniform(60, h - 30)
        s += P(f"M {a:.0f},{b:.0f} l -3,{rnd.uniform(16, 40):.0f}", stroke="#b8c8ee", sw=1.4, op=.35)
    return s


def loc_pipe_inside(W, h, seed=1, depth=14, glow="#6a8aff"):
    """The inside of a trunk conduit seen straight down its length: concentric brass-banded rings shrinking to a dark vanishing point, frost on the floor, a pale glow far ahead (colour via glow)."""
    from random import Random
    rnd = Random(seed)
    cx, cy = W * .5, h * .46
    out = [R(0, 0, W, h, "#0a0806")]
    for i in range(depth):
        t = i / depth
        k = (1 - t) ** 1.9
        rx, ry = 520 * k + 14, 480 * k + 12
        shade = int(40 + 70 * (1 - t) ** 2)
        col = f"#{shade + 20:02x}{shade:02x}{shade - 20:02x}"
        out.append(E(cx, cy, rx, ry, col, stroke="#120c06", sw=3 if i % 2 == 0 else 1.5))
    out.append(E(cx, cy, 20, 18, "#02020a") + rglow(cx, cy, 90, glow, .55))
    for i in range(9):
        a = i / 9 * 6.283
        out.append(P(f"M {cx + math.cos(a) * 26:.0f},{cy + math.sin(a) * 24:.0f} L {cx + math.cos(a) * 560:.0f},{cy + math.sin(a) * 520:.0f}", stroke="#1a1208", sw=2, op=.5))
    out.append(P(f"M 0,{h} L {cx - 40},{cy + 30} L {cx + 40},{cy + 30} L {W},{h} Z", "#9ab0c8", op=.35))
    for i in range(30):
        out.append(E(rnd.uniform(60, 740), rnd.uniform(h * .75, h), rnd.uniform(8, 26), 3, "#e8f0ff", op=.35))
    out.append(vignette(W, h, .6))
    return "".join(out)


def loc_siphon_chamber(W, h, seed=1, glow="#b8c8ff"):
    """The siphon chamber on the Crown's lower level: a cold white vaulted room, brass ribs, crystal conduits along the walls, a pale tiled floor."""
    from random import Random
    rnd = Random(seed)
    y0 = h * .7
    out = [vgrad(W, h, [(0, "#2a2c3c"), (.55, "#7a8098"), (1, "#3a3c4c")])]
    out.append(rglow(W / 2, h * .35, 380, glow, .35))
    for x in (60, 200, 600, 740):
        out.append(R(x - 24, 0, 48, y0 + 4, "#aeb4c6", stroke="#4a4e62", sw=2) + R(x - 24, 0, 10, y0, "#6a6e84", op=.55) + R(x + 8, 0, 10, y0, "#fff", op=.22))
        out.append(R(x - 30, y0 - 20, 60, 24, "#8a90a6", stroke="#3a3e52", sw=2))
    for i in range(5):
        out.append(P(f"M 0,{40 + i * 14} Q 400,{-40 + i * 10} {W},{40 + i * 14}", stroke="#b8893a", sw=5, op=.55))
    for x in (130, 670):
        out.append(P(f"M {x},0 L {x},{y0}", stroke="#c8d8ff", sw=10, op=.35) + P(f"M {x},0 L {x},{y0}", stroke="#fff", sw=3, op=.5, flt="glow"))
    out.append(R(0, y0, W, h - y0, "#9a9eb2"))
    for i in range(9):
        out.append(R(0, y0 + i * i * (h - y0) / 80, W, 2, "#4a4e62", op=.5))
    for k in range(10):
        x = rnd.uniform(0, W)
        out.append(P(f"M {W / 2 + (x - W / 2) * .15:.0f},{y0:.0f} L {x:.0f},{h}", stroke="#4a4e62", sw=1.5, op=.4))
    out.append(R(0, 0, W, h, "#0a0c1a", op=.3) + vignette(W, h, .5))
    return "".join(out)


def loc_archive_of_burdens(W, h, seed=1, cx=.5, vy=.42, lit=1.0):
    """The Archive of Burdens: a vast crystal hall in perspective, shelves rising into darkness on both sides of a central aisle, thousands of glass vessels each holding a glowing Knot (violet, gold, crimson)."""
    from random import Random
    rnd = Random(seed)
    vx, vyy = W * cx, h * vy
    out = [vgrad(W, h, [(0, "#04030a"), (.5, "#0e0a1c"), (1, "#080610")])]
    out.append(rglow(vx, vyy, 260, "#8a6aff", .22 * lit))
    out.append(P(f"M 0,{h} L {vx - 70},{vyy + 40} L {vx + 70},{vyy + 40} L {W},{h} Z", "#15101f"))
    out.append(P(f"M {vx - 12},{vyy + 40} L {vx + 12},{vyy + 40} L {W * .62},{h} L {W * .38},{h} Z", "#a8a0d8", op=.12))
    cols = {"v": ("#b48cff", "#e8dcff"), "g": ("#ffc850", "#fff0b0"), "r": ("#ff5a6a", "#ffc0c8")}
    pos = {"v": [], "g": [], "r": []}
    for side in (-1, 1):
        xa, xb = (0, vx - 70) if side < 0 else (W, vx + 70)
        for lv in range(9):
            t0 = lv / 9
            ya = -h * .15 + t0 * (h * 1.05)
            yb = vyy - 150 + (lv - 4) * 22 + 40
            out.append(P(f"M {xa:.0f},{ya:.0f} L {xb:.0f},{yb:.0f} L {xb:.0f},{yb + 5:.0f} L {xa:.0f},{ya + 12:.0f} Z", "#3a3250", stroke="#0a0814", sw=1.2))
            for k in range(11):
                u = k / 11
                f = u ** 1.5
                x = xa + (xb - xa) * f
                y = ya + (yb - ya) * f
                sz = (1 - f * .85)
                if sz < .12 or rnd.random() < .12:
                    continue
                kind = rnd.choice("vvvvgggr")
                pos[kind].append((x, y - 24 * sz - 4, sz))
    for kind, pl in pos.items():
        c, hi = cols[kind]
        ves = rglow(0, 0, 40, c, .55 * lit) + R(-12, -26, 24, 40, "#c8d8ff", rx=8, op=.16, stroke="#c8d8ff", sw=1.2) + E(0, -4, 6, 8, hi, flt="glow") + E(0, -5, 3, 5, "#fff")
        rid = uid("vs")
        out.append(f'<defs><g id="{rid}">{ves}</g></defs>' + "".join(f'<use href="#{rid}" transform="translate({x:.1f},{y:.1f}) scale({s:.2f})"/>' for x, y, s in pl))
    out.append(particles(0, 0, W, h, n=36, color="#d8c8ff", rmax=1.6, seed=seed, op=.7))
    out.append(R(0, 0, W, h, "#04030a", op=.18) + vignette(W, h, .55))
    return "".join(out)


def loc_wick_gate(W, h, seed=1, gap=.42, cx=.5, horizon=.78):
    """The Wick's lower gate: a colossal white-gold crystal double door in the base of the spire, faceted slabs, gold trim, pale stone plaza; `gap` = open width fraction (0 sealed), `cx` = gap centre, warm light spilling from inside."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    out = [vgrad(W, h, [(0, "#2a2440"), (.5, "#5a4a6a"), (1, "#3a3048")])]
    out.append(rglow(W * cx, h * .1, 420, "#fff0c0", .35))
    gx0, gx1 = W * cx - W * gap / 2, W * cx + W * gap / 2
    # glowing interior in the gap
    out.append(R(gx0, h * .06, gx1 - gx0, hy - h * .06 + 4, "#ffe6a8"))
    out.append(R(gx0, h * .06, gx1 - gx0, hy - h * .06, "#fff6d8", op=.5, flt="blur6"))
    for i in range(5):
        xx = gx0 + (gx1 - gx0) * (i + .5) / 5
        out.append(P(f"M {xx:.0f},{hy:.0f} L {xx + rnd.uniform(-6, 6):.0f},{h * .08:.0f}", stroke="#b8893a", sw=3, op=.35))
    # the two slabs
    for (a, b, sd) in ((-30, gx0, 1), (gx1, W + 30, -1)):
        if b - a < 4:
            continue
        gid = uid("wg")
        out.append(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a7e96"/><stop offset=".5" stop-color="#e8e0d0"/><stop offset="1" stop-color="#a89cae"/></linearGradient></defs>')
        out.append(R(a, h * .02, b - a, hy - h * .02 + 6, f"url(#{gid})", stroke="#4a3e58", sw=4))
        for k in range(9):
            x1_ = rnd.uniform(a, b)
            y1_ = rnd.uniform(h * .05, hy)
            out.append(P(f"M {x1_:.0f},{y1_:.0f} l {rnd.uniform(-60, 60):.0f},{rnd.uniform(40, 140):.0f}", stroke="#fffaf0" if k % 2 else "#5a4e68", sw=2, op=.35))
        edge = gx0 if sd == 1 else gx1
        out.append(R(edge - (14 if sd == 1 else 0), h * .02, 14, hy - h * .02, "#d8b060", stroke="#6a4a18", sw=2))
        out.append(R(edge - (14 if sd == 1 else 0), h * .02, 14, hy - h * .02, "#fff0c0", op=.3, flt="glow"))
        for yy in range(int(h * .12), int(hy), 70):
            out.append(R(a, yy, b - a, 4, "#d8b060", op=.55))
    out.append(R(-10, 0, W + 20, h * .04, "#d8b060", stroke="#6a4a18", sw=3))
    out.append(rglow(W * cx, hy - 20, 260, "#ffe6a8", .4))
    # plaza
    out.append(R(0, hy, W, h - hy, "#6a6078"))
    out.append(vgrad(W, h - hy, [(0, "#9a8ca8"), (1, "#3a3248")], 0, hy))
    for i in range(8):
        y = hy + 3 + i * i * (h - hy) / 64
        out.append(R(0, y, W, 2, "#2a2238", op=.55))
    for k in range(9):
        xx = rnd.uniform(0, W)
        out.append(P(f"M {W * cx + (xx - W * cx) * .2:.0f},{hy:.0f} L {xx:.0f},{h}", stroke="#2a2238", sw=1.5, op=.4))
    out.append(P(f"M {gx0:.0f},{hy:.0f} L {gx1:.0f},{hy:.0f} L {gx1 + 90:.0f},{h} L {gx0 - 90:.0f},{h} Z", "#ffe6a8", op=.18))
    return "".join(out)


def loc_wick_hall(W, h, seed=1, hy=.74):
    """Inside the Wick: a vast hall of white-gold crystal columns and shard-like pixel-faceted tiers rising into darkness, warm light, pale polished floor."""
    from random import Random
    rnd = Random(seed)
    fy = h * hy
    out = [vgrad(W, h, [(0, "#0c0818"), (.5, "#2a2038"), (1, "#4a3c50")])]
    out.append(rglow(W * .5, fy * .6, 380, "#ffe6a8", .35))
    for t in range(5):  # distant tiers
        y = fy - 40 - t * h * .12
        out.append(R(0, y, W, 10, "#d8b060", op=.45 - t * .06) + R(0, y + 10, W, h * .05, "#1a1228", op=.5))
    for side in (-1, 1):
        for i in range(9):
            f = i / 9
            x = W / 2 + side * (110 + f * 330) + rnd.uniform(-10, 10)
            wdt = 24 + f * 60
            top = h * (.04 - f * .02)
            col = "#e8dcc0" if i % 2 else "#c8b890"
            out.append(R(x - wdt / 2, top, wdt, fy - top + 4 + f * 20, col, stroke="#4a3e58", sw=2, op=.9 - (1 - f) * .45))
            out.append(R(x - wdt / 2, top, wdt * .25, fy - top, "#fff", op=.22))
            for k in range(int(3 + f * 4)):
                yy = top + rnd.uniform(.05, .9) * (fy - top)
                s_ = wdt * rnd.uniform(.2, .42)
                out.append(R(x - s_ / 2 + rnd.uniform(-8, 8), yy, s_, s_, "#ffe6a8", op=.55, stroke="#b8893a", sw=1.5))
    out.append(R(0, fy, W, h - fy, "#8a7e98"))
    out.append(vgrad(W, h - fy, [(0, "#b8aec0"), (1, "#3a3048")], 0, fy))
    for i in range(8):
        out.append(R(0, fy + 3 + i * i * (h - fy) / 64, W, 2, "#2a2238", op=.5))
    out.append(particles(0, 0, W, fy, n=30, color="#ffe9b0", rmax=1.8, seed=seed, op=.7))
    out.append(R(0, 0, W, h, "#0a0614", op=.18) + vignette(W, h, .45))
    return "".join(out)


# ------------------------------------------------------------------ Inside the Wick (Ch 36)
_WG, _WGH, _WC = "#d8b060", "#fff0c0", "#e8dcc0"


def _wick_sky(W, h, top="#1a1228", mid="#4a3c58", bot="#b8a070"):
    return vgrad(W, h, [(0, top), (.55, mid), (1, bot)])


def _crystal_shards(rnd, x0, x1, y0, y1, n, col=_WC, op=.5):
    out = []
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        w, hh = rnd.uniform(10, 34), rnd.uniform(40, 130)
        out.append(P(f"M {x:.0f},{y:.0f} l {w / 2:.0f},{-hh * .3:.0f} l {w / 2:.0f},{hh * .3:.0f} l {-w / 2:.0f},{hh * .7:.0f} Z", col, stroke="#7a6a58", sw=1.5, op=op))
    return "".join(out)


def loc_wick_core(W, h, seed=1, cx=.5, shaft=.14, up=True):
    """Inside the Wick looking up the hollow spire: stacked white-gold crystal tiers (gold-edged rings) narrowing toward a single point of brilliance, the blinding central shaft of the draw rising up the middle."""
    from random import Random
    rnd = Random(seed)
    X = W * cx
    out = [_wick_sky(W, h, "#0e0a1a", "#3a2e48", "#8a7650")]
    # tiers: rings shrinking upward
    n = 9
    for i in range(n):
        f = i / (n - 1)
        y = h * (.1 + .8 * f ** 1.15)
        rx = W * (.12 + .62 * f ** 1.1)
        ry = 6 + 40 * f
        out.append(E(X, y + ry * .6, rx, ry, "#1a1224", op=.65))
        out.append(E(X, y, rx, ry, "#6a5a70", stroke=_WG, sw=2 + 4 * f, op=.9))
        out.append(P(f"M {X - rx:.0f},{y:.0f} L {X - rx:.0f},{y + h * .06 * (.3 + f):.0f} M {X + rx:.0f},{y:.0f} L {X + rx:.0f},{y + h * .06 * (.3 + f):.0f}", stroke=_WG, sw=3 + 3 * f, op=.8))
        out.append(_crystal_shards(rnd, X - rx, X + rx, y - ry, y + ry * .6, 4 + int(f * 6), op=.4))
    # shaft
    sw = W * shaft
    out.append(rglow(X, h * .5, W * .6, "#fff6d8", .55))
    gid = uid("sh")
    out.append(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe6a8" stop-opacity="0"/><stop offset=".25" stop-color="#fff6d8"/><stop offset=".5" stop-color="#fff"/><stop offset=".75" stop-color="#fff6d8"/><stop offset="1" stop-color="#ffe6a8" stop-opacity="0"/></linearGradient></defs>')
    out.append(R(X - sw * 1.6, 0, sw * 3.2, h, f"url(#{gid})", op=.45, flt="blur14"))
    out.append(R(X - sw / 2, 0, sw, h, f"url(#{gid})"))
    if up:
        out.append(rglow(X, h * .05, 120, "#fff", 1))
        out.append(C(X, h * .05, 16, "#fff", flt="glow2"))
    out.append(particles(0, 0, W, h, n=44, color="#ffe9b0", rmax=2.2, seed=seed, op=.8))
    return "".join(out)


def loc_wick_garden(W, h, seed=1, hy=.6):
    """The Root Garden, Tier I of the Wick: a forest of white-gold crystal trees with faceted gold leaves over winding pale paths, a shaft of light behind."""
    from random import Random
    rnd = Random(seed)
    fy = h * hy
    out = [_wick_sky(W, h, "#1a1228", "#5a4a60", "#d8c088")]
    out.append(rglow(W * .5, fy * .8, 380, "#fff0c0", .5))
    out.append(R(W * .44, 0, W * .12, fy, "#fff6d8", op=.35, flt="blur14"))
    out.append(R(0, fy, W, h - fy, "#8a7e90"))
    out.append(vgrad(W, h - fy, [(0, "#c8bcc4"), (1, "#4a3e54")], 0, fy))
    trees = sorted([(rnd.uniform(-20, W + 20), rnd.random()) for _ in range(15)], key=lambda t: t[1])
    for x, f in trees:
        base = fy + 6 + f * (h - fy) * .7
        s = .35 + f * 1.0
        th = 230 * s
        out.append(E(x, base, 60 * s, 8 * s, "#000", op=.3, flt="blur6"))
        out.append(P(f"M {x - 12 * s:.0f},{base:.0f} C {x - 6 * s:.0f},{base - th * .5:.0f} {x - 14 * s:.0f},{base - th * .8:.0f} {x:.0f},{base - th:.0f} C {x + 14 * s:.0f},{base - th * .8:.0f} {x + 6 * s:.0f},{base - th * .5:.0f} {x + 12 * s:.0f},{base:.0f} Z", "#e0d4c0", stroke="#6a5a58", sw=2))
        for k in range(7):
            a = rnd.uniform(0, math.tau)
            lx, ly = x + math.cos(a) * 70 * s * rnd.uniform(.3, 1), base - th - 10 * s + math.sin(a) * 50 * s * rnd.uniform(.3, 1)
            r_ = 26 * s * rnd.uniform(.7, 1.2)
            out.append(P(f"M {lx:.0f},{ly - r_:.0f} L {lx + r_ * .7:.0f},{ly:.0f} L {lx:.0f},{ly + r_:.0f} L {lx - r_ * .7:.0f},{ly:.0f} Z", "#ffe6a8" if k % 2 else "#fff6d8", stroke=_WG, sw=1.5, op=.85))
    out.append(P(f"M {W * .5:.0f},{fy:.0f} C {W * .3:.0f},{fy + (h - fy) * .3:.0f} {W * .8:.0f},{fy + (h - fy) * .55:.0f} {W * .5:.0f},{h}", stroke="#fff0c0", sw=22, op=.25))
    out.append(particles(0, 0, W, h, n=30, color="#ffe9b0", rmax=2, seed=seed, op=.7))
    return "".join(out)


def loc_wick_gallery(W, h, seed=1, curtain=.5, pulse=1.0):
    """The Gallery of Pulses, Tier II of the Wick: a long crystal hall in one-point perspective crossed by a curtain of white light (curtain = depth 0 far .. 1 near; pulse = brightness)."""
    from random import Random
    rnd = Random(seed)
    vx, vy = W / 2, h * .46
    out = [vgrad(W, h, [(0, "#120c1e"), (.5, "#2e2438"), (1, "#5a4a60")])]
    out.append(rglow(vx, vy, 300, "#ffe6a8", .4))
    out.append(P(f"M {vx - 70:.0f},{vy - 60:.0f} L {vx + 70:.0f},{vy - 60:.0f} L {vx + 70:.0f},{vy + 40:.0f} L {vx - 70:.0f},{vy + 40:.0f} Z", "#fff0c0", op=.8))
    out.append(P(f"M -20,{h} L {vx - 70:.0f},{vy + 40:.0f} L {vx + 70:.0f},{vy + 40:.0f} L {W + 20},{h} Z", "#8a7e98"))
    out.append(P(f"M -20,0 L {vx - 70:.0f},{vy - 60:.0f} L {vx - 70:.0f},{vy + 40:.0f} L -20,{h} Z", "#3a3048"))
    out.append(P(f"M {W + 20},0 L {vx + 70:.0f},{vy - 60:.0f} L {vx + 70:.0f},{vy + 40:.0f} L {W + 20},{h} Z", "#3a3048"))
    out.append(P(f"M -20,0 L {vx - 70:.0f},{vy - 60:.0f} L {vx + 70:.0f},{vy - 60:.0f} L {W + 20},0 Z", "#1c1428"))
    for i in range(8):
        t = (i / 8) ** 1.7 + .03
        x = vx - 70 - (vx + 20) * t
        for sd, xx in ((-1, x), (1, W - x)):
            out.append(P(f"M {xx:.0f},{vy - 60 - (vy - 60) * t:.0f} L {xx:.0f},{vy + 40 + (h - vy - 40) * t:.0f}", stroke=_WG, sw=2 + 8 * t, op=.7))
        out.append(P(f"M {x:.0f},{vy + 40 + (h - vy - 40) * t:.0f} L {W - x:.0f},{vy + 40 + (h - vy - 40) * t:.0f}", stroke="#2a2238", sw=1 + 3 * t, op=.6))
    # curtain
    t = curtain
    hw = 70 + (vx + 20 - 70) * t
    yt, yb = vy - 60 - (vy - 60) * t, vy + 40 + (h - vy - 40) * t
    out.append(R(vx - hw, yt, 2 * hw, yb - yt, "#fff6d8", op=.35 * pulse, flt="blur6"))
    for k in range(14):
        xx = vx - hw + (2 * hw) * (k + .5) / 14
        out.append(P(f"M {xx:.0f},{yt:.0f} L {xx:.0f},{yb:.0f}", stroke="#fff", sw=2 + 8 * t, op=.5 * pulse))
    out.append(R(vx - hw, yb - 4, 2 * hw, 6, "#fff", op=.9 * pulse, flt="glow"))
    out.append(particles(0, 0, W, h, n=24, color="#ffe9b0", rmax=2, seed=seed, op=.6))
    return "".join(out)


def gear_shape(cx, cy, r, teeth=14, rot=0.0, col="#e8dcc0", edge="#7a6a58", hub="#d8b060"):
    """A crystal gear (flat, faceted): used by the Gearwork Stair."""
    pts = []
    for i in range(teeth * 2):
        a = rot + math.pi * i / teeth
        rr = r if i % 2 == 0 else r * .84
        for da in (-.02, .02):
            pts.append(f"{cx + math.cos(a + da * (2 if i % 2 == 0 else 3)) * rr:.0f},{cy + math.sin(a + da * (2 if i % 2 == 0 else 3)) * rr:.0f}")
    g = P("M " + " L ".join(pts) + " Z", col, stroke=edge, sw=3)
    g += C(cx, cy, r * .6, "none", stroke=edge, sw=2) + C(cx, cy, r * .22, hub, stroke=edge, sw=2)
    for i in range(6):
        a = rot + math.tau * i / 6
        g += P(f"M {cx:.0f},{cy:.0f} L {cx + math.cos(a) * r * .6:.0f},{cy + math.sin(a) * r * .6:.0f}", stroke=edge, sw=2, op=.6)
    return g


def loc_wick_gears(W, h, seed=1):
    """The Gearwork Stair, Tier III of the Wick: enormous rotating white-gold crystal gears meshing up a hollow shaft, glowing light behind, floating platforms."""
    from random import Random
    rnd = Random(seed)
    out = [_wick_sky(W, h, "#0e0a1a", "#3a2e48", "#a89060")]
    out.append(rglow(W * .5, h * .4, 380, "#fff0c0", .5))
    out.append(R(W * .45, 0, W * .1, h, "#fff6d8", op=.3, flt="blur14"))
    gs = [(120, h * .78, 150), (330, h * .66, 130), (560, h * .56, 150), (740, h * .4, 120), (520, h * .3, 110), (300, h * .2, 130), (110, h * .3, 100), (700, h * .12, 90)]
    for i, (x, y, r) in enumerate(gs):
        out.append(gear_shape(x, y, r, 12 + i % 3 * 2, rot=rnd.uniform(0, 1), col="#e8dcc0" if i % 2 else "#d8cca8"))
    out.append(R(0, 0, W, h, "#0a0614", op=.12))
    out.append(particles(0, 0, W, h, n=26, color="#ffe9b0", rmax=2, seed=seed, op=.7))
    return "".join(out)


def loc_wick_atrium(W, h, seed=1, hy=.58):
    """The Drowned Atrium, Tier IV of the Wick: a vast crystal hall flooded knee-deep with luminous water, columns reflected in a glowing floor, mist hanging low."""
    from random import Random
    rnd = Random(seed)
    fy = h * hy
    out = [vgrad(W, h, [(0, "#0a0818"), (.5, "#24304a"), (1, "#2a4a60")])]
    out.append(rglow(W * .5, fy, 360, "#a8e8ff", .35))
    for side in (-1, 1):
        for i in range(8):
            f = i / 8
            x = W / 2 + side * (80 + f * 360)
            wdt = 18 + f * 56
            out.append(R(x - wdt / 2, h * .02, wdt, fy - h * .02, "#d8e0e0", stroke="#4a5a68", sw=2, op=.35 + f * .5))
            out.append(R(x - wdt / 2, fy, wdt, h - fy, "#d8e8f0", op=.12 + f * .1))
    out.append(R(0, fy, W, h - fy, "#2a5a78"))
    out.append(vgrad(W, h - fy, [(0, "#7ac8e0"), (1, "#18384e")], 0, fy))
    for i in range(14):
        y = fy + 4 + i * i * (h - fy) / 200
        out.append(P(f"M {rnd.uniform(0, W * .5):.0f},{y:.0f} l {rnd.uniform(60, 220):.0f},0", stroke="#e8fbff", sw=1.5 + i * .1, op=.4))
    out.append(mist(-40, fy - 40, W + 80, 120, n=6, color="#a8d8f0", op=.4, seed=seed, rmin=80, rmax=180))
    out.append(particles(0, 0, W, fy, n=20, color="#d8f4ff", rmax=1.8, seed=seed, op=.6))
    return "".join(out)


def loc_wick_bridge(W, h, seed=1, by=.52, deck=True):
    """The Long Bridge, Tier V of the Wick: a narrow crystal span across the hollow core, the blinding shaft of the draw glowing below and the spire's tiers rising above."""
    from random import Random
    rnd = Random(seed)
    y = h * by
    out = [vgrad(W, h, [(0, "#0e0a1a"), (.45, "#3a2e48"), (1, "#fff0c8")])]
    for i in range(5):
        yy = h * (.06 + i * .075)
        out.append(E(W / 2, yy, W * (.3 + i * .1), 8 + i * 5, "#4a3c58", stroke=_WG, sw=2 + i, op=.75))
    out.append(rglow(W / 2, h * 1.02, W * .8, "#fff6d8", .95))
    out.append(R(W * .3, y, W * .4, h - y, "#fff6d8", op=.6, flt="blur30"))
    out.append(R(W * .4, y, W * .2, h - y, "#fff", op=.85, flt="blur14"))
    out.append(R(0, y + 8, W * .22, h - y, "#2a2038", op=.7))
    out.append(R(W * .78, y + 8, W * .22, h - y, "#2a2038", op=.7))
    if deck:
        out.append(R(-10, y - 6, W + 20, 22, "#e8dcc0", stroke="#7a6a58", sw=2))
        out.append(R(-10, y - 6, W + 20, 5, "#fff", op=.8))
        out.append(R(-10, y + 16, W + 20, 8, _WG, op=.8))
        for k in range(11):
            x = (k + .5) * W / 11
            out.append(R(x - 3, y - 40, 6, 36, _WG, op=.85))
        out.append(R(-10, y - 42, W + 20, 5, _WG, op=.85))
    out.append(particles(0, 0, W, h, n=28, color="#fff0c0", rmax=2.2, seed=seed, op=.7))
    return "".join(out)


def loc_wick_tower(W, h, seed=1, door=True):
    """The Tower, Tier VI of the Wick: the narrowing crystal peak seen from inside, a spiral stair of pale steps winding up its walls toward a plain crystal door at the very top, light seeping around it."""
    from random import Random
    rnd = Random(seed)
    cx = W / 2
    out = [_wick_sky(W, h, "#fff0c8", "#6a5a70", "#1a1228")]
    out.append(P(f"M -20,{h} L -20,0 L {cx - 90:.0f},0 L {cx - 60:.0f},{h * .12:.0f} L {cx - 200:.0f},{h} Z", "#2a2238", op=.9))
    out.append(P(f"M {W + 20},{h} L {W + 20},0 L {cx + 90:.0f},0 L {cx + 60:.0f},{h * .12:.0f} L {cx + 200:.0f},{h} Z", "#2a2238", op=.9))
    n = 18
    for i in range(n):
        f = i / (n - 1)
        y = h * (.94 - .78 * f)
        half = 300 - 230 * f
        ph = i * .9
        x = cx + math.sin(ph) * half
        w = 80 - 45 * f
        out.append(R(x - w / 2, y, w, 12 + 10 * (1 - f), "#e8dcc0", stroke="#6a5a58", sw=2))
        out.append(R(x - w / 2, y, w, 3, "#fff", op=.8))
        out.append(R(x - w / 2 + 4, y + 10, w - 8, 8 + 6 * (1 - f), "#4a3c58", op=.7))
    if door:
        out.append(rglow(cx, h * .1, 160, "#fff6d8", .9))
        out.append(R(cx - 26, h * .05, 52, h * .07, "#e8dcc0", stroke=_WG, sw=3))
        out.append(R(cx - 22, h * .055, 44, h * .06, "#fff6d8", op=.8, flt="glow"))
    out.append(particles(0, 0, W, h, n=18, color="#ffe9b0", rmax=1.8, seed=seed, op=.6))
    return "".join(out)


def loc_wick_heart(W, h, seed=1, glow=1.0):
    """The Heart, the summit chamber of the Wick: a vast sphere of white-gold crystal ribs and facets, brilliant light pooling at its centre, threads of light running in the walls."""
    from random import Random
    rnd = Random(seed)
    cx, cy, R_ = W / 2, h * .46, W * .72
    out = [vgrad(W, h, [(0, "#18102a"), (.5, "#4a3c58"), (1, "#18102a")])]
    out.append(C(cx, cy, R_, "#8a7a6a", stroke=_WG, sw=8, op=.9))
    out.append(rglow(cx, cy, R_ * 1.05, "#fff6d8", .85 * glow))
    for k in range(10):
        a = math.pi * k / 10
        out.append(E(cx, cy, R_ * abs(math.cos(a)) + 2, R_, "none", stroke=_WG, sw=3, op=.55))
    for k in range(7):
        out.append(E(cx, cy, R_, R_ * (k + 1) / 8, "none", stroke="#fff0c0", sw=2, op=.35))
    for _ in range(26):
        a = rnd.uniform(0, math.tau)
        r1 = R_ * rnd.uniform(.5, .98)
        out.append(P(f"M {cx:.0f},{cy:.0f} Q {cx + math.cos(a + .4) * r1 * .6:.0f},{cy + math.sin(a + .4) * r1 * .6:.0f} {cx + math.cos(a) * r1:.0f},{cy + math.sin(a) * r1:.0f}", stroke="#fff0b0", sw=2, op=.5, flt="glow"))
    out.append(_crystal_shards(rnd, 0, W, 0, h, 22, op=.35))
    out.append(particles(0, 0, W, h, n=44, color="#ffe9b0", rmax=2.4, seed=seed, op=.8))
    return "".join(out)


def loc_clear_lake(W, h, seed=1, horizon=.52, time="dawn", tower=True, town=True, reeds=True):
    """Stillwater a year later: a deep CLEAR lake mirroring a blue-and-gold sky (time dawn|day|sunset), mossy reed shores, a far stone town with windmills and glass greenhouses, a road to the crystal Wick tower of Lanthorn on the horizon."""
    from random import Random
    rnd = Random(seed)
    hy = h * horizon
    sky = {"dawn": [(0, "#4a5a9a"), (.55, "#e8a8a0"), (1, "#ffe0a8")], "day": [(0, "#4a8ad8"), (.6, "#9ac8f0"), (1, "#f0e8c8")],
           "sunset": [(0, "#2a3a7a"), (.5, "#c8708a"), (1, "#ffc070")]}[time]
    glowc = {"dawn": "#fff0c0", "day": "#ffffff", "sunset": "#ffd080"}[time]
    wat = {"dawn": [(0, "#e8b898"), (.4, "#6a8ab8"), (1, "#2a4a78")], "day": [(0, "#bce0f4"), (.4, "#4a8ac0"), (1, "#1a4a7a")],
           "sunset": [(0, "#ffb878"), (.4, "#8a6a9a"), (1, "#2a3a6a")]}[time]
    o = [vgrad(W, h, sky)]
    sx = W * .5
    o.append(rglow(sx, hy - 20, W * .55, glowc, .7))
    o.append(C(sx, hy - 24, 38, "#fffbe8", op=.9, flt="glow2"))
    for i in range(5):
        cy = rnd.uniform(.08, .36) * hy
        cx = rnd.uniform(0, W)
        o.append(E(cx, cy, rnd.uniform(90, 200), rnd.uniform(9, 18), "#fff0d8", op=.28, flt="blur6"))
    o.append(P(f"M 0,{hy} L 0,{hy - 34} Q {W * .18},{hy - 62} {W * .38},{hy - 26} Q {W * .62},{hy - 58} {W * .82},{hy - 30} Q {W * .92},{hy - 44} {W},{hy - 26} L {W},{hy} Z", "#5a7a78", op=.8))
    if tower:
        tx = W * .5 + 150
        o.append(rglow(tx, hy - 120, 120, "#ffffff", .5))
        o.append(P(f"M {tx - 9},{hy - 22} L {tx - 3},{hy - 150} L {tx},{hy - 176} L {tx + 3},{hy - 150} L {tx + 9},{hy - 22} Z", "#f4fbff", op=.95, flt="glow"))
        o.append(P(f"M {tx - 3},{hy - 150} L {tx},{hy - 176} L {tx + 3},{hy - 150} L {tx},{hy - 30} Z", "#bfe8ff", op=.8))
        for k, c in enumerate(("#ffd0d0", "#d0ffd8", "#d0d8ff")):
            o.append(P(f"M {tx},{hy - 170} L {tx + 40 + k * 22},{hy - 190 + k * 26}", stroke=c, sw=1.6, op=.5, flt="glow"))
    if town:
        for i, (mx, ms) in enumerate(((W * .08, .6), (W * .24, .42), (W * .68, .46), (W * .9, .55))):
            o.append(windmill(mx, hy - 12, ms, rot=rnd.uniform(0, 80), col="#3a4a5a"))
        x = 10
        while x < W - 30:
            bw, bh = rnd.uniform(24, 44), rnd.uniform(18, 34)
            if abs(x - (W * .5 + 150)) > 40:
                o.append(R(x, hy - bh, bw, bh, "#b8a898", op=.85))
                o.append(P(f"M {x - 3},{hy - bh} L {x + bw / 2},{hy - bh - 12} L {x + bw + 3},{hy - bh} Z", "#8a5a4a", op=.9))
                if rnd.random() < .35:
                    o.append(E(x + bw / 2, hy - 8, 16, 9, "#cfeaff", op=.65, stroke="#fff", sw=1))
            x += bw + rnd.uniform(4, 22)
    o.append(vgrad(W, h - hy, wat, 0, hy))
    for i in range(9):
        y = hy + 5 + (h - hy) * (i / 9) ** 1.5 * .85
        o.append(R(rnd.uniform(0, W * .5), y, rnd.uniform(160, 420), 2, glowc, op=.3))
    o.append(P(f"M {sx - 26},{hy + 4} L {sx + 26},{hy + 4} L {sx + 70},{h * .86} L {sx - 70},{h * .86} Z", glowc, op=.22, flt="blur6"))
    o.append(P(f"M 0,{h * .92} Q {W * .3},{h * .88} {W * .6},{h * .93} T {W},{h * .9} L {W},{h} L 0,{h} Z", "#3a5a3a"))
    o.append(R(0, h * .965, W, h * .035, "#2a4430"))
    if reeds:
        for i in range(26):
            rx = rnd.uniform(0, W)
            ry = h * rnd.uniform(.9, .94)
            o.append(P(f"M {rx:.0f},{ry:.0f} q {rnd.uniform(-5, 5):.0f},-{rnd.uniform(18, 40):.0f} {rnd.uniform(-8, 8):.0f},-{rnd.uniform(34, 62):.0f}", stroke="#2e5a34", sw=2.4))
    return "".join(o)
