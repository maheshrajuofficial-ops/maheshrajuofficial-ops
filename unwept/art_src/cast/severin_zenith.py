"""Severin Ashgave, Zenith form (Ch 37): porcelain skin with fine gold cracks, six wings of white lamplight and a slowly
rotating halo of Tally windows. Built on severin.py's face, hair and robes (that file is not edited).

head(variant="zenith", ...), figure(variant="zenith", ...). Figure scale 1.06 (as Severin).
"""
import math, random
from art import *
from cast.kit import *
import cast.severin as S

READY = True
VARIANTS = ["zenith"]

CRACK, CRACK_HI = "#d89a2c", "#fff0b0"
LAMP, LAMP_HI = "#fff6e0", "#ffffff"
WIN_GOLD = "#e8b64c"
PORCELAIN = "#f5eee8"

PROFILE = dict(name="High Tallier Severin Ashgrave, Zenith", palette=dict(skin=PORCELAIN, hair=S.HAIR, gold=CRACK, lamp=LAMP),
               notes="Serene, eyes lit gold-white. Cracks never cross the eyes. Six wings: three each side, fanned from the shoulder blades.")


def _expr(expr):
    given = expr or {}
    X = S._expr(expr)
    if "glow" not in given:
        X["glow"] = "#f4dc9c"
    return X


class _Patch:
    def __enter__(self):
        self.o = S.SKIN
        S.SKIN = PORCELAIN

    def __exit__(self, *a):
        S.SKIN = self.o


# ------------------------------------------------------------------ cracks (head frame)
def _cracks(F, nd=None, neck_top=70):
    """Fine gold fissures on the lower face and neck, never across the eyes; tapered, with a hot white core."""
    def crack(pts, w, branch=None):
        o = tline(pts, w * 3.2, CRACK, "lens", op=.35, flt="blur2") + tline(pts, w * 1.5, CRACK, "lens") + tline(pts, w * .6, CRACK_HI, "lens", op=.95)
        if branch:
            o += tline(branch, w * 1.0, CRACK, "tail") + tline(branch, w * .4, CRACK_HI, "tail", op=.9)
        return o
    fd = F["d"]
    face = crack([(-37, 15), (-32, 28), (-35, 40), (-27, 52), (-22, 62)], 1.5, [(-34, 38), (-26, 36), (-20, 40)])
    face += crack([(36, 22), (30, 36), (33, 48), (25, 60)], 1.3, [(31, 44), (24, 46)])
    face += crack([(-6, 62), (-3, 68), (-8, 74)], .7)
    out = f'<g filter="url(#glow)">{clip_to(fd, face)}</g>'
    if nd:
        neck = crack([(-12, 82), (-14, 92), (-10, 104), (-13, 116)], 1.5, [(-13, 94), (-20, 98)])
        neck += crack([(16, 86), (14, 98), (18, 110)], 1.2)
        out += clip_to(nd, neck)
    return out


# ------------------------------------------------------------------ halo of Tally windows
def _window(x, y, rot, w, h, n, op=1.0):
    """One small lit window with n tally strokes (the fifth crosses the four)."""
    o = [P(f"M{-w / 2:.1f},{-h / 2:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}z", LAMP, stroke=WIN_GOLD, sw=1.3, op=op),
         P(f"M{-w / 2 + 2:.1f},{-h / 2 + 2:.1f}h{w - 4:.1f}v{h - 4:.1f}h{-(w - 4):.1f}z", "none", stroke=WIN_GOLD, sw=.5, op=.6 * op)]
    xs = [(-w * .3 + i * w * .2) for i in range(min(n, 4))]
    tal = "".join(f"M{x:.1f},{-h * .3:.1f}v{h * .6:.1f}" for x in xs)
    if n >= 5:
        tal += f"M{-w * .38:.1f},{h * .22:.1f}L{w * .38:.1f},{-h * .22:.1f}"
    o.append(P(tal, stroke="#9a6a18", sw=1.1, op=.85 * op))
    return G("".join(o), x, y, 1, rot)


