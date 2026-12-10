"""Creatures: the Hush, Wracks (Murmur, Wail, Dirge, Lament), Crumb.

Every creature is built from closed bezier shapes with the same rendering recipe:
  fill (gradient) -> cel shadow crescent (lower-right) -> specular crescent (upper-left)
  -> rim strip on the right edge (glow) -> ink outline -> hand-placed glints / seams / glows.
Key light is upper-left, rim light on the viewer's right. All ids come from art.uid().
"""
import functools, math, random, re
from art import *

INK = "#120c18"          # line colour (never pure black)
LINE = INK
VIO = "#a673ff"          # undertow violet
VIO_HI = "#e6d4ff"       # glow core
OBS = "#0c0a12"          # obsidian plate
OBS_HI = "#3a3352"       # obsidian sheen
OBS_DK = "#050409"       # deep occlusion
SPEC = "#ded4ff"         # specular on gloss
BONE = "#f1eee8"         # mask bone


# =================================================================== helpers

# The shared blur/glow filters use bounding-box-relative regions, which clip the blur of thin
# lines and tiny shapes into hard boxes. These wrappers pad the region with an invisible rect.
_SIG = {"glow": 3, "glow2": 8, "glow3": 18, "blur2": 2, "blur6": 6, "blur14": 14, "blur30": 30}
_P, _E, _C = P, E, C


def _bb(d, sw=0):
    v = [float(t) for t in re.findall(r"-?\d*\.?\d+", d)]
    xs, ys = v[0::2], v[1::2]
    return min(xs) - sw, min(ys) - sw, max(xs) + sw, max(ys) + sw


def _padf(inner, flt, box):
    p = 3 * _SIG[flt] + 3
    x0, y0, x1, y1 = box
    return (f'<g filter="url(#{flt})"><rect x="{x0 - p:.0f}" y="{y0 - p:.0f}" width="{x1 - x0 + 2 * p + 1:.0f}" '
            f'height="{y1 - y0 + 2 * p + 1:.0f}" fill="none"/>{inner}</g>')


def P(d, fill="none", stroke=None, sw=None, op=None, flt=None, cap="round", extra=""):
    if flt in _SIG:
        return _padf(_P(d, fill, stroke, sw, op, None, cap, extra), flt, _bb(d, sw or 0))
    return _P(d, fill, stroke, sw, op, flt, cap, extra)


def E(cx, cy, rx, ry, fill, op=None, flt=None, stroke=None, sw=None, rot=0):
    if flt in _SIG:
        r = max(rx, ry) if rot else 0
        return _padf(_E(cx, cy, rx, ry, fill, op, None, stroke, sw, rot), flt,
                     (cx - (r or rx), cy - (r or ry), cx + (r or rx), cy + (r or ry)))
    return _E(cx, cy, rx, ry, fill, op, flt, stroke, sw, rot)


def C(cx, cy, r, fill, op=None, flt=None, stroke=None, sw=None):
    if flt in _SIG:
        return _padf(_C(cx, cy, r, fill, op, None, stroke, sw), flt, (cx - r, cy - r, cx + r, cy + r))
    return _C(cx, cy, r, fill, op, flt, stroke, sw)


def _n(v):
    """compact 1-decimal number: 12.0 -> 12, 0.5 -> .5, -0.0 -> 0."""
    s = f"{v:.1f}"
    if s.endswith(".0"):
        s = s[:-2]
    if s == "-0":
        return "0"
    if s.startswith("0."):
        return s[1:]
    if s.startswith("-0."):
        return "-" + s[2:]
    return s


def _mx(d):
    """mirror an absolute path (M L C Q S T Z only) across x = 0."""
    out, k = [], 0
    for t in re.findall(r"[A-Za-z]|-?\d*\.?\d+", d):
        if t.isalpha():
            out.append(t)
            k = 0
        else:
            v = float(t)
            out.append(_n(-v if k % 2 == 0 else v))
            k += 1
    return " ".join(out)


def _cr(pts, closed=False):
    """Catmull-Rom spline through pts as cubic path commands (no leading M)."""
    n = len(pts)
    s = []
    for i in range(n if closed else n - 1):
        if closed:
            p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        else:
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        s.append(f"C {_n(c1[0])},{_n(c1[1])} {_n(c2[0])},{_n(c2[1])} {_n(p2[0])},{_n(p2[1])}")
    return " " + " ".join(s)


def _blob(pts):
    """closed smooth shape through pts."""
    return f"M {_n(pts[0][0])},{_n(pts[0][1])}" + _cr(pts, True) + " Z"


def _line(pts):
    return f"M {_n(pts[0][0])},{_n(pts[0][1])}" + _cr(pts)


def _bz(p0, p1, p2, p3, n=12):
    out = []
    for i in range(n):
        t = i / (n - 1)
        a, b, c, e = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
    return out


