"""Chapter kit: everything a panel artist needs to draw one UNWEPT chapter (2-40).

A chapter lives in chapters/chNN.py and only draws ART. The lettering (captions,
speech bubbles, sound effects, system windows, chat, ghost voices) comes from the
chapter script cast/ref/chapters/chNN.md automatically, so nobody retypes dialogue.

    from chapter_kit import *

    def p1():
        g = mood_bg("violet", 700, seed=1)
        g += hd("wren_tunic", 400, 330, 1.6, dict(cracks=True), VIOL)
        return panel(700, g, zone="bottom")

Each p<N>() returns panel(h, svg, ...) for script panel N. Missing panels build as
placeholders that show the script's ART line, so a half-finished chapter still builds.

panel(h, svg, zone="top", at=None, drop=(), extra=(), cls="")
    h      panel height in px at 800 px wide (typical 500-900; "xl"/"tall" panels 900-1300)
    zone   where auto-lettering stacks: "top" | "bottom" | "left" | "right" | "split"
           (split = captions at the top, bubbles at the bottom). Pick the zone that keeps
           faces and key action clear.
    at     optional list, one entry per lettering item in script order: None (auto) or
           (x, y) or (x, y, w) or dict(x=, y=, w=, tail="b|t|l|r", tx=30). Units are %
           of panel width/height. Use it to put a bubble next to its speaker.
    drop   indices of lettering items NOT to letter (e.g. text you drew into the art)
    extra  extra lettering dicts appended as-is
"""
import math, os, random, re

from art import *  # noqa: F401,F403
from scenes import *  # noqa: F401,F403
from panels import drip_window, notes, rain_bg, MON, RAIN, VIOL, UNDER  # noqa: F401
from chars import head, back_head as _back_head  # noqa: F401
from figures import figure  # noqa: F401
import beasts as _beasts
from beasts import hush_mask, human_silhouette, tendrils  # noqa: F401

# ------------------------------------------------------------------ page-level reuse
# Every distinct drawing (a head with one expression and light, a figure, a creature) is stored ONCE
# per chapter page in a hidden <defs> block and each use is a cheap <use>. Same art, a fraction of the size.
_DEFS, _CACHE = {}, {}


def _key(v):
    if isinstance(v, dict):
        return tuple(sorted((k, _key(x)) for k, x in v.items()))
    if isinstance(v, (list, tuple)):
        return tuple(_key(x) for x in v)
    return v


def reuse(kind, args, make):
    """<use> of a drawing stored once per page. make() is only called the first time."""
    k = (kind, _key(args))
    if k not in _CACHE:
        rid = uid("pg")
        _DEFS[rid] = make()
        _CACHE[k] = rid
    return f'<use href="#{_CACHE[k]}"/>'


def page_defs():
    """Hidden <svg> holding every stored drawing; build.py puts it at the top of the chapter page."""
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + "".join(
        f'<g id="{k}">{v}</g>' for k, v in _DEFS.items()) + "</defs></svg>"


def reset_page():
    _DEFS.clear()
    _CACHE.clear()


def hd(key, x, y, s, expr=None, lit=None, rot=0, flip=False, body=True, over=None):
    """Head/bust of a cast member, face centre at (x, y)."""
    inner = reuse("hd", (key, expr, lit, body), lambda: head(key, expr, lit, body=body))
    return G(inner + FA(-72, -80, 144, 158) + FE(-60, -28, 120, 48), x, y, s, rot=rot, sx=(-s if flip else None))


def fig(key, fkey, x, ground, s, expr=None, rim="#9a7bff", lit=None):
    """Full figure of a cast member with its feet on (x, ground)."""
    box = {}

    def make():
        g, sc = figure(key, fkey, expr=expr, rim=rim, lit=lit)
        box["sc"] = sc
        return g
    k = ("figsc", _key((key, fkey, expr, rim, lit)))
    inner = reuse("fig", (key, fkey, expr, rim, lit), make)
    if "sc" in box:
        _CACHE[k] = box["sc"]
    sc = _CACHE.get(k, 1.0)
    kk = s * sc
    fa = FA(-95, 30, 190, 240) if key.startswith("lily4") else FA(-62, 38, 124, 150)
    return G(inner + fa, x, ground - 965 * kk, kk)


def back_head(key, rim="#b48cff", body=True, cloth="#6c6a68"):
    return reuse("bh", (key, rim, body, cloth), lambda: _back_head(key, rim=rim, body=body, cloth=cloth))


