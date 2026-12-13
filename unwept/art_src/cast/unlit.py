"""The Unlit of Stillwater (Arc 3, Ch 21+): Kit, Moth and Brannoch, Snuffed Nulls who survived in the ruins.
Also holds `Person`, the compact supporting-cast engine that vesk.py, imogen.py and halloran.py reuse (a config dict
plus hooks, in the structure of otto.py: face layers, features, hair layers, bust, contrapposto figure).

VARIANTS = ["kit", "moth", "brannoch"]
kit       17, choppy short dark hair, scar on the chin, patched grey exile tunic, scavenged green Vigil scarf, slingshot.
moth      6, wild dark hair, enormous dark eyes, ragged dress (and a mud mask on request: expr {"mask": True}).
brannoch  30s, huge bearded man, violet veins on the neck, patched leather apron; laughs and cries at once.
"""
import math, random
from art import *
from cast.kit import *

READY = True
VARIANTS = ["kit", "moth", "brannoch"]

VEIN = "#9a6aff"


# ------------------------------------------------------------------ shared helpers (also imported by the other supporting modules)
def soft(cx, cy, rx, ry, col, op):
    gid = uid("sg")
    return f"<defs>{rad(gid, [(0, col, op), (.55, col, op * .55), (1, col, 0)])}</defs>" + E(cx, cy, rx, ry, f"url(#{gid})")


def cl(root, tip, w, bow=0.0, curl=0.0, wet=False, **kw):
    """Clump with `bow` > 0 bulging away from the face centre."""
    sgn = 1 if tip[0] < root[0] else -1
    if abs(tip[0] - root[0]) < 4:
        sgn = 1 if root[0] <= 0 else -1
    return clump(root, tip, w, bend=bow * sgn, curl=curl * sgn, wet=wet, **kw)


def lf(a, b, t):
    return a + (b - a) * t


def ang(a, b):
    return -math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))


def set_in(T, side, content):
    pts = T["right"] if side > 0 else T["left"]
    A, D = pts[2], pts[3]
    k = (D[1] - A[1]) / (D[0] - A[0]) if abs(D[0] - A[0]) > 1e-3 else 0
    ya = min(A[1] + k * (-1000 - A[0]), A[1] + 60)
    yb = min(A[1] + k * (1000 - A[0]), A[1] + 60)
    return clip_to(f"M -1000,{ya:.1f} L 1000,{yb:.1f} L 1000,2400 L -1000,2400 Z", content)


def across(S, u, wo, wi, side):
    a, n = S["axis"](u), vperp(S["tangent"](u))
    return vadd(a, vmul(n, -side * wo)), vadd(a, vmul(n, side * wi))


def bust_fade(bd):
    gid = uid("bf")
    return clip_to(bd, f"<defs>{lin(gid, [(0, '#05030a', 0), (1, '#05030a', .4)])}</defs>" + R(-200, 180, 400, 100, f"url(#{gid})"))


def patch_shape(x, y, w, h, col, L, rot=0, seed=1, stitch=True):
    """A sewn-on cloth patch (local, centred at x,y), slightly crooked."""
    t = cloth_tones(col, L, .15)
    rnd = random.Random(seed)
    j = lambda: rnd.uniform(-1.6, 1.6)
    d = f"M {-w / 2 + j():.1f},{-h / 2 + j():.1f} L {w / 2 + j():.1f},{-h / 2 + j():.1f} L {w / 2 + j():.1f},{h / 2 + j():.1f} L {-w / 2 + j():.1f},{h / 2 + j():.1f} Z"
    g = P(d, t["b"], stroke=LINE, sw=1.1) + clip_to(d, crescent(d, (4, 3), t["s"], .8))
    if stitch:
        g += P(f"M {-w / 2 + 3:.1f},{-h / 2 + 3:.1f} H {w / 2 - 3:.1f} V {h / 2 - 3:.1f} H {-w / 2 + 3:.1f} Z", stroke=t["o"], sw=.8, op=.8, extra='stroke-dasharray="2.4 2"')
    return G(g, x, y, 1, rot=rot)


def vein_marks(pts_list, L, w=2.2):
    """Glowing violet vein lines (list of point lists), drawn as tapered lines with a soft glow beneath."""
    o = []
    for pts in pts_list:
        o.append(tline(pts, w * 2.4, VEIN, "lens", op=.22))
        o.append(tline(pts, w, VEIN, "lens", op=.9))
        o.append(tline(pts, w * .4, "#e6d4ff", "lens", op=.8))
    return "".join(o)


