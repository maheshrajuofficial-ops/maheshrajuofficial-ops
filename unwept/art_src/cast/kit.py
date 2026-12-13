"""UNWEPT cast v2 - shared drawing kit (owner: lead character artist).

    from art import *
    from cast.kit import *

Every public function is documented in cast/KIT.md (signature, frame, example).
Conventions
  * points are (x, y) tuples, SVG y-down; "side" is +1 for the viewer's right, -1 for the viewer's left
  * functions return SVG strings unless documented otherwise; shapes return path "d" strings
  * colours are '#rrggbb'; L is a normalised lit dict (norm_lit), X a normalised expr dict (norm_expr)
  * the key light is upper-left, the rim light is on L["rim_side"]
"""
import math, random, functools, re
from art import G, C, E, R, clip, lin, rad, uid, rgbhex
import art as _art


def hex6(c):
    """Normalise '#abc' to '#aabbcc' (art.mix only reads 6-digit hex)."""
    c = c.strip()
    if len(c) == 4 and c[0] == "#":
        return "#" + "".join(ch * 2 for ch in c[1:])
    return c


def hexrgb(h):
    return _art.hexrgb(hex6(h))


def mix(a, b, t):
    """art.mix that also accepts 3-digit hex."""
    return _art.mix(hex6(a), hex6(b), t)


def dark(c, t=0.35):
    return mix(c, "#000000", t)


def light(c, t=0.35):
    return mix(c, "#ffffff", t)


# =================================================================== output size: shared path definitions
# Inside an svg_scope (wrap every public head/figure/back_head/chibi with @svg_scope), every long path
# that is drawn more than once (fill, shadow clip, rim mask, outline pass ...) is written ONCE in a
# <defs> block and referenced with <use>. Paths used only once are put back inline at the end.
_REG = {"on": 0, "ids": {}, "d": {}}


def shape(d, attrs=""):
    """A <path d> (or, inside svg_scope, a <use> of a shared definition) with extra attribute text."""
    if _REG["on"] and len(d) > 60:
        pid = _REG["ids"].get(d)
        if pid is None:
            pid = uid("kp")
            _REG["ids"][d] = pid
            _REG["d"][pid] = d
        return f'<use href="#{pid}"{attrs}/>'
    return f'<path d="{d}"{attrs}/>'


def P(d, fill="none", stroke=None, sw=None, op=None, flt=None, cap="round", extra=""):
    """Drop-in replacement for art.P that shares repeated paths inside an svg_scope."""
    a = f' fill="{fill}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{num(sw or 1)}"'
        if not (_REG["on"] and cap == "round"):  # inside a scope, round caps/joins come from the wrapper <g>
            a += f' stroke-linecap="{cap}" stroke-linejoin="round"'
    if op is not None:
        a += f' opacity="{(f"{op:.2f}".rstrip("0").rstrip(".") or "0") if isinstance(op, float) else op}"'
    if flt:
        a += f' filter="url(#{flt})"'
    if extra:
        a += " " + extra
    return shape(d, a)


def svg_scope(fn):
    """Decorator for a module's public drawing functions: collects shared paths into one <defs>.
    Re-entrant (nested calls just pass through). Works on functions returning str or (str, ...)."""
    @functools.wraps(fn)
    def wrapper(*a, **k):
        if _REG["on"]:
            return fn(*a, **k)
        _REG.update(on=1, ids={}, d={})
        try:
            r = fn(*a, **k)
            body = r[0] if isinstance(r, tuple) else r
            body = _finish_defs(body)
        finally:
            _REG.update(on=0, ids={}, d={})
        return (body,) + tuple(r[1:]) if isinstance(r, tuple) else body
    return wrapper


def _finish_defs(body):
    counts = {}
    for m in re.finditer(r'<use href="#(kp\d+)"', body):
        counts[m.group(1)] = counts.get(m.group(1), 0) + 1
    defs = []
    for pid, d in _REG["d"].items():
        c = counts.get(pid, 0)
        if c == 0:
            continue
        if c == 1:
            body = body.replace(f'<use href="#{pid}"', f'<path d="{d}"', 1)
        else:
            defs.append(f'<path id="{pid}" d="{d}"/>')
    return (f"<defs>{''.join(defs)}</defs>" if defs else "") + f'<g stroke-linecap="round" stroke-linejoin="round">{body}</g>'


def budget(svg, limit_kb, name="svg"):
    """Warn (print) when an svg string is over its size budget. Returns the size in KB."""
    kb = len(svg) / 1024
    if kb > limit_kb:
        print(f"[budget] {name}: {kb:.1f} KB > {limit_kb} KB")
    return kb


LINE = "#120c18"
LIT_DEFAULTS = dict(rim="#9a7bff", rim_side=1, shade="#4a2e6e", amb=None, amb_t=0.0, rim_w=3.0, key="#fff4e8")
EXPR_DEFAULTS = dict(eyes="normal", mouth="flat", look=(0, 0), brow=None, sweat=False, tears=False, blush=False,
                     welling=False, wet=False, cracks=False, glow=None, sludge=False, hl=True, headset=False)
UNDERTOW = "#a673ff"
UNDERTOW_HI = "#b48cff"


# =================================================================== normalisation / colour
def norm_lit(lit=None, rim=None):
    """Lit dict with every key filled. `rim` (a figure's rim argument) is used unless lit sets its own."""
    L = dict(LIT_DEFAULTS)
    if rim is not None:
        L["rim"] = rim
    if lit:
        L.update(lit)
    L["rim_side"] = 1 if (L.get("rim_side") or 1) > 0 else -1
    L["amb_t"] = float(L.get("amb_t") or 0)
    L["rim_w"] = float(L.get("rim_w") or 3.0)
    return L


def norm_expr(expr=None, **defaults):
    """Expr dict with every key filled. Keyword args are per-character defaults (e.g. brow='flat')."""
    X = dict(EXPR_DEFAULTS)
    X.update(defaults)
    if expr:
        X.update({k: v for k, v in expr.items() if v is not None or k in ("glow", "brow")})
    lk = X.get("look") or (0, 0)
    X["look"] = (max(-6, min(6, float(lk[0]))), max(-6, min(6, float(lk[1]))))
    return X


def luma(c):
    r, g, b = hexrgb(c)
    return .299 * r + .587 * g + .114 * b


def mul(a, b):
    """Multiply blend of two colours."""
    A, B = hexrgb(a), hexrgb(b)
    return rgbhex(*(A[i] * B[i] / 255 for i in range(3)))


def tint(col, L, k=1.0):
    """Shift a colour toward the ambient light (L['amb'] at strength L['amb_t'] * k)."""
    a, t = L.get("amb"), L.get("amb_t") or 0
    return mix(col, a, min(1.0, t * k)) if (a and t) else col


def skin_tones(base, L):
    """Skin ramp under light L -> dict b (base), s (cel shadow), o (occlusion), h (highlight),
    ln (feature line), lip, blush. Shadows are warm-shifted so skin never goes gray."""
    # ambient light only half-tints skin and a warm undertone is put back, so faces never go mask-gray
    b = tint(base, L, .5)
    if L.get("amb") and L.get("amb_t"):
        b = mix(b, mix(base, "#e8a08a", .35), .18)
    warm = mix(b, "#c4584c", .18)
    sh = mix(L["shade"], "#7a3248", .35)
    s = mix(warm, sh, .27)
    o = mix(warm, sh, .48)
    h = mix(b, L["key"], .55)
    ln = mix(LINE, mix(o, "#6a2c30", .35), .38)
    return dict(b=b, s=s, o=o, h=h, ln=ln, lip=mix(b, "#c8606a", .22), blush="#ff6f80")


def hair_tones(base, L, hi=None, wet=False):
    """Hair ramp -> b, s, o, h (highlight), ring (angel ring), strand (dark strand line), strand_hi."""
    b = tint(base, L, .75)
    if wet:
        b = dark(b, .22)
    deep = mix(L["shade"], "#000000", .62)
    if luma(b) < 110:
        s, o = mix(b, deep, .5), mix(b, deep, .78)
    else:
        s, o = mix(b, L["shade"], .32), mix(b, L["shade"], .55)
    h = tint(hi or light(b, .3), L, .5)
    if wet:
        h = light(h, .12)
    ring = mix(h, L["key"], .3)
    return dict(b=b, s=s, o=o, h=h, ring=ring, strand=mix(b, o, .65), strand_hi=mix(b, h, .6))


def cloth_tones(base, L, sheen=.2):
    """Cloth ramp -> b, s, o, h. Dark cloth shadows go toward black, light cloth toward L['shade']."""
    b = tint(base, L)
    deep = mix(L["shade"], "#000000", .55)
    if luma(b) < 95:
        s, o = mix(b, deep, .48), mix(b, deep, .75)
    else:
        s, o = mix(b, L["shade"], .34), mix(b, L["shade"], .56)
    return dict(b=b, s=s, o=o, h=mix(b, L["key"], sheen))


def tones(base, L, kind="cloth", **kw):
    """Dispatch to skin_tones / hair_tones / cloth_tones."""
    return {"skin": skin_tones, "hair": hair_tones}.get(kind, cloth_tones)(base, L, **kw)


# =================================================================== vector geometry
def num(v):
    """Compact number: one decimal at most, no trailing '.0', no '-0'."""
    s = f"{v:.1f}"
    if s.endswith(".0"):
        s = s[:-2]
    return "0" if s == "-0" else s


def fmt(p):
    return f"{num(p[0])},{num(p[1])}"


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def vmul(a, k):
    return (a[0] * k, a[1] * k)


def vlen(a):
    return math.hypot(a[0], a[1])


def vnorm(a):
    l = vlen(a) or 1.0
    return (a[0] / l, a[1] / l)


def vperp(a):
    """Rotate 90 degrees: (1,0) -> (0,1). For a downward limb this points to the viewer's left."""
    return (-a[1], a[0])


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def dist(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])


def rot(p, deg, c=(0, 0)):
    a = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def mirror(pts, cx=0.0):
    return [(2 * cx - x, y) for x, y in pts]


def cubic(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def cubic_pts(p0, p1, p2, p3, n=12):
    return [cubic(p0, p1, p2, p3, i / n) for i in range(n + 1)]


def quad(p0, c, p1, t):
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * c[0] + t * t * p1[0], u * u * p0[1] + 2 * u * t * c[1] + t * t * p1[1])


def quad_pts(p0, c, p1, n=10):
    return [quad(p0, c, p1, i / n) for i in range(n + 1)]


def _tangents(pts, closed, tension, corners):
    n = len(pts)
    cs = {i % n for i in corners}
    T = []
    for i in range(n):
        if i in cs:
            T.append((0.0, 0.0))
            continue
        if closed:
            a, b = pts[(i - 1) % n], pts[(i + 1) % n]
        else:
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
        T.append(((b[0] - a[0]) * tension / 6, (b[1] - a[1]) * tension / 6))
    return T


