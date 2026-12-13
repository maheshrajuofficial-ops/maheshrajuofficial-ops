"""Extract every chapter script from ../UNWEPT_Webtoon.html into cast/ref/chapters/chNN.md.

Run from unwept/art_src:  python3 team/extract_scripts.py
Format per panel:
  ## P<n>  (mood: <mood>, size: <size>)
  ART: <art direction>
  - [<lettering classes>] <Speaker>: <text>      (bubbles, ghost voices, chat)
  - [<lettering classes>] <text>                 (captions, sfx, system windows)
"""
import re, html, json, os

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "UNWEPT_Webtoon.html")
OUT = os.path.join(os.path.dirname(__file__), "..", "cast", "ref", "chapters")


def txt(s):
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()


def items(ink):
    """Split the .ink block into its top-level lettering elements."""
    out, i = [], 0
    while True:
        m = re.compile(r'<div class="([^"]+)"[^>]*>').search(ink, i)
        if not m:
            break
        depth, j = 1, m.end()
        while depth and j < len(ink):
            o = ink.find("<div", j)
            c = ink.find("</div>", j)
            if o != -1 and o < c:
                depth += 1
                j = o + 4
            else:
                depth -= 1
                j = c + 6
        out.append((m.group(1), ink[m.end():j - 6]))
        i = j
    return out


def main():
    t = open(SRC, encoding="utf8").read()
    arts = list(re.finditer(r'<article class="chapter" id="(ch-\d+|epilogue)" data-label="([^"]+)">', t))
    index = []
    os.makedirs(OUT, exist_ok=True)
    for k, m in enumerate(arts):
        # the epilogue is stored as "chapter 41" so the whole pipeline can draw it
        n = 41 if m.group(1) == "epilogue" else int(m.group(1)[3:])
        label = html.unescape(m.group(2))
        end = arts[k + 1].start() if k + 1 < len(arts) else t.find("</article>", m.start()) + 10
        body = t[m.start():end]
        title = label.split("·", 1)[1].strip()
        lines = [f"# {'Epilogue' if n == 41 else f'Chapter {n}'} · {title.title()}", ""]
        panels = re.findall(r'<figure class="panel ([^"]*)" id="c\d+-[pe](\d+)">(.*?)</figure>', body, re.S)
        for cls, pn, inner in panels:
            mood = " ".join(c[2:] for c in cls.split() if c.startswith("m-")) or "dusk"
            size = " ".join(c[2:] for c in cls.split() if c.startswith("s-")) or "md"
            lines.append(f"## P{pn}  (mood: {mood}, size: {size})")
            d = re.search(r'<div class="direction"><span class="tag">ART</span>(.*?)</div>', inner, re.S)
            if d:
                lines.append(f"ART: {txt(d.group(1))}")
            ink = re.search(r'<div class="ink">(.*?)</div><div class="direction"', inner, re.S)
            for kind, el in items(ink.group(1) if ink else ""):
                who = re.search(r'<span class="(?:who|chat-user)">(.*?)</span>', el, re.S)
                say = re.search(r'<span class="say">(.*?)</span>', el, re.S)
                if who:
                    text = txt(say.group(1)) if say else txt(el.replace(who.group(0), "", 1))
                    lines.append(f"- [{kind}] {txt(who.group(1))}: " + text.replace("\n", " / "))
                else:
                    v = txt(el)
                    if v:
                        lines.append(f"- [{kind}] " + v.replace("\n", " / "))
            lines.append("")
        open(os.path.join(OUT, f"ch{n:02d}.md"), "w").write("\n".join(lines))
        index.append(dict(no=n, title=title.title(), panels=len(panels)))
    json.dump(index, open(os.path.join(OUT, "index.json"), "w"), indent=1)
    print(len(index), "chapters,", sum(x["panels"] for x in index), "panels")


if __name__ == "__main__":
    main()
