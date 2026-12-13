"""Shrink a finished book page without changing a pixel: every self-contained shape element (path,
ellipse, circle, rect, polygon, polyline, line) that appears more than once on the page is stored once
in a hidden <defs> and drawn with <use>. A <use> renders its target in the use's own place and inherits
from the use's parents, exactly like the inline copy did. Face/eye markers (class fa/fe) and anything
with an id stay inline."""
import re
from collections import Counter

_EL = re.compile(r'<(?:path|ellipse|circle|rect|polygon|polyline|line) [^<>]*?/>')
MIN_LEN = 90


def _ok(e):
    return len(e) >= MIN_LEN and ' id="' not in e and 'class="f' not in e


def pack(page):
    c = Counter(e for e in _EL.findall(page) if _ok(e))
    ids = {}
    defs = []
    for e, n in c.items():
        if n > 1:
            k = f"dq{len(ids):x}"
            ids[e] = k
            defs.append(e.replace(" ", f' id="{k}" ', 1))
    if not ids:
        return page
    body = _EL.sub(lambda m: f'<use href="#{ids[m.group(0)]}"/>' if m.group(0) in ids else m.group(0), page)
    store = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + "".join(defs) + "</defs></svg>"
    i = body.find("<main>")
    return body[:i] + store + body[i:] if i >= 0 else body