def _t10(t):
    """Format an integer count of tenths compactly: 15 -> '1.5', -5 -> '-.5', 30 -> '3'."""
    if t % 10 == 0:
        return str(t // 10)
    a = abs(t)
    whole = a // 10
    return ("-" if t < 0 else "") + (str(whole) if whole else "") + "." + str(a % 10)


def _join(nums):
    out = nums[0]
    for n in nums[1:]:
        out += n if n[0] == "-" else "," + n
    return out


def spline(pts, closed=False, tension=1.0, corners=()):
    """Smooth path 'd' through every point (Catmull-Rom as cubic beziers).
    corners: indices that stay sharp (hair tips, chin points).
    Output is compact: relative coordinates in tenths, one 'c' then implicit smooth 's' segments
    (Catmull-Rom joins are C1, so each later segment needs only its second handle)."""
    pts = [(float(p[0]), float(p[1])) for p in pts]
    n = len(pts)
    if n < 2:
        return ""
    q = lambda p: (int(round(p[0] * 10)), int(round(p[1] * 10)))
    if n == 2 and not closed:
        a, b = q(pts[0]), q(pts[1])
        return f"M{_join([_t10(a[0]), _t10(a[1])])}l{_join([_t10(b[0] - a[0]), _t10(b[1] - a[1])])}"
    T = _tangents(pts, closed, tension, corners)
    cur = q(pts[0])
    d = ["M" + _join([_t10(cur[0]), _t10(cur[1])])]
    rest = []
    for i in range(n if closed else n - 1):
        a, b = pts[i], pts[(i + 1) % n]
        c2, bb = q(vsub(b, T[(i + 1) % n])), q(b)
        if i == 0:
            c1 = q(vadd(a, T[i]))
            d.append("c" + _join([_t10(c1[0] - cur[0]), _t10(c1[1] - cur[1]), _t10(c2[0] - cur[0]), _t10(c2[1] - cur[1]),
                                  _t10(bb[0] - cur[0]), _t10(bb[1] - cur[1])]))
        else:
            rest += [_t10(c2[0] - cur[0]), _t10(c2[1] - cur[1]), _t10(bb[0] - cur[0]), _t10(bb[1] - cur[1])]
        cur = bb
    if rest:
        d.append("s" + _join(rest))
    return "".join(d) + ("z" if closed else "")


def spline_pts(pts, closed=False, tension=1.0, corners=(), n=8):
    """Sample the same curve spline() draws: n points per segment."""
    pts = [(float(p[0]), float(p[1])) for p in pts]
    N = len(pts)
    if N < 2:
        return list(pts)
    T = _tangents(pts, closed, tension, corners)
    out = []
    for i in range(N if closed else N - 1):
        a, b = pts[i], pts[(i + 1) % N]
        seg = cubic_pts(a, vadd(a, T[i]), vsub(b, T[(i + 1) % N]), b, n)
        out.extend(seg if not out else seg[1:])
    return out


def poly_len(pts):
    return sum(dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def resample(pts, k):
    """k+1 points evenly spaced along a polyline."""
    if len(pts) < 2:
        return list(pts)
    cum = [0.0]
    for i in range(len(pts) - 1):
        cum.append(cum[-1] + dist(pts[i], pts[i + 1]))
    tot = cum[-1] or 1.0
    out, j = [], 0
    for i in range(k + 1):
        s = tot * i / k
        while j < len(pts) - 2 and cum[j + 1] < s:
            j += 1
        seg = (cum[j + 1] - cum[j]) or 1.0
        out.append(lerp(pts[j], pts[j + 1], (s - cum[j]) / seg))
    return out


def _normals(c):
    ns = []
    for i in range(len(c)):
        a, b = c[max(i - 1, 0)], c[min(i + 1, len(c) - 1)]
        ns.append(vperp(vnorm(vsub(b, a))))
    return ns


def simplify(pts, tol=.15):
    """Ramer-Douglas-Peucker: drop points closer than tol to the chord (endpoints always kept)."""
    if len(pts) < 3:
        return list(pts)
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy or 1e-9
    best, bi = -1.0, 0
    for i in range(1, len(pts) - 1):
        p = pts[i]
        t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
        e = math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
        if e > best:
            best, bi = e, i
    if best <= tol:
        return [a, b]
    return simplify(pts[:bi + 1], tol)[:-1] + simplify(pts[bi:], tol)


def ribbon(center, widths, bias=0.0, tension=1.0):
    """Closed filled shape around a centre polyline. widths: full width per point.
    bias -1..1 pushes the thickness to one side (+1 = toward vperp(tangent))."""
    ns = _normals(center)
    left = [vadd(p, vmul(n, w * (1 + bias) / 2)) for p, n, w in zip(center, ns, widths)]
    right = [vsub(p, vmul(n, w * (1 - bias) / 2)) for p, n, w in zip(center, ns, widths)]
    left, right = simplify(left, .18), simplify(right, .18)
    poly = left + right[::-1]
    k = len(left)
    return spline(poly, closed=True, tension=tension, corners=(0, k - 1, k, len(poly) - 1))


def _prof(prof, t):
    if callable(prof):
        return prof(t)
    if prof == "lens":
        return math.sin(math.pi * t) ** .75
    if prof == "tail":  # thick start -> sharp point
        return (1 - t) ** .85 * min(1.0, (t + .04) / .14) ** .5
    if prof == "head":  # sharp start -> thick end
        return t ** .85 * min(1.0, (1.04 - t) / .14) ** .5
    if prof == "brush":  # blunt both ends
        return .45 + .55 * math.sin(math.pi * t) ** .6
    if prof == "even":
        return min(1.0, t / .08, (1 - t) / .08) ** .5
    return 1.0


def taper(pts, w, prof="lens", bias=0.0, n=6, tension=1.0, k=None):
    """Tapered closed shape along a smooth curve through pts (the workhorse for lash lines, strands,
    folds, scars, mouths). w = max width; prof 'lens'|'tail'|'head'|'brush'|'even'|callable(t)."""
    c = spline_pts(pts, n=n, tension=tension) if len(pts) > 2 else resample(pts, 6)
    c = resample(c, k or max(4, min(10, int(poly_len(c) / 9) + 4)))
    m = len(c) - 1
    return ribbon(c, [w * _prof(prof, i / m) for i in range(m + 1)], bias)


def tline(pts, w, col, prof="lens", op=None, bias=0.0, flt=None):
    """Filled tapered line (use instead of stroked paths for ink)."""
    return P(taper(pts, w, prof, bias), col, op=op, flt=flt)


# =================================================================== clip / mask / shading
def defs(*items):
    return "<defs>" + "".join(items) + "</defs>"


def clip_to(ds, content, cid=None):
    """Clip content to the union of path(s) ds."""
    if isinstance(ds, str):
        ds = [ds]
    cid = cid or uid("kc")
    paths = "".join(shape(d) for d in ds)
    return f'<defs><clipPath id="{cid}">{paths}</clipPath></defs><g clip-path="url(#{cid})">{content}</g>'


def mask_to(white, black, content, black_tf="", blur=None):
    """content shown where `white` paths are and `black` paths (transformed by black_tf) are not."""
    if isinstance(white, str):
        white = [white]
    if isinstance(black, str):
        black = [black]
    mid = uid("km")
    w = "".join(shape(d, ' fill="#fff"') for d in white)
    b = "".join(shape(d, ' fill="#000"') for d in black)
    bf = f' filter="url(#{blur})"' if blur else ""
    return (f'<defs><mask id="{mid}" maskUnits="userSpaceOnUse" x="-6000" y="-6000" width="12000" height="12000">'
            f'{w}<g transform="{black_tf}"{bf}>{b}</g></mask></defs><g mask="url(#{mid})">{content}</g>')


def crescent(ds, edge, fill, op=1.0, occl=(), flt=None, blur=None):
    """Strip inside the shape(s) along the edges whose outward normal points along `edge`=(ex,ey);
    width = |edge|. occl: shapes that hide non-silhouette edges. Basis of cel shadows and rim light."""
    if isinstance(ds, str):
        ds = [ds]
    ex, ey = edge
    body = "".join(P(d, fill) for d in ds)
    m = mask_to(ds, list(ds) + list(occl), body, f"translate({-ex:.2f},{-ey:.2f})", blur)
    a = f' opacity="{op}"' if op != 1 else ""
    f = f' filter="url(#{flt})"' if flt else ""
    return f"<g{a}{f}>{m}</g>"


def cel(shape_d, shadow_d, col, op=1.0):
    """Cel shadow: shadow_d (or list) clipped to shape_d."""
    sh = shadow_d if isinstance(shadow_d, str) else None
    body = P(sh, col) if sh else "".join(P(d, col) for d in shadow_d)
    return clip_to(shape_d, f'<g opacity="{op}">{body}</g>' if op != 1 else body)


def form_shadow(ds, col, depth=6.0, angle=40.0, op=1.0, occl=()):
    """Cel shadow crescent on the side away from the upper-left key light."""
    a = math.radians(angle)
    return crescent(ds, (depth * math.cos(a), depth * math.sin(a)), col, op, occl)


def rim_light(ds, L, w=None, occl=(), op=.95, up=.35, side=None, half=None):
    """Rim light: thin bright strip inside the silhouette on L['rim_side'], with the glow filter.
    occl = shapes in front/adjacent that make an edge non-silhouette (face for hair, neck for collar).
    half = x of the shape's centre line: only edges beyond it (on the rim side) are lit."""
    if not L.get("rim"):
        return ""
    s = side or L["rim_side"]
    w = w or L["rim_w"]
    g = crescent(ds, (s * w, -up * w), L["rim"], op, occl, flt="glow")
    if half is not None:
        mid, gid = uid("kh"), uid("khg")
        a, b = (half - 14, half + 14) if s > 0 else (half + 14, half - 14)
        g = (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{a:.1f}" y1="0" x2="{b:.1f}" y2="0">'
             f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
             f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-6000" y="-6000" width="12000" height="12000">'
             f'<rect x="-6000" y="-6000" width="12000" height="12000" fill="url(#{gid})"/></mask></defs><g mask="url(#{mid})">{g}</g>')
    return g


def cast_shadow(ds, onto_d, offset, col, op=1.0):
    """Shadow of ds (moved by offset) falling on onto_d (clipped)."""
    if isinstance(ds, str):
        ds = [ds]
    body = "".join(P(d, col) for d in ds)
    return clip_to(onto_d, f'<g transform="translate({offset[0]:.1f},{offset[1]:.1f})" opacity="{op}">{body}</g>')


def soft_light(shape_d, L, box, op=.4, cx=.3, cy=.22, r=.7):
    """Soft radial key-light bloom (upper-left) clipped to a shape. box=(x,y,w,h)."""
    gid = uid("ks")
    x, y, w, h = box
    g = rad(gid, [(0, L["key"], op), (1, L["key"], 0)], cx=cx, cy=cy, r=r)
    return clip_to(shape_d, f"<defs>{g}</defs>" + R(x, y, w, h, f"url(#{gid})"))


def vgrad_fill(shape_d, box, stops):
    """Fill a shape with a vertical gradient over box=(x,y,w,h); stops=[(offset,colour,alpha)]."""
    gid = uid("kv")
    x, y, w, h = box
    return clip_to(shape_d, f"<defs>{lin(gid, stops)}</defs>" + R(x, y, w, h, f"url(#{gid})"))


def outline(ds, sw=2.4, col=LINE):
    """Silhouette pass: draw BEFORE the fills; the fills then leave a clean outer line of ~sw/2...sw."""
    if isinstance(ds, str):
        ds = [ds]
    return "".join(P(d, col, stroke=col, sw=sw * 2) for d in ds)


def glow_dot(x, y, r, col, op=.6):
    return C(x, y, r * 2.2, col, op=op * .5, flt="blur6") + C(x, y, r, light(col, .5), op=op, flt="glow")


# =================================================================== face construction
# right-half outlines (x >= 0), crown -> chin. Head frame: face centre (0,0), chin ~70, eyes ~0..6
FACE_ARCH = {
    "teen_m": dict(pts=[(0, -74), (31, -68), (45, -50), (48, -26), (47.6, -6), (46.2, 12), (42.6, 30), (35.5, 46),
                        (24, 59.5), (12.5, 68.5), (0, 71.5)], eye_y=3, ix=8.5, brow=-14, nose=35, mouth=53,
                   ear=(46.5, -7, 30), neck=20.5, cheek=(44.5, 16), jaw=(36, 46)),
    "adult_m": dict(pts=[(0, -76), (32, -70), (46, -51), (49, -26), (48.8, -5), (47.6, 14), (44.8, 32), (38.5, 48),
                         (27, 61.5), (14, 70.5), (0, 73.5)], eye_y=2, ix=9, brow=-15, nose=36, mouth=54.5,
                    ear=(47.6, -8, 31), neck=22, cheek=(46, 16), jaw=(39, 48)),
    "teen_f": dict(pts=[(0, -72), (29.5, -66), (42.5, -48), (45.5, -24), (45, -5), (43.4, 12), (39, 29), (30.5, 45.5),
                        (19, 58), (8.5, 66), (0, 68.5)], eye_y=5, ix=8, brow=-13, nose=33, mouth=51,
                   ear=(44, -5, 27), neck=16.5, cheek=(42.5, 16), jaw=(31, 45)),
    "adult_f": dict(pts=[(0, -73), (30, -67), (43.5, -49), (46.5, -24), (46, -4), (44.6, 13), (40.4, 31), (32, 47),
                         (20.5, 60), (9.5, 68), (0, 70.5)], eye_y=4, ix=8.5, brow=-14, nose=34, mouth=52,
                    ear=(45, -6, 28), neck=17, cheek=(43.5, 16), jaw=(33, 47)),
    "strong": dict(pts=[(0, -76), (33.5, -70), (47.5, -51), (50.5, -26), (50.5, -4), (49.6, 15), (47.6, 33), (41.5, 50),
                        (29, 63.5), (15, 71.5), (0, 73.5)], eye_y=2, ix=9.5, brow=-15, nose=36, mouth=55,
                   ear=(49.5, -8, 31), neck=25, cheek=(48.5, 16), jaw=(42, 50)),
    "gaunt": dict(pts=[(0, -77), (29.5, -71), (42.5, -53), (45, -28), (44.6, -8), (45, 8), (41, 25), (37, 43),
                       (27, 62), (13, 74.5), (0, 77.5)], eye_y=2, ix=8.5, brow=-14, nose=37, mouth=58,
                  ear=(44.5, -8, 30), neck=18, cheek=(45, 8), jaw=(37, 43)),
    "round": dict(pts=[(0, -74), (33, -68), (47.5, -50), (51, -24), (52, -2), (51, 18), (46.5, 38), (36.5, 55),
                       (20, 66.5), (0, 70.5)], eye_y=6, ix=9, brow=-11, nose=36, mouth=53,
                  ear=(50.5, -4, 30), neck=22, cheek=(49, 22), jaw=(37, 55)),
    "child": dict(pts=[(0, -82), (37, -76), (51.5, -56), (55, -26), (54.5, 2), (52.5, 24), (46.5, 43), (34.5, 57.5),
                       (18, 66), (0, 69)], eye_y=15, ix=10, brow=-4, nose=40, mouth=53,
                  ear=(53.5, 4, 32), neck=16, cheek=(50, 33), jaw=(35, 57)),
    "young": dict(pts=[(0, -75), (32.5, -69), (46.5, -51), (49.5, -24), (48.6, -1), (46.6, 17), (41, 35), (30.5, 51),
                       (16, 62.5), (0, 66.5)], eye_y=8, ix=9, brow=-9, nose=35, mouth=50,
                  ear=(48, -2, 30), neck=16.5, cheek=(45.5, 22), jaw=(31, 51)),
}
FACE_ARCH["soft_m"] = dict(pts=[(0, -75), (31.5, -69), (45.5, -50), (48.5, -26), (48.6, -6), (48, 12), (45.6, 28), (40, 43),
                                  (29.5, 56.5), (15.5, 66.5), (0, 69.5)], eye_y=4, ix=8.8, brow=-14, nose=35, mouth=52.5,
                             ear=(47.4, -7, 30), neck=21.5, cheek=(46.5, 18), jaw=(38, 46))  # young adult, full cheeks, soft jaw
FACE_ARCH["teen_male"], FACE_ARCH["teen_female"] = FACE_ARCH["teen_m"], FACE_ARCH["teen_f"]
FACE_ARCH["adult_male"], FACE_ARCH["adult_female"] = FACE_ARCH["adult_m"], FACE_ARCH["adult_f"]
FACE_ARCH["young_teen"] = FACE_ARCH["young"]


def face_shape(arch="teen_m", width=1.0, jaw=1.0, length=1.0, chin=1.0):
    """Face/skull outline + landmarks for an archetype (see FACE_ARCH). Returns dict:
    d, pts (right half), eye_y, ix, brow, nose, mouth, ear=(x,top,bottom), neck (half width), cheek, jaw,
    chin_y, arch. width scales x; jaw narrows/widens the lower face; length stretches below the eyes."""
    A = FACE_ARCH[arch]
    pr = []
    for x, y in A["pts"]:
        k = width
        if y > 18:
            k *= 1 + (jaw - 1) * min(1.0, (y - 18) / 40)
        if y > 60 and x < 16:
            k *= chin
        pr.append((x * k, y * (length if y > 0 else 1)))
    full = pr + [(-x, y) for x, y in pr[-2:0:-1]]
    F = dict(A)
    F.update(d=spline(full, closed=True), pts=pr, arch=arch, chin_y=pr[-1][1],
             mouth=A["mouth"] * (length if A["mouth"] > 0 else 1), nose=A["nose"] * length,
             jaw=(A["jaw"][0] * width * jaw, A["jaw"][1] * length), cheek=(A["cheek"][0] * width, A["cheek"][1]),
             ear=(A["ear"][0] * width, A["ear"][1], A["ear"][2]), neck=A["neck"] * width)
    return F


def face_x_at(F, y):
    """Half-width of the face outline at height y (linear search on the right half)."""
    pts = spline_pts(F["pts"], n=6)
    best = min(pts, key=lambda p: abs(p[1] - y))
    return best[0]


def ear(side, F, sk, L, size=1.0, lobe=1.0):
    """One ear (side=+1 viewer right). Returns (svg, d). Sits at F['ear'] between eye and nose level."""
    ex, top, bot = F["ear"]
    h = (bot - top) * size
    t = top
    pts = [(-3, t + 3), (3, t - 3.5), (9.5, t - 1.5), (11.5, t + h * .22), (10, t + h * .5), (7.5, t + h * .78),
           (4.5, t + h * .98 * lobe), (0, t + h * 1.02 * lobe), (-4, t + h * .9)]
    pts = [(ex + x - 1.5, y) for x, y in pts]
    d = spline(pts, closed=True)
    inner = spline([(ex + 1.5, t + 4), (ex + 6.5, t + 2.8), (ex + 7.6, t + h * .3), (ex + 4.6, t + h * .58), (ex + 5.4, t + h * .74)])
    concha = spline([(ex + 1.2, t + h * .3), (ex + 4.4, t + h * .36), (ex + 4.2, t + h * .66), (ex + 1, t + h * .72)], closed=True)
    shade_side = side > 0
    g = [P(d, sk["s"] if shade_side else sk["b"]),
         clip_to(d, P(concha, sk["o"], op=.75) + tline([(ex + 7, t), (ex + 10.5, t + h * .3), (ex + 8, t + h * .7)], 3.4, sk["s"] if not shade_side else sk["o"], op=.7)),
         P(inner, stroke=sk["ln"], sw=1.1, op=.85), P(d, stroke=LINE, sw=1.6)]
    svg = "".join(g)
    if side < 0:
        svg = f'<g transform="scale(-1,1)">{svg}</g>'
        d = spline([(-x, y) for x, y in pts], closed=True)
    return svg, d


def neck_shape(F, nw=None, top=24, base=112, flare=1.0, scm=0.0):
    """Neck outline d (closed): from inside the jaw down to `base` with a flare into the trapezius.
    scm > 0 widens the top toward the ears (lean necks: the line from behind the ear to the collarbone)."""
    nw = nw or F["neck"]
    pts = [(nw - 1.5 + scm, top), (nw - .5 + scm * .45, top + 30), (nw + .8, base - 26), (nw + 4 * flare, base - 10), (nw + 13 * flare, base)]
    full = [(-x, y) for x, y in pts[::-1]] + pts + [(nw + 13 * flare, base + 30), (-nw - 13 * flare, base + 30)]
    return spline(full, closed=True, corners=(0, len(pts) * 2 - 1, len(pts) * 2, len(pts) * 2 + 1))


def neck(F, sk, L, nw=None, top=24, base=112, flare=1.0, scm=0.0, lines=True):
    """Neck fill + jaw cast shadow + shaded-side form + sternocleidomastoid hints. Returns (svg, d)."""
    nw = nw or F["neck"]
    d = neck_shape(F, nw, top, base, flare, scm)
    jawsh = cast_shadow(F["d"], d, (2.5, 15), sk["o"], .9)
    g = [P(d, sk["b"]), form_shadow(d, sk["s"], 9, 10), jawsh]
    if lines:
        g.append(clip_to(d, tline([(-nw + 3 - scm * .4, top + 18), (-nw + 9, base - 22), (-6, base - 4)], 2.2, sk["s"], op=.55) +
                         tline([(nw - 3 + scm * .4, top + 18), (nw - 8, base - 22), (5, base - 4)], 2.4, sk["o"], op=.5)))
    for s_ in (-1, 1):
        g.append(P(spline([(s_ * (nw - .8 + scm * .9), top + 8), (s_ * (nw - .6 + scm * .35), top + 36), (s_ * (nw + .2), base - 34), (s_ * (nw + 1.5), base - 22)]),
                   stroke=LINE, sw=1.9))
    return "".join(g), d


BUILDS = {  # shoulder half-width (deltoid), shoulder top y, trapezius join, bottom half-width at y=270
    "m": dict(sw=150, sy=128, trap=82, bot=170, chest=1.0),
    "slim_m": dict(sw=142, sy=130, trap=84, bot=164, chest=.9),
    "f": dict(sw=126, sy=126, trap=86, bot=150, chest=1.0),
    "strong": dict(sw=166, sy=124, trap=78, bot=180, chest=1.15),
    "gaunt": dict(sw=138, sy=132, trap=86, bot=156, chest=.85),
    "round": dict(sw=160, sy=126, trap=80, bot=178, chest=1.1),
    "child": dict(sw=104, sy=124, trap=90, bot=118, chest=.8),
    "young": dict(sw=118, sy=126, trap=88, bot=138, chest=.85),
}


def bust_base(F, sk, L, build="m", nw=None, skin=True, neck_svg=None, neck_d=None):
    """Trapezius + clavicles + shoulders down to y=270 in the head frame. Returns dict:
    body_d (closed torso+upper-arm silhouette, fill it with the garment), neck_d, svg (skin layer: neck,
    chest, clavicles - draw first, then the garment), notch, shoulders {+1,-1}, arm_x (armpit x).
    neck_svg/neck_d: your own neck (e.g. from neck(..., scm=12)) instead of the default one."""
    B = BUILDS.get(build, BUILDS["m"])
    nw = nw or F["neck"]
    sw, sy, tr, bot = B["sw"], B["sy"], B["trap"], B["bot"]
    half = [(nw + 1, tr - 10), (nw + 6, tr + 4), (sw * .42, tr + 24), (sw * .72, sy - 4), (sw * .92, sy + 12),
            (sw, sy + 40), (sw + (bot - sw) * .5, 200), (bot, 270)]
    full = [(-x, y) for x, y in half[::-1]] + half
    n = len(full)
    body_d = spline(full + [(bot, 278), (-bot, 278)], closed=True, corners=(0, n - 1, n, n + 1))
    if neck_svg is None:
        nsvg, nd = neck(F, sk, L, nw)
    else:
        nsvg, nd = neck_svg, neck_d
    notch = (0, tr + 38)
    out = []
    if skin:
        out.append(P(body_d, sk["b"]))
        out.append(form_shadow(body_d, sk["s"], 14, 20))
        # the neck melts into the chest: clip its hidden lower extension away
        out.append(clip_to(f"M -400,-400 H 400 V {tr + 18} L {nw + 18},{tr + 24} Q 0,{notch[1] + 10} {-nw - 18},{tr + 24} L -400,{tr + 18} Z", nsvg))
        # clavicles
        for s in (-1, 1):
            cl = [(s * 7, notch[1] - 2), (s * sw * .22, notch[1] - 7), (s * sw * .44, notch[1] - 5), (s * sw * .66, sy - 2)]
            out.append(tline([(x, y + 4) for x, y in cl], 4.5, sk["s"], op=.55))
            out.append(tline(cl, 1.4, sk["ln"], op=.7))
            out.append(tline([(x, y - 2.2) for x, y in cl[1:]], 1.6, sk["h"], op=.6))
        out.append(P(f"M -6,{notch[1] - 6} Q 0,{notch[1] + 4} 6,{notch[1] - 6}", stroke=sk["o"], sw=2, op=.6))
        out.append(clip_to(body_d, tline([(-sw * .5, 200), (0, 214), (sw * .5, 200)], 30, sk["s"], op=.25)))
    else:
        out.append(nsvg)
    return dict(body_d=body_d, neck_d=nd, svg="".join(out), notch=notch, nw=nw,
                shoulders={1: (sw * .86, sy + 4), -1: (-sw * .86, sy + 4)}, arm_x=sw * .72, sw=sw, sy=sy, trap=tr, bot=bot)


# =================================================================== eyes
EYE_PRESETS = {
    "sleepy": dict(w=27, hu=9.0, hl=5.0, slant=.8, r=9.6, lid=.30, lash=3.1, crease=4.4, flick=4.6),
    "tired": dict(w=28, hu=9.8, hl=5.6, slant=.5, r=10.2, lid=.32, lash=3.2, crease=4.2, flick=4.2, bags=.7),
    "sharp": dict(w=28, hu=8.8, hl=4.6, slant=3.6, r=8.8, lid=.1, lash=3.3, crease=4.8, flick=5.2),
    "narrow": dict(w=26, hu=6.4, hl=3.8, slant=2.4, r=7.8, lid=.22, lash=2.7, crease=4.0, flick=4.2),
    "soft": dict(w=26, hu=10.6, hl=7.0, slant=.6, r=10.0, lid=.06, lash=3.0, crease=5.0, flick=3.4),
    "doe": dict(w=27, hu=12.0, hl=7.6, slant=1.6, r=10.6, lid=0, lash=3.6, crease=5.2, flick=5.6, lashes=3),
    "fierce_f": dict(w=28, hu=10.6, hl=6.0, slant=3.4, r=9.8, lid=.08, lash=3.7, crease=5.0, flick=6.6, lashes=2),
    "big": dict(w=25, hu=13.6, hl=10.0, slant=0, r=11.8, lid=0, lash=3.0, crease=0, flick=2.4),
    "round": dict(w=24, hu=10.2, hl=7.6, slant=0, r=9.0, lid=.04, lash=2.8, crease=4.0, flick=2.4),
}


def eye_params(preset="sleepy", **over):
    """Merge an EYE_PRESETS entry with overrides (w, hu, hl, slant, r, lid, lash, crease, flick, lashes, bags,
    sclera, rx)."""
    p = dict(EYE_PRESETS[preset])
    p.update(over)
    return p


def _eye_geom(Pm, mode):
    w, hu, hl, sl, r, lid = Pm["w"], Pm["hu"], Pm["hl"], Pm["slant"], Pm["r"], Pm["lid"]
    ri = r
    if mode == "half":
        lid = min(.74, max(lid + .3, .52))
    elif mode == "wide":
        lid, hu, hl, ri = 0, hu * 1.38, hl * 1.5, r * .7
    elif mode == "pin":
        lid, hu, hl, ri = 0, hu * 1.36, hl * 1.42, r * .44
    elif mode == "dead":
        lid = lid + .1
    hue = max(1.6, hu * (1 - lid))
    P0, P3 = (0.0, .6), (w, -sl)
    up = (P0, (w * .15, -hue * .9 + .6), (w * .6, -hue * 1.12 - sl * .85), P3)
    lo = (P3, (w * .84, hl * .64 - sl * .5), (w * .33, hl * 1.08), P0)
    return w, hu, hl, sl, ri, hue, up, lo


def _y_on(curve, x, lower=False):
    pts = cubic_pts(*curve, n=24)
    best = min(pts, key=lambda p: abs(p[0] - x))
    return best[1]


def eye(side, Pm, x, y, iris="#8a8f9e", mode="normal", look=(0, 0), glow=None, hl=True, sk=None, L=None,
        welling=False, sclera="#f4f1f1", lash_col=LINE):
    """One manhwa eye. side=+1 viewer right. (x, y) = inner corner. Pm = eye_params(...).
    mode: normal|wide|pin|half|closed|dead. look=(dx,dy) pupil offset in viewer space."""
    L = L or LIT_DEFAULTS
    sk = sk or skin_tones("#f0dccd", L)
    w, hu, hl_, sl, ri, hue, up, lo = _eye_geom(Pm, mode)
    out = []
    crease_col = mix(LINE, sk["o"], .5)
    if mode == "closed":
        c = [(-1, 1.2), (w * .3, hl_ * .62), (w * .68, hl_ * .52 - sl * .6), (w + 1.2, -sl * .5 + .8)]
        c2 = spline_pts(c, n=6) + [(w + Pm["flick"] * .8, -sl * .3 + 2.6)]
        m = len(c2) - 1
        ws = [Pm["lash"] * .9 * (.35 + .65 * math.sin(math.pi * min(1, i / m * 1.05)) ** .5) for i in range(m + 1)]
        ws[-1] = 0
        out.append(P(ribbon(c2, ws, -.2), lash_col))
        for k in (.62, .82):
            p = cubic(c[0], c[1], c[2], c[3], k) if False else c2[int(k * m)]
            out.append(tline([p, (p[0] + 1.8, p[1] + 3.6)], 1.2, lash_col, "tail"))
        if Pm.get("crease", 0):
            out.append(tline([(w * .12, -hu * .42), (w * .5, -hu * .72 - sl * .5), (w * .92, -hu * .42 - sl)], 1.0, crease_col, op=.8))
    else:
        opening = f"M {fmt(up[0])} C {fmt(up[1])} {fmt(up[2])} {fmt(up[3])} C {fmt(lo[1])} {fmt(lo[2])} {fmt(lo[3])} Z"
        lx = look[0] * side
        icx = w * .53 + lx
        ylo, yup = _y_on(lo, icx), _y_on(up, icx)
        if mode in ("wide", "pin"):
            icy = (ylo + yup) / 2 + look[1] * .7
        else:
            icy = ylo + ri * .1 - ri + look[1] * .6
        rx_ = ri * Pm.get("rx", .88)
        inner = []
        if glow:  # light spilling from the iris: tight halo around the eye, brightest at the iris
            out.append(E(icx, icy, rx_ * 2.0, ri * 1.5, glow, op=.28, flt="blur6"))
            out.append(E(icx, icy, rx_ * 1.25, ri * 1.1, light(glow, .3), op=.3, flt="blur2"))
        inner.append(P(opening, tint(sclera, L, .6)))
        inner.append(P(f"M {fmt(up[0])} C {fmt(up[1])} {fmt(up[2])} {fmt(up[3])} L {w + 2},{-sl + 3.5} "
                       f"C {fmt(vadd(up[2], (0, 3.6 + hu * .22)))} {fmt(vadd(up[1], (0, 3.6 + hu * .22)))} -2,{4.6} Z",
                       mix(sk["o"], "#2a1e3a", .25), op=.42))
        gid = uid("ig")
        if mode == "dead":
            ic = mix(iris, "#2c2a34", .55)
            inner.append(E(icx, icy, rx_, ri, ic) + E(icx, icy, ri * .42, ri * .48, mix(ic, "#0c0a10", .55), op=.8))
            inner.append(E(icx, icy, rx_, ri, "none", stroke=dark(ic, .5), sw=1.0))
            inner.append(E(icx, icy - ri * .55, rx_ * 1.1, ri * .55, "#000000", op=.3))
        elif mode == "pin":
            inner.append(E(icx, icy, rx_, ri, light(glow or iris, .2), stroke=dark(glow or iris, .55), sw=.9))
            inner.append(C(icx, icy, max(.9, ri * .22), "#100a14"))
            if hl:
                inner.append(C(icx - ri * .3 * side * side, icy - ri * .35, max(.6, ri * .14), "#ffffff", op=.9))
        else:
            base = glow or iris
            if glow:
                stops = [(0, mix(glow, "#1c0c34", .55), 1), (.5, glow, 1), (1, light(glow, .6), 1)]
                pup = mix(glow, "#150626", .7)
            else:
                stops = [(0, dark(iris, .62), 1), (.45, iris, 1), (1, light(iris, .32), 1)]
                pup = dark(iris, .8)
            out.append(f"<defs>{lin(gid, stops)}</defs>")
            inner.append(E(icx, icy, rx_, ri, f"url(#{gid})"))
            # radial fibres + lower refraction crescent
            fib = []
            for k in range(6):
                a = math.radians(30 + k * 24)
                fib.append(taper([(icx + math.cos(a) * ri * .45, icy + math.sin(a) * ri * .5),
                                  (icx + math.cos(a) * rx_ * .9, icy + math.sin(a) * ri * .9)], .7, "lens", k=4))
            inner.append(P("".join(fib), light(base, .45), op=.45))
            inner.append(P(f"M {icx - rx_ * .78:.1f},{icy + ri * .32:.1f} Q {icx:.1f},{icy + ri * 1.12:.1f} {icx + rx_ * .78:.1f},{icy + ri * .32:.1f} "
                           f"Q {icx:.1f},{icy + ri * .78:.1f} {icx - rx_ * .78:.1f},{icy + ri * .32:.1f} Z", light(base, .5), op=.55))
            inner.append(E(icx, icy - ri * .04, ri * .34, ri * .42, pup))
            inner.append(E(icx, icy, rx_, ri, "none", stroke=dark(base, .6), sw=1.0))
            if glow:
                inner.append(E(icx, icy + ri * .35, rx_ * .7, ri * .42, light(glow, .55), op=.65, flt="glow"))
            # soft reflected light pooling in the lower iris (kept even with hl=False, so dead eyes stay alive-looking)
            inner.append(E(icx, icy + ri * .5, rx_ * .62, ri * .34, light(base, .62), op=.42 if hl else .26, flt="blur2"))
            if hl:
                hx, hy = icx - ri * .34 * side, max(icy - ri * .4, yup + ri * .34)  # stays below a heavy lid
                inner.append(E(hx, hy, ri * .29, ri * .23, "#ffffff", op=.98, rot=-25 * side))
                inner.append(C(icx + ri * .42 * side, icy + ri * .36, ri * .12, "#ffffff", op=.85))
                inner.append(C(hx + ri * .3 * side, hy - ri * .02, ri * .07, "#ffffff", op=.8))
            if welling:
                inner.append(C(icx + ri * .05 * side, icy + ri * .62, ri * .09, "#ffffff", op=.95))
                inner.append(C(icx - ri * .5 * side, icy + ri * .5, ri * .07, "#ffffff", op=.9))
                inner.append(tline([(icx - rx_ * .7, icy + ri * .78), (icx, icy + ri * .62), (icx + rx_ * .7, icy + ri * .78)], 1.2, "#eaf6ff", op=.8))
        out.append(clip_to(opening, "".join(inner)))
        # ink: lash line along the upper lid with an outward flick
        upc = cubic_pts(*up, n=14)
        tan = vnorm(vsub(up[3], up[2]))
        fl = Pm["flick"]
        f1 = vadd(up[3], (tan[0] * fl * .5 + fl * .25, tan[1] * fl * .5 + fl * .02))
        f2 = vadd(up[3], (fl * 1.0, fl * .2))
        c2 = upc + [f1, f2]
        m = len(upc) - 1
        ws = []
        for i in range(len(c2)):
            if i <= m:
                t = i / m
                ws.append(Pm["lash"] * (.3 + .7 * min(1, (t / .55)) ** .8))
            else:
                ws.append(Pm["lash"] * (.62 if i == m + 1 else 0))
        thick = 1.0 if mode != "half" else 1.12
        out.append(P(ribbon(c2, [v * thick for v in ws], -.55), lash_col))
        # outer corner hook down into the lower lid
        loc = cubic_pts(*lo, n=12)
        out.append(tline(loc[:4], Pm["lash"] * .62, lash_col, "tail"))
        # lower lid: thin broken line
        out.append(tline(loc[4:8], 1.05, mix(lash_col, sk["o"], .5), op=.9))
        out.append(tline(loc[8:11], .8, mix(lash_col, sk["o"], .62), op=.7))
        if Pm.get("lashes"):
            for k in range(Pm["lashes"]):
                p = c2[m - 1 + k] if m - 1 + k < len(c2) else c2[-1]
                out.append(tline([p, (p[0] + 3.5 + k, p[1] - 3 + k * 1.6)], 1.3, lash_col, "tail"))
        # crease
        if Pm.get("crease", 0):
            cr = Pm["crease"] * (1.25 if mode == "half" else 1.0)
            cpts = [vadd(p, (0, -cr - (1.2 if mode == "wide" else 0))) for p in upc[3:13]]
            out.append(tline(cpts, 1.0, crease_col, op=.85))
        if welling:
            out.append(tline(loc[2:11], 1.6, "#d6efff", op=.9) + C(loc[6][0], loc[6][1] - .6, 1.2, "#ffffff", op=.95))
        if Pm.get("bags", 0):  # soft tired shadow under the eye: a blurred gradient, never a carved line
            b = Pm["bags"]
            mid = loc[6]
            out.append(E(mid[0], mid[1] + 4.5, w * .36, 3.6, mix(sk["o"], "#5a4470", .3), op=.28 * b, flt="blur2"))
    tr = f"translate({x:.1f},{y:.1f}) scale({side},1)"
    return f'<g transform="{tr}">{"".join(out)}</g>'


def eye_pair(F, Pm, X, sk, L, iris, sclera="#f4f1f1", dx=0.0, dy=0.0):
    """Both eyes on F's eye line using expr X (eyes, look, glow, hl, welling)."""
    return "".join(eye(s, Pm, s * (F["ix"] + dx), F["eye_y"] + dy, iris, X["eyes"], X["look"], X["glow"], X["hl"],
                       sk, L, X.get("welling"), sclera) for s in (-1, 1))


# =================================================================== brows / nose / mouth
BROW_KINDS = {  # inner dy, outer dy, arch, thickness k
    "flat": (0.0, 0.0, 1.0, 1.0),
    "soft": (-1.5, .8, 2.6, .9),
    "worried": (-6.5, 2.2, -1.2, .92),
    "sharp": (2.0, -2.6, 2.4, 1.0),
    "angry": (6.4, -3.4, .6, 1.12),
    "up": (-6.0, -4.2, 4.0, .9),
}


def brow(side, Pm, x, y, kind="flat", col="#1a1820", th=3.2, length=1.0, gap=8.0, halo=None, halo_w=1.6):
    """One brow over the eye whose inner corner is at (x, y). kind in BROW_KINDS.
    halo: a colour (usually skin base) stroked around the brow so it reads through dark bangs."""
    di, do, arch, tk = BROW_KINDS.get(kind, BROW_KINDS["flat"])
    w, hu, sl = Pm["w"], Pm["hu"], Pm["slant"]
    by = -(hu * .86 + gap)
    x0, x1 = -3.0, (w + 5) * length
    y0, y1 = by + di, by - sl * .6 + do
    mid = ((x0 + x1) / 2, (y0 + y1) / 2 - arch)
    pts = [(x0, y0), (x0 + 5, y0 + (1.4 if kind == "worried" else .2)), mid, (x1, y1)]
    if kind == "angry":
        pts = [(x0, y0), (x0 + 6, y0 - 1.5), mid, (x1, y1)]
    shape = taper(pts, th * tk, lambda t: (1 - t) ** .75 * min(1.0, (t + .2) / .3))
    out = ""
    if halo:
        out += P(shape, halo, stroke=halo, sw=halo_w * 2, op=.92)
    out += P(shape, col)
    if kind == "angry" and side < 0:
        out += tline([(x0 - 4, y0 - 3), (x0 - 5.5, y0 + 4)], 1.1, col, op=.6)
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({side},1)">{out}</g>'


def brow_pair(F, Pm, kind, col, th=3.2, length=1.0, gap=8.0, dy=0.0, halo=None, halo_w=1.6):
    """Both brows; see brow()."""
    return "".join(brow(s, Pm, s * F["ix"], F["eye_y"] + dy, kind, col, th, length, gap, halo, halo_w) for s in (-1, 1))


def nose(F, sk, L, size=1.0, bridge=True, dx=0.0):
    """Minimal manhwa nose: side-plane wedge on the shaded side, cast shadow under the tip, tiny tip mark."""
    ny = F["nose"]
    nb = F["eye_y"] + 9
    s = size
    o = []
    if bridge:
        o.append(tline([(2.4 * s + dx, nb + 2), (4.4 * s + dx, ny - 8 * s), (6.6 * s + dx, ny - 1.5 * s)], 3.4 * s, sk["s"], bias=-.3))
    o.append(P(f"M {-1.5 * s + dx:.1f},{ny + 1.6 * s:.1f} Q {3 * s + dx:.1f},{ny + 3.6 * s:.1f} {8.4 * s + dx:.1f},{ny + .4 * s:.1f} "
               f"Q {6 * s + dx:.1f},{ny + 5.4 * s:.1f} {.5 * s + dx:.1f},{ny + 5 * s:.1f} Z", sk["s"], op=.8))
    o.append(tline([(-3.4 * s + dx, ny + .2 * s), (-.6 * s + dx, ny + 1.9 * s), (3.4 * s + dx, ny + 1.4 * s)], 1.35 * s, sk["ln"], op=.9))
    o.append(tline([(-1.2 * s + dx, nb + 8), (-1.6 * s + dx, ny - 7 * s)], 1.3 * s, sk["h"], op=.55))
    o.append(C(-1.6 * s + dx, ny - 2.4 * s, 1.15 * s, sk["h"], op=.75))
    return "".join(o)


MOUTHS = ("flat", "frown", "smile", "smirk", "tiny", "open", "cough", "o", "grit", "sob")


def mouth(mode, F, sk, L, w=1.0, dx=0.0, dy=0.0, lip_shadow=True):
    """Mouth at F['mouth'] (y). mode in MOUTHS. w scales the width."""
    my = F["mouth"] + dy
    k = w
    ln = mix(LINE, sk["o"], .3)
    inside = mix("#1e0a12", L["shade"], .2)
    tongue = mix(mix("#b0505c", sk["o"], .35), L["shade"], .1)
    o = []

    def X(v):
        return v * k + dx

    lowsh = tline([(X(-5), my + 5.4), (X(0), my + 6.4), (X(5), my + 5.4)], 2.3, sk["s"], op=.5) if lip_shadow else ""
    if mode == "flat":
        o.append(tline([(X(-9), my), (X(-3), my + .5), (X(3), my + .5), (X(9), my - .2)], 1.9, ln))
        o.append(lowsh)
    elif mode == "frown":
        o.append(tline([(X(-9.5), my + 2.4), (X(-4), my - .2), (X(0), my - .7), (X(4), my - .2), (X(9.5), my + 2.4)], 1.9, ln))
        o.append(lowsh)
    elif mode == "smile":
        o.append(tline([(X(-11), my - 3.4), (X(-5.5), my + 1.4), (X(0), my + 2.6), (X(5.5), my + 1.4), (X(11), my - 3.4)], 2.0, ln))
        o.append(tline([(X(-11.2), my - 4), (X(-11.6), my - 1)], .9, ln, op=.7) + tline([(X(11.2), my - 4), (X(11.6), my - 1)], .9, ln, op=.7))
        o.append(tline([(X(-4), my + 6.6), (X(0), my + 7.4), (X(4), my + 6.6)], 2, sk["s"], op=.45))
    elif mode == "smirk":
        o.append(tline([(X(-8.5), my + .8), (X(-1), my + 1.2), (X(6), my - .3), (X(10.8), my - 3.4)], 1.9, ln))
        o.append(tline([(X(11.5), my - 4.6), (X(12.2), my - 1.6)], .9, ln, op=.7))
        o.append(lowsh)
    elif mode == "tiny":
        o.append(tline([(X(-4.6), my), (X(0), my + .4), (X(4.6), my)], 1.6, ln))
        o.append(tline([(X(-3), my + 4.6), (X(0), my + 5.2), (X(3), my + 4.6)], 1.8, sk["s"], op=.45))
    elif mode in ("open", "cough", "sob", "o"):
        if mode == "open":
            top = [(X(-10.5), my - 1.5), (X(0), my - 3), (X(10.5), my - 1.5)]
            bot = [(X(10.5), my - 1.5), (X(8), my + 8.4), (X(0), my + 11.6), (X(-8), my + 8.4)]
        elif mode == "cough":
            top = [(X(-13.5), my - 3.5), (X(0), my - 6.4), (X(13.5), my - 3.5)]
            bot = [(X(13.5), my - 3.5), (X(12), my + 10), (X(0), my + 17.5), (X(-12), my + 10)]
        elif mode == "sob":
            top = [(X(-11.5), my + 1.5), (X(-6.5), my - 2.6), (X(-2), my - .6), (X(2), my - 3.2), (X(6.6), my - 1), (X(11.5), my + 1.8)]
            bot = [(X(11.5), my + 1.8), (X(7), my + 8.2), (X(0), my + 9.6), (X(-7), my + 8)]
        else:
            top = [(X(-5), my + 1), (X(0), my - 3.8), (X(5), my + 1)]
            bot = [(X(5), my + 1), (X(3.6), my + 6.8), (X(0), my + 8.2), (X(-3.6), my + 6.8)]
        shape = spline(top + bot[1:], closed=True, corners=(0, len(top) - 1))
        inner = [P(shape, inside)]
        if mode != "o":
            inner.append(E(X(0), bot[2][1] - .6, 7 * k, 4.2, tongue) + E(X(-1.5), bot[2][1] - 2.4, 2.6 * k, 1.1, light(tongue, .25), op=.6))
            if mode in ("open", "cough"):
                inner.append(P(spline([(X(-8), top[0][1] - 1), (X(0), top[1][1] - 1), (X(8), top[-1][1] - 1)]) +
                               f" L {X(8):.1f},{top[-1][1] + 2.2:.1f} Q {X(0):.1f},{top[1][1] + 3.1:.1f} {X(-8):.1f},{top[0][1] + 2.2:.1f} Z", "#f2eeee", op=.92))
        o.append(clip_to(shape, "".join(inner)))
        o.append(P(shape, stroke=ln, sw=1.2))
        o.append(tline(top, 2.0, LINE, "brush"))
        o.append(tline([(X(-5), bot[2][1] + 4.2), (X(0), bot[2][1] + 5), (X(5), bot[2][1] + 4.2)], 2.2, sk["s"], op=.5))
        if mode == "cough":
            o.append(tline([(X(-13.5), my - 4.5), (X(-14.8), my - .5)], 1, ln, op=.7) + tline([(X(13.5), my - 4.5), (X(14.8), my - .5)], 1, ln, op=.7))
        if mode == "sob":
            o.append(tline([(X(-12.5), my + 2), (X(-13.6), my + 5.4)], 1, ln, op=.7) + tline([(X(12.5), my + 2.4), (X(13.6), my + 5.8)], 1, ln, op=.7))
    elif mode == "grit":
        top = [(X(-12), my - 2.2), (X(0), my - 3.4), (X(12), my - 2.2)]
        bot = [(X(12), my - 2.2), (X(11), my + 4.4), (X(0), my + 5.4), (X(-11), my + 4.4)]
        shape = spline(top + bot[1:], closed=True, corners=(0, 2))
        teeth = P(shape, "#f2eeee") + tline([(X(-11), my + 1.2), (X(0), my + .8), (X(11), my + 1.2)], 1.0, "#8a8090")
        for tx in (-8, -4, 0, 4, 8):
            teeth += tline([(X(tx), my - 2.4), (X(tx + .3), my + 4.6)], .7, "#9a90a0", op=.6)
        o.append(clip_to(shape, teeth) + P(shape, stroke=LINE, sw=1.4))
        o.append(tline([(X(-13.4), my - 3.4), (X(-14.4), my + 1)], 1, ln, op=.75) + tline([(X(13.4), my - 3.4), (X(14.4), my + 1)], 1, ln, op=.75))
        o.append(tline([(X(-5), my + 9), (X(0), my + 9.8), (X(5), my + 9)], 2.2, sk["s"], op=.5))
    return "".join(o)


def mouth_corner(mode, F, w=1.0, side=1):
    """(x, y) of a mouth corner - where sludge or drool starts."""
    half = {"cough": 12.5, "grit": 12, "sob": 11.5, "open": 9, "o": 4.4, "tiny": 4.6, "smile": 10.5}.get(mode, 9)
    dyc = {"cough": -1, "smile": -2.4, "sob": 2, "frown": 2.2}.get(mode, 0)
    return (side * half * w, F["mouth"] + dyc)


# =================================================================== expression extras
def sweat(x, y, s=1.0, col="#dff2ff"):
    """Sweat bead (plus a smaller one) at (x, y)."""
    d = "M 0,-7 C 2,-3 5.6,1 5.6,4.6 C 5.6,8.2 3,10.2 0,10.2 C -3,10.2 -5.6,8.2 -5.6,4.6 C -5.6,1 -2,-3 0,-7 Z"
    one = P(d, col, stroke="#6f9cc6", sw=1.1) + E(-2, 4.6, 1.6, 2.6, "#ffffff", op=.95) + P("M 2.8,6.5 Q 3.6,4 2.6,2", stroke="#9cc4e6", sw=.9)
    return G(one, x, y, s) + G(one, x + 7 * s, y + 15 * s, s * .55)


def tears(F, Pm, side, sk, amount=1.0):
    """A tear stream from the outer lower lid down the cheek, ending in a drop."""
    x0 = side * (F["ix"] + Pm["w"] * .72)
    y0 = F["eye_y"] + Pm["hl"] * .7
    pts = [(x0, y0), (x0 + side * 1.6, y0 + 12), (x0 + side * .6, y0 + 26 * amount), (x0 - side * 1.4, y0 + 40 * amount)]
    end = pts[-1]
    st = taper(pts, 4.2, lambda t: .55 + .45 * t)
    o = P(st, "#bfe6ff", op=.82) + tline([vadd(p, (-side * .6, 0)) for p in pts[:3]], 1.2, "#ffffff", op=.85)
    o += P(f"M {end[0] - 3.4:.1f},{end[1]:.1f} Q {end[0]:.1f},{end[1] + 9:.1f} {end[0] + 3.4:.1f},{end[1]:.1f} Z", "#bfe6ff", op=.9)
    o += C(end[0] - side * .8, end[1] + 2.4, 1.2, "#ffffff", op=.9)
    return o


def blush(F, sk, strength=1.0, dy=0.0):
    """Soft cheek blush + three hatch lines per cheek."""
    o = []
    y = F["eye_y"] + 18 + dy
    for s in (-1, 1):
        cx = s * (F["ix"] + 15)
        o.append(E(cx, y, 13, 5.8, sk["blush"], op=.36 * strength, flt="blur2"))
        for k in range(3):
            x = cx - 6 + k * 5
            o.append(tline([(x + 1.6, y - 3), (x - 1.4, y + 2.6)], 1.1, mix(sk["blush"], "#b0303a", .35), op=.6 * strength))
    return "".join(o)


def freckles(F, seed=12, n=9, col="#b8623a", spread=1.0):
    """Freckles over the nose bridge and cheeks."""
    rnd = random.Random(seed)
    o = []
    for s in (-1, 1):
        for _ in range(n):
            x = s * rnd.uniform(6, 30) * spread
            y = F["eye_y"] + rnd.uniform(14, 26) - abs(x) * .12
            o.append(C(x, y, rnd.uniform(.7, 1.35), col, op=round(rnd.uniform(.55, .9), 2)))
    return "".join(o)


def droplet(x, y, r=2.4, col="#e8f2ff"):
    """One water droplet with highlight (for wet)."""
    return (P(f"M {x:.1f},{y - r * 1.6:.1f} C {x + r * .5:.1f},{y - r * .6:.1f} {x + r:.1f},{y:.1f} {x + r:.1f},{y + r * .35:.1f} "
              f"A {r:.1f},{r:.1f} 0 0 1 {x - r:.1f},{y + r * .35:.1f} C {x - r:.1f},{y:.1f} {x - r * .5:.1f},{y - r * .6:.1f} {x:.1f},{y - r * 1.6:.1f} Z",
              col, op=.85, stroke=mix(col, "#4a6a9a", .5), sw=.6) + C(x - r * .35, y, r * .3, "#ffffff", op=.95))


def wet_skin(F, sk, seed=4):
    """Rain on the face: running water highlights and droplets."""
    rnd = random.Random(seed)
    o = [tline([(-36, 6), (-37.5, 24), (-34, 42)], 1.6, "#eef4ff", op=.6), tline([(31, 2), (33, 20), (30.5, 36)], 1.4, "#eef4ff", op=.5),
         tline([(-10, 44), (-9.5, 54), (-11, 60)], 1.2, "#eef4ff", op=.55)]
    for _ in range(5):
        o.append(droplet(rnd.uniform(-34, 34), rnd.uniform(-20, 60), rnd.uniform(1.4, 2.4)))
    return "".join(o)


def sludge(x, y, length=24, col="#0b0710", side=1):
    """Thin black drip from a lip corner at (x, y)."""
    pts = [(x, y), (x + side * 1.2, y + length * .35), (x + side * .4, y + length * .7), (x + side * 1.4, y + length)]
    o = P(taper(pts, 3.0, lambda t: .7 + .3 * math.sin(math.pi * t)), col)
    o += C(pts[-1][0], pts[-1][1] + 1.2, 2.6, col)
    o += tline([vadd(p, (-side * .5, 0)) for p in pts[1:3]], .8, "#6a5a7a", op=.7)
    return o


def glow_cracks(x, y, size=30, seed=7, col=UNDERTOW, n=3, crust="#6a5e58", base=0.0, spread=math.tau, op=1.0):
    """Dry-mud cracks leaking violet light (Wren family `cracks`). A faint crust patch with branching,
    tapered glowing fissures (white-hot core)."""
    rnd = random.Random(seed)
    segs = []

    def branch(p, ang, l, depth, w):
        if depth == 0 or l < 3:
            return
        pts = [p]
        for _ in range(3):
            ang += rnd.uniform(-.55, .55)
            p = (p[0] + math.cos(ang) * l / 3, p[1] + math.sin(ang) * l / 3)
            pts.append(p)
        segs.append((pts, w))
        if rnd.random() < .85:
            branch(p, ang + rnd.uniform(-.9, .9), l * .62, depth - 1, w * .7)
        if rnd.random() < .55:
            q = pts[1]
            branch(q, ang + rnd.choice((-1, 1)) * rnd.uniform(.7, 1.3), l * .45, depth - 1, w * .6)

    for i in range(n):
        branch((x, y), base + spread * i / n + rnd.uniform(-.3, .3), size * rnd.uniform(.6, 1.0), 3, 2.0)
    crust_shape = spline([(x + math.cos(a) * size * rnd.uniform(.55, .85), y + math.sin(a) * size * rnd.uniform(.45, .7))
                          for a in [k * math.tau / 7 for k in range(7)]], closed=True)
    o = [P(crust_shape, crust, op=.22 * op, flt="blur2")]
    # one path per pass (all fissures as subpaths): a handful of elements instead of dozens
    halo = P("".join(taper(p, w * 2.6, "lens", k=4) for p, w in segs if w > 1.0), col)
    core = P("".join(taper(p, w, "lens", k=4) for p, w in segs), light(col, .35))
    white = P("".join(taper(p, w * .38, "lens", k=4) for p, w in segs if w > 1.3), "#ffffff")
    o.append(f'<g opacity="{.55 * op:.2f}" filter="url(#blur2)">{halo}</g>')
    o.append(f'<g opacity="{op}" filter="url(#glow)">{core}{white}</g>')
    return "".join(o)


# =================================================================== hair
class Clump:
    """A tapered hair clump. d = closed path; spine/hw/nrm = centre line, half widths, normals."""

    def __init__(self, d, spine, hw, root, tip, w):
        self.d, self.spine, self.hw, self.root, self.tip, self.w = d, spine, hw, root, tip, w
        self.nrm = _normals(spine)


def clump(root, tip, w, bend=0.0, curl=0.0, belly=.3, skew=0.0, exp=.85, n=12, wet=False, cap=.35):
    """Pointed hair clump from root to tip. bend: sideways bow (fraction of length, + bows toward
    vperp(dir)); curl: extra hook near the tip; skew: >0 fattens the +normal side; wet: thinner, droopier."""
    if wet:
        w, belly, exp = w * .74, belly * .4, .68
        tip = (tip[0] + (tip[0] - root[0]) * .02, tip[1] + abs(tip[1] - root[1]) * .07 + 2)
    Ln = dist(root, tip)
    dv = vnorm(vsub(tip, root))
    nv = vperp(dv)
    c1 = vadd(vadd(root, vmul(dv, Ln / 3)), vmul(nv, bend * Ln))
    c2 = vadd(vadd(tip, vmul(dv, -Ln / 3)), vmul(nv, (bend + curl) * Ln))
    spine = cubic_pts(root, c1, c2, tip, n)
    hw = [w / 2 * (1 - i / n) ** exp * (1 + belly * math.sin(math.pi * i / n)) for i in range(n + 1)]
    ns = _normals(spine)
    left = [vadd(p, vmul(q, h * (1 + skew))) for p, q, h in zip(spine, ns, hw)]
    right = [vsub(p, vmul(q, h * (1 - skew))) for p, q, h in zip(spine, ns, hw)]
    back = vsub(root, vmul(dv, w * cap))
    keep = sorted(set(list(range(0, n - 2, 2)) + [n - 2, n - 1, n]))  # coarser outline, sharp tip kept
    L_, R_ = [left[i] for i in keep], [right[i] for i in keep]
    poly = L_ + R_[::-1][1:] + [back]
    d = spline(poly, closed=True, corners=(len(L_) - 1,))
    return Clump(d, spine, hw, root, tip, w)


def clump_edges(cl, col=LINE, w=1.3, span=(.3, 1.0), sides=(1, -1), op=1.0):
    """Tapered separation lines along a clump's edges, from `span[0]` of its length to the tip:
    thin where the clump merges into the mass, strongest near the tip (the manhwa way to split clumps)."""
    n = len(cl.spine) - 1
    i0 = int(span[0] * n)
    o = []
    for sd in sides:
        pts = [vadd(cl.spine[i], vmul(cl.nrm[i], cl.hw[i] * sd)) for i in range(i0, n + 1)]
        o.append(P(taper(pts, w, lambda t: min(1.0, t * 1.6) ** .8 * (1 - t * .55), k=6), col, op=op))
    return "".join(o)


def hair_layer(clumps, fill, line_w=1.25, sil_w=2.4, shadow=None, edge=(3.5, 4.5), line=LINE, span=(.3, 1.0), full=False):
    """Draw clumps back-to-front: silhouette pass (sil_w), fills, per-clump cel shadow (crescent toward
    `edge`, colour `shadow`), then tapered partial edge lines (clump_edges). full=True strokes every
    clump outline instead (use only for small isolated pieces)."""
    ds = [c.d for c in clumps]
    o = [outline(ds, sil_w / 2) if sil_w else ""]
    for c in clumps:
        f = fill(c) if callable(fill) else fill
        o.append(P(c.d, f))
        if shadow:
            o.append(clip_to(c.d, P(c.d, shadow) + G(P(c.d, f), -edge[0], -edge[1])))
        if full:
            o.append(P(c.d, stroke=line, sw=line_w))
        else:
            o.append(clump_edges(c, line, line_w * 1.15, span))
    return "".join(o)


def clump_strands(cl, col, offs=(-.35, .3), w=.85, span=(.12, .78), op=.9):
    """2-4 thin tapered strand lines inside a clump, following its spine."""
    n = len(cl.spine) - 1
    i0, i1 = int(span[0] * n), max(int(span[0] * n) + 2, int(span[1] * n))
    o = []
    for k, f in enumerate(offs):
        pts = [vadd(cl.spine[i], vmul(cl.nrm[i], cl.hw[i] * f)) for i in range(i0, i1 + 1)]
        o.append(tline(pts, w * (1 - .15 * k), col, op=op))
    return "".join(o)


def angel_ring(cx, cy, rx, ry, a0, a1, n, length, width, col, flow=None, seed=3, op=.9, jag=.45, band=True):
    """Broken angel-ring highlight: a zig-zag band of lens slivers along an elliptical arc (degrees, SVG
    angles: a0=200, a1=340 spans the top) aligned with the hair flow (radial from `flow`). A soft band
    unifies them. Clip it to the hair mass."""
    rnd = random.Random(seed)
    flow = flow or (cx, cy + ry * .4)
    o = []
    if band:
        arc = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in
               [a0 + (a1 - a0) * k / 12 for k in range(13)]]
        o.append(tline(arc, length * .5, col, "lens", op=.22))
    sl = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * (i + .5) / n + rnd.uniform(-.35, .35) * (a1 - a0) / n)
        p = (cx + rx * math.cos(a), cy + ry * math.sin(a))
        dv = vnorm(vsub(p, flow))
        L1 = length * rnd.uniform(1 - jag, 1 + jag * .7)
        off = rnd.uniform(-.3, .3) * length
        a_ = vadd(p, vmul(dv, -L1 * .55 + off))
        b_ = vadd(p, vmul(dv, L1 * .45 + off))
        sl.append(taper([a_, lerp(a_, b_, .5), b_], width * rnd.uniform(.6, 1.2), "lens", k=5))
    o.append(P("".join(sl), col))  # every sliver is a subpath of one element
    return f'<g opacity="{op}">{"".join(o)}</g>'