def _ribbon(c, ws):
    """closed tapered ribbon along centre points c with full widths ws."""
    L, R = [], []
    n = len(c)
    for i, (x, y) in enumerate(c):
        a, b = c[max(i - 1, 0)], c[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l, dx / l
        w = ws[i] / 2
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    R = R[::-1]
    return f"M {_n(L[0][0])},{_n(L[0][1])}" + _cr(L) + f" L {_n(R[0][0])},{_n(R[0][1])}" + _cr(R) + " Z"


def _strand(p0, p1, p2, p3, w0, w1=0.0, n=12, ease=1.0):
    """tapered bezier stroke as a filled shape."""
    c = _bz(p0, p1, p2, p3, n)
    return _ribbon(c, [w0 + (w1 - w0) * (i / (n - 1)) ** ease for i in range(n)])


def _ref(d):
    """define path d once (in a <defs>) so it can be reused by <use>: returns (id, defs)."""
    pid = uid("bp")
    return pid, f'<defs><path id="{pid}" d="{d}"/></defs>'


def _u(pid, fill="none", stroke=None, sw=None, op=None, extra=""):
    """<use> of a path defined with _ref; mirrors art.P's attributes."""
    s = f'<use href="#{pid}" fill="{fill}"'
    if stroke:   # round caps and joins come from the wrapper <g> that every public call adds (_scoped)
        s += f' stroke="{stroke}" stroke-width="{sw or 1}"'
    if op is not None:
        s += f' opacity="{op}"'
    return s + (f" {extra}" if extra else "") + "/>"


def _cres(d, dx, dy, col, op=None, flt=None, soft=None, ref=None):
    """crescent of shape d left over when a copy shifted by (dx,dy) is cut away.
    (+,+) -> upper-left strip (specular); (-,-) -> lower-right strip (shadow); (-,0) -> right rim.
    Pass ref (an id from _ref(d)) to reuse an already-defined path instead of repeating d."""
    if ref is None:
        ref, df = _ref(d)
    else:
        df = ""
    mid = uid("bm")
    sf = f' filter="url(#{soft})"' if soft else ""
    m = (f'<mask id="{mid}"><use href="#{ref}" fill="#fff"/>'
         f'<use href="#{ref}" fill="#000" transform="translate({_n(dx)},{_n(dy)})"{sf}/></mask>')
    body = _u(ref, col, op=op, extra=f'mask="url(#{mid})"')
    if flt:
        body = _padf(body, flt, _bb(d)) if flt in _SIG else f'<g filter="url(#{flt})">{body}</g>'
    return df + m + body


def _clipg(d, inner, op=None, flt=None, ref=None):
    cid = uid("bc")
    a = f' opacity="{op}"' if op is not None else ""
    f = f' filter="url(#{flt})"' if flt else ""
    shape = f'<use href="#{ref}"/>' if ref else f'<path d="{d}"/>'
    return f'<clipPath id="{cid}">{shape}</clipPath><g clip-path="url(#{cid})"{a}{f}>{inner}</g>'


def _outside(d, inner):
    """draw `inner` only outside shape d (evenodd clip with a huge frame)."""
    cid = uid("bo")
    return (f'<defs><clipPath id="{cid}"><path clip-rule="evenodd" d="M -4000,-4000 L 4000,-4000 L 4000,4000 L -4000,4000 Z {d}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{inner}</g>')


_GC = None      # gradient cache of the public call in progress: identical gradients are defined once


def _scoped(fn):
    """give each public creature call its own gradient cache, so its output is self-contained."""
    @functools.wraps(fn)
    def wrap(*a, **k):
        global _GC
        old, _GC = _GC, {}
        try:
            return f'<g stroke-linecap="round" stroke-linejoin="round">{fn(*a, **k)}</g>'
        finally:
            _GC = old
    return wrap


def _grad(kind, stops, *geo):
    key = (kind, tuple(stops), geo)
    if _GC is not None and key in _GC:
        return f"url(#{_GC[key]})", ""
    gid = uid("bg" if kind == "l" else "br")
    if _GC is not None:
        _GC[key] = gid
    st = [(o, c, a) for o, c, a in stops]
    return f"url(#{gid})", (lin(gid, st, *geo) if kind == "l" else rad(gid, st, *geo))


def _lg(stops, x1=0, y1=0, x2=0, y2=1):
    return _grad("l", stops, x1, y1, x2, y2)


def _rg(stops, cx=.5, cy=.5, r=.5, fx=None, fy=None):
    return _grad("r", stops, cx, cy, r, fx, fy)


def _plate(d, base=OBS, hi=OBS_HI, shade=(-9, -7), spec=(2.6, 2.4), spec_op=.5, rim=None, rim_op=.9, rw=3.2,
           sw=2.2, ink=INK, deep=OBS_DK, shade_op=.8, extra=""):
    """glossy shaded plate: gradient fill, cel shadow, specular edge, rim strip, outline."""
    fill, gd = _lg([(0, hi, 1), (.28, mix(hi, base, .6), 1), (.55, base, 1), (1, mix(base, "#000000", .55), 1)], .1, 0, .8, 1)
    pid, df = _ref(d)
    out = gd + df + _u(pid, fill)
    if shade:
        out += _cres(d, shade[0], shade[1], deep, op=shade_op, ref=pid)
    out += extra
    if spec:
        out += _cres(d, spec[0], spec[1], SPEC, op=spec_op, ref=pid)
    if rim:
        out += _cres(d, -rw, 0, rim, op=rim_op, flt="glow", ref=pid)
    if sw:
        out += _u(pid, stroke=ink, sw=sw)
    return out


def _seam(d, col=VIO, w=1.7, op=1.0, halo=.5):
    """glowing seam line: soft halo plus bright core."""
    pid, df = _ref(d)
    out = df
    if halo:
        out += _padf(_u(pid, stroke=col, sw=w * 4.5, op=round(halo * op, 2)), "blur6", _bb(d, w * 4.5))
    return out + _padf(_u(pid, stroke=light(col, .55), sw=w, op=op), "glow", _bb(d, w))


def _glint(x, y, l, ang=-40, w=2.2, op=.85, col="#ffffff"):
    """sharp tapered specular streak."""
    a = math.radians(ang)
    dx, dy = math.cos(a) * l / 2, math.sin(a) * l / 2
    return P(_ribbon([(x - dx, y - dy), (x - dx * .25, y - dy * .25), (x + dx * .4, y + dy * .4), (x + dx, y + dy)], [0, w, w * .7, 0]), col, op=op)


def _limb(A, B, inner, L=None):
    """draw `inner` (authored along +y from (0,0), length L) so that it spans joint A -> joint B."""
    ang = math.degrees(math.atan2(B[1] - A[1], B[0] - A[0])) - 90
    if L:
        k = math.hypot(B[0] - A[0], B[1] - A[1]) / L
        return f'<g transform="translate({_n(A[0])},{_n(A[1])}) rotate({_n(ang)}) scale(1,{k:.3f})">{inner}</g>'
    return f'<g transform="translate({_n(A[0])},{_n(A[1])}) rotate({_n(ang)})">{inner}</g>'


@_scoped
def tendrils(x0, y0, x1, y1, n, length, col, seed=1, w=(10, 22), sway=40, op=1):
    """n hanging, tapering, S-curved tendrils whose roots are spread along (x0,y0)-(x1,y1)."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        t = i / max(1, n - 1)
        x = x0 + (x1 - x0) * t + rnd.uniform(-4, 4)
        y = y0 + (y1 - y0) * t
        L = length * rnd.uniform(.6, 1.2)
        ww = rnd.uniform(*w)
        sx = rnd.uniform(-sway, sway)
        d = _strand((x, y), (x - sx * .2, y + L * .35), (x + sx, y + L * .65), (x + sx * .6, y + L), ww, 0, 12, .8)
        out.append(P(d, col, op=op))
    return "".join(out)


# =================================================================== THE HUSH

@_scoped
def hush_mask(x, y, s=1, glow=True, crack=False):
    """smooth mouthless bone mask with two vertical violet eye-slits; centre (x,y), ~64 x 110 at s=1."""
    d = "M 0,-47 C 19,-47 32,-33 32,-8 C 32,17 22,40 0,63 C -22,40 -32,17 -32,-8 C -32,-33 -19,-47 0,-47 Z"
    g = ""
    if glow:
        g += E(0, 0, 44, 58, VIO, op=.28, flt="blur14")
    fill, gd = _rg([(0, "#fbf9f5", 1), (.55, BONE, 1), (1, "#cfc8d4", 1)], .38, .3, .75)
    g += gd + P(d, fill)
    inner = ""
    # cheek plane turning away (right) and under-chin falloff: cel shadow placed by form
    inner += P("M 32,-12 C 30,14 20,40 0,63 L 8,66 C 26,44 40,18 40,-12 Z", "#b6adc4", op=.9)
    inner += P("M 13,-20 C 22,-6 24,18 16,40 C 12,48 6,56 0,63 L 34,40 L 40,-20 Z", "#cfc7d8", op=.85)
    inner += P("M -26,30 C -14,44 -6,54 0,63 C 6,54 14,44 22,32 C 14,50 6,60 0,66 C -8,58 -18,46 -26,30 Z", "#bcb3c9", op=.7)
    # brow ridge: soft ledge over the slits, carved sockets around them
    inner += P("M -26,-22 C -16,-28 -4,-26 0,-21 C 4,-26 16,-28 26,-22 C 18,-24 6,-21 0,-15 C -6,-21 -18,-24 -26,-22 Z", "#cfc8d8", op=.55)
    for sx in (-1, 1):
        inner += P(f"M {sx * 6},-18 C {sx * 15},-22 {sx * 21},-16 {sx * 20},-4 C {sx * 19},12 {sx * 17},26 {sx * 12},31 "
                   f"C {sx * 8},24 {sx * 6},6 {sx * 6},-18 Z", "#d2cbd9", op=.9)
    # midline: a faint crease of bone from brow to chin
    inner += P("M 0,-15 C 1,10 1,36 0,58", stroke="#c7bfd0", sw=1.2, op=.8)
    # specular: forehead sheen and left cheekbone
    inner += P("M -22,-34 C -14,-43 2,-45 12,-40 C 2,-40 -10,-36 -18,-28 Z", "#ffffff", op=.95)
    inner += P("M -27,-2 C -26,10 -22,22 -15,32 C -21,22 -24,10 -24,-2 Z", "#ffffff", op=.8)
    g += _clipg(d, inner)
    g += _cres(d, -3, 0, VIO, op=.9, flt="glow")
    g += P(d, stroke=INK, sw=2.4)
    # eye slits: tapered, very slightly canted (predatory), carved dark with a lit core
    for sx in (-1, 1):
        top, bot = (sx * 9.5, -16), (sx * 12.5, 26)
        slit = f"M {top[0]},{top[1]} C {sx * 14.5},-6 {sx * 15.5},12 {bot[0]},{bot[1]} C {sx * 9.5},12 {sx * 8.5},-6 {top[0]},{top[1]} Z"
        if glow:
            g += P(f"M {sx * 11},-12 L {sx * 12.5},22", stroke=VIO, sw=15, op=.75, flt="blur6")
        g += P(slit, "#160828", stroke=INK, sw=1.3)
        if glow:
            g += P(f"M {sx * 10.8},-11 C {sx * 12.4},0 {sx * 12.8},10 {sx * 12.2},20", stroke=VIO, sw=4.4, op=.9, flt="glow")
            g += P(f"M {sx * 10.9},-9 C {sx * 12.3},0 {sx * 12.6},10 {sx * 12.1},18", stroke="#ffffff", sw=2, flt="glow")
        else:
            g += P(f"M {sx * 10.8},-11 C {sx * 12.4},0 {sx * 12.8},10 {sx * 12.2},20", stroke="#6a4a9a", sw=1.6)
    if crack:
        cr = "M -1,-47 L -4,-33 L 2,-24 L -2,-8 L 3,6 L -2,22 L 2,38 L -1,52 L 0,63"
        g += P(cr, stroke=INK, sw=3.4) + P(cr, stroke=VIO, sw=1.8, flt="glow2") + P(cr, stroke="#f4ecff", sw=.8)
        for b in ("M -2,-8 L -12,-2 L -16,6", "M 3,6 L 12,12 L 14,20", "M 2,-24 L 10,-30", "M -2,22 L -9,30"):
            g += P(b, stroke=INK, sw=2) + P(b, stroke=VIO, sw=1, flt="glow")
        g += P("M -4,-47 L 0,-40 L 5,-47 Z", "#2a1a40", stroke=INK, sw=1.2)
    return G(g, x, y, s)


def _hush_mist(seam):
    """the mist goes perfectly still: flat, level bands and a black-mirror sheen."""
    out = []
    out.append(E(0, 958, 260, 40, "#2a1d52", op=.7, flt="blur14"))
    out.append(mist(-300, 900, 600, 80, n=7, color="#3a2a6a", op=.5, seed=3, rmin=90, rmax=170))
    # black mirror under the feet and a faint inverted echo of the glow
    out.append(E(0, 968, 200, 12, "#05030a", op=.9, flt="blur6"))
    out.append(E(0, 974, 120, 5, seam, op=.3, flt="blur6"))
    # dead-level strata: the stillness reads as ruler-straight, unbroken edges
    for y, w, o in ((928, 250, .16), (946, 200, .22), (980, 290, .28)):
        out.append(R(-w, y - 7, 2 * w, 7, "#6a4eb0", op=round(o * .6, 2), flt="blur2"))
        out.append(P(f"M {-w},{y} L {w},{y}", stroke="#a58ae0", sw=1, op=o))
    # droplets hanging in the air, not falling
    rnd = random.Random(31)
    for _ in range(18):
        x, y = rnd.uniform(-215, 215), rnd.uniform(560, 930)
        if abs(x) < 120 and y < 900:
            continue
        out.append(C(x, y, rnd.uniform(.9, 2), "#e0d2ff", op=round(rnd.uniform(.4, .85), 2), flt="glow"))
    return "".join(out)


def _edges(c, ws):
    """left / right edge point lists of a ribbon along centre points c."""
    L, R = [], []
    n = len(c)
    for i, (x, y) in enumerate(c):
        a, b = c[max(i - 1, 0)], c[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l, dx / l
        L.append((x + nx * ws[i] / 2, y + ny * ws[i] / 2))
        R.append((x - nx * ws[i] / 2, y - ny * ws[i] / 2))
    return L, R


def _torn_hem(x0, x1, n, y0, seed, lens=(110, 200), long_every=(2, 7, 10), floor=958, depth=(24, 60), drift=30):
    """path fragment (starting with L/C, no M) that runs a torn, tendril-fringed hem from (x0, ~y0) to (x1, ~y0)."""
    rnd = random.Random(seed)
    sp = (x1 - x0) / n
    out, prev = "", None
    tips = []
    for i in range(n):
        xa = x0 + i * sp
        xc = xa + sp / 2
        yr = y0 + 40 * abs(math.sin(i * 1.9 + .3)) + rnd.uniform(-12, 12)
        L = rnd.uniform(*lens) + (70 if i in long_every else 0)
        L = min(yr + L, floor) - yr
        s = (xc / max(abs(x0), abs(x1))) * rnd.uniform(.5, 1.3) * drift + rnd.uniform(-12, 12)
        b = rnd.uniform(-12, 12)
        c = _bz((xc, yr), (xc + b, yr + L * .35), (xc + s - b, yr + L * .7), (xc + s, yr + L), 12)
        ws = [sp * 1.04 * (1 - i_ / 11) ** .8 for i_ in range(12)]
        Lp, Rp = _edges(c, ws)
        if prev is None:
            out += f" L {_n(Lp[0][0])},{_n(Lp[0][1])}"
        else:
            nx_ = (prev[0] + Lp[0][0]) / 2
            ny_ = min(prev[1], Lp[0][1]) - rnd.uniform(*depth)
            out += f" Q {_n(nx_)},{_n(ny_)} {_n(Lp[0][0])},{_n(Lp[0][1])}"
        out += _cr(Lp) + _cr(Rp[::-1])
        prev = Rp[0]
        tips.append((c, ws))
    return out, tips


def _hush_mantle(seam):
    """drowned cloak: hangs from behind the shoulders, its torn hem fraying into still tendrils."""
    out = []
    hem, tips = _torn_hem(-214, 214, 12, 690, seed=4)
    body = ("M 46,196 C 60,178 70,156 78,134 C 88,156 100,176 116,192 C 150,214 166,270 178,360 C 190,470 202,580 214,690 "
            "L -214,690 C -202,580 -190,470 -178,360 C -166,270 -150,214 -116,192 C -100,176 -88,156 -78,134 C -70,156 -60,178 -46,196 Z")
    # rebuild: left side down, torn hem left->right, right side up
    body = ("M -40,214 C -80,200 -120,198 -148,212 C -166,250 -172,300 -178,360 C -190,470 -202,580 -214,690"
            + hem + " C 202,580 190,470 178,360 C 172,300 166,250 148,212 C 120,198 80,200 40,214 Z")
    fill, gd = _lg([(0, "#09070f", 1), (.45, "#130e21", 1), (.8, "#1d1534", 1), (1, "#130e22", 1)])
    pid, df = _ref(body)
    out.append(gd + df + _u(pid, fill))
    inner = ""
    # long soft folds fanning from the shoulders (lit ridge left, valley right)
    for x0, x1 in ((-122, -200), (-86, -136), (-44, -62), (44, 52), (86, 126), (122, 196)):
        c = _bz((x0, 220), (x0 + (x1 - x0) * .3, 420), (x1 - 6, 600), (x1, 790), 9)
        inner += P(_ribbon(c, [3 + 22 * math.sin(math.pi * i / 8) ** .7 for i in range(9)]), "#030207", op=.7)
        c = _bz((x0 - 12, 240), (x0 - 12 + (x1 - x0) * .3, 430), (x1 - 18, 600), (x1 - 14, 760), 9)
        inner += P(_ribbon(c, [1 + 6 * math.sin(math.pi * i / 8) for i in range(9)]), "#4a3a78", op=.3)
    # sheen and inner-edge shading along each tendril
    for c, ws in tips:
        cc, ww = c[2::2] + [c[-1]], ws[2::2] + [ws[-1]]
        Lp, Rp = _edges(cc, [w * .5 for w in ww])
        inner += P(_line([(x - 3, y) for x, y in Lp]), stroke="#5a4a8a", sw=1.4, op=.45)
        inner += P(_ribbon([(x + ww[i] * .22, y) for i, (x, y) in enumerate(cc)], [w * .35 * min(1, i / 1.5) for i, w in enumerate(ww)]), "#040208", op=.6)
    inner += E(0, 880, 190, 80, seam, op=.16, flt="blur14")
    out.append(_clipg(body, inner, ref=pid))
    out.append(_clipg("M 120,0 L 400,0 L 400,1000 L 120,1000 Z", _cres(body, -4, 0, seam, op=.7, ref=pid), flt="glow"))
    out.append(_clipg("M -400,0 L -120,0 L -120,1000 L -400,1000 Z", _cres(body, 2.5, 2, "#6a5a9a", op=.4, ref=pid)))
    out.append(_u(pid, stroke=INK, sw=2.4))
    # a few loose fraying wisps
    out.append(tendrils(-200, 760, 200, 760, 9, 150, "#0a0712", seed=9, w=(4, 8), sway=30, op=.85))
    return "".join(out)


def _hush_crest(seam):
    """small swept fins at the temples of the obsidian skull."""
    out = []
    blades = [((-27, 84), (-46, 66), (-56, 42), (-74, 22), 20),
              ((-31, 108), (-52, 104), (-66, 92), (-86, 80), 14)]
    for side in (1, -1):
        f = (lambda p: p) if side < 0 else (lambda p: (-p[0], p[1]))
        for p0, p1, p2, p3, w in blades[::-1]:
            d = _strand(f(p0), f(p1), f(p2), f(p3), w, 0, 16, 1.6)
            out.append(_plate(d, base="#100d18", hi="#4e4670", shade=(-5, -5), spec=(2, 2.4), spec_op=.6,
                              rim=seam if side > 0 else None, rw=2.4, sw=1.8))
    return "".join(out)


def _hush_collar(seam):
    """the mantle stands up behind the head in a high collar whose top edge is torn into still points."""
    out = []
    rnd = random.Random(17)
    cx, cy = 0, 176
    pts = []
    n = 9
    for i in range(n + 1):
        t = i / n
        ang = math.radians(-160 + 140 * t)
        tip = 128 + 58 * math.sin(math.pi * t) ** 1.5 + rnd.uniform(-10, 10)
        pts.append(("tip", cx + math.cos(ang) * tip, cy + math.sin(ang) * tip))
        if i < n:
            ang2 = math.radians(-160 + 140 * (t + .5 / n))
            nr = tip * rnd.uniform(.62, .74)
            pts.append(("notch", cx + math.cos(ang2) * nr, cy + math.sin(ang2) * nr))
    d = "M -112,236 C -126,206 -134,186 {:.1f},{:.1f}".format(pts[0][1], pts[0][2])
    for k in range(1, len(pts)):
        kind, x, y = pts[k]
        px, py = pts[k - 1][1], pts[k - 1][2]
        if kind == "notch":   # from a tip, swoop concave into the notch
            d += f" Q {_n(px * .55 + x * .45 + (cx - px) * .05)},{_n(py * .4 + y * .6 + 6)} {_n(x)},{_n(y)}"
        else:                 # from a notch, rise along a gentle convex edge to the next tip
            d += f" Q {_n(x * .7 + px * .3)},{_n(y * .4 + py * .6)} {_n(x)},{_n(y)}"
    d += " C 134,186 126,206 112,236 Z"
    fill, gd = _rg([(0, "#2a1e48", 1), (.45, "#130e22", 1), (1, "#08060e", 1)], .5, .62, .6)
    out.append(gd + P(d, fill))
    inner = ""
    for i in range(1, len(pts), 2):
        kind, x, y = pts[i]
        inner += P(_ribbon(_bz((x, y), (x * .8, y + 30), (x * .4, cy - 10), (x * .2, cy + 40), 10), [1 + 9 * math.sin(math.pi * j / 9) for j in range(10)]),
                   "#030207", op=.6)
    for i in range(0, len(pts), 2):
        kind, x, y = pts[i]
        inner += P(_line([(x * .92, y + 10), (x * .7, y + 40), (x * .4, cy + 10)]), stroke="#4a3a78", sw=1.4, op=.4)
    inner += E(0, 110, 70, 80, seam, op=.35, flt="blur14")
    out.append(_clipg(d, inner))
    out.append(_clipg("M 40,-100 L 300,-100 L 300,400 L 40,400 Z", _cres(d, -3.4, 0, seam, op=.75), flt="glow"))
    out.append(P(d, stroke=INK, sw=2.2))
    return "".join(out)


# ---- limb pieces, authored along +y from the proximal joint; outer side = -x (mirrored for side +1) ----

def _leg_parts(side, seam):
    """(thigh L=215, shin L=195, knee) in local frames."""
    m = (lambda d: d) if side < 0 else _mx
    rimc = seam if side > 0 else None
    thigh_u = m("M -31,-14 C -37,28 -33,100 -24,166 C -21,190 -19,208 -16,226 L 16,226 C 18,202 22,150 26,100 C 30,50 28,6 24,-14 Z")
    thigh_p = m("M -28,4 C -35,50 -32,118 -20,170 C -16,186 -10,196 -4,204 C -2,160 -2,90 2,10 C -8,2 -18,1 -28,4 Z")
    thigh_in = m("M 6,10 C 2,70 2,140 4,192 C 12,200 18,198 20,186 C 24,150 26,110 24,70 C 22,40 18,18 6,10 Z")
    thigh = _plate(thigh_u, base="#08060c", hi="#1c1828", spec=None, rim=rimc, rim_op=.6)
    thigh += _plate(thigh_in, rim=rimc, shade=(-6, -8), hi="#2e2842")
    thigh += _plate(thigh_p, rim=None, shade=(-7, -8))
    thigh += _seam(m("M 4,16 C 0,80 0,150 2,196"), seam, 1.2, .75, .35)
    thigh += _glint(*((-19, 60) if side < 0 else (-15, 60)), 56, -84, 2.6, .8)
    shin_u = m("M -21,-6 C -32,22 -31,66 -21,108 C -14,150 -10,176 -9,200 L 9,200 C 10,172 16,140 22,100 C 27,60 25,18 19,-6 Z")
    shin_p = m("M -16,18 C -20,64 -14,134 -4,194 L 0,201 L 4,194 C 12,134 17,64 13,18 C 4,10 -7,10 -16,18 Z")
    shin = _plate(shin_u, base="#08060c", hi="#1c1828", spec=None, rim=rimc, rim_op=.6)
    shin += _plate(shin_p, rim=rimc, extra=P(m("M 0,14 C 6,12 11,13 13,18 C 17,64 12,134 4,194 L 0,201 Z"), "#030207", op=.6))
    shin += P(m("M 0,18 C 0,80 0,140 0,196"), stroke=INK, sw=1.3)
    shin += _glint(*((-7, 64) if side < 0 else (-7, 64)), 54, -87, 2.2, .8)
    knee = m("M -18,-18 C -25,-4 -21,16 -7,28 L 0,46 L 7,28 C 21,16 25,-4 18,-18 C 8,-25 -8,-25 -18,-18 Z")
    kn = _plate(knee, base="#15111e", hi="#5a5078", rim=rimc, sw=2, shade=(-6, -6))
    kn += _seam(m("M -15,-16 C -5,-10 5,-10 15,-16"), seam, 1.1, .8, .4)
    kn += _glint(*((-8, -8) if side < 0 else (-7, -9)), 14, -35, 2.4, .9)
    return thigh, shin, kn


def _foot(side, seam):
    m = (lambda d: d) if side < 0 else _mx
    out = ""
    top = m("M -12,-10 C -17,8 -23,26 -29,40 C -16,48 16,48 29,40 C 23,26 17,8 12,-10 Z")
    for x0, x1, l in ((-22, -42, 30), (-2, -5, 34), (18, 32, 30)):
        d = m(_strand((x0, 36), (x0 + (x1 - x0) * .3, 48), (x1, 56), (x1 + (x1 - x0) * .25, 36 + l), 13, 0, 12, .9))
        out += _plate(d, base="#16121f", hi="#5a5078", shade=(-2, -2), spec=(1.4, 1.4), spec_op=.7, sw=1.6)
    spur = m("M -24,20 C -38,24 -48,32 -56,44 C -42,40 -32,38 -22,36 Z")
    out = _plate(spur, sw=1.6) + _plate(top, rim=seam if side > 0 else None, sw=2) + out
    out += _seam(m("M -23,30 C -10,36 10,36 23,30"), seam, 1.1, .7, .3)
    return out


def _arm_parts(side, seam):
    """(upper L=175, fore L=165, elbow) in local frames."""
    m = (lambda d: d) if side < 0 else _mx
    rimc = seam if side > 0 else None
    up_u = m("M -22,-10 C -30,24 -28,80 -21,128 C -18,152 -15,168 -13,184 L 13,184 C 16,160 19,118 21,80 C 23,40 20,6 17,-10 Z")
    up_p = m("M -24,46 C -28,78 -25,118 -16,150 C -5,157 7,156 13,149 C 18,114 19,78 16,46 C 4,37 -12,37 -24,46 Z")
    upper = _plate(up_u, base="#08060c", hi="#1c1828", spec=None, rim=rimc, rim_op=.6)
    upper += _plate(up_p, rim=rimc)
    upper += _seam(m("M -21,52 C -8,44 6,44 14,52"), seam, 1.1, .7, .3)
    upper += _glint(*((-14, 86) if side < 0 else (-9, 86)), 34, -84, 2.2, .7)
    fo_u = m("M -15,-2 C -21,30 -19,96 -12,162 L 12,162 C 17,104 19,42 15,-2 Z")
    # vambrace: a blade that flares into a fin past the elbow
    fo_p = m("M -26,-6 C -44,4 -52,18 -60,40 C -44,34 -34,36 -28,44 C -26,82 -20,124 -12,160 L 6,158 C 12,112 16,62 15,20 C 4,4 -12,-6 -26,-6 Z")
    fore = _plate(fo_u, base="#08060c", hi="#1c1828", spec=None, rim=rimc, rim_op=.6)
    fore += _plate(fo_p, rim=rimc, extra=P(m("M -5,8 C -5,60 -3,110 -1,158 L 6,158 C 12,112 16,62 15,20 C 8,12 0,8 -5,8 Z"), "#030207", op=.5))
    fore += _seam(m("M -7,12 C -7,60 -5,110 -2,154"), seam, 1.2, .8, .35)
    fore += _glint(*((-22, 60) if side < 0 else (-4, 60)), 54, -82, 2.4, .8)
    elbow = m("M -12,-16 C -20,-10 -24,0 -26,14 C -16,10 -6,10 4,12 C 12,8 15,0 13,-8 C 7,-16 -2,-19 -12,-16 Z")
    el = _plate(elbow, base="#15111e", hi="#5a5078", rim=rimc, sw=2)
    el += _glint(*((-10, -6) if side < 0 else (-2, -6)), 12, -20, 2, .85)
    return upper, fore, el


def _hand(side, seam, curl=0.0):
    """long four-clawed hand hanging from the wrist at (0,0): three long fingers and an opposable thumb-claw."""
    m = (lambda d: d) if side < 0 else _mx
    rimc = seam if side > 0 else None
    out = ""
    palm = m("M -15,-6 C -21,18 -22,42 -18,64 C -6,71 8,71 18,62 C 21,40 20,16 15,-6 Z")
    fingers = ""
    for i, (bx, ang, L) in enumerate(((-13, 15, 118), (-1, 5, 134), (11, -5, 120))):
        a = math.radians(90 + ang)
        ex, ey = bx + math.cos(a) * L, 60 + math.sin(a) * L
        kx, ky = bx + math.cos(a) * L * .42, 60 + math.sin(a) * L * .42
        hook = 9 + curl * 16
        seg1 = _strand((bx, 56), (bx + (kx - bx) * .4, 56 + (ky - 56) * .4), (kx - 1, ky - 6), (kx, ky), 13, 10, 10)
        claw = _strand((kx, ky - 2), (kx + (ex - kx) * .4, ky + (ey - ky) * .4), (ex + hook * .5, ey - 12), (ex + hook, ey), 10, 0, 16, .8)
        fingers += _plate(m(seg1), base="#0e0b15", hi="#2a2438", shade=(-2, -2), spec=(1.2, 1), spec_op=.45, sw=1.6)
        fingers += _plate(m(claw), base="#17131f", hi="#7a6ea0", shade=(-3, -1), spec=(1.6, 1.2), spec_op=.8, sw=1.5,
                          rim=rimc, rw=1.8, rim_op=.75)
        fingers += _seam(m(f"M {kx - 4:.1f},{ky - 3:.1f} L {kx + 4:.1f},{ky - 1:.1f}"), seam, 1, .85, .35)
    thumb = _strand((16, 16), (30, 34), (34, 58), (24, 92 + curl * 8), 12, 0, 14, .85)
    out += _plate(m(thumb), base="#17131f", hi="#7a6ea0", shade=(-3, -1), spec=(1.6, 1.2), spec_op=.75, sw=1.5)
    out += fingers
    out += _plate(palm, rim=rimc, sw=2)
    out += _seam(m("M -13,12 C -4,16 4,16 13,12"), seam, 1, .7, .3)
    out += _glint(*((-9, 22) if side < 0 else (-5, 22)), 22, -72, 2.2, .8)
    return out


def _hush_torso(seam):
    out = []
    # matte sinew under-layer: broad chest, wasp waist, narrow pelvis
    torso = ("M -20,178 C -48,186 -84,194 -106,208 C -114,232 -108,258 -100,278 C -90,316 -62,366 -46,400 "
             "C -40,418 -40,434 -44,448 C -56,462 -66,478 -66,498 C -44,510 -20,518 0,528 C 20,518 44,510 66,498 "
             "C 66,478 56,462 44,448 C 40,434 40,418 46,400 C 62,366 90,316 100,278 C 108,258 114,232 106,208 C 84,194 48,186 20,178 Z")
    out.append(_plate(torso, base="#0a0810", hi="#1e1930", spec=None, rim=seam, rim_op=.75, sw=2.6))
    sin = ""
    for k in range(9):
        y = 300 + k * 16
        w = max(18, 80 - k * 7)
        sin += P(f"M {-w:.0f},{y} C {-w * .5:.0f},{y + 8} {-12},{y + 10} 0,{y + 8}", stroke="#221b33", sw=1.3)
        sin += P(f"M {w:.0f},{y} C {w * .5:.0f},{y + 8} {12},{y + 10} 0,{y + 8}", stroke="#221b33", sw=1.3)
    out.append(_clipg(torso, sin))
    # violet light leaking between the ribs
    for k in range(3):
        y0 = 300 + k * 30
        for sx in (-1, 1):
            out.append(_seam(f"M {sx * 12},{y0 + 18} C {sx * 40},{y0 + 22} {sx * 64},{y0 + 30} {sx * (80 - k * 14)},{y0 + 50}", seam, 1.2, .55, .5))
    # rib plates: blades sweeping from the sternum around the flank, gripping the waist like fingers
    for k in range(3):
        y0 = 292 + k * 30
        for sx in (-1, 1):
            c = [(sx * 8, y0), (sx * 36, y0 + 1), (sx * 66, y0 + 10), (sx * (90 - k * 14), y0 + 36 + k * 4)]
            d = _ribbon(_bz(*c, 12), [17 - k * 1.5 - i * (13 - k) / 11 for i in range(12)])
            out.append(_plate(d, rim=seam if sx > 0 else None, rim_op=.6, shade=(-4, -5), sw=1.8, hi="#463e60"))
            if sx < 0:
                out.append(_glint(-34, y0 - 1, 20, -4, 1.6, .65))
    # abdominal keel: a column of small plates narrowing into the waist
    keel = "M 0,290 C 12,300 16,330 14,360 C 12,388 8,410 0,436 C -8,410 -12,388 -14,360 C -16,330 -12,300 0,290 Z"
    out.append(_plate(keel, shade=(-5, -5), sw=1.8, hi="#4a4266",
                      extra=P("M 0,292 C 4,330 4,400 0,434 C 12,404 15,370 14,350 C 15,320 10,300 0,292 Z", "#030207", op=.55)))
    for k, y in enumerate((322, 354, 386)):
        w = 13 - k * 2
        out.append(_seam(f"M {-w},{y - 6} L 0,{y} L {w},{y - 6}", seam, 1, .6, .3))
    out.append(_glint(-7, 318, 30, -84, 1.8, .7))
    # pectoral plates
    for sx in (-1, 1):
        d = (f"M {sx * 5},212 C {sx * 30},204 {sx * 70},204 {sx * 98},218 C {sx * 106},238 {sx * 102},260 {sx * 92},278 "
             f"C {sx * 66},294 {sx * 32},298 {sx * 6},292 C {sx * 9},268 {sx * 9},240 {sx * 5},212 Z")
        out.append(_plate(d, rim=seam if sx > 0 else None, shade=(-12, -10), hi="#4a4266"))
        out.append(_seam(f"M {sx * 92},280 C {sx * 66},296 {sx * 32},300 {sx * 6},294", seam, 1.4, .85, .4))
    out.append(_glint(-58, 226, 46, -10, 3, .9) + _glint(-30, 238, 16, -14, 1.6, .7) + _glint(52, 224, 26, -10, 1.8, .4))
    # hip plates (faulds) and a central blade pointing to the crotch
    for sx in (-1, 1):
        d = (f"M {sx * 30},450 C {sx * 46},448 {sx * 60},454 {sx * 68},466 C {sx * 72},492 {sx * 68},522 {sx * 58},552 "
             f"C {sx * 52},526 {sx * 44},504 {sx * 32},488 Z")
        out.append(_plate(d, rim=seam if sx > 0 else None, shade=(-7, -7)))
        out.append(_glint(sx * 46 - 6, 462, 18, -30, 1.8, .7 if sx < 0 else .35))
    out.append(_hush_drape(seam))
    # sternum split with the core light inside (secondary in the glow hierarchy)
    out.append(P("M -5,212 C -8,240 -8,268 -5,294 L 5,294 C 8,268 8,240 5,212 Z", "#040208"))
    out.append(E(0, 252, 20, 40, seam, op=.4, flt="blur14"))
    out.append(P("M 0,218 C -3.4,240 -3.4,266 0,290 C 3.4,266 3.4,240 0,218 Z", seam, op=.9, flt="glow"))
    out.append(P("M 0,232 C -1.2,246 -1.2,262 0,276 C 1.2,262 1.2,246 0,232 Z", "#efe6ff"))
    return "".join(out)


def _hush_drape(seam):
    """a strip of the drowned cloak hanging from a narrow belt plate, fraying into tendrils between the knees."""
    out = []
    hem, tips = _torn_hem(-36, 40, 4, 600, seed=21, lens=(60, 120), long_every=(1,), depth=(30, 60), drift=10)
    d = "M -30,438 C -10,432 10,432 30,438 C 34,500 38,560 40,604" + hem[hem.index(" ", 2):] if False else None
    d = "M -26,440 C -10,436 10,436 26,440 C 30,500 36,560 40,600 L 40,604" + _rev_hem(hem, tips) + " L -36,604 C -34,560 -30,500 -26,440 Z"
    fill, gd = _lg([(0, "#0b0814", 1), (.6, "#151025", 1), (1, "#1e1634", 1)])
    out.append(gd + P(d, fill))
    inner = "".join(P(_ribbon(_bz((x, 450), (x + 2, 520), (x - 4, 580), (x + 2, 700), 10), [2 + 7 * math.sin(math.pi * i / 9) for i in range(10)]),
                      "#030207", op=.7) for x in (-14, 6, 24))
    inner += "".join(P(_line([(x - 8, 456), (x - 6, 540), (x - 10, 640)]), stroke="#4a3a78", sw=1.2, op=.4) for x in (-14, 6, 24))
    out.append(_clipg(d, inner))
    out.append(P(d, stroke=INK, sw=2))
    # belt plate holding it
    belt = "M -40,428 C -14,420 14,420 40,428 C 42,438 40,446 36,452 C 12,446 -12,446 -36,452 C -40,446 -42,438 -40,428 Z"
    out.append(_plate(belt, shade=(-5, -5), rim=None, sw=2))
    out.append(_seam("M -34,450 C -12,444 12,444 34,450", seam, 1.3, .8, .4))
    out.append(_glint(-20, 430, 18, -6, 1.8, .7))
    return "".join(out)


def _rev_hem(hem, tips):
    """the torn hem fragment runs left->right; we need right->left for the drape outline."""
    # re-trace: build from the tip ribbons in reverse order
    out, prev = "", None
    for c, ws in tips[::-1]:
        Lp, Rp = _edges(c, ws)
        if prev is None:
            out += f" L {_n(Rp[0][0])},{_n(Rp[0][1])}"
        else:
            out += f" Q {_n((prev[0] + Rp[0][0]) / 2)},{_n(min(prev[1], Rp[0][1]) - 30)} {_n(Rp[0][0])},{_n(Rp[0][1])}"
        out += _cr(Rp) + _cr(Lp[::-1])
        prev = Lp[0]
    return out


def _hush_shoulders(seam):
    out = []
    neck = "M -13,126 C -15,150 -20,174 -28,204 L 28,204 C 20,174 15,150 13,126 Z"
    out.append(_plate(neck, base="#08060c", hi="#1c1828", spec=None, rim=seam, rim_op=.5, sw=2))
    out.append(P("M -12,136 C -10,160 -7,182 -4,204 M 12,136 C 10,160 7,182 4,204", stroke="#2a2438", sw=1.4))
    for sx in (-1, 1):
        d = f"M {sx * 16},146 C {sx * 30},170 {sx * 56},186 {sx * 102},200 C {sx * 78},212 {sx * 44},214 {sx * 6},210 C {sx * 9},190 {sx * 11},168 {sx * 16},146 Z"
        out.append(_plate(d, rim=seam if sx > 0 else None, shade=(-6, -8)))
    out.append(_seam("M -98,204 C -60,212 -30,214 -6,212 M 98,204 C 60,212 30,214 6,212", seam, 1.2, .7, .35))
    return "".join(out)


def _pauldron(side, seam):
    """three layered plates; the top one sweeps up into a curling crest."""
    m = (lambda d: d) if side < 0 else _mx
    rimc = seam if side > 0 else None
    out = ""
    p3 = m("M -122,270 C -140,268 -158,276 -166,290 C -168,302 -164,312 -158,320 C -146,309 -134,304 -122,304 C -118,292 -118,280 -122,270 Z")
    p2 = m("M -108,232 C -130,230 -158,238 -174,254 C -178,272 -174,286 -166,296 C -150,283 -131,278 -112,278 C -106,262 -105,246 -108,232 Z")
    p1 = m("M -82,198 C -100,178 -132,170 -158,172 C -170,158 -176,142 -178,122 C -190,146 -186,172 -178,190 "
           "C -184,212 -182,234 -172,252 C -150,239 -122,234 -98,238 C -90,224 -85,212 -82,198 Z")
    out += _plate(p3, rim=rimc, shade=(-6, -6))
    out += _seam(m("M -164,312 C -148,305 -134,303 -122,305"), seam, 1.1, .55, .3)
    out += _plate(p2, rim=rimc, shade=(-8, -7))
    out += _seam(m("M -168,294 C -150,281 -131,278 -112,280"), seam, 1.3, .7, .35)
    out += _plate(p1, rim=rimc, shade=(-12, -9), hi="#4e4670")
    out += _seam(m("M -172,250 C -150,237 -122,234 -100,240"), seam, 1.5, .9, .45)
    out += P(m("M -98,196 C -118,186 -144,182 -166,190"), stroke="#05030a", sw=1.6, op=.8)
    gx = -148 if side < 0 else 116
    out += _glint(gx, 196, 40, -8, 3, .9 if side < 0 else .45) + _glint(gx + (8 if side < 0 else 30), 206, 14, -14, 1.6, .6)
    return out


def _hush_head(seam):
    out = []
    out.append(_hush_crest(seam))
    out.append(_plate("M -29,60 C -37,82 -37,118 -25,140 C -13,152 13,152 25,140 C 37,118 37,82 29,60 C 15,48 -15,48 -29,60 Z",
                      base="#0e0b15", hi="#2a2438", rim=seam, sw=2))
    # light spill from the slits onto the shell around the mask
    out.append(E(0, 96, 46, 40, seam, op=.25, flt="blur14"))
    out.append(hush_mask(0, 98, .9))
    return "".join(out)


@_scoped
def hush(seam=VIO, with_mist=True):
    """Full-body Hush, frame ~ x[-220,220] y[0,1000], feet at ~965."""
    out = []
    if with_mist:
        out.append(_hush_mist(seam))
    out.append(_hush_mantle(seam))
    out.append(_hush_collar(seam))
    # legs: weight on the viewer-left leg, the other relaxed and turned out
    legs = ((-1, (-38, 484), (-48, 700), (-50, 898)), (1, (38, 494), (48, 706), (66, 898)))
    for side, hip, knee, ank in legs:
        th, sh, kn = _leg_parts(side, seam)
        out.append(G(_foot(side, seam), ank[0], ank[1] - 2))
        out.append(_limb(knee, ank, sh, 195))
        out.append(_limb(hip, knee, th, 215))
        out.append(_limb(knee, (knee[0], knee[1] + 10), kn))
    out.append(_hush_torso(seam))
    # arms: long, held a little off the body; the right hand slightly forward and curled
    arms = ((-1, (-120, 240), (-148, 410), (-160, 574), 0.0), (1, (120, 232), (152, 400), (156, 566), 0.35))
    for side, sh_, el_, wr_, curl in arms:
        up, fo, el = _arm_parts(side, seam)
        out.append(G(_hand(side, seam, curl), wr_[0], wr_[1], rot=side * -4))
        out.append(_limb(el_, wr_, fo, 165))
        out.append(_limb(sh_, el_, up, 175))
        out.append(_limb(el_, (el_[0], el_[1] + 10), el))
    out.append(_hush_shoulders(seam))
    for side in (-1, 1):
        out.append(_pauldron(side, seam))
    out.append(G(G(_hush_head(seam), 0, -170), 0, 170, rot=-5))
    return "".join(out)


# =================================================================== WRACKS

FLESH = "#120c1a"        # oily wrack flesh
FLESH_HI = "#3a2c52"
FLESH_DK = "#06040a"
OIL = "#7fd0cc"          # faint oil-slick iridescence
LIP = "#b9a9c4"


def _spline(pts, k=6):
    """sample a Catmull-Rom spline through (x, y, w) points -> (centre points, widths)."""
    c, ws = [], []
    n = len(pts)
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        for j in range(k):
            t = j / k
            t2, t3 = t * t, t * t * t
            f = lambda a, b, c_, d: .5 * (2 * b + (-a + c_) * t + (2 * a - 5 * b + 4 * c_ - d) * t2 + (-a + 3 * b - 3 * c_ + d) * t3)
            c.append((f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])))
            ws.append(p1[2] + (p2[2] - p1[2]) * t)
    c.append(pts[-1][:2])
    ws.append(pts[-1][2])
    return c, ws


def _flesh(d, base=FLESH, hi=FLESH_HI, rim=None, top_rim=True, sw=1.8, shade=(-8, -8), spec_op=.4, oil=True, extra=""):
    """oily, glossy wrack flesh: gradient, cel shadow, rim along the top edge, oil sheen."""
    fill, gd = _lg([(0, hi, 1), (.35, mix(hi, base, .55), 1), (.7, base, 1), (1, mix(base, "#000000", .5), 1)], .3, 0, .6, 1)
    pid, df = _ref(d)
    out = gd + df + _u(pid, fill)
    out += _cres(d, shade[0], shade[1], FLESH_DK, op=.75, ref=pid)
    out += extra
    if spec_op:
        out += _cres(d, 2, 2.4, "#cbb8ff", op=spec_op, ref=pid)
    if oil:
        out += _cres(d, 0, 4.5, OIL, op=.14, ref=pid)
    if rim:
        out += (_cres(d, 0, 3, rim, op=.85, flt="glow", ref=pid) if top_rim else _cres(d, -3, 0, rim, op=.8, flt="glow", ref=pid))
    if sw:
        out += _u(pid, stroke=INK, sw=sw)
    return out


def _wisps(pts, seed, col="#1a1228", hi="#3c2c5a", n=None, length=(30, 70), w=(6, 14), lean=(-0.6, 0.2), op=.85, up=True):
    """smoke wisps rising (or trailing) from a list of anchor points."""
    rnd = random.Random(seed)
    out = soft = ""
    for (x, y) in pts:
        L = rnd.uniform(*length)
        a = math.radians(-90 + math.degrees(rnd.uniform(*lean)) if up else 180 + math.degrees(rnd.uniform(*lean)))
        ex, ey = x + math.cos(a) * L, y + math.sin(a) * L
        cx_ = rnd.uniform(-1, 1) * L * .35
        ww = rnd.uniform(*w)
        d = _strand((x, y), (x + cx_ * .3, y + (ey - y) * .35), (ex - cx_, y + (ey - y) * .7), (ex + cx_ * .4, ey), ww, 0, 12, .9)
        out += P(d, col, op=op)
        out += _cres(d, 1.6, 1.6, hi, op=.4)
        soft += E(x + (ex - x) * .4, y + (ey - y) * .4, ww * 1.4, L * .35, col, op=.5)
    return f'<g filter="url(#blur6)">{soft}</g><g filter="url(#smoke)">{out}</g>'


def _mouth(x, y, s=1.0, ang=0, open_=.5, rim=VIO, glow=True):
    """a small whispering mouth: a wide slack slit with fleshy lips, needle teeth, drool; a faint light deep inside.
    Wide and low (about 28 x 12) with drooping corners, so it never reads as an eye."""
    o = 1.6 + open_ * 4.2
    lips = f"M -14,0 C -9,{-o - 2:.1f} 9,{-o - 2:.1f} 14,0 C 9,{o + 5.5:.1f} -9,{o + 5.5:.1f} -14,0 Z"
    hole = f"M -11,.6 C -6,{-o:.1f} 6,{-o:.1f} 11,.6 C 6,{o + 1.4:.1f} -6,{o + 1.4:.1f} -11,.6 Z"
    g = P("M -17,1 C -10,-7 10,-7 17,1 C 10,12 -10,12 -17,1 Z", "#050308", op=.5, flt="blur2")
    g += P(lips, LIP, stroke=INK, sw=1.1)
    g += P(f"M -10,{o + 2.6:.1f} C -5,{o + 4.6:.1f} 5,{o + 4.6:.1f} 10,{o + 2.6:.1f}", stroke="#ffffff", sw=.9, op=.35)
    g += P(hole, "#0a0410")
    if glow:
        g += _clipg(hole, E(0, o * .7, 8, max(1.2, o * .5), rim, op=.4, flt="blur2"))
    teeth = "".join(f"M {tx},{-o * .9:.1f} L {tx + 1},{-o * .9 + L:.1f} L {tx + 2},{-o * .9:.1f} Z "
                    for tx, L in ((-8, 2.6), (-5, 3.8), (-2, 3), (1, 4), (4, 3), (7, 2.4)))
    teeth += "".join(f"M {tx},{o * .8:.1f} L {tx + 1},{o * .8 - L:.1f} L {tx + 2},{o * .8:.1f} Z "
                     for tx, L in ((-6.5, 2.4), (-3, 3.2), (.5, 3), (4, 2.6)))
    g += P(teeth, "#e8e0ea")
    g += P(f"M -9,{-o - 1.1:.1f} C -4,{-o - 2.4:.1f} 4,{-o - 2.4:.1f} 8,{-o - 1.4:.1f}", stroke="#ffffff", sw=.9, op=.7)
    # slack corners pulled down into the flesh
    g += P("M -14,0 C -16,2 -17,5 -16,8 M 14,0 C 16,2 17,5 16,8", stroke="#2a2036", sw=1, op=.9)
    # a string of drool from the lower lip
    g += P(f"M 4,{o + 3.5:.1f} C 4.4,{o + 7:.1f} 3.6,{o + 9:.1f} 4.2,{o + 11:.1f} C 5.6,{o + 12:.1f} 6,{o + 9:.1f} 5.4,{o + 3.5:.1f} Z",
           "#8a7aa8", op=.75)
    return G(g, x, y, s, rot=ang)


@_scoped
def murmur_skull(rim=VIO, jaw_open=6, mouths=True):
    """eyeless hyena-like head facing -x, held low and forward as if sniffing; neck root near (-60,-110).
    Heavy domed cranium, big round ears, a short blunt muzzle with a wet nose pad, a deep crushing jaw,
    needle fangs, and two whispering mouths on the jaw."""
    out = []
    # smoke mane bristling off the back of the skull
    out.append(_wisps([(-70, -152), (-82, -166), (-62, -134)], seed=5, length=(26, 50), w=(8, 13), lean=(.2, .9), op=.7))
    # far ear, behind the skull
    ear = "M -84,-156 C -80,-178 -84,-198 -96,-205 C -110,-212 -122,-200 -119,-182 C -117,-170 -110,-162 -102,-158 Z"
    out.append(G(_flesh(ear, base="#07050b", hi="#191222", sw=1.8, shade=(-4, -4), spec_op=.15, oil=False), 15, 5))
    # mouth interior with a faint glow
    out.append(P("M -96,-98 C -130,-99 -170,-100 -196,-100 L -192,-78 C -160,-80 -124,-85 -96,-88 Z", "#07030c"))
    out.append(E(-146, -90, 44, 6, rim, op=.35, flt="blur6"))
    # lower jaw: deep and heavy, hinged far back under the ear; drops by jaw_open
    jaw = ("M -92,-100 C -112,-98 -150,-97 -181,-96 C -193,-96 -198,-90 -196,-84 C -193,-75 -181,-70 -163,-70 "
           "C -136,-70 -112,-74 -94,-80 C -82,-84 -80,-95 -92,-100 Z")
    lowt = "".join(f"M {x},-92 Q {x + .3},{-92 - L * .6:.1f} {x + 1.3},{-92 - L} Q {x + 2.4 + L * .08:.1f},{-92 - L * .5:.1f} {x + 2.6 + L * .12:.1f},-92 Z "
                   for x, L in ((-189, 6), (-184.5, 13), (-178, 6), (-172, 8), (-165, 5), (-158, 7), (-151, 5), (-144, 6), (-137, 4)))
    j = P(lowt, "#ddd3e6", stroke=INK, sw=.6)
    jx = P("M -190,-80 C -172,-73 -140,-73 -100,-80", stroke="#05030a", sw=1.6, op=.6)
    jx += P("M -186,-90 C -160,-92 -130,-92 -100,-94", stroke="#2a2036", sw=1)
    j += _flesh(jaw, base="#0e0a15", hi="#2a2038", rim=None, sw=1.8, shade=(-4, -6), spec_op=.25, oil=False, extra=jx)
    j += _glint(-162, -77, 26, -3, 1.6, .45)
    if mouths:     # whispering mouths along the jaw, below the lip line (never where eyes would be)
        j += _mouth(-150, -80, .5, -2, .35, rim) + _mouth(-123, -82, .44, -6, .6, rim)
    out.append(G(G(j, 92, 100), -92, -100, rot=-jaw_open * .9))
    # strings of drool bridging the jaws
    for x in (-166, -142, -118):
        out.append(P(_strand((x, -98), (x - 1, -94), (x + 1, -90), (x, -86), 2.2, .8, 8), "#2a2036", op=.85))
    # needle overbite: upper fangs hang past the lip (drawn under the skull so their roots are hidden)
    upt = "".join(f"M {x},-102 Q {x + .3},{-102 + L * .6:.1f} {x + 1.4},{-102 + L} Q {x + 2.6 + L * .08:.1f},{-102 + L * .5:.1f} {x + 2.8 + L * .14:.1f},-102 Z "
                  for x, L in ((-197, 9), (-192.5, 10), (-187.5, 22), (-180, 11), (-174, 14), (-167, 10), (-160.5, 13), (-153.5, 9),
                               (-147, 11), (-140, 8), (-133.5, 9), (-127, 7)))
    out.append(P(upt, "#ece6f0", stroke=INK, sw=.7))
    # skull: domed cranium with a crest, steep brow, short blunt muzzle; no eyes at all
    sk = ("M -58,-104 C -54,-128 -60,-152 -80,-164 C -98,-175 -124,-175 -142,-164 C -154,-157 -162,-148 -170,-142 "
          "C -180,-138 -192,-135 -199,-128 C -205,-121 -206,-109 -201,-101 C -197,-97 -188,-96 -178,-97 "
          "C -152,-98 -122,-96 -96,-94 C -80,-93 -64,-96 -58,-104 Z")
    ex = ""
    # vestigial socket: skin stretched smooth over where an eye should be, under a heavy brow
    ex += E(-146, -138, 16, 8, "#05030a", op=.5, flt="blur2", rot=-12)       # soft hollow, no lid, no slit
    ex += P("M -166,-142 C -154,-153 -136,-155 -122,-148", stroke="#4a3a62", sw=1.6, op=.7)   # heavy brow ridge
    ex += P("M -154,-134 C -150,-131 -145,-130 -140,-131 M -150,-129 C -146,-127 -142,-126 -138,-127", stroke="#2a2036", sw=.9, op=.6)
    # zygomatic ridge, the hollow under it and the swollen jaw muscle
    ex += P("M -150,-124 C -132,-129 -108,-129 -86,-122 C -98,-114 -124,-112 -150,-116 Z", "#05030a", op=.45)
    ex += P("M -154,-127 C -132,-133 -106,-133 -84,-126", stroke="#4a3a62", sw=1.4, op=.6)
    ex += P("M -126,-112 C -108,-117 -84,-114 -68,-104 C -78,-97 -96,-95 -118,-97 C -126,-101 -129,-107 -126,-112 Z", "#3a2c52", op=.35)
    # sniffing wrinkles across the muzzle and a fold at the gape
    for i, x in enumerate((-188, -181, -174)):
        ex += P(f"M {x},{-133 + i * 1.5} C {x - 3},{-128 + i} {x - 2},{-122 + i} {x + 2},{-117 + i}", stroke="#2a2036", sw=1.3)
    ex += P("M -112,-96 C -104,-101 -97,-103 -88,-100", stroke="#05030a", sw=1.5, op=.7)
    ex += P("M -66,-122 C -72,-136 -74,-148 -80,-158", stroke="#05030a", sw=2, op=.5)
    out.append(_flesh(sk, rim=rim, sw=2.2, shade=(-6, -9), extra=ex))
    out.append(P("M -152,-99 C -128,-94 -104,-93 -86,-97 C -102,-90 -128,-89 -154,-94 Z", "#0e0914", op=.8))
    # big wet nose pad on the blunt muzzle
    nose = "M -206,-112 C -207,-122 -200,-129 -191,-128 C -186,-121 -187,-110 -193,-103 C -199,-101 -205,-105 -206,-112 Z"
    out.append(P(nose, "#040207", stroke=INK, sw=1.4) + E(-198, -121, 3.4, 1.7, "#ffffff", op=.55)
               + P("M -205,-109 C -202,-106 -199,-105 -195,-107", stroke="#3a2c52", sw=1.1))
    # near ear: big, round, tilted back, a notch torn out of its rim
    ear_n = "M -84,-156 C -80,-178 -84,-198 -94,-204 L -98,-198 L -102,-207 C -114,-209 -122,-198 -119,-182 C -117,-170 -110,-162 -102,-158 Z"
    inner = P("M -90,-162 C -88,-178 -92,-194 -100,-198 C -108,-200 -114,-192 -112,-180 C -110,-170 -104,-164 -98,-162 Z", "#05030a", op=.85)
    inner += P("M -96,-170 C -97,-180 -100,-188 -104,-191", stroke="#4a3a62", sw=1.1, op=.6)
    out.append(_flesh(ear_n, rim=rim, top_rim=False, sw=2, shade=(-4, -5), spec_op=.45, oil=False, extra=inner))
    # oily highlights: a long streak along the crest, glints on the brow and muzzle
    out.append(_glint(-116, -168, 42, 3, 2.6, .8) + _glint(-189, -132, 16, 32, 1.8, .7) + _glint(-74, -146, 14, 60, 1.6, .5))
    out.append(P("M -66,-152 C -88,-170 -120,-174 -148,-160", stroke=OIL, sw=1.2, op=.35))
    # the whole head hangs low and forward from the neck root
    return G(G("".join(out), 60, 110), -60, -110, rot=-18)


@_scoped
def murmur(s=1, facing=-1, chest=True, rim=VIO):
    """hyena-like smoke beast in profile: heavy high shoulders under a bristling smoke mane, a back that
    slopes steeply down to small low hindquarters, thick jointed forelegs, crouched hind legs and the head
    held low and forward, sniffing. Origin at feet centre; faces -x (facing=-1) or +x (facing=1)."""
    far, near = "#0a0710", FLESH
    out = [E(40, 0, 140, 7, "#000000", op=.55, flt="blur6")]

    def leg(pts, col, knobs=(), paw=None, paw_s=1.0, hi="#1c1428", rim_=None):
        c, ws = _spline(pts, 6)
        d = _ribbon(c, ws)
        g = ""
        for kx, ky, rx, ry in knobs:      # joint knobs bulging out behind the leg (elbow, wrist pad, hock)
            g += E(kx, ky, rx, ry, col, stroke=INK, sw=1.4) + E(kx - rx * .25, ky - ry * .3, rx * .45, ry * .35, hi, op=.6)
        ex = P(_line([(x + 3, y) for x, y in c[3:-3]]), stroke="#3a2c52", sw=1.2, op=.5) if col != far else ""
        g += _flesh(d, base=col, hi=hi, rim=None, sw=1.7, shade=(-5, -3), spec_op=.35 if col != far else .15, oil=False, extra=ex)
        if rim_:
            g += _clipg(d, _cres(d, -2.6, 0, rim_, op=.45))
        if paw:
            g += G(_paw(0, 0, col), paw[0], paw[1], paw_s)
        return g

    # far legs (darker, behind the body)
    out.append(leg([(2, -114, 38), (4, -84, 27), (1, -56, 20), (-2, -30, 15), (-7, -13, 14), (-13, -4, 13)], far,
                   knobs=((14, -84, 9, 11), (5, -28, 5, 6)), paw=(-16, 0), paw_s=1.15))
    out.append(leg([(108, -112, 34), (96, -86, 22), (88, -64, 13), (100, -44, 10), (112, -28, 8), (108, -12, 8), (104, -3, 7)], far,
                   knobs=((115, -28, 4, 5),), paw=(100, 0), paw_s=.95))
    # near legs: thick foreleg stepping forward, thinner crouched hind leg with a sharp hock
    out.append(leg([(-28, -114, 44), (-30, -84, 31), (-34, -56, 22), (-38, -30, 16), (-44, -13, 15), (-50, -4, 14)], near,
                   knobs=((-16, -84, 10, 13), (-28, -28, 6, 7)), paw=(-54, 0), paw_s=1.3, hi="#3a2c52", rim_=rim))
    out.append(leg([(124, -112, 40), (112, -86, 26), (104, -64, 15), (116, -44, 11), (130, -28, 9), (126, -12, 8), (122, -3, 8)], near,
                   knobs=((133, -28, 5, 6),), paw=(118, 0), paw_s=1.0, hi="#3a2c52", rim_=rim))
    # short bushy tail hanging off the low rump
    tail = _strand((150, -120), (168, -114), (176, -92), (170, -66), 20, 5, 14, .9)
    out.append(_flesh(tail, base="#0e0a16", sw=1.4, spec_op=.2, oil=False))
    out.append(_wisps([(170, -70), (166, -84)], seed=8, length=(18, 34), w=(6, 10), lean=(-.2, .6), up=False, op=.7))
    # bristling mane: stiff smoke spikes from the back of the head over the withers, shortening down the back
    rnd = random.Random(12)
    top = [(-86, -162), (-72, -172), (-58, -180), (-44, -188), (-30, -196), (-16, -201), (-2, -205), (12, -206),
           (26, -204), (40, -199), (54, -192), (68, -184), (82, -175), (96, -166)]
    mane = ""
    for i, (x, y) in enumerate(top):
        t = i / (len(top) - 1)
        L = (26 + 46 * math.sin(math.pi * min(1, t * 1.25)) ** .8) * rnd.uniform(.8, 1.15)
        a = math.radians(-90 + 24 + 22 * t + rnd.uniform(-8, 8))
        ex_, ey_ = x + math.cos(a) * L, y + 8 + math.sin(a) * L
        d = _strand((x - 4, y + 10), (x + (ex_ - x) * .3, y + 2), (ex_ - 4, ey_ + L * .2), (ex_, ey_), rnd.uniform(11, 15), 0, 12, .8)
        mane += _flesh(d, base="#120c1c", hi="#4a3a6e", rim=rim if i % 2 == 1 else None, top_rim=False, sw=1.3,
                       shade=(-2, -2), spec_op=.4, oil=False)
    out.append(mane)
    out.append(_wisps(top[1::2], seed=7, length=(30, 60), w=(9, 16), lean=(.3, 1.0), op=.55))
    # thick neck slung low from the shoulders into the back of the skull
    neck = "M 8,-200 C -24,-202 -58,-186 -86,-166 C -104,-152 -106,-118 -98,-86 C -84,-76 -62,-78 -44,-92 C -36,-124 -16,-164 8,-200 Z"
    nx = P("M -30,-188 C -56,-174 -76,-156 -86,-130", stroke="#3a2c52", sw=1.6, op=.6)
    nx += P("M -52,-170 C -66,-150 -74,-126 -74,-100 M -34,-160 C -48,-140 -56,-118 -58,-94", stroke="#05030a", sw=2.2, op=.55)
    out.append(_flesh(neck, rim=rim, sw=2, shade=(-6, -6), extra=nx))
    # torso: towering shoulders, steep sloping back, small low rump, deep chest and a starved tuck-up
    body = ("M -46,-146 C -36,-180 -14,-202 10,-206 C 44,-208 86,-174 124,-146 C 140,-134 156,-126 160,-110 "
            "C 164,-94 154,-82 140,-82 C 126,-82 114,-90 102,-92 C 76,-94 46,-88 20,-84 "
            "C -2,-80 -26,-82 -42,-94 C -54,-108 -54,-128 -46,-146 Z")
    out.append(G(P(body, "#0b0712", op=.85), 0, 0, flt="smoke2"))
    ex = ""
    # shoulder blade and the heavy muscle in front of it
    ex += P("M 20,-200 C 34,-166 30,-126 10,-96 C -4,-92 -18,-94 -30,-100 C -14,-130 0,-168 20,-200 Z", "#05030a", op=.35)
    ex += P("M 16,-198 C 2,-166 -10,-130 -26,-102", stroke="#3a2c52", sw=1.4, op=.55)
    # starved ribs behind the shoulder
    for k in range(4):
        x = 36 + k * 15
        ex += P(f"M {x},{-178 + k * 9} C {x - 6},-150 {x - 6},-118 {x + 2},{-90 - k}", stroke="#05030a", sw=3, op=.5)
        ex += P(f"M {x - 3},{-176 + k * 9} C {x - 9},-148 {x - 9},-118 {x - 1},{-92 - k}", stroke="#3a2c52", sw=1, op=.45)
    # small haunch, and smoky blotches like a hyena's spots
    ex += P("M 104,-150 C 130,-136 150,-118 148,-92 C 138,-110 124,-128 104,-150 Z", "#3a2c52", op=.35)
    ex += P("M 100,-146 C 126,-132 146,-112 144,-86 C 136,-80 120,-82 108,-88", stroke="#05030a", sw=2.4, op=.7)
    for x, y, r in ((6, -150, 7), (28, -128, 6), (58, -150, 5.5), (84, -130, 5), (-18, -126, 6), (112, -114, 4.5), (46, -104, 5)):
        ex += E(x, y, r * 1.3, r, "#05030a", op=.35, flt="blur2")
    if chest:     # the Knot's light leaking out between the chest ribs: diffuse, never a hard disc
        ex += E(-22, -118, 26, 30, rim, op=.4, flt="blur6")
        ex += E(-20, -120, 8, 16, light(rim, .35), op=.5, flt="blur6")
        for k in range(3):    # ribs curving down and back around the glow, like a cage seen through skin
            ex += P(f"M {-44 + k * 8},{-150 + k * 4} C {-30 + k * 10},{-136 + k * 2} {-16 + k * 12},{-116 + k * 2} {-10 + k * 14},{-94}",
                    stroke="#06030b", sw=3, op=.8)
    out.append(_flesh(body, rim=rim, sw=2.2, extra=ex))
    out.append(P("M -30,-184 C -10,-204 22,-206 52,-188 C 78,-172 104,-154 132,-136", stroke="#ffffff", sw=2.2, op=.5))
    out.append(P("M -26,-180 C -6,-200 20,-202 48,-185 C 74,-169 100,-151 126,-134", stroke=OIL, sw=1.3, op=.35))
    out.append(_glint(6, -196, 30, 10, 2.4, .7) + _glint(136, -130, 16, 40, 1.8, .6) + _glint(-38, -132, 22, -80, 1.8, .5))
    # the whispering mouths along the flank, following the slope of the back
    for x, y, sc, a, o in ((22, -140, .8, 14, .6), (46, -132, .74, 12, .3), (70, -124, .82, 10, .8), (94, -116, .68, 8, .45), (116, -108, .6, 4, .7)):
        out.append(_mouth(x, y, sc, a, o, rim))
    out.append(_wisps([(-40, -22), (120, -30), (-10, -20)], seed=9, length=(14, 26), w=(5, 8), lean=(.3, 1.0), up=False, op=.6))
    out.append(G(G(murmur_skull(rim), 60, 110, .9), -60, -110))     # head a touch smaller on the body
    out.append(particles(-150, -240, 320, 110, n=14, color="#c9a5ff", rmax=1.8, seed=3, op=.7))
    return G("".join(out), 0, 0, s, sx=-facing * s)


def _paw(x, y, col):
    """clawed paw facing -x, sole on y: knuckled toes and hooked claws."""
    d = f"M {x + 9},{y - 13} C {x + 11},{y - 4} {x + 8},{y} {x + 2},{y} L {x - 12},{y} C {x - 17},{y - 2} {x - 15},{y - 9} {x - 7},{y - 13} Z"
    out = P(d, col, stroke=INK, sw=1.4)
    out += P(f"M {x - 4},{y - 1} C {x - 4},{y - 5} {x - 3},{y - 8} {x - 1},{y - 10} M {x + 2},{y - 1} C {x + 2},{y - 5} {x + 3},{y - 8} {x + 5},{y - 11}",
             stroke="#05030a", sw=1, op=.7)
    for k in range(3):
        cx_ = x - 10 + k * 4.5
        out += P(f"M {cx_},{y - 3} C {cx_ - 4},{y - 2} {cx_ - 7},{y} {cx_ - 8},{y + 1} C {cx_ - 5},{y + 1} {cx_ - 2},{y} {cx_ + 1},{y - 1} Z", "#d8cfe0", stroke=INK, sw=.6)
    return out


def _wail_mask(glow=VIO):
    """white screaming mask, ~54 x 90, centre (0,0); anguished eye holes, a stretched open mouth."""
    d = "M 0,-42 C 22,-42 28,-16 27,6 C 26,28 16,46 0,48 C -16,46 -26,28 -27,6 C -28,-16 -22,-42 0,-42 Z"
    fill, gd = _rg([(0, "#fbf8f2", 1), (.6, "#ece7e0", 1), (1, "#c9c1cc", 1)], .38, .32, .75)
    g = gd + P(d, fill)
    inner = P("M 27,-6 C 26,20 16,40 0,48 L 10,56 C 30,40 40,14 36,-10 Z", "#b2a8bc", op=.85)
    inner += P("M -20,-22 C -12,-30 -4,-28 0,-22 C 4,-28 12,-30 20,-22 C 12,-24 4,-20 0,-14 C -4,-20 -12,-24 -20,-22 Z", "#cfc7d6", op=.8)
    inner += P("M -22,-30 C -14,-40 4,-42 12,-36 C 2,-36 -10,-32 -16,-24 Z", "#ffffff", op=.9)
    # grime tear-tracks from the eyes
    for sx in (-1, 1):
        inner += P(f"M {sx * 11},-4 C {sx * 12},8 {sx * 10},18 {sx * 12},30", stroke="#5a4a66", sw=2.2, op=.45)
    # hairline cracks
    inner += P("M 8,-41 L 6,-32 L 10,-26 L 8,-18", stroke="#6a5a78", sw=1, op=.8)
    inner += P("M -24,14 L -18,16 L -16,24", stroke="#6a5a78", sw=1, op=.7)
    g += _clipg(d, inner)
    g += _cres(d, -2.6, 0, glow, op=.8, flt="glow")
    g += P(d, stroke=INK, sw=2.2)
    # eye holes: inner corners hiked up in anguish
    for sx in (-1, 1):
        e = f"M {sx * 4},-16 C {sx * 8},-22 {sx * 16},-20 {sx * 20},-12 C {sx * 17},-4 {sx * 8},-4 {sx * 4},-16 Z"
        g += P(e, "#0a0610", stroke=INK, sw=1.4)
        g += _clipg(e, E(sx * 12, -8, 6, 3, glow, op=.7, flt="blur2"))
    # the scream: a long stretched mouth, needle teeth in the dark behind it
    m = "M -8,6 C -12,18 -10,36 0,44 C 10,36 12,18 8,6 C 4,2 -4,2 -8,6 Z"
    g += P(m, "#07030c", stroke=INK, sw=1.6)
    g += _clipg(m, E(0, 28, 7, 12, glow, op=.6, flt="blur6") +
                P("M -6,10 L -4,17 L -2,10 L 0,18 L 2,10 L 4,17 L 6,10", stroke="#ddd3e6", sw=1, op=.8))
    g += P("M -7,7 C -3,3 3,3 7,7", stroke="#ffffff", sw=1, op=.6)
    return g


@_scoped
def wail(s=1):
    """heron-necked horse with a white screaming mask; origin feet centre, faces left."""
    out = []
    far, near = "#0a0710", "#140e1c"
    # deep keeled chest, starved tuck-up at the flank, bony croup
    body = ("M -92,-290 C -94,-318 -76,-342 -48,-348 C -18,-354 20,-338 52,-334 C 78,-332 100,-334 112,-320 "
            "C 124,-306 122,-282 110,-270 C 98,-260 84,-262 70,-266 C 46,-264 20,-252 -4,-238 "
            "C -24,-226 -46,-214 -62,-220 C -82,-228 -92,-258 -92,-290 Z")
    out.append(E(10, 0, 130, 8, "#000000", op=.55, flt="blur6"))

    def stilt(top, joint, foot, col, lifted=False, w=(26, 9, 5.5), clip_body=False):
        """heron leg: a short thigh hidden in the body, long shank, backward joint, long tarsus, splayed toes."""
        c, ws = _spline([(top[0], top[1], w[0]), (top[0] + (joint[0] - top[0]) * .3, top[1] + (joint[1] - top[1]) * .3, w[0] * .6),
                         (joint[0], joint[1], w[1]), ((joint[0] + foot[0]) / 2, (joint[1] + foot[1]) / 2, w[2] + .8), (foot[0], foot[1], w[2])], 6)
        d = _ribbon(c, ws)
        hi = "#2e2440" if col == near else "#1a1424"
        g = _flesh(d, base=col, hi=hi, sw=0, shade=(-3, -3), spec_op=.3, oil=False)
        g += _outside(body, P(d, stroke=INK, sw=1.6)) if clip_body else P(d, stroke=INK, sw=1.6)
        if col == near:
            g += _clipg(d, _cres(d, -2.2, 0, VIO, op=.55))
            g += _glint(joint[0] + (top[0] - joint[0]) * .3 - 2, joint[1] + (top[1] - joint[1]) * .3, 26, -70, 1.6, .6)
        # knobbed joint, like a wading bird's
        g += E(joint[0] + 1, joint[1], w[1] * .75, w[1] * .9, mix(col, "#3a2c52", .35), stroke=INK, sw=1.1)
        fx, fy = foot
        toes = ((-36, 2), (-28, -5), (-22, 7), (14, 1)) if not lifted else ((-12, 20), (-6, 24), (0, 22), (8, 10))
        for tx, ty in toes:
            t = _strand((fx, fy - 2), (fx + tx * .4, fy + ty * .3 - 2), (fx + tx * .8, fy + ty * .8), (fx + tx, fy + ty), 5, 1, 8)
            g += P(t, col, stroke=INK, sw=1) + (P(t, "none", stroke="#4a3a68", sw=.8, op=.5) if col == near else "")
        return g

    out.append(stilt((-36, -250), (-22, -134), (-42, -4), far))
    out.append(stilt((92, -282), (110, -132), (92, -4), far))
    # tail plumes: tattered fronds drooping off the rump
    rnd = random.Random(14)
    for k in range(6):
        x0, y0 = 96 + k * 3, -314 + k * 7
        L = rnd.uniform(110, 170)
        d = _strand((x0, y0), (x0 + 34, y0 + 4), (x0 + 46 + rnd.uniform(-8, 8), y0 + L * .55), (x0 + 30 + rnd.uniform(-16, 16), y0 + L), rnd.uniform(12, 18), 0, 14, .9)
        out.append(_flesh(d, base="#0e0a16", hi="#2e2444", sw=1.3, shade=(-3, -3), spec_op=.35, oil=False))
    # heron neck (under the body's front edge): an S that kinks back before striking forward
    c, ws = _spline([(-60, -290, 50), (-92, -344, 30), (-92, -404, 20), (-76, -444, 17), (-88, -484, 15), (-112, -506, 14)], 6)
    neck = _ribbon(c, ws)
    nx = P(_line([(x + 4, y) for x, y in c[3:-2]]), stroke="#3a2c52", sw=1.4, op=.55)
    nx += "".join(P(f"M {x - 8:.0f},{y:.0f} C {x - 3:.0f},{y + 3:.0f} {x + 3:.0f},{y + 3:.0f} {x + 8:.0f},{y:.0f}", stroke="#05030a", sw=1.4, op=.5)
                  for x, y in c[6:-3:3])
    nx += _clipg(neck, E(-100, -420, 12, 60, "#4a3a6e", op=.45, flt="blur6"))          # lit front of the throat
    out.append(_flesh(neck, base=near, hi="#5a4a80", sw=2, rim=VIO, top_rim=False, extra=nx))
    out.append(_clipg(neck, _cres(neck, -5, 0, light(VIO, .25), op=.85, flt="glow")))   # strong rim down the back of the neck
    out.append(_glint(-98, -380, 40, -84, 2.2, .7) + _glint(-90, -470, 22, -60, 1.8, .6))
    extra = ""
    for k in range(6):   # starved ribs
        x = -34 + k * 14
        yb = -226 - k * 6
        extra += P(f"M {x},-340 C {x - 8},-310 {x - 8},-270 {x + 2},{yb}", stroke="#05030a", sw=3, op=.5)
        extra += P(f"M {x - 3},-338 C {x - 11},-308 {x - 11},-270 {x - 1},{yb - 2}", stroke="#3a2c52", sw=1, op=.5)
    extra += _clipg(body, E(-62, -278, 30, 36, "#5a4a80", op=.6, flt="blur6") + E(-56, -286, 26, 22, VIO, op=.3, flt="blur6"))   # lighter chest
    extra += P("M 60,-328 C 94,-322 114,-304 112,-276 C 102,-294 86,-310 60,-328 Z", "#3a2c52", op=.4)
    extra += P("M 64,-268 C 56,-290 60,-312 74,-326", stroke="#05030a", sw=2.4, op=.6)   # hip bone
    extra += P("M -70,-330 C -60,-310 -58,-284 -66,-256", stroke="#05030a", sw=2.4, op=.6)
    # near legs: one planted, one lifted mid-stalk
    out.append(stilt((-58, -240), (-30, -170), (-60, -112), near, lifted=True, w=(24, 10, 6)))
    out.append(stilt((78, -284), (96, -130), (70, -4), near, w=(28, 10, 6)))
    out.append("".join(E(x, y, 4.5, 5, "#1a1424", stroke=INK, sw=1.1) for x, y in ((-40, -348), (-24, -349), (-8, -345), (8, -341), (24, -337), (40, -334))))   # vertebral knobs, half sunk
    out.append(_flesh(body, base=near, hi="#5e4c86", sw=2, rim=VIO, extra=extra))
    out.append(_clipg(body, _cres(body, -5, 3, light(VIO, .25), op=.8, flt="glow")))     # rim along the back and rump
    out.append(P("M -72,-334 C -44,-352 10,-344 52,-334 C 80,-330 98,-330 108,-318", stroke="#ffffff", sw=2, op=.55))
    out.append(_glint(-64, -326, 34, -24, 2.8, .85) + _glint(-84, -270, 30, -80, 2.2, .6) + _glint(96, -306, 22, 40, 2, .5))
    # back plumes: long thin fronds laid along the spine, draping back and down over the flank
    for k in range(6):
        x0, y0 = -30 + k * 16, -338 + k * 1.5
        L = rnd.uniform(150, 210) - k * 12
        c = _bz((x0, y0), (x0 + 70, y0 - 12), (x0 + 120 - k * 6, y0 + 20), (x0 + 136 - k * 10 + rnd.uniform(-8, 8), y0 + L * .75), 18)
        wmax = rnd.uniform(7, 9)
        d = _ribbon(c, [wmax * min(1, i / 4) * (1 - i / 17) ** .9 for i in range(18)])
        out.append(_flesh(d, base="#0f0a17", hi="#4a3a6e", rim=VIO if k % 2 else None, sw=1.1, shade=(-2, -2), spec_op=.6, oil=False))
    out.append(_wisps([(20, -250), (60, -256), (110, -190), (126, -164)], seed=15, length=(18, 36), w=(6, 10), lean=(.4, 1.0), up=False, op=.55))
    out.append(_wisps([(-96, -380), (-80, -440), (-90, -480)], seed=16, length=(16, 30), w=(6, 9), lean=(.6, 1.2), op=.5))
    # head: dark skull behind the mask with two long nape plumes streaming back
    for k in range(2):
        d = _strand((-112 + k * 6, -532), (-66, -556 - k * 6), (-14, -548 + k * 10), (22 - k * 22, -512 + k * 14), 10 - k * 2, 0, 16, .9)
        out.append(_flesh(d, base="#0f0a17", hi="#3a2c56", sw=1.2, shade=(-2, -2), spec_op=.5, oil=False))
    out.append(_flesh("M -94,-496 C -94,-532 -118,-550 -142,-544 C -160,-538 -164,-512 -156,-492 C -142,-482 -112,-482 -94,-496 Z",
                      base="#0e0a16", sw=1.8, rim=VIO))
    out.append(G(G(_wail_mask(), 0, 0, 1.12, sx=.94), -156, -506, rot=-16))
    out.append(particles(-170, -570, 300, 120, n=10, color="#c9a5ff", rmax=1.8, seed=4, op=.6))
    return G("".join(out), 0, 0, s)


SLUDGE = "#110b17"
SLUDGE_HI = "#3c2e52"
BONE_W = "#e2dae6"


def _drip(x, y, L, w, col=SLUDGE, ink=True, drop=True):
    """hanging drip: a tapering neck that swells into a round bead."""
    d = (f"M {x - w / 2:.1f},{y:.1f} C {x - w * .2:.1f},{y + L * .5:.1f} {x - w * .18:.1f},{y + L * .72:.1f} {x - w * .42:.1f},{y + L * .86:.1f} "
         f"C {x - w * .6:.1f},{y + L:.1f} {x + w * .6:.1f},{y + L:.1f} {x + w * .42:.1f},{y + L * .86:.1f} "
         f"C {x + w * .18:.1f},{y + L * .72:.1f} {x + w * .2:.1f},{y + L * .5:.1f} {x + w / 2:.1f},{y:.1f} Z")
    out = P(d, col, stroke=INK if ink else None, sw=1.2)
    out += E(x - w * .14, y + L * .88, w * .12, w * .16, "#ffffff", op=.6)
    if drop:
        out += E(x, y + L + w * .9, w * .22, w * .3, col, stroke=INK if ink else None, sw=.9)
    return out


def _limp_hand(x, y, s=1.0, col="#0f0a15", hi="#33284a", side=1, pale=False, curl=0.0):
    """heavy limp hand hanging from the wrist at (x,y): broad palm, four long jointed fingers splayed like a dead spider."""
    g = ""
    fingers = ""
    for i, (bx, ang, L) in enumerate(((-14, -16, 38), (-5, -5, 50), (5, 4, 47), (14, 20, 36))):
        a = math.radians(ang)
        kx, ky = bx + math.sin(a) * L * .5, 34 + math.cos(a) * L * .5
        a2 = a * .4 + curl * .3
        ex, ey = kx + math.sin(a2) * L * .5, ky + math.cos(a2) * L * .5
        f = _strand((bx, 30), (kx - math.sin(a) * 4, ky - 6), (kx + (ex - kx) * .3, ky + (ey - ky) * .3), (ex, ey), 10.5, 6, 12)
        fingers += _flesh(f, base=col, hi=hi, sw=1.3, shade=(-2.5, -2), spec_op=.45, oil=False)
        fingers += C(kx, ky, 3, hi, op=.5)
        fingers += P(f"M {ex - 3:.1f},{ey - 5:.1f} C {ex - 3:.1f},{ey + 3:.1f} {ex + 3:.1f},{ey + 3:.1f} {ex + 3:.1f},{ey - 5:.1f} Z",
                     "#f4eef6" if pale else "#6a5a80", stroke=INK, sw=.8, op=.9)
    thumb = _strand((-15, 8), (-26, 16), (-28, 28), (-22, 40), 11, 6, 10)
    g += _flesh(thumb, base=col, hi=hi, sw=1.3, shade=(-2.5, -2), spec_op=.45, oil=False)
    g += P("M -24,36 C -26,42 -20,44 -19,38 Z", "#f4eef6" if pale else "#6a5a80", stroke=INK, sw=.8)
    palm = "M -10,2 C -16,10 -21,20 -20,30 C -16,36 -8,37 -1,35 C 6,37 14,36 20,30 C 21,20 16,10 10,2 Z"
    g += fingers + _flesh(palm, base=col, hi=hi, sw=1.5, shade=(-4, -4), spec_op=.45, oil=False)
    g += P("M -13,30 C -9,33 -5,33 -1,31 M 3,31 C 7,33 11,33 15,29", stroke=INK, sw=1.1, op=.7)
    g += P("M -6,6 C -4,14 -4,22 -6,28 M 6,8 C 5,16 5,22 7,28", stroke=hi, sw=1.2, op=.35)   # tendons
    return G(g, x, y, s, sx=side * s)


def _ribcage(cx, cy):
    """open bone cage around a hollow; the Knot burns inside."""
    out = []
    cav = f"M {cx},{cy - 96} C {cx + 60},{cy - 96} {cx + 90},{cy - 50} {cx + 86},{cy} C {cx + 82},{cy + 56} {cx + 48},{cy + 90} {cx},{cy + 94} C {cx - 48},{cy + 90} {cx - 82},{cy + 56} {cx - 86},{cy} C {cx - 90},{cy - 50} {cx - 60},{cy - 96} {cx},{cy - 96} Z"
    fill, gd = _rg([(0, "#6a3ab0", 1), (.4, "#24123e", 1), (1, "#050309", 1)], .5, .5, .55)
    out.append(gd + P(cav, fill, stroke=INK, sw=2))
    inner = ""
    # back ribs, deep in the hollow
    for k in range(5):
        y = cy - 70 + k * 30
        inner += P(f"M {cx - 80},{y - 6} C {cx - 50},{y + 10} {cx + 50},{y + 10} {cx + 80},{y - 6}", stroke="#2a1c40", sw=6, op=.9)
    # sludge strings sagging inside the cage
    for x, L in ((-44, 70), (-16, 110), (20, 90), (50, 60)):
        inner += P(_strand((cx + x, cy - 92), (cx + x + 4, cy - 60), (cx + x - 4, cy - 92 + L * .7), (cx + x + 2, cy - 92 + L), 7, 1, 10), SLUDGE, op=.9)
    inner += E(cx, cy + 4, 60, 64, VIO, op=.55, flt="blur14")
    out.append(_clipg(cav, inner))
    # the Knot: a burning core with a few dark fracture lines
    out.append(C(cx, cy + 10, 36, VIO, op=.55, flt="blur14"))
    out.append(C(cx, cy + 10, 16, "#b48cff", op=.9, flt="glow2"))
    out.append(C(cx, cy + 10, 10, "#f4ecff", flt="glow"))
    out.append(P(f"M {cx - 6},{cy + 2} L {cx + 1},{cy + 10} L {cx - 3},{cy + 18} M {cx + 1},{cy + 10} L {cx + 9},{cy + 8}", stroke="#8a5cff", sw=1.3, op=.85))
    # front ribs: bone arcs from the flank down to the sternum
    for k in range(5):
        for sx in (-1, 1):
            y0 = cy - 82 + k * 30
            c = [(cx + sx * (90 - k * 3), y0 - 4), (cx + sx * (84 - k * 2), y0 + 20), (cx + sx * 46, y0 + 30 + k * 2), (cx + sx * 12, y0 + 20 + k * 2)]
            d = _ribbon(_bz(*c, 12), [12 - k * .8 - i * .25 for i in range(12)])
            out.append(_plate(d, base=BONE_W, hi="#ffffff", shade=(-3, -4), spec=None, sw=1.6, deep="#8e82a0", shade_op=.9))
            out.append(P(_line(_bz(*c, 8)[1:-1]), stroke="#ffffff", sw=1.2, op=.6))
    sternum = f"M {cx - 9},{cy - 92} C {cx - 12},{cy - 70} {cx - 11},{cy - 46} {cx - 8},{cy - 30} L {cx - 2},{cy - 22} L {cx + 3},{cy - 34} L {cx + 8},{cy - 28} C {cx + 11},{cy - 46} {cx + 12},{cy - 70} {cx + 9},{cy - 92} Z"
    out.append(_plate(sternum, base=BONE_W, hi="#ffffff", shade=(-4, -4), spec=None, sw=1.8, deep="#8e82a0", shade_op=.9))
    stub = f"M {cx - 6},{cy + 72} C {cx - 8},{cy + 60} {cx - 8},{cy + 50} {cx - 5},{cy + 42} L {cx},{cy + 48} L {cx + 5},{cy + 40} C {cx + 8},{cy + 50} {cx + 8},{cy + 60} {cx + 6},{cy + 72} Z"
    out.append(_plate(stub, base=BONE_W, hi="#ffffff", shade=(-3, -3), spec=None, sw=1.6, deep="#8e82a0", shade_op=.9))
    for y in range(int(cy - 80), int(cy - 34), 16):
        out.append(P(f"M {cx - 8},{y} L {cx + 8},{y + 2}", stroke="#8e82a0", sw=1.3))
    return "".join(out)


@_scoped
def dirge(s=1):
    """hulking sludge giant with a cage-ribcage; origin feet centre."""
    out = []
    rnd = random.Random(5)
    out.append(E(0, 2, 160, 18, "#000000", op=.6, flt="blur6"))
    pud = "M -156,4 C -160,-6 -126,-12 -84,-12 C -40,-14 40,-14 84,-12 C 126,-12 162,-6 156,4 C 140,12 84,15 0,15 C -84,15 -140,12 -156,4 Z"
    out.append(_flesh(pud, base=SLUDGE, hi="#2a2040", sw=1.6, shade=(-3, -3), spec_op=.5, oil=False))
    out.append(P("M -118,0 C -64,-6 -22,-6 10,-4 M 40,-2 C 74,-4 104,-4 128,-1", stroke="#ffffff", sw=1.4, op=.35))
    # arms first: they hang from under the shoulder masses, elbows bowed out, hands limp and dragging
    for side, sh, el, wr, hand_s in ((-1, (-110, -380), (-150, -268), (-142, -132), 1.3), (1, (110, -376), (148, -262), (140, -138), 1.22)):
        c, ws = _spline([(sh[0], sh[1], 70), ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2, 52), (el[0], el[1], 42),
                         ((el[0] + wr[0]) / 2, (el[1] + wr[1]) / 2, 46), (wr[0], wr[1], 34)], 6)
        d = _ribbon(c, ws)
        ex = P(_line([(x - side * 9, y) for x, y in c[6:-2]]), stroke="#05030a", sw=3, op=.5)
        ex += P(_line([(x + side * 10, y) for x, y in c[8:-3]]), stroke="#3c2e52", sw=2, op=.5)
        out.append(_flesh(d, base=SLUDGE, hi=SLUDGE_HI, rim=VIO if side > 0 else None, top_rim=False, sw=2.2, shade=(-8, -6), extra=ex))
        out.append(_glint(el[0] - side * 4 - 8, el[1] + 40, 44, -84, 2.4, .5))
        out.append(G(_limp_hand(0, 0, hand_s, side=side, curl=.2 if side > 0 else 0), wr[0], wr[1] - 8, rot=-side * 12))
        out.append(E(wr[0], wr[1] - 4, 17, 12, SLUDGE))
        out.append(_drip(el[0] + side * 8, el[1] + 8, 48, 8))
    # body: a lopsided hump rising behind sloping shoulder rolls, a sagging belly, stumpy pillar legs
    right = [(-12, -496), (14, -500), (36, -488), (70, -472), (98, -454), (116, -452), (132, -436), (150, -406), (156, -370), (142, -338), (118, -312),
             (106, -264), (98, -216), (92, -176), (98, -134), (86, -96), (80, -50), (98, -2)]
    crotch = [(32, -2), (28, -56), (20, -100), (0, -112), (-22, -100), (-30, -56), (-34, -2)]
    left = [(-100, -2), (-82, -48), (-88, -94), (-102, -130), (-96, -170), (-102, -212), (-110, -258), (-122, -304),
            (-144, -330), (-160, -360), (-162, -394), (-152, -426), (-148, -448), (-126, -462), (-100, -470), (-80, -482), (-50, -488)]
    body = _blob(right + crotch + left)
    extra = ""
    extra += P("M -12,-488 C 50,-484 112,-450 140,-392 C 110,-438 52,-468 -12,-470 Z", "#3a2c52", op=.4)
    extra += P("M -150,-384 C -128,-366 -104,-360 -84,-362 M 146,-382 C 124,-364 100,-358 80,-360", stroke="#05030a", sw=3, op=.6)
    extra += P("M -40,-470 C -20,-452 10,-448 40,-456", stroke="#05030a", sw=2.4, op=.45)     # a fold in the hump
    extra += E(72, -170, 60, 40, "#000000", op=.4, flt="blur6")
    extra += P("M -96,-138 C -50,-120 50,-118 96,-138", stroke="#05030a", sw=3, op=.5)          # belly sag
    for x in (-60, -30, 40, 70):   # sludge runnels down the legs
        extra += P(f"M {x},-150 C {x + 3},-110 {x - 3},-60 {x + 2},-6", stroke="#05030a", sw=3, op=.6)
    for x, y, r in ((-88, -150, 5), (-70, -120, 3.5), (58, -90, 4), (86, -132, 3), (-46, -60, 3), (60, -440, 4), (-96, -430, 3)):
        extra += C(x, y, r, "none", stroke="#3c2e52", sw=1.2) + C(x - r * .3, y - r * .3, r * .3, "#ffffff", op=.6)
    out.append(_flesh(body, base=SLUDGE, hi=SLUDGE_HI, rim=VIO, sw=2.4, shade=(-14, -10), extra=extra))
    out.append(P("M -110,-436 C -84,-466 -46,-486 -6,-488", stroke="#ffffff", sw=2.6, op=.55))
    out.append(_glint(-136, -404, 34, -60, 2.6, .55) + _glint(-74, -120, 50, -86, 2.4, .45) + _glint(54, -474, 20, 10, 2, .5))
    for x, L in ((-146, 30), (142, 24)):
        out.append(_drip(x, -350, L, 8))
    # the cage, sunk into the chest
    out.append(_ribcage(0, -284))
    # the flesh over the cage sags down in heavy lobes; it fades into the body above, so there is no band
    drape = ("M -170,-450 C -60,-456 60,-456 170,-450 C 168,-400 120,-370 100,-362 C 86,-350 72,-366 58,-358 C 44,-342 28,-360 12,-352 "
             "C -4,-336 -22,-358 -40,-352 C -56,-340 -72,-362 -88,-356 C -102,-344 -118,-364 -130,-362 C -150,-372 -170,-400 -170,-450 Z")
    dfill, dgd = _lg([(0, SLUDGE, 0), (.55, SLUDGE, .9), (1, "#140e1c", 1)], 0, 0, 0, 1)
    out.append(_clipg(body, dgd + P(drape, dfill) + _cres(drape, 0, -5, "#05030a", op=.8)))
    out.append(_clipg(body, _outside("M -180,-470 L 180,-470 L 180,-376 L -180,-376 Z", P(drape, stroke=INK, sw=1.8))))
    for x, L in ((-80, 40), (-36, 58), (24, 30), (62, 50), (90, 26)):
        out.append(_drip(x, -356, L, 9))
    # pale human hands of the drowned, half-sunk in the belly: one reaching out, two gone limp
    for x, y, sc, rot_, side in ((-58, -170, .5, 160, 1), (46, -150, .46, -150, -1), (-6, -112, .42, 12, 1)):
        hand = _limp_hand(0, 0, sc, col="#8e839c", hi="#ddd2e6", pale=True, side=side)
        out.append(G(hand, x, y, rot=rot_))
        out.append(_flesh(f"M {x - 16},{y + 2} C {x - 14},{y - 10} {x + 14},{y - 10} {x + 16},{y + 2} C {x + 10},{y + 9} {x - 10},{y + 9} {x - 16},{y + 2} Z",
                          base=SLUDGE, hi="#2a2040", sw=1.4, shade=(-2, -3), spec_op=.5, oil=False))
    # a small eyeless head sunk low under the hump, its jaw hanging open in a long moan
    hd = ("M 0,-446 C 26,-446 37,-426 35,-402 C 34,-386 28,-374 20,-366 C 14,-354 8,-346 0,-346 "
          "C -8,-346 -14,-354 -20,-366 C -28,-374 -34,-386 -35,-402 C -37,-426 -26,-446 0,-446 Z")
    head = _flesh(hd, base="#160f1e", hi="#4a3a62", rim=VIO, top_rim=False, sw=2.2, shade=(-6, -8))
    head += _clipg(hd, E(-13, -414, 10, 6, "#05030a", op=.7, flt="blur2") + E(13, -414, 10, 6, "#05030a", op=.7, flt="blur2")
                   + P("M -26,-424 C -16,-430 -6,-428 0,-422 C 6,-428 16,-430 26,-424", stroke="#4a3a62", sw=1.4, op=.6))
    mouth = "M -9,-398 C -13,-382 -11,-366 -6,-356 C -3,-352 3,-352 6,-356 C 11,-366 13,-382 9,-398 C 5,-402 -5,-402 -9,-398 Z"
    head += P(mouth, "#05020a", stroke=INK, sw=1.4)
    head += _clipg(mouth, E(0, -366, 8, 12, VIO, op=.45, flt="blur2")
                   + P("M -9,-398 L -6,-392 L -3,-398 L 0,-392 L 3,-398 L 6,-392 L 9,-398 Z", "#e6deec")
                   + P("M -6,-356 L -4,-361 L -2,-355 L 1,-361 L 3,-355 L 5,-360 L 7,-356 Z", "#cfc6d8")
                   + P(_strand((-4, -396), (-6, -384), (-2, -372), (-3, -358), 2.2, 1, 8), SLUDGE)
                   + P(_strand((5, -396), (6, -380), (4, -370), (5, -360), 1.8, .8, 8), SLUDGE))
    head += _glint(-18, -438, 16, -30, 2.2, .75)
    head += _drip(-2, -350, 34, 6)
    out.append(G(G(head, 0, 400), 0, -400, rot=6))
    for _ in range(6):
        x, y = rnd.choice((-1, 1)) * rnd.uniform(60, 150), rnd.uniform(-200, -40)
        out.append(E(x, y, 2.6, 3.6, SLUDGE, stroke=INK, sw=.8) + E(x - .8, y - 1, .8, 1, "#ffffff", op=.6))
    return G("".join(out), 0, 0, s)


WATER = "#0b0a15"
WATER_HI = "#4a5684"
TEAR = "#bfe6ff"
THREAD = "#a8343a"


def _water(d, base=WATER, hi=WATER_HI, sw=2, rim=VIO, extra="", streaks=None):
    """black water: cool sheen, vertical flow streaks, rim on the right."""
    fill, gd = _lg([(0, hi, 1), (.3, mix(hi, base, .6), 1), (.65, base, 1), (1, "#04030a", 1)], .2, 0, .7, 1)
    pid, df = _ref(d)
    out = gd + df + _u(pid, fill)
    inner = extra
    if streaks:
        rnd = random.Random(streaks[0])
        x0, x1, y0, y1 = streaks[1:]
        for _ in range(14):
            x = rnd.uniform(x0, x1)
            ya = rnd.uniform(y0, y0 + (y1 - y0) * .5)
            L = rnd.uniform(80, 260)
            inner += P(f"M {x:.1f},{ya:.1f} C {x + rnd.uniform(-6, 6):.1f},{ya + L * .4:.1f} {x + rnd.uniform(-8, 8):.1f},{ya + L * .7:.1f} {x + rnd.uniform(-6, 6):.1f},{ya + L:.1f}",
                       stroke="#8aa0d8" if rnd.random() < .5 else "#02010a", sw=rnd.uniform(1, 2.4), op=round(rnd.uniform(.2, .45), 2))
    out += _clipg(d, inner, ref=pid)
    out += _cres(d, -8, -6, "#02010a", op=.7, ref=pid)
    out += _cres(d, 2.2, 2.4, "#c8d4ff", op=.35, ref=pid)
    if rim:
        out += _cres(d, -3, 0, rim, op=.75, flt="glow", ref=pid)
    if sw:
        out += _u(pid, stroke=INK, sw=sw)
    return out


@_scoped
def lament(s=1):
    """towering veiled weeping figure of black water; origin feet centre."""
    out = []
    rnd = random.Random(21)
    out.append(mist(-260, -180, 520, 200, n=6, color="#2a1e4a", op=.5, seed=7, rmin=90, rmax=170))
    # the pool it stands in, with slow rings
    out.append(E(0, 0, 180, 22, "#000000", op=.6, flt="blur6"))
    pool = "M -176,0 C -176,-14 -120,-20 0,-20 C 120,-20 176,-14 176,0 C 176,14 120,20 0,20 C -120,20 -176,14 -176,0 Z"
    out.append(_water(pool, sw=1.6, rim=None))
    for rx, ry, o in ((150, 15, .35), (112, 11, .3), (72, 7, .25)):
        out.append(E(0, 1, rx, ry, "none", stroke="#8aa0d8", sw=1.1, op=o))
    # robe-column of black water, flaring into the pool
    robe = ("M -50,-694 C -66,-640 -76,-560 -90,-440 C -104,-320 -132,-160 -166,-14 C -110,-2 -40,4 0,4 C 40,4 110,-2 166,-14 "
            "C 132,-160 104,-320 90,-440 C 76,-560 66,-640 50,-694 Z")
    ex = ""
    for x0, x1 in ((-40, -110), (-14, -40), (12, 30), (40, 100)):   # long falling folds
        c = _bz((x0, -640), (x0 + (x1 - x0) * .2, -420), (x1 - 6, -200), (x1, -10), 14)
        ex += P(_ribbon(c, [3 + 16 * math.sin(math.pi * i / 13) ** .8 for i in range(14)]), "#02010a", op=.6)
    ex += E(0, -560, 60, 110, VIO, op=.3, flt="blur14") + E(0, -566, 14, 22, VIO, op=.5, flt="blur6")
    out.append(_water(robe, extra=ex, streaks=(3, -150, 150, -680, -20)))
    # hem dissolving: water running off into the pool
    for x in range(-150, 160, 22):
        L = rnd.uniform(12, 30)
        out.append(_drip(x + rnd.uniform(-5, 5), -16 + abs(x) * .02, L, rnd.uniform(7, 11), col=WATER, ink=False, drop=False))
    # tears that never stop: two glowing streams from under the veil down the body into the pool
    for sx, sway in ((-1, -10), (1, 8)):
        d = f"M {sx * 9},-770 C {sx * 12},-690 {sx * 16 + sway},-520 {sx * 22 + sway},-380 C {sx * 30 + sway},-240 {sx * 42 + sway},-110 {sx * 50 + sway},-6"
        out.append(P(d, stroke=TEAR, sw=5, op=.35, flt="blur6") + P(d, stroke=TEAR, sw=1.6, op=.85, flt="glow"))
    # hanging arm (viewer-right): long, too-long fingers dripping
    c, ws = _spline([(66, -640, 30), (96, -520, 22), (112, -420, 18), (120, -330, 14)], 6)
    arm = _ribbon(c, ws)
    out.append(_water(arm, sw=1.8))
    for i, (ang, L) in enumerate(((-14, 70), (-4, 86), (6, 80), (16, 62))):
        a = math.radians(ang)
        bx = 120 + (i - 1.5) * 4
        ex_, ey_ = bx + math.sin(a) * L, -328 + math.cos(a) * L
        f = _strand((bx, -332), (bx + math.sin(a) * L * .4, -328 + L * .4), (ex_ - 2, ey_ - L * .2), (ex_, ey_), 6.5, 2, 12)
        out.append(_water(f, sw=1.1, rim=None))
        out.append(_drip(ex_, ey_ - 2, 18 + i * 4, 4, col=WATER, ink=False))
    out.append(_water("M 108,-340 C 106,-322 110,-306 120,-300 C 130,-304 134,-322 132,-340 Z", sw=1.4, rim=VIO))
    # head beneath the veil: a bowed oval of water, eye hollows faintly lit
    head = "M 0,-842 C 26,-842 36,-818 34,-792 C 32,-764 18,-748 0,-746 C -18,-748 -32,-764 -34,-792 C -36,-818 -26,-842 0,-842 Z"
    out.append(_water(head, sw=1.8))
    for sx in (-1, 1):
        out.append(E(sx * 12, -784, 7, 4, "#02010a") + E(sx * 12, -783, 3, 2, TEAR, op=.8, flt="glow"))
    # the veil: translucent, falling over head and shoulders into long points
    veil = ("M 0,-862 C 34,-862 48,-830 52,-790 C 58,-740 84,-700 104,-640 C 116,-600 112,-560 100,-520 C 90,-548 84,-580 70,-600 "
            "C 64,-570 58,-548 48,-530 C 40,-570 30,-610 16,-640 C 6,-650 -6,-650 -16,-640 C -30,-610 -40,-570 -48,-530 "
            "C -58,-548 -64,-570 -70,-600 C -84,-580 -90,-548 -100,-520 C -112,-560 -116,-600 -104,-640 C -84,-700 -58,-740 -52,-790 "
            "C -48,-830 -34,-862 0,-862 Z")
    vf, vgd = _lg([(0, "#3a3c64", .86), (.5, "#1c1c36", .82), (1, "#121226", .9)])
    vin = ""
    for x0, x1 in ((-30, -70), (-12, -34), (8, 26), (28, 64), (-46, -92), (46, 90)):
        vin += P(f"M {x0},-840 C {x0 + (x1 - x0) * .3},-760 {x1 - 4},-680 {x1},-560", stroke="#8a94c8", sw=1.3, op=.35)
        vin += P(f"M {x0 + 6},-836 C {x0 + 6 + (x1 - x0) * .3},-756 {x1 + 4},-676 {x1 + 6},-560", stroke="#05040c", sw=3, op=.35)
    out.append(vgd + P(veil, vf) + _clipg(veil, vin))
    out.append(_cres(veil, 2.4, 2.4, "#d8e0ff", op=.4))
    out.append(_cres(veil, -3, 0, VIO, op=.7, flt="glow"))
    out.append(P(veil, stroke=INK, sw=2))
    # tears show through the veil
    for sx in (-1, 1):
        out.append(P(f"M {sx * 12},-780 C {sx * 12},-760 {sx * 10},-740 {sx * 9},-700", stroke=TEAR, sw=1.8, op=.8, flt="glow"))
    # the faded red thread tied at the throat over the veil, two loose ends hanging
    out.append(P("M -28,-700 C -14,-692 14,-692 28,-700", stroke="#3a0e14", sw=5, op=.8))
    out.append(P("M -28,-700 C -14,-692 14,-692 28,-700", stroke=THREAD, sw=3, op=.85))
    out.append(P("M 6,-694 C 10,-680 6,-664 12,-646 M 8,-694 C 16,-684 20,-672 26,-660", stroke=THREAD, sw=2.2, op=.8))
    out.append(C(7, -695, 3.4, THREAD, stroke="#3a0e14", sw=1))
    out.append(P("M -20,-699 C -10,-695 0,-694 8,-695", stroke="#f0a0a0", sw=.8, op=.5))
    # raised arm (viewer-left): a long hand pressed over the veiled face, weeping
    c, ws = _spline([(-70, -600, 24), (-86, -644, 20), (-58, -704, 16), (-24, -742, 14)], 6)
    out.append(_water(_ribbon(c, ws), sw=1.8, rim=None))
    hand = ""
    for b0, tip, w in (((-22, -756), (-26, -812), 7), ((-16, -762), (-10, -826), 7.4), ((-9, -762), (6, -822), 7), ((-3, -756), (18, -806), 6.2)):
        mx_, my_ = (b0[0] + tip[0]) / 2, (b0[1] + tip[1]) / 2
        f = _strand(b0, (b0[0] + (tip[0] - b0[0]) * .3, b0[1] + (tip[1] - b0[1]) * .3), (mx_ + (tip[0] - mx_) * .5 + 2, my_ + (tip[1] - my_) * .5), tip, w, 3, 12)
        hand += _water(f, sw=1.2, rim=None)
    thumb = _strand((-6, -744), (6, -748), (14, -758), (20, -770), 7, 3, 10)
    hand += _water(thumb, sw=1.2, rim=None)
    hand += _water("M -30,-748 C -28,-734 -14,-730 -4,-738 C 0,-750 -6,-764 -18,-766 C -26,-766 -31,-758 -30,-748 Z", sw=1.4, rim=None)
    out.append(hand)
    out.append(_glint(-20, -830, 22, -30, 2.2, .6) + _glint(-60, -700, 30, -70, 1.8, .45))
    # drops falling from the veil points
    for x, y in ((-100, -510), (100, -510), (-48, -522), (48, -522)):
        out.append(_drip(x, y, 14, 5, col="#1c1c36", ink=False))
    out.append(particles(-170, -900, 340, 220, n=12, color="#bfe6ff", rmax=1.6, seed=6, op=.5))
    return G("".join(out), 0, 0, s)


def _fluff(cx, cy, rx, ry, n, seed, bump=.18, jitter=.05, belly=.92):
    """fluffy scalloped outline: n soft bumps around an ellipse, the belly a little flatter."""
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = -math.pi / 2 + i * math.tau / n
        j = 1 + rnd.uniform(-jitter, jitter)
        k = belly if math.sin(a) > .6 else 1
        pts.append((cx + math.cos(a) * rx * j, cy + math.sin(a) * ry * j * k))
    d = f"M {_n(pts[0][0])},{_n(pts[0][1])}"
    r = (rx + ry) / 2
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        mx_, my_ = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        ox, oy = mx_ - cx, my_ - cy
        l = math.hypot(ox, oy) or 1
        bl = r * bump * rnd.uniform(.8, 1.2)
        d += f" Q {_n(mx_ + ox / l * bl)},{_n(my_ + oy / l * bl)} {_n(q[0])},{_n(q[1])}"
    return d + " Z"


CRUMB = "#1d1529"         # Crumb's mist
CRUMB_HI = "#5a4884"
BLUSH = "#ff8ab4"


def _crumb_eye(x, y, rx, ry, look=(0, 0)):
    """big glossy eye: pale lavender-white marble with a deeper lower half and two crisp catchlights."""
    fill, gd = _rg([(0, "#ffffff", 1), (.5, "#ece6ff", 1), (.85, "#b7a2f2", 1), (1, "#9278dc", 1)], .42, .3, .75)
    g = E(x, y, rx + 1.8, ry + 1.8, "#ffffff", op=.3, flt="blur2")
    g += gd + E(x, y, rx, ry, fill, stroke=INK, sw=.9)
    g += E(x + look[0] * .6, y + ry * .45, rx * .62, ry * .26, "#8a6ee0", op=.35)
    g += E(x - rx * .34 + look[0], y - ry * .38 + look[1], rx * .36, ry * .3, "#ffffff")
    g += C(x + rx * .36 + look[0] * .5, y + ry * .3, max(.5, rx * .13), "#ffffff")
    return g


def _sparkle(x, y, r, col="#ffffff", op=.9):
    """tiny four-point twinkle."""
    q = r * .22
    return P(f"M {x},{y - r} Q {x + q},{y - q} {x + r},{y} Q {x + q},{y + q} {x},{y + r} Q {x - q},{y + q} {x - r},{y} Q {x - q},{y - q} {x},{y - r} Z", col, op=op)


@_scoped
def crumb(s=1, scared=False, mood=None):
    """Crumb, the series mascot: a palm-sized puff of black mist, round and fluffy, with big glossy white
    eyes, a hint of blush, stubby paws and a tiny tail-wisp. Origin at the feet centre; fits about
    x +-36, y -52..+3 at s=1 and reads at s=0.5.
    scared=True: cowering, bristling, wide eyes with tiny pupils, shivering ("mip"). It wins over mood.
    mood: None, "happy" (closed-arc eyes, open smile, sparkles), "sleepy" (lidded eyes, slumped, a tiny z),
    "curious" (head tilted, one eye bigger, tuft curled like a question mark)."""
    if scared:
        mood = "scared"
    out = []
    # body proportions per mood: cowering and slumping squash the ball
    cy, rx, ry = {"scared": (-23, 24, 19.5), "sleepy": (-22.5, 24.5, 19.5), "happy": (-25, 23.5, 21)}.get(mood, (-25, 23, 21.5))
    out.append(E(0, 1, 24, 3.6, "#000000", op=.55, flt="blur2"))
    # tiny tail-wisp curling up behind the body (viewer right)
    tail = _strand((13, -9), (23, -7), (29, -13), (27, -20), 7.5, 2.6, 12, .9)
    out.append(C(27, -21, 3.6, "#241a34", op=.5, flt="blur2") + P(tail, CRUMB, stroke=INK, sw=1.1)
               + P("M 27.4,-21 C 25,-23.4 22.4,-22 23.4,-19.6", stroke=INK, sw=1.1) + P("M 21,-10.4 C 24,-10.6 26,-12.6 26.6,-15", stroke=CRUMB_HI, sw=.9, op=.6))
    # back paws peeking out, darker and higher (further away)
    paw = "M -4.3,-5 C -4.9,-1.2 -2.8,1.6 0,1.6 C 2.8,1.6 4.9,-1.2 4.3,-5 Z"
    tuck = .8 if mood == "scared" else 1
    for x in (-15.5, 15.5):
        out.append(G(P(paw, "#0c0812", stroke=INK, sw=1), x * tuck, -2.6))
    # the body group (tilted for "curious")
    b = []
    bristle = mood == "scared"
    body = _fluff(0, cy, rx, ry, 20 if bristle else 15, seed=6, bump=.26 if bristle else .17, jitter=.12 if bristle else .045)
    if bristle:   # shiver ghosts
        b.append(G(P(body, CRUMB), -1.8, 0, op=.3) + G(P(body, CRUMB), 1.8, 0, op=.3))
    # the tuft on top: a fluffy cowlick growing from behind the crown (pinned flat, hidden, when scared)
    top = cy - ry
    if mood != "scared":
        t_ = top - 2.5
        tuft = (f"M -7,{t_ + 4} C -8,{t_ - 2} -3,{t_ - 4} -1,{t_ - 1} C 0,{t_ - 7} 7,{t_ - 7} 6,{t_} "
                f"C 9,{t_ - 1} 10,{t_ + 3} 8,{t_ + 6} Z")
        b.append(P(tuft, "#2a203c", stroke=INK, sw=1.1) + P(f"M -4,{t_ + 2} C -3,{t_} -1,{t_ - .5} 0,{t_ + 1}", stroke=CRUMB_HI, sw=.9, op=.8))
    # soft fluff halo and a few loose wisps of mist around the edge
    b.append(P(body, "#1a1226", op=.75, flt="blur2"))
    rnd = random.Random(8)
    for k in range(6):
        a = math.radians(-160 + k * 28 + rnd.uniform(-6, 6))
        r = (rx + ry) / 2 - 1
        b.append(C(math.cos(a) * r, cy + math.sin(a) * r, rnd.uniform(4.5, 6.5), "#241a34", op=.45, flt="blur2"))
    pid, df = _ref(body)
    fill, gd = _rg([(0, "#6a58a0", 1), (.3, "#33264a", 1), (.75, "#170f22", 1), (1, "#0c0812", 1)], .36, .28, .72)
    inner = E(7, cy + 13, 20, 11, "#05030a", op=.5, flt="blur2") + E(-8, cy - 10, 10, 7, "#9a86d0", op=.3, flt="blur2")
    # fur: short tapered tufts just inside the edge, light on the lit upper left, dark lower right
    for k in range(6):     # a few soft lit fluff curls along the upper-left edge
        a = math.radians(-200 + k * 22 + rnd.uniform(-4, 4))
        x0, y0 = math.cos(a) * (rx - 4), cy + math.sin(a) * (ry - 4)
        tx, ty = -math.sin(a), math.cos(a)
        f = _strand((x0 - tx * 2, y0 - ty * 2), (x0, y0), (x0 + tx * 1.2 + math.cos(a), y0 + ty * 1.2 + math.sin(a)),
                    (x0 + tx * 2.4 + math.cos(a) * 2, y0 + ty * 2.4 + math.sin(a) * 2), 1.5, 0, 8)
        inner += P(f, "#8a78c0", op=.35)
    b.append(df + gd + _u(pid, fill) + _clipg(body, inner, ref=pid))
    b.append(_cres(body, -2.2, 0, VIO, op=.75, flt="glow", ref=pid))
    b.append(_u(pid, stroke=INK, sw=1.6))
    b.append(_glint(-11, cy - 11, 9, -38, 2.2, .75))
    # face: eyes sit low on the ball, blush under them
    ey = cy + 1.5
    blush_op = {"happy": .6, "scared": 0, "sleepy": .4}.get(mood, .45)
    if blush_op:
        for sx in (-1, 1):
            b.append(E(sx * 15.6, ey + 7.4, 4.6, 2.6, BLUSH, op=blush_op, flt="blur2"))
            b.append(P(f"M {sx * 14 - 1.2},{ey + 6.4} L {sx * 14 - 2.2},{ey + 8.4} M {sx * 16.6 - 1.2},{ey + 6.4} L {sx * 16.6 - 2.2},{ey + 8.4}",
                       stroke="#ffc2d8", sw=.7, op=round(blush_op * .9, 2)))
    if mood == "happy":
        for sx in (-1, 1):
            x = sx * 8.8
            b.append(P(f"M {x - 4.8},{ey + 1.6} C {x - 3.2},{ey - 4.2} {x + 3.2},{ey - 4.2} {x + 4.8},{ey + 1.6}", stroke="#ffffff", sw=4.4, op=.3, flt="blur2"))
            b.append(P(f"M {x - 4.8},{ey + 1.6} C {x - 3.2},{ey - 4.2} {x + 3.2},{ey - 4.2} {x + 4.8},{ey + 1.6}", stroke="#ffffff", sw=2.4))
        b.append(P(f"M -3.6,{ey + 5.2} C -3,{ey + 10} 3,{ey + 10} 3.6,{ey + 5.2} Z", "#2a0f2a", stroke=INK, sw=.8)
                 + P(f"M -1.8,{ey + 8} C -1,{ey + 6.4} 1,{ey + 6.4} 1.8,{ey + 8} C 1,{ey + 9} -1,{ey + 9} -1.8,{ey + 8} Z", "#ff8ab4"))
    elif mood == "sleepy":
        for sx in (-1, 1):
            x = sx * 8.8
            lid = f"M {x - 5.4},{ey + .6} C {x - 3},{ey + 6.8} {x + 3},{ey + 6.8} {x + 5.4},{ey + .6} C {x + 2.6},{ey + 2} {x - 2.6},{ey + 2} {x - 5.4},{ey + .6} Z"
            b.append(P(lid, "#ffffff", op=.3, flt="blur2") + P(lid, "#e2d8ff", stroke=INK, sw=.8))
            b.append(P(f"M {x - 5.8},{ey + .4} C {x - 2.6},{ey + 2.4} {x + 2.6},{ey + 2.4} {x + 5.8},{ey + .4}", stroke=INK, sw=1.5))
            b.append(C(x - 1.6, ey + 3.2, .7, "#ffffff"))
        b.append(E(0, ey + 7.6, 1.5, 1.8, "#2a0f2a", stroke=INK, sw=.6))
    elif mood == "scared":
        for sx in (-1, 1):
            x = sx * 9
            b.append(E(x, ey - 1, 7, 8.2, "#ffffff", op=.35, flt="blur2"))
            b.append(E(x, ey - 1, 6.2, 7.4, "#ffffff", stroke=INK, sw=.9))
            b.append(C(x + sx * .5, ey, 1.5, INK) + C(x - 2, ey - 3.6, .9, "#ffffff"))
        b.append(P(f"M -3.4,{ey + 8} C -2,{ey + 6.2} -1,{ey + 9.4} 0,{ey + 7.6} C 1,{ey + 9.4} 2,{ey + 6.2} 3.4,{ey + 8}", stroke="#cbb8ff", sw=.9))
    else:
        big = mood == "curious"
        b.append(_crumb_eye(-8.8, ey - (1 if big else 0), 6.6 if big else 5.6, 8 if big else 6.8, look=(.6, 0) if big else (0, 0)))
        b.append(_crumb_eye(8.8, ey + (1 if big else 0), 4.8 if big else 5.6, 5.8 if big else 6.8, look=(.6, 0) if big else (0, 0)))
        if big:
            b.append(E(0, ey + 8.4, 1.4, 1.7, "#2a0f2a", stroke=INK, sw=.6))
        else:
            b.append(P(f"M -2.6,{ey + 7.4} C -1.8,{ey + 9} -.5,{ey + 9} 0,{ey + 7.6} C .5,{ey + 9} 1.8,{ey + 9} 2.6,{ey + 7.4}", stroke="#d6c8ff", sw=.9, op=.85))
    body_g = "".join(b)
    if mood == "curious":
        body_g = G(G(body_g, 0, 4), 0, -4, rot=-12)
    out.append(body_g)
    # stubby front paws, in front of the belly
    for sx in (-1, 1):
        x = sx * 7.2 * tuck
        g = P(paw, "#231a32") + _cres(paw, -1, 0, VIO, op=.6) + P(paw, stroke=INK, sw=1.1)
        g += P("M -1.3,1.4 L -1.3,0 M 1.3,1.4 L 1.3,0", stroke=INK, sw=.7) + E(-1.4, -3, 1.3, .9, CRUMB_HI, op=.7)
        out.append(G(g, x, -.4))
    # extras per mood
    if mood == "scared":
        for sx in (-1, 1):
            for k in range(3):
                x = sx * (28 + k * 3.2)
                out.append(P(f"M {x},{cy - 9 + k * 2} C {x + sx * 1.6},{cy - 4 + k * 2} {x - sx * 1.6},{cy + 1 + k * 2} {x},{cy + 6 + k * 2}",
                             stroke="#cdbcff", sw=1.1, op=round(.85 - k * .22, 2)))
        out.append(P(f"M 18,{cy - 16} C 16,{cy - 12} 16,{cy - 9} 18.5,{cy - 8.5} C 21,{cy - 9} 21,{cy - 12} 18,{cy - 16} Z", "#bfe6ff", stroke=INK, sw=.7))
    elif mood == "sleepy":
        out.append(P("M 17,-44 L 22,-44 L 17,-39.5 L 22,-39.5 M 24,-50.5 L 27.5,-50.5 L 24,-47.2 L 27.5,-47.2",
                     stroke="#d6c8ff", sw=1.1, op=.85))
    else:
        for px, py, pr, po in ((5, -51, 2.4, .5), (9, -55, 1.5, .36)):
            out.append(C(px, py, pr, "#3a2c52", op=po, flt="blur2") + C(px, py, pr * .6, "#4a3a66", op=po))
        if mood == "happy":
            out.append(_sparkle(-27, -40, 3.2) + _sparkle(28, -44, 2.4, "#e6d4ff") + _sparkle(-31, -26, 1.8, "#e6d4ff", .7))
    return G("".join(out), 0, 0, s)


@_scoped
def human_silhouette(h=500, col="#2a2440"):
    """flat silhouette of a standing person for scale and crowds: head top at -h, soles at about y = 0.
    Teen proportions (~7.5 heads), tousled hair, a short jacket; relaxed contrapposto (weight on the
    viewer-left leg) with loose arms and a gap to the waist so it reads at tiny sizes."""
    s = h / 1000
    head = ("M 2,-4 C 22,-6 40,6 46,26 C 50,40 50,54 47,66 C 46,74 44,82 42,88 C 38,100 28,112 14,120 "
            "C 8,124 -2,125 -10,121 C -24,112 -36,98 -40,86 C -44,80 -46,72 -46,64 C -50,50 -48,30 -40,16 "
            "C -30,2 -14,-4 2,-4 Z")
    tufts = ["M -45,40 C -49,52 -51,64 -51,78 C -47,72 -45,67 -43,62 Z",
             "M 46,44 C 50,56 52,68 51,80 C 48,74 46,69 44,64 Z",
             "M -10,-2 C -6,-10 2,-16 10,-18 C 8,-12 8,-6 10,-2 Z",
             "M 20,-2 C 28,-6 36,-8 42,-6 C 38,-2 36,2 36,6 Z"]
    neck = "M -14,104 C -14,122 -16,136 -22,150 L 24,150 C 18,136 16,122 16,104 Z"
    torso = ("M -20,140 C -38,150 -62,158 -78,168 C -92,176 -97,194 -95,214 C -93,232 -86,246 -80,254 "
             "C -74,296 -64,334 -60,362 C -62,400 -70,440 -74,488 L -72,502 C -40,508 -12,506 0,503 "
             "C 20,508 50,510 76,508 L 76,494 C 72,446 64,404 60,374 C 64,334 74,296 80,252 "
             "C 86,246 94,232 96,212 C 98,190 92,172 78,164 C 62,156 40,150 22,140 Z")
    limbs = [
        [(-80, 200, 30), (-86, 270, 27), (-88, 350, 22), (-87, 420, 19), (-86, 470, 18), (-85, 486, 14),
         (-86, 502, 18), (-85, 528, 17), (-83, 550, 6)],
        [(80, 196, 30), (87, 266, 27), (90, 346, 22), (91, 416, 19), (91, 464, 18), (90, 480, 14),
         (91, 496, 18), (91, 522, 17), (89, 544, 6)],
        [(-34, 480, 64), (-38, 570, 54), (-35, 700, 36), (-36, 780, 38), (-32, 900, 20)],
        [(34, 486, 62), (38, 574, 52), (31, 708, 35), (35, 788, 36), (40, 902, 19)],
    ]
    parts = [head, neck, torso] + tufts
    for pts in limbs:
        c, ws = _spline(pts, 6)
        parts.append(_ribbon(c, ws))
    parts += ["M -44,898 C -46,918 -52,938 -52,950 C -52,962 -14,962 -14,950 C -14,938 -18,918 -21,898 Z",
              "M 30,900 C 30,920 32,938 34,950 C 36,962 70,962 68,952 C 64,940 54,920 50,900 Z"]
    out = "".join(P(d, col) for d in parts)     # separate shapes so overlaps never cancel (nonzero rule)
    out += E(-84, 212, 15, 26, col) + E(84, 208, 15, 26, col)          # deltoid caps
    out += E(-83, 538, 8, 12, col) + E(89, 532, 8, 12, col)            # rounded hands
    return G(out, 0, -h, s)