# ------------------------------------------------------------------ the engine
class Person:
    """Config-driven supporting character.  Required cfg keys: skin, iris, face (dict for face_shape), eye (preset,
    overrides), hair (callable wet -> hair dict), hair_col, hair_hi, brow col, cloth colour, build, heads,
    scale.  Optional hooks are documented where used."""

    def __init__(self, C):
        self.C = C

    # ---- tones
    def cloth(self, L, base=None):
        t = cloth_tones(base or self.C["cloth"], L, self.C.get("sheen", .12))
        t["h"] = mix(t["b"], self.C.get("cloth_hi", "#a8a0b8"), .22)
        return t

    # ---- hair
    def hair_back(self, Hh, hr, L, occl=()):
        back = mix(hr["s"], hr["o"], .55)
        ds = [Hh["dome"]] + [c.d for c in Hh["nape"]] + [c.d for c in Hh.get("backs", [])]
        o = [outline(ds, 1.5), P(Hh["dome"], back)]
        if Hh.get("backs"):
            o.append(hair_layer(Hh["backs"], mix(hr["b"], hr["s"], .6), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1)))
        o.append(hair_layer(Hh["nape"], mix(hr["b"], hr["s"], .75), 1.0, 0, shadow=back, edge=(3, 4), span=(.35, 1)))
        o.append(rim_light(ds, L, occl=occl, op=.8, half=10))
        return "".join(o)

    def hair_front(self, Hh, hr, L, X, occl=()):
        pieces = Hh["tufts"] + Hh["side"] + Hh["bangs"]
        allc = pieces + Hh["loose"]
        mass = [Hh["front"]] + [c.d for c in pieces]
        ln = mix(LINE, hr["o"], .3)
        o = [outline([Hh["front"]] + [c.d for c in allc], 1.2), P(Hh["front"], hr["b"])]
        for grp, edge, span, lw in ((Hh["tufts"], (3, 4.5), (.4, 1), 1.0), (Hh["side"], (3.5, 4.5), (.2, 1), 1.1), (Hh["bangs"], (3, 3.5), (.3, 1), 1.0)):
            if grp:
                o.append(hair_layer(grp, hr["b"], lw, 0, shadow=hr["s"], edge=edge, span=span, line=ln))
        if Hh["loose"]:
            o.append(hair_layer(Hh["loose"], hr["b"], .8, 0, span=(.1, 1)))
        gid = uid("hg")
        shade = (f"<defs>{lin(gid, [(0, hr['h'], .35), (.3, hr['h'], 0), (.62, hr['o'], 0), (1, hr['o'], .5)])}</defs>" + R(-90, -150, 180, 220, f"url(#{gid})"))
        rg = Hh.get("ring", (0, -40, 56, 54, 204, 336))
        ring = angel_ring(rg[0], rg[1], rg[2], rg[3], rg[4], rg[5], 15, 13, 3.4, mix(hr["b"], hr["ring"], .6), flow=Hh["flow"], seed=7, op=.5, jag=.6)
        o.append(clip_to(mass, shade + ring))
        for c in Hh["side"] + Hh["bangs"]:
            o.append(clump_strands(c, hr["strand"], (-.25,), .8, (.3, .85)))
        if X.get("wet"):
            o.append(wet_streaks(Hh["bangs"] + Hh["side"], light(hr["h"], .45), seed=5, op=.8))
            o.append(wet_tips(Hh["bangs"] + Hh["side"], seed=3))
        o.append(rim_light([Hh["front"]] + [c.d for c in allc], L, occl=occl, op=.9, half=6))
        return "".join(o)

    # ---- face
    def face_layers(self, F, sk, L, X, Hh):
        C = self.C
        fd = F["d"]
        o = [P(fd, sk["b"])]
        inner = [soft_light(fd, L, (-60, -80, 120, 160), .35, .32, .3, .65), crescent(fd, (9, 2), sk["s"], .8)]
        for s in (-1, 1):
            inner.append(soft(s * (F["ix"] + 18), F["eye_y"] - 14, 18, 7, sk["s"], .3 if s < 0 else .45))
        inner.append(clip_to(f"M -80,-140 H 80 V {F['eye_y'] - 12} H -80 Z", hair_cast([c.d for c in Hh["bangs"] + Hh["side"]], fd, sk["o"], (2.5, 6), .5)))
        bl = C.get("blush", "#ff7a80")
        for s in (-1, 1):
            inner.append(soft(s * (F["ix"] + 22), F["eye_y"] + 24, 16, 11, bl, C.get("blush_k", .34)))
        inner.append(soft(1, F["nose"] + 1, 7, 4.5, bl, .3))
        if C.get("face_deco"):
            inner.append(C["face_deco"](F, sk, L, X))
        if X.get("blush"):
            inner.append(blush(F, sk, 1.1, 4))
        if X.get("wet"):
            inner.append(wet_skin(F, sk))
        o.append(clip_to(fd, "".join(inner)))
        return "".join(o)

    def features(self, F, sk, L, X, Pm):
        C = self.C
        o = [eye_pair(F, Pm, X, sk, L, C["iris"]), nose(F, sk, L, C.get("nose", .85), bridge=False)]
        o.append(mouth(X["mouth"], F, sk, L, C.get("mouth_w", 1.0)))
        if X.get("sludge"):
            cx, cy = mouth_corner(X["mouth"], F, 1.0, 1)
            o.append(sludge(cx - 1, cy + 1, 26, side=1))
        return "".join(o)

    def brows(self, F, X, Pm, L, over):
        C = self.C
        col = tint(C["brow"], L, .4)
        sh = brow_pair(F, Pm, X["brow"] or C.get("brow_kind", "soft"), col, C.get("brow_th", 3.2), C.get("brow_len", .96), C.get("brow_gap", 8.4))
        return f'<g opacity=".5">{sh}</g>' if over else sh

    def expr(self, expr):
        C = self.C
        given = expr or {}
        d = dict(C.get("expr", {}))
        X = norm_expr(expr, **d)
        if given.get("brow") is None and ("brow" in given or any(given.get(k) for k in ("tears", "welling", "sweat"))):
            X["brow"] = "worried" if (given.get("tears") or given.get("welling") or given.get("sweat")) else C.get("brow_kind", "soft")
        X["_given"] = given
        return X

    # ---- bust
    def bust(self, F, sk, L, X, nsvg, nd):
        C = self.C
        B = bust_base(F, sk, L, C["build"], skin=False, neck_svg=nsvg, neck_d=nd)
        bd = B["body_d"]
        ct = self.cloth(L)
        o = [outline(bd, 1.3), P(bd, ct["b"])]
        sh = [crescent(bd, (22, 6), ct["s"], .95), soft_light(bd, L, (-180, 90, 360, 200), .07, .3, .05, .7)]
        ax = B["arm_x"]
        sh.append(tline([(ax + 8, 150), (ax - 2, 206), (ax - 4, 278)], 1.5, LINE, op=.9))
        sh.append(fold_fan((ax - 3, 174), 122, 3, 32, 26, ct["s"], 2.4, seed=4, op=.6))
        sh.append(tline([(-96, 140), (-120, 190)], 6, ct["h"], op=.3))
        if C.get("bust_deco"):
            sh.append(C["bust_deco"](B, ct, L, sk))
        o.append(clip_to(bd, "".join(sh)))
        if C.get("bust_over"):
            o.append(C["bust_over"](B, ct, L, sk))
        o.append(rim_light([bd], L, op=.9, half=0))
        o.append(bust_fade(bd))
        return "".join(o)

    # ---- head parts shared by bust and figure
    def head_parts(self, X, L, body=True):
        C = self.C
        sk = skin_tones(C["skin"], L)
        hr = hair_tones(C["hair_col"], L, C["hair_hi"], X.get("wet"))
        F = face_shape(**C["face"])
        Pm = eye_params(C["eye"][0], **C["eye"][1])
        if C.get("eye_fn"):
            Pm = C["eye_fn"](Pm, X)
        Hh = C["hair"](X.get("wet"))
        nsvg, nd = neck(F, sk, L, *C.get("neck", (25, 24, 118)), scm=C.get("scm", 5))
        ears = [ear(s_, F, sk, L, C.get("ear", 1.0)) for s_ in (-1, 1)]
        ear_ds = [e[1] for e in ears]
        out = dict(back=self.hair_back(Hh, hr, L, occl=[F["d"], nd] + ear_ds))
        nb = C["collar_back"](F, sk, L, self.cloth(L)) if C.get("collar_back") else ""
        nf = C["collar_front"](F, sk, L, self.cloth(L), nd) if C.get("collar_front") else ""
        out.update(nback=nb, neck=clip_to("M -200,-200 H 200 V 114 H -200 Z", nsvg), nfront=nf)
        out["torso"] = self.bust(F, sk, L, X, nsvg, nd) if body else ""
        o = [e[0] for e in ears]
        o.append(rim_light(ear_ds, L, occl=[F["d"]], op=.85, half=0))
        o.append(self.face_layers(F, sk, L, X, Hh))
        o.append(rim_light(F["d"], L, occl=ear_ds + [nd], op=.95, half=4))
        o.append(P(F["d"], stroke=LINE, sw=2.2))
        if C.get("face_pre"):
            o.append(C["face_pre"](F, sk, hr, L, X))
        o.append(self.features(F, sk, L, X, Pm))
        if C.get("face_over"):
            o.append(C["face_over"](F, sk, L, X))
        o.append(self.brows(F, X, Pm, L, False))
        o.append(self.hair_front(Hh, hr, L, X, occl=[F["d"], Hh["dome"], nd] + ear_ds))
        o.append(self.brows(F, X, Pm, L, True))
        if C.get("head_over"):
            o.append(C["head_over"](F, sk, hr, L, X))
        if X.get("tears"):
            o.append(tears(F, Pm, -1, sk) + tears(F, Pm, 1, sk, .85))
        if X.get("sweat"):
            o.append(sweat(-46, -20, .9))
        out["face"] = "".join(o)
        out.update(F=F, sk=sk, hr=hr, nd=nd)
        return out

    def head(self, variant=None, expr=None, lit=None, body=True, part="all"):
        X = self.expr(expr)
        L = norm_lit(lit)
        H = self.head_parts(X, L, body)
        if part == "back":
            return H["back"]
        front = (H["nback"] + H["torso"] + H["neck"] + H["nfront"] if body else "") + H["face"]
        return front if part == "front" else H["back"] + front

    # ---- figure
    def figure(self, variant=None, expr=None, lit=None, rim="#9a7bff"):
        C = self.C
        X = self.expr(expr)
        L = norm_lit(lit, rim)
        H0 = contrapposto(heads=C["heads"])["H"]
        J = contrapposto(heads=C["heads"], weight=C.get("weight", -1), tilt=C.get("tilt", 4.0), sw=H0 * C.get("sw", .76), hw=H0 * C.get("hw", .58))
        Hp = self.head_parts(X, L, body=False)
        k = C.get("head_k", 1.0)
        hy = J["head"][1] if k == 1 else J["chin"][1] - 72 * J["hs"] * k
        hf = lambda s: G(s, J["head"][0], hy, J["hs"] * k)
        o = [hf(Hp["back"]), hf(Hp["nback"])]
        o.append(self.fig_body(J, X, L, Hp["sk"]))
        o += [hf(Hp["neck"]), hf(Hp["nfront"]), hf(Hp["face"])]
        if C.get("fig_over"):
            o.append(C["fig_over"](J, L, Hp["sk"], X))
        return "".join(o), C["scale"]

    def fig_body(self, J, X, L, sk):
        C = self.C
        H = J["H"]
        ct = self.cloth(L)
        tr = cloth_tones(C.get("trouser", "#2a2630"), L, .12)
        px, py = J["pit"]
        shL, shR = J["sh"][-1], J["sh"][1]
        cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
        cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
        wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
        o = []
        if C.get("fig_under"):
            o.append(C["fig_under"](J, L, sk))
        long_ = C.get("long")        # dress / robe to this many H below the crotch (None = trousers)
        hem_y = (965 - H * long_) if long_ else J["crotch"][1] + H * C.get("coat_len", .5)
        # --- legs and shoes
        legs = []
        for side in (-1, 1):
            if not long_:
                TL = trouser_leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=C.get("leg_k", 1.1), ease=C.get("leg_ease", 5), hem=C.get("hem", 19), flare=0)
                legs.append(TL["d"])
                kn = J["knee"][side]
                det = [crescent(TL["d"], (9, 0), tr["s"], .9), tline([vadd(TL["axis"](.2), (-side * 5, 0)), vadd(TL["axis"](.9), (-side * 4, 0))], 5, tr["h"], "lens", op=.35),
                       fold(vadd(kn, (-12, -20)), vadd(kn, (11, -2)), 2.4, tr["o"], .12, .8), fold(vadd(kn, (10, -10)), vadd(kn, (-8, 14)), 2.0, tr["s"], -.1, .6),
                       zfolds(TL["axis"](1.6), TL["axis"](1.9), 2, 12, tr["o"], 2.2, seed=4 + side, op=.7)]
                if C.get("leg_deco"):
                    det.append(C["leg_deco"](TL, J, side, L, tr))
                o.append(P(TL["d"], tr["b"], stroke=LINE, sw=2) + clip_to(TL["d"], "".join(det)))
            if long_ and C.get("bare_legs"):
                Lg = leg(J["hip"][side], J["knee"][side], J["ankle"][side], side, k=C["bare_legs"])
                o.append(P(Lg["d"], sk["b"], stroke=LINE, sw=1.8) + clip_to(Lg["d"], crescent(Lg["d"], (8, 0), sk["s"], .9)))
            gy = 965 + (H * .025 if side != J["weight"] else 0)
            o.append(shoe(J["ankle"][side][0] + side * 3, gy - 36 * C.get("shoe_s", 1.3), side, C.get("shoe_kind", "boot"), C.get("shoe", "#2a1c18"), C.get("shoe_s", 1.3), L, sole="#17110f"))
        if legs:
            o.append(rim_light(legs, L, op=.9, up=.15, half=J["hip"][1][0]))
        # --- torso / dress
        T = torso_shape(J, ease=C.get("ease", 7), k=C.get("chest_k", 1.1), waist_k=C.get("waist_k", 1.18), hem_y=hem_y, hem_flare=C.get("flare", 9))
        body = [P(T["d"], ct["b"]), crescent(T["d"], (22, 4), ct["s"], .9), soft_light(T["d"], L, (-150, 190, 300, 300), .06, .25, .1, .6)]
        body.append(fold((px - 40, py + 70), (cx_w - 38, wy - 20), 2.6, ct["s"], .08, .7) + fold((px + 44, py + 66), (cx_w + 40, wy - 18), 2.6, ct["o"], -.08, .6))
        if long_:
            for dx in (-62, -26, 18, 56):
                body.append(fold((cx_h + dx * .4, wy + 70), (cx_h + dx * 1.5, hem_y - 4), 3.4, ct["s"] if dx < 0 else ct["o"], .06, .55))
        else:
            body.append(fold((cx_h - 36, wy + 70), (cx_h - 50, hem_y - 6), 3.0, ct["s"], .05, .7) + fold((cx_h + 38, wy + 70), (cx_h + 50, hem_y - 6), 3.0, ct["o"], -.05, .6))
        if C.get("torso_deco"):
            body.append(C["torso_deco"](J, T, L, ct, hem_y))
        o.append(outline(T["d"], 1.3) + P(T["d"], ct["b"]) + clip_to(T["d"], "".join(body)) + P(T["d"], stroke=LINE, sw=2.1))
        if C.get("torso_over"):
            o.append(C["torso_over"](J, T, L, ct, hem_y, sk))
        # --- arms
        A = C["arms"](J)
        sc = C.get("sleeve", C["cloth"])
        st = self.cloth(L, sc)
        hs_ = C.get("hand_s", .96)
        SL = {-1: sleeve(shL, A["elL"], A["wrL"], -1, k=C.get("arm_k", 1.0), ease=C.get("sleeve_ease", 3.2), cuff=C.get("cuff", 13.5), end=C.get("sleeve_end", 2.0)),
              1: sleeve(shR, A["elR"], A["wrR"], 1, k=C.get("arm_k", 1.0), ease=C.get("sleeve_ease", 3.2), cuff=C.get("cuff", 13.5), end=C.get("sleeve_end", 2.0))}
        for side in (-1, 1):
            S = SL[side]
            el = A["elL"] if side < 0 else A["elR"]
            sh_ = shL if side < 0 else shR
            wr = A["wrL"] if side < 0 else A["wrR"]
            if C.get("sleeve_end", 2.0) < 2.0:      # bare forearm under a short sleeve
                Ab = arm(sh_, el, wr, side, k=C.get("arm_k", 1.0) * C.get("bare_k", 1.0))
                o.append(set_in(T, side, P(Ab["d"], sk["b"], stroke=LINE, sw=1.8) + clip_to(Ab["d"], crescent(Ab["d"], (8, 2), sk["s"], .9))))
            lay = [P(S["d"], st["b"], stroke=LINE, sw=2.0),
                   clip_to(S["d"], crescent(S["d"], (8, 2), st["s"], .92) + tline([S["axis"](.15), S["axis"](.9), S["axis"](1.3)], 5, st["h"], "lens", op=.35)
                           + fold_fan(vadd(el, (-side * 6, -5)), -90 + side * 55 if side > 0 else -145, 3, 22, 34, st["o"], 2.0, seed=40 + side, op=.6)
                           + fold(S["axis"](1.15), S["axis"](1.5), 2.0, st["s"], .1, .7))]
            if C.get("sleeve_deco"):
                lay.append(clip_to(S["d"], C["sleeve_deco"](S, side, L, st)))
            if side > 0:
                lay.append(rim_light([S["d"]], L, op=.9, up=.15, half=px))
            o.append(set_in(T, side, "".join(lay)))
        for side, key in ((-1, "L"), (1, "R")):
            el, wr = A["el" + key], A["wr" + key]
            pre = C["hand_under"](side, wr, el, J, L) if C.get("hand_under") else ""
            o.append(hand(wr[0], wr[1], A["pose" + key], side, hs_, ang(el, wr) + A.get("rot" + key, 0), C["skin_hand"] if C.get("skin_hand") else C["skin"], sk=sk, L=L, glove=C.get("glove", False), prop_under=pre))
        return "".join(o)