def hair_cast(ds, onto_d, col, offset=(3, 7), op=.85):
    """Shadow that bangs (ds) cast onto the forehead (onto_d)."""
    return cast_shadow(ds, onto_d, offset, col, op)


def wet_tips(clumps, seed=8, col="#dfeaff", every=2):
    """Droplets hanging from clump tips (wet hair)."""
    rnd = random.Random(seed)
    o = []
    for i, c in enumerate(clumps):
        if i % every == 0 and c.tip[1] > -40:
            o.append(droplet(c.tip[0], c.tip[1] + 3.5, rnd.uniform(1.4, 2.2), col))
    return "".join(o)


def wet_streaks(clumps, col="#d8e4ff", seed=5, op=.7):
    """Sharp specular streaks along clumps (wet hair shine)."""
    rnd = random.Random(seed)
    o = []
    for c in clumps:
        if c.w < 10:
            continue
        n = len(c.spine) - 1
        a, b = int(n * rnd.uniform(.15, .3)), int(n * rnd.uniform(.45, .65))
        f = rnd.uniform(-.3, .2)
        o.append(taper([vadd(c.spine[i], vmul(c.nrm[i], c.hw[i] * f)) for i in range(a, b + 1)], 1.3, "lens", k=5))
    return P("".join(o), col, op=op) if o else ""


