"""UNWEPT cast v2: hand-authored character models.

Old entry points (chars.head, chars.back_head, figures.figure) look up their key
here first. A character module is only used once it sets READY = True, so half-
finished work never breaks the build. Set UNWEPT_LEGACY=1 to force the old art.
"""
import importlib, os, sys, traceback

# UNWEPT_STRICT=1 (final builds): any error in a v2 module is raised.
# Default (while several artists work at once): a broken module falls back to the old art with a warning.
def _strict():
    return bool(os.environ.get("UNWEPT_STRICT"))

# legacy key -> (module name, variant)
HEADS = {
    "wren": ("wren", "lanternhall"), "wren_tunic": ("wren", "tunic"), "jonah": ("wren", "earth"),
    "jonah11": ("jonah11", None), "lily4": ("lily4", None), "lily17": ("lily17", None),
    "june": ("june", None), "otto": ("otto", None), "solenne": ("solenne", None), "dorian": ("dorian", None),
    "iona": ("iona", None), "severin": ("severin", None), "miriam": ("miriam", None), "maren": ("maren", None),
    "x_student_m": ("extras", "student_m"),
    "x_student_f": ("extras", "student_f"),
    "x_student_lantern": ("extras", "student_lantern"),
    "x_student_beacon": ("extras", "student_beacon"),
    "x_vigil": ("extras", "vigil"),
    "x_auditor": ("extras", "auditor"),
    "x_citizen_m": ("extras", "citizen_m"),
    "x_citizen_f": ("extras", "citizen_f"),
    "x_elder": ("extras", "elder"),
    "x_child": ("extras", "child"),
    "x_instructor": ("extras", "instructor"),
    "mags": ("mags", None), "fennick": ("fennick", None),
    "hask": ("hask", None), "cassius": ("cassius", None),
    "vesk": ("vesk", None), "kit": ("unlit", "kit"), "moth": ("unlit", "moth"), "brannoch": ("unlit", "brannoch"),
    "imogen": ("imogen", None), "halloran": ("halloran", None), "dorian_armor": ("dorian", "armor"),
    "miriam_crystal": ("miriam", "crystal"),
    "fathom": ("fathom", "fathom"), "severin_zenith": ("severin_zenith", "zenith"),
}
# legacy figure key -> (module name, variant)
FIGS = {
    "wren": ("wren", "lanternhall"), "wren_exile": ("wren", "tunic"), "jonah": ("wren", "earth"),
    "jonah11": ("jonah11", None), "lily4": ("lily4", None), "june": ("june", None), "otto": ("otto", None),
    "solenne": ("solenne", None), "dorian": ("dorian", None), "iona": ("iona", None), "severin": ("severin", None),
    "miriam": ("miriam", None),
    "x_student_m": ("extras", "student_m"),
    "x_student_f": ("extras", "student_f"),
    "x_student_lantern": ("extras", "student_lantern"),
    "x_student_beacon": ("extras", "student_beacon"),
    "x_vigil": ("extras", "vigil"),
    "x_auditor": ("extras", "auditor"),
    "x_citizen_m": ("extras", "citizen_m"),
    "x_citizen_f": ("extras", "citizen_f"),
    "x_elder": ("extras", "elder"),
    "x_child": ("extras", "child"),
    "x_instructor": ("extras", "instructor"),
    "mags": ("mags", None), "fennick": ("fennick", None),
    "hask": ("hask", None), "cassius": ("cassius", None),
    "vesk": ("vesk", None), "kit": ("unlit", "kit"), "moth": ("unlit", "moth"), "brannoch": ("unlit", "brannoch"),
    "imogen": ("imogen", None), "halloran": ("halloran", None), "dorian_armor": ("dorian", "armor"),
    "miriam_crystal": ("miriam", "crystal"),
    "fathom": ("fathom", "fathom"), "severin_zenith": ("severin_zenith", "zenith"),
}

_cache = {}


def _mod(name):
    if os.environ.get("UNWEPT_LEGACY"):
        return None
    if name not in _cache:
        try:
            _cache[name] = importlib.import_module(f"cast.{name}")
        except ModuleNotFoundError as e:
            if e.name != f"cast.{name}":
                raise
            _cache[name] = None
        except Exception:
            if _strict():
                raise
            print(f"[cast] WARNING: cast.{name} failed to import; using old art", file=sys.stderr)
            traceback.print_exc(limit=2)
            _cache[name] = None
    m = _cache[name]
    return m if (m is not None and getattr(m, "READY", False)) else None


def _safe(fn, what):
    def call(**kw):
        try:
            return fn(**kw)
        except Exception:
            if _strict():
                raise
            print(f"[cast] WARNING: {what} raised; using old art", file=sys.stderr)
            traceback.print_exc(limit=2)
            return None
    return call


def head_impl(key):
    if key not in HEADS:
        return None
    name, variant = HEADS[key]
    m = _mod(name)
    if not m:
        return None
    return _safe(lambda **kw: m.head(variant=variant, **kw), f"{name}.head")


def figure_impl(fig_key):
    if fig_key not in FIGS:
        return None
    name, variant = FIGS[fig_key]
    m = _mod(name)
    if not m:
        return None
    return _safe(lambda **kw: m.figure(variant=variant, **kw), f"{name}.figure")


def back_head_impl(key):
    if key not in HEADS:
        return None
    name, variant = HEADS[key]
    m = _mod(name)
    if not m or not hasattr(m, "back_head"):
        return None
    return _safe(lambda **kw: m.back_head(variant=variant, **kw), f"{name}.back_head")


def chibi_impl(key):
    """key is a legacy head key; returns a callable(mood=...) or None."""
    if key not in HEADS:
        return None
    name, variant = HEADS[key]
    m = _mod(name)
    if not m or not hasattr(m, "chibi"):
        return None
    return _safe(lambda **kw: m.chibi(variant=variant, **kw), f"{name}.chibi")