def _wrap(name):
    fn = getattr(_beasts, name)

    def w(*a, **k):
        return reuse(name, (a, k), lambda: fn(*a, **k))
    w.__doc__ = fn.__doc__
    w.__name__ = name
    return w


murmur_skull = _wrap("murmur_skull")
_hush_raw = _wrap("hush")


def hush(*a, **k):
    """Full-body Hush, frame ~ x[-220,220] y[0,1000], feet at ~965 (one stored drawing per page)."""
    return _hush_raw(*a, **k) + FA(-42, 38, 84, 124)


def murmur(s=1, facing=-1, chest=True, rim=_beasts.VIO):
    """Murmur, origin at its feet; one stored drawing per page, scaled per use."""
    return G(reuse("murmur", (chest, rim), lambda: _beasts.murmur(1, -1, chest, rim)) + FA(-198, -168, 100, 115), 0, 0, s, sx=-facing * s)


def wail(s=1):
    return G(reuse("wail", (), lambda: _beasts.wail(1)) + FA(-218, -562, 70, 104), 0, 0, s)


def dirge(s=1):
    return G(reuse("dirge", (), lambda: _beasts.dirge(1)) + FA(-48, -472, 96, 104), 0, 0, s)


def lament(s=1):
    return G(reuse("lament", (), lambda: _beasts.lament(1)) + FA(-62, -830, 124, 185), 0, 0, s)


def crumb(s=1, scared=False, mood=None):
    return G(reuse("crumb", (scared, mood), lambda: _beasts.crumb(1, scared, mood)) + FA(-30, -46, 60, 48), 0, 0, s)


_NUM = re.compile(r"(-?\d+\.\d)\d+")


def _slim_d(svg):
    """Round path coordinates to 1 decimal (inside d="..." only; transforms and opacities untouched)."""
    return re.sub(r' d="([^"]*)"', lambda m: ' d="' + _NUM.sub(r"\1", m.group(1)) + '"', svg)

W = 800
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "cast", "ref", "chapters")

# extra light presets for later chapters
FIRE = dict(rim="#ffb35a", shade="#4a1a10", amb="#c0602a", amb_t=.18, key="#fff0d8")
GOLD = dict(rim="#ffd56b", shade="#4a3a2a", amb="#c8963c", amb_t=.16, key="#fff4d8")
COLD = dict(rim="#bfe6ff", shade="#1a2a4a", amb="#8ab0d8", amb_t=.16, key="#eef6ff")
DAWN = dict(rim="#ffc8a0", shade="#3a2a4a", amb="#d8a0a0", amb_t=.12, key="#fff0e0")
NIGHT = dict(rim="#7a9cff", shade="#10142a", amb="#3a4a7a", amb_t=.24, key="#d8e0ff")
LIGHTS = dict(dusk=None, violet=VIOL, lake=VIOL, fire=FIRE, white=COLD, rain=RAIN, night=NIGHT, dawn=DAWN, warm=GOLD,
              screen=MON, sepia=GOLD, gold=GOLD, void=VIOL)


def light_for(mood):
    """Lighting preset matching a script mood (None = character default)."""
    return LIGHTS.get(mood)


# ------------------------------------------------------------------ script

def load_script(ch):
    """Parse cast/ref/chapters/chNN.md -> dict(title, panels=[dict(n, mood, size, art, items)])."""
    txt = open(os.path.join(SCRIPTS, f"ch{ch:02d}.md"), encoding="utf8").read()
    title = txt.split("\n", 1)[0].split("·", 1)[1].strip()
    panels = []
    for block in re.split(r"\n(?=## P\d+)", txt)[1:]:
        lines = block.strip().split("\n")
        m = re.match(r"## P(\d+)\s+\(mood: ([^,]*), size: ([^)]*)\)", lines[0])
        p = dict(n=int(m.group(1)), mood=m.group(2).strip() or "dusk", size=m.group(3).strip() or "md", art="", items=[])
        for ln in lines[1:]:
            if ln.startswith("ART: "):
                p["art"] = ln[5:]
            elif ln.startswith("- ["):
                k = re.match(r"- \[([^\]]+)\] (.*)", ln)
                kind, rest = k.group(1), k.group(2)
                who, text = None, rest
                if kind.startswith(("bubble", "ghost", "chat")) and ": " in rest:
                    who, text = rest.split(": ", 1)
                p["items"].append(dict(kind=kind, who=who, text=text.replace(" / ", "\n")))
        panels.append(p)
    return dict(title=title, panels=panels)


