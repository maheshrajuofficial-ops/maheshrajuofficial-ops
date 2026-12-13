"""Apply the author-approved changes from originality report run 1 (all five findings) to the script
source, the bible and the character-sheet text. Idempotent; prints how many times each rule applied."""
import re, sys
FILES = ["UNWEPT_Webtoon.html", "art_src/cast/ref/bible.md", "art_src/build.py", "art_src/chapters/ch37.py", "art_src/chapters/ch41.py"]
R = [
    # 1. "the Gamer" -> "the Reader" (keep generic "gamer HUD" art notes and the bible's comparison table)
    ("...A gamer.", "...A reader."), ("What's a gamer?", "What's a reader?"), ("Plus one gamer.", "Plus one reader."),
    ("GAMER", "READER"), ("Gamer", "Reader"),
    # 2. white bone mask -> black lantern-glass mask, one horizontal violet slit
    ("smooth white bone mask with no mouth and two vertical violet eye-slits", "smooth black lantern-glass mask with no mouth and a single horizontal violet slit"),
    ("white bone mask with no mouth and two vertical violet eye-slits", "black lantern-glass mask with no mouth and a single horizontal violet slit"),
    ("smooth white bone mask with two vertical violet eye-slits", "smooth black lantern-glass mask with a single horizontal violet slit"),
    ("white bone mask with two vertical violet eye-slits", "black lantern-glass mask with a single horizontal violet slit"),
    ("smooth white bone mask with vertical violet eye-slits", "smooth black lantern-glass mask with a single horizontal violet slit"),
    ("smooth white bone mask with two vertical eye-slits", "smooth black lantern-glass mask with a single horizontal slit"),
    ("smooth white bone mask, no mouth, two vertical violet eye-slits", "smooth black lantern-glass mask, no mouth, a single horizontal violet slit"),
    ("smooth white bone mask, vertical violet eye-slits", "smooth black lantern-glass mask, a single horizontal violet slit"),
    ("Two vertical violet eye-slits ignite", "A single horizontal violet slit ignites"),
    ("two vertical violet eye-slits", "a single horizontal violet slit"),
    ("vertical violet eye-slits", "a single horizontal violet slit"),
    ("smooth white bone mask", "smooth black lantern-glass mask"), ("white bone mask", "black lantern-glass mask"),
    ("A smooth white bone mask with <b>no mouth</b> and two vertical violet eye-slits.", "A faceted black lantern-glass mask with <b>no mouth</b> and one horizontal violet slit, like a shuttered lantern."),
    ("small smooth chip of white bone", "small smooth shard of black glass"), ("chip of white bone mask", "shard of the black glass mask"),
    ("a chip of white bone", "a shard of black glass"), ("small chip of white bone", "small shard of black glass"),
    ("chip of white bone", "shard of black glass"), ("a bone chip", "a glass shard"), ("the bone chip", "the glass shard"),
    ("bone chip", "glass shard"),
    ("the same white mask", "the same black glass mask"), ("a sketch of a white mask", "a sketch of a black glass mask"),
    ("the white mask", "the black glass mask"),
    ("Bone. Smooth as a face.", "Glass. Smooth as a face."),
    ("And this. Bone, with Wrack-matter residue on it.", "And this. Black glass, with Wrack-matter residue on it."),
    ("whale-like skull mask", "whale-like mask of black lantern-glass"),
    ('("mask", "#ece8e2")', '("mask glass", "#1c1626")'),
    # 3. Crumb: soot-puff -> lump of pale-gray wick-thread with one glow dot
    ("two tiny white dot eyes of a palm-sized round puff of black mist peek out", "the glowing dot of a thumb-sized lump of pale-gray wick-thread peeks out"),
    ("the two white dot eyes of a tiny round puff of black mist", "the single glowing dot of a tiny lump of pale-gray wick-thread"),
    ("two tiny white dot eyes are barely visible", "one tiny glowing dot is barely visible"),
    ("palm-sized round puff of black mist with two white dot eyes and four stubby legs", "thumb-sized lump of pale-gray wick-thread with one glowing dot for an eye and four stubby thread legs"),
    ("palm-sized puff of black mist with two white dot eyes and four stubby legs", "thumb-sized lump of pale-gray wick-thread with one glowing dot for an eye and four stubby thread legs"),
    ("tiny round puff of black mist with two white dot eyes and four stubby legs", "tiny lump of pale-gray wick-thread with one glowing dot for an eye and four stubby thread legs"),
    ("tiny round puff of black mist with two worried white dot eyes", "tiny lump of pale-gray wick-thread with one worried, dimmed glow dot"),
    ("tiny round puff of black mist with two white dot eyes", "tiny lump of pale-gray wick-thread with one glowing dot for an eye"),
    ("tiny round puff of black mist with white dot eyes", "tiny lump of pale-gray wick-thread with one glowing dot for an eye"),
    ("tiny glowing puff of black mist with white dot eyes", "tiny glowing lump of pale-gray wick-thread"),
    ("tiny puff of black mist with white dot eyes", "tiny lump of pale-gray wick-thread with one glowing dot"),
    ("palm-sized round puff of black mist", "thumb-sized lump of pale-gray wick-thread"),
    ("tiny puff of black mist", "tiny lump of pale-gray wick-thread"), ("tiny mist creature", "tiny thread creature"),
    ("It squeaks \"mip\" and is afraid of everything.", "Its glow dims when it is afraid and brightens near June. It squeaks \"mip\" and is afraid of everything."),
    ('("Crumb eyes", "#ffffff")', '("Crumb glow", "#ffc96b")'),
    # 4. Administrator -> Keeper
    ("ADMINISTRATOR — KEEPER&#x27;S SEAL", "KEEPER — SEAL OF THE FIRST STUDENT"), ("ADMINISTRATOR — KEEPER'S SEAL", "KEEPER — SEAL OF THE FIRST STUDENT"),
    ("ADMIN EDIT:", "KEEPER&#x27;S AMENDMENT:"), ("Admin Edits", "Keeper's Amendments"), ("Admin edits have", "Keeper's amendments have"),
    ("(Zenith — Administrator)", "(Zenith — Keeper)"), ('"ADMIN EDIT"', '"AMENDMENT"'),
    # 5. Player Two / Player One
    ("Ready, Player Two?", "Ready to press Start, kiddo?"), ("PLAYER ONE", "LEVEL SEVEN"), ("Player One", "Level Seven"),
]
for f in FILES:
    s = open(f, encoding="utf8").read()
    o = s
    hits = []
    for a, b in R:
        if f.endswith(".py") and "&#x27;" in b:
            b = b.replace("&#x27;", "'")
        n = s.count(a)
        if n:
            s = s.replace(a, b)
            hits.append(f"{n}x {a[:40]!r}")
    if s != o:
        open(f, "w", encoding="utf8").write(s)
    print(f, len(hits), "rules applied")
    for h in hits:
        print("   ", h)