# ------------------------------------------------------------------ hair helpers
def _dome(cx, cy, rx, ry, a0=190, a1=-10, n=12, amp=.05, seed=1, bottom=((56, 4), (30, 16), (0, 12), (-30, 16), (-56, 4))):
    rnd = random.Random(seed)
    pts = []
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n)
        r = 1 + amp * (1 if k % 2 == 0 else -.6) * rnd.uniform(.8, 1.2)
        pts.append((cx + math.cos(a) * rx * r, cy - math.sin(a) * ry * r))
    return spline(pts + list(bottom), closed=True)


def _spikes(rootpts, tips, w, bow=.15, curl=0.0, belly=.45):
    return [cl(r, t, w, bow, curl, belly=belly) for r, t in zip(rootpts, tips)]


# ------------------------------------------------------------------ KIT
def _kit_hair(wet=False):
    W = wet
    H = {}
    H["dome"] = _dome(0, -36, 66, 70, seed=2)
    H["nape"] = [cl((-50, -4), (-60, 18), 22, .1, .2, wet=W, belly=.5), cl((50, -4), (60, 18), 22, .1, .2, wet=W, belly=.5)]
    H["front"] = _dome(0, -44, 62, 60, 186, -6, 14, .05, 5, bottom=((60, -22), (46, -44), (22, -55), (0, -49), (-22, -55), (-46, -44), (-60, -22)))
    H["tufts"] = [cl((-44, -78), (-68, -76), 24, .2, .3, wet=W, belly=.5), cl((46, -80), (70, -74), 24, .2, .3, wet=W, belly=.5),
                  cl((-14, -96), (-30, -114), 24, .2, .2, wet=W, belly=.5), cl((18, -96), (36, -112), 24, .2, -.2, wet=W, belly=.5)]
    H["side"] = [cl((-54, -52), (-68, 4), 24, .1, .3, wet=W, belly=.5), cl((54, -52), (68, 2), 24, .1, .3, wet=W, belly=.5),
                 cl((-52, -50), (-56, 20), 15, .1, -.2, wet=W, belly=.5)]
    H["bangs"] = [cl((-34, -60), (-52, -22), 22, .12, .3, wet=W, belly=.55), cl((-18, -64), (-28, -16), 18, .05, .4, wet=W, belly=.5),
                  cl((-2, -64), (6, -28), 17, -.05, .3, wet=W, belly=.5), cl((14, -64), (32, -20), 20, .05, -.4, wet=W, belly=.5),
                  cl((34, -58), (52, -26), 22, .1, -.3, wet=W, belly=.5)]
    H["loose"] = [cl((-26, -46), (-30, -20), 4.2, .1, .8, wet=W), cl((40, -50), (50, -30), 4.0, .1, -.7, wet=W)]
    H["flow"] = (2, -96)
    return H