# ------------------------------------------------------------------ lettering

CAP_STYLE = {"cap-tag": "time", "cap-jonah": "", "cap-solenne": "solenne", "cap-dorian": "dorian", "cap-iona": "iona",
             "cap-memory": "memory", "cap-jagged": "jagged", "small": "tiny"}
BUB_STYLE = ("shout", "whisper", "chorus", "crumb", "dreamy", "broadcast", "monster", "offpanel")


def _lines(text, chars):
    return sum(max(1, math.ceil(len(part) / max(8, chars))) for part in text.split("\n"))


def _est(kind, text, w, h):
    """Estimated height (in % of panel height) of a lettering box of width w%."""
    px_w = w * W / 100
    if kind == "cap":
        n = _lines(text, (px_w - 28) / 10.9)
        return (n * 26.5 + 24) / h * 100
    if kind == "bub":
        n = _lines(text, (px_w - 48) / 11)
        return (n * 26.5 + 38) / h * 100
    if kind == "sys":
        n = _lines(text, (px_w - 30) / 10.8)
        return (n * 25 + 28) / h * 100
    if kind == "chat":
        return (len(text.split("\n")) * 24 + 18) / h * 100
    if kind == "ghost":
        n = _lines(text, (px_w - 20) / 10.5)
        return (n * 26 + 12) / h * 100
    return 6


def convert(item):
    """Script item -> lettering dict without position."""
    kind, text = item["kind"], item["text"]
    parts = kind.split()
    if parts[0] == "cap":
        style = " ".join(s for s in (CAP_STYLE.get(c, "") for c in parts[1:]) if s)
        return dict(t="cap", text=text, style=style)
    if parts[0] == "bubble":
        side = "right" if "right" in parts else "left"
        style = " ".join(s if s != "offpanel" else "off" for s in parts if s in BUB_STYLE)
        if "cont" in parts:
            style += " cont"
        return dict(t="bub", text=text, style=style.strip(), side=side, who=item.get("who"))
    if parts[0] == "sfx":
        style = "soft" if "sfx-soft" in parts else ("silent" if "sfx-silent" in parts else "")
        return dict(t="sfx", text=text, style=style)
    if parts[0] == "sys":
        k = next((c[4:] for c in parts if c.startswith("sys-")), "under")
        return dict(t="sys", text=text, style=k)
    if parts[0] == "chat":
        return dict(t="chat", rows=[(item.get("who") or "chat", text, "#9d8cff")])
    if parts[0] == "ghost":
        return dict(t="ghost", text=text, who=item.get("who") or "")
    return dict(t="cap", text=text, style="")


