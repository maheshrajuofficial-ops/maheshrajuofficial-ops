# Cast prep, Arc 4 (chapters 31–40)

Find descriptions in the chapter scripts and in `cast/ref/bible.md`.

* **Deepwarden** (Arc 4): `deepwarden(s=1)` in `cast/hush_forms.py`. A
  30-metre colossus of black tide and plating, with a whale-like skull mask,
  current-like tendrils, and violet bioluminescent constellations along the
  ribs.
* **Fathom** (Ch 38): Jonah's final form, human-sized. Add `variant="fathom"`
  to `cast/wren.py`'s registry entry by building a NEW module
  `cast/fathom.py` (do not edit wren.py). His body is like still night water
  reflecting stars: deep blue-black with gold and violet points of light inside
  it. A slow gold ripple-halo sits behind his head, and his own face shows
  through, calm, with gold-violet eyes. Register it as `fathom` (head and
  figure).
* **Severin, Zenith form** (Ch 37): add `variant="zenith"` via a NEW module
  `cast/severin_zenith.py` (do not edit severin.py; import its helpers if
  useful). Porcelain skin with fine gold cracks, six wings of white lamplight,
  and a slowly rotating halo of Tally windows. Register it as
  `severin_zenith`.
* Any other recurring character first seen in Ch 31–40 who speaks in 3 or more
  chapters: check with
  `grep -h -o '\] [A-Z][a-z]*:' cast/ref/chapters/ch3*.md cast/ref/chapters/ch40.md | sort | uniq -c | sort -rn`
  and model the ones that have no module yet.

Register keys in `cast/__init__.py`. Document creature functions in
`CHAPTER_GUIDE.md` under Creatures.