# =================================================================== figure: skeleton
def ik2(a, c, l1, l2, bend=1):
    """Two-bone IK: joint between a and c for bone lengths l1, l2. bend=+1/-1 picks the side
    (the joint goes toward vperp(c-a) * bend)."""
    d = dist(a, c)
    d = max(1e-3, min(d, l1 + l2 - 1e-3))
    x = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0.0, l1 * l1 - x * x))
    dv = vnorm(vsub(c, a))
    return vadd(vadd(a, vmul(dv, x)), vmul(vperp(dv), h * bend))


def stand_knee(hip, ankle, side, H, out=.03):
    """Knee of a front-view STANDING leg: on the hip-ankle line, nudged slightly OUTWARD
    (side -1 = viewer-left leg, +1 = viewer-right). Never bend a standing knee inward: knees
    knocking together reads as an awkward 'needs the bathroom' pose. In a front view the extra
    bone length of a relaxed leg is foreshortening toward the viewer, not a sideways bend."""
    m = lerp(hip, ankle, .5)
    return (m[0] + side * H * out, m[1])


def contrapposto(heads=7.5, top=18, ground=965, head_top=-108, head_crown=-72, head_chin=72, weight=-1, tilt=5.0,
                 sw=None, hw=None, shift=None, head_tilt=0.0, free_out=1.0):
    """Standing front-view contrapposto skeleton in the figure frame (soles on `ground`).
    weight=-1: weight on the viewer-left leg (that hip rises, that shoulder drops).
    Returns dict: hs (head scale for head(body=False)), head (head-frame origin), H (head height),
    crown, chin, pit, sh{-1,1}, chest_y, waist{-1,1}, navel, hip{-1,1} (joints), pelvis{-1,1} (outer hip),
    crotch, knee{-1,1}, ankle{-1,1}, toe_out{-1,1}, upper/fore/thigh/shin lengths, tilt_hip, tilt_sh."""
    hs = (ground - top) / ((head_crown - head_top) + heads * (head_chin - head_crown))
    H = (head_chin - head_crown) * hs
    crown = top + (head_crown - head_top) * hs
    sw = sw or H * .8
    hw = hw or H * .58
    shift = H * .1 if shift is None else shift
    w = weight
    f = -w
    th = math.radians(tilt)
    J = dict(hs=hs, H=H, crown=crown, weight=w, tilt_hip=tilt, tilt_sh=-tilt * .45, head_tilt=head_tilt)
    pit = (w * shift * .15, crown + 1.28 * H)
    J["chin"] = (pit[0] * .6, crown + H)
    J["head"] = (J["chin"][0], crown - head_crown * hs)
    J["pit"] = pit
    # shoulder line tilts opposite to the hip line: the weight-side shoulder drops
    shc = (pit[0] - w * H * .02, crown + 1.42 * H)
    dsh = sw * math.sin(math.radians(tilt * .45))
    J["sh"] = {s: (shc[0] + s * sw, shc[1] + (dsh if s == w else -dsh)) for s in (-1, 1)}
    J["chest_y"] = crown + 2.0 * H
    J["waist"] = {s: (w * shift * .45 + s * H * .48, crown + 2.78 * H + (-1 if s == w else 1) * H * .025) for s in (-1, 1)}
    J["navel"] = (w * shift * .55, crown + 3.0 * H)
    # the weight-side hip rises, the pelvis shifts over the standing leg
    hipc = (w * shift, crown + 3.62 * H)
    J["hip"] = {s: (hipc[0] + s * hw * .62, hipc[1] + (-1 if s == w else 1) * hw * .62 * math.sin(th)) for s in (-1, 1)}
    J["pelvis"] = {s: (J["hip"][s][0] + s * hw * .42, J["hip"][s][1] - H * .02) for s in (-1, 1)}
    J["crotch"] = (hipc[0] - w * H * .02, crown + 3.82 * H)
    J["thigh"], J["shin"] = H * 1.86, H * 1.82
    J["upper"], J["fore"] = H * 1.36, H * 1.0
    ankle_y = ground - .26 * H
    J["ankle"] = {w: (pit[0] + w * H * .1, ankle_y), f: (J["hip"][f][0] + f * H * .26 * free_out, ankle_y + H * .025)}
    J["knee"] = {w: stand_knee(J["hip"][w], J["ankle"][w], w, H, .012),
                 f: stand_knee(J["hip"][f], J["ankle"][f], f, H, .035)}
    J["toe_out"] = {w: .55, f: .85}
    return J