def auto_letters(p, h, zone="top", at=None, drop=(), extra=()):
    """Lay out a script panel's lettering. Returns (letters, overflow_flag)."""
    raw = [convert(it) for it in p["items"]]
    # merge consecutive chat rows into one chat box
    items = []
    for i, L in enumerate(raw):
        if i in drop:
            continue
        if L["t"] == "chat" and items and items[-1]["t"] == "chat" and items[-1].get("_src") == i - 1:
            items[-1]["rows"] += L["rows"]
            items[-1]["_src"] = i
            items[-1]["_idx"].append(i)
            continue
        L["_src"] = i
        L["_idx"] = [i]
        items.append(L)
    at = list(at or [])
    gap = 1.4 + 900 / h * .6
    y_top, y_bot = 3.0, 97.0
    if zone == "bottom":
        flow = None  # computed after measuring
    out, over = [], False
    sfx_slots = [(64, 36), (8, 46), (66, 62), (12, 22), (60, 14)]
    sfx_i = 0
    flow_items = []
    for L in items:
        if L["t"] == "sfx":
            x, y = sfx_slots[sfx_i % len(sfx_slots)]
            sfx_i += 1
            L.update(x=x, y=y, w=30)
            out.append(L)
            continue
        if L["t"] == "cap":
            L["w"] = 46 if L.get("style") != "time" else 38
            L["x"] = 4 if zone != "right" else 50
        elif L["t"] == "bub":
            L["w"] = 40 if len(L["text"]) > 60 else (34 if len(L["text"]) > 24 else 26)
            if zone == "left":
                L["x"] = 4
            elif zone == "right":
                L["x"] = 96 - L["w"]
            else:
                L["x"] = 5 if L["side"] == "left" else 95 - L["w"]
            L["tail"] = "b" if zone != "bottom" else "t"
            L["tx"] = 30 if L["side"] == "left" else 62
        elif L["t"] == "sys":
            L["w"] = 72 if len(L["text"]) > 40 else 52
            L["x"] = (100 - L["w"]) / 2 if zone in ("top", "bottom", "split") else (4 if zone == "left" else 96 - L["w"])
        elif L["t"] == "chat":
            L["w"] = 44
            L["x"] = 54 if zone != "right" else 4
        elif L["t"] == "ghost":
            L["w"] = 70
            L["x"] = 15
        L["_h"] = _est(L["t"], L.get("text", "\n".join(r[1] for r in L.get("rows", []))), L["w"], h)
        flow_items.append(L)
    # vertical flow
    if zone == "split":
        top = [L for L in flow_items if L["t"] != "bub"]
        bot = [L for L in flow_items if L["t"] == "bub"]
    elif zone == "bottom":
        top, bot = [], flow_items
    else:
        top, bot = flow_items, []
    y = y_top
    for L in top:
        L["y"] = y
        y += L["_h"] + gap
    if y > y_bot:
        over = True
    total = sum(L["_h"] + gap for L in bot)
    y = max(y if zone == "split" else y_top, y_bot - total)
    if zone == "split" and y < (top[-1]["y"] + top[-1]["_h"] if top else 0):
        over = True
    for L in bot:
        L["y"] = y
        y += L["_h"] + gap
    if zone == "bottom" and total > y_bot - y_top:
        over = True
    out += flow_items
    # manual overrides
    for L in out:
        for idx in L["_idx"]:
            if idx < len(at) and at[idx] is not None:
                a = at[idx]
                if isinstance(a, dict):
                    L.update(a)
                else:
                    L["x"], L["y"] = a[0], a[1]
                    if len(a) > 2:
                        L["w"] = a[2]
                break
    for L in out:
        for k in ("_src", "_idx", "_h", "side", "who") if L["t"] != "ghost" else ("_src", "_idx", "_h"):
            L.pop(k, None)
    out.sort(key=lambda L: L.get("y", 0))
    return out + list(extra), over


# ------------------------------------------------------------------ panel helpers

def repeat(svg, places):
    """Draw one shape (a murmur, a figure, a crowd member) ONCE and place copies of it cheaply.
    places: list of (x, y) or (x, y, s) or (x, y, s, flip). Each copy is a <use>, so ten murmurs
    cost about the same as one.  e.g. repeat(murmur(1.0), [(120, 400, .5), (600, 400, .5, True)])"""
    rid = uid("rp")
    out = [f'<defs><g id="{rid}">{svg}</g></defs>']
    for p in places:
        x, y = p[0], p[1]
        sc = p[2] if len(p) > 2 else 1
        fl = len(p) > 3 and p[3]
        out.append(f'<use href="#{rid}" transform="translate({x:.1f},{y:.1f}) scale({-sc if fl else sc},{sc})"/>')
    return "".join(out)


PANEL_WARN, PANEL_MAX = 350_000, 600_000


def panel(h, svg, zone="top", at=None, drop=(), extra=(), cls=""):
    return dict(h=int(h), svg=svg, zone=zone, at=at, drop=tuple(drop), extra=list(extra), cls=cls)


MOODS = {
    "dusk": [(0, "#0c0a16"), (.6, "#171226"), (1, "#08070e")],
    "violet": [(0, "#0d0618"), (.55, "#24113e"), (1, "#08040f")],
    "lake": [(0, "#0a0d1c"), (.5, "#14183a"), (1, "#05060f")],
    "fire": [(0, "#1a0806"), (.55, "#3a160a"), (1, "#0c0403")],
    "white": [(0, "#d8dce8"), (.6, "#eef0f6"), (1, "#b8bccc")],
    "rain": [(0, "#0a0e18"), (.6, "#121a2a"), (1, "#070a10")],
    "night": [(0, "#04060e"), (.6, "#0a1024"), (1, "#020308")],
    "dawn": [(0, "#2a1e3a"), (.5, "#6a4a5a"), (1, "#d8a080")],
    "warm": [(0, "#1c120a"), (.6, "#3a2410"), (1, "#100a06")],
    "screen": [(0, "#04060c"), (.6, "#0a1428"), (1, "#03050a")],
    "sepia": [(0, "#2a2016"), (.6, "#4a3a28"), (1, "#1a140c")],
    "gold": [(0, "#1a1204"), (.55, "#4a3208"), (1, "#100a02")],
    "void": [(0, "#020104"), (.5, "#08040e"), (1, "#000000")],
}


