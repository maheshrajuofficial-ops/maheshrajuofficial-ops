"""Render contact sheets of a cast v2 module so you can LOOK at your work.

Run from unwept/art_src:
  python3 cast/preview.py wren                 # every sheet for every variant
  python3 cast/preview.py wren --only bust,expr --variant tunic
  python3 cast/preview.py --snippet "G(cast.wren.head(variant='tunic'),0,0,1)" --vb "-170 -150 340 330" --px 900 --out cast/_preview/x.png
  python3 cast/preview.py wren --legacy        # same sheets drawn with the OLD art, for comparison
  python3 cast/preview.py --panels 7,52,53      # Chapter 1 panels (art only, no lettering) -> cast/_preview/panels.png
  python3 cast/preview.py --panels 7,52 --legacy
  python3 cast/preview.py --sheets --out cast/_preview/me_sheets   # the character-design section as the reader shows
                                                # it -> me_sheets_01.png .. _10.png (one per sheet)
  python3 cast/preview.py --chapter 2 --panels 1,2,3,4,5,6 --out cast/_preview/ch02_a.png
                                                # chapters 2-40 WITH lettering, as readers see them
  Several artists work at once: ALWAYS pass --out with your own prefix for --panels/--sheets/--snippet.
Sheets (PNG, written to cast/_preview/):
  full   - every variant's full figure on the character-sheet stage
  bust   - every variant's bust (the sheet's portrait frame)
  lights - bust under the default light and the four chapter presets MON/RAIN/VIOL/UNDER
  expr   - every eyes mode, mouth mode and extra flag (errors show as red cards)
  zoom   - 4x face close-ups (check line quality here)
  scale  - the figure tiny (as in a crowd panel) and the head huge (as in a close-up panel)
Read the PNGs with your image viewer tool after each change.
"""
import sys, os, argparse, importlib, traceback, subprocess, html as _html
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
os.chdir(ROOT)
from art import *  # noqa
import cast  # noqa

LIGHTS = {
    "default": None,
    "MON": dict(rim="#6fb8ff", shade="#16244e", amb="#4a6aa8", amb_t=.22, key="#cfe6ff"),
    "RAIN": dict(rim="#9fb2d6", shade="#2a3050", amb="#8a9ab8", amb_t=.14, key="#e8eeff"),
    "VIOL": dict(rim="#b48cff", shade="#2a1450", amb="#7a5aa8", amb_t=.22, key="#efe4ff"),
    "UNDER": dict(rim="#ffcf6a", shade="#2a1450", amb="#8a5cff", amb_t=.28, key="#f4e4ff", rim_side=-1),
}
EYES = ["normal", "wide", "pin", "half", "closed", "dead"]
MOUTHS = ["flat", "frown", "smile", "smirk", "tiny", "open", "cough", "o", "grit", "sob"]
EXTRAS = [dict(sweat=True), dict(tears=True, mouth="sob", brow="worried"), dict(wet=True), dict(cracks=True),
          dict(glow="#b48cff", eyes="wide"), dict(blush=True, mouth="smile"), dict(sludge=True, mouth="cough"),
          dict(welling=True, brow="worried", mouth="o"), dict(headset=True), dict(hl=False), dict(look=(-5, 0)),
          dict(look=(5, 3)), dict(brow="angry", mouth="grit"), dict(brow="sharp"), dict(brow="soft"), dict(brow="flat")]


def svg(vb, body, w=None, bg="#0d0a18"):
    st = f' style="width:{w}px;background:{bg}"' if w else f' style="background:{bg}"'
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg"{st}>{body}</svg>'


def card(label, fn, vb, w):
    try:
        body = fn()
        inner = svg(vb, body, w)
    except Exception:
        tb = traceback.format_exc()
        print(f"[ERROR] {label}\n{tb}")
        inner = f'<div class="err" style="width:{w}px">{_html.escape(tb[-600:])}</div>'
    return f'<figure>{inner}<figcaption>{_html.escape(label)}</figcaption></figure>'


def page(title, cards, out, width=1400, scale=1):
    h = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#06050a;color:#cfc8e6;font:14px sans-serif;padding:12px}}
