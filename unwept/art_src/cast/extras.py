"""Extras: reusable unnamed people for crowds and background roles (Arc 1, chapters 2-10).

One engine, many looks. Each VARIANT is a config dict in CFGS (face, skin, hair style, headgear, garment, figure spec),
rendered by the shared builders below (the same layer order as otto.py: back hair, collar back, torso, neck, collar front,
face, hair, headgear). mags.py and fennick.py reuse this engine (build_head / build_figure).

Variants: student_m student_f student_lantern student_beacon vigil auditor citizen_m citizen_f elder child instructor.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = ["student_m", "student_f", "student_lantern", "student_beacon", "vigil", "auditor",
            "citizen_m", "citizen_f", "elder", "child", "instructor"]
PROFILE = dict(name="Extras", notes="Unnamed Kindle Ward and Lanternhall people. See CFGS for palettes.")

BRASS, BRASS_D, BRASS_HI = "#c9a14a", "#6e5018", "#f6dc8c"
BLUSH = "#ff7a80"


# ------------------------------------------------------------------ small helpers
def _cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


def _soft(cx, cy, rx, ry, col, op):
    gid = uid("sg")
    return f"<defs>{rad(gid, [(0, col, op), (.55, col, op * .55), (1, col, 0)])}</defs>" + E(cx, cy, rx, ry, f"url(#{gid})")


def _cloth(L, base, hi="#8fa0c8", k=.12):
    t = cloth_tones(base, L, k)
    t["h"] = mix(t["b"], hi, .22)
    return t


def _metal(L, base="#8a93a0"):
    b = tint(base, L, .3)
    return dict(b=b, s=mix(dark(b, .3), L["shade"], .2), h=mix(light(b, .5), L["key"], .25), o=dark(b, .55))


def _brass(L):
    b = tint(BRASS, L, .45)
    return dict(b=b, s=mix(tint(BRASS_D, L, .45), L["shade"], .15), h=mix(tint(BRASS_HI, L, .3), L["key"], .2), o=mix(tint(BRASS_D, L, .4), "#000000", .35))


def _dome_d(rx, ry, cy, low, a0=192, a1=-12, n=12, amp=0.0, seed=1):
    rnd = random.Random(seed)
    pts = []
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n)
        r = 1 + amp * (1 if k % 2 == 0 else -.5) * rnd.uniform(.8, 1.15)
        pts.append((math.cos(a) * rx * r, cy - math.sin(a) * ry * r))
    return spline(pts + list(low), closed=True)


# ------------------------------------------------------------------ hair styles
def hs_crop(bang=-28, sweep=0, tuft=1.0, side=12, nape=1, loose=True, wet=False, tail=False, bun=False):
    """Short hair; `sweep` pushes the bangs sideways (+ = toward viewer-right), `tuft` scales the crown spikes."""
    W = wet
    H = {}
    H["dome"] = _dome_d(70, 74, -38, [(56, 14), (40, 28), (0, 22), (-40, 28), (-56, 14)])
    H["back"] = [_cl((-52, 0), (-64, 28), 24, .1, .2, wet=W, belly=.5), _cl((52, 0), (64, 28), 24, .1, .2, wet=W, belly=.5)] if nape else []
    H["front"] = _dome_d(65, 62, -46, [(60, -22), (46, -44), (22, -55), (0, -49), (-22, -55), (-46, -44), (-60, -22)], 186, -6)
    H["tufts"] = [_cl((-16, -106), (-24 + sweep * .4, -106 - 15 * tuft), 20, .2, .4, wet=W, belly=.5), _cl((18, -105), (30 + sweep * .4, -105 - 12 * tuft), 20, .2, .4, wet=W, belly=.5)]
    H["side"] = [_cl((-52, -50), (-62, side), 26, .1, .3, wet=W, belly=.55), _cl((52, -50), (63, side), 26, .1, .3, wet=W, belly=.55)]
    sw = sweep
    H["bangs"] = [_cl((-30, -62), (-42 + sw, bang + 3), 25, .1, .4, wet=W, belly=.5), _cl((-13, -64), (-18 + sw, bang - 2), 22, .05, .4, wet=W, belly=.5),
                  _cl((3, -64), (6 + sw, bang), 19, -.05, .4, wet=W, belly=.5), _cl((19, -64), (28 + sw, bang - 2), 22, .05, -.4, wet=W, belly=.5),
                  _cl((35, -58), (46 + sw, bang + 4), 25, .1, -.4, wet=W, belly=.5)]
    H["loose"] = [_cl((-24, -44), (-26 + sw * .3, bang + 6), 4.2, .1, .6, wet=W)] if loose else []
    H["flow"] = (2, -100)
    H["extra_back"] = ""
    if tail:
        H["back"] += [_cl((30, -78), (84, 10), 30, .2, .3, belly=.6), _cl((24, -70), (70, 70), 26, -.1, -.3, belly=.5)]
    return H


def hs_bob(length=58, bang=-30, wet=False, part=0):
    W = wet
    H = {}
    H["dome"] = _dome_d(72, 76, -38, [(66, 20), (60, 60), (0, 50), (-60, 60), (-66, 20)])
    H["back"] = [_cl((-54, -20), (-74, length + 8), 34, .1, .2, wet=W, belly=.5), _cl((54, -20), (74, length + 8), 34, .1, .2, wet=W, belly=.5),
                 _cl((-30, -10), (-40, length + 20), 30, .05, .2, wet=W, belly=.4), _cl((30, -10), (40, length + 20), 30, .05, .2, wet=W, belly=.4)]
    H["front"] = _dome_d(66, 64, -46, [(62, -20), (46, -44), (22, -56), (0, -50), (-22, -56), (-46, -44), (-62, -20)], 186, -6)
    H["tufts"] = [_cl((-36, -92), (-52, -80), 24, .16, .3, wet=W, belly=.5), _cl((40, -92), (56, -80), 24, .16, .3, wet=W, belly=.5)]
    H["side"] = [_cl((-54, -50), (-64, length - 4), 30, .08, .2, wet=W, belly=.55), _cl((54, -50), (65, length - 4), 30, .08, .2, wet=W, belly=.55),
                 _cl((-48, -44), (-52, length - 20), 20, .05, -.2, wet=W, belly=.5), _cl((48, -44), (52, length - 20), 20, .05, -.2, wet=W, belly=.5)]
    H["bangs"] = [_cl((-32, -62), (-40, bang), 24, .1, .3, wet=W, belly=.5), _cl((-14, -64), (-17 + part, bang - 3), 22, .05, .3, wet=W, belly=.5),
                  _cl((4, -64), (6 + part, bang - 2), 20, 0, .3, wet=W, belly=.5), _cl((22, -64), (28 + part, bang - 3), 22, .05, -.3, wet=W, belly=.5),
                  _cl((38, -58), (44, bang), 24, .1, -.3, wet=W, belly=.5)]
    H["loose"] = [_cl((-22, -44), (-24, bang + 8), 4.2, .1, .6, wet=W)]
    H["flow"] = (2, -100)
    H["extra_back"] = ""
    return H


def hs_bun(wet=False, gray=False):
    W = wet
    H = {}
    H["dome"] = _dome_d(66, 70, -36, [(54, 18), (36, 34), (0, 28), (-36, 34), (-54, 18)])
    H["back"] = [_cl((-48, -4), (-58, 30), 22, .1, .2, belly=.5), _cl((48, -4), (58, 30), 22, .1, .2, belly=.5)]
    H["front"] = _dome_d(62, 60, -46, [(58, -22), (44, -42), (20, -54), (0, -56), (-20, -54), (-44, -42), (-58, -22)], 186, -6)
    H["tufts"] = [_cl((0, -96), (0, -126), 36, .05, 0, belly=.7), _cl((-14, -98), (-30, -120), 24, .1, .2, belly=.6), _cl((14, -98), (30, -120), 24, .1, -.2, belly=.6)]
    H["side"] = [_cl((-52, -48), (-58, -4), 22, .08, .2, belly=.5), _cl((52, -48), (59, -4), 22, .08, .2, belly=.5)]
    H["bangs"] = [_cl((-4, -66), (-38, -34), 36, .12, .3, belly=.5), _cl((4, -66), (38, -34), 36, -.12, -.3, belly=.5),
                  _cl((-8, -64), (-26, -26), 20, .1, .2, belly=.4), _cl((8, -64), (26, -26), 20, -.1, -.2, belly=.4)]
    H["loose"] = [_cl((-30, -46), (-36, -20), 4, .1, .5), _cl((32, -46), (38, -18), 4, .1, -.5)]
    H["flow"] = (2, -100)
    H["extra_back"] = ""
    return H


def hs_mop(wet=False):
    H = hs_crop(bang=-30, sweep=-6, tuft=1.7, side=0, nape=0)
    H["tufts"] += [_cl((-26, -100), (-46, -122), 20, .2, .4, belly=.5), _cl((6, -108), (-2, -134), 18, .2, .6, belly=.5)]
    return H


def hs_wisps():
    H = dict(dome=None, back=[], front=None, tufts=[], bangs=[], loose=[], flow=(0, -60), extra_back="")
    H["side"] = [_cl((-50, -14), (-66, 12), 22, .1, .5, belly=.55), _cl((-48, -6), (-64, 32), 16, .1, -.4, belly=.5),
                 _cl((50, -14), (67, 12), 22, .1, .5, belly=.55), _cl((48, -6), (64, 32), 16, .1, -.4, belly=.5),
                 _cl((-44, -36), (-62, -10), 14, .1, .3, belly=.5), _cl((44, -36), (62, -10), 14, .1, .3, belly=.5)]
    return H


def hs_none():
    return dict(dome=None, back=[], front=None, tufts=[], bangs=[], side=[], loose=[], flow=(0, -60), extra_back="")


def _hair_back(H, hr, L, occl=()):
    back = mix(hr["s"], hr["o"], .55)
    ds = ([H["dome"]] if H.get("dome") else []) + [c.d for c in H["back"]]
    if not ds:
        return H.get("extra_back", "")
    o = [H.get("extra_back", ""), outline(ds, 1.5)]
    if H.get("dome"):
        o.append(P(H["dome"], back))
    if H["back"]:
        o.append(hair_layer(H["back"], mix(hr["b"], hr["s"], .7), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1)))
    o.append(rim_light(ds, L, occl=occl, op=.8, half=10))
    return "".join(o)


def _hair_front(H, hr, L, X, occl=()):
    pieces = H["tufts"] + H["side"] + H["bangs"]
    allc = pieces + H["loose"]
    if not (allc or H.get("front")):
        return ""
    mass = ([H["front"]] if H.get("front") else []) + [c.d for c in pieces]
    ln = mix(LINE, hr["o"], .3)
    o = [outline(mass + [c.d for c in H["loose"]], 1.2)]
    if H.get("front"):
        o.append(P(H["front"], hr["b"]))
    for grp, edge, span in ((H["tufts"], (3, 4.5), (.4, 1)), (H["side"], (3.5, 4.5), (.2, 1)), (H["bangs"], (3, 3.5), (.3, 1))):
        if grp:
            o.append(hair_layer(grp, hr["b"], 1.0, 0, shadow=hr["s"], edge=edge, span=span, line=ln))
    if H["loose"]:
        o.append(hair_layer(H["loose"], hr["b"], .8, 0, span=(.1, 1)))
    gid = uid("hg")
    shade = (f"<defs>{lin(gid, [(0, hr['h'], .35), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -150, 180, 220, f"url(#{gid})"))
    ring = angel_ring(0, -40, 56, 54, 204, 336, 14, 13, 3.4, mix(hr["b"], hr["ring"], .6), flow=H["flow"], seed=7, op=.7, jag=.6) if H.get("front") else ""
    o.append(clip_to(mass, shade + ring))
    for c in H["side"] + H["bangs"]:
        o.append(clump_strands(c, hr["strand"], (-.25,), .8, (.3, .85)))
    if X.get("wet"):
        o.append(wet_streaks(H["bangs"] + H["side"], light(hr["h"], .45), seed=5, op=.8))
        o.append(wet_tips(H["bangs"] + H["side"], seed=3))
    o.append(rim_light(mass + [c.d for c in H["loose"]], L, occl=occl, op=.9, half=6))
    return "".join(o)


# ------------------------------------------------------------------ headgear (drawn over the hair)
def _glasses_round(F, L, col="#b08a3a", r=19.0, cx_off=14.0, th=3.2):
    fr = tint(col, L, .35)
    hi = light(fr, .5)
    ey = F["eye_y"] + 2
    cx = F["ix"] + cx_off
    o = []
    for s in (-1, 1):
        x = s * cx
        gid = uid("gl")
        o.append(f"<defs>{lin(gid, [(0, '#e8f4ff', .16), (1, '#ffffff', .04)])}</defs>" + C(x, ey, r - 1, f"url(#{gid})"))
        o.append(C(x, ey, r, "none", stroke=LINE, sw=th + 1.8) + C(x, ey, r, "none", stroke=fr, sw=th))
        o.append(P(f"M {x - 11:.1f},{ey - 5:.1f} L {x - 6:.1f},{ey - 12:.1f} L {x - 3:.1f},{ey - 12:.1f} L {x - 9:.1f},{ey - 3:.1f} Z", "#ffffff", op=.75))
        o.append(clip_to(f"M {x - r - 3:.1f},{ey - r - 3:.1f} h {2 * r + 6:.1f} v {r:.1f} h {-2 * r - 6:.1f} Z", C(x, ey, r, "none", stroke=hi, sw=1.1, op=.7)))
    bridge = f"M {-cx + r - 1:.1f},{ey - 3:.1f} Q 0,{ey - 9:.1f} {cx - r + 1:.1f},{ey - 3:.1f}"
    o.append(P(bridge, stroke=LINE, sw=3.6) + P(bridge, stroke=fr, sw=2.0))
    for s in (-1, 1):
        a = [(s * (cx + r - .6), ey - 4), (s * 50, ey - 5), (s * 56, ey - 3)]
        o.append(tline(a, 3.0, LINE, "even") + tline(a, 1.6, fr, "even"))
    return "".join(o)


def _cap_flat(F, L, col, brim_side=1):
    """Flat working cap sitting low on the brow, brim to one side."""
    ct = _cloth(L, col, "#c8b898", .1)
    top = spline([(-62, -34), (-66, -58), (-52, -92), (-20, -112), (22, -114), (54, -96), (68, -62), (66, -36), (40, -42), (0, -48), (-40, -42)], closed=True, corners=(0, 7))
    brim = spline([(-40, -44), (0, -50), (44, -44), (66, -34), (60, -24), (20, -28), (-20, -30), (-54, -28), (-66, -34)], closed=True, corners=(2, 8))
    o = [outline([top, brim], 1.4), P(top, ct["b"]), P(brim, ct["s"], stroke=LINE, sw=1.5)]
    o.append(clip_to(top, crescent(top, (8, 4), ct["s"], .85) + soft_light(top, L, (-70, -120, 140, 90), .2, -.3, -.3, .7)
                     + tline([(-40, -62), (-10, -96), (30, -100)], 3.5, ct["h"], "lens", op=.5)
                     + tline([(-30, -50), (20, -58), (60, -52)], 1.2, ct["o"], op=.6)))
    o.append(tline([(-60, -33), (0, -42), (62, -33)], 2.2, ct["o"], op=.9))
    o.append(rim_light([top, brim], L, op=.8, half=6))
    return "".join(o)


def _kerchief(F, L, col, knot=1):
    ct = _cloth(L, col, "#d8c0a0", .1)
    top = spline([(-64, -26), (-68, -54), (-52, -94), (-20, -116), (22, -116), (54, -94), (70, -54), (66, -26), (44, -52), (20, -62), (-6, -64), (-30, -56)], closed=True, corners=(0, 7))
    kn = spline([(56, -44), (80, -56), (92, -42), (84, -20), (66, -26)], closed=True, corners=(0, 3))
    tails = spline([(64, -30), (84, -4), (92, 18), (76, 12), (62, -6)], closed=True, corners=(0, 2))
    o = [outline([top, kn, tails], 1.4), P(tails, ct["s"], stroke=LINE, sw=1.4), P(kn, ct["b"], stroke=LINE, sw=1.4), P(top, ct["b"])]
    o.append(clip_to(top, crescent(top, (8, 4), ct["s"], .85) + soft_light(top, L, (-70, -120, 140, 90), .2, -.3, -.3, .7)
                     + tline([(-36, -70), (0, -98), (36, -92)], 3.5, ct["h"], "lens", op=.5)
                     + P("".join(f"M {x},{y} l 5,5 m 0,-5 l -5,5" for x, y in ((-40, -62), (-16, -84), (12, -92), (38, -76), (-6, -70), (30, -58))), stroke=ct["o"], sw=1.1, op=.55)))
    o.append(tline([(56, -40), (74, -42), (84, -30)], 1.4, ct["o"], op=.8))
    o.append(rim_light([top, kn], L, op=.8, half=6))
    return "".join(o)


def _helm(F, L):
    """Steel half-helm: open face, brow ridge, nose guard, cheek plates."""
    m = _metal(L)
    g_ = _brass(L)
    dome = spline([(-62, -28), (-68, -56), (-54, -94), (-22, -114), (22, -114), (54, -94), (68, -56), (62, -28), (40, -38), (0, -44), (-40, -38)], closed=True, corners=(0, 7))
    ridge = spline([(-6, -116), (6, -116), (8, -44), (-8, -44)], closed=True)
    brow = spline([(-64, -32), (-40, -42), (0, -48), (40, -42), (64, -32), (62, -22), (40, -32), (0, -38), (-40, -32), (-62, -22)], closed=True, corners=(0, 4))
    nose = spline([(-6, -40), (6, -40), (7, -4), (3, 14), (-3, 14), (-7, -4)], closed=True, corners=(2, 3))
    o = [outline([dome, brow, nose], 1.5)]
    for s in (-1, 1):
        ck = spline([(s * 60, -26), (s * 70, -6), (s * 66, 24), (s * 56, 34), (s * 52, 8), (s * 54, -20)], closed=True, corners=(0, 3))
        o.append(P(ck, m["s"], stroke=LINE, sw=1.5) + clip_to(ck, tline([(s * 62, -18), (s * 62, 26)], 3, m["h"], "lens", op=.4)))
    o.append(P(dome, m["b"]))
    o.append(clip_to(dome, crescent(dome, (9, 5), m["s"], .95) + soft_light(dome, L, (-70, -120, 140, 100), .45, -.3, -.4, .7)
                     + tline([(-48, -70), (-20, -102), (24, -106)], 5, m["h"], "lens", op=.75) + P(ridge, m["s"], op=.55)
                     + tline([(0, -116), (0, -44)], 1.2, LINE, "even", op=.6)))
    o.append(P(dome, stroke=LINE, sw=1.6))
    o.append(P(brow, m["b"], stroke=LINE, sw=1.5) + clip_to(brow, crescent(brow, (6, 5), m["s"], .9) + tline([(-50, -40), (0, -46), (50, -40)], 1.4, m["h"], "even", op=.8)))
    o.append(P(nose, m["b"], stroke=LINE, sw=1.4) + clip_to(nose, crescent(nose, (4, 0), m["s"], .9)))
    for x, y in ((-56, -36), (56, -36), (-30, -42), (30, -42)):
        o.append(C(x, y, 2.2, g_["b"], stroke=LINE, sw=.8))
    o.append(rim_light([dome, brow], L, op=.9, half=6))
    return "".join(o)


def _auditor_gear(F, L, X):
    """Gray peaked cap and a blue glowing lens-visor across the eyes."""
    ct = _cloth(L, "#4c5058", "#a8b4c8", .12)
    ey = F["eye_y"]
    cap = spline([(-60, -26), (-68, -60), (-54, -98), (-20, -118), (22, -118), (54, -98), (68, -60), (60, -26), (30, -34), (0, -38), (-30, -34)], closed=True, corners=(0, 7))
    peak = spline([(-60, -28), (-30, -38), (0, -42), (30, -38), (60, -28), (56, -18), (0, -26), (-56, -18)], closed=True, corners=(0, 4))
    vis = spline([(-56, ey - 15), (-30, ey - 20), (0, ey - 21), (30, ey - 20), (56, ey - 15), (60, ey + 2), (52, ey + 17), (26, ey + 18), (0, ey + 12), (-26, ey + 18), (-52, ey + 17), (-60, ey + 2)], closed=True, corners=(0, 4, 6, 10))
    lens = spline([(-50, ey - 9), (-26, ey - 13), (0, ey - 13), (26, ey - 13), (50, ey - 9), (52, ey + 3), (44, ey + 11), (24, ey + 11), (0, ey + 7), (-24, ey + 11), (-44, ey + 11), (-52, ey + 3)], closed=True, corners=(0, 4, 6, 10))
    gid = uid("lz")
    o = [_soft(0, ey, 82, 30, "#58b4ff", .32)]
    o.append(outline([cap, peak], 1.4) + P(cap, ct["b"]) + clip_to(cap, crescent(cap, (8, 4), ct["s"], .9) + tline([(-40, -76), (0, -106), (36, -100)], 4, ct["h"], "lens", op=.4)))
    o.append(P(peak, ct["s"], stroke=LINE, sw=1.5) + tline([(-56, -22), (0, -30), (56, -22)], 1.2, ct["h"], "even", op=.5))
    o.append(P(vis, "#20242e", stroke=LINE, sw=2.0))
    o.append(f"<defs>{lin(gid, [(0, '#e6faff', 1), (.45, '#58b8ff', 1), (1, '#1c58c8', 1)])}</defs>" + P(lens, f"url(#{gid})", stroke="#0c2a60", sw=1.2))
    o.append(clip_to(lens, tline([(-48, ey - 3), (0, ey - 6), (48, ey - 3)], 3.2, "#ffffff", "lens", op=.85) + tline([(-44, ey + 6), (44, ey + 6)], 1.2, "#bfe8ff", "even", op=.6)
                     + P("".join(f"M {x},{ey - 12} v 22" for x in (-30, -10, 10, 30)), stroke="#2c70d8", sw=.8, op=.45)
                     + tline([(-30, ey - 10), (-20, ey - 10)], 2, "#ffffff", op=.9)))
    o.append(tline([(-58, ey - 14), (-30, ey - 19), (0, ey - 20), (30, ey - 19), (58, ey - 14)], 1.5, "#6a7284", "even", op=.8))
    o.append(rim_light([cap, peak, vis], L, op=.8, half=6))
    return "".join(o)


def _wrinkles(F, col, n=1.0, deep=False):
    ey, ix = F["eye_y"], F["ix"]
    o = []
    for s in (-1, 1):
        o.append(tline([(s * (ix + 32), ey + 2), (s * (ix + 36), ey + 8)], 1.2, col, op=.6))
        o.append(tline([(s * (ix + 30), ey + 8), (s * (ix + 33), ey + 15)], 1.1, col, op=.5))
        o.append(tline([(s * 14, F["nose"] - 4), (s * 22, F["mouth"] - 4), (s * 26, F["mouth"] + 6)], 1.5, col, op=.55))
        o.append(tline([(s * 14, ey - 26), (s * 4, ey - 29)], 1.1, col, op=.45))
    o.append(tline([(-10, ey - 34), (0, ey - 36), (10, ey - 34)], 1.0, col, op=.4))
    if deep:
        o.append(tline([(-26, F["mouth"] + 14), (0, F["mouth"] + 18), (26, F["mouth"] + 14)], 1.1, col, op=.35))
    return "".join(o)


# ------------------------------------------------------------------ face
def _face_layers(C, F, sk, L, X, H):
    fd = F["d"]
    o = [P(fd, sk["b"])]
    inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65), crescent(fd, (9, 2), sk["s"], .8)]
    for s in (-1, 1):
        inner.append(_soft(s * (F["ix"] + 18), F["eye_y"] - 14, 18, 7, sk["s"], .3 if s < 0 else .45))
        inner.append(_soft(s * (F["ix"] + 22), F["eye_y"] + 22, 16, 10, BLUSH, C.get("blush", .34)))
    inner.append(_soft(1, F["nose"] + 1, 7, 4.5, BLUSH, .3))
    ds = [c.d for c in H["bangs"] + H["side"]]
    if ds:
        inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 12} H -80 Z", hair_cast(ds, fd, sk["o"], (2.5, 6), .55)))
    if C.get("freckles"):
        inner.append(freckles(F, C["freckles"], 11, mix(sk["o"], "#b8582a", .5), 1.0))
    if C.get("skin_extra"):
        inner.append(C["skin_extra"](F, sk, L))
    if X.get("blush"):
        inner.append(blush(F, sk, 1.1, 4))
    if X.get("wet"):
        inner.append(wet_skin(F, sk))
    o.append(clip_to(fd, "".join(inner)))
    return "".join(o)


def _brows(C, F, X, Pm, L, over_hair):
    col = tint(C["brow"], L, .4)
    kind = X["brow"] or C.get("brow_kind", "soft")
    sh = brow_pair(F, Pm, kind, col, C.get("brow_th", 3.3), .96, C.get("brow_gap", 8.4))
    return f'<g opacity=".5">{sh}</g>' if over_hair else sh


def _features(C, F, sk, L, X, Pm):
    o = []
    if not C.get("visor"):
        o.append(eye_pair(F, Pm, X, sk, L, C["iris"]))
    o.append(nose(F, sk, L, C.get("nose", .8), bridge=False))
    o.append(mouth(X["mouth"], F, sk, L, C.get("mouth_w", 1.0)))
    if C.get("stache"):
        o.append(C["stache"](F, L))
    if X.get("sludge"):
        cx, cy = mouth_corner(X["mouth"], F, 1.0, 1)
        o.append(sludge(cx - 1, cy + 1, 26, side=1))
    if X.get("tears"):
        o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
    if X.get("sweat"):
        o.append(sweat(-46, -20, .9))
    return "".join(o)


# ------------------------------------------------------------------ neck / collar layers (shared by bust and figure)
def _neck_cut(kind):
    if kind == "stand":
        return "M -200,-200 H 200 V 98 H -200 Z"
    if kind == "round":
        return "M -200,-200 H 200 V 88 H 38 Q 0,128 -38 88 H -200 Z"
    if kind == "shawl":
        return "M -200,-200 H 200 V 100 H -200 Z"
    return "M -200,-200 H 200 V 114 H -200 Z"


def _neck_layers(C, F, sk, L, X, nsvg, nd):
    ct = _cloth(L, C["coat"], C.get("hi", "#8fa0c8"))
    tr = _cloth(L, C.get("trim", C["coat"]), "#ffffff", .15)
    st = cloth_tones(C.get("shirt", "#efe4cc"), L, .35)
    g_ = _brass(L)
    kind = C.get("collar", "stand")
    o = dict(neck=clip_to(_neck_cut(kind), nsvg), back="", front="")
    f = []
    if kind == "stand":
        o["back"] = P(spline([(-30, 66), (-20, 58), (0, 56), (20, 58), (30, 66), (0, 76)], closed=True, corners=(0, 4)), ct["o"], stroke=LINE, sw=1.4)
        band = spline([(-30, 66), (-37, 74), (-39, 98), (-20, 108), (0, 112), (20, 108), (39, 98), (37, 74), (30, 66), (0, 76)], closed=True, corners=(0, 8))
        f.append(P(band, tr["b"], stroke=LINE, sw=1.9))
        f.append(clip_to(band, crescent(band, (6, 3), tr["s"], .9) + tline([(-30, 82), (-18, 100), (0, 106)], 3, tr["h"], "even", op=.5)))
        f.append(tline([(0, 77), (0, 111)], 1.4, LINE, "even", op=.8))
        f.append(seam([(-31, 70), (-30, 100), (-14, 108), (0, 110)], g_["b"] if C.get("brass") else light(tr["b"], .3), 1.1, None, .9))
        if C.get("shirt_peek"):
            f.append(tline([(-24, 66), (0, 74), (24, 66)], 2.4, st["b"], "lens"))
        f.append(rim_light([band], L, occl=[nd], op=.7, half=0))
    elif kind == "v":
        o["back"] = P(spline([(-36, 74), (-22, 66), (0, 63), (22, 66), (36, 74), (40, 98), (-40, 98)], closed=True), ct["o"], stroke=LINE, sw=1.6)
        sh = spline([(-26, 82), (-12, 98), (0, 108), (12, 98), (26, 82), (36, 106), (22, 136), (0, 144), (-22, 136), (-36, 106)], closed=True, corners=(0, 4))
        f.append(P(sh, st["b"], stroke=LINE, sw=1.6) + clip_to(sh, crescent(sh, (6, 3), st["s"], .8)))
        for s_ in (-1, 1):
            cl = spline([(s_ * 28, 70), (s_ * 40, 76), (s_ * 58, 98), (s_ * 60, 124), (s_ * 40, 144), (s_ * 34, 112), (s_ * 28, 92)], closed=True, corners=(0, 3, 4))
            f.append(P(cl, ct["b"], stroke=LINE, sw=1.8) + clip_to(cl, crescent(cl, (6, 3) if s_ > 0 else (-2, 5), ct["s"], .9) + tline([(s_ * 30, 80), (s_ * 46, 92), (s_ * 54, 114)], 3, ct["h"], "even", op=.5)))
            if C.get("trim"):
                f.append(seam([(s_ * 31, 76), (s_ * 44, 84), (s_ * 55, 102), (s_ * 55, 122)], tr["b"], 2.4, None, .95))
        f.append(rim_light([sh], L, occl=[nd], op=.7, half=0))
    elif kind == "round":
        o["back"] = ""
        rb = [(-40, 88), (-24, 104), (0, 112), (24, 104), (40, 88)]
        f.append(tline([(x, y + 1.6) for x, y in rb], 6, ct["o"], "even", op=.85) + tline(rb, 5, tr["b"], "even") + tline([(x, y - 1.6) for x, y in rb], 1.4, tr["h"], "even", op=.5))
    elif kind == "shawl":
        sw = spline([(-44, 74), (-26, 64), (0, 62), (26, 64), (44, 74), (60, 110), (30, 134), (0, 142), (-30, 134), (-60, 110)], closed=True, corners=(0, 4))
        f.append(P(sw, tr["b"], stroke=LINE, sw=1.9) + clip_to(sw, crescent(sw, (7, 3), tr["s"], .9) + fold_fan((0, 130), -90, 4, 40, 70, tr["o"], 2.2) + soft_light(sw, L, (-60, 60, 120, 90), .2, -.2, .2, .7)))
        f.append(rim_light([sw], L, occl=[nd], op=.7, half=0))
        o["back"] = P(spline([(-30, 66), (-20, 58), (0, 56), (20, 58), (30, 66), (0, 76)], closed=True, corners=(0, 4)), st["b"], stroke=LINE, sw=1.2)
    elif kind == "high":
        o["back"] = P(spline([(-34, 60), (-22, 50), (0, 48), (22, 50), (34, 60), (0, 80)], closed=True, corners=(0, 4)), ct["o"], stroke=LINE, sw=1.4)
        for s_ in (-1, 1):
            fl = spline([(s_ * 18, 56), (s_ * 34, 40), (s_ * 50, 44), (s_ * 58, 70), (s_ * 62, 112), (s_ * 40, 134), (s_ * 12, 124), (s_ * 8, 90)], closed=True, corners=(1, 2, 4, 6))
            f.append(P(fl, ct["b"], stroke=LINE, sw=2.0))
            f.append(clip_to(fl, crescent(fl, (6, 3) if s_ > 0 else (-2, 5), ct["s"], .9) + tline([(s_ * 22, 60), (s_ * 40, 52), (s_ * 52, 72)], 3, ct["h"], "even", op=.5)
                             + tline([(s_ * 16, 70), (s_ * 18, 120)], 1.3, LINE, "even", op=.5)))
            f.append(seam([(s_ * 22, 56), (s_ * 36, 46), (s_ * 48, 50), (s_ * 54, 72)], light(ct["b"], .3), .9, "3 2.2", .7))
    o["front"] = "".join(f)
    return o


# ------------------------------------------------------------------ bust
def _bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .4)])}</defs>" + R(-200, 180, 400, 100, f"url(#{gid})"))


def _button(x, y, s=1.0, L=None):
    g_ = _brass(L or LIT_DEFAULTS)
    b = g_["b"]
    g = (P("M -3,-6 Q 0,-9 3,-6 Z", b, stroke=LINE, sw=.9) + P("M -4,-5.8 L 4,-5.8 L 4.8,3.8 L -4.8,3.8 Z", b, stroke=LINE, sw=1.0)
         + P("M -1.8,-3.8 L 1.8,-3.8 L 2.2,2 L -2.2,2 Z", "#ffe9a8") + P("M -5,3.8 L 5,3.8 L 4,6.4 L -4,6.4 Z", g_["s"], stroke=LINE, sw=.9))
    return G(g, x, y, s)


def _plain_button(x, y, col, L, r=3.6):
    c = tint(col, L, .4)
    return C(x, y, r, c, stroke=LINE, sw=.9) + C(x - .8, y - .8, r * .35, light(c, .5), op=.7)


def _bust_torso(C_, F, sk, L, X):
    B = bust_base(F, sk, L, C_["build"], skin=False)
    bd = B["body_d"]
    ct = _cloth(L, C_["coat"], C_.get("hi", "#8fa0c8"))
    o = [outline(bd, 1.3), P(bd, ct["b"])]
    sh = [crescent(bd, (22, 6), ct["s"], .95), soft_light(bd, L, (-180, 90, 360, 200), .07, .3, .05, .7)]
    ax = B["arm_x"]
    sh.append(tline([(ax + 8, 150), (ax - 2, 206), (ax - 4, 278)], 1.5, LINE, op=.9))
    sh.append(fold_fan((ax - 3, 174), 122, 3, 32, 26, ct["s"], 2.4, seed=4, op=.6))
    sh.append(tline([(-96, 140), (-120, 190)], 6, ct["h"], op=.3))
    if C_.get("bust_extra"):
        sh.append(C_["bust_extra"](B, ct, L, F, sk))
    o.append(clip_to(bd, "".join(sh)))
    if C_.get("bust_over"):
        o.append(C_["bust_over"](B, ct, L, bd))
    o.append(rim_light([bd], L, op=.9, half=0))
    o.append(_bust_fade(bd))
    return "".join(o), B


def _head_parts(C_, X, L, body=True):
    sk = skin_tones(C_["skin"], L)
    hr = hair_tones(C_["hair"], L, C_.get("hair_hi"), X.get("wet"))
    F = face_shape(**C_["face"])
    Pm = eye_params(C_["eye"][0], **C_["eye"][1])
    H = C_["hair_fn"](X.get("wet"))
    nsvg, nd = neck(F, sk, L, C_.get("nw", 24), 24, C_.get("nbase", 118), scm=5)
    ears = [ear(s_, F, sk, L, C_.get("ear", 1.0)) for s_ in (-1, 1)]
    ear_ds = [e[1] for e in ears]
    out = dict(back=_hair_back(H, hr, L, occl=[F["d"], nd] + ear_ds))
    NL = _neck_layers(C_, F, sk, L, X, nsvg, nd)
    out.update(nback=NL["back"], neck=NL["neck"], nfront=NL["front"])
    out["torso"] = _bust_torso(C_, F, sk, L, X)[0] if body else ""
    o = [e[0] for e in ears]
    ex, et, eb = F["ear"]
    o.append(clip_to(ear_ds, _soft(-ex - 5, et + 4, 11, 10, BLUSH, .4) + _soft(ex + 5, et + 4, 11, 10, BLUSH, .4)))
    o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
    o.append(_face_layers(C_, F, sk, L, X, H))
    o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
    o.append(P(F["d"], stroke=LINE, sw=2.2))
    if C_.get("wrinkles"):
        o.append(clip_to(F["d"], _wrinkles(F, mix(sk["o"], LINE, .2), 1.0, C_["wrinkles"] == 2)))
    o.append(_features(C_, F, sk, L, X, Pm))
    if not C_.get("no_brows"):
        o.append(_brows(C_, F, X, Pm, L, False))
    o.append(_hair_front(H, hr, L, X, occl=[F["d"], nd] + ear_ds + ([H["dome"]] if H.get("dome") else [])))
    if C_.get("gear"):
        o.append(C_["gear"](F, L, X))
    if C_.get("glasses"):
        o.append(_glasses_round(F, L, C_["glasses"]))
    if not C_.get("no_brows"):
        o.append(_brows(C_, F, X, Pm, L, True))
    out["face"] = "".join(o)
    out.update(F=F, sk=sk, hr=hr, nd=nd)
    return out


def _expr(C_, expr):
    given = expr or {}
    d = C_["default"]
    X = norm_expr(expr, mouth=d.get("mouth", "flat"), brow=d.get("brow"), eyes=d.get("eyes", "normal"))
    if given.get("brow") is None and ("brow" in given or any(given.get(k) for k in ("tears", "welling", "sweat"))):
        X["brow"] = "worried" if (given.get("tears") or given.get("welling") or given.get("sweat")) else None
    return X


def build_head(C_, variant_label, expr=None, lit=None, body=True, part="all"):
    X = _expr(C_, expr)
    L = norm_lit(lit)
    H = _head_parts(C_, X, L, body)
    if part == "back":
        return H["back"]
    front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
    return front if part == "front" else H["back"] + front


# ------------------------------------------------------------------ figure
def _hf(J, svg):
    return G(svg, J["head"][0], J["head"][1], J["hs"])


def _ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def _set_in(T, side, content):
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    k = (D[1] - A[1]) / (D[0] - A[0]) if abs(D[0] - A[0]) > 1e-3 else 0
    ya = A[1] + k * (-1000 - A[0])
    yb = A[1] + k * (1000 - A[0])
    ya, yb = min(ya, A[1] + 60), min(yb, A[1] + 60)
    return clip_to(f"M -1000,{ya:.1f} L 1000,{yb:.1f} L 1000,2400 L -1000,2400 Z", content)


def _across(S, u, wo, wi, side):
    a, n = S["axis"](u), vperp(S["tangent"](u))
    return vadd(a, vmul(n, -side * wo)), vadd(a, vmul(n, side * wi))


def hang(J, side, out=6, bend=8, reach=1.0):
    """Natural hanging arm: (elbow, wrist) for side -1/+1."""
    sh = J["sh"][side]
    el = (sh[0] + side * out, sh[1] + J["upper"] * reach)
    wr = (el[0] + side * bend * .5, el[1] + J["fore"] * reach * .98)
    return el, wr


def build_figure(C_, expr=None, lit=None, rim="#9a7bff"):
    """Generic figure builder. C_["fig"] holds: heads, hem, flare, trouser, shoe, sw/hw, tilt, scale, arms(ctx), props(ctx), deco(ctx)."""
    FG = C_["fig"]
    X = _expr(C_, expr)
    L = norm_lit(lit, rim)
    Hh = contrapposto(heads=FG.get("heads", 7.5))["H"]
    J = contrapposto(heads=FG.get("heads", 7.5), weight=FG.get("weight", -1), tilt=FG.get("tilt", 4.0), sw=Hh * FG.get("sw", .66), hw=Hh * FG.get("hw", .6),
                     **({"shift": Hh * FG["shift"]} if "shift" in FG else {}), **({"free_out": FG["free_out"]} if "free_out" in FG else {}))
    if FG.get("heads", 7.5) < 7.4:   # shorter skeleton: refit the free leg like june.py
        w, f = J["weight"], -J["weight"]
        J["knee"][w] = vadd(lerp(J["hip"][w], J["ankle"][w], .5), (-w * Hh * .03, 0))
        ln = dist(J["hip"][f], J["ankle"][f]) * 1.012
        J["thigh"], J["shin"] = ln * .505, ln * .495
        J["knee"][f] = ik2(J["hip"][f], J["ankle"][f], J["thigh"], J["shin"], bend=f)
    Hp = _head_parts(C_, X, L, body=False)
    sk = Hp["sk"]
    H = J["H"]
    o = [_hf(J, Hp["back"]), _hf(J, Hp["nback"])]
    ct = _cloth(L, C_["coat"], C_.get("hi", "#8fa0c8"))
    tr = cloth_tones(FG["trouser"], L, .15)
    px, py = J["pit"]
    shL, shR = J["sh"][-1], J["sh"][1]
    ankle_y = (J["ankle"][-1][1] + J["ankle"][1][1]) / 2
    hem_y = {"coat": J["crotch"][1] + H * .5, "short": J["crotch"][1] + H * .08, "long": ankle_y - H * .85,
             "robe": ankle_y - H * .42, "skirt": (J["knee"][-1][1] + J["knee"][1][1]) / 2 - H * .1,
             "tunic": J["crotch"][1] + H * .22}[FG["hem"]]
    T = torso_shape(J, ease=FG.get("ease", 8), k=FG.get("k", 1.05), waist_k=FG.get("waist_k", 1.1), hem_y=hem_y, hem_flare=FG.get("flare", 9))
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    ctx = dict(J=J, T=T, ct=ct, L=L, px=px, py=py, cx_w=cx_w, cx_h=cx_h, wy=wy, hem_y=hem_y, H=H, sk=sk, shL=shL, shR=shR, X=X, C=C_)
    # legs and shoes
    legs = []
    for side in (-1, 1):
        TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=FG.get("lk", 1.1), ease=FG.get("lease", 6), hem=FG.get("lhem", 20), flare=FG.get("lflare", 0))
        legs.append(TL["d"])
        kn = J["knee"][side]
        det = [crescent(TL["d"], (9, 0), tr["s"], .9), tline([vadd(TL["axis"](.2), (-side * 5, 0)), vadd(TL["axis"](.9), (-side * 4, 0))], 5, tr["h"], "lens", op=.3),
               fold(vadd(kn, (-12, -20)), vadd(kn, (11, -2)), 2.4, tr["o"], .12, .8), fold(vadd(kn, (10, -10)), vadd(kn, (-8, 14)), 2.0, tr["s"], -.1, .6),
               zfolds(TL["axis"](1.6), TL["axis"](1.9), 2, 12, tr["o"], 2.2, seed=4 + side, op=.7)]
        o.append(P(TL["d"], tr["b"], stroke=LINE, sw=2) + clip_to(TL["d"], "".join(det)))
        gy = 965 + (H * .025 if side != J["weight"] else 0)
        sk_, sc_, sl_ = FG["shoe"]
        o.append(shoe(J["ankle"][side][0] + side * 3, gy - 36 * FG.get("shs", 1.3), side, sk_, sc_, FG.get("shs", 1.3), L, sole=sl_, height=FG.get("shoe_h", 0.0), skin=C_["skin"]))
    o.append(rim_light(legs, L, op=.9, up=.15, half=J["hip"][1][0]))
    # prop behind the body
    ctx["arms"] = FG["arms"](ctx)
    pr = FG.get("props")
    pb, pf = pr(ctx) if pr else ("", "")
    o.append(pb)
    # torso
    body = [P(T["d"], ct["b"]), crescent(T["d"], (22, 4), ct["s"], .9), soft_light(T["d"], L, (-150, 190, 300, 300), .06, .25, .1, .6)]
    body.append(fold((px - 40, py + 70), (cx_w - 38, wy - 20), 2.6, ct["s"], .08, .7) + fold((px + 44, py + 66), (cx_w + 40, wy - 18), 2.6, ct["o"], -.08, .6)
                + fold((cx_h - 36, wy + 70), (cx_h - 50, hem_y - 6), 3.0, ct["s"], .05, .7) + fold((cx_h + 38, wy + 70), (cx_h + 50, hem_y - 6), 3.0, ct["o"], -.05, .6))
    if FG.get("deco"):
        body.append(FG["deco"](ctx))
    body.append(tline([(T["left"][-1][0] - 2, hem_y - 5), (cx_h - 1, hem_y - 4), (T["right"][-1][0] + 2, hem_y - 5)], 2.6, ct["o"], "even", op=.6))
    o.append(outline(T["d"], 1.3) + P(T["d"], ct["b"]) + clip_to(T["d"], "".join(body)) + P(T["d"], stroke=LINE, sw=2.1))
    if FG.get("over"):
        o.append(clip_to(T["d"], FG["over"](ctx)))
    # arms
    A = ctx["arms"]
    SL = {-1: sleeve(shL, A["elL"], A["wrL"], -1, k=FG.get("sk", 1.0), ease=FG.get("sease", 3.2), cuff=FG.get("cuff", 13.5)),
          1: sleeve(shR, A["elR"], A["wrR"], 1, k=FG.get("sk", 1.0), ease=FG.get("sease", 3.2), cuff=FG.get("cuff", 13.5))}
    for side in (-1, 1):
        S = SL[side]
        el = A["elL"] if side < 0 else A["elR"]
        lay = [P(S["d"], ct["b"], stroke=LINE, sw=2.0),
               clip_to(S["d"], crescent(S["d"], (8, 2), ct["s"], .92) + tline([S["axis"](.15), S["axis"](.9), S["axis"](1.3)], 5, ct["h"], "lens", op=.3)
                       + fold_fan(vadd(el, (-side * 6, -5)), -90 + side * 55 if side > 0 else -90 - 55, 3, 22, 34, ct["o"], 2.0, seed=40 + side, op=.6)
                       + fold(S["axis"](1.15), S["axis"](1.5), 2.0, ct["s"], .1, .7))]
        c0, c1 = _across(S, 1.8, 14.4, 13.6, side)
        lay.append(tline([c0, c1], 3.0, ct["o"], "even", op=.8))
        cc = FG.get("cuffcol")
        if cc:
            tc = tint(cc, L, .4)
            lay.append(tline([vadd(c0, (0, 2)), vadd(c1, (0, 2))], 4.4, tc, "even", op=.95))
        if side > 0:
            lay.append(rim_light([S["d"]], L, op=.9, up=.15, half=px))
        o.append(_set_in(T, side, "".join(lay)))
    for side, nm in ((-1, "L"), (1, "R")):
        o.append(hand(A["wr" + nm][0], A["wr" + nm][1], A["pose" + nm], side, FG.get("hs", .96), _ang(A["el" + nm], A["wr" + nm]) + A.get("rot" + nm, 0), C_["skin"], sk=sk, L=L,
                      glove=FG.get("glove", False) and True))
    o.append(pf)
    o.append(_hf(J, Hp["neck"]))
    o.append(_hf(J, Hp["nfront"]))
    o.append(_hf(J, Hp["face"]))
    return "".join(o), FG.get("scale", 1.0)


# ------------------------------------------------------------------ garment pieces (bust extras)
def _bx_buttons(ys=(200, 240), col=None):
    def f(B, ct, L, F, sk):
        o = [tline([(0, 112), (0, 280)], 1.6, LINE, op=.85), tline([(3, 112), (3, 280)], 6, ct["o"], op=.35)]
        o.append(tline([(-8, 120), (-12, 200)], 1.2, ct["o"], op=.5))
        return "".join(o)
    return f


def _over_buttons(ys=(200, 240), brass=True, col="#2a2a32"):
    def f(B, ct, L, bd):
        return "".join(_button(0, y, .9, L) if brass else _plain_button(0, y, col, L, 4) for y in ys)
    return f


def _bx_navy(B, ct, L, F, sk):
    return _bx_buttons()(B, ct, L, F, sk)


def _lantern_pin(x, y, s, col, L, rot=0):
    c = tint(col, L, .3)
    g = (P("M -3,-8 Q 0,-11 3,-8 Z", c, stroke=LINE, sw=.9) + P("M -5,-7 L 5,-7 L 6,4 L -6,4 Z", c, stroke=LINE, sw=1.0)
         + P("M -2.4,-5 L 2.4,-5 L 3,2 L -3,2 Z", "#ffd88a") + P("M -6,4 L 6,4 L 5,7 L -5,7 Z", dark(c, .25), stroke=LINE, sw=.9))
    return G(g, x, y, s, rot=rot)


def _sash(col, L, pts, w=22, trim=None):
    c = tint(col, L, .4)
    o = tline(pts, w + 3, LINE, "even") + tline(pts, w, c, "even") + tline([(x - 3, y - 4) for x, y in pts], 2, light(c, .35), "even", op=.6)
    if trim:
        t = tint(trim, L, .4)
        o += tline([(x + 8, y + 3) for x, y in pts], 2, t, "even", op=.9) + tline([(x - 9, y - 3) for x, y in pts], 2, t, "even", op=.9)
    return o


# ------------------------------------------------------------------ variants
def _stache_of(col, k=1.0, drop=0):
    def f(F, L):
        c = tint(col, L, .4)
        my = F["mouth"] - 8 + drop
        return P(spline([(0, my - 2), (-8 * k, my - 5), (-18 * k, my - 2), (-24 * k, my + 5), (-14 * k, my + 2), (-6 * k, my + 1), (0, my + 1.5),
                         (6 * k, my + 1), (14 * k, my + 2), (24 * k, my + 5), (18 * k, my - 2), (8 * k, my - 5)], closed=True, corners=(0,)), c, stroke=LINE, sw=1.0)
    return f


def _fd_none(ctx):
    return ""


def _fd_navy(trim=None, brass=True, buttons=True, hemline=None, belt=None):
    """Coat-front detail for a long buttoned coat: opening seam, buttons, hem trim."""
    def f(ctx):
        ct, L = ctx["ct"], ctx["L"]
        px, py, cx_w, cx_h, wy, hem_y = ctx["px"], ctx["py"], ctx["cx_w"], ctx["cx_h"], ctx["wy"], ctx["hem_y"]
        o = []
        e = [(px, py - 20), (_lf(px, cx_w, .5), py + 60), (cx_w, py + 130), (cx_w, wy + 20), (cx_h, hem_y)]
        o.append(tline(e, 1.9, LINE, "even") + tline([(x + 3, y) for x, y in e], 5, ct["o"], op=.4))
        if buttons:
            for y in (py + 40, py + 90, py + 140, wy + 10, wy + 52):
                if y < hem_y - 20:
                    o.append(_button(_lf(cx_w, cx_h, max(0, (y - wy) / max(1, hem_y - wy))) + 0, y, .8, L) if brass else _plain_button(cx_w, y, "#2a2a32", L, 3.4))
        if hemline:
            t = tint(hemline, L, .4)
            o.append(tline([(ctx["T"]["left"][-1][0] - 2, hem_y - 12), (cx_h, hem_y - 10), (ctx["T"]["right"][-1][0] + 2, hem_y - 12)], 5, t, "even", op=.95))
        if belt:
            b = tint(belt, L, .4)
            o.append(tline([(ctx["T"]["left"][2][0] - 4, wy + 6), (cx_w, wy + 8), (ctx["T"]["right"][2][0] + 4, wy + 6)], 9, LINE, "even") + tline([(ctx["T"]["left"][2][0] - 4, wy + 6), (cx_w, wy + 8), (ctx["T"]["right"][2][0] + 4, wy + 6)], 6.4, b, "even"))
            o.append(R(cx_w - 7, wy + 1, 14, 12, _brass(L)["b"], rx=2, stroke=LINE, sw=1.2))
        return "".join(o)
    return f


def _lf(a, b, t):
    return a + (b - a) * t


def _arms_hang(out=6, bend=10, reachL=1.0, reachR=1.0, poseL="relaxed", poseR="relaxed"):
    def f(ctx):
        J = ctx["J"]
        elL, wrL = hang(J, -1, out, bend, reachL)
        elR, wrR = hang(J, 1, out, bend, reachR)
        return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL=poseL, poseR=poseR)
    return f


def _shoe(kind="shoe", col="#3a2a26", sole="#17110f"):
    return (kind, col, sole)


# ---------- per-variant prop / deco builders
def _books(ctx, at, rot=0, col="#7a3a30", col2="#3f6e6a", s=1.0):
    L = ctx["L"]
    a, b = cloth_tones(col, L, .25), cloth_tones(col2, L, .25)
    pg = cloth_tones("#f2ead6", L, .3)
    o = ""
    for k, (c, w, h, dy) in enumerate(((b, 78, 18, 0), (a, 70, 16, -17))):
        o += P(f"M {-w / 2},{dy} L {w / 2},{dy} L {w / 2},{dy + h} L {-w / 2},{dy + h} Z", c["b"], stroke=LINE, sw=1.6)
        o += tline([(-w / 2 + 2, dy + h - 4), (w / 2 - 2, dy + h - 4)], 3, pg["b"], "even", op=.9) + tline([(-w / 2 + 4, dy + 4), (-w / 2 + 4, dy + h - 2)], 2, c["o"], "even", op=.7)
    return G(o, at[0], at[1], s, rot=rot)


def _prop_books(ctx):
    A = ctx["arms"]
    return "", ""


def _arms_books(ctx):
    J = ctx["J"]
    elL, wrL = hang(J, -1, 6, 10)
    shR = J["sh"][1]
    # right arm bends to hold books against the hip/chest
    elR = (shR[0] + 22, shR[1] + J["upper"] * .95)
    wrR = (elR[0] - 44, elR[1] - 24)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="relaxed", poseR="hold", rotR=-10)


def _props_books(ctx):
    A = ctx["arms"]
    return "", _books(ctx, (A["wrR"][0] - 6, A["wrR"][1] + 8), -8, s=1.0)


def _props_spear(ctx):
    L, J = ctx["L"], ctx["J"]
    A = ctx["arms"]
    x = A["wrR"][0] + 4
    m = _metal(L)
    w = tint("#6a4a2c", L, .45)
    top, bot = -30, 975
    sh = tline([(x, bot), (x + 2, top)], 8, LINE, "even") + tline([(x, bot), (x + 2, top)], 5.6, w, "even") + tline([(x - 1.4, bot), (x + .6, top)], 1.2, light(w, .4), "even", op=.7)
    head = P(f"M {x + 2},{top - 62} L {x + 12},{top - 18} L {x + 8},{top - 6} L {x - 4},{top - 6} L {x - 8},{top - 18} Z", m["b"], stroke=LINE, sw=1.8)
    head += clip_to(f"M {x + 2},{top - 62} L {x + 12},{top - 18} L {x + 8},{top - 6} L {x - 4},{top - 6} L {x - 8},{top - 18} Z", tline([(x - 2, top - 8), (x + 1, top - 56)], 3, m["h"], "lens", op=.8) + crescent(f"M {x + 2},{top - 62} L {x + 12},{top - 18} L {x + 8},{top - 6} L {x - 4},{top - 6} L {x - 8},{top - 18} Z", (6, 0), m["s"], .9))
    head += P(f"M {x - 7},{top - 4} L {x + 11},{top - 4} L {x + 9},{top + 6} L {x - 5},{top + 6} Z", m["s"], stroke=LINE, sw=1.4)
    pen = P(f"M {x + 4},{top + 8} L {x + 22},{top + 20} L {x + 16},{top + 46} L {x + 6},{top + 34} Z", tint("#2f6a4a", L, .4), stroke=LINE, sw=1.2)
    return sh + head + pen, ""


def _arms_spear(ctx):
    J = ctx["J"]
    elL, wrL = hang(J, -1, 6, 10)
    shR = J["sh"][1]
    elR = (shR[0] + 30, shR[1] + J["upper"] * .85)
    wrR = (shR[0] + 40, elR[1] + J["fore"] * .55 - 20)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="relaxed", poseR="hold", rotR=2)


def _props_cane(ctx):
    L = ctx["L"]
    A = ctx["arms"]
    x, y = A["wrR"][0] + 2, A["wrR"][1] + 8
    w = tint("#5a3c24", L, .45)
    sh = tline([(x, 972), (x - 2, y - 6)], 7, LINE, "even") + tline([(x, 972), (x - 2, y - 6)], 4.6, w, "even") + tline([(x - 1.4, 972), (x - 3.4, y - 6)], 1, light(w, .4), "even", op=.7)
    crook = P(f"M {x - 2},{y - 4} Q {x - 4},{y - 22} {x + 12},{y - 22} Q {x + 24},{y - 22} {x + 22},{y - 10}", stroke=LINE, sw=8) + P(f"M {x - 2},{y - 4} Q {x - 4},{y - 22} {x + 12},{y - 22} Q {x + 24},{y - 22} {x + 22},{y - 10}", stroke=w, sw=5)
    return sh + crook, ""


def _arms_cane(ctx):
    J = ctx["J"]
    elL, wrL = hang(J, -1, 8, 12, .95)
    shR = J["sh"][1]
    elR = (shR[0] + 14, shR[1] + J["upper"] * .95)
    wrR = (shR[0] + 26, elR[1] + J["fore"] * .9)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="relaxed", poseR="hold", rotR=0)


def _props_basket(ctx):
    L = ctx["L"]
    A = ctx["arms"]
    x, y = A["wrL"][0] + 2, A["wrL"][1] + 34
    w = tint("#9a7240", L, .4)
    bk = spline([(x - 34, y - 14), (x + 34, y - 14), (x + 28, y + 26), (x - 28, y + 26)], closed=True, corners=(0, 1, 2, 3), tension=.6)
    o = P(f"M {x - 30},{y - 14} Q {x},{y - 74} {x + 30},{y - 14}", stroke=LINE, sw=7) + P(f"M {x - 30},{y - 14} Q {x},{y - 74} {x + 30},{y - 14}", stroke=w, sw=4)
    o += P(bk, w, stroke=LINE, sw=2) + clip_to(bk, P("".join(f"M {x - 36},{y - 10 + k * 8} H {x + 36}" for k in range(5)), stroke=dark(w, .4), sw=1.2, op=.7)
                                                 + P("".join(f"M {x - 26 + k * 9},{y - 14} L {x - 22 + k * 9},{y + 26}" for k in range(7)), stroke=dark(w, .35), sw=1, op=.6) + crescent(bk, (6, 6), dark(w, .3), .8))
    o += P(f"M {x - 22},{y - 14} q 6,-16 14,-8 q 8,-12 16,0 q 4,10 -2,8 Z", tint("#a86a32", L, .3), stroke=LINE, sw=1.1)
    return "", o


def _arms_basket(ctx):
    J = ctx["J"]
    shL = J["sh"][-1]
    elL = (shL[0] - 8, shL[1] + J["upper"] * .98)
    wrL = (elL[0] + 4, elL[1] + J["fore"] * .6 + 0)
    elR, wrR = hang(J, 1, 6, 10)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="hold", poseR="relaxed", rotL=0)


def _arms_clasp(ctx):
    J = ctx["J"]
    shL, shR = J["sh"][-1], J["sh"][1]
    elL = (shL[0] + 8, shL[1] + J["upper"] * .98)
    elR = (shR[0] - 8, shR[1] + J["upper"] * .98)
    wrL = (ctx["cx_w"] - 12, elL[1] + J["fore"] * .5)
    wrR = (ctx["cx_w"] + 12, elR[1] + J["fore"] * .46)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="relaxed", poseR="relaxed", rotL=10, rotR=-10)


def _arms_behind(ctx):
    return _arms_hang(4, 6, .98, .98)(ctx)


def _arms_pointer(ctx):
    J = ctx["J"]
    elL, wrL = hang(J, -1, 8, 12)
    shR = J["sh"][1]
    elR = (shR[0] + 26, shR[1] + J["upper"] * .8)
    wrR = (shR[0] + 52, elR[1] - 8)
    return dict(elL=elL, wrL=wrL, elR=elR, wrR=wrR, poseL="relaxed", poseR="open", rotR=-70)


# ---- figure deco for specific garments
def _fd_apron(col, bib=True):
    def f(ctx):
        L = ctx["L"]
        px, py, cx_w, cx_h, wy, hem_y = ctx["px"], ctx["py"], ctx["cx_w"], ctx["cx_h"], ctx["wy"], ctx["hem_y"]
        ap = cloth_tones(col, L, .3)
        sh = spline([(px - 34, py + 40), (px + 34, py + 40), (cx_w + 40, wy), (cx_h + 54, hem_y - 40), (cx_h - 54, hem_y - 40), (cx_w - 40, wy)], closed=True, corners=(0, 1, 2, 3, 4, 5), tension=.4)
        o = P(sh, ap["b"], stroke=LINE, sw=1.8) + clip_to(sh, crescent(sh, (6, 3), ap["s"], .9) + fold((cx_w - 10, wy + 10), (cx_w - 20, hem_y - 60), 2.2, ap["s"], .05, .6)
                                                          + fold((cx_w + 16, wy + 8), (cx_w + 26, hem_y - 60), 2.2, ap["o"], -.05, .5)
                                                          + tline([(cx_w - 30, wy + 40), (cx_w + 30, wy + 40)], 1.2, ap["o"], "even", op=.6)
                                                          + P(f"M {cx_w - 24},{wy + 46} h 48 v 30 h -48 Z", ap["s"], stroke=ap["o"], sw=1, op=.7))
        o += tline([(px - 30, py + 40), (px - 22, py - 20)], 4, ap["b"], "even") + tline([(px + 30, py + 40), (px + 22, py - 20)], 4, ap["b"], "even")
        o += tline([(cx_w - 40, wy), (cx_w + 40, wy)], 5, ap["h"], "even", op=.8)
        return o
    return f


def _fd_suspenders(col, shirt_patch=True):
    def f(ctx):
        L = ctx["L"]
        px, py, cx_w, wy = ctx["px"], ctx["py"], ctx["cx_w"], ctx["wy"]
        sc = tint(col, L, .4)
        o = ""
        for s in (-1, 1):
            e = [(px + s * 30, py - 26), (px + s * 28, py + 40), (cx_w + s * 22, wy)]
            o += tline(e, 8, LINE, "even") + tline(e, 5.6, sc, "even") + tline([(x - 1.6, y) for x, y in e], 1, light(sc, .4), "even", op=.6)
            o += _plain_button(cx_w + s * 22, wy + 2, "#c9a14a", L, 3.2)
        o += tline([(px, py + 30), (cx_w, wy + 20)], 1.4, ctx["ct"]["o"], "even", op=.7)
        if shirt_patch:
            o += P(f"M {px - 60},{py + 70} l 28,-2 l 2,28 l -28,2 Z", tint("#6a5238", L, .4), stroke=ctx["ct"]["o"], sw=1.2) + seam([(px - 58, py + 72), (px - 32, py + 70), (px - 30, py + 96), (px - 56, py + 98)], light(ctx["ct"]["b"], .3), .9, "3 2", .8)
        return o
    return f


def _fd_robe(trim, belt=None):
    def f(ctx):
        L, ct = ctx["L"], ctx["ct"]
        px, py, cx_w, cx_h, wy, hem_y = ctx["px"], ctx["py"], ctx["cx_w"], ctx["cx_h"], ctx["wy"], ctx["hem_y"]
        t = tint(trim, L, .4)
        o = ""
        for s in (-1, 1):
            e = [(px + s * 30, py - 26), (_lf(px, cx_w, .5) + s * 18, py + 60), (cx_w + s * 6, wy + 40), (cx_h + s * 4, hem_y)]
            o += tline(e, 8, t, "even") + tline([(x - s * 4, y) for x, y in e], 1.6, LINE, "even", op=.8) + tline([(x + s * 4, y) for x, y in e], 1.6, LINE, "even", op=.8)
        o += tline([(ctx["T"]["left"][-1][0] - 2, hem_y - 10), (cx_h, hem_y - 8), (ctx["T"]["right"][-1][0] + 2, hem_y - 10)], 9, t, "even", op=.95)
        if belt:
            b = tint(belt, L, .4)
            o += tline([(ctx["T"]["left"][2][0] - 2, wy + 10), (cx_w, wy + 12), (ctx["T"]["right"][2][0] + 2, wy + 10)], 8, LINE, "even") + tline([(ctx["T"]["left"][2][0] - 2, wy + 10), (cx_w, wy + 12), (ctx["T"]["right"][2][0] + 2, wy + 10)], 5.4, b, "even")
        return o
    return f


def _bust_apron(col):
    def f(B, ct, L, F, sk):
        ap = cloth_tones(col, L, .3)
        bib = spline([(-52, 190), (-46, 150), (-34, 120), (34, 120), (46, 150), (52, 190), (56, 290), (-56, 290)], closed=True, corners=(0, 1, 6, 7), tension=.5)
        o = P(bib, ap["b"], stroke=LINE, sw=1.8) + clip_to(bib, crescent(bib, (6, 3), ap["s"], .9) + fold((-10, 160), (-14, 280), 2.4, ap["s"], .05, .6) + fold((14, 160), (20, 280), 2.4, ap["o"], -.05, .5)
                                                        + soft_light(bib, L, (-60, 120, 120, 170), .25, -.2, .2, .7))
        o += tline([(-30, 124), (-72, 100)], 6, ap["b"], "even") + tline([(30, 124), (72, 100)], 6, ap["b"], "even")
        o += P("M -22,224 h 44 v 36 h -44 Z", ap["s"], stroke=ap["o"], sw=1.2, op=.8) + tline([(-22, 224), (22, 224)], 1.2, ap["o"], "even", op=.8)
        return o
    return f


def _bust_suspenders(col):
    def f(B, ct, L, F, sk):
        sc = tint(col, L, .4)
        o = ""
        for s in (-1, 1):
            e = [(s * 46, 112), (s * 50, 190), (s * 54, 280)]
            o += tline(e, 17, LINE, "even") + tline(e, 14, sc, "even") + tline([(x - 3, y) for x, y in e], 1.6, light(sc, .4), "even", op=.6)
        o += tline([(-60, 120), (-104, 140)], 6, ct["h"], op=.25)
        return o
    return f


def _bust_belts(col, trim, ys=(260,)):
    def f(B, ct, L, F, sk):
        b = tint(col, L, .5)
        pts = [(-96, 120), (-40, 170), (30, 236), (66, 284)]
        o = tline(pts, 21, LINE, "even") + tline(pts, 18, b, "even") + tline([(x - 3, y - 5) for x, y in pts], 1.6, light(b, .35), "even", op=.6)
        o += seam([(x + 4, y + 5) for x, y in pts], light(b, .45), 1, "3 3", .7)
        o += R(18, 205, 22, 20, _brass(L)["b"], rx=3, stroke=LINE, sw=1.6) + R(23, 210, 12, 10, b, rx=1.6)
        return o
    return f


# ------------------------------------------------------------------ CFGS
NAVY = "#1e2538"
CFGS = {}

CFGS["student_m"] = dict(
    skin="#e8c6a0", hair="#4a3426", hair_hi="#9a7048", iris="#6a5a3a", brow="#3c2a1c", face=dict(arch="teen_m", width=1.0, jaw=.97, length=1.0),
    eye=("soft", dict(w=26, hu=11)), build="m", coat=NAVY, trim=NAVY, collar="stand", brass=True, hi="#8fa0c8", shirt_peek=True,
    hair_fn=lambda wet: hs_crop(-28, 6, 1.0, 12, wet=wet), default=dict(mouth="flat", brow="soft"), blush=.36,
    bust_extra=_bx_navy, bust_over=_over_buttons((200, 240)),
    fig=dict(hem="coat", trouser="#262d42", shoe=_shoe("shoe", "#3a2a26"), scale=1.0, arms=_arms_books, props=_props_books, deco=_fd_navy(None, True), flare=9, cuffcol=None, shs=1.3))

CFGS["student_f"] = dict(
    skin="#9a6440", hair="#2a1a16", hair_hi="#7a5040", iris="#4a3020", brow="#24160f", face=dict(arch="teen_f", width=1.02, jaw=.98, length=1.0),
    eye=("doe", dict()), build="f", coat=NAVY, trim=NAVY, collar="stand", brass=True, hi="#8fa0c8", nw=21, nbase=112,
    hair_fn=lambda wet: hs_bob(54, -30, wet), default=dict(mouth="smile", brow="soft"), blush=.4,
    bust_extra=_bx_navy,
    fig=dict(hem="skirt", trouser="#2a2230", shoe=_shoe("shoe", "#2a2024"), scale=.95, arms=_arms_clasp, props=None, deco=_fd_navy(None, True), flare=34, sw=.7, hw=.58, tilt=3, lk=1.0, shs=1.2))

CFGS["student_lantern"] = dict(
    skin="#f1d6c4", hair="#2a1618", hair_hi="#8a3a40", iris="#a8303c", brow="#241214", face=dict(arch="adult_m", width=.97, jaw=.96, length=1.02),
    eye=("sharp", dict()), build="m", coat="#17121c", trim="#9a1f2e", collar="stand", hi="#9a7aa8", brow_kind="sharp", brow_th=3.4,
    hair_fn=lambda wet: hs_crop(-34, 18, 1.2, 8, wet=wet), default=dict(mouth="smirk", brow="sharp"), blush=.24,
    bust_extra=lambda B, ct, L, F, sk: _bx_buttons()(B, ct, L, F, sk) + _sash("#8a1a28", L, [(-70, 118), (-10, 190), (60, 284)], 24, "#d8a8a0"),
    bust_over=lambda B, ct, L, bd: _lantern_pin(58, 168, 1.3, "#b8bcc8", L, -8),
    fig=dict(hem="coat", trouser="#1c1822", shoe=_shoe("boot", "#241c24", "#0c0a0e"), shoe_h=18, scale=1.04, arms=_arms_hang(6, 8), props=None, deco=_fd_navy("#9a1f2e", False, hemline="#9a1f2e"), flare=10, cuffcol="#9a1f2e"))

CFGS["student_beacon"] = dict(
    skin="#f4dcc8", hair="#d8b060", hair_hi="#fff0b0", iris="#6a8ab8", brow="#a8824a", face=dict(arch="teen_f", width=.98, jaw=.96, length=1.0),
    eye=("doe", dict()), build="f", coat="#ece6da", trim="#d2a838", collar="stand", hi="#ffffff", brass=True, nw=21,
    hair_fn=lambda wet: hs_crop(-30, -10, 1.1, 14, wet=wet, tail=True), default=dict(mouth="smile", brow="soft"), blush=.4,
    bust_extra=lambda B, ct, L, F, sk: _bx_buttons()(B, ct, L, F, sk) + tline([(-100, 140), (-150, 150)], 12, tint("#d2a838", L, .4), op=.9) + tline([(100, 140), (150, 150)], 12, tint("#d2a838", L, .4), op=.9),
    bust_over=lambda B, ct, L, bd: _over_buttons((204, 244))(B, ct, L, bd),
    fig=dict(hem="coat", trouser="#d8d0c0", shoe=_shoe("shoe", "#e6dcc8", "#9a8a68"), scale=.98, sw=.72, hw=.6, arms=_arms_hang(6, 8), props=None, deco=_fd_navy("#d2a838", True, hemline="#d2a838", belt="#d2a838"), flare=10, cuffcol="#d2a838"))

CFGS["vigil"] = dict(
    skin="#c89a70", hair="#3a2a20", hair_hi="#8a6a48", iris="#4a3a2a", brow="#2c2018", face=dict(arch="strong", width=1.0, jaw=1.02, length=1.0),
    eye=("narrow", dict()), build="strong", coat="#214a3a", trim="#214a3a", collar="stand", hi="#9ad0b0", brass=True, brow_kind="flat",
    hair_fn=lambda wet: hs_crop(-40, 0, .6, 10, wet=wet), default=dict(mouth="flat", brow="flat"), blush=.18,
    gear=lambda F, L, X: _helm(F, L), stache=_stache_of("#3a2a20", 1.0),
    bust_extra=lambda B, ct, L, F, sk: _bx_buttons()(B, ct, L, F, sk) + _bust_belts("#5a3a22", None)(B, ct, L, F, sk),
    bust_over=lambda B, ct, L, bd: _over_buttons((220, 258))(B, ct, L, bd),
    fig=dict(hem="coat", trouser="#2a3a30", shoe=_shoe("boot", "#2c2018", "#120c08"), shoe_h=22, scale=1.04, sw=.72, hw=.62, k=1.05, arms=_arms_spear, props=_props_spear,
             deco=_fd_navy(None, True, belt="#5a3a22"), flare=10, cuffcol="#5a3a22"))

CFGS["auditor"] = dict(
    skin="#cfc6c0", hair="#202228", hair_hi="#505868", iris="#3a4a6a", brow="#2a2c32", face=dict(arch="gaunt", width=.97, jaw=1.0, length=1.0),
    eye=("narrow", dict()), build="m", coat="#585c66", trim="#585c66", collar="high", hi="#a8b4c8", visor=True, no_brows=True,
    hair_fn=lambda wet: hs_none(), default=dict(mouth="flat", brow="flat"), blush=.06, gear=_auditor_gear,
    bust_extra=lambda B, ct, L, F, sk: tline([(0, 124), (0, 280)], 1.8, LINE, op=.9) + tline([(-26, 130), (-30, 280)], 1.4, ct["o"], op=.6) + tline([(26, 130), (30, 280)], 1.4, ct["o"], op=.6),
    bust_over=lambda B, ct, L, bd: "".join(_plain_button(x, y, "#1c1e24", L, 4.2) for x in (-16, 16) for y in (190, 232)) + glow_dot(70, 160, 4.2, "#58b4ff"),
    fig=dict(hem="long", trouser="#34363e", shoe=_shoe("boot", "#1a1a20", "#08080a"), shoe_h=18, scale=1.06, sw=.72, hw=.58, k=1.04, arms=_arms_hang(6, 6), props=None,
             deco=_fd_navy(None, False, belt="#1c1e24"), flare=14, cuffcol="#2a2c34"))

CFGS["citizen_m"] = dict(
    skin="#d9a676", hair="#5a4028", hair_hi="#a8804a", iris="#5a4a2a", brow="#4a3420", face=dict(arch="adult_m", width=1.03, jaw=1.0, length=.98),
    eye=("round", dict()), build="m", coat="#7a5c3e", trim="#7a5c3e", collar="v", hi="#d8b890", shirt="#e0d2b2", brow_kind="soft",
    hair_fn=lambda wet: hs_crop(-26, -4, .8, 14, wet=wet), default=dict(mouth="flat", brow="soft"), blush=.3, gear=lambda F, L, X: _cap_flat(F, L, "#5a4a3c"),
    skin_extra=lambda F, sk, L: P(f"M -34,{F['mouth'] + 6} Q 0,{F['mouth'] + 34} 34,{F['mouth'] + 6} Q 20,{F['mouth'] + 40} 0,{F['mouth'] + 40} Q -20,{F['mouth'] + 40} -34,{F['mouth'] + 6} Z", "#3a2a1c", op=.14),
    bust_extra=_bust_suspenders("#3a2a1e"),
    fig=dict(hem="tunic", trouser="#4a4036", shoe=_shoe("boot", "#4a3222", "#1a1008"), shoe_h=14, scale=1.0, sw=.78, hw=.6, arms=_arms_hang(6, 10, 1.0, 1.0, "fist", "relaxed"), props=None,
             deco=_fd_suspenders("#3a2a1e"), flare=8))

CFGS["citizen_f"] = dict(
    skin="#7a4e34", hair="#2a1a14", hair_hi="#7a5038", iris="#3a2418", brow="#241610", face=dict(arch="adult_f", width=1.04, jaw=1.0, length=.98),
    eye=("soft", dict(w=26)), build="f", coat="#8a6046", trim="#e8dcc0", collar="round", hi="#e8c8a0", nw=21,
    hair_fn=lambda wet: hs_bob(34, -30, wet), default=dict(mouth="smile", brow="soft"), blush=.3, gear=lambda F, L, X: _kerchief(F, L, "#b8a888"),
    bust_extra=_bust_apron("#e2d8c0"),
    fig=dict(hem="skirt", trouser="#5a4034", shoe=_shoe("shoe", "#3a2a22", "#140c08"), scale=.95, sw=.72, hw=.62, arms=_arms_basket, props=_props_basket,
             deco=_fd_apron("#e2d8c0"), flare=30, tilt=3, shs=1.2))

CFGS["elder"] = dict(
    skin="#e2c4a8", hair="#c8c4c4", hair_hi="#ffffff", iris="#6a7a8a", brow="#a8a4a4", face=dict(arch="adult_f", width=.98, jaw=.92, length=1.0),
    eye=("sleepy", dict(w=25, hu=8.4, hl=5.4, bags=.6)), build="f", coat="#6a6a58", trim="#7a6a5a", collar="shawl", hi="#c8c8a8", wrinkles=1, nw=20, shirt="#d8d0c0",
    hair_fn=lambda wet: hs_bun(wet), default=dict(mouth="smile", brow="soft"), blush=.28, glasses=None, brow_th=2.6,
    bust_extra=lambda B, ct, L, F, sk: "",
    fig=dict(hem="robe", trouser="#4a463c", shoe=_shoe("shoe", "#2a2020", "#100c0c"), scale=.9, heads=7.2, sw=.66, hw=.58, tilt=3, arms=_arms_cane, props=_props_cane,
             deco=_fd_robe("#8a7a60"), flare=22, shs=1.2))

CFGS["child"] = dict(
    skin="#b88058", hair="#3a2418", hair_hi="#8a5a38", iris="#4a3020", brow="#2c1a10", face=dict(arch="child", width=1.0, jaw=.98, length=1.0),
    eye=("big", dict()), build="child", coat="#8a7650", trim="#a89468", collar="round", hi="#d8c898", nw=18, nbase=110, ear=1.0, blush=.46, freckles=0,
    hair_fn=lambda wet: hs_mop(wet), default=dict(mouth="smile", brow="soft"),
    bust_extra=lambda B, ct, L, F, sk: P("M 20,190 l 40,-4 l 4,36 l -40,4 Z", tint("#6a7a8a", L, .4), stroke=ct["o"], sw=1.4) + seam([(22, 192), (60, 188), (63, 220), (25, 224)], light(ct["b"], .35), 1, "3 2", .8) + _bust_suspenders("#5a3a22")(B, ct, L, F, sk),
    fig=dict(hem="tunic", trouser="#5a4a3a", shoe=_shoe("boot", "#4a3222", "#1a1008"), shoe_h=8, scale=.66, heads=6.5, sw=.7, hw=.58, tilt=1.0, arms=_arms_hang(4, 6, 1.0, 1.0, "fist", "relaxed"), props=None,
             deco=lambda ctx: _fd_suspenders("#5a3a22")(ctx), flare=8, shs=1.15, sk=1.0, hs=.9, k=.95))

CFGS["instructor"] = dict(
    skin="#efd2bc", hair="#d8d4d0", hair_hi="#ffffff", iris="#5a6a4a", brow="#d0ccc8", face=dict(arch="adult_m", width=1.0, jaw=.98, length=1.0),
    eye=("tired", dict(w=26, bags=.4)), build="slim_m", coat="#8a8478", trim="#5a3c24", collar="v", hi="#e8e0d0", shirt="#e8e0cc", wrinkles=2, brow_th=3.8, brow_kind="flat",
    hair_fn=lambda wet: hs_wisps(), default=dict(mouth="flat", brow="flat"), blush=.22, glasses="#b08a3a", stache=_stache_of("#d8d4d0", .9, 2),
    bust_extra=lambda B, ct, L, F, sk: "",
    fig=dict(hem="robe", trouser="#4a4034", shoe=_shoe("shoe", "#3a2a22", "#140c08"), scale=.95, heads=7.3, sw=.74, hw=.6, tilt=3, arms=_arms_pointer, props=None,
             deco=_fd_robe("#5a3c24", "#5a3c24"), flare=20, cuffcol="#5a3c24"))

# the apron / trim of the citizens and student_f ribbon use lit-aware colours; fix up the student_f over-layer to be lit-aware
CFGS["student_f"]["bust_over"] = lambda B, ct, L, bd: (_over_buttons((210, 250))(B, ct, L, bd)
                                                       + P("M -16,104 Q 0,98 16,104 L 24,130 Q 0,122 -24,130 Z", tint("#9a2f3a", L, .4), stroke=LINE, sw=1.4)
                                                       + C(0, 110, 5, tint("#b8404a", L, .4), stroke=LINE, sw=1.2))


# ------------------------------------------------------------------ public API
@svg_scope
def head(variant="student_m", expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0). body=True draws the bust to y=270."""
    return build_head(CFGS[variant or "student_m"], variant, expr, lit, body, part)


@svg_scope
def figure(variant="student_m", expr=None, lit=None, rim="#9a7bff"):
    """Full figure, soles at y=965. Returns (svg, scale)."""
    return build_figure(CFGS[variant or "student_m"], expr, lit, rim)
