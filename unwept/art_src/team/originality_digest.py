"""Write team/originality/digest.md: every line of dialogue, caption, sfx and system text in the book,
labelled by chapter and panel, for the originality checker. Run from unwept/art_src after extract_scripts.py."""
import json, os, re
D = "cast/ref/chapters"
idx = json.load(open(os.path.join(D, "index.json")))
out = ["# UNWEPT dialogue digest (all lettering, by chapter and panel)", ""]
for c in idx:
    n = c["no"]
    out.append(f"## {'Epilogue' if n == 41 else f'Ch {n}'} · {c['title']}")
    txt = open(os.path.join(D, f"ch{n:02d}.md")).read()
    for block in re.split(r"\n(?=## P\d+)", txt)[1:]:
        lines = block.split("\n")
        pn = re.match(r"## P(\d+)", lines[0]).group(1)
        items = [l[2:] for l in lines if l.startswith("- [")]
        if items:
            out.append(f"P{pn}: " + " | ".join(items))
    out.append("")
open("team/originality/digest.md", "w").write("\n".join(out))
print("wrote team/originality/digest.md", sum(len(x) for x in out), "chars")