def _tally_halo(cx=0, cy=-16, r=128, ph=0.0):
    rnd = random.Random(37)
    gid = uid("zh")
    o = [f"<defs>{rad(gid, [(0, LAMP_HI, .0), (.8, LAMP, .0), (.86, LAMP, .3), (1, LAMP, 0)])}</defs>", C(cx, cy, r * 1.25, f"url(#{gid})"),
         C(cx, cy, r, "none", stroke=WIN_GOLD, sw=1.4, op=.7, flt="glow"), C(cx, cy, r - 12, "none", stroke=WIN_GOLD, sw=.6, op=.5), C(cx, cy, r + 12, "none", stroke=WIN_GOLD, sw=.6, op=.5)]
    n = 12
    # slow rotation: short motion arcs trail each window clockwise
    for i in range(n):
        a = ph + i * math.tau / n
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
        a2 = a - .32
        o.append(P(f"M{cx + math.cos(a2) * r:.1f},{cy + math.sin(a2) * r:.1f}A{r},{r} 0 0 1 {x:.1f},{y:.1f}", stroke=LAMP_HI, sw=2.4, op=.35, flt="glow"))
        o.append(_window(x, y, math.degrees(a) + 90, 15, 22, 1 + (i * 3) % 5 + (1 if i % 5 == 0 else 0), 1.0))
    return "".join(o)


# ------------------------------------------------------------------ wings of lamplight
def _wing(ox, oy, ang, ln, w, side, op=1.0):
    """One wing: a long blade of light with a soft glow, a bright quill line and three shorter feather-blades along it."""
    a = math.radians(ang)
    dx, dy = side * math.cos(a), -math.sin(a)
    nx, ny = -dy * side, dx * side
    bend = .18 * ln

    def pt(t, off=0):
        return (ox + dx * ln * t + nx * (bend * t * t + off), oy + dy * ln * t + ny * (bend * t * t + off))
    spine = [pt(0), pt(.33), pt(.66), pt(1)]
    o = tline(spine, w * 2.4, LAMP, "lens", op=.22 * op, flt="blur6") + tline(spine, w, LAMP, "lens", op=.85 * op) + tline(spine, w * .4, LAMP_HI, "lens", op=op)
    for k, t0 in enumerate((.3, .5, .7)):
        p0 = pt(t0)
        e = (p0[0] + dx * ln * (.34 - k * .06) - nx * ln * .16, p0[1] + dy * ln * (.34 - k * .06) - ny * ln * .16)
        m = ((p0[0] + e[0]) / 2 - nx * ln * .02, (p0[1] + e[1]) / 2 - ny * ln * .02)
        o += tline([p0, m, e], w * .55, LAMP, "lens", op=.7 * op)
    return o


def _wings(cx, cy, s=1.0, spread=1.0, full=True):
    """six wings, three per side, fanned up and out from between the shoulder blades (cx, cy)."""
    o = []
    for side in (-1, 1):
        for k, (ang, ln, w) in enumerate(((78, 330, 24), (50, 380, 28), (22, 330, 24))):
            if not full and k != 1:
                continue
            o.append(_wing(cx + side * 10, cy, ang * (1 if spread == 1 else spread), ln * s, w * s, side, op=1 - k * .08))
    return f'<g filter="url(#glow)">{"".join(o)}</g>'


# ------------------------------------------------------------------ head
def _head(X, L, body=True):
    with _Patch():
        H = S._head_parts(X, L, body)
    return H


@svg_scope
def head(variant="zenith", expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0). Wings fan behind the shoulders, the Tally halo sits behind the head, gold cracks on face and neck."""
    X = _expr(expr)
    L = norm_lit(lit)
    H = _head(X, L, body)
    back = _wings(0, 150, full=body) + _tally_halo() + H["back"]
    if part == "back":
        return back
    front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
    front += _cracks(H["F"], H["nd"])
    return front if part == "front" else back + front


# ------------------------------------------------------------------ figure
def _hf(J, svg):
    return G(svg, J["head"][0], J["head"][1], J["hs"])


@svg_scope
def figure(variant="zenith", expr=None, lit=None, rim="#9a7bff"):
    """Full figure (soles at y=965): Severin's straight, narrow 8-head stance in the white robe, six wings of lamplight fanned up
    and out behind him, the Tally halo behind the head, cracks of gold on face and neck. Returns (svg, 1.06)."""
    X = _expr(expr)
    L = norm_lit(lit, rim)
    J = contrapposto(heads=8, head_top=-96, weight=-1, tilt=.5, shift=0, sw=None, hw=None)
    H0 = J["H"]
    J = contrapposto(heads=8, head_top=-96, weight=-1, tilt=.5, shift=0, sw=H0 * .72, hw=H0 * .5)
    with _Patch():
        Hp = S._head_parts(X, L, body=False)
        body = S._fig_body(J, X, L, Hp["sk"])
    sh = J["pit"]
    o = [_wings(sh[0], sh[1] + 30, .9)]
    o.append(_hf(J, _tally_halo() + Hp["back"]) + _hf(J, Hp["nback"]))
    o.append(body)
    o.append(_hf(J, Hp["neck"]) + _hf(J, Hp["nfront"]) + _hf(J, Hp["face"]) + _hf(J, _cracks(Hp["F"], Hp["nd"])))
    return "".join(o), 1.06