def arm_joints(J, side, wrist, bend=None):
    """Elbow for a hand placed at `wrist` (IK with J's bone lengths). bend picks the elbow side."""
    sh = J["sh"][side]
    b = bend if bend is not None else -side
    return ik2(sh, wrist, J["upper"], J["fore"], b)


# =================================================================== figure: limb contours
def limb(bones, out_prof, in_prof, side=1, cap_top=True, smooth=1.0):
    """Organic limb contour along a bone chain (list of joints, top -> bottom).
    out_prof / in_prof: [(u, w)] half-widths on the outer (away from body) / inner side, where
    u in [0, len(bones)-1] (segment index + fraction). side=+1 for limbs on the viewer's right.
    Returns dict d, outer, inner (point lists), axis(u)->point."""
    nseg = len(bones) - 1
    lens = [dist(bones[i], bones[i + 1]) for i in range(nseg)]

    def axis(u):
        i = min(int(u), nseg - 1)
        return lerp(bones[i], bones[i + 1], u - i)

    def tangent(u):
        i = min(int(u), nseg - 1)
        t = vnorm(vsub(bones[i + 1], bones[i]))
        f = u - i
        if f > .8 and i + 1 < nseg:
            t2 = vnorm(vsub(bones[i + 2], bones[i + 1]))
            t = vnorm(lerp(t, t2, (f - .8) / .4))
        elif f < .2 and i > 0:
            t0 = vnorm(vsub(bones[i], bones[i - 1]))
            t = vnorm(lerp(t0, t, .5 + f / .4))
        return t

    def side_pts(prof, sgn):
        pts = []
        for u, w in prof:
            t = tangent(u)
            nrm = vperp(t)  # for a downward bone this points to viewer-left
            o = vmul(nrm, -side * sgn * w)  # outer side = +x for side +1
            pts.append(vadd(axis(u), o))
        return pts

    outer = side_pts(out_prof, 1)
    inner = side_pts(in_prof, -1)
    poly = outer + inner[::-1]
    k = len(outer)
    corners = (k - 1, k) if not cap_top else (k - 1, k)
    d = spline(poly, closed=True, tension=smooth, corners=corners)
    return dict(d=d, outer=outer, inner=inner, axis=axis, tangent=tangent, bones=bones)


