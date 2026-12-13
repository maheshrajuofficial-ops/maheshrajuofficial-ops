"""Camera shots for chapter panels. Each returns (svg, zone): the zone is where the lettering fits.

Use a DIFFERENT shot for consecutive panels. A good batch of 10 mixes at least 5 of these.
Every shot draws only the character layer; put a background underneath (mood_bg, locations.loc_*, scenes).

    g = loc_spill(W, h, seed=4)
    s, zone = shot_close("wren_tunic", h, dict(eyes="wide"), VIOL, side=-1)
    return panel(h, g + s + vignette(W, h, .6), zone=zone)

Shots (h = panel height, side = -1 left / 0 centre / 1 right):
    shot_close(key, h, expr, lit, side=-1, tilt=0)       face close-up, fills most of the panel
    shot_eyes(key, h, expr, lit)                          extreme close-up: a band across the eyes (h 440-520; lettering goes below)
    shot_bust(key, h, expr, lit, side=1, s=1.5)           medium shot, bust off-centre, room for text
    shot_two(keyA, keyB, h, exprA, exprB, lit)            two people: A big front-left, B smaller back-right
    shot_wide(key, figkey, h, expr, lit, x=400, s=.4)     establishing: small full figure in a big space
    shot_hero(key, figkey, h, expr, lit, x=400)           low angle: full figure large, cropped at the knees
    shot_back(key, h, rim, x=400, s=1.6)                  from behind, looking into the scene (wren_tunic, wren, jonah)
    shot_hand(h, pose, x=400, y=None, s=3.2, ang=0, glove=False, skin="#e9e3ec", lit=None)   insert of a hand
    shot_impact(h, cx=400, cy=None, col="#ffffff")        radial speed lines + flash (layer it over a shot)
    dutch(svg, h, deg=-8)                                 tilt any layer for tension
Hand poses: relaxed, open, fist, point, grip, claw (whatever cast.kit.hand supports).
"""
from art import *  # noqa: F401,F403
from chapter_kit import hd, fig, back_head as _bh

W = 800


def _clip(h, content):
    cid = uid("sc")
    return f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{W}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def shot_close(key, h, expr=None, lit=None, side=-1, tilt=0):
    s = max(2.2, min(3.2, h / 240))
    x = 400 + side * 150
    y = h * .5 - 10 * s
    zone = "right" if side < 0 else ("left" if side > 0 else "top")
    return _clip(h, hd(key, x, y, s, expr, lit, rot=tilt)), zone


def shot_eyes(key, h, expr=None, lit=None):
    s = 5.4
    y = min(h / 2, 200) - 4 * s
    return _clip(h, hd(key, 400, y, s, expr, lit)), "bottom"


def shot_bust(key, h, expr=None, lit=None, side=1, s=1.5):
    x = 400 + side * 170
    y = h - 255 * s
    zone = "left" if side > 0 else ("right" if side < 0 else "top")
    return _clip(h, hd(key, x, y, s, expr, lit)), zone


def shot_two(keyA, keyB, h, exprA=None, exprB=None, lit=None, swap=False):
    sa, sb = 1.55, 1.05
    xa, xb = (250, 580) if not swap else (550, 220)
    b = hd(keyB, xb, h - 255 * sb - 40, sb, exprB, lit)
    a = hd(keyA, xa, h - 255 * sa + 30, sa, exprA, lit)
    return _clip(h, b + E(xb, h, 220, 40, "#000", op=.35, flt="blur14") + a), "top"


def shot_wide(key, figkey, h, expr=None, lit=None, x=400, s=.4, ground=None, rim="#9a7bff"):
    gy = ground if ground is not None else h * .9
    shadow = E(x, gy, 70 * s / .4, 9, "#000", op=.55, flt="blur6")
    return _clip(h, shadow + fig(key, figkey, x, gy, s, expr, rim=(lit or {}).get("rim", rim), lit=lit)), "top"


def shot_hero(key, figkey, h, expr=None, lit=None, x=400, rim="#9a7bff"):
    s = (h - 20) / 695
    return _clip(h, fig(key, figkey, x, 20 + 965 * s, s, expr, rim=(lit or {}).get("rim", rim), lit=lit)), "right" if x < 400 else "left"


def shot_back(key, h, rim="#b48cff", x=400, s=1.6, cloth="#6c6a68"):
    return _clip(h, G(_bh(key, rim=rim, cloth=cloth), x, h - 250 * s, s)), "top"


def shot_hand(h, pose="open", x=400, y=None, s=3.2, ang=0, glove=False, skin="#e9e3ec", lit=None, side=1,
              sleeve="#262a3a", arm=None):
    """Hand close-up. The forearm (in a sleeve of colour `sleeve`; None = bare arm) always runs from the
    wrist off the panel edge opposite the fingers, so the hand never floats cut off at the wrist.
    ang rotates the hand: 0 = fingers down (arm comes from the top edge), 180 = fingers up (arm from the
    bottom edge), 90 = fingers toward -x (arm from the right edge), -90 = fingers toward +x."""
    from cast import kit
    L = kit.norm_lit(lit)
    sk = kit.skin_tones(skin, L)
    yy = y if y is not None else h * .3
    n = arm if arm is not None else (W + h) / max(s, .5)
    return _clip(h, kit.hand(x, yy, pose=pose, side=side, s=s, ang=ang, col=skin, sk=sk, L=L, glove=glove,
                             arm=n, sleeve=sleeve)), "top"


def shot_impact(h, cx=400, cy=None, col="#ffffff"):
    cy = cy if cy is not None else h / 2
    return _clip(h, speed_lines(cx, cy, W, h, n=110, r0=min(W, h) * .28, color=col, op=.55, seed=int(h)) +
                 E(cx, cy, 160, 160, col, op=.18, flt="blur30")), "top"


def dutch(svg, h, deg=-8):
    return _clip(h, f'<g transform="rotate({deg} 400 {h / 2:.0f})">{svg}</g>')