def _kit_face(F, sk, L, X):
    """Scar across the chin (viewer-right of centre), a nick through the viewer-left brow, freckles."""
    sc = mix("#b86a6a", sk["b"], .35)
    cy = F["chin_y"]
    return (tline([(12, cy - 16), (20, cy - 7), (26, cy + 1)], 3.0, sc, "lens", op=.95) + tline([(15, cy - 12), (21, cy - 11)], 1.0, sc, "even", op=.7)
            + tline([(18, cy - 13), (24, cy - 8)], 1.0, sc, "even", op=.7) + freckles(F, 11))


def _kit_head_over(F, sk, hr, L, X):
    """Brow nick, a tiny braid with a green bead behind the ear."""
    ey = F["eye_y"]
    return (tline([(-F["ix"] - 6, ey - 15), (-F["ix"] - 2, ey - 9)], 1.6, sk["b"], "even") + P(f"M -54,-20 L -57,12", stroke=LINE, sw=0.01, op=0)
            + C(-57, 12, 3.2, "#6fcf8a", stroke=LINE, sw=1.0) + C(-58, 11, 1, "#e8ffe8", op=.8))


def _scarf_tones(L):
    return cloth_tones("#3f7a50", L, .2)


def _kit_collar_front(F, sk, L, ct, nd=None):
    sc = _scarf_tones(L)
    o = []
    wrap = spline([(-38, 70), (-20, 82), (0, 88), (20, 82), (38, 70), (46, 88), (34, 108), (0, 116), (-34, 108), (-46, 88)], closed=True, corners=(0, 4))
    o.append(P(wrap, sc["b"], stroke=LINE, sw=1.8))
    o.append(clip_to(wrap, crescent(wrap, (6, 3), sc["s"], .9) + tline([(-34, 90), (0, 102), (34, 90)], 3, sc["o"], "even", op=.5) + tline([(-30, 82), (0, 94), (30, 82)], 2, sc["h"], "lens", op=.5)))
    tail = spline([(8, 98), (30, 104), (44, 160), (52, 232), (60, 292), (26, 296), (22, 230), (10, 168)], closed=True, corners=(3, 4, 5))
    o.append(P(tail, sc["b"], stroke=LINE, sw=1.8) + clip_to(tail, crescent(tail, (-6, 3), sc["s"], .9) + tline([(26, 120), (36, 200), (40, 280)], 3, sc["o"], "even", op=.5)
                                                          + P("M 20,250 H 62 M 24,266 H 60", stroke="#c8b06a", sw=2, op=.7)))
    o.append(rim_light([wrap], L, op=.7, half=0))
    return "".join(o)