def _scale_prof(prof, k, add=0.0):
    return [(u, w * k + add) for u, w in prof]


ARM_OUT = [(0, 23), (.22, 25), (.44, 18.5), (.7, 17.5), (.94, 15), (1.0, 14.8), (1.18, 18.2), (1.45, 15.5), (1.8, 12), (2, 11)]
ARM_IN = [(.16, 13), (.42, 17), (.7, 16.5), (.95, 13.8), (1.1, 15.8), (1.3, 16.6), (1.65, 12.6), (2, 10.5)]
LEG_OUT = [(0, 34), (.1, 35), (.4, 30.5), (.8, 22), (1.0, 19), (1.18, 20.5), (1.34, 21.2), (1.62, 15.5), (1.88, 11.5), (1.95, 12.4), (2, 11.6)]
LEG_IN = [(0, 44), (.12, 37.5), (.32, 29.5), (.6, 21), (.84, 18.8), (1.0, 16.6), (1.2, 18.2), (1.42, 20.8), (1.7, 14), (1.86, 12.6), (2, 11)]


def arm(sh, el, wr, side=1, k=1.0, out=None, inn=None):
    """Bare arm contour with deltoid, biceps/triceps, elbow, forearm bulge and narrow wrist.
    k scales the widths (1.0 = slim teen male at figure scale). Returns limb dict + landmarks
    (shoulder, elbow, wrist, deltoid, forearm)."""
    A = limb([sh, el, wr], _scale_prof(out or ARM_OUT, k), _scale_prof(inn or ARM_IN, k), side)
    A.update(shoulder=sh, elbow=el, wrist=wr, deltoid=A["axis"](.22), forearm=A["axis"](1.25))
    return A


def leg(hip, kn, an, side=1, k=1.0, out=None, inn=None):
    """Bare leg contour: outer thigh sweep, adductors, knee, high outer / low inner calf, malleoli.
    Returns limb dict + knee/calf/ankle landmarks."""
    A = limb([hip, kn, an], _scale_prof(out or LEG_OUT, k), _scale_prof(inn or LEG_IN, k), side)
    A.update(hip=hip, knee=kn, ankle=an, calf=A["axis"](1.32))
    return A


def sleeve(sh, el, wr, side=1, k=1.0, ease=5.0, cuff=13.0, start=0.0, end=2.0):
    """Cloth sleeve over an arm: eased, smoothed widths, ending in a cuff of half-width `cuff`."""
    pro = [(0, 25), (.3, 24), (.7, 21), (1.0, 19), (1.35, 18), (1.75, cuff + 1), (2, cuff)]
    pin = [(.18, 16), (.5, 19), (.95, 17), (1.3, 16.5), (1.75, cuff), (2, cuff - .5)]
    pro = [(u, w * k + ease) for u, w in pro if start <= u <= end]
    pin = [(u, w * k + ease) for u, w in pin if start <= u <= end]
    if end < 2:
        pro.append((end, pro[-1][1]))
        pin.append((end, pin[-1][1]))
    return limb([sh, el, wr], pro, pin, side)


def ragged_limb(Lm, n=4, amp=9.0, seed=1):
    """Closed d of a limb/sleeve/trouser contour (dict from limb/sleeve/trouser_leg, usually with an
    `end` before the wrist/ankle) whose end is torn into jagged tongues along the limb direction."""
    rnd = random.Random(seed)
    a, b = Lm["outer"][-1], Lm["inner"][-1]
    t = vnorm(vsub(lerp(a, b, .5), lerp(Lm["outer"][-2], Lm["inner"][-2], .5)))
    pts = []
    for i in range(1, n * 2):
        p = lerp(a, b, i / (n * 2))
        dv = amp * rnd.uniform(.5, 1.2) if i % 2 else rnd.uniform(-1.5, 2.5)
        pts.append(vadd(p, vmul(t, dv)))
    poly = Lm["outer"] + pts + Lm["inner"][::-1]
    k = len(Lm["outer"])
    corners = tuple(range(k - 1, k + len(pts) + 1))
    return spline(poly, closed=True, corners=corners)


def trouser_leg(hip, kn, an, side=1, k=1.0, ease=4.0, hem=17.0, flare=0.0, end=2.0):
    """Trouser leg over a leg: straight-ish, eased, with a hem half-width `hem`. end < 2 stops it
    above the ankle (cropped / torn trousers - see ragged_limb)."""
    pro = [(0, 36), (.3, 31), (.8, 25), (1.0, 23), (1.4, 21), (1.9, hem + flare), (2, hem + flare)]
    pin = [(0, 44), (.12, 36), (.4, 25), (.9, 21), (1.0, 20), (1.4, 19), (1.9, hem), (2, hem)]
    pro = [(u, w * k + ease) for u, w in pro if u <= end]
    pin = [(u, w * k + ease) for u, w in pin if u <= end]
    if end < 2:
        pro.append((end, pro[-1][1]))
        pin.append((end, pin[-1][1]))
    return limb([hip, kn, an], pro, pin, side)


def torso_shape(J, ease=0.0, k=1.0, waist_k=1.0, hem_y=None, hem_flare=0.0, neck_w=None):
    """Torso contour: neck base, trapezius slope, shoulder cap (deltoid), armpit, ribcage, waist, iliac
    crest, hip (greater trochanter) and down to `hem_y` (default: just below the crotch).
    Uses a contrapposto() skeleton; ease widens it for clothing; k scales the chest width, waist_k the
    waist. hem_flare widens the hem (coats, tunics). Returns dict d, right, left (point lists), hem_y,
    armpit {+1,-1}, neck {+1,-1}."""
    H = J["H"]
    nw = neck_w or H * .165
    pit = J["pit"]
    hem_y = hem_y or J["crotch"][1] + H * .06
    side_pts = {}
    for s in (-1, 1):
        sh, wa, pe = J["sh"][s], J["waist"][s], J["pelvis"][s]
        e = ease
        wx = pit[0] + (wa[0] - pit[0]) * waist_k
        pts = [(pit[0] + s * (nw + e * .3), pit[1] - H * .3),
               (pit[0] + s * (nw + H * .2 + e * .5), sh[1] - H * .16 - e * .3),
               (sh[0] - s * (H * .04 - e * .5), sh[1] - H * .1 - e * .4),
               (sh[0] + s * (H * .14 + e), sh[1] + H * .1),
               (sh[0] - s * (H * .1 - e), sh[1] + H * .42),
               (sh[0] - s * (H * .15 - e), sh[1] + H * .86),
               (wx + s * e, wa[1]),
               (pe[0] - s * (H * .07 - e), pe[1] - H * .42),
               (pe[0] + s * e, pe[1] + H * .06)]
        if hem_y > pe[1] + H * .1:
            pts.append((pe[0] + s * (e + hem_flare * .5 - H * .01), (pe[1] + hem_y) / 2 + H * .08))
        pts.append((pe[0] + s * (e + hem_flare - H * .03), hem_y))
        side_pts[s] = [(pit[0] + (x - pit[0]) * k if 2 <= i <= 5 else x, y) for i, (x, y) in enumerate(pts)]
    poly = side_pts[1] + side_pts[-1][::-1]
    n = len(side_pts[1])
    d = spline(poly, closed=True, corners=(0, n - 1, n, 2 * n - 1))
    return dict(d=d, right=side_pts[1], left=side_pts[-1], hem_y=hem_y,
                armpit={s: side_pts[s][4] for s in (-1, 1)}, neck={s: side_pts[s][0] for s in (-1, 1)})


# =================================================================== hands
_FINGERS = {  # side=+1 (viewer-right arm), back of the hand toward the viewer: wrist (0,0), hand hangs toward +y.
    # fingers listed little -> index (index next to the thumb, toward -x); each = joints MCP..tip
    "relaxed": dict(
        palm=[(-9, 0), (-12.5, 12), (-14.5, 27), (-12.5, 39), (-7.5, 45.5), (1, 48), (8.5, 46.5), (15.2, 40), (14.6, 22), (9.5, 0)],
        fingers=[[(12, 38), (14, 51), (13.6, 60), (11.4, 66.5)], [(6.8, 43), (8.2, 59), (7.6, 71), (5.4, 78.5)],
                 [(.5, 45), (.8, 62), (-.4, 75), (-2.6, 83.5)], [(-6.4, 42.5), (-7.6, 58), (-7, 70), (-4.4, 77.5)]],
        widths=[[8.6, 8, 7.4, 6.6], [9.6, 9, 8.2, 7.2], [10, 9.4, 8.6, 7.6], [9.8, 9.2, 8.4, 7.4]],
        thumb=[(-8.5, 15), (-14.5, 27), (-16.5, 39), (-15, 49)], thumb_w=[12.5, 10.6, 9.2, 8]),
    "fist": dict(
        palm=[(-11, 0), (-14, 16), (-15, 33), (-12, 45), (0, 50), (10, 48.5), (15, 42), (15, 20), (11.5, 0)],
        fingers=[[(12.5, 41), (16, 48), (14, 55)], [(7, 46), (10, 55), (7, 61)], [(.5, 48), (3, 58), (0, 63.5)], [(-6.5, 46), (-4.5, 57), (-7.5, 62)]],
        widths=[[8.4, 8, 7], [9.4, 9, 8], [9.8, 9.4, 8.4], [9.6, 9.2, 8.2]],
        thumb=[(-8.5, 16), (-15, 29), (-11, 44), (-1, 51)], thumb_w=[12.5, 11, 9.6, 8.2]),
    "hold": dict(
        palm=[(-12, 0), (-14.5, 18), (-14.5, 36), (-11, 46), (0, 49.5), (10, 48), (15, 41), (15.5, 20), (12.5, 0)],
        fingers=[[(12.5, 40), (17, 49), (15.5, 58), (11, 62)], [(7, 45), (12, 56), (10, 66.5), (4.5, 70)],
                 [(.5, 47), (4.6, 60), (2.4, 71), (-2.5, 74)], [(-6.5, 45), (-4, 59), (-6, 69.5), (-10, 72.5)]],
        widths=[[8.4, 7.8, 7.2, 6.4], [9.4, 8.8, 8, 7], [9.8, 9.2, 8.4, 7.4], [9.6, 9, 8.2, 7.2]],
        thumb=[(-8.5, 15), (-16, 27), (-14, 40), (-7.5, 48)], thumb_w=[12.5, 10.6, 9.4, 8]),
    "open": dict(
        palm=[(-10, 0), (-14, 16), (-15, 38), (-11, 48), (0, 51), (10, 49), (16.4, 41), (15.4, 20), (10.5, 0)],
        fingers=[[(12.5, 41), (16, 56), (17.5, 66), (18.6, 73)], [(6.5, 46.5), (8, 66), (8.8, 78), (9.4, 86)],
                 [(.2, 48), (-.6, 69), (-1, 82), (-1.2, 91)], [(-7, 46), (-10, 65), (-12, 77), (-13.4, 85)]],
        widths=[[8.6, 7.8, 7.2, 6.4], [9.6, 8.8, 8, 7], [10, 9.2, 8.4, 7.4], [9.8, 9, 8.2, 7.2]],
        thumb=[(-9.5, 15), (-19.5, 26), (-26, 36), (-30, 45)], thumb_w=[12.5, 10.6, 9.4, 7.8]),
}


def _finger_geo(pts, ws):
    """Finger tube: returns (d, left, right, axis, widths). Rounded tip; the base is meant to hide
    inside the palm."""
    c = resample(spline_pts(pts, n=5), 14)
    m = len(c) - 1
    wl = []
    for i in range(m + 1):
        t = i / m * (len(ws) - 1)
        j = min(int(t), len(ws) - 2)
        wl.append(ws[j] + (ws[j + 1] - ws[j]) * (t - j))
    tipd = vnorm(vsub(c[-1], c[-2]))
    ns = _normals(c)
    left = [vadd(p, vmul(n, w / 2)) for p, n, w in zip(c, ns, wl)]
    right = [vsub(p, vmul(n, w / 2)) for p, n, w in zip(c, ns, wl)]
    capp = vadd(c[-1], vmul(tipd, wl[-1] * .45))
    poly = left + [capp] + right[::-1]
    return spline(poly, closed=True, corners=(0, len(poly) - 1)), left, right, c, wl