def mood_bg(mood, h, seed=1, texture=True):
    """Full-panel background for a script mood, with light texture (particles, embers, rain...)."""
    stops = MOODS.get(mood, MOODS["dusk"])
    g = vgrad(W, h, stops)
    if not texture:
        return g
    if mood in ("violet", "void"):
        g += rglow(W * .5, h * .5, W * .6, "#8a5cff", .22) + particles(0, 0, W, h, n=40, color="#c9a5ff", rmax=2.2, seed=seed)
    elif mood == "lake":
        g += rglow(W * .5, h * .35, W * .55, "#5a6aff", .16) + particles(0, 0, W, h, n=24, color="#a9b8ff", rmax=1.8, seed=seed)
    elif mood == "fire":
        g += rglow(W * .5, h * .8, W * .7, "#ff7a1a", .3) + particles(0, 0, W, h, n=50, color="#ffb35a", rmax=2.4, seed=seed)
    elif mood == "rain":
        g += rain(W, h, n=int(h * .22), color="#b8c8e6", op=.3, seed=seed)
    elif mood == "night":
        g += particles(0, 0, W, h * .5, n=60, color="#ffffff", rmax=1.2, seed=seed)
    elif mood == "white":
        g += rglow(W * .5, h * .4, W * .7, "#ffffff", .5)
    elif mood in ("warm", "gold", "sepia"):
        g += rglow(W * .3, h * .3, W * .5, "#ffc870", .2)
    elif mood == "dawn":
        g += rglow(W * .5, h * 1.0, W * .8, "#ffd0a0", .35)
    return g


def placeholder(p, h=None):
    h = h or (900 if p["size"] in ("xl", "tall") else 560)
    g = mood_bg(p["mood"], h, seed=p["n"])
    words = p["art"].split()
    lines, cur = [], ""
    for wd in words:
        if len(cur) + len(wd) > 52:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    g += R(60, h / 2 - 20 - len(lines) * 14, W - 120, len(lines) * 28 + 40, "#000", op=.55, rx=10)
    g += "".join(T(W / 2, h / 2 - len(lines) * 14 + 10 + i * 28, ln, 20, "#b8b0d8", anchor="middle", font="Inter") for i, ln in enumerate(lines))
    return panel(h, g, zone="top")


def build_chapter(ch, module=None):
    """-> (title, panels list for the book builder, report dict)."""
    import importlib
    reset_page()
    sc = load_script(ch)
    if module is None:
        try:
            module = importlib.import_module(f"chapters.ch{ch:02d}")
        except ModuleNotFoundError:
            module = None
    out, missing, overflow, errors, heavy = [], [], [], [], []
    for p in sc["panels"]:
        fn = getattr(module, f"p{p['n']}", None) if module else None
        res = None
        if fn:
            try:
                res = fn()
            except Exception as e:  # keep building; report it
                if os.environ.get("UNWEPT_STRICT"):
                    raise
                errors.append((p["n"], repr(e)))
        if not res:
            missing.append(p["n"])
            res = placeholder(p)
        if len(res["svg"]) > PANEL_MAX and fn:
            msg = f"panel {p['n']} is {len(res['svg']) // 1000} KB (max {PANEL_MAX // 1000} KB): use repeat() for copies, fewer/smaller figures"
            if os.environ.get("UNWEPT_STRICT"):
                raise ValueError(msg)
            errors.append((p["n"], msg))
        elif len(res["svg"]) > PANEL_WARN and fn:
            heavy.append(p["n"])
        L, over = auto_letters(p, res["h"], res["zone"], res["at"], res["drop"], res["extra"])
        if over:
            overflow.append(p["n"])
        out.append(dict(h=res["h"], svg=_slim_d(res["svg"]), L=L, cls=res.get("cls", ""), n=p["n"]))
        gap = getattr(module, "GUTTERS", {}).get(p["n"]) if module else None
        if gap:
            out.append(dict(gutter=gap[0] if isinstance(gap, tuple) else gap, fade=isinstance(gap, tuple) and gap[1]))
    return sc["title"], out, dict(missing=missing, overflow=overflow, errors=errors, heavy=heavy, total=len(sc["panels"]), defs=_slim_d(page_defs()))