def _kit_bust_deco(B, ct, L, sk):
    o = [patch_shape(-70, 150, 44, 38, "#6a5a48", L, -6, 1), patch_shape(88, 210, 38, 30, "#5a6a58", L, 8, 2)]
    o.append(P("M -26,96 Q -30,150 -20,200", stroke=ct["o"], sw=1.6, op=.6) + P("M 6,110 L 2,170 M -2,176 H 14", stroke=ct["o"], sw=1.2, op=.6))
    o.append(tline([(-60, 100), (-80, 140), (-84, 190)], 3, ct["o"], "lens", op=.45))
    return "".join(o)


def _slingshot(L, s=1.0):
    wd = cloth_tones("#7a5030", L, .2)
    lt = cloth_tones("#5a3a22", L, .1)
    fork = "M -4,0 L -4,-44 L -16,-78 L -9,-82 L 0,-58 L 9,-82 L 16,-78 L 4,-44 L 4,0 Z"
    g = (P(fork, wd["b"], stroke=LINE, sw=1.8) + clip_to(fork, crescent(fork, (4, 2), wd["s"], .85) + tline([(-1, -4), (-1, -44), (-9, -76)], 1.2, wd["h"], "even", op=.7))
         + tline([(-13, -79), (0, -50), (13, -79)], 3.4, LINE, "even", op=.0) + P("M -13,-80 Q 0,-34 13,-80", stroke=LINE, sw=3.4) + P("M -13,-80 Q 0,-34 13,-80", stroke="#b08a5a", sw=1.8)
         + P("M -5,-34 L 5,-32 L 5,-24 L -5,-26 Z", lt["b"], stroke=LINE, sw=1.0))
    return G(g, 0, 0, s)


def _kit_arms(J):
    shL, shR = J["sh"][-1], J["sh"][1]
    H = J["H"]
    wrL = (shL[0] - H * .12, shL[1] + H * 2.3)
    pel = J["pelvis"][1]
    wrR = (pel[0] - 8, pel[1] - H * .1)      # hand on the hip, elbow out
    return dict(elL=arm_joints(J, -1, wrL), wrL=wrL, poseL="hold", elR=arm_joints(J, 1, wrR, bend=-1), wrR=wrR, poseR="fist", rotR=-10)