def _finger(pts, ws, fill=None, sk_s=None, line_w=None):
    return _finger_geo(pts, ws)[0]


def _finger_axis(pts):
    return resample(spline_pts(pts, n=5), 10)


def _forearm(n, sleeve, L, b, sh, lw):
    """Forearm in hand-local coords: wrist at (0,0), running toward -y for n units (behind the hand).
    sleeve = cloth colour (a sleeve with a cuff) or None (bare skin with tones b/sh)."""
    if sleeve:
        tn = cloth_tones(sleeve, L, .25)
        d = (f"M -17,-3 C -18.5,{-n * .3:.1f} -22,{-n * .7:.1f} -24,{-n:.1f} L 24,{-n:.1f} "
             f"C 22,{-n * .7:.1f} 18.5,{-n * .3:.1f} 17,-3 Q 0,2 -17,-3 Z")
        g = P(d, tn["b"], stroke=LINE, sw=lw) + clip_to(d, crescent(d, (5, 0), tn["s"], .8))
        g += tline([(-15, -12), (0, -8.5), (15, -12)], lw * .8, mix(LINE, tn["b"], .4), op=.7)  # cuff seam
        g += clip_to(d, tline([(-6, -30), (-9, -n * .8)], 2.2, tn["h"], op=.35))
        return g
    d = (f"M -9.5,0 C -11,{-n * .25:.1f} -14.5,{-n * .6:.1f} -15.5,{-n:.1f} L 15.5,{-n:.1f} "
         f"C 14.5,{-n * .6:.1f} 11,{-n * .25:.1f} 9.5,0 Z")
    return P(d, b, stroke=LINE, sw=lw * .75) + clip_to(d, crescent(d, (3.5, 0), sh, .7))


def hand(x, y, pose="relaxed", side=1, s=1.0, ang=0.0, col="#f0dccd", sk=None, L=None, glove=False, cuff=None,
         line_w=1.5, prop_under="", arm=0, sleeve=None):
    """Hand with readable fingers and thumb. (x, y) = wrist centre; the hand hangs along +y rotated by
    `ang` degrees; side=+1 for the viewer-right arm (mirrored for -1). pose: relaxed|fist|hold|open|pocket.
    prop_under: svg (in hand-local coords) drawn behind the fingers - e.g. a handle for 'hold'.
    glove=True treats col as glove leather (seams, sheen). arm=N draws a forearm N units long behind the
    hand, opposite the fingers (sleeve=cloth colour for a sleeved arm, None for bare skin), so a hand in a
    close-up is attached to someone instead of floating cut off at the wrist. Returns svg. Grip point for 'hold' is
    hand_grip(x, y, side, s, ang). Line work: one clean silhouette, finger separations as tapered lines."""
    L = L or LIT_DEFAULTS
    if pose == "pocket":
        return ""
    Hd = _FINGERS[pose]
    if glove:
        tn = cloth_tones(col, L, .3)
        b, sh, o, hi = tn["b"], tn["s"], tn["o"], tn["h"]
        sep = mix(LINE, hi, .55)
    else:
        sk = sk or skin_tones(col, L)
        b, sh, o, hi = sk["b"], sk["s"], sk["o"], sk["h"]
        sep = sk.get("ln", LINE)
    out = []
    geo = [_finger_geo(f, w) for f, w in zip(Hd["fingers"], Hd["widths"])]
    fds = [g_[0] for g_ in geo]
    palm = spline(Hd["palm"], closed=True)
    th, tl, tr_, tax, tw = _finger_geo(Hd["thumb"], Hd["thumb_w"])
    curled = pose in ("fist", "hold")
    lw = line_w
    if arm:
        out.append(_forearm(arm, sleeve, L, b, sh, lw))

    def seps():
        g = []
        for i in range(3):
            A, B = geo[i][3], geo[i + 1][3]
            mid = [lerp(p, q, .5) for p, q in zip(A, B)]
            j0, j1 = (1, 11) if not curled else (4, 12)
            g.append(tline(mid[j0:j1], lw * .8, sep, "tail"))
        if curled:  # middle-joint creases across the curled fingers
            for g_ in geo:
                A, wl = g_[3], g_[4]
                k = len(A) // 2
                n = vperp(vnorm(vsub(A[k + 1], A[k - 1])))
                g.append(tline([vadd(A[k], vmul(n, -wl[k] * .32)), vadd(A[k], vmul(n, wl[k] * .32))], lw * .6, sep, "lens", op=.6))
        else:  # nails
            for g_ in geo:
                A, wl = g_[3], g_[4]
                d_ = vnorm(vsub(A[-1], A[-2]))
                n = vperp(d_)
                c = vsub(A[-1], vmul(d_, wl[-1] * .3))
                g.append(tline([vadd(c, vmul(n, -wl[-1] * .24)), vadd(c, vmul(d_, 1.4)), vadd(c, vmul(n, wl[-1] * .24))], .9, hi, op=.55))
        return "".join(g)

    if curled:
        out.append(outline([palm, th], lw * .75))
        out.append(P(palm, b) + clip_to(palm, crescent(palm, (3, 1.5), sh, .75)))
        out.append(prop_under)
        out.append(outline(fds, lw * .75))
        out.append("".join(P(f, b) for f in fds))
        out.append(clip_to(fds, crescent(fds, (1.2, 2.6), sh, .75)))
        out.append(seps())
    else:
        out.append(outline([palm, th] + fds, lw * .75))
        out.append("".join(P(f, b) for f in fds) + P(palm, b))
        out.append(clip_to([palm] + fds, crescent([palm] + fds, (1.8, 1.2), sh, .6)))
        out.append(seps())
        out.append(prop_under)
    # knuckle / tendon hints on the back of the hand
    out.append(clip_to(palm, tline([(-3, 14), (-5, 38)], 1.2, sh, op=.35) + tline([(5, 14), (6, 38)], 1.2, sh, op=.3)
                       + tline([(-8, 40), (2, 43.5), (12, 38.5)], 1.6, hi, op=.25)))
    # thumb: no line at its root (it grows out of the palm), a thin line where it overlaps the hand
    out.append(P(th, b) + clip_to(th, crescent(th, (1.8, 1.0), sh, .7)))
    k0 = len(tr_) // 2
    out.append(tline(tr_[k0:], lw * .8, LINE, "tail" if False else "head"))
    if glove:
        out.append(clip_to(palm, tline([(-3, 6), (-4, 34)], 1, light(b, .25), op=.6) + tline([(5, 6), (6, 34)], 1, light(b, .25), op=.6)))
        out.append(tline([(-11, 4), (0, 2), (12, 4)], 2.6, hi, op=.5))
        out.append(clip_to(fds, "".join(tline(g_[3][3:10], 2.0, hi, op=.3) for g_ in geo)))
    if cuff:
        out.append(P("M -13,-6 Q 0,-2 13,-6 L 13.5,3 Q 0,7 -13.5,3 Z", cuff, stroke=LINE, sw=lw))
    tr = f"translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({side * s:.3f},{s:.3f})"
    return f'<g transform="{tr}">{"".join(out)}</g>'


def hand_grip(x, y, side=1, s=1.0, ang=0.0, pose="hold"):
    """World position of the grip centre of hand(...) in pose 'hold' / 'fist'."""
    gx, gy = (3.0, 58.0) if pose == "hold" else (2.0, 52.0)
    p = rot((gx * side * s, gy * s), ang)
    return (x + p[0], y + p[1])


def pocket_hand(wrist, el, lip_d, sleeve_col, L, sleeve_d=None):
    """Forearm going into a pocket: draws the visible sleeve end and the pocket lip `lip_d` over it.
    The caller draws the bulge/folds of the hidden hand."""
    t = cloth_tones(sleeve_col, L)
    o = []
    if sleeve_d:
        o.append(P(sleeve_d, t["b"], stroke=LINE, sw=1.8))
    o.append(P(lip_d, t["s"], stroke=LINE, sw=1.6))
    return "".join(o)


# =================================================================== feet
def shoe(x, y, side=1, kind="sneaker", col="#efede8", s=1.0, L=None, sole="#dcd8d0", accent=None, skin=None,
         height=0.0, wrap="#8a7f6e", mud=False, line_w=1.8):
    """Foot/shoe in slight 3/4 (toe turned out to `side`). (x, y) = ankle centre; ground = y + 36*s.
    kind: sneaker | boot (height = shaft above the ankle) | shoe | bare | wrapped. Returns svg."""
    L = L or LIT_DEFAULTS
    o = []
    if kind in ("bare", "wrapped"):
        sk = skin_tones(skin or "#e8d6cc", L)
        fp = [(-12, -10), (-11.5, 6), (-14.8, 17), (-16.6, 26), (-15.6, 33.4), (-10, 36.2), (-4.2, 35.2), (-.6, 36), (4.4, 35.6),
              (7.2, 35.2), (10.4, 35.4), (13.4, 34.4), (16.4, 34.2), (19.4, 33), (22.6, 31.4), (24.6, 27.6), (22.6, 22), (17.6, 13.6), (13, 5), (12, -10)]
        foot = spline(fp, closed=True, corners=(6, 9, 11, 13), tension=.9)
        o.append(P(foot, sk["b"], stroke=LINE, sw=line_w) + form_shadow(foot, sk["s"], 5, 10))
        # toe clefts and nails (seen from the front: rounded toe tops, short clefts)
        for a_, b_ in (((-4.2, 35.2), (-5.4, 29.6)), ((4.4, 35.4), (3.8, 31)), ((10.4, 35.2), (10, 31.4)), ((16.4, 34.2), (15.8, 30.8))):
            o.append(tline([a_, b_], 1.3 * line_w / 1.8, LINE, "tail"))
        for nx, ny, nw_ in ((-10, 32.4, 4.2), (.6, 32.6, 2.6), (7.2, 32.6, 2.2), (13.2, 31.8, 2.0), (19.6, 30.4, 1.6)):
            o.append(tline([(nx - nw_, ny), (nx, ny - 1.2), (nx + nw_, ny)], 1.1, sk["h"], "lens", op=.8))
        o.append(tline([(-10, 12), (-4, 18), (4, 20)], 1.2, sk["s"], op=.55))
        o.append(tline([(6, 6), (8, 16)], 1.0, sk["s"], op=.4) + tline([(-2, 8), (-1, 20)], 1.0, sk["s"], op=.35))
        if mud:
            mud_c = mix("#3a2e2a", L["shade"], .2)
            o.append(clip_to(foot, P(spline([(-16, 14), (-6, 20), (6, 17), (14, 21), (26, 18), (28, 40), (-18, 40)], closed=True), mud_c, op=.75)
                             + P(spline([(-14, -12), (-4, -4), (8, -8), (14, -12), (14, -2), (-14, 0)], closed=True), mud_c, op=.55)))
            o.append(tline([(-6, 22), (-2, 27), (3, 25)], .8, mix(mud_c, "#000000", .4), op=.8) + tline([(8, 21), (12, 26)], .8, mix(mud_c, "#000000", .4), op=.8))
        if kind == "wrapped":
            wt = cloth_tones(wrap, L)
            bands = [[(-13.5, -8), (0, -5), (13, -9)], [(-13, 2), (0, 5.5), (13.5, 0)], [(-12.5, 8), (2, 10), (17, 15)],
                     [(-15, 17), (0, 12.5), (15, 9)], [(-16, 22.5), (4, 21.5), (23.5, 23)]]
            for i, bd in enumerate(bands):
                bdp = taper(bd, 6.4 if i else 7.2, "even" if i in (0, 1) else "brush")
                o.append(clip_to(foot if i > 1 else spline([(-20, -14), (20, -14), (20, 30), (-20, 30)], closed=True),
                                 P(bdp, wt["b"] if i % 2 == 0 else mix(wt["b"], wt["s"], .5))))
                o.append(clip_to(foot if i > 1 else spline([(-20, -14), (20, -14), (20, 30), (-20, 30)], closed=True),
                                 P(bdp, "none", stroke=LINE, sw=line_w * .55) + tline([vadd(p, (0, 2)) for p in bd], 1.2, wt["o"], op=.55)
                                 + tline([vadd(p, (0, -2)) for p in bd[:2]], 1.0, wt["h"], op=.5)))
            if mud:
                o.append(clip_to(foot, E(4, 18, 20, 8, mix("#3a2e2a", L["shade"], .2), op=.35, flt="blur2")))
            o.append(tline([(13, -6), (19, 4), (17, 14)], 2.6, wt["s"], "tail", op=.9))
    else:
        t = cloth_tones(col, L, .35)
        if kind == "sneaker":
            up = spline([(-13.5, -8), (-5, -4), (3.5, -10), (11.5, -6), (16, 6), (24, 15), (29, 24), (28.5, 30), (-16, 30.5), (-17, 14)], closed=True)
            o.append(P(up, t["b"], stroke=LINE, sw=line_w) + form_shadow(up, t["s"], 6, 25))
            o.append(clip_to(up, tline([(-15, 21), (2, 18), (16, 22), (30, 25)], 5.6, t["s"], op=.55)))
            o.append(tline([(3.5, -9), (9, 8), (18, 20)], 1, t["o"], op=.6))
            for k in range(4):
                a = lerp((4, -2), (17, 14), k / 3)
                o.append(tline([vadd(a, (-5, 1.2)), vadd(a, (4.5, -1.6))], 1.5, mix(t["o"], LINE, .3)))
            if accent:
                o.append(tline([(-12, 16), (-2, 12), (10, 18)], 2.6, accent, op=.85))
            st = cloth_tones(sole, L, .3)
            so = spline([(-16.5, 27), (28.5, 26), (30.5, 30), (29, 35.8), (-16.5, 36), (-17.5, 31)], closed=True)
            o.append(P(so, st["b"], stroke=LINE, sw=line_w * .9) + tline([(-16, 33.4), (29, 33.2)], 1, st["s"], op=.8))
        else:  # boot / shoe
            top = -max(6.0, height)
            up = spline([(-13.5, top), (12.5, top), (13.5, -2), (16.5, 8), (22, 16), (27, 22.5), (28.5, 28.5), (24, 32), (-14, 32), (-16.5, 24), (-15.5, 12), (-13.8, 0)],
                        closed=True, corners=(0, 1))
            o.append(P(up, t["b"], stroke=LINE, sw=line_w) + form_shadow(up, t["s"], 7, 20))
            o.append(clip_to(up, tline([(-8, top + 4), (-9, -2), (-2, 8)], 2.4, t["h"], op=.55) +
                             tline([(4, 12), (14, 17), (22, 22)], 3.2, t["h"], op=.7) + E(16, 24, 7, 3.2, light(t["h"], .3), op=.45) +
                             tline([(-15, 22), (0, 19.5), (14, 21), (27, 26)], 1.2, t["o"], op=.8)))
            if height > 10:
                o.append(tline([(-13.2, top + 4), (12.6, top + 4)], 1.2, t["o"], op=.9))
                o.append(tline([(1, top + 6), (2.6, -4)], 1.0, t["o"], op=.8))
            so = spline([(-16.5, 29), (29.5, 28), (30, 33), (-17, 33.4)], closed=True)
            o.append(P(so, mix(t["o"], "#000000", .3), stroke=LINE, sw=line_w * .8))
            o.append(P("M -16.5,30 L -6,30 L -6.5,36 L -16,36 Z", mix(t["o"], "#000000", .4), stroke=LINE, sw=line_w * .7))
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({side * s:.3f},{s:.3f})">{"".join(o)}</g>'