h1{{font-size:16px;margin:4px 0 10px}} .g{{display:flex;flex-wrap:wrap;gap:10px}}
figure{{margin:0}} figcaption{{text-align:center;padding:3px 0;color:#9a92b8}} svg{{display:block}}
.err{{background:#3a0a10;color:#ffb0b0;white-space:pre-wrap;font:10px monospace;padding:6px;min-height:120px}}
</style></head><body>{SHARED_DEFS}<h1>{_html.escape(title)}</h1><div class="g">{"".join(cards)}</div></body></html>'''
    tmp = out[:-4] + ".html"
    open(tmp, "w").write(h)
    subprocess.run(["node", os.path.join(HERE, "shot.js"), tmp, out, str(width), str(scale)], check=True)
    os.remove(tmp)
    print("wrote", out)


def stage_bg(W, top=-70, bottom=1010, glow="#8a5cff"):
    from scenes import vgrad, rglow
    b = vgrad(W, bottom - top, [(0, "#0d0a18"), (1, "#05040a")], x=0, y=top) + rglow(W / 2, 420, W * .55, glow, .28)
    b += "".join(P(f"M {x},{top} L {x},{bottom}", stroke="#ffffff", sw=1, op=.04) for x in range(0, int(W), 40))
    b += "".join(P(f"M 0,{y} L {W},{y}", stroke="#ffffff", sw=1, op=.04) for y in range(0, bottom, 40))
    return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("module", nargs="?")
    ap.add_argument("--variant", default=None, help="comma list; default = module.VARIANTS")
    ap.add_argument("--only", default="full,bust,lights,expr,zoom,scale")
    ap.add_argument("--legacy", action="store_true", help="draw the same sheets with the old art (needs legacy keys)")
    ap.add_argument("--snippet"); ap.add_argument("--vb", default="-170 -150 340 330"); ap.add_argument("--px", type=int, default=800)
    ap.add_argument("--out")
    ap.add_argument("--panels", help="comma list of Chapter 1 panel numbers (1-60)")
    ap.add_argument("--sheets", action="store_true")
    ap.add_argument("--chapter", type=int, help="chapter number (2-40); use with --panels")
    ap.add_argument("--scale", type=float, default=0.6, help="screenshot scale for --chapter")
    a = ap.parse_args()
    od = os.path.join(HERE, "_preview")
    os.makedirs(od, exist_ok=True)
    if a.legacy:
        os.environ["UNWEPT_LEGACY"] = "1"
    if a.chapter:
        env = dict(os.environ, UNWEPT_NOINDEX="1")
        subprocess.run([sys.executable, "build.py", "--book", str(a.chapter)], check=True, env=env)
        page_ = os.path.abspath(os.path.join(ROOT, "..", "book", f"ch{a.chapter:02d}.html"))
        want = [int(x) for x in a.panels.split(",")] if a.panels else []
        out = os.path.abspath(a.out or os.path.join(od, f"ch{a.chapter:02d}_panels.png"))
        js = out[:-4] + "_tmp.js"
        open(js, "w").write("""const { chromium } = require('playwright');
(async () => { const [,, file, out, ch, want, sc] = process.argv; const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 800, height: 900 }, deviceScaleFactor: +sc });
await p.goto('file://' + file); await p.evaluate(() => document.fonts.ready);
const ids = want ? want.split(',').map(n => 'c' + ch + 'p' + n) : null;
await p.evaluate((ids) => { document.querySelector('.topbar').style.display = 'none';
  document.querySelectorAll('.ch-card,.ch-end,.foot,.gut').forEach(e => e.style.display = 'none');
  document.querySelectorAll('figure.pn').forEach(f => { if (ids && !ids.includes(f.id)) f.style.display = 'none'; else f.style.marginBottom = '14px'; }); }, ids);
await p.evaluate(() => window.unweptLayoutAll && window.unweptLayoutAll());
const qa = await p.evaluate(() => window.unweptQA ? window.unweptQA() : []);
for (const q of qa) if (!ids || ids.includes(q.id)) console.log('LETTERING ' + q.id + ': ' + q.issues.join(', '));
await p.waitForTimeout(300); await p.screenshot({ path: out, fullPage: true }); await b.close(); })();""")
        subprocess.run(["node", js, page_, out, str(a.chapter), a.panels or "", str(a.scale)], check=True)
        os.remove(js)
        print("wrote", out)
        return
    if a.panels:
        import panels
        want = [int(x) for x in a.panels.split(",")]
        ps = [p for p in panels.build() if "gutter" not in p]
        cards = [f'<figure>{svg(f"0 0 800 {ps[n - 1]["h"]}", ps[n - 1]["svg"], 800)}<figcaption>P{n}</figcaption></figure>' for n in want]
        page("Chapter 1 panels (lettering omitted)", cards, a.out or os.path.join(od, "panels" + ("_legacy" if a.legacy else "") + ".png"), 840)
        return
    if a.sheets:
        pre = a.out or os.path.join(od, "sheets")  # files: <pre>_NN.png
        out = pre + "_tmp.html"
        subprocess.run([sys.executable, "build.py", out, "cast"], check=True)
        js = pre + "_tmp.js"
        open(js, "w").write("""const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
await p.goto('file://' + process.argv[2]); await p.waitForTimeout(400);
const els = await p.$$('article.sheet'); for (let i = 0; i < els.length; i++) {
  await els[i].screenshot({ path: process.argv[3] + '_' + String(i + 1).padStart(2, '0') + '.png' }); }
await b.close(); })();""")
        subprocess.run(["node", js, os.path.abspath(out), os.path.abspath(pre)], check=True)
        os.remove(js); os.remove(out)
        print("wrote", pre + "_NN.png")
        return
    if a.snippet:
        import chars, figures, beasts, scenes  # noqa
        env = dict(globals()); env.update(dict(chars=chars, figures=figures, beasts=beasts, scenes=scenes, cast=cast))
        for n in os.listdir(HERE):
            if n.endswith(".py") and n not in ("__init__.py", "preview.py"):
                try:
                    env[n[:-3]] = importlib.import_module("cast." + n[:-3])
                except Exception:
                    traceback.print_exc()
        out = a.out or os.path.join(od, "snippet.png")
        page("snippet", [card(a.snippet, lambda: eval(a.snippet, env), a.vb, a.px)], out, a.px + 40)
        return
    if a.legacy:
        os.environ["UNWEPT_LEGACY"] = "1"
        import chars, figures
        inv = {}
        for k, (m, v) in cast.HEADS.items():
            if m == a.module:
                inv.setdefault(v, {})["head"] = k
        for k, (m, v) in cast.FIGS.items():
            if m == a.module:
                inv.setdefault(v, {})["fig"] = k
        variants = list(inv)
        H = lambda v, **kw: chars.head(inv[v]["head"], kw.get("expr"), kw.get("lit"), body=kw.get("body", True))
        F = lambda v, **kw: figures.figure(inv[v]["head"], inv[v].get("fig"), expr=kw.get("expr"), lit=kw.get("lit"), rim=kw.get("rim", "#9a7bff"))
        tag = a.module + "_legacy"
    else:
        m = importlib.import_module("cast." + a.module)
        variants = getattr(m, "VARIANTS", [None])
        H = lambda v, **kw: m.head(variant=v, **kw)
        F = (lambda v, **kw: m.figure(variant=v, **kw)) if hasattr(m, "figure") else None
        tag = a.module
    if a.variant:
        variants = [None if x == "None" else x for x in a.variant.split(",")]
    only = a.only.split(",")
    vs = lambda v: f"[{v}]" if v else ""
    if "full" in only and F:
        cards = []
        for v in variants:
            def fn(v=v):
                g, sc = F(v)
                return stage_bg(440) + E(220, 968, 120 * sc, 14, "#000", op=.7, flt="blur6") + G(g, 220, 970 - 965 * sc, sc)
            cards.append(card(f"figure {vs(v)} (stage scale as on sheet)", fn, "0 -70 440 1080", 440))
        page(f"{tag} full figures", cards, os.path.join(od, f"{tag}_full.png"), 1400)
    if "bust" in only:
        cards = [card(f"bust {vs(v)}", (lambda v=v: H(v)), "-170 -150 340 330", 520) for v in variants]
        page(f"{tag} busts", cards, os.path.join(od, f"{tag}_bust.png"), 1650)
    for v in variants:
        sfx = f"_{v}" if v else ""
        if "lights" in only:
            cards = [card(f"{n}", (lambda L=L, v=v: H(v, lit=L)), "-170 -150 340 330", 330) for n, L in LIGHTS.items()]
            page(f"{tag}{vs(v)} lighting presets", cards, os.path.join(od, f"{tag}{sfx}_lights.png"), 1760)
        if "expr" in only:
            cards = [card(f"eyes={e}", (lambda e=e, v=v: H(v, expr=dict(eyes=e))), "-95 -125 190 205", 190) for e in EYES]
            cards += [card(f"mouth={mo}", (lambda mo=mo, v=v: H(v, expr=dict(mouth=mo))), "-95 -125 190 205", 190) for mo in MOUTHS]
            cards += [card(", ".join(f"{k}={x}" for k, x in ex.items()), (lambda ex=ex, v=v: H(v, expr=ex)), "-95 -125 190 205", 190) for ex in EXTRAS]
            page(f"{tag}{vs(v)} expressions", cards, os.path.join(od, f"{tag}{sfx}_expr.png"), 1650)
        if "zoom" in only:
            cards = [card("face 4x default", (lambda v=v: H(v)), "-80 -100 160 185", 640),
                     card("face 4x VIOL wide", (lambda v=v: H(v, expr=dict(eyes="wide"), lit=LIGHTS["VIOL"])), "-80 -100 160 185", 640)]
            page(f"{tag}{vs(v)} zoom", cards, os.path.join(od, f"{tag}{sfx}_zoom.png"), 1340)
        if "scale" in only and F:
            def tiny(v=v):
                g, sc = F(v)
                return G(g, 60, 10, .12 * sc)
            cards = [card("figure at 12% (crowd panel)", tiny, "0 0 120 130", 240),
                     card("head at 5x, clipped (close-up panel)", (lambda v=v: G(H(v), 0, 0, 5)), "-400 -250 800 600", 800)]
            page(f"{tag}{vs(v)} scale", cards, os.path.join(od, f"{tag}{sfx}_scale.png"), 1140)


if __name__ == "__main__":
    main()