def _kit_torso_deco(J, T, L, ct, hem_y):
    px, py = J["pit"]
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    o = [patch_shape(px - 52, py + 100, 46, 40, "#6a5a48", L, -6, 1), patch_shape(cx_w + 40, wy + 20, 42, 34, "#566a58", L, 7, 2),
         patch_shape(cx_w - 20, hem_y - 40, 34, 28, "#7a6a58", L, -4, 3)]
    o.append(tline([(cx_w - 4, py + 10), (cx_w - 2, py + 70)], 3, ct["o"], "even", op=.7))
    # rope belt with knot
    o.append(tline([(J["waist"][-1][0] - 4, wy + 2), (cx_w, wy + 8), (J["waist"][1][0] + 4, wy + 2)], 6, LINE, "even") + tline([(J["waist"][-1][0] - 4, wy + 2), (cx_w, wy + 8), (J["waist"][1][0] + 4, wy + 2)], 4, "#8a6a42", "even"))
    return "".join(o)


def _kit_fig_over(J, L, sk, X):
    wrL = _kit_arms(J)["wrL"]
    return G(_slingshot(L, 1.0), wrL[0] + 2, wrL[1] + 26, 1.0, rot=172)


def _kit_scarf_fig(J, L, sk, X):
    """Scarf drawn on the figure's neck (the bust version is reused through the head frame's collar_front)."""
    return ""


def _kit_cfg():
    return dict(
        skin="#e0b690", iris="#5c8a58", face=dict(arch="teen_f", width=1.0, jaw=.96, length=.99), eye=("fierce_f", dict(r=10.4, hu=11.0)),
        hair=_kit_hair, hair_col="#241e2c", hair_hi="#8a86a8", brow="#1e1822", cloth="#7c7a80", cloth_hi="#aaa8b4", sleeve="#7c7a80", build="f",
        heads=7.5, scale=.97, expr=dict(mouth="smirk", brow="sharp"), brow_kind="sharp", face_deco=_kit_face, head_over=_kit_head_over,
        collar_front=_kit_collar_front, bust_deco=_kit_bust_deco, trouser="#4a4034", shoe="#3a2a20", shoe_kind="boot",
        arms=_kit_arms, torso_deco=_kit_torso_deco, fig_over=_kit_fig_over, weight=1, tilt=5.0, sw=.72, hw=.56, ease=6, flare=12, coat_len=.62,
        sleeve_end=1.2, bare_k=.98, hand_s=.92, blush_k=.4)


# ------------------------------------------------------------------ MOTH
def _moth_hair(wet=False):
    W = wet
    H = {}
    H["dome"] = _dome(0, -40, 76, 80, amp=.08, seed=4, bottom=((64, 10), (40, 26), (0, 20), (-40, 26), (-64, 10)))
    H["nape"] = [cl((-56, -6), (-78, 36), 30, .2, .5, wet=W, belly=.5), cl((56, -6), (80, 40), 30, .2, .5, wet=W, belly=.5),
                 cl((-40, 10), (-52, 50), 22, .1, -.4, wet=W, belly=.5), cl((42, 10), (54, 52), 22, .1, -.4, wet=W, belly=.5)]
    H["front"] = _dome(0, -48, 70, 68, 188, -8, 14, .08, 6, bottom=((62, -22), (46, -46), (22, -56), (0, -50), (-22, -56), (-46, -46), (-62, -22)))
    H["tufts"] = [cl((-46, -84), (-86, -92), 30, .2, .5, wet=W, belly=.5), cl((48, -86), (88, -90), 30, .2, .5, wet=W, belly=.5),
                  cl((-24, -104), (-50, -138), 28, .2, .4, wet=W, belly=.5), cl((22, -106), (54, -134), 28, .2, -.4, wet=W, belly=.5),
                  cl((0, -108), (8, -146), 22, .1, .6, wet=W, belly=.5), cl((-60, -64), (-92, -46), 26, .2, .4, wet=W, belly=.5),
                  cl((62, -62), (94, -44), 26, .2, .4, wet=W, belly=.5)]
    H["side"] = [cl((-56, -50), (-76, 18), 28, .15, .5, wet=W, belly=.55), cl((56, -50), (78, 16), 28, .15, .5, wet=W, belly=.55),
                 cl((-54, -46), (-62, 34), 17, .1, -.4, wet=W, belly=.5), cl((54, -46), (64, 32), 17, .1, -.4, wet=W, belly=.5)]
    H["bangs"] = [cl((-34, -62), (-50, -24), 24, .1, .6, wet=W, belly=.5), cl((-16, -66), (-24, -26), 20, .05, .5, wet=W, belly=.5),
                  cl((2, -66), (-6, -30), 19, -.05, .6, wet=W, belly=.5), cl((20, -66), (30, -24), 22, .05, -.5, wet=W, belly=.5),
                  cl((38, -60), (52, -26), 24, .1, -.6, wet=W, belly=.5)]
    H["loose"] = [cl((-30, -46), (-34, -20), 4.4, .1, .8, wet=W), cl((44, -50), (56, -28), 4.4, .1, -.8, wet=W), cl((-70, -20), (-90, 12), 6, .1, .7, wet=W)]
    H["flow"] = (4, -104)
    return H


def _moth_mask(F, sk, L, X):
    """Mud mask (expr key `mask`): dried grey mud over the face with eye gaps and cracks."""
    if not X.get("mask"):
        return ""
    ey = F["eye_y"]
    mud = mix("#6a5a4e", L["shade"], .15)
    d = spline([(-44, ey - 30), (0, ey - 40), (44, ey - 30), (47, 10), (36, 46), (0, 72), (-36, 46), (-47, 10)], closed=True)
    hole = " ".join(f"M {s * F['ix'] + 14 * -s:.1f},{ey - 1:.1f} a 14,10 0 1,0 {s * -28:.1f},0 a 14,10 0 1,0 {s * 28:.1f},0 Z" for s in (-1, 1))
    g = P(d + hole, mud, extra='fill-rule="evenodd"', stroke=LINE, sw=1.4)
    g += clip_to(d, tline([(-20, ey + 12), (-4, ey + 30), (-10, ey + 50)], 1.2, "#2a2018", op=.8) + tline([(18, ey + 10), (8, ey + 34), (14, ey + 52)], 1.2, "#2a2018", op=.8)
                 + tline([(0, ey - 30), (4, ey - 8), (-2, ey + 6)], 1.2, "#2a2018", op=.8))
    return g


def _moth_arms(J):
    shL, shR = J["sh"][-1], J["sh"][1]
    H = J["H"]
    wrL = (shL[0] + H * .1, shL[1] + H * 1.55)       # clutching the ragged skirt
    wrR = (shR[0] + H * .5, shR[1] + H * 1.0)         # one hand raised, curious
    return dict(elL=arm_joints(J, -1, wrL), wrL=wrL, poseL="fist", elR=arm_joints(J, 1, wrR), wrR=wrR, poseR="open", rotR=14)