# =================================================================== fabric
def fold(p0, p1, w=2.6, col="#000", bend=0.0, op=1.0, prof="lens"):
    """One tapered fold line from p0 to p1, bowed sideways by `bend` (fraction of length)."""
    m = lerp(p0, p1, .5)
    n = vperp(vnorm(vsub(p1, p0)))
    m = vadd(m, vmul(n, bend * dist(p0, p1)))
    return tline([p0, m, p1], w, col, prof, op=op)


def fold_fan(at, dirn, n=3, length=26, spread=28, col="#000", w=2.6, seed=1, op=.9):
    """Cluster of folds radiating from a bent joint (inside of elbow/knee, armpit). dirn = degrees of the
    main fold direction."""
    rnd = random.Random(seed)
    o = []
    for i in range(n):
        a = math.radians(dirn + (i - (n - 1) / 2) * spread / max(1, n - 1) + rnd.uniform(-5, 5))
        l = length * rnd.uniform(.6, 1.05)
        st = vadd(at, (rnd.uniform(-2, 2), rnd.uniform(-2, 2)))
        en = (st[0] + math.cos(a) * l, st[1] + math.sin(a) * l)
        o.append(fold(st, en, w * rnd.uniform(.75, 1.1), col, rnd.uniform(-.12, .12), op))
    return "".join(o)


def zfolds(a, b, n=3, amp=8, col="#000", w=2.4, seed=2, op=.85):
    """Stacked zig-zag folds along segment a->b (scrunched sleeve / trouser break)."""
    rnd = random.Random(seed)
    nrm = vperp(vnorm(vsub(b, a)))
    o = []
    for i in range(n):
        c = lerp(a, b, (i + .5) / n)
        s = 1 if i % 2 == 0 else -1
        p0 = vadd(c, vmul(nrm, -amp * rnd.uniform(.7, 1.1)))
        p1 = vadd(c, vmul(nrm, amp * rnd.uniform(.7, 1.1)))
        o.append(fold(p0, vadd(p1, vmul(vnorm(vsub(b, a)), s * 3)), w, col, .12 * s, op))
    return "".join(o)


def drape(top, bottom_y, n=4, width=60, col="#000", w=2.6, seed=3, op=.85, sway=.08):
    """Vertical hanging folds below a gather point `top` spreading to `width` at bottom_y."""
    rnd = random.Random(seed)
    o = []
    for i in range(n):
        f = (i + .5) / n - .5
        x0 = top[0] + f * width * .25
        x1 = top[0] + f * width + rnd.uniform(-4, 4)
        y1 = bottom_y - rnd.uniform(0, (bottom_y - top[1]) * .3)
        o.append(fold((x0, top[1] + rnd.uniform(0, 6)), (x1, y1), w * rnd.uniform(.7, 1.1), col, rnd.uniform(-sway, sway), op))
    return "".join(o)


def ragged_edge(a, b, n=9, amp=10, seed=4, down=True):
    """Points of a torn hem from a to b: jagged tongues hanging below the line."""
    rnd = random.Random(seed)
    pts = [a]
    for i in range(1, n * 2):
        t = (i + rnd.uniform(-.35, .35)) / (n * 2)
        p = lerp(a, b, t)
        if i % 2:
            p = (p[0] + rnd.uniform(-2, 2), p[1] + (amp * rnd.uniform(.5, 1.25) if down else -amp))
        else:
            p = (p[0], p[1] + rnd.uniform(-1.5, 2.5))
        pts.append(p)
    pts.append(b)
    return pts


def hem(pts, h=5.0, col="#000", hi=None, op=.8, stitch=None):
    """Hem band along a hem line: a turned-edge strip of height h above pts, optional stitch line."""
    o = [tline([(x, y - h * .55) for x, y in pts], h, col, "even", op=op)]
    if hi:
        o.append(tline([(x, y - h) for x, y in pts], 1.1, hi, "even", op=.7))
    if stitch:
        o.append(seam([(x, y - h * .5) for x, y in pts], stitch))
    return "".join(o)


def seam(pts, col="#000", sw=1.0, dash="3 2.4", op=.8):
    """Dashed stitch line along a smooth curve."""
    return f'<path d="{spline(pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{dash}" stroke-linecap="round" opacity="{op}"/>'


def cord(pts, col="#3a2e26", w=2.4, hi=None):
    """Twisted cord / rope: base stroke with diagonal twist ticks."""
    c = resample(spline_pts(pts, n=8), max(6, int(poly_len(pts) / (w * 1.6))))
    o = [P(spline(pts), stroke=LINE, sw=w + 1.4), P(spline(pts), stroke=col, sw=w)]
    hi = hi or light(col, .25)
    ticks = []
    for i in range(len(c) - 1):
        a, b = c[i], c[i + 1]
        n = vperp(vnorm(vsub(b, a)))
        m = lerp(a, b, .5)
        ticks.append(f"M{fmt(vadd(m, vmul(n, w * .45)))}L{fmt(vadd(lerp(a, b, .9), vmul(n, -w * .45)))}")
    o.append(P("".join(ticks), stroke=hi, sw=.8, op=.8))  # all twist ticks in one path
    return "".join(o)


# =================================================================== chibi
# Chibi frame: origin (0, 0) = feet centre on the ground, total height ~200 (2.3 heads), x within +-90.
# Sheet viewBox "-100 -215 200 230". Head centre CHIBI_HEAD, face half-width 45, chin y -86, skull top -174.
CHIBI_HEAD = (0, -130)
CHIBI_FACE = [(0, -174), (32, -166), (44, -143), (45.5, -120), (41, -101), (27, -89), (0, -85), (-27, -89), (-41, -101),
              (-45.5, -120), (-44, -143), (-32, -166)]
CHIBI_OUT = 3.0  # silhouette line width


def chibi_eye(x, y, mode="normal", iris="#8a91a3", side=1, hl=True, glow=None, s=1.0):
    """Big sparkly chibi eye centred at (x, y). mode: normal | half (sleepy deadpan) | closed (happy ^) |
    dead (flat, lidded, no shine) | wide. side=+1 for the viewer-right eye (the lash flick goes outward)."""
    o = []
    if mode == "closed":
        o.append(tline([(-10, 2), (-4, -5), (4, -5.5), (10, 1.5)], 3.4, LINE, "brush"))
        return G("".join(o), x, y, s, sx=side * s)
    base = glow or iris
    ry = {"wide": 12.5, "half": 11.5, "dead": 11}.get(mode, 12)
    rx = 9.4 if mode != "wide" else 8
    gid = uid("ce")
    stops = [(0, dark(base, .6), 1), (.5, base, 1), (1, light(base, .45), 1)] if mode != "dead" else \
        [(0, dark(base, .7), 1), (1, mix(base, "#3a3842", .4), 1)]
    o.append(f"<defs>{lin(gid, stops)}</defs>")
    o.append(E(0, 0, rx + 2.2, ry + 1.6, "#ffffff"))  # a sliver of white around the iris
    o.append(E(0, 1, rx, ry, f"url(#{gid})", stroke=LINE, sw=1.2))
    o.append(E(0, 2, rx * .42, ry * .45, dark(base, .78)))
    o.append(E(0, ry * .5, rx * .62, ry * .3, light(base, .55), op=.5 if mode != "dead" else .2))
    lid = {"half": .42, "dead": .5}.get(mode, 0)
    top = -ry - 1.5 + lid * ry * 1.6
    if hl and mode != "dead":
        o.append(E(-rx * .34, max(-ry * .36, top + ry * .32), rx * .36, ry * .28, "#ffffff", rot=-20))
        o.append(C(rx * .4, ry * .38, 1.8, "#ffffff", op=.9) + C(-rx * .1, ry * .55, 1.1, "#ffffff", op=.8))
    if glow:
        o.insert(0, E(0, 1, rx * 1.8, ry * 1.5, glow, op=.3, flt="blur6"))
    lash = [(-11.5, top + 3), (-6, top - 1.2), (3, top - 1.6), (11.5, top + 1.6), (14.5, top + 4.2)]
    o.append(tline(lash, 4.4, LINE, "head"))
    o.append(tline([(-5, ry + 2.6), (4, ry + 2.4)], 1.4, LINE, "lens", op=.8))
    body = "".join(o)
    if lid:  # hide the iris above the lid line
        cid = uid("cl")
        body = (f'<defs><clipPath id="{cid}"><path d="M -20,{top:.1f} Q 0,{top - 1:.1f} 20,{top:.1f} L 20,30 L -20,30 Z"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">{"".join(o[:-2])}</g>{o[-2]}{o[-1]}')
    return G(body, x, y, s, sx=side * s)


def chibi_mouth(mode="flat", x=0, y=-96, col=LINE):
    """Tiny chibi mouths: flat, smile, cat (:3), o, open, frown."""
    if mode == "smile":
        return tline([(x - 5, y - 1), (x, y + 2.5), (x + 5, y - 1)], 1.8, col)
    if mode == "cat":
        return tline([(x - 6, y - 1), (x - 3, y + 2), (x, y), (x + 3, y + 2), (x + 6, y - 1)], 1.6, col, "even")
    if mode in ("o", "open"):
        return E(x, y + 1, 3.4 if mode == "o" else 5, 4 if mode == "o" else 3.6, "#5a2a36", stroke=col, sw=1.4)
    if mode == "frown":
        return tline([(x - 4.5, y + 1.5), (x, y - 1), (x + 4.5, y + 1.5)], 1.6, col)
    return tline([(x - 4, y), (x + 4, y)], 1.7, col, "lens")


def chibi_body(skin="#f2e2d6", outfit=None, eyes="normal", iris="#8a91a3", mouth="flat", blush=True, hl=True, glow=None,
          pose="stand", hair_back=None, hair_front=None, prop=None, prop_back=None, extra=None, lit=None):
    """Chibi builder (chibi frame: feet centre on the ground at (0,0), ~200 tall, x within +-90).
    outfit: dict top, top_dark (optional), bottom, shoes, hands (mitten colour, default skin), trim (accent).
    eyes: chibi_eye mode; mouth: chibi_mouth mode. pose: stand | hug (both mittens meet at the chest, for a
    hugged prop) | wave (viewer-right arm up).
    Hooks (each a callable returning svg in the chibi frame, or a plain svg string):
      hair_back(H), hair_front(H): H = dict(cx, cy, face_d, top) - draw hair behind / over the face;
      prop_back: drawn behind the arms (a hugged prop); prop: drawn last (held items, a pet on the head);
      extra: drawn after the body, before the head (scarf, collar)."""
    L = norm_lit(lit)
    O = dict(top="#3a3f52", bottom="#2a2c36", shoes="#1d1d24", hands=None, trim=None)
    O.update(outfit or {})
    sk = skin_tones(skin, L)
    tt, bt, st = cloth_tones(O["top"], L, .2), cloth_tones(O["bottom"], L, .2), cloth_tones(O["shoes"], L, .3)
    hands = O["hands"] or skin
    ht = cloth_tones(hands, L, .3) if O["hands"] else dict(b=sk["b"], s=sk["s"])
    face = spline(CHIBI_FACE, closed=True)
    H = dict(cx=CHIBI_HEAD[0], cy=CHIBI_HEAD[1], face_d=face, top=-174, L=L)
    call = lambda f: (f(H) if callable(f) else f) if f else ""
    torso = spline([(-21, -90), (21, -90), (28, -68), (30, -42), (29, -31), (0, -29), (-29, -31), (-30, -42), (-28, -68)], closed=True)
    legs = [spline([(sx - 10, -36), (sx + 10, -36), (sx + 10.5, -12), (sx - 10.5, -12)], closed=True, tension=.5) for sx in (-12, 12)]
    shoes = [spline([(sx - 14, -6), (sx - 9, -14), (sx + 8, -14), (sx + 15 * (1 if sx > 0 else .6), -6), (sx + 13, 1), (sx - 13, 1)], closed=True)
             for sx in (-13, 13)]
    if pose == "hug":
        arms = [taper([(s_ * 25, -84), (s_ * 34, -70), (s_ * 28, -57), (s_ * 20, -54)], 15, "even") for s_ in (-1, 1)]
        mitts = [(-19, -55), (19, -55)]
    elif pose == "wave":
        arms = [taper([(-25, -84), (-33, -66), (-34, -50)], 15, "even"), taper([(25, -84), (38, -96), (44, -114)], 15, "even")]
        mitts = [(-34, -46), (45, -118)]
    else:
        arms = [taper([(s_ * 25, -84), (s_ * 33, -68), (s_ * 35, -50)], 15, "even") for s_ in (-1, 1)]
        mitts = [(-35, -46), (35, -46)]
    mitt_d = [spline([(x - 8, y - 4), (x - 2, y - 9), (x + 6, y - 7), (x + 9, y), (x + 4, y + 7), (x - 5, y + 7), (x - 9, y + 2)], closed=True) for x, y in mitts]
    o = [E(0, 1, 42, 5, "#000000", op=.45, flt="blur2"), call(hair_back)]
    body = legs + shoes + [torso] + arms + mitt_d
    o.append(outline(body + [face], CHIBI_OUT * .5 + .4))
    o.append("".join(P(d, bt["b"]) for d in legs) + crescent(legs, (6, 0), bt["s"], .9))
    for d, sx in zip(shoes, (-13, 13)):
        o.append(P(d, st["b"], stroke=LINE, sw=1.4) + E(sx - 2, -9, 6, 2.2, st["h"], op=.6) + tline([(sx - 12, -2), (sx + 12, -2)], 2.4, st["s"], "even", op=.8))
    o.append(P(torso, tt["b"]) + clip_to(torso, crescent(torso, (9, 3), tt["s"], .92) + tline([(-27, -33), (0, -31), (27, -33)], 4, tt["o"], "even", op=.6)))
    if O["trim"]:
        o.append(clip_to(torso, tline([(0, -88), (0, -30)], 2.2, O["trim"], "even", op=.9)))
    o.append(call(extra))
    o.append(call(prop_back))
    o.append("".join(P(d, tt["b"], stroke=LINE, sw=1.6) for d in arms) + crescent(arms, (5, 2), tt["s"], .9))
    for d, (x, y) in zip(mitt_d, mitts):
        o.append(P(d, ht["b"], stroke=LINE, sw=1.6) + E(x - 2.5, y - 3, 3.5, 2.5, light(ht["b"], .35), op=.6))
    o.append(rim_light(body, L, op=.6, up=.2, half=10))
    # head
    o.append(P(face, sk["b"]) + clip_to(face, crescent(face, (8, 2), sk["s"], .9) + E(-14, -150, 22, 14, sk["h"], op=.35, flt="blur6")))
    if blush:
        o.append(E(-27, -104, 8, 4.4, "#ff8a8a", op=.4, flt="blur2") + E(27, -104, 8, 4.4, "#ff8a8a", op=.4, flt="blur2"))
    o.append(rim_light([face], L, op=.6, up=.2, half=10))
    o.append(P(face, stroke=LINE, sw=CHIBI_OUT * .6))
    o.append(chibi_eye(-19, -118, eyes, iris, -1, hl, glow) + chibi_eye(19, -118, eyes, iris, 1, hl, glow))
    o.append(chibi_mouth(mouth, 0, -97))
    o.append(call(hair_front))
    o.append(call(prop))
    return "".join(o)