def _moth_torso_deco(J, T, L, ct, hem_y):
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    o = [patch_shape(cx_h + 22, hem_y - 46, 30, 26, "#5a6a58", L, 6, 3), patch_shape(cx_h - 34, hem_y - 90, 26, 24, "#7a5a4a", L, -8, 4)]
    # torn, jagged hem
    pts = ragged_edge((T["left"][-1][0] - 10, hem_y - 2), (T["right"][-1][0] + 10, hem_y - 2), 14, 9, 5)
    o.append(P("M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" L {T['right'][-1][0] + 10:.1f},{hem_y + 40:.1f} L {T['left'][-1][0] - 10:.1f},{hem_y + 40:.1f} Z", "#0d0a14"))
    return "".join(o)


def _moth_cfg():
    return dict(
        skin="#c89a78", iris="#2a1e38", face=dict(arch="child", width=1.0, jaw=.95, length=1.0), eye=("big", dict(hu=15.4, hl=11.6, r=14.2, w=27)),
        hair=_moth_hair, hair_col="#1e1622", hair_hi="#76679a", brow="#1a1220", cloth="#74685c", cloth_hi="#a89c8c", sleeve="#74685c", build="child",
        heads=7.5, head_k=1.42, scale=.6, expr=dict(mouth="tiny", brow="worried"), brow_kind="worried", face_over=_moth_mask,
        long=1.5, bare_legs=.8, shoe_kind="bare", shoe="#c89a78", flare=18, ease=5, arms=_moth_arms, torso_deco=_moth_torso_deco,
        sleeve_end=.9, arm_k=.85, hand_s=.8, hw=.62, sw=.74, blush_k=.5, ear=.9, neck=(22, 24, 112))


# ------------------------------------------------------------------ BRANNOCH
def _bran_hair(wet=False):
    W = wet
    H = {}
    H["dome"] = _dome(0, -34, 68, 70, amp=.05, seed=8)
    H["nape"] = [cl((-52, -2), (-62, 22), 24, .1, .2, wet=W, belly=.5), cl((52, -2), (62, 22), 24, .1, .2, wet=W, belly=.5)]
    H["front"] = _dome(0, -42, 64, 60, 186, -6, 14, .05, 9, bottom=((62, -20), (50, -40), (26, -50), (0, -46), (-26, -50), (-50, -40), (-62, -20)))
    H["tufts"] = [cl((-44, -78), (-66, -76), 26, .2, .3, wet=W, belly=.5), cl((46, -80), (68, -74), 26, .2, .3, wet=W, belly=.5),
                  cl((-12, -96), (-26, -116), 26, .2, .2, wet=W, belly=.5), cl((20, -96), (40, -112), 26, .2, -.2, wet=W, belly=.5)]
    H["side"] = [cl((-56, -50), (-68, 6), 24, .1, .3, wet=W, belly=.5), cl((56, -50), (68, 4), 24, .1, .3, wet=W, belly=.5)]
    H["bangs"] = [cl((-34, -56), (-50, -28), 24, .12, .4, wet=W, belly=.5), cl((-12, -58), (-16, -26), 22, .05, .4, wet=W, belly=.5),
                  cl((10, -58), (22, -28), 22, .05, -.4, wet=W, belly=.5), cl((32, -54), (50, -30), 24, .1, -.4, wet=W, belly=.5)]
    H["loose"] = [cl((-20, -44), (-22, -24), 4.2, .1, .8, wet=W)]
    H["flow"] = (2, -96)
    return H


BEARD, BEARD_HI = "#3c2418", "#a2703e"


def _beard(F, sk, hr, L, X):
    """Big square beard: mass, jagged lower clumps, a bare lip patch so the mouth reads, and a moustache."""
    bt = hair_tones(BEARD, L, BEARD_HI, X.get("wet"))
    my = F["mouth"]
    outer = [(-46, 16), (-52, 32), (-46, 54), (-32, 86), (-12, 108), (12, 108), (32, 86), (46, 54), (52, 32), (46, 16)]
    inner = [(40, 24), (32, 31), (22, 34), (0, 30), (-22, 34), (-32, 31), (-40, 24)]
    d = spline(outer + inner, closed=True, corners=(0, 9, 10, 16))
    cls = [cl((-40, 48), (-46, 94), 20, .1, .2, belly=.5), cl((-24, 70), (-28, 112), 20, .05, .2, belly=.5), cl((-6, 84), (-6, 120), 20, 0, .2, belly=.5),
           cl((12, 82), (16, 118), 20, .05, -.2, belly=.5), cl((28, 66), (36, 106), 20, .05, -.2, belly=.5), cl((42, 44), (50, 90), 18, .1, -.2, belly=.5)]
    o = [outline([d] + [c.d for c in cls], 1.3), P(d, bt["b"]), hair_layer(cls, bt["b"], 1.0, 0, shadow=bt["s"], edge=(3, 4), span=(.3, 1))]
    o.append(clip_to([d] + [c.d for c in cls], crescent(d, (6, 8), bt["o"], .55) + tline([(-30, 40), (-20, 90)], 2.4, bt["ring"], "lens", op=.5) + tline([(22, 44), (30, 86)], 2.0, bt["ring"], "lens", op=.45)))
    # bare lip / chin patch under the moustache so the mouth reads
    lip = E(0, my + 6, 20, 11, sk["b"]) + E(0, my + 12, 17, 7, sk["s"], op=.6)
    o.append(lip)
    o.append(rim_light([d] + [c.d for c in cls], L, op=.8, half=6))
    return "".join(o)


def _bran_over(F, sk, L, X):
    bt = hair_tones(BEARD, L, BEARD_HI, X.get("wet"))
    my = F["mouth"]
    mo = spline([(-30, my - 10), (-14, my - 12), (0, my - 8), (14, my - 12), (30, my - 10), (24, my - 2), (8, my - 5), (0, my - 3), (-8, my - 5), (-24, my - 2)], closed=True, corners=(0, 4))
    return P(mo, bt["b"], stroke=LINE, sw=1.2) + clip_to(mo, crescent(mo, (3, 5), bt["o"], .7))


def _bran_veins_neck(F, sk, L, ct, nd=None):
    """Violet veins climbing the neck from the collar, glowing faintly."""
    v = [[(-20, 66), (-26, 88), (-22, 104), (-30, 126)], [(14, 70), (22, 90), (18, 108), (28, 130)], [(-8, 82), (-10, 100), (-4, 120)], [(32, 80), (34, 98), (40, 112)]]
    return clip_to("M -44,60 H 44 V 140 H -44 Z", vein_marks(v, L, 1.6))


def _bran_apron_bust(B, ct, L, sk):
    lt = cloth_tones("#6c4428", L, .25)
    ap = spline([(-84, 130), (-40, 104), (0, 100), (40, 104), (84, 130), (96, 280), (-96, 280)], closed=True, corners=(0, 4, 5, 6), tension=.6)
    o = [P(ap, lt["b"], stroke=LINE, sw=1.8), clip_to(ap, crescent(ap, (8, 4), lt["s"], .9) + tline([(-60, 140), (-70, 260)], 4, lt["h"], "lens", op=.4)
                                                      + patch_shape(40, 200, 54, 46, "#4a5a4a", L, 5, 5) + patch_shape(-48, 232, 40, 36, "#7a5a3a", L, -6, 6)
                                                      + seam([(-82, 134), (-90, 270)], lt["o"], 1.2, "3 2.4", .8))]
    for s_ in (-1, 1):   # straps up to the neck
        st = [(s_ * 78, 126), (s_ * 56, 98), (s_ * 40, 70)]
        o.append(tline(st, 13, LINE, "even") + tline(st, 10, lt["b"], "even") + tline([(x - 1, y) for x, y in st], 1.6, lt["h"], "even", op=.6))
    return "".join(o)


def _bran_arms(J):
    shL, shR = J["sh"][-1], J["sh"][1]
    H = J["H"]
    wrL = (shL[0] + H * .5, shL[1] + H * 1.5)       # wiping a tear / hand to the chest
    wrR = (shR[0] + H * .2, shR[1] + H * 2.2)
    return dict(elL=arm_joints(J, -1, wrL), wrL=wrL, poseL="fist", elR=arm_joints(J, 1, wrR), wrR=wrR, poseR="relaxed", rotL=-20)


def _bran_torso_deco(J, T, L, ct, hem_y):
    lt = cloth_tones("#6c4428", L, .25)
    px, py = J["pit"]
    cx_w = (J["waist"][-1][0] + J["waist"][1][0]) / 2
    cx_h = (J["hip"][-1][0] + J["hip"][1][0]) / 2
    wy = (J["waist"][-1][1] + J["waist"][1][1]) / 2
    ap = spline([(px - 70, py + 24), (px - 30, py + 6), (px + 30, py + 6), (px + 70, py + 24), (cx_h + 96, hem_y), (cx_h - 96, hem_y)], closed=True, corners=(0, 3, 4, 5), tension=.55)
    o = [P(ap, lt["b"], stroke=LINE, sw=2.0), clip_to(ap, crescent(ap, (10, 4), lt["s"], .9) + tline([(px - 50, py + 40), (cx_h - 70, hem_y - 10)], 6, lt["h"], "lens", op=.35)
                                                       + patch_shape(cx_w + 36, wy + 70, 56, 48, "#4a5a4a", L, 5, 5) + patch_shape(cx_w - 40, wy + 130, 44, 40, "#7a5a3a", L, -6, 6)
                                                       + tline([(cx_w - 90, wy + 4), (cx_w + 90, wy + 4)], 7, lt["o"], "even", op=.8)
                                                       + R(cx_w - 7, wy - 2, 14, 11, "#8a7a5a", rx=2, stroke=LINE, sw=1.2))]
    for s_ in (-1, 1):
        st = [(px + s_ * 66, py + 20), (px + s_ * 42, py - 6), (px + s_ * 30, py - 30)]
        o.append(tline(st, 13, LINE, "even") + tline(st, 10, lt["b"], "even"))
    return "".join(o)


def _bran_hand_veins(J, L, sk, X):
    return ""


def _bran_cfg():
    return dict(
        skin="#d8a584", iris="#5a3c24", face=dict(arch="strong", width=1.1, jaw=1.08, length=1.0), eye=("sleepy", dict(hu=11.0, hl=6.6, r=10.6, w=27, bags=.4)),
        hair=_bran_hair, hair_col=BEARD, hair_hi=BEARD_HI, brow="#32201a", cloth="#8c7e6c", cloth_hi="#b4a894", sleeve="#8c7e6c", build="strong",
        heads=7.5, scale=1.14, expr=dict(mouth="open", brow="worried", tears=True), brow_kind="worried", brow_th=3.8,
        face_pre=_beard, face_over=_bran_over, collar_front=_bran_veins_neck, bust_over=_bran_apron_bust,
        trouser="#3c3430", shoe="#2a1e18", shoe_kind="boot", arms=_bran_arms, torso_deco=_bran_torso_deco, weight=-1, tilt=3.0, sw=.8, hw=.64,
        ease=11, chest_k=1.2, flare=10, coat_len=.5, sleeve_end=1.15, bare_k=.9, arm_k=1.15, cuff=15, hand_s=1.12, leg_k=1.32, hem=22, shoe_s=1.5, neck=(33, 24, 118), blush_k=.5)


# ------------------------------------------------------------------ public API
_CFG = {"kit": _kit_cfg, "moth": _moth_cfg, "brannoch": _bran_cfg}
_CACHE = {}


def _person(variant):
    v = variant or "kit"
    if v not in _CACHE:
        _CACHE[v] = Person(_CFG[v]())
    return _CACHE[v]


@svg_scope
def head(variant=None, expr=None, lit=None, body=True, part="all"):
    """Head frame: face centre (0,0). variant in VARIANTS (default kit)."""
    return _person(variant).head(variant, expr, lit, body, part)


@svg_scope
def figure(variant=None, expr=None, lit=None, rim="#9a7bff"):
    """Figure frame, soles at y=965. Returns (svg, scale): kit .97, moth .6, brannoch 1.14."""
    return _person(variant).figure(variant, expr, lit, rim)
